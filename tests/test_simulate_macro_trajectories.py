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
            assert national["rendement"] == 0  # aucun barème national supplémentaire voté
            for tax in (csg, vat, pensions, *items):
                assert tax["min"][j] <= tax["net"][j] <= tax["max"][j]
                near(tax["net"][j], tax["statique"][j])
        assert all(q["financement"] == 0 for q in result["sans_couverture"])
        assert all(q["marge_directe"] < 0 for q in result["sans_produits_sectoriels"][1:])
        assert all(q["besoin_sectoriel"] > 0 for q in result["sans_produits_sectoriels"][1:])


def test_dividend_is_already_in_spending_and_tracks_collection(module, inputs, runs):
    audit, model, _, bridge = inputs
    params = model["simulation"]
    pid, = [k for k, v in params["baremes"].items() if v["code"] == "P3"]
    ledger = module.sector_ledger(params, "P3")
    product, = [x for x in ledger if x.get("dividende")]
    assert product["cle"] == "P3-01"
    assert product["net"][-1] == D("3.6")
    assert not any(x.get("dividende") for x in runs["P2"]["ressources"])
    budget = audit["variantes"]["dividende-climatique"]["budget"]
    for state, key in zip(("min", "net", "max"), ("min", "central", "max"), strict=True):
        carbon = [x for x in ledger if x["cle"] == product["cle"]]
        rows = module.sector_budget(params, "P3", carbon, bridge["programmes"][pid], state)
        assert rows[-1]["recettes"] == budget["recettes"][key]
        for j, row in enumerate(rows):
            assert row["dividende"] == product[state][j]
            near(row["transferts"] - runs["P3"]["comptes_sectoriels"][j]["transferts"],
                 product[state][j] - product["net"][j])
            assert not row["encours_avance"]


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
    ids = [g["id"] for p in scenarios["programmes"] for g in p["conditions_suspensives"]]
    assert len(ids) == len(set(ids)) == sum(counts.values())
    assert set(ids) == set(q["priorites"])
    assert set(counts) == {"critique_an1", "structurelle_an2_3", "accompagnement"}
    assert {row["variante"] for row in q["depenses_civiles"].values()} == audit["variantes"].keys()


@pytest.mark.parametrize("change, message", [
    ("depense", "écart de dépenses"), ("recette", "écart de recettes"),
    ("source", "assiette ou preuve"), ("deux_fois", "recette répétée"),
    ("dividende", "dividende annuel"), ("publication", "Trajectoires du modèle")])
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
    elif change == "dividende":
        config["depenses_civiles"]["P3-01"]["transferts"][0] += 1
    else:
        config["trajectoires"].clear()
    with pytest.raises(ValueError, match=message):
        module.verify(audit, model, programs, bridge)


def test_every_spending_category_matches_bridge(module, inputs, runs):
    audit, model, programs, bridge = inputs
    totals = module.bridge.compute(audit, model, programs, bridge)
    for pid, policy in model["simulation"]["baremes"].items():
        end = runs[policy["code"]]["comptes_sectoriels"][-1]
        for k in module.KINDS:
            interest = policy["interets_inclus_2032"] if k == "fonctionnement" else 0
            near(end[k], totals[pid]["nature"][k] - interest)
        near(end["recettes"], totals[pid]["programme"]["budget"]["recettes"]["central"])
        near(end["besoin"], totals[pid]["besoin"] - policy["interets_inclus_2032"])


def test_p2_consolidation_and_industry_peak(inputs, runs):
    rows = runs["P2"]["ressources"]
    savings = [x for x in rows if x["cle"] == "P2-12"]
    assert {x["poste"] for x in savings} == {"fonctionnement", "transferts"}
    assert all(x["nature"] == "economie" for x in savings)
    costs = inputs[1]["simulation"]["depenses_civiles"]
    transition = sum(costs["P2-12"][k][-1] for k in ("fonctionnement", "investissement"))
    assert [sum(x[k][-1] for x in savings) - transition for k in ("min", "net", "max")] == [20, 35, 50]
    industry = [x for x in rows if x["cle"] == "P2-02"]
    for j, need in enumerate(["1.58", "2.93", "4.28", "5.63", "3.93"]):
        gross = sum(costs["P2-02"][k][j] for k in ("fonctionnement", "investissement", "transferts"))
        near(gross - sum(x["net"][j] for x in industry), D(need))
    assert runs["P2"]["comptes_sectoriels"][-1]["besoin"] < 0
    assert runs["P2"]["sans_produits_sectoriels"][-1]["besoin_sectoriel"] > 0


