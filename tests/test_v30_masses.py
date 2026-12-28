"""Cas synthétiques du pilote, indépendants du corpus et des notations scellées."""

from copy import deepcopy
from itertools import product
import json
from pathlib import Path

import pytest
from jsonschema import Draft202012Validator

from scripts.v30_masses import _hamilton, projection


ORIGINE = "01-energie-climat"
CIBLE = "02-industrie-souverainete"
TITRE = "Créer un fonds public pour la rénovation"
RACINE = Path(__file__).resolve().parents[1]


def _cas(*lignes):
    mesures, evaluations = [], []
    for i, (etiquette, parts) in enumerate(lignes, 1):
        mesures.append({"id": f"M{i}", "source": f"S{i}", "intitule": TITRE})
        m = dict(id=f"M{i}", finalite="Rénover", instrument="investissement_public",
                 cible_ou_assiette="Bâtiments", regle_decision="Fonds", echelle="Nationale",
                 contraintes_juridiques_r5=["loi_ordinaire", "reglementaire"],
                 etiquette=etiquette, motif="Création d'un fonds public.", parts=parts)
        if "F1" in parts:
            m["theme_cible"] = CIBLE
        if "F2" in parts:
            m.update(champ_manquant="regle_decision", citation="un fonds public")
        if etiquette == "F3-L":
            m.update(identite_ou_contrainte="Deux parts exhaustives incompatibles",
                     preuve="70 + 50 = 120 > 100")
        if etiquette == "F3-P":
            m.update(identite_ou_contrainte="Conservation de l'énergie",
                     preuve="Exemple fictif, https://science.example/mesure")
        evaluations.append(m)
    paquet = dict(theme_id=ORIGINE, themes=[{"id": ORIGINE}, {"id": CIBLE}],
                  variantes=[{"id": "B"}, {"id": "A"}], fiches=[dict(id="X", mesures=mesures)])
    notes = {"X": dict(mesures=evaluations, r1="indetermine", motif_r1="Flux non identifiés",
                       niveau2=False, motif_n2="Pas de mécanisme indépendant identifié")}
    return paquet, notes


def test_hamilton_toutes_compositions_du_pilote():
    for n in range(1, 5):
        denominateur = 4 * n
        for a, b, c in product(range(denominateur + 1), repeat=3):
            d = denominateur - a - b - c
            if d < 0:
                continue
            quarts = [a, b, c, d]
            points = _hamilton(quarts, 100)
            assert sum(points) == 100
            assert all(abs(q * 100 - p * denominateur) < denominateur for q, p in zip(quarts, points))
    assert _hamilton([1, 1, 1, 0], 100) == [34, 33, 33, 0]
    assert _hamilton([0, 1, 1, 1], 100) == [0, 34, 33, 33]


def test_hamilton_interne_et_ordre_du_paquet():
    paquet, notes = _cas(("couvert", {"A": 1, "B": 1, "F2": 2}),
                         ("F1", {"F1": 4}), ("F1", {"F1": 4}))
    notes["X"]["mesures"].reverse()
    initial = deepcopy((paquet, notes))
    x = projection(paquet, notes)["X"]
    assert initial == (paquet, notes)
    assert x["etiquettes"] == ["couvert", "F1", "F1"]
    assert x["quarts"] == [2, 0, 2, 8]
    assert x["masses"] == [17, 0, 17, 66]
    assert x["ponderation_variantes"] == [
        {"variante_id": "B", "poids_pct": 9}, {"variante_id": "A", "poids_pct": 8},
    ]
    assert [(t["mesure_index"], t["poids_pct"]) for t in x["reorientations_f1"]] == [(2, 33), (3, 33)]
    assert all(t["proprietaire_comptable"] == t["theme_cible"] == CIBLE for t in x["reorientations_f1"])
    assert x["mesures"][0]["source"] == "S1" and x["mesures"][0]["unite_analyse"] == TITRE


def test_priorites_et_f1_meme_minoritaire():
    x = projection(*_cas(("HS_etabli", {"HS_etabli": 2, "F2": 2}),
                         ("F2", {"F1": 2, "F2": 2}),
                         ("couvert", {"A": 1, "B": 1, "F1": 1, "HS_etabli": 1})))["X"]
    assert x["masses"] == [17, 25, 33, 25]
    assert [t["poids_pct"] for t in x["reorientations_f1"]] == [17, 8]


def test_f2_ne_gonfle_pas_le_hors_spectre():
    avant = projection(*_cas(("couvert", {"A": 4})))["X"]
    apres = projection(*_cas(("couvert", {"A": 3, "F2": 1})))["X"]
    assert avant["masses"] == [100, 0, 0, 0]
    assert apres["masses"] == [75, 0, 25, 0]


@pytest.mark.parametrize("statut", ["non_transferable", "indetermine"])
def test_aucun_budget_meme_a_cent_pour_cent(statut):
    paquet, notes = _cas(("couvert", {"A": 4}))
    notes["X"]["r1"] = statut
    x = projection(paquet, notes)["X"]
    assert x["r1"] == x["transfert_budgetaire"]["statut"] == statut
    assert x["chiffrage_interpole"] is None
    assert x["transfert_budgetaire"]["table_externe_reconciliee"] is None
    politique = json.loads((RACINE / "schemas/alignement_politique.schema.json").read_text(encoding="utf-8"))
    Draft202012Validator({"$defs": politique["$defs"], "$ref": "#/$defs/transfertBudgetaire"}).validate(
        x["transfert_budgetaire"])
    schema = json.loads((RACINE / "schemas/manifest.schema.json").read_text(encoding="utf-8"))
    assert set(x["scenarios_juridiques"]) == {"a_droit_constant", "apres_realisation", "refus_repli"}
    for scenario in x["scenarios_juridiques"].values():
        Draft202012Validator(schema["definitions"]["scenarioJuridiqueR5"]).validate(scenario)
        assert scenario["indetermine"] is True
        assert all(scenario[k] is None for k in ("depenses_central", "recettes_central", "solde_net_central"))


