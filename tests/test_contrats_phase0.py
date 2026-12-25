"""Recette hors ligne des contrats V3 (R1/R2/R3) et vérification de l'archive V2."""

import json
import re
from pathlib import Path

import pytest
from jsonschema import Draft202012Validator, FormatChecker, ValidationError

from scripts import validate_politique as vp

ROOT = Path(__file__).resolve().parents[1]
SCHEMA = json.loads((ROOT / "schemas/alignement_politique.schema.json").read_bytes())
ACTEURS = json.loads((ROOT / "politique/acteurs.json").read_bytes())
THEMES = json.loads((ROOT / "themes/taxonomy.json").read_bytes())["themes"]
VALIDATEUR = Draft202012Validator(SCHEMA, format_checker=FormatChecker())


def verifier_fiche(fiche, budgets):
    """Validation schéma Draft 2020-12 + règles métier V3 (R1/R3)."""
    VALIDATEUR.validate(fiche)
    for mesure in fiche["mesures_phares"]:
        if mesure["date_source"] > fiche["date_consultation"]:
            raise ValueError("Source postérieure à la consultation")
    vp.verify_alignment(fiche["rattachement_vision_france"], budgets, theme_id=fiche["theme_id"])


def test_referentiels():
    Draft202012Validator.check_schema(SCHEMA)
    ids = {t["id"] for t in THEMES}
    assert len(ids) == 18 and ids == set(SCHEMA["$defs"]["themeIdEnum"]["enum"])
    acteurs = ACTEURS["acteurs"]
    assert len(acteurs) == len({a["id"] for a in acteurs}) == 10
    assert len({a["repere_texte"] for a in acteurs if a["repere_texte"].strip()}) == 10
    assert {a["id"] for a in acteurs} == set(SCHEMA["properties"]["acteur_id"]["enum"])
    for acteur in acteurs:
        assert acteur["statut_pilote"] == "retenu"
    assert not re.search(r"droite|gauche|centre|extrême|idéolog|bloc", json.dumps(acteurs, ensure_ascii=False), re.I)


def test_archive_historique_v2_estimations_separee():
    """Vérifie que la suppression R1/R2 des estimations interpolées V2 est archivée séparément."""
    archive = json.loads((ROOT / "politique/archives/v2_estimations_historiques.json").read_text(encoding="utf-8"))
    assert archive["total_fiches_migrees"] == 180
    assert archive["nb_estimations_v2_supprimees"] == 1
    row = archive["estimations_supprimees"][0]
    assert row["acteur_id"] == "nouvelle-energie"
    assert row["theme_id"] == "02-industrie-souverainete"
    assert row["chiffrage_interpole_v2_supprime"]["solde_net"]["central"] == -2.93876


def luminance(couleur):
    def lineariser(x):
        x /= 255
        return x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4

    assert re.fullmatch(r"#[a-fA-F0-9]{6}", couleur)
    r, v, b = map(lineariser, bytes.fromhex(couleur[1:]))
    return 0.2126 * r + 0.7152 * v + 0.7152 * 0 + 0.0722 * b


@pytest.mark.parametrize("mode", ["clair", "sombre"])
def test_contrastes_sur_fonds_reels(mode):
    css = (ROOT / "web/src/styles.css").read_text(encoding="utf-8")
    selecteur = ":root" if mode == "clair" else ':root[data-mode="dark"]'
    bloc = re.search(re.escape(selecteur) + r"\s*\{([^}]+)\}", css)[1]
    fonds = ACTEURS["accessibilite"]["fonds"][mode]
    assert set(fonds) == {"paper", "surface"}
    for nom, fond in fonds.items():
        couleur = re.search(rf"--{nom}:\s*#([0-9a-fA-F]+);", bloc)[1].upper()
        if len(couleur) == 3:
            couleur = "".join(c * 2 for c in couleur)
        assert fond == "#" + couleur
        for acteur in ACTEURS["acteurs"]:
            l1, l2 = sorted(map(luminance, (fond, acteur["couleurs"][mode])))
            ratio = (l2 + 0.05) / (l1 + 0.05)
            assert ratio >= ACTEURS["accessibilite"]["contraste_minimum"] == 4.5
            assert round(ratio, 2) == acteur["contraste"][mode][nom]


BUDGETS = {
    "option-a": dict(depenses_min=1, depenses_central=2, depenses_max=3, recettes_min=0, recettes_central=1, recettes_max=2),
    "option-b": dict(depenses_min=2, depenses_central=4, depenses_max=6, recettes_min=4, recettes_central=6, recettes_max=8),
}


@pytest.fixture
def fiche():
    return {
        "acteur_id": ACTEURS["acteurs"][0]["id"], "theme_id": THEMES[0]["id"],
        "millesime_source": "2027", "date_consultation": "2026-12-24",
        "statut_qualification": "qualifiee_v3",
        "mesures_phares": [
            {"intitule": f"Test {n}", "source": "Fiche fictive", "date_source": "2026-01-01",
             "url_primaire": f"https://exemple.invalid/{n}", "statut_chiffrage": "non_chiffre"}
            for n in (1, 2)
        ],
        "rattachement_vision_france": {
            "mode": "hybride_pondere", "degre_proximite": "partiel",
            "ponderation_variantes": [{"variante_id": "option-a", "poids_pct": 60},
                                      {"variante_id": "option-b", "poids_pct": 20}],
            "hors_spectre_pct": 20,
            "hors_spectre_etabli_pct": 20,
            "indetermine_pct": 0,
            "reoriente_inter_themes_pct": 0,
            "transfert_budgetaire": {
                "statut": "indetermine",
                "mecanismes_couverts": [],
                "perimetre_identique": None,
                "financements_documentes": None,
                "calibrage_comparable": None,
                "table_externe_reconciliee": None,
                "justification": "Test contrat V3.",
            },
            "chiffrage_interpole": None,
            "convergences": ["Test A et B"],
            "divergences_et_hors_spectre": ["Part non couverte"],
            "angles_morts": ["Financement inconnu"],
        },
    }


