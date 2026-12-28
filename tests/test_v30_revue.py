"""Contrôles de la revue hors scellés. Aucun lectorat simulé."""

import pytest

from scripts.v30_revue import (
    AUDIT, BASE, DOSSIER, RAPPORT, REGISTRE, indexer, lire, octets, preuves, revue, verifier_points,
)


def test_rejeu_hors_scelles():
    r = revue()
    assert octets(r) == REGISTRE.read_bytes()
    assert r["r4"] == "FAIL" and r["derniere_campagne"] == "V3-0.2"
    assert not any(r[k] for k in ("revue_close", "campagne_autorisee", "gel_formel",
                                  "validation_externe_ouverte", "ajouts_autorises", "go_v3_1"))
    assert [r["editions"][i]["mesures_avec_ecart"] for i in ("01", "02")] == [51, 57]
    assert r["f2"] == dict(identifiants=18, justificatifs=33, complements=10, requetes_mentionnees=51)
    assert r["pertes"]["F1_egalite"]["decisions_invisibles"] == [8]
    assert sum(c["sensibilite_masses"] for c in r["pertes"].values()) == 3


def test_desaccord_perdu_ou_attribue_au_mauvais_point():
    registre = lire(RAPPORT / "diagnostic.json")["registre"]
    points = {p["numero"]: p for p in lire(DOSSIER / "arbitrages.json")["points"]}
    points[1], points[4] = points[4], points[1]
    with pytest.raises(ValueError, match="mal attribuée"):
        indexer(registre, points)
    points[1], points[4] = points[4], points[1]
    registre["P7a510b2295"]["champs_01"].remove("niveau2")
    with pytest.raises(ValueError, match="incomplet"):
        indexer(registre, points)


@pytest.mark.parametrize("champ", ["champ", "passage_primaire", "mesure_id", "citation_paquet_02"])
def test_preuve_mal_appariee(champ):
    justifs = lire(BASE / "coffre/justificatifs-f2-reprise02.json")
    justifs["S2099457f1be4"]["G"][champ] = "autre"
    with pytest.raises(ValueError, match="S2099457f1be4"):
        preuves(lire(AUDIT), justifs)


@pytest.mark.parametrize("numero,champ,valeur", [
    (1, "pieces", ["Sbec25c07d274"]),
    (3, "pieces", ["S700c84502b5a"]),
    (6, "validation_humaine", "indetermine"),
    (7, "objet", "reserve_R1"),
    (8, "pieces", []),
    (9, "pieces", ["../reprise03/diagnostic.json"]),
])
def test_refus_decision_ou_piece_indue(numero, champ, valeur):
    doc = lire(DOSSIER / "arbitrages.json")
    doc["points"][numero - 1][champ] = valeur
    with pytest.raises(ValueError, match=f"point {numero}"):
        verifier_points(doc)


def test_refus_permutation_reserves():
    doc = lire(DOSSIER / "arbitrages.json")
    doc["points"][5]["numero"], doc["points"][6]["numero"] = 7, 6
    with pytest.raises(ValueError, match="point 6"):
        verifier_points(doc)
