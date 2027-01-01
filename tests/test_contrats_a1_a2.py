"""Contre-exemples construits en mémoire. Seuls les deux schémas sont lus."""

import json
from pathlib import Path

import pytest
from jsonschema import Draft7Validator, Draft202012Validator

from scripts import porte_juridique as pj
from scripts.validate_politique import verify_alignment


SCHEMAS = Path(__file__).resolve().parents[1] / "schemas"
ALIGN = json.loads((SCHEMAS / "alignement_politique.schema.json").read_text(encoding="utf-8"))
R3 = Draft202012Validator({"$defs": ALIGN["$defs"], "$ref": "#/$defs/rattachement"})
MANIFEST = json.loads((SCHEMAS / "manifest.schema.json").read_text(encoding="utf-8"))
CONTRAT = MANIFEST["properties"]["variantes"]["items"]["properties"]["contraintes_juridiques"]
R5 = Draft7Validator({"definitions": MANIFEST["definitions"], **CONTRAT})


def test_f1_masse_documentee_et_exclusions():
    cible = "12-fiscalite-finances-publiques"
    f1 = dict(mesure_index=2, theme_cible=cible, proprietaire_comptable=cible, poids_pct=50, motif="Test")
    f3 = dict(mesure_index=1, code="F3-P", identite_ou_contrainte="Contradiction", preuve="Test")
    nd = dict(
        mode="non_documente", degre_proximite="non_documente", ponderation_variantes=[],
        hors_spectre_pct=None, hors_spectre_etabli_pct=None, indetermine_pct=None,
        reoriente_inter_themes_pct=None, chiffrage_interpole=None,
        convergences=[], divergences_et_hors_spectre=[], angles_morts=["Inconnu"],
        transfert_budgetaire=dict(statut="indetermine", mecanismes_couverts=[], perimetre_identique=None,
                                   financements_documentes=None, calibrage_comparable=None, justification="Test"),
    )
    zero = dict(nd, mode="hors_spectre", degre_proximite="hors_spectre", hors_spectre_pct=0,
                hors_spectre_etabli_pct=0, indetermine_pct=100, reoriente_inter_themes_pct=0)
    positif = dict(zero, indetermine_pct=50, reoriente_inter_themes_pct=50, reorientations_f1=[f1])

    def verifier(lien):
        verify_alignment(lien, {}, "04-transports-mobilites", n_measures=2)

    for lien in (nd, dict(nd, reorientations_f1=[]), zero, positif, dict(positif, exclusions_f3=[f3]),
                 dict(zero, indetermine_pct=0, exclusions_f3=[f3, dict(f3, mesure_index=2)])):
        R3.validate(lien)
        verifier(lien)
    sans_masse = {k: v for k, v in positif.items() if k != "reoriente_inter_themes_pct"}
    for lien in (sans_masse, dict(nd, reorientations_f1=[f1]), dict(nd, reoriente_inter_themes_pct=0),
                 dict(nd, exclusions_f3=[f3]), dict(zero, reorientations_f1=[f1]),
                 dict(positif, reorientations_f1=[]), dict(positif, reoriente_inter_themes_pct=None),
                 dict(zero, reorientations_f1=[dict(f1, poids_pct=0)]),
                 dict(positif, reorientations_f1=[dict(f1, poids_pct=0), dict(f1, mesure_index=1)])):
        assert not R3.is_valid(lien)
        with pytest.raises(ValueError):
            verifier(lien)
    with pytest.raises(ValueError, match="F1/F3"):
        verifier(dict(positif, exclusions_f3=[dict(f3, mesure_index=2)]))
    with pytest.raises(ValueError, match="Somme"):
        verifier(dict(positif, reorientations_f1=[dict(f1, poids_pct=49)]))


def flux(identifiant, conditionnel=True, **choix):
    return dict(id=identifiant, libelle="Flux fictif", type_flux="depense", conditionnel=conditionnel,
                conditions_requises=["loi"] if conditionnel else [], montant_mdeur_central=1,
                decomposable=True, **choix)


def bloc(*lignes):
    return dict(
        niveau_normatif="legislatif", blocages_identifies=[], niveaux_normatifs_r5=["loi_ordinaire"],
        conditions_juridiques=[dict(id="loi", niveau_normatif="loi_ordinaire", autorite="Assemblée",
                                    delai_indicatif="Un an", preuve_attendue="Publication de la loi",
                                    mesure_repli="Suspension du versement")],
        flux_juridiques=list(lignes),
    )


@pytest.mark.parametrize("choix", [
    {}, {"montant_repli_central": None}, {"montant_repli_central": False}, {"montant_repli_central": "0"},
    {"sans_repli": False}, {"repli_indetermine": False}, {"sans_repli": 1}, {"repli_indetermine": 1},
    {"montant_repli_central": 0, "sans_repli": True}, {"montant_repli_central": 0, "repli_indetermine": True},
    {"sans_repli": True, "repli_indetermine": True}, {"sans_repli": True, "repli_indetermine": False},
    {"repli_indetermine": True, "montant_repli_central": None},
])
def test_r5_repli_manquant_ou_incompatible(choix):
    contraintes = bloc(flux("versement", **choix))
    assert not R5.is_valid(contraintes)
    with pytest.raises(ValueError, match="versement"):
        pj.evaluer_porte_juridique(contraintes)
    assert pj.verifier_scenarios_juridiques(contraintes)


