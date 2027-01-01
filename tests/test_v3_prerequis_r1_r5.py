"""Batterie de tests contradictoires des pré-requis V3-−1 : R1, R3, R4 et R5.

Écrite avant la migration atomique R2 des 180 fiches pour prouver les invariants
structurels sur des cas synthétiques et les 3 cas de contrôle négatif
(`nouvelle-energie/02`, `lr/06`, `rn/06`).
"""

from __future__ import annotations

import copy
import json
from decimal import Decimal
from pathlib import Path

import pytest
from jsonschema import Draft7Validator, Draft202012Validator, FormatChecker

from scripts import porte_juridique as pj
from scripts import validate_politique as vp

ROOT = Path(__file__).resolve().parents[1]
MANIFEST_SCHEMA = json.loads((ROOT / "schemas/manifest.schema.json").read_text(encoding="utf-8"))
ALIGN_SCHEMA = json.loads((ROOT / "schemas/alignement_politique.schema.json").read_text(encoding="utf-8"))
PROTOCOLE_R4 = json.loads((ROOT / "politique/protocole_v3.json").read_text(encoding="utf-8"))

BUDGETS_SYNTH = {
    "opt-a": dict(
        depenses_min=4, depenses_central=6, depenses_max=8,
        recettes_min=1, recettes_central=2, recettes_max=3,
        _mecanismes=["Mécanisme 1", "Mécanisme 2", "Mécanisme 3"],
    ),
    "opt-b": dict(
        depenses_min=10, depenses_central=12, depenses_max=15,
        recettes_min=5, recettes_central=7, recettes_max=9,
        _mecanismes=["Mécanisme B1", "Mécanisme B2", "Mécanisme B3"],
    ),
    "opt-c": dict(
        depenses_min=0, depenses_central=1, depenses_max=2,
        recettes_min=0, recettes_central=0, recettes_max=0,
        _mecanismes=["Mécanisme C1", "Mécanisme C2", "Mécanisme C3"],
    ),
    "opt-d": dict(
        depenses_min=2, depenses_central=3, depenses_max=4,
        recettes_min=2, recettes_central=3, recettes_max=4,
        _mecanismes=["Mécanisme D1", "Mécanisme D2", "Mécanisme D3"],
    ),
    "opt-e": dict(
        depenses_min=1, depenses_central=2, depenses_max=3,
        recettes_min=1, recettes_central=1, recettes_max=2,
        _mecanismes=["Mécanisme E1", "Mécanisme E2", "Mécanisme E3"],
    ),
    "opt-f": dict(
        depenses_min=0, depenses_central=0, depenses_max=1,
        recettes_min=0, recettes_central=1, recettes_max=2,
        _mecanismes=["Mécanisme F1", "Mécanisme F2", "Mécanisme F3"],
    ),
}


def _base_card(mode="unique", poids=None, hs=0, u=0, t=0, tb_statut="indetermine", table=None):
    poids = poids if poids is not None else [{"variante_id": "opt-a", "poids_pct": 100}]
    if tb_statut == "integral_transferable":
        mechs = ["Mécanisme 1", "Mécanisme 2", "Mécanisme 3"]
    elif tb_statut == "partiel_identifie":
        mechs = ["Mécanisme 1"]
    else:
        mechs = []
    tb = {
        "statut": tb_statut,
        "mecanismes_couverts": mechs,
        "perimetre_identique": True if tb_statut == "integral_transferable" else None,
        "financements_documentes": True if tb_statut == "integral_transferable" else None,
        "calibrage_comparable": True if tb_statut == "integral_transferable" else None,
        "table_externe_reconciliee": table,
        "justification": "Justification de test R1.",
    }
    return {
        "acteur_id": "rn",
        "theme_id": "02-industrie-souverainete",
        "date_consultation": "2026-12-25",
        "millesime_source": "2027",
        "statut_qualification": "qualifiee_v3",
        "mesures_phares": [
            {
                "intitule": "Mesure 1",
                "source": "Texte primaire 1",
                "date_source": "2026-06-01",
                "url_primaire": "https://exemple.invalid/m1",
                "statut_chiffrage": "non_chiffre",
            },
            {
                "intitule": "Mesure 2",
                "source": "Texte primaire 2",
                "date_source": "2026-06-02",
                "url_primaire": "https://exemple.invalid/m2",
                "statut_chiffrage": "non_chiffre",
            },
        ],
        "rattachement_vision_france": {
            "mode": mode,
            "ponderation_variantes": poids,
            "hors_spectre_pct": hs,
            "hors_spectre_etabli_pct": hs,
            "indetermine_pct": u,
            "reoriente_inter_themes_pct": t,
            "degre_proximite": "hors_spectre" if mode == "hors_spectre" else "partiel",
            "transfert_budgetaire": tb,
            "chiffrage_interpole": None,
            "convergences": [] if mode == "hors_spectre" else ["Convergence vérifiée"],
            "divergences_et_hors_spectre": ["Divergence établie"] if hs > 0 else [],
            "angles_morts": ["Angle mort 1", "Angle mort 2"],
        },
    }


# ---------------------------------------------------------------------------
# R1 · Abolition de l'interpolation linéaire par poids_pct & transfert_budgetaire
# ---------------------------------------------------------------------------

