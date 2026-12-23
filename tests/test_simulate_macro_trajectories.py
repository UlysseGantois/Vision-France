"""Invariants de la prévision annuelle. Aucun appel réseau, aucun résultat régénéré sur disque."""
from collections import Counter
from copy import deepcopy
from decimal import Decimal as D
from pathlib import Path

import pytest


@pytest.fixture(scope="module")
def module():
    with pytest.MonkeyPatch.context() as patch:
        patch.syspath_prepend(str(Path(__file__).resolve().parents[1] / "scripts"))
        import simulate_macro_trajectories as sim

        yield sim


@pytest.fixture(scope="module")
def inputs(module):
    read = module.read_json
    folder = module.OUT
    return (module.build_audit(), read(folder / module.M), read(folder / module.S),
            read(folder / module.bridge.BRIDGE))


@pytest.fixture(scope="module")
def runs(module, inputs):
    results = module.verify(*inputs)
    assert len(results) == 4
    return {row["code"]: row for row in results.values()}


def near(a, b, tol="0.00000003"):
    # La sortie est arrondie à huit décimales, après les opérations en précision 34.
    assert abs(a - b) <= D(tol), (a, b)


def test_same_baseline_and_accounting_identities(module, inputs, runs):
    params = inputs[1]["simulation"]
    start = module.base_accounts(params["base"]["2026"])
    nominal = 1787 / D(".571")
    for result in runs.values():
        reference = result["chemins"]["central"][0]
        near(reference["pib_nominal"], nominal)
        near(reference["interets"], nominal * D(".03"))
        near(reference["solde_primaire"], -nominal * D(".02"))
        assert reference["solde_pib_pct"] == -5
        assert reference["dette_pib_pct"] == 122
        for seq in [*result["chemins"].values(), result["temoin"], result["sans_couverture"],
                    result["prudent"], result["favorable"], result["sans_produits_sectoriels"], result["choc_combine"]]:
            assert [x["annee"] for x in seq] == list(range(2027, 2033))
            assert seq[0]["dette"] == reference["dette"]
            previous = start
            for x in seq:
                gdp = x["pib_nominal"]
                near(gdp, x["pib_reel"] * x["indice_prix"], ".00002")
                near(x["solde"], x["recettes"] - x["depenses"])
                near(x["depenses"], x["depenses_primaires"] + x["interets"])
                near(x["solde_primaire"], x["recettes"] - x["depenses_primaires"])
                near(x["solde"], x["solde_primaire"] - x["interets"])
                near(x["dette"], previous["dette"] - x["solde"] + x["ajustement_stock_flux"])
                near(x["dette_pib_pct"], 100 * x["dette"] / gdp)
                near(x["deficit_pib_pct"], -100 * x["solde"] / gdp)
                near(x["solde_pib_pct"], -x["deficit_pib_pct"])
                near(x["ecart_3_pct"], -x["solde"] - D(".03") * gdp)
                if x["annee"] > 2027:
                    near(x["emission_nette"], x["dette"] - previous["dette"])
                    near(x["ecart_stabilisation"], x["dette"] - previous["dette"] * gdp / previous["pib_nominal"])
                    near(x["effet_activite"], sum(x["contributions_activite"].values()), ".00000004")
                previous = x


def test_rollover_sensitivity_and_coupon_identity(inputs, runs):
    oat = inputs[1]["simulation"]["oat"]
    for result in runs.values():
        baseline, half, full = (result["chemins"][k] for k in ("central", "plus50", "plus100"))
        assert baseline[0] == half[0] == full[0]
        start_debt = baseline[0]["dette"]
        rest = (start_debt - oat["encours_aft"]) / (oat["duree_ans"] + D(oat["jours"]) / 365)
        for j in range(1, 6):
            a, b, c = baseline[j], half[j], full[j]
            # Choc de prix à émission, sans choc de PIB ou de décisions primaires.
            assert a["pib_nominal"] == b["pib_nominal"] == c["pib_nominal"]
            assert a["solde_primaire"] == b["solde_primaire"] == c["solde_primaire"]
            for field in ("interets", "dette", "dette_pib_pct", "deficit_pib_pct", "surcout_oat"):
                assert a[field] < b[field] < c[field]
            scheduled = oat["echeances"][j - 1] + rest
            near(a["refinancement"], scheduled + (oat["court_terme"] if j == 1 else 0))
            near(a["besoin_brut_long"], scheduled + a["emission_nette"])
            near(c["surcout_oat"], c["interets"] - a["interets"])
            if j == 1:
                assert 0 < c["surcout_oat"] < start_debt * D(".01") / 4
                near(a["exposition_moyenne"], (a["refinancement"] + a["emission_nette"]) / 2)
                near(c["surcout_oat"], a["exposition_moyenne"] * D(".01")
                     / (1 - (oat["taux_marginal"] + D(".01")) / 2))
            else:
                assert c["surcout_oat"] > full[j - 1]["surcout_oat"]


