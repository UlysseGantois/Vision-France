"""Frontières de l'avenant rétrospectif, sans création d'un résultat officiel."""
from copy import deepcopy

import pytest

from scripts import v30_diagnostic06 as diag
from scripts import v30_mesures06 as calcul
from scripts.v30_contre_audit import decoder
from scripts.v30_paquets import BASE, lire


@pytest.fixture(scope="module")
def resultats():
    return calcul.statistiques()


def test_calcul_et_intersection(resultats):
    for e, ok, r1, somme in (("02", 53, 17, 273), ("03", 53, 15, 192),
                              ("04", 54, 16, 165), ("05", 54, 16, 213)):
        g = resultats["calculable"][e]["ensemble"]
        assert (g["etiquettes"]["n"], g["etiquettes"]["accords"]) == (60, ok)
        assert (g["r1"]["n"], g["r1"]["accords"]) == (18, r1)
        assert g["paires"]["f3"]["incluses"] == 60 and g["f3"] == []
        assert g["paires"]["niveau2_binaire"]["incluses"] == 18
        assert sum(sum(row.values()) for row in g["etiquettes"]["matrice"].values()) == 60
        n = 17 if e == "04" else 18
        assert g["masses"]["incluses"] == n
        assert g["masses"]["mae"] == somme / n
        assert resultats["commun"][e]["ensemble"]["masses"]["incluses"] == 17
        assert resultats["commun"][e]["ensemble"]["etiquettes"]["n"] == 60
    assert resultats["calculable"]["05"]["ensemble"]["r1"]["kappa_cohen"] == 0
    assert calcul.accord([("F1", "F1")], {"F1"})["kappa_cohen"] is None
    assert calcul.accord([], {"F1"})["accord_brut_pct"] is None


def test_trace_ambigue_sans_renormaliser(resultats):
    f = "P6854b3ed6a"
    a = resultats["lectures"]["04"][f]["A"]
    assert a["mesures"][f + "-1"]["etiquette"] == "HS_etabli"
    assert a["mesures"][f + "-1"]["quarts"] is None
    assert a["masses"] is None and a["avant_hamilton"] is None
    assert len(a["mesures"]) == 4
    assert resultats["fiches"]["04"][f]["distance"] is None
    assert resultats["fiches"]["04"][f]["retrait"] == 165 / 17


@pytest.mark.parametrize("fid", ["P71688e9ef1", "Pb60e7d6c60"])
def test_faux_positif_ferme(fid):
    brut = decoder((BASE / "lecture04/bruts/G18.txt").read_text("utf-8-sig"))
    m = brut[fid]["mesures"][1]
    assert calcul.incident04(m, [], {m["theme_cible"]}) is None
    with pytest.raises(ValueError):
        calcul.incident04(dict(m, motif="conflit F1"), [], {m["theme_cible"]})
    with pytest.raises(ValueError):
        calcul.incident04(m, [], set())


@pytest.mark.parametrize("champ", ["parts", "etiquette"])
def test_champ_absent_ne_cree_pas_de_score(champ):
    note = lire(BASE / "reprise02/scelles/A01.json")["P6854b3ed6a"]
    del note["mesures"][0][champ]
    with pytest.raises(ValueError):
        calcul.extraire(note, [], {}, {})


def test_pieces_et_doubles_oui(resultats):
    ev = resultats["evolution"]
    assert not any(ev["03-04"]["champs"].values())
    assert sum(map(bool, ev["04-05"]["champs"].values())) == 13
    assert sum(map(bool, ev["02-05"]["champs"].values())) == 22
    a = diag.arbitrages(resultats)["dossiers"]["05/Pd4405f2b56"]
    assert a["ecart_de_regle_identifie"] and not a["divergence_binaire_n2"]
    assert a["controle_candidature"]


def test_cloisonnement(tmp_path, monkeypatch, resultats):
    brut = deepcopy(resultats)
    assert diag.simulations()["stables"] == 3
    assert brut == resultats
    monkeypatch.setattr(diag, "D", tmp_path)
    for nom in ("accord", "../lecture05/accord", "publication", "tri"):
        with pytest.raises(ValueError):
            diag.rendre(nom, resultats, False)
    diag.rendre("statistiques", resultats, False)
    obj = lire(tmp_path / "statistiques.json")
    assert not obj["publication"] and not obj["go_v3_1"]
    assert "decision" not in obj and "global" not in obj and "hypotheses" not in obj["donnees"]
    with pytest.raises(ValueError):
        diag.rendre("statistiques", dict(publication=True), True)


def test_scelles_et_choix_separes(monkeypatch, tmp_path):
    import shutil
    for fichier in ("plan.json", "plan-initial.json", "empreintes.json"):
        shutil.copyfile(diag.D / fichier, tmp_path / fichier)
    monkeypatch.setattr(calcul, "D", tmp_path)
    (tmp_path / "empreintes.json").write_text("{}", encoding="utf-8")
    with pytest.raises(ValueError, match="Inventaire"):
        calcul.scelles()
    assert "tri" not in diag.enveloppe({})


def test_extraits_et_file_de_tri():
    pieces = {m["id"]: m for n in ("01", "06", "18")
              for f in lire(BASE / f"preparation05/aveugle/{n}.json")["fiches"] for m in f["mesures"]}
    for action in lire(diag.D / "tri.json")["decisions"]:
        assert {"question", "options", "recommandation", "choix"} <= action.keys()
        for mid, extrait in action["extraits"]:
            assert extrait in pieces[mid]["precision"] or extrait in pieces[mid]["intitule"]
    for piece in lire(diag.D / "extraits.json").values():
        assert any(all(piece[k] == m[k] for k in ("intitule", "precision")) for m in pieces.values())
        assert not {"agent", "lot", "score", "avis", "etiquette", "parts"} & piece.keys()


def test_rejets_historiques_et_diagnostic_incompatible():
    from scripts import v30_campagne03, v30_lecture04
    for module in (v30_campagne03, v30_lecture04):
        with pytest.raises(ValueError, match="Comparaison suspendue"):
            module.comparer()
        assert not (module.OUT / "accord.json").exists()
    assert not (diag.D / "accord.json").exists()
