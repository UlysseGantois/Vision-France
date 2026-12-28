"""Rejeu local à autorisations nulles, sans import de campagne ni projection."""
import json
from shutil import copytree

import pytest

from scripts import v30_preparation04 as prep

GUIDE = prep.REP / "aveugle/guide.md"


def test_rejeu_preparatoire_sans_comparaison(monkeypatch):
    def interdit(*args, **kwargs):
        pytest.fail("Aucune comparaison ni projection")

    for nom in ("comparer", "projeter", "rapport", "autoriser_projection"):
        monkeypatch.setattr(prep.campagne, nom, interdit)
    fichiers, gel = prep.preparer()
    prep.controler(prep.REP, fichiers, gel)
    assert gel["validation_humaine"] is None
    assert not any(gel[k] for k in ("comparaison_03", "campagne_autorisee", "plan_approuve",
                                    "go_v3_1", "validation_externe_ouverte", "ajouts_autorises"))
    assert gel["r4"] == "FAIL" and len(gel["doubles"]) == 18 and gel["mesures"] == 60
    assert [k for k, v in gel["examen"].items() if v["cloture_03"]] == ["A01/P7a510b2295-3"]
    assert sum(v["controle"] == "compression" for v in gel["examen"].values()) == 3
    for n in prep.campagne.NUMEROS:
        nom = f"aveugle/{n}.json"
        assert fichiers[nom].replace(b"V3-0.4", b"V3-0.3") == (prep.campagne.REP / nom).read_bytes()


@pytest.mark.parametrize("nom", ["accord.json", "projections", "validation.json", "essais/intrus.json"])
def test_sortie_interdite(monkeypatch, tmp_path, nom):
    out = copytree(prep.OUT, tmp_path / "sortie")
    monkeypatch.setattr(prep, "OUT", out)
    (out / nom).write_text("{}")
    with pytest.raises(ValueError, match="Inventaire"):
        prep.verifier_suspension()


@pytest.mark.parametrize("champ", ["piece", "motif", "historique", "cle", "avis"])
def test_extrait_ou_cloture_non_recevable(champ):
    cas = prep.lire(prep.OUT / "examen.json")
    premier = cas["A01/P6854b3ed6a-1"]
    if champ == "historique":
        premier[champ]["pointeur"] = "/variantes/0/vision_directrice"
    elif champ == "cle":
        cas.pop("G18/P71688e9ef1-2")
    elif champ == "avis":
        premier["cloture_sans_modification"] = True
    else:
        premier[champ] = "Extrait absent du document"
    with pytest.raises(ValueError):
        prep.examen(cas, prep.campagne.lire_revues())


@pytest.mark.parametrize("champ,valeur", [("num_turns", True), ("conversation_id", "  "),
                                           ("num_turns", 2), ("status", "ERROR")])
def test_trace_invalide(tmp_path, champ, valeur):
    dossier = copytree(prep.OUT / "essais", tmp_path / "essais")
    chemin = dossier / "claude-trace.json"
    trace = prep.lire(chemin)
    trace["resultat"][champ] = valeur
    chemin.write_bytes(prep.octets(trace))
    with pytest.raises(ValueError, match="Trace fictive"):
        prep.essais(dossier, GUIDE)


@pytest.mark.parametrize("nom", ["claude.md", "guide-essai.md", "jury.md"])
def test_texte_vide(tmp_path, nom):
    chemin = tmp_path / nom
    chemin.write_bytes(b"  \n")
    with pytest.raises(ValueError, match="vide"):
        prep.empreinte(chemin)


def test_doublon_json(tmp_path):
    chemin = tmp_path / "entree.json"
    chemin.write_bytes(b'{"etat":false,"etat":true}')
    with pytest.raises(ValueError):
        prep.lire(chemin)


def test_fiction_cinq_cas():
    resultats = prep.essais(prep.OUT / "essais", GUIDE)
    for lecture in resultats.values():
        assert [x["decisions"] for x in lecture.values()] == [2, 2, 3, 2, 1]
        assert lecture["Z-3"]["compression"] and lecture["Z-3"]["revue_requise"]
        assert lecture["Z-5"]["voie"] == "alternatives" and lecture["Z-5"]["revue_requise"]
    assert not resultats["gemini"]["Z-5"]["condition_residuelle"]
    for lecteur in ("codex", "neon"):
        assert resultats[lecteur]["Z-5"]["condition_residuelle"]
        chemins = prep.lire(prep.OUT / "essais" / f"{lecteur}.json")["Z"]["mesures"][4]["preuves"][0]["chemins"]
        assert len(chemins) == 2
        assert {frozenset(c["voies"]) for c in chemins} == {
            frozenset({"loi_ordinaire"}), frozenset({"loi_ordinaire", "reglementaire"})}
        assert any(c.get("condition_residuelle") == "un acte de l’Union" and
                   set(c["voies"]) == {"loi_ordinaire"} for c in chemins)


def test_rejeu_refuse_deux_cles_identiques_dans_un_brut_fictif(tmp_path):
    dossier = copytree(prep.OUT / "essais", tmp_path / "essais")
    chemin = dossier / "codex.json"
    chemin.write_text('{"Z":{}, "Z":{}}', encoding="utf-8")
    trace = prep.lire(dossier / "codex-trace.json")
    trace["reponse_sha256"] = prep.empreinte(chemin)
    (dossier / "codex-trace.json").write_text(json.dumps(trace), encoding="utf-8")
    with pytest.raises(ValueError):
        prep.essais(dossier, GUIDE)