def test_analytic_half_coupon_and_bounds(module):
    interest, roll, exposure = module.cost_of_debt(
        1000, 40, 35, 25, 100, 1100, -20, 10, D(".02"), D(".05"))
    assert roll == 100
    near(exposure, 250 + (30 + interest) / 2)
    near(interest, 850 * D(".02") + exposure * D(".05"))
    with pytest.raises(ValueError, match="Refinancement"):
        module.cost_of_debt(100, 20, 50, 10, 30, 200, 1, 1, D(".01"), D(".04"))


def test_no_automatic_credit_for_old_target(module, inputs, runs):
    audit, model, programs, bridge = inputs
    copy = deepcopy(bridge)
    programs = deepcopy(programs)
    for program in programs["programmes"]:
        row = copy["programmes"][program["id"]]
        row["deficit_cible"][-1] += D(".01")
        reference = module.bridge.profile(copy["hypotheses"], row)[-1]["dette"]
        program["calendrier"][-1]["dette_cible_h_pct"] = module.rounded(reference, 2)
    revised = module.simulate(audit, model, programs, copy)
    for item in revised.values():
        old = runs[item["code"]]
        assert item["chemins"] == old["chemins"]
        assert item["comparaison_cibles"][-1]["effort_h"] != old["comparaison_cibles"][-1]["effort_h"]


def test_national_budget_and_fiscal_erosion(runs):
    for result in runs.values():
        csg, vat, pensions, *items = result["ressources"]
        for j, (national, sector, row) in enumerate(zip(result["compte_national"],
                result["comptes_sectoriels"], result["chemins"]["central"][1:], strict=True)):
            near(national["rendement"], sum(r["net"][j] for r in (csg, vat, pensions)))
            near(national["tva_nette"], national["tva"] + national["retours_sociaux"] - national["revalorisations"])
            near(national["retraites_nettes"], national["moindre_depense"] - national["perte_prelevements"])
            near(row["marge_directe"], row["mesures_recettes"] - row["mesures_depenses"])
            near(row["marge_directe"], national["rendement"] - sector["besoin"])
            near(sector["besoin"], sector["depenses"] - sector["recettes"])
            near(row["effet_activite"] * D(".444"), row["retour_po"])
            for tax in (csg, vat, pensions):
                assert 0 < tax["min"][j] <= tax["net"][j] <= tax["max"][j] <= tax["statique"][j]
            for tax in items:
                assert tax["min"][j] <= tax["net"][j] <= tax["max"][j]
                if tax["net"][j] > 0:
                    assert tax["net"][j] < tax["statique"][j]
        assert all(q["financement"] == 0 for q in result["sans_couverture"])
        assert all(q["marge_directe"] > 0 for q in result["sans_produits_sectoriels"][1:])
        assert all(q["besoin_sectoriel"] > 0 for q in result["sans_produits_sectoriels"][1:])


def test_carbon_advance_is_a_stock_and_rights_expire(runs):
    p2 = runs["P2"]
    linked = [x for x in p2["ressources"] if x.get("dividende")]
    assert len(linked) == 2
    previous = 0
    for j, s in enumerate(p2["comptes_sectoriels"]):
        near(s["dividende"], sum(t["net"][j] for t in linked))
        near(s["encours_avance"], s["dividende"] / 4)
        near(s["variation_avance"], s["encours_avance"] - previous)
        near(s["hors_solde"], s["variation_avance"])
        previous = s["encours_avance"]
    near(sum(s["hors_solde"] for s in p2["comptes_sectoriels"]), previous)
    assert all(x["variation_creances"] == 0 for x in runs["P4"]["comptes_sectoriels"])
    assert all(x["actifs"] == D("2.5") for x in runs["P1"]["comptes_sectoriels"])
    assert all(x["hors_solde"] == 0 for x in runs["P3"]["comptes_sectoriels"])