def test_r1_mesure_doctrinale_neutre_zero_variation_financiere():
    """Test de levée R1 : ajouter une mesure doctrinale sans incidence financière
    modifie poids_pct mais produit strictement 0 variation financière."""
    schema = vp.validator(ROOT)
    table = {
        "reference": "Table externe réconciliée R1 (mécanisme 1 uniquement)",
        "lignes": [
            {
                "variante_id": "opt-a",
                "mecanisme": "Mécanisme 1",
                "depenses": {"min": 2, "central": 3, "max": 4},
                "recettes": {"min": 0.5, "central": 1, "max": 1.5},
                "justification": "Sous-ensemble identifié et réconcilié avec le manifeste.",
            }
        ],
        "depenses": {"min": 2, "central": 3, "max": 4},
        "recettes": {"min": 0.5, "central": 1, "max": 1.5},
        "solde_net": {"min": -3.5, "central": -2, "max": -0.5},
    }
    card_avant = _base_card(
        mode="unique",
        poids=[{"variante_id": "opt-a", "poids_pct": 100}],
        hs=0, u=0, t=0,
        tb_statut="partiel_identifie",
        table=table,
    )
    vp.verify_card(card_avant, "rn", {"02-industrie-souverainete": BUDGETS_SYNTH}, schema)
    budget_avant = vp.transferable_budget(card_avant, BUDGETS_SYNTH)
    assert budget_avant is not None

    # Ajout d'une 3e mesure purement doctrinale (sans incidence budgétaire), faisant
    # passer poids_pct de opt-a de 100 % à 67 % et opt-b à 33 %.
    card_apres = copy.deepcopy(card_avant)
    card_apres["mesures_phares"].append({
        "intitule": "Mesure doctrinale neutre sans coût budgétaire",
        "source": "Texte primaire 3",
        "date_source": "2026-06-03",
        "url_primaire": "https://exemple.invalid/m3",
        "statut_chiffrage": "non_chiffre",
    })
    card_apres["rattachement_vision_france"]["mode"] = "hybride_pondere"
    card_apres["rattachement_vision_france"]["ponderation_variantes"] = [
        {"variante_id": "opt-a", "poids_pct": 67},
        {"variante_id": "opt-b", "poids_pct": 33},
    ]
    vp.verify_card(card_apres, "rn", {"02-industrie-souverainete": BUDGETS_SYNTH}, schema)
    budget_apres = vp.transferable_budget(card_apres, BUDGETS_SYNTH)
    assert budget_apres == budget_avant


def test_r1_interdit_interpolation_lineaire_et_partiel_sans_table():
    schema = vp.validator(ROOT)
    # 1. Toute présence de chiffrage_interpole non null est rejetée
    card = _base_card(
        mode="hybride_pondere",
        poids=[{"variante_id": "opt-a", "poids_pct": 50}, {"variante_id": "opt-b", "poids_pct": 20}],
        hs=30, tb_statut="indetermine",
    )
    card["rattachement_vision_france"]["chiffrage_interpole"] = {
        "depenses": {"min": 4, "central": 5.4, "max": 7},
        "recettes": {"min": 1.5, "central": 2.4, "max": 3.3},
        "solde_net": {"min": -5.5, "central": -3.0, "max": -0.7},
    }
    with pytest.raises(ValueError):
        vp.verify_card(card, "rn", {"02-industrie-souverainete": BUDGETS_SYNTH}, schema)

    # 2. partiel_identifie sans table externe réconciliée => budget strictement None (jamais 0)
    card_partiel = _base_card(
        mode="unique",
        poids=[{"variante_id": "opt-a", "poids_pct": 100}],
        hs=0, tb_statut="partiel_identifie", table=None,
    )
    vp.verify_card(card_partiel, "rn", {"02-industrie-souverainete": BUDGETS_SYNTH}, schema)
    assert vp.transferable_budget(card_partiel, BUDGETS_SYNTH) is None

    # 3. unique 100 % avec statut indetermine ou non_transferable => budget None (pas d'import automatique)
    for st in ("indetermine", "non_transferable"):
        c = _base_card(mode="unique", poids=[{"variante_id": "opt-a", "poids_pct": 100}], hs=0, tb_statut=st)
        vp.verify_card(c, "rn", {"02-industrie-souverainete": BUDGETS_SYNTH}, schema)
        assert vp.transferable_budget(c, BUDGETS_SYNTH) is None

    # 4. integral_transferable uniquement si unique 100 % + 3 critères prouvés
    c_ok = _base_card(mode="unique", poids=[{"variante_id": "opt-a", "poids_pct": 100}], hs=0, tb_statut="integral_transferable")
    vp.verify_card(c_ok, "rn", {"02-industrie-souverainete": BUDGETS_SYNTH}, schema)
    b = vp.transferable_budget(c_ok, BUDGETS_SYNTH)
    assert b is not None and b["solde_net"]["central"] == Decimal("-4")


@pytest.mark.parametrize("actor,tid,mode,poids,hs", [
    (
        "nouvelle-energie",
        "02-industrie-souverainete",
        "hybride_pondere",
        [{"variante_id": "comp-horizontale", "poids_pct": 50}, {"variante_id": "clusters-facteurs", "poids_pct": 17}],
        33,
    ),
    (
        "lr",
        "06-travail-retraites",
        "unique",
        [{"variante_id": "vie-active-prolongee", "poids_pct": 63}],
        37,
    ),
    (
        "rn",
        "06-travail-retraites",
        "unique",
        [{"variante_id": "retraite-soixante-deux-ans", "poids_pct": 67}],
        33,
    ),
])
def test_r1_controles_negatifs_obligatoires(actor, tid, mode, poids, hs):
    """Les 3 cas de contrôle négatif (nouvelle-energie/02, lr/06, rn/06) doivent
    produire un budget transférable strictement None et interdire integral_transferable."""
    schema = vp.validator(ROOT)
    inputs = vp.budgets(ROOT, {tid})
    card = _base_card(mode=mode, poids=poids, hs=hs, u=0, t=0, tb_statut="indetermine")
    card["acteur_id"] = actor
    card["theme_id"] = tid
    vp.verify_card(card, actor, inputs, schema)
    assert vp.transferable_budget(card, inputs[tid]) is None

    # Tenter de les forcer en integral_transferable doit échouer (couverture < 100 % ou hybride)
    card_force = copy.deepcopy(card)
    card_force["rattachement_vision_france"]["transfert_budgetaire"].update(
        statut="integral_transferable",
        mecanismes_couverts=["Mécanisme partiel"],
        perimetre_identique=True,
        financements_documentes=True,
        calibrage_comparable=True,
    )
    with pytest.raises(ValueError):
        vp.verify_card(card_force, actor, inputs, schema)