@pytest.mark.parametrize("choix", [{"sans_repli": True}, {"montant_repli_central": 0}, {"repli_indetermine": True}])
def test_r5_inconditionnel_sans_option_de_repli(choix):
    contraintes = bloc(flux("preparatifs", False, **choix))
    assert not R5.is_valid(contraintes)
    with pytest.raises(ValueError, match="inconditionnel"):
        pj.evaluer_porte_juridique(contraintes)


@pytest.mark.parametrize("choix,trace,solde", [
    ({"sans_repli": True}, "flux_sans_repli", 0),
    ({"montant_repli_central": 0}, "flux_repli", 0),
    ({"montant_repli_central": 2}, "flux_repli", -2),
    ({"repli_indetermine": True}, "flux_repli_indetermine", None),
])
def test_r5_etat_et_publication(choix, trace, solde):
    contraintes = bloc(flux("versement", **choix))
    resultat = pj.evaluer_porte_juridique(contraintes)
    publication = pj.projeter_scenarios_publies(resultat)
    for sorties in (resultat, publication):
        assert sorties["a_droit_constant"]["solde_net_central"] == 0
        assert sorties["apres_realisation"]["solde_net_central"] == -1
        refus = sorties["refus_repli"]
        assert refus["solde_net_central"] == solde
        assert refus["indetermine"] is (solde is None)
        assert refus[trace] == ["versement"]
    contraintes["scenarios_juridiques"] = publication
    R5.validate(contraintes)
    assert pj.verifier_scenarios_juridiques(contraintes) == []
    if solde == 0:
        # Le total seul ne permet pas de détecter une permutation « sans repli » / « zéro chiffré ».
        variante = flux("versement", **({"sans_repli": True} if trace == "flux_repli" else {"montant_repli_central": 0}))
        assert pj.verifier_scenarios_juridiques(dict(bloc(variante), scenarios_juridiques=publication))
    del publication["refus_repli"][trace]
    assert not R5.is_valid(contraintes)
    assert pj.verifier_scenarios_juridiques(contraintes)


def test_r5_bloc_partiellement_inconnu_trace_complete_et_stable():
    lignes = [
        flux("inconnu", repli_indetermine=True), flux("acquis", False),
        flux("aucun", sans_repli=True), flux("nul", montant_repli_central=0),
        dict(flux("taxe", montant_repli_central=3), type_flux="recette"),
        flux("sortie", repli_indetermine=True),
    ]
    resultat = pj.evaluer_porte_juridique(bloc(*lignes))
    assert resultat == pj.evaluer_porte_juridique(bloc(*reversed(lignes)))
    assert resultat["a_droit_constant"]["solde_net_central"] == -1
    assert resultat["apres_realisation"]["solde_net_central"] == -4
    publication = pj.projeter_scenarios_publies(resultat)
    refus = publication["refus_repli"]
    assert refus["flux_actifs"] == ["acquis"]
    assert refus["flux_suspendus"] == ["aucun", "inconnu", "nul", "sortie", "taxe"]
    assert refus["flux_repli"] == ["nul", "taxe"]
    assert refus["flux_sans_repli"] == ["aucun"]
    assert refus["flux_indetermines"] == refus["flux_repli_indetermine"] == ["inconnu", "sortie"]
    assert refus["indetermine"]
    assert all(refus[k] is None for k in ("depenses_central", "recettes_central", "solde_net_central"))
    contraintes = dict(bloc(*lignes), scenarios_juridiques=publication)
    R5.validate(contraintes)
    assert pj.verifier_scenarios_juridiques(contraintes) == []
    refus["flux_sans_repli"], refus["flux_repli"] = ["nul"], ["aucun", "taxe"]
    assert pj.verifier_scenarios_juridiques(contraintes)


def test_r5_montant_principal_inconnu_et_historique():
    historique = dict(niveau_normatif="legislatif", blocages_identifies=[])
    R5.validate(historique)
    assert pj.verifier_scenarios_juridiques(historique) == []
    lignes = [dict(flux("ouverture", sans_repli=True), montant_mdeur_central=None), flux("acte", False)]
    scenarios = pj.evaluer_porte_juridique(bloc(*lignes))
    assert scenarios["apres_realisation"]["flux_indetermines"] == ["ouverture"]
    assert scenarios["refus_repli"]["solde_net_central"] == -1
    lignes[0]["decomposable"] = False
    scenarios = pj.evaluer_porte_juridique(bloc(*lignes))
    assert scenarios == pj.evaluer_porte_juridique(bloc(*reversed(lignes)))
    for scenario in scenarios.values():
        assert scenario["flux_indetermines"] == ["ouverture"]
        assert "acte" in scenario["flux_actifs"]
        assert scenario["solde_net_central"] is None