def test_f3_hors_denominateur_et_ensemble_vide():
    cas = [("F3-L", {}), ("F3-P", {})]
    x = projection(*_cas(*cas))["X"]
    assert x["n_evaluable"] == 0 and x["masses"] == x["quarts"] == [0] * 4
    assert [e["code"] for e in x["exclusions_f3"]] == ["F3-L", "F3-P"]
    y = projection(*_cas(*cas, ("F1", {"F1": 4})))["X"]
    assert y["n_evaluable"] == 1 and y["masses"] == [0, 0, 0, 100]
    assert y["reorientations_f1"][0]["mesure_index"] == 3


@pytest.mark.parametrize("modification", [
    {"r1": "integral_transferable"}, {"r1": "partiel_identifie"}, {"r1": "inconnu"},
    {"niveau2": 1}, {"motif_r1": " "}, {"motif_n2": "Pensée magique"},
    {"transfert_budgetaire": {}}, {"mesures": []},
])
def test_notes_invalides(modification):
    paquet, notes = _cas(("couvert", {"A": 4}))
    notes["X"].update(modification)
    with pytest.raises(ValueError):
        projection(paquet, notes)


@pytest.mark.parametrize("modification", [
    {"parts": {"A": True, "B": 3}}, {"parts": {"A": 4.0}}, {"parts": {"C": 4}},
    {"parts": {"A": 0, "B": 4}}, {"parts": {"A": 3}}, {"parts": {"A": 5, "B": -1}},
    {"parts": {"couvert": 4}}, {"parts": {}}, {"etiquette": "F2"},
    {"instrument": "nationalisation"}, {"motif": "IRRÉALISTE"}, {"echelle": ""},
    {"contraintes_juridiques_r5": []}, {"contraintes_juridiques_r5": ["loi"]},
    {"contraintes_juridiques_r5": ["inconnu", "loi_ordinaire"]},
    {"contraintes_juridiques_r5": ["loi_ordinaire"] * 2},
    {"theme_cible": CIBLE}, {"preuve": "intruse"}, {"id": "M2"},
    {"parts": {"A": 3, "F2": 1}}, {"parts": {"A": 3, "F1": 1}},
])
def test_mesures_invalides(modification):
    paquet, notes = _cas(("couvert", {"A": 4}))
    notes["X"]["mesures"][0].update(modification)
    with pytest.raises(ValueError):
        projection(paquet, notes)


@pytest.mark.parametrize("code,modification", [
    ("F1", {"theme_cible": ORIGINE}), ("F1", {"theme_cible": "inconnu"}),
    ("F1", {"proprietaire_comptable": ORIGINE}), ("F1", {"theme_cible": [CIBLE, ORIGINE]}),
    ("F2", {"champ_manquant": " "}), ("F2", {"citation": "un fonds privé"}),
    ("F2", {"citation": ""}), ("F3-L", {"preuve": "incohérence"}),
    ("F3-L", {"preuve": "="}),
    ("F3-L", {"identite_ou_contrainte": "Financement non précisé"}),
    ("F3-P", {"preuve": "non sourcé"}), ("F3-P", {"identite_ou_contrainte": "Obstacle juridique"}),
    ("F3-L", {"theme_cible": CIBLE}), ("F3-L", {"parts": {"A": 4}}),
])
def test_filtres_invalides(code, modification):
    paquet, notes = _cas((code, {} if code.startswith("F3") else {code: 4}))
    notes["X"]["mesures"][0].update(modification)
    with pytest.raises(ValueError):
        projection(paquet, notes)


def test_bijection_et_unicite():
    paquet, notes = _cas(("F1", {"F1": 4}))
    for liste in (paquet["fiches"], paquet["fiches"][0]["mesures"], paquet["variantes"],
                  paquet["themes"], notes["X"]["mesures"]):
        liste.append(deepcopy(liste[0]))
        with pytest.raises(ValueError, match="double"):
            projection(paquet, notes)
        liste.pop()
    with pytest.raises(ValueError, match="fiches"):
        projection(paquet, {**notes, "Y": notes["X"]})
    paquet["themes"].append({"id": "inventé"})
    with pytest.raises(ValueError, match="taxonomie"):
        projection(paquet, notes)


def test_une_occurrence_ne_peut_pas_alimenter_deux_fiches():
    paquet, notes = _cas(("F1", {"F1": 4}))
    seconde = deepcopy(paquet["fiches"][0])
    seconde["id"] = "Y"
    paquet["fiches"].append(seconde)
    notes["Y"] = deepcopy(notes["X"])
    with pytest.raises(ValueError, match="déjà attribué"):
        projection(paquet, notes)
    seconde["mesures"][0]["id"] = notes["Y"]["mesures"][0]["id"] = "M2"
    with pytest.raises(ValueError, match="déjà attribué"):
        projection(paquet, notes)
    seconde["mesures"][0]["source"] = "S2"
    assert list(projection(paquet, notes)) == ["X", "Y"]
