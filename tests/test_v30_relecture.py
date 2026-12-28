"""Reprise V3-0.2 sur trois paquets fictifs, sans accès aux lectures réelles."""

from copy import deepcopy

import pytest

from scripts import v30_relecture as reprise
from scripts.v30_paquets import lire, octets, sceller, sha


THEMES = ("01-energie-climat", "06-travail-retraites", "18-europe-politique-etrangere")


def cas(tid):
    fid = tid[:2]
    source = dict(id="M" + fid, source="S" + fid, intitule="Ouvrir un fonds", precision="Pour les communes")
    paquet = dict(theme_id=tid, themes=[dict(id=tid)], variantes=[dict(id="V"), dict(id="W")],
                  fiches=[dict(id=fid, mesures=[source])])
    m = dict(id=source["id"], finalite="Rénover", instrument="investissement_public",
             cible_ou_assiette="Bâtiments", regle_decision="Fonds", echelle="Nationale",
             contraintes_juridiques_r5=["loi_ordinaire"], etiquette="couvert",
             motif="Création d'un fonds public.", parts={"V": 4})
    if fid == "06":
        m.update(etiquette="F2", parts={"F2": 4}, champ_manquant="echelle", citation="les communes")
    notes = {fid: dict(mesures=[m], r1="indetermine" if fid == "06" else "non_transferable",
                       motif_r1="Flux non identifiés", niveau2=False, motif_n2="Mécanisme existant")}
    return paquet, notes


@pytest.fixture
def pilote(tmp_path, monkeypatch):
    base = tmp_path / "reprise02"
    out = tmp_path / "synthese"
    monkeypatch.setattr(reprise, "BASE", base)
    monkeypatch.setattr(reprise, "OUT", out)
    monkeypatch.setattr(reprise, "budgets", lambda root, themes: {t: {"V": {}, "W": {}} for t in themes})
    meta = {}
    for tid in THEMES:
        num = tid[:2]
        paquet, notes = cas(tid)
        meta[num] = dict(theme_id=tid, millesime_source="2027", acteur_id="x",
                         pole_navigation="p", mode_v2="unique")
        sceller(base / f"aveugle/{num}.json", paquet)
        for s in "AG":
            sceller(base / f"scelles/{s}{num}.json", notes)
    sceller(tmp_path / "coffre/meta.json", meta)
    (base / "aveugle/guide.md").write_bytes(b"Guide\r\n")
    empreintes = {f"aveugle/{p.name}": sha(p.read_bytes()) for p in (base / "aveugle").iterdir()}
    sceller(base / "gel.json", dict(sha256=empreintes, meta_sha256=sha(octets(meta))))
    return base, out


@pytest.mark.parametrize("citation", ["un fonds", "les communes", "fonds\nPour", "privé"])
def test_f2_dans_un_seul_champ(citation):
    paquet, notes = cas(THEMES[1])
    notes["06"]["mesures"][0]["citation"] = citation
    initial = deepcopy(paquet)
    if citation in ("privé", "fonds\nPour"):
        with pytest.raises(ValueError, match="citation"):
            reprise.projeter(paquet, notes, {})
    else:
        m = reprise.projeter(paquet, notes, {})["06"]["mesures"][0]
        assert m["intitule"] == m["unite_analyse"] == "Ouvrir un fonds"
        assert m["precision"] == "Pour les communes"
    assert paquet == initial


@pytest.mark.parametrize("nom", ["aveugle/guide.md", "aveugle/01.json", "../coffre/meta.json"])
def test_integrite_avant_calcul(pilote, nom):
    base, out = pilote
    p = base / nom
    p.write_bytes(p.read_bytes() + b" ")
    with pytest.raises(ValueError, match="Empreinte"):
        reprise.main()
    assert not out.exists() and not (base / "projections").exists()


@pytest.mark.parametrize("serie", ["A", "G"])
@pytest.mark.parametrize("defaut", ["absent", "vide", "doublon"])
def test_aucune_sortie_partielle(pilote, serie, defaut):
    base, out = pilote
    fichier = base / f"scelles/{serie}18.json"
    if defaut == "absent":
        fichier.unlink()
    else:
        fichier.write_bytes(b"{}" if defaut == "vide" else b'{"a":1,"a":2}')
    with pytest.raises(ValueError):
        reprise.main()
    assert not out.exists() and not (base / "projections").exists()


def test_accord_fige_et_registre_exhaustif(pilote):
    base, out = pilote
    for tid in THEMES:
        num = tid[:2]
        _, notes = cas(tid)
        m = notes[num]["mesures"][0]
        if num == "01":
            m.update(etiquette="F3-L", parts={}, identite_ou_contrainte="Parts exhaustives",
                     preuve="70 + 50 = 120 > 100")
        elif num == "06":
            notes[num].update(r1="non_transferable", niveau2=True)
        else:
            m.update(parts={"W": 4})
        (base / f"scelles/G{num}.json").write_bytes(octets(notes))
    sceller(base / "scelles/T01.json", cas(THEMES[0])[1])
    reprise.main()
    assert not (out / "arbitrages.json").exists() and not (base / "projections/T.json").exists()
    contenu = (out / "accord.json").read_bytes()
    accord = lire(out / "accord.json")
    assert accord["decision"] == "FAIL" and accord["statut"] == "formel_pre_arbitrage"
    assert accord["tiers_requis"] == ["01", "06"] and accord["validation_humaine"] is None
    assert len(accord["notes_sha256"]) == 6
    for tid in THEMES[1:]:
        sceller(base / f"scelles/T{tid[:2]}.json", cas(tid)[1])
    reprise.main()
    assert (out / "accord.json").read_bytes() == contenu
    registre = lire(out / "arbitrages.json")
    assert registre["accord_sha256"] == sha(contenu) and len(registre["notes_sha256"]) == 3
    points = registre["divergences"]
    assert set(points) == {"01", "06", "18"}
    assert points["01"]["motifs_tiers"] == ["F3"]
    assert points["06"]["motifs_tiers"] == ["R1", "niveau2"]
    for lecteur in ("A", "G", "avis_tiers"):
        assert points["06"][lecteur]["transfert_budgetaire"]["justification"]
        assert points["06"][lecteur]["motif_n2"]
    assert points["18"]["mesures"][0]["avis_tiers"]["motif"]
    assert all(p["validation_humaine"] is None for p in points.values())


@pytest.mark.parametrize("decision", ["SEUILS_ATTEINTS", "ARBITRAGE_REQUIS", "INDETERMINE"])
def test_jamais_approbation_automatique(pilote, decision):
    base, out = pilote
    for s in "AG":
        fichier = base / f"scelles/{s}06.json"
        notes = lire(fichier)
        if decision == "INDETERMINE":
            notes["06"]["r1"] = "non_transferable"
        elif decision == "ARBITRAGE_REQUIS" and s == "A":
            notes["06"]["niveau2"] = True
        fichier.write_bytes(octets(notes))
    reprise.main()
    accord = lire(out / "accord.json")
    assert accord["decision"] == decision and accord["validation_humaine"] is None