def test_fiscal_response_is_convolution_of_changes(module, inputs):
    response = module.kernels(inputs[1]["simulation"])
    assert len({response[k][0] for k in module.KINDS}) == 3
    for kernel in response.values():
        near(module.impulse([3] * 5, kernel), 3 * kernel[-1])
        near(module.impulse([2, 0], kernel), 2 * (kernel[1] - kernel[0]))
        near(module.impulse([0, 0, 1], kernel), kernel[0])


def test_europe_has_no_fictitious_ceiling(runs):
    for result in runs.values():
        path = result["chemins"]["central"]
        assert path[2]["deficit_pib_pct"] > 3
        for i, row in enumerate(path[1:], 1):
            eu = row["ue"]
            prev = path[i - 1]["ue"]
            change = eu["primaire_nationale"] - prev["primaire_nationale"] - eu["mesures_recettes_incrementales"]
            near(eu["variation_nette_pct"], 100 * change / prev["primaire_nationale"])
            if row["annee"] <= 2029:
                assert eu["plafond_pct"] == (D("1.2") if i == 1 else D("1.1"))
                near(eu["ecart_cumule"], prev["ecart_cumule"] + eu["ecart_annuel"])
                assert eu["ecart_annuel"] > 0
            else:
                assert eu["plafond_pct"] is eu["ecart_cumule"] is eu["ecart_annuel"] is None
                assert (eu["repere_indicatif_pct"] is None) == (row["annee"] == 2032)


def test_priority_and_bridge_perimeter(inputs):
    audit, model, scenarios, _ = inputs
    q = model["simulation"]
    counts = Counter()
    assert len(audit["variantes"]) == len(q["depenses_civiles"]) == 72
    for p in scenarios["programmes"]:
        gates = p["conditions_suspensives"]
        assert 5 <= sum(g["criticite"] == "critique_an1" for g in gates) <= 8
        for gate in gates:
            counts[gate["criticite"]] += 1
            assert gate["avant_execution"] and gate["si_echec"]
            if gate["criticite"] == "critique_an1":
                assert gate["motif_priorite"] and gate["intitule"]
    assert sum(counts.values()) == len(q["priorites"]) == 105
    assert set(counts) == {"critique_an1", "structurelle_an2_3", "accompagnement"}
    for key in ("P2-11", "P3-11", "P2-02"):
        assert not q["depenses_civiles"][key]["transferts"][-1]


@pytest.mark.parametrize("change, message", [
    ("depense", "écart de dépenses"), ("recette", "écart de recettes"),
    ("source", "assiette ou preuve"), ("deux_fois", "recette répétée"),
    ("publication", "Trajectoires du modèle")])
def test_corrupt_inputs_rejected(module, inputs, change, message):
    audit, model, programs, bridge = inputs
    model = deepcopy(model)
    config = model["simulation"]
    if change == "depense":
        config["depenses_civiles"]["P2-11"]["fonctionnement"][-1] += D(".2")
    elif change == "recette":
        config["assiettes"][0]["manifeste"] += D(".0001")
    elif change == "source":
        config["assiettes"][0]["sources"] = ["source-inconnue"]
    elif change == "deux_fois":
        config["assiettes"].append(config["assiettes"][0])
    else:
        config["trajectoires"].clear()
    with pytest.raises(ValueError, match=message):
        module.verify(audit, model, programs, bridge)


def test_p2_electricity_relief_uses_cash_after_losses_and_carrying_cost(runs):
    p2 = runs["P2"]
    electricity = next(x for x in p2["ressources"] if x.get("role") == "electrique")
    for state, rows in p2["controles_p2"].items():
        for j, r in enumerate(rows):
            portage = D(".058") * r["encours"]
            cost = portage + r["gestion_pilote"] + r["erosion"]
            near(r["portage_reserve"], portage)
            near(r["baisse_electrique"], max(0, min(-electricity["statique"][j], r["fret"] - cost)))
            near(r["baisse_electrique"], -electricity["par_etat"][state][j])
            near(r["manque"], max(0, cost - r["fret"]))
            near(r["manque_fret_reduit"], max(0, cost - r["fret"] * 6 / 8))
            near(r["credit_primaire"], cost - portage - r["fret"] + r["baisse_electrique"])
    first, second, *later = p2["controles_p2"]["net"]
    assert first["fret"] == D(".08829") and first["gestion_pilote"] == D(".084")
    assert not first["baisse_electrique"] and not second["baisse_electrique"]
    assert later[-1]["baisse_electrique"] > 0
    near(first["manque_fret_reduit"], D(".080461"), ".0000006")