@pytest.mark.parametrize("key,balances", [
    ("P1-06", "1.26914 2.07428 2.32942 2.51256 2.49050"),
    ("P2-06", "-.41 -.82 -1.23 -1.64 -2.05"),
    ("P3-06", "-.68 -1.36 -2.04 -2.72 -3.4"),
    ("P4-06", "-3.45 -2.9 -6.35 -5.8 -9.25"),
    ("P1-12", "-26.25 -26.25 -26.25 -26.25 -26.25"),
    ("P2-12", "3 10 19 28 35"),
    ("P3-12", "-.5 .248 .248 .248 .248"),
    ("P4-12", "2.25 6.65 11.05 15.5 20"),
])
def test_published_primary_profiles(module, inputs, runs, key, balances):
    # Soldes directs des dossiers 06 et 12, hors préparation 2027 et intérêts.
    code = key[:2]
    costs = inputs[1]["simulation"]["depenses_civiles"]
    ledger = runs[code]["ressources"]
    for j, expected in enumerate(map(D, balances.split())):
        def net(k):
            return (sum(x["net"][j] for x in ledger if x["cle"] == k)
                    - sum(costs[k][kind][j] for kind in module.KINDS))
        near(net(key), expected)
        near(sum(net(k) for k in costs if k.startswith(code + "-")),
             -runs[code]["comptes_sectoriels"][j]["besoin"])


def test_dates_de_perception_et_promotions(inputs, runs):
    costs = inputs[1]["simulation"]["depenses_civiles"]
    for key in ("P2-04", "P2-13"):
        recette, = [x for x in runs["P2"]["ressources"] if x["cle"] == key]
        assert recette["net"][:2] == costs[key]["transferts"][:2] == [0, 0]
    corps = costs["P4-03"]
    assert corps["transferts"][:2] == [0, 0]
    for j, (effectif, jours) in enumerate([(30000, 0), (48000, 30000*5),
                                            (60000, 54000*8 + 24000*7)], 2):
        assert corps["transferts"][j] * 10**9 == 2000 * effectif
        assert corps["fonctionnement"][j] * 10**9 == 25000 * effectif + 200 * jours


def test_neutralisations_sans_changement_de_budget_direct(runs):
    effets = {k: v for r in runs.values() for k, v in r["neutralisations_2032"].items()}
    assert set(effets) == {"P1-03", "P1-05", "P1-08", "P1-18", "P2-18", "P3-12", "P3-18"}
    for k, effet in effets.items():
        if k == "P1-08":
            assert effet["montant"] == D("26.4")
            assert effet["pib_reel"] == effet["retour_po"] == effet["dette"] == 0
        else:
            assert effet["pib_reel"] < 0 and effet["retour_po"] < 0 and effet["dette"] > 0
    assert effets["P1-18"]["montant"] == D("3.802")
    assert effets["P3-18"]["montant"] == D(".8")


def test_tva_interne_exclue_meme_si_le_produit_net_est_inferieur(module, inputs):
    _, model, _, bridge = inputs
    q = model["simulation"]
    pid, = [k for k, v in q["baremes"].items() if v["code"] == "P3"]
    lignes = [r for r in module.sector_ledger(q, "P3") if r["cle"] == "P3-12"]
    rows = module.sector_budget(q, "P3", lignes, bridge["programmes"][pid], "min")
    assert rows[-1]["recettes"] == D("3.5")
    assert rows[-1]["tva_achats_publics"] == D("4.2")
    assert rows[0]["tva_achats_publics"] == 0


def test_extra_vat_is_only_a_sensitivity(module, inputs, runs):
    audit, model, programs, bridge = inputs
    model = deepcopy(model)
    for policy in model["simulation"]["baremes"].values():
        policy["tva_points"] = [1] * 5
    for result in module.simulate(audit, model, programs, bridge).values():
        first = result["chemins"]["central"][1]
        near(first["contributions_activite"]["tva"], -D(".32") * result["compte_national"][0]["tva"])
        end = result["chemins"]["central"][-1]
        assert end["effet_activite"] < result["sensibilite_tva_2032"]["effet_activite"]
        assert runs[result["code"]]["chemins"]["central"][-1]["financement"] == 0


def test_nominal_assets_without_unfunded_advance_or_deposit(runs):
    for code, target in zip(("P1", "P2", "P3", "P4"), (D(".4"), 4, 0, D("2.5")), strict=True):
        for j, row in enumerate(runs[code]["chemins"]["central"][1:], 1):
            sector = runs[code]["comptes_sectoriels"][j-1]
            assert sector["actifs"] == D(target) * j / 5
            assert not sector["depot"] and not row["flux_avance_courant"] and not row["flux_creances_courant"]
            near(row["ajustement_stock_flux"], sector["actifs"] * row["indice_prix"])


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
            assert a["taux_marginal_pct"] == q["oat"]["taux_marginal"] * 100 + 1