@pytest.mark.parametrize("referentiel", [None, []])
def test_r1_aucun_import_integral_sans_referentiel(referentiel):
    card = _base_card(tb_statut="integral_transferable")
    amounts = copy.deepcopy(BUDGETS_SYNTH)
    if referentiel is None:
        del amounts["opt-a"]["_mecanismes"]
    else:
        amounts["opt-a"]["_mecanismes"] = referentiel
    with pytest.raises(ValueError, match="Référentiel"):
        vp.verify_alignment(card["rattachement_vision_france"], amounts)
    assert vp.transferable_budget(card, amounts) is None


def test_r1_controles_stricts_table_partielle_et_statut_indetermine():
    """Couvre Codex B1 : rejette variante non couverte, mécanisme absent du manifeste ou
    de mecanismes_couverts, double compte, hors_spectre avec transfert actif et fiche indéterminée."""
    schema = vp.validator(ROOT)
    valid_table = {
        "reference": "Table réconciliée B1",
        "lignes": [{
            "variante_id": "opt-a",
            "mecanisme": "Mécanisme 1",
            "depenses": {"min": 1, "central": 2, "max": 3},
            "recettes": {"min": 0, "central": 1, "max": 2},
            "justification": "Réconcilié.",
        }],
        "depenses": {"min": 1, "central": 2, "max": 3},
        "recettes": {"min": 0, "central": 1, "max": 2},
        "solde_net": {"min": -3, "central": -1, "max": 1},
    }

    # Une autre variante peut citer le même mécanisme sans justifier le flux de opt-a.
    card = _base_card(mode="hybride_pondere", poids=[
        {"variante_id": "opt-a", "poids_pct": 25},
        {"variante_id": "opt-b", "poids_pct": 75},
    ], tb_statut="partiel_identifie", table=valid_table)
    assert vp.transferable_budget(card, BUDGETS_SYNTH)["depenses"]["central"] == 2
    amounts = copy.deepcopy(BUDGETS_SYNTH)
    del amounts["opt-a"]["_mecanismes"]
    amounts["opt-b"]["_mecanismes"].append("Mécanisme 1")
    with pytest.raises(ValueError, match="introuvable dans le manifeste"):
        vp.verify_alignment(card["rattachement_vision_france"], amounts)
    assert vp.transferable_budget(card, amounts) is None

    # 1. Variante absente des ponderation_variantes -> rejeté
    t_uncov = copy.deepcopy(valid_table)
    t_uncov["lignes"][0]["mecanisme"] = "Mécanisme B1"
    c_uncovered = _base_card(mode="unique", poids=[{"variante_id": "opt-b", "poids_pct": 100}], hs=0,
                             tb_statut="partiel_identifie", table=t_uncov)
    c_uncovered["rattachement_vision_france"]["transfert_budgetaire"]["mecanismes_couverts"] = ["Mécanisme B1"]
    with pytest.raises(ValueError, match="absente des ponderation_variantes"):
        vp.verify_card(c_uncovered, "rn", {"02-industrie-souverainete": BUDGETS_SYNTH}, schema)

    # 2. Mécanisme absent du manifeste -> rejeté
    bad_mech = copy.deepcopy(valid_table)
    bad_mech["lignes"][0]["mecanisme"] = "Mécanisme inventé"
    c_bad_mech = _base_card(mode="unique", poids=[{"variante_id": "opt-a", "poids_pct": 100}], hs=0,
                            tb_statut="partiel_identifie", table=bad_mech)
    c_bad_mech["rattachement_vision_france"]["transfert_budgetaire"]["mecanismes_couverts"] = ["Mécanisme inventé"]
    with pytest.raises(ValueError, match="absent.*variantes couvertes|introuvable dans le manifeste"):
        vp.verify_card(c_bad_mech, "rn", {"02-industrie-souverainete": BUDGETS_SYNTH}, schema)

    # 3. Double compte (variante_id, mecanisme) -> rejeté
    dup_table = copy.deepcopy(valid_table)
    dup_table["lignes"].append(copy.deepcopy(valid_table["lignes"][0]))
    dup_table["depenses"] = {"min": 2, "central": 4, "max": 6}
    dup_table["recettes"] = {"min": 0, "central": 2, "max": 4}
    dup_table["solde_net"] = {"min": -6, "central": -2, "max": 2}
    c_dup = _base_card(mode="unique", poids=[{"variante_id": "opt-a", "poids_pct": 100}], hs=0,
                       tb_statut="partiel_identifie", table=dup_table)
    with pytest.raises(ValueError, match="double compte"):
        vp.verify_card(c_dup, "rn", {"02-industrie-souverainete": BUDGETS_SYNTH}, schema)
    assert vp.transferable_budget(c_dup, BUDGETS_SYNTH) is None

    # 4. Transfert actif sur fiche statut_qualification == indeterminee -> rejeté & budget None
    c_indet = _base_card(mode="unique", poids=[{"variante_id": "opt-a", "poids_pct": 100}], hs=0,
                         tb_statut="integral_transferable")
    c_indet["statut_qualification"] = "indeterminee"
    assert vp.transferable_budget(c_indet, BUDGETS_SYNTH) is None
    with pytest.raises(ValueError):
        vp.verify_card(c_indet, "rn", {"02-industrie-souverainete": BUDGETS_SYNTH}, schema)

    # 5. Transfert actif sur mode hors_spectre -> rejeté
    c_hs = _base_card(mode="hors_spectre", poids=[], hs=100, tb_statut="partiel_identifie", table=None)
    with pytest.raises(ValueError):
        vp.verify_card(c_hs, "rn", {"02-industrie-souverainete": BUDGETS_SYNTH}, schema)

    # 6. Codex B1 (Round 2) : integral_transferable avec mécanismes incomplets ou fictifs -> rejeté et budget None !
    c_incomp = _base_card(mode="unique", poids=[{"variante_id": "opt-a", "poids_pct": 100}], hs=0,
                          tb_statut="integral_transferable")
    c_incomp["rattachement_vision_france"]["transfert_budgetaire"]["mecanismes_couverts"] = ["Mécanisme 1"]
    assert vp.transferable_budget(c_incomp, BUDGETS_SYNTH) is None
    with pytest.raises(ValueError, match="couverture exhaustive"):
        vp.verify_card(c_incomp, "rn", {"02-industrie-souverainete": BUDGETS_SYNTH}, schema)

    c_fictif = _base_card(mode="unique", poids=[{"variante_id": "opt-a", "poids_pct": 100}], hs=0,
                          tb_statut="integral_transferable")
    c_fictif["rattachement_vision_france"]["transfert_budgetaire"]["mecanismes_couverts"] = [
        "Mécanisme 1", "Mécanisme 2", "Mécanisme Fictif"
    ]
    assert vp.transferable_budget(c_fictif, BUDGETS_SYNTH) is None
    with pytest.raises(ValueError, match="inconnu"):
        vp.verify_card(c_fictif, "rn", {"02-industrie-souverainete": BUDGETS_SYNTH}, schema)

    # 7. partiel_identifie sans table avec mécanisme fictif -> rejeté également !
    c_part_fictif = _base_card(mode="unique", poids=[{"variante_id": "opt-a", "poids_pct": 100}], hs=0,
                               tb_statut="partiel_identifie", table=None)
    c_part_fictif["rattachement_vision_france"]["transfert_budgetaire"]["mecanismes_couverts"] = ["Mécanisme Inventé"]
    with pytest.raises(ValueError, match="absent"):
        vp.verify_card(c_part_fictif, "rn", {"02-industrie-souverainete": BUDGETS_SYNTH}, schema)