def test_quatre_modes_v3_et_quatre_masses(fiche):
    verifier_fiche(fiche, BUDGETS)
    lien = fiche["rattachement_vision_france"]
    lien["ponderation_variantes"][0]["poids_pct"] = 30
    lien["hors_spectre_pct"] = 30
    lien["hors_spectre_etabli_pct"] = 30
    lien["indetermine_pct"] = 20
    verifier_fiche(fiche, BUDGETS)
    lien.update(
        mode="unique",
        ponderation_variantes=[{"variante_id": "option-a", "poids_pct": 100}],
        hors_spectre_pct=0, hors_spectre_etabli_pct=0, indetermine_pct=0, reoriente_inter_themes_pct=0,
    )
    verifier_fiche(fiche, BUDGETS)
    lien.update(
        mode="hors_spectre", degre_proximite="hors_spectre", ponderation_variantes=[],
        hors_spectre_pct=70, hors_spectre_etabli_pct=70, indetermine_pct=30, reoriente_inter_themes_pct=0,
        convergences=[],
    )
    verifier_fiche(fiche, BUDGETS)
    lien.update(
        mode="non_documente", degre_proximite="non_documente",
        hors_spectre_pct=None, hors_spectre_etabli_pct=None, indetermine_pct=None, reoriente_inter_themes_pct=None,
        divergences_et_hors_spectre=[],
    )
    with pytest.raises(ValidationError):
        verifier_fiche(fiche, BUDGETS)
    fiche.update(millesime_source=None, mesures_phares=[])
    verifier_fiche(fiche, BUDGETS)


def test_repli_2022_date_et_explicite(fiche):
    fiche["millesime_source"] = "2022_fallback"
    for mesure in fiche["mesures_phares"]:
        mesure["date_source"] = "2022-01-01"
    with pytest.raises(ValidationError):
        verifier_fiche(fiche, BUDGETS)
    fiche["mention_fallback"] = "Source 2022 · non actualisé 2027"
    verifier_fiche(fiche, BUDGETS)
    fiche["mesures_phares"][0]["date_source"] = "2026-01-01"
    with pytest.raises(ValidationError):
        verifier_fiche(fiche, BUDGETS)


@pytest.mark.parametrize("millesime", ["2024_legislatives", "votes_declaratif"])
def test_sources_recentes_et_chiffrages(fiche, millesime):
    fiche["millesime_source"] = millesime
    parti, tiers = fiche["mesures_phares"]
    parti.update(date_source="2024-06-01", statut_chiffrage="chiffre_par_le_parti",
                 url_chiffrage=parti["url_primaire"])
    tiers.update(date_source="2024-06-02", statut_chiffrage="evalue_par_organisme_independant",
                 url_chiffrage="https://tiers.invalid/etude", organisme_independant="Test")
    verifier_fiche(fiche, BUDGETS)
    del tiers["organisme_independant"]
    with pytest.raises(ValidationError):
        verifier_fiche(fiche, BUDGETS)


@pytest.mark.parametrize("nombre", [0, 1, 4, 5])
def test_nombre_de_mesures_documentees(fiche, nombre):
    modele = fiche["mesures_phares"][0]
    fiche["mesures_phares"] = [dict(modele, intitule=f"Test {n}") for n in range(nombre)]
    assert VALIDATEUR.is_valid(fiche) == (2 <= nombre <= 4)


@pytest.mark.parametrize("chemin,valeur", [
    (("theme_id",), "inconnu"), (("acteur_id",), "inconnu"), (("note",), 5),
    (("date_consultation",), "2026-02-29"), (("mention_fallback",), "Source 2022 · non actualisé 2027"),
    (("mesures_phares", 0, "url_primaire"), "url-relative"),
    (("mesures_phares", 0, "date_source"), "2027-01-01"),
    (("mesures_phares", 0, "statut_chiffrage"), "chiffre_par_le_parti"),
    (("mesures_phares", 0, "statut_chiffrage"), "evalue_par_organisme_independant"),
    (("rattachement_vision_france", "divergences_et_hors_spectre"), []),
    (("rattachement_vision_france", "chiffrage_interpole"), {"depenses": {"min": 1, "central": 1, "max": 1}}),
    (("rattachement_vision_france", "mode"), "unique"),
    (("rattachement_vision_france", "ponderation_variantes", 0, "poids_pct"), 0),
    (("rattachement_vision_france", "ponderation_variantes", 0, "poids_pct"), 90),
    (("rattachement_vision_france", "ponderation_variantes", 0, "variante_id"), "option-b"),
    (("rattachement_vision_france", "ponderation_variantes", 0, "variante_id"), "autre-theme"),
    (("rattachement_vision_france", "hors_spectre_pct"), 10),
    (("rattachement_vision_france", "transfert_budgetaire", "statut"), "integral_transferable"),
])
def test_rejeter_incoherences(fiche, chemin, valeur):
    cible = fiche
    for cle in chemin[:-1]:
        cible = cible[cle]
    cible[chemin[-1]] = valeur
    with pytest.raises((ValidationError, ValueError)):
        verifier_fiche(fiche, BUDGETS)