def test_p2_accommodation_and_cfe_have_linked_yields(runs):
    p2 = runs["P2"]
    cfe = next(x for x in p2["ressources"] if x.get("role") == "cfe")
    for state, rows in p2["controles_p2"].items():
        for j, r in enumerate(rows):
            cost = D(".650") if j else D(".700")
            surplus = r["tva_hebergement"] - cost
            assert r["cout_hebergement"] == cost
            near(r["cfe"], max(0, min(D(".400"), surplus)) if j else 0)
            near(r["solde_hebergement"], surplus - r["cfe"])
            near(cfe["par_etat"][state][j], -r["cfe"])
    assert all(v == 0 for v in cfe["par_etat"]["min"])
    near(cfe["net"][-1], -D(".12273725"))
    for j, q in enumerate(p2["comptes_sectoriels"]):
        near(q["recettes"], sum(r["net"][j] for r in p2["ressources"][3:]
                                if r["nature"] != "economie"), ".0000001")


def test_p2_training_budget_caps_admissions_before_commitment(module, inputs, runs):
    p2 = runs["P2"]
    q = inputs[1]["simulation"]["regles_p2"]
    row = p2["controles_p2"]["net"][-1]
    near(row["parcours"] + row["perte_is"], D(".3888"))
    limits = row["admissions"]
    assert limits["base"] == {"cout": 4220, "places": 80000}
    assert limits["relais_haut"] == {"cout": 4600, "places": 73391}
    assert limits["long"] == {"cout": 6720, "places": 50238}
    assert module.limits_training(q, D(".3376"), D(".3376"))["base"]["places"] == 0
    assert module.limits_training(q, D(".4"), D(".05"))["relais_haut"]["places"] == 65217


def test_vat_shock_precedes_income_indexation_and_dmto_requires_taxable_gains(runs):
    for result in runs.values():
        first = result["chemins"]["central"][1]
        near(first["contributions_activite"]["tva"], -D(".32") * result["compte_national"][0]["tva"])
        end = result["chemins"]["central"][-1]
        alternative = result["sensibilite_tva_2032"]
        assert end["effet_activite"] < alternative["effet_activite"]
        assert end["retour_po"] < alternative["retour_po"]
    dmto = next(x for x in runs["P4"]["ressources"] if x["nom"].startswith("C013"))
    assert not any(dmto["net"])
    assert dmto["min"] == [0] + [-D(".18")] * 3 + [0]


def test_nominal_advance_and_office_deposit(runs):
    # Le dernier palier est stable en volume, mais il faut financer l'indexation.
    p2 = runs["P2"]
    for path in p2["chemins"].values():
        accumulated = D(0)
        for year, sector in zip(path[1:], p2["comptes_sectoriels"], strict=True):
            expected = year["indice_prix"] * sector["dividende"] / 4
            near(year["encours_avance_courant"], expected)
            near(year["flux_avance_courant"], expected - accumulated)
            near(year["ajustement_stock_flux"], year["flux_avance_courant"])
            accumulated += year["ajustement_stock_flux"]
            near(accumulated, expected)
        assert not p2["comptes_sectoriels"][-1]["variation_avance"]
        near(path[-1]["flux_avance_courant"], D(".011130"), ".0000006")
    assert not any(q["depot"] for q in runs["P1"]["comptes_sectoriels"])
    for row in runs["P1"]["chemins"]["central"][1:]:
        near(row["ajustement_stock_flux"], D("2.50") * row["indice_prix"])
    for row in runs["P4"]["chemins"]["central"][1:]:
        assert not row["flux_creances_courant"]


def test_cost_overrun_is_combined_with_non_collection_and_rate_shock(inputs, runs):
    q = inputs[1]["simulation"]
    for code, result in runs.items():
        path = result["choc_combine"]
        floor = result["sans_produits_sectoriels"]
        for j, (a, b) in enumerate(zip(path[1:], floor[1:], strict=True)):
            cost = sum(x["fonctionnement"][j] + x["investissement"][j]
                       for k, x in q["depenses_civiles"].items() if k.startswith(code + "-"))
            near(a["besoin_sectoriel"] - b["besoin_sectoriel"], D(".10") * cost)
            near(b["marge_directe"] - a["marge_directe"], D(".10") * cost)
            assert a["recettes"] == b["recettes"] and a["pib_reel"] == b["pib_reel"]
            assert a["dette"] > b["dette"] and a["interets"] > b["interets"]
            assert a["taux_marginal_pct"] == D("5.8")