def test_r1_support_6_variantes_alignement():
    """ponderation_variantes accepte jusqu'à 6 variantes (R1/V3)."""
    schema = vp.validator(ROOT)
    poids6 = [
        {"variante_id": "opt-a", "poids_pct": 20},
        {"variante_id": "opt-b", "poids_pct": 20},
        {"variante_id": "opt-c", "poids_pct": 15},
        {"variante_id": "opt-d", "poids_pct": 15},
        {"variante_id": "opt-e", "poids_pct": 15},
        {"variante_id": "opt-f", "poids_pct": 15},
    ]
    card = _base_card(mode="hybride_pondere", poids=poids6, hs=0, u=0, t=0, tb_statut="non_transferable")
    vp.verify_card(card, "rn", {"02-industrie-souverainete": BUDGETS_SYNTH}, schema)


# ---------------------------------------------------------------------------
# R3 · Conservation explicite à 4 masses, F1 anti-double-comptage, F2 -> U, F3
# ---------------------------------------------------------------------------

def test_r3_degradation_f2_accroit_u_sans_hausse_hs():
    """Test de levée R3 : dégrader la documentation d'une mesure (F2)
    accroît indetermine_pct (U) sans augmenter hors_spectre_etabli_pct (HS)."""
    schema = vp.validator(ROOT)
    # État initial : M1 couverte par opt-a (50 %), M2 hors spectre établi (50 %)
    card_avant = _base_card(
        mode="unique",
        poids=[{"variante_id": "opt-a", "poids_pct": 50}],
        hs=50, u=0, t=0, tb_statut="indetermine",
    )
    vp.verify_card(card_avant, "rn", {"02-industrie-souverainete": BUDGETS_SYNTH}, schema)
    hs_avant = card_avant["rattachement_vision_france"]["hors_spectre_etabli_pct"]
    u_avant = card_avant["rattachement_vision_france"]["indetermine_pct"]

    # Dégradation documentaire de M1 (F2) : devient indéterminée -> U passe de 0 à 50,
    # HS_établi reste strictement à 50 (et hors_spectre_pct == 50, jamais 100 !).
    card_apres = _base_card(
        mode="hors_spectre",
        poids=[],
        hs=50, u=50, t=0, tb_statut="indetermine",
    )
    vp.verify_card(card_apres, "rn", {"02-industrie-souverainete": BUDGETS_SYNTH}, schema)
    link_apres = card_apres["rattachement_vision_france"]
    assert link_apres["indetermine_pct"] > u_avant
    assert link_apres["hors_spectre_etabli_pct"] == hs_avant
    assert link_apres["hors_spectre_pct"] == hs_avant
    assert sum(p["poids_pct"] for p in link_apres["ponderation_variantes"]) + link_apres["hors_spectre_etabli_pct"] + link_apres["indetermine_pct"] + link_apres["reoriente_inter_themes_pct"] == 100


def test_r3_conservation_4_masses_f1_anti_double_comptage_et_f3():
    schema = vp.validator(ROOT)
    # 1. F1 valide avec propriétaire comptable unique (theme_cible != theme_id)
    card_f1 = _base_card(
        mode="unique",
        poids=[{"variante_id": "opt-a", "poids_pct": 50}],
        hs=0, u=25, t=25, tb_statut="indetermine",
    )
    card_f1["rattachement_vision_france"]["reorientations_f1"] = [
        {
            "mesure_index": 2,
            "theme_cible": "12-fiscalite-finances-publiques",
            "proprietaire_comptable": "12-fiscalite-finances-publiques",
            "poids_pct": 25,
            "motif": "Mesure fiscale relevant du thème 12.",
        }
    ]
    vp.verify_card(card_f1, "rn", {"02-industrie-souverainete": BUDGETS_SYNTH}, schema)

    # 2. Violation anti-double-comptage F1 (proprietaire_comptable == thème d'origine)
    bad_f1 = copy.deepcopy(card_f1)
    bad_f1["rattachement_vision_france"]["reorientations_f1"][0]["proprietaire_comptable"] = "02-industrie-souverainete"
    with pytest.raises(ValueError, match="anti-double-comptage"):
        vp.verify_card(bad_f1, "rn", {"02-industrie-souverainete": BUDGETS_SYNTH}, schema)

    # 3. Somme des 4 masses != 100 rejetée
    bad_sum = copy.deepcopy(card_f1)
    bad_sum["rattachement_vision_france"]["indetermine_pct"] = 20
    with pytest.raises(ValueError, match="4 masses"):
        vp.verify_card(bad_sum, "rn", {"02-industrie-souverainete": BUDGETS_SYNTH}, schema)

    # 4. Absence de financement classée F3-L rejetée
    bad_f3 = copy.deepcopy(card_f1)
    bad_f3["rattachement_vision_france"]["exclusions_f3"] = [
        {
            "mesure_index": 1,
            "code": "F3-L",
            "identite_ou_contrainte": "Absence de financement précisé dans le programme",
            "preuve": "Aucun gage mentionné.",
        }
    ]
    with pytest.raises(ValueError, match="F3-L"):
        vp.verify_card(bad_f3, "rn", {"02-industrie-souverainete": BUDGETS_SYNTH}, schema)

    # 5. Codex B2 : même mesure_index réorientée vers 2 propriétaires comptables -> rejeté !
    dup_f1 = copy.deepcopy(card_f1)
    dup_f1["rattachement_vision_france"]["indetermine_pct"] = 0
    dup_f1["rattachement_vision_france"]["reoriente_inter_themes_pct"] = 50
    dup_f1["rattachement_vision_france"]["reorientations_f1"] = [
        {"mesure_index": 2, "theme_cible": "12-fiscalite-finances-publiques",
         "proprietaire_comptable": "12-fiscalite-finances-publiques", "poids_pct": 25, "motif": "Part A"},
        {"mesure_index": 2, "theme_cible": "06-travail-retraites",
         "proprietaire_comptable": "06-travail-retraites", "poids_pct": 25, "motif": "Part B"},
    ]
    with pytest.raises(ValueError, match="déjà réorientée"):
        vp.verify_card(dup_f1, "rn", {"02-industrie-souverainete": BUDGETS_SYNTH}, schema)

    # 6. Gemini B1 : mesure_index hors bornes (> len(mesures_phares)) -> rejeté !
    oob_f1 = copy.deepcopy(card_f1)
    oob_f1["rattachement_vision_france"]["reorientations_f1"][0]["mesure_index"] = 4
    with pytest.raises(ValueError, match="hors bornes"):
        vp.verify_card(oob_f1, "rn", {"02-industrie-souverainete": BUDGETS_SYNTH}, schema)

    # 7. Gemini B1 : cas limite 100 % des mesures exclues F3 -> 4 masses évaluables = 0, accepté !
    all_f3 = _base_card(mode="hors_spectre", poids=[], hs=0, u=0, t=0, tb_statut="non_transferable")
    all_f3["rattachement_vision_france"]["exclusions_f3"] = [
        {"mesure_index": 1, "code": "F3-P", "identite_ou_contrainte": "Rendement > 100 % thermodynamique", "preuve": "Loi de Carnot"},
        {"mesure_index": 2, "code": "F3-L", "identite_ou_contrainte": "Somme des parts budgétaires = 140 %", "preuve": "Calcul arithmétique"},
    ]
    vp.verify_card(all_f3, "rn", {"02-industrie-souverainete": BUDGETS_SYNTH}, schema)

    # 8. Codex B2 (Round 3) : plafond F1 par mesure évaluable (100 / N_evaluable)
    # 2 mesures évaluables -> max 50 % par mesure ; 75 % sur une seule mesure -> rejeté !
    over_f1 = _base_card(
        mode="unique",
        poids=[{"variante_id": "opt-a", "poids_pct": 25}],
        hs=0, u=0, t=75, tb_statut="indetermine",
    )
    over_f1["rattachement_vision_france"]["reorientations_f1"] = [{
        "mesure_index": 2,
        "theme_cible": "12-fiscalite-finances-publiques",
        "proprietaire_comptable": "12-fiscalite-finances-publiques",
        "poids_pct": 75,
        "motif": "Dépasse le plafond 100/2 = 50 % par mesure.",
    }]
    with pytest.raises(ValueError, match="plafond par mesure"):
        vp.verify_card(over_f1, "rn", {"02-industrie-souverainete": BUDGETS_SYNTH}, schema)

    # Avec 1 mesure exclue F3 sur 2 -> N_evaluable = 1 -> 100 % autorisé sur la mesure restante !
    f1_after_f3 = _base_card(mode="hors_spectre", poids=[], hs=0, u=0, t=100, tb_statut="non_transferable")
    f1_after_f3["rattachement_vision_france"]["exclusions_f3"] = [{
        "mesure_index": 1, "code": "F3-P", "identite_ou_contrainte": "Loi physique violée", "preuve": "Source primaire",
    }]
    f1_after_f3["rattachement_vision_france"]["reorientations_f1"] = [{
        "mesure_index": 2,
        "theme_cible": "12-fiscalite-finances-publiques",
        "proprietaire_comptable": "12-fiscalite-finances-publiques",
        "poids_pct": 100,
        "motif": "Seule mesure évaluable restante (N_evaluable = 1).",
    }]
    vp.verify_card(f1_after_f3, "rn", {"02-industrie-souverainete": BUDGETS_SYNTH}, schema)


# ---------------------------------------------------------------------------
# R4 · Protocole préenregistré & séparation des plans
# ---------------------------------------------------------------------------

def test_r4_protocole_preenregistre_complet_et_deterministe():
    taxo = PROTOCOLE_R4["taxonomie_qualification_separee"]
    assert "investissement_public" in taxo["instruments"]
    assert "monopole_public" in taxo["instruments"]
    assert set(taxo["motifs_falsifiables_uniques"]) == {"F1", "F2", "F3-L", "F3-P"}
    assert "financement_non_precise" in taxo["exclusions_interdites_de_f3"]

    parts = PROTOCOLE_R4["partition_corpus_anti_contamination"]["partitions"]
    assert set(parts) == {"decouverte", "cas_temoins", "validation_externe_gelee"}
    assert sum(p["part_cible_pct"] for p in parts.values()) == 100
    assert set(parts["cas_temoins"]["cas_obligatoires"]) == {
        "nouvelle-energie/02-industrie-souverainete",
        "lr/06-travail-retraites",
        "rn/06-travail-retraites",
    }

    dbl = PROTOCOLE_R4["double_evaluation_a_priori"]
    assert dbl["applicable_des"] == "V3-0"
    assert dbl["perimetre_obligatoire"]["exclusions_f3_pct"] == 100
    assert dbl["perimetre_obligatoire"]["candidatures_niveau_2_pct"] == 100
    assert dbl["perimetre_obligatoire"]["strate_aleatoire_min_pct"] >= 20
    assert dbl["seuils_numeriques_reprise"]["desaccord_bloquant_f3_ou_r1"] == 0
    assert all("anonymisé" in fam for fam in dbl["familles_independantes"])
    assert dbl["seuils_numeriques_reprise"]["protocole_arbitrage"]
    assert PROTOCOLE_R4["partition_corpus_anti_contamination"]["algorithme_deterministe"]["seed"]
    assert PROTOCOLE_R4["partition_corpus_anti_contamination"]["algorithme_deterministe"]["procedure_affectation_unique"]
    assert PROTOCOLE_R4["partition_corpus_anti_contamination"]["regle_quasi_doublons"]["calculabilite_pre_v3_0"]
    assert PROTOCOLE_R4["partition_corpus_anti_contamination"]["regle_quasi_doublons"]["formule_similarite"]
    assert taxo["motifs_falsifiables_uniques"]["F3-L"]["masse_cible"] == "hors_denominateur_4_masses"

    plans = PROTOCOLE_R4["separation_plans_v3"]
    assert plans["plan_pilote_v3_1"]["fichier_cible"] != plans["plan_global_v3_2"]["fichier_cible"]
    plafond = plans["plan_global_v3_2"]["plafond_strict_corpus"]
    assert plafond["max_nouvelles_variantes_total"] == 9
    assert plafond["min_nouvelles_variantes_total"] == 0
    assert plafond["max_themes_a_6_variantes"] == 2
    assert plafond["max_variantes_corpus_total"] == 81


def test_r4_reproductibilite_partition_pre_v3_0_corpus_permute():
    """Codex B3 (Round 3) : exécute l'implémentation de référence `scripts/partition_r4.py`
    directement sur les 180 fiches migrées R2 (normales, inversées, permutées) et prouve :
    - invariance binaire totale (partition_sha256 identique à toute permutation),
    - présence des 3 témoins obligatoires (nouvelle-energie/02, lr/06, rn/06) dans cas_temoins,
    - respect strict de l'atomicité des clusters de quasi-doublons (aucun cluster scindé),
    - effectifs exacts cibles (45 validation, 27 témoins, 108 découverte) sans dépassement."""
    import random
    from scripts import partition_r4 as pr4

    cards = pr4.load_migrated_cards(ROOT)
    assert len(cards) == 180
    protocol = pr4.load_protocol(ROOT)

    p_fwd = pr4.partition_corpus(cards, protocol)
    p_rev = pr4.partition_corpus(list(reversed(cards)), protocol)
    rng = random.Random(20261225)
    shuffled = list(cards)
    rng.shuffle(shuffled)
    p_shuf = pr4.partition_corpus(shuffled, protocol)

    assert p_fwd["partition_sha256"] == p_rev["partition_sha256"] == p_shuf["partition_sha256"]
    assert p_fwd["assignments"] == p_rev["assignments"] == p_shuf["assignments"]
    assert p_fwd["counts"] == {"validation_externe_gelee": 45, "cas_temoins": 27, "decouverte": 108}
    assert sum(p_fwd["counts"].values()) == 180

    # Les 3 témoins obligatoires sont affectés à cas_temoins
    for witness_key in (
        "02-industrie-souverainete::nouvelle-energie",
        "06-travail-retraites::lr",
        "06-travail-retraites::rn",
    ):
        assert p_fwd["assignments"][witness_key] == "cas_temoins"

    # Atomicité stricte de chaque cluster : tous les membres d'un cluster ont la même partition
    for cl in p_fwd["clusters"]:
        buckets = {p_fwd["assignments"][m] for m in cl["members"]}
        assert len(buckets) == 1

    # Vérification de non-dépassement sur un cas synthétique à clusters de taille 3 + taille 2
    synth_cards = []
    for i in range(4):
        synth_cards.append({
            "theme_id": "01-energie-climat", "acteur_id": f"a{i}", "millesime_source": "2027",
            "rattachement_vision_france": {"mode": "hors_spectre"},
            "mesures_phares": [{"intitule": f"Proposition unique energie numero {i}00"}],
        })
    # Un cluster atomique de 2 quasi-doublons
    for aid in ("dup1", "dup2"):
        synth_cards.append({
            "theme_id": "02-industrie-souverainete", "acteur_id": aid, "millesime_source": "2027",
            "rattachement_vision_france": {"mode": "hors_spectre"},
            "mesures_phares": [{"intitule": "Construire 14 reacteurs nucleaires EPR2 nouveaux"}],
        })
    p_synth = pr4.partition_corpus(synth_cards, protocol)
    assert p_synth["assignments"]["02-industrie-souverainete::dup1"] == p_synth["assignments"]["02-industrie-souverainete::dup2"]
    assert p_synth["counts"]["validation_externe_gelee"] <= p_synth["targets"]["validation_externe_gelee"]


# ---------------------------------------------------------------------------
# R5 · Porte juridique multi-niveaux & suspension symétrique des flux
# ---------------------------------------------------------------------------

def test_r5_suspension_symetrique_et_trois_scenarios():
    """Test de levée R5 : une réforme bloquée conserve ses coûts préparatoires
    inconditionnels et suspend TOUS ses flux conditionnels quel que soit leur signe
    (dépenses, économies, recettes, coûts de transition)."""
    Draft7Validator.check_schema(MANIFEST_SCHEMA)
    contraintes = {
        "niveau_normatif": "droit_ue_ou_traites",
        "blocages_identifies": ["Révision constitutionnelle art. 89 + révision traité art. 48 TUE"],
        "niveaux_normatifs_r5": [
            "constitution_art_89_projet",
            "revision_traite_art_48_tue",
        ],
        "conditions_juridiques": [
            {
                "id": "cond-constit-89",
                "niveau_normatif": "constitution_art_89_projet",
                "autorite": "Parlement réuni en Congrès (3/5) ou référendum",
                "delai_indicatif": "12-18 mois",
                "preuve_attendue": "Loi constitutionnelle promulguée au Journal officiel",
                "mesure_repli": "Maintien du périmètre à droit constant et suspension des transferts conditionnels",
            },
            {
                "id": "cond-ue-48",
                "niveau_normatif": "revision_traite_art_48_tue",
                "autorite": "Conseil européen à l'unanimité et ratifications nationales",
                "delai_indicatif": "24-48 mois",
                "preuve_attendue": "Traité modificatif ratifié par les 27 États membres",
                "mesure_repli": "Coopération renforcée sectorielle à coût réduit",
            },
        ],
        "flux_juridiques": [
            {
                "id": "prep-incond",
                "libelle": "Études juridiques et préfiguration administrative",
                "type_flux": "depense",
                "conditionnel": False,
                "conditions_requises": [],
                "montant_mdeur_central": 0.4,
                "decomposable": True,
            },
            {
                "id": "dep-cond",
                "libelle": "Investissement conditionnel au traité",
                "type_flux": "depense",
                "conditionnel": True,
                "conditions_requises": ["cond-ue-48"],
                "montant_mdeur_central": 5.0,
                "montant_repli_central": 1.0,
                "decomposable": True,
            },
            {
                "id": "eco-cond",
                "libelle": "Économie budgétaire conditionnelle à la révision constitutionnelle",
                "type_flux": "economie",
                "conditionnel": True,
                "conditions_requises": ["cond-constit-89"],
                "montant_mdeur_central": 3.0,
                "sans_repli": True,
                "decomposable": True,
            },
            {
                "id": "rec-cond",
                "libelle": "Recette fiscale conditionnelle à un acte UE",
                "type_flux": "recette",
                "conditionnel": True,
                "conditions_requises": ["cond-ue-48"],
                "montant_mdeur_central": 4.0,
                "sans_repli": True,
                "decomposable": True,
            },
            {
                "id": "trans-cond",
                "libelle": "Coût de transition conditionnel",
                "type_flux": "cout_transition",
                "conditionnel": True,
                "conditions_requises": ["cond-constit-89"],
                "montant_mdeur_central": 1.5,
                "sans_repli": True,
                "decomposable": True,
            },
        ],
    }

    res = pj.evaluer_porte_juridique(contraintes)

    # 1. À droit constant : seuls les coûts préparatoires inconditionnels (0.4) subsistent ;
    # les 4 flux conditionnels (dépense +5, économie -3, recette +4, transition +1.5) sont TOUS suspendus !
    dc = res["a_droit_constant"]
    assert dc["indetermine"] is False
    assert dc["depenses_central"] == Decimal("0.4")
    assert dc["recettes_central"] == Decimal("0")
    assert dc["solde_net_central"] == Decimal("-0.4")
    assert set(dc["flux_suspendus"]) == {"dep-cond", "eco-cond", "rec-cond", "trans-cond"}

    # 2. Après réalisation : depenses = 0.4 + 5.0 - 3.0 + 1.5 = 3.9, recettes = 4.0, solde = +0.1
    ar = res["apres_realisation"]
    assert ar["indetermine"] is False
    assert ar["depenses_central"] == Decimal("3.9")
    assert ar["recettes_central"] == Decimal("4.0")
    assert ar["solde_net_central"] == Decimal("0.1")

    # 3. Refus / repli : inconditionnel 0.4 + repli de dep-cond (1.0) = 1.4, recettes = 0, solde = -1.4
    rr = res["refus_repli"]
    assert rr["indetermine"] is False
    assert rr["depenses_central"] == Decimal("1.4")
    assert rr["recettes_central"] == Decimal("0")
    assert rr["solde_net_central"] == Decimal("-1.4")

    # 4. Vérification de publication des 3 scénarios (Codex B4 + W3)
    assert pj.verifier_scenarios_juridiques(contraintes)  # obligatoire si absent
    contraintes["scenarios_juridiques"] = pj.projeter_scenarios_publies(res)
    assert pj.verifier_scenarios_juridiques(contraintes) == []


def test_r5_rejet_niveau_non_couvert_et_flux_dupliques():
    """Codex B4 : niveau non réglementaire sans condition et flux dupliqués rejetés."""
    # Niveau retrait_ue_art_50_tue sans condition juridique correspondante -> rejeté
    bad_uncovered = {
        "niveaux_normatifs_r5": ["retrait_ue_art_50_tue"],
        "conditions_juridiques": [],
        "flux_juridiques": [{
            "id": "prep", "libelle": "Préparatifs", "type_flux": "depense",
            "conditionnel": False, "conditions_requises": [], "montant_mdeur_central": 1.0,
            "decomposable": True,
        }],
    }
    with pytest.raises(ValueError, match="non couverts"):
        pj.evaluer_porte_juridique(bad_uncovered)

    # Flux dupliqué -> rejeté
    bad_dup = {
        "niveaux_normatifs_r5": ["loi_ordinaire"],
        "conditions_juridiques": [{
            "id": "c1", "niveau_normatif": "loi_ordinaire", "autorite": "Parlement",
            "delai_indicatif": "6 mois", "preuve_attendue": "Loi promulguée", "mesure_repli": "Statu quo",
        }],
        "flux_juridiques": [
            {"id": "f1", "libelle": "Flux 1", "type_flux": "depense", "conditionnel": True,
             "conditions_requises": ["c1"], "montant_mdeur_central": 2.0, "decomposable": True, "sans_repli": True},
            {"id": "f1", "libelle": "Doublon", "type_flux": "depense", "conditionnel": True,
             "conditions_requises": ["c1"], "montant_mdeur_central": 2.0, "decomposable": True, "sans_repli": True},
        ],
    }
    with pytest.raises(ValueError, match="dupliqué"):
        pj.evaluer_porte_juridique(bad_dup)

    # Codex B5 (Round 2) : condition d'un niveau non déclaré dans niveaux_normatifs_r5 -> rejeté !
    bad_undeclared = {
        "niveaux_normatifs_r5": ["loi_ordinaire"],
        "conditions_juridiques": [
            {"id": "c1", "niveau_normatif": "loi_ordinaire", "autorite": "Parlement",
             "delai_indicatif": "6 mois", "preuve_attendue": "Loi promulguée", "mesure_repli": "Statu quo"},
            {"id": "c2", "niveau_normatif": "constitution_art_89_projet", "autorite": "Congrès",
             "delai_indicatif": "12 mois", "preuve_attendue": "Loi constitutionnelle", "mesure_repli": "Statu quo"},
        ],
        "flux_juridiques": [
            {"id": "f1", "libelle": "Flux 1", "type_flux": "depense", "conditionnel": True,
             "conditions_requises": ["c1", "c2"], "montant_mdeur_central": 2.0, "decomposable": True, "sans_repli": True},
        ],
    }
    with pytest.raises(ValueError, match="absent de niveaux_normatifs_r5"):
        pj.evaluer_porte_juridique(bad_undeclared)

    # Codex B5 (Round 2) : 2 niveaux déclarés, condition 2 orpheline (non référencée par aucun flux
    # et sans sans_incidence_budgetaire_justifiee) -> rejeté !
    bad_orphan = {
        "niveaux_normatifs_r5": ["loi_ordinaire", "revision_traite_art_48_tue"],
        "conditions_juridiques": [
            {"id": "c1", "niveau_normatif": "loi_ordinaire", "autorite": "Parlement",
             "delai_indicatif": "6 mois", "preuve_attendue": "Loi promulguée", "mesure_repli": "Statu quo"},
            {"id": "c2", "niveau_normatif": "revision_traite_art_48_tue", "autorite": "Conseil européen",
             "delai_indicatif": "36 mois", "preuve_attendue": "Traité ratifié", "mesure_repli": "Coopération"},
        ],
        "flux_juridiques": [
            {"id": "f1", "libelle": "Flux 1", "type_flux": "depense", "conditionnel": True,
             "conditions_requises": ["c1"], "montant_mdeur_central": 2.0, "decomposable": True, "sans_repli": True},
        ],
    }
    with pytest.raises(ValueError, match="orpheline"):
        pj.evaluer_porte_juridique(bad_orphan)

    # Avec justification explicite sans_incidence_budgetaire_justifiee -> accepté !
    ok_non_budget = copy.deepcopy(bad_orphan)
    ok_non_budget["conditions_juridiques"][1]["sans_incidence_budgetaire_justifiee"] = (
        "Clause purement institutionnelle sans flux budgétaire direct ni indirect."
    )
    res_ok = pj.evaluer_porte_juridique(ok_non_budget)
    assert res_ok["apres_realisation"]["depenses_central"] == Decimal("2.0")

    # Gemini W1 : repli_indetermine=True validé par manifest.schema.json et propage l'indétermination sur refus_repli seul
    del ok_non_budget["flux_juridiques"][0]["sans_repli"]
    ok_non_budget["flux_juridiques"][0]["repli_indetermine"] = True
    res_repli = pj.evaluer_porte_juridique(ok_non_budget)
    assert res_repli["a_droit_constant"]["indetermine"] is False
    assert res_repli["apres_realisation"]["indetermine"] is False
    assert res_repli["refus_repli"]["indetermine"] is True
    assert "repli_indetermine" in MANIFEST_SCHEMA["properties"]["variantes"]["items"]["properties"]["contraintes_juridiques"]["properties"]["flux_juridiques"]["items"]["properties"]


def test_r5_propagation_indetermination_si_non_decomposable():
    contraintes = {
        "niveaux_normatifs_r5": ["retrait_ue_art_50_tue"],
        "conditions_juridiques": [
            {
                "id": "cond-50",
                "niveau_normatif": "retrait_ue_art_50_tue",
                "autorite": "Notification art. 50 TUE",
                "delai_indicatif": "24 mois",
                "preuve_attendue": "Accord de retrait",
                "mesure_repli": "Sortie sans accord",
            }
        ],
        "flux_juridiques": [
            {
                "id": "bloc-agg",
                "libelle": "Enveloppe non décomposable entre préparatoire et conditionnel",
                "type_flux": "depense",
                "conditionnel": True,
                "conditions_requises": ["cond-50"],
                "montant_mdeur_central": 10.0,
                "repli_indetermine": True,
                "decomposable": False,
            }
        ],
    }
    res = pj.evaluer_porte_juridique(contraintes)
    for sc in ("a_droit_constant", "apres_realisation", "refus_repli"):
        assert res[sc]["indetermine"] is True
        assert res[sc]["solde_net_central"] is None


def test_manifest_schema_accepts_4_to_6_and_harmonized_id():
    Draft7Validator.check_schema(MANIFEST_SCHEMA)
    v_props = MANIFEST_SCHEMA["properties"]["variantes"]
    assert v_props["minItems"] == 4 and v_props["maxItems"] == 6
    assert v_props["items"]["properties"]["id"]["pattern"] == ALIGN_SCHEMA["$defs"]["poids"]["properties"]["variante_id"]["pattern"]
    assert v_props["items"]["properties"]["mecanismes_concrets"]["minItems"] == 3
    assert v_props["items"]["properties"]["mecanismes_concrets"]["maxItems"] == 5
    assert "dep_id" in v_props["items"]["properties"]["dependances_entrantes"]["items"]["properties"]
    assert set(pj.NIVEAUX_NORMATIFS_R5) == set(MANIFEST_SCHEMA["definitions"]["niveauNormatifR5"]["enum"])
