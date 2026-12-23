#!/usr/bin/env python3
"""Simulation 2027–2032 des quatre sélections publiées.

Sans accès réseau. En entrée, les 18 manifestes, les corrections de périmètre,
les échéanciers civils et le registre des assiettes de modele-macro.json.
Les stocks sont en fin d'année. Tous les calculs précèdent l'arrondi de sortie.
"""
from __future__ import annotations

import argparse
from collections import defaultdict
from decimal import Decimal as D, ROUND_HALF_UP, localcontext

from audit_manifests import OUT, atomic_write, build_audit, encode_json, read_json, require
import passage_budgetaire as bridge

M = "modele-macro.json"
S = "scenarios-globaux.json"
YEARS = range(2028, 2033)
SHOCKS = {"central": 0, "plus50": 50, "plus100": 100}
KINDS = bridge.KINDS
ONE = D(1)
ZERO = D(0)


def rounded(x, places=8):
    """Précision de publication. Les taux effectifs de croissance sont exprimés en %."""
    if isinstance(x, D):
        return x.quantize(ONE.scaleb(-places), rounding=ROUND_HALF_UP).normalize() or ZERO
    if isinstance(x, dict):
        return {k: rounded(v, places) for k, v in x.items()}
    if isinstance(x, list):
        return [rounded(v, places) for v in x]
    return x


def base_accounts(row):
    nominal = row["depenses"] / D(row["part_depenses"])
    balance = nominal * row["solde_pib"]
    interest = nominal * row["interets_pib"]
    return dict(pib_nominal=nominal, pib_reel=nominal / row["indice_prix"],
                indice_prix=row["indice_prix"], recettes=row["depenses"] + balance,
                depenses=row["depenses"], depenses_primaires=row["depenses"] - interest,
                solde_primaire=balance + interest, interets=interest, solde=balance,
                dette=nominal * row["dette_pib"], dette_pib_pct=row["dette_pib"] * 100,
                solde_pib_pct=row["solde_pib"] * 100, deficit_pib_pct=-row["solde_pib"] * 100)


def kernels(params):
    """Réponses à un échelon permanent. An 4 interpolé entre 3 et 5."""
    q = params["reponses"]
    parts = q["parts"]
    require(q["horizons"] == [1, 2, 3, 5] and sum(parts.values()) == 1
            and min(parts.values()) > 0, "Décomposition Mésange invalide")
    out = {}
    for key in ("composite", "investissement", "transferts", "csg", "tva"):
        a, b, c, e = map(D, q[key])
        out[key] = [a, b, c, (c + e) / 2, e]
    # Les prestations en espèces sont approchées par l'impulsion d'IR de signe opposé.
    out["fonctionnement"] = [
        (z - parts["investissement"] * inv - parts["transferts"] * t) / parts["fonctionnement"]
        for z, inv, t in zip(out.pop("composite"), out["investissement"], out["transferts"], strict=True)
    ]
    return out


def impulse(path, response):
    """Convolution des variations (y compris les extinctions), jamais des niveaux répétés."""
    return sum(((value - (path[j - 1] if j else 0)) * response[len(path) - 1 - j]
                for j, value in enumerate(path)), ZERO)


def cost_of_debt(start, fixed, short, maturity, cum_roll, opening, primary, sfa, old_rate, new_rate):
    """Résoudre I = i0 × ancien + i1 × (révisé + (−SP + I + AF)/2).

    Le court terme passe une seule fois dans la poche révisée. Les dettes nouvelles
    et les refinancements paient un demi-coupon la première année puis un coupon entier.
    """
    roll = short + maturity + fixed
    require(0 <= cum_roll <= cum_roll + roll <= start and 0 <= new_rate < 1,
            "Refinancement au-delà du stock de départ ou taux invalide")
    old_average = start - cum_roll - D(roll) / 2
    new_before_interest = opening - old_average + D(sfa - primary) / 2
    require(new_before_interest >= 0, "Extinction de la poche de dette à taux révisé")
    interest = (old_average * old_rate + new_before_interest * new_rate) / (1 - new_rate / 2)
    return interest, roll, new_before_interest + interest / 2


def check_inputs(audit, model, scenarios, portfolios):
    params = model["simulation"]
    keys = params["depenses_civiles"]
    policies = params["baremes"]
    sources = {r["institution"].split(" — ")[0] for r in model["sources"]}
    require(len(sources) == len(model["sources"]), "Identifiants de sources dupliqués")
    for item in params.values():
        if isinstance(item, dict) and "sources" in item:
            require(item["sources"] and set(item["sources"]) <= sources, "Référence macro inconnue")
    require(set(policies) == set(portfolios), "Barème manquant ou surnuméraire")
    require({p["code"] for p in policies.values()} == {"P1", "P2", "P3", "P4"}, "Codes incohérents")
    expected = {}
    primary_cost = {}
    rules = {r["id"]: r for r in model["corrections"]}
    for p in scenarios["programmes"]:
        pid = p["id"]
        code = policies[pid]["code"]
        for field in ("activite_points", "tva_points", "sous_indexation_points"):
            seq = policies[pid][field]
            require(len(seq) == 5 and min(seq) >= 0, f"{pid} · barème {field} invalide")
        for choice in p["choix"]:
            vid = choice["variante_id"]
            key = code + "-" + choice["theme_id"][:2]
            require(key in keys and vid == keys[key]["variante"], f"{key} · variante civile erronée")
            budget = audit["variantes"][vid]["budget"]
            expected[key] = budget["recettes"]["central"]
            primary_cost[key] = budget["depenses"]["central"]
            for corr in portfolios[pid]["corrections"]:
                if vid in rules[corr]["variantes_requises"]:
                    require(rules[corr]["variantes_requises"] == [vid], "Affecter le reclassement partagé")
                    expected[key] += rules[corr]["delta_recettes"]["central"]
                    primary_cost[key] += rules[corr]["delta_depenses"]["central"]
    require(len(keys) == 72 and keys.keys() == expected.keys(), "Périmètre des échéanciers civils")
    for key, row in keys.items():
        require(row["calcul"] and set(row["hors_demande"]) <= set(KINDS), f"{key} · ventilation")
        for kind in KINDS:
            prof = row[kind]
            skip = row["hors_demande"].get(kind, [0] * 5)
            require(len(prof) == len(skip) == 5 and all(0 <= s <= v for v, s in zip(prof, skip)),
                    f"{key} · dépense civile ou exclusion invalide")
    seen = set()
    for line in params["assiettes"]:
        key, label, kind = line["cle"], line["nom"], line["nature"]
        require(key in expected and (key, label) not in seen and label.strip(), f"{key} · recette répétée")
        seen.add((key, label))
        require(kind in ("recette", "perte", "economie")
                and line["sources"] and set(line["sources"]) <= sources
                and all(line[k].strip() for k in ("justification", "calcul", "condition", "unite")),
                f"{key} · assiette ou preuve manquante")
        dependent = line.get("role") in ("cfe", "electrique")
        shares = line.get("retention", [])
        require(len(line["profil"]) == 5 and min(line["profil"]) >= 0
                and ((dependent and not shares and kind == "perte")
                     or (not dependent and len(shares) == 3 and 0 <= min(shares) and max(shares) <= 1)),
                f"{key} · taux ou profil incohérent")
        sign = -1 if kind == "perte" else 1
        require(line["assiette"] >= 0 and line["coefficient"] * sign >= 0
                and line["manifeste"] * sign >= 0, f"{key} · signe incorrect")
        if kind == "economie":
            require(line["poste"] in ("fonctionnement", "transferts"), f"{key} · poste de dépense")
            primary_cost[key] += line["manifeste"]
        else:
            expected[key] -= line["manifeste"]
            if line.get("dividende"):
                primary_cost[key] -= line["manifeste"]
    for key, delta in expected.items():
        require(delta == 0, f"{key} · écart de recettes au manifeste après reclassement {delta}")
    # Reconstituer la dépense brute avant économies et avant restitution de l'accise.
    for key, amount in primary_cost.items():
        row = keys[key]
        total = sum(row[k][-1] for k in KINDS)
        require(total == amount + row.get("ecart_calendrier_2032", 0),
                f"{key} · écart de dépenses inexpliqué entre l'annuité et 2032")
    linked = [x for x in params["assiettes"] if x.get("dividende")]
    require(len(linked) == 2 and all(x["cle"] == "P2-01" and x["nature"] == "recette" for x in linked)
            and sum(x["manifeste"] for x in linked) == D("2.02"), "Droits carbone incohérents")
    require(len(params["priorites"]) == 105, "Les 105 conditions doivent être classées")


def line_template(key, name, nature, calc, justif, gate, sources):
    return dict(cle=key, nom=name, nature=nature, calcul=calc, justification=justif, condition=gate,
                sources=sources, statique=[], min=[], net=[], max=[])


def sector_ledger(params, code):
    """Réévaluer chaque flux à sa propre assiette. Les économies restent des moindres dépenses."""
    result = []
    for r in params["assiettes"]:
        if not r["cle"].startswith(code + "-"):
            continue
        row = line_template(r["cle"], r["nom"], r["nature"], r["calcul"], r["justification"],
                            r["condition"], r["sources"])
        for attr in ("manifeste", "dividende", "poste", "role"):
            if attr in r:
                row[attr] = r[attr]
        for load in r["profil"]:
            amount = D(r["assiette"]) * r["coefficient"] * load
            row["statique"].append(amount)
            if "retention" not in r:
                continue  # écrêtement sur l'encaissement effectif par p2_controls
            net = [amount * c for c in r["retention"]]
            require(sorted(net) == net, f"{r['cle']} · rendement bas/central/haut inversé")
            for name, value in zip(("min", "net", "max"), net, strict=True):
                row[name].append(value)
        result.append(row)
    return result


def limits_training(rules, credit, ongoing=ZERO):
    """Places finançables hors frais d'amorçage, après couverture prioritaire des droits ouverts."""
    def unit(hours, allowance):
        return (rules["cout_suivi"] + rules["part_formation"] * hours * rules["tarif_horaire"]
                + rules["part_indemnisee"] * allowance)

    room = max(ZERO, min(credit, rules["seuil_reconversion"]) - ongoing)
    out = {}
    for case, hours, allowance in (
        ("base", rules["duree"], rules["complement"]),
        ("relais_haut", rules["duree"], rules["complement_haut"]),
        ("long", rules["duree_haute"], rules["complement_haut"]),
    ):
        cost = unit(hours, allowance)
        out[case] = {"cout": cost, "places": int(room * 10**9 // cost)}
    return out


def p2_controls(params, ledger):
    """D003, D034, D066. L'écrêtement intervient sur les assiettes de chaque état joint."""
    rules = params["regles_p2"]
    flows = params["depenses_civiles"]
    keyed = {x["role"]: x for x in ledger if "role" in x}
    require(len(keyed) == sum("role" in x for x in ledger) == 5,
            "P2 · champs de liquidation incomplets ou répétés")
    electric, cfe = keyed["electrique"], keyed["cfe"]
    # Pour la lecture du tableau d'assiettes, les fourchettes individuelles sont
    # ordonnées. Le compte agrégé conserve la dépendance au produit réellement perçu.
    states = ("min", "net", "max")
    for item in (electric, cfe):
        item["par_etat"] = {state: [] for state in states}
    rate = params["oat"]["taux_marginal"] + D(rules["reserve_taux_pb"]) / 10000
    output = {state: [] for state in states}

    def expense(key, j):
        return sum(flows[key][k][j] for k in KINDS)

    for j, year in enumerate(YEARS):
        pilot = expense("P2-01", j)
        overhead = rules["amorcage_reconversion"] if not j else ZERO
        training = expense("P2-06", j) - overhead
        limits = limits_training(rules, training)
        require(limits["base"]["places"] == rules["parcours"][j], "P2 · volume au crédit D034")
        lodging = expense("P2-12", j)
        for state in states:
            dividend = sum(x[state][j] for x in ledger if x.get("dividende"))
            freight = keyed["fret"][state][j]
            losses = -sum(x[state][j] for x in ledger if x["cle"] == "P2-01"
                          and x["nature"] == "perte" and x is not electric)
            # Plafond de décision au coût sur stock plein. Seul le portefeuille
            # national constate des intérêts. Aucun débit primaire de la réserve.
            allowance = rate * dividend / 4
            costs = pilot + losses + allowance
            limit = min(rules["plafond_electrique"], -electric["statique"][j])
            discount = max(ZERO, min(limit, freight - costs))
            test_freight = freight * rules["test_fret"] / rules["volume_fret"]
            vat = keyed["hebergement"][state][j]
            allowed = min(rules["plafond_cfe"], -cfe["statique"][j])
            relief = max(ZERO, min(allowed, vat - lodging)) if year >= rules["ouverture_cfe"] else ZERO
            electric["par_etat"][state].append(-discount)
            cfe["par_etat"][state].append(-relief)
            output[state].append(dict(
                annee=year, fret=freight, erosion=losses, gestion_pilote=pilot, encours=dividend / 4,
                portage_reserve=allowance, baisse_electrique=discount, credit_primaire=pilot + losses + discount - freight,
                manque=max(ZERO, costs - freight), fret_reduit=test_freight, manque_fret_reduit=max(ZERO, costs - test_freight),
                cout_hebergement=lodging, tva_hebergement=vat, cfe=relief, solde_hebergement=vat - lodging - relief,
                amorcage=overhead, parcours=training, admissions=limits,
                perte_is=-keyed["is_reconversion"][state][j]))
    for item in (electric, cfe):
        series = item["par_etat"]
        item["net"] = series["net"]
        for key, reducer in [("min", min), ("max", max)]:
            item[key] = [reducer(values) for values in zip(*series.values(), strict=True)]
    return output


def national_ledger(params, policy):
    """Le rendement net inclut les interactions directes, avant l'effet du PIB sur les prélèvements."""
    c, v, r = (params[k] for k in ("csg", "tva", "retraites"))
    code = policy["code"]
    price = ONE + params["base"]["hausse_prix_2026"]
    base = c["point_total"] * c["part_activite"] * price * 100
    csg = line_template(code + "-CSG", "Contribution sur les revenus d’activité", "recette",
        "Point de CSG d’activité 2025 × déflateur 2026 × points votés. Supplément non déductible, hors pensions et capital.",
        "L’assiette déclarée réagit à la baisse du revenu marginal conservé. On déduit aussi la perte sur les prélèvements antérieurs. La réponse de l’IR n’est qu’un repère.",
        "PLFSS et coordination en loi de finances. Contrôle Urssaf des exonérations, du recouvrement et du cumul avec les contributions des employeurs.", c["sources"])
    vat = line_template(code + "-TVA", "TVA au taux normal", "recette",
        "Point 2025 net des achats publics × déflateur 2026 × hausse du taux normal. Les nouvelles bases de l’hébergement et des travaux ne rapportent ici aucun point additionnel.",
        "Le gain consolidé retranche l’indexation des revenus et prestations après retour de cotisations. La contraction générale de la consommation passe ensuite par le PIB.",
        "Loi de finances. Contrôler prix, mix de produits, dépenses publiques et droits indexés. Pas de hausse des taux réduits dans cette ligne.", v["sources"])
    pens = line_template(code + "-RET", "Revalorisation des pensions de base", "economie",
        "Branche vieillesse des régimes obligatoires de base. 3 Md€ par point l’année d’entrée, puis érosion par remplacement des cohortes. Hors complémentaires.",
        "Dérogation comparable à celle de 2019. Le coût d’une protection des petites pensions et la perte d’IR et de contributions diminuent l’économie brute.",
        "PLFSS et crédits des pensions de l’État. Garantie de non-baisse nominale, droits liquidés et complément compensateur à microsimuler avant chaque vote.", r["sources"])
    effects = {k: [] for k in ("min", "net", "max")}
    for j in range(5):
        rate = D(policy["activite_points"][j]) / 100
        levy = D(policy["tva_points"][j])
        require(0 <= rate < 1 - c["taux_marginal_test"], "Supplément de CSG excessif")
        csg["statique"].append(rate * base)
        vat["statique"].append(v["point_net"] * price * levy)
        # Chaque minoration est plafonnée par le montant de la revalorisation de référence.
        gross = ZERO
        for k in range(j + 1):
            discount = min(policy["sous_indexation_points"][k], r["revalorisations_pct"][k])
            unit = r["point_2026"] - (D(r["point_2026"]) - r["point_an6"]) * max(j - k - 2, 0) / 3
            gross += unit * discount
        pens["statique"].append(gross)
        for pos, name in enumerate(("min", "net", "max")):
            tau = c["taux_marginal_test"]
            share = (1 - rate / (1 - tau)) ** c["elasticites"][pos]
            csg_net = base * c["realisation"][pos] * ((tau + rate) * share - tau)
            factor = levy * price * v["part_repercutee"][pos] / v["transmission_etude"] / v["choc_etude_points"]
            indexation = factor * v["coute_revalorisations"]
            rebound = factor * v["retours_sociaux"]
            vat_net = vat["statique"][j] + rebound - indexation
            saving = gross * (1 - r["part_compensee"][pos])
            lost = saving * r["perte_fiscale"][pos]
            pens_net = saving - lost
            csg[name].append(csg_net)
            vat[name].append(vat_net)
            pens[name].append(pens_net)
            effects[name].append(dict(csg=csg_net, tva=vat["statique"][j], tva_nette=vat_net,
                tva_apu=(v["point_brut"] - v["point_net"]) * price * levy,
                revalorisations=indexation, retours_sociaux=rebound,
                moindre_depense=saving, perte_prelevements=lost, retraites_nettes=pens_net,
                rendement=csg_net + vat_net + pens_net))
    for tax in (csg, vat, pens):
        for lo, mid, hi, gross in zip(*(tax[k] for k in ("min", "net", "max", "statique")), strict=True):
            require(0 <= lo <= mid <= hi <= gross, f"{tax['cle']} · rendement hors bornes")
    return [csg, vat, pens], effects


def sector_budget(params, code, ledger, policy, level):
    """Les échéanciers primaires portent le coût brut. Un seul retrait pour chaque économie."""
    assets = policy["actifs_financiers"]
    # La série historique de dépôt des offices provenait de loyers nets.
    # Les loyers sont écartés dans tous les cas civils, sans dépôt sur emprunt.
    deposits = [ZERO] * 5
    require(not any(any(x[level]) for x in ledger if x.get("role") == "loyer_office"),
            "Réexaminer le dépôt des offices en présence de loyers")
    advance = ZERO
    repayments = []
    output = []
    for j in range(5):
        spends = dict.fromkeys(KINDS, ZERO)
        excluded = dict.fromkeys(KINDS, ZERO)
        for key, r in params["depenses_civiles"].items():
            if key.startswith(code + "-"):
                for k in KINDS:
                    spends[k] += r[k][j]
                    excluded[k] += r["hors_demande"].get(k, [0] * 5)[j]
        receipts = dividend = deferred = loss = savings = ZERO
        for line in ledger:
            value = line.get("par_etat", line)[level][j]
            if line["nature"] == "economie":
                spends[line["poste"]] -= value
                savings += value
                continue
            receipts += value
            if line.get("dividende"):
                dividend += value
            if line["nature"] == "perte":
                loss += value
            if line["cle"] == "P4-12" and line["nature"] == "recette":
                deferred += value / 4
        spends["transferts"] += dividend
        change_claims = deferred - sum(repayments, ZERO)
        repayments.append(deferred / 5)
        change_advance = dividend / 4 - advance
        advance = dividend / 4
        adjustment = assets[j] + change_advance + change_claims + deposits[j]
        output.append(dict(annee=2028 + j, **spends, hors_demande=excluded,
            depenses=sum(spends.values()), recettes=receipts, pertes=loss, economies=savings,
            besoin=sum(spends.values()) - receipts, dividende=dividend,
            actifs=assets[j], depot=deposits[j], encours_avance=advance, nouveaux_differes=deferred,
            variation_avance=change_advance, variation_creances=change_claims, hors_solde=adjustment))
    return output


def annual_budget(sector, national, with_sectors=True, with_cover=True):
    """Flux supplémentaires en euros 2026. Aucune recette d'équilibrage ni produit d'emprunt."""
    rows = []
    for s, n in zip(sector, national, strict=True):
        if not with_sectors:
            s = {k: (dict.fromkeys(KINDS, ZERO) if k == "hors_demande" else ZERO) for k in s}
        if not with_cover:
            n = dict.fromkeys(n, ZERO)
        receipts = s["recettes"] + n["csg"] + n["tva"] + n["retours_sociaux"] - n["perte_prelevements"]
        spending = s["depenses"] + n["revalorisations"] - n["moindre_depense"]
        require(abs(receipts - spending - (n["rendement"] - s["besoin"])) < D("1e-18"),
                "Les mesures ne se réconcilient pas avec le solde primaire")
        demand = {k: s[k] - s["hors_demande"][k] for k in KINDS}
        demand["transferts"] -= s["recettes"] + n["retraites_nettes"]
        demand["csg"] = -n["csg"]
        # Mésange normalise le choc avant les interactions sur les revenus.
        demand["tva"] = -n["tva"]
        # Prudence UE : aucun crédit pour une nouvelle ressource sectorielle incertaine.
        # Ni l'indexation, ni les retours automatiques ne sont des hausses de taux.
        drm = n["csg"] + n["tva"] + s["pertes"]
        sector_gross = s["recettes"] - s["pertes"]
        rows.append(dict(recettes=receipts, depenses=spending, drm=drm, autres_produits=sector_gross, demande=demand,
                         achats_actifs=s["actifs"] + s["depot"], avance=s["encours_avance"],
                         differes=s["nouveaux_differes"], besoin=s["besoin"], national=n["rendement"]))
    return rows


def eu_path(eu, year, prev_net, prev_measures, prev_extra, prev_gap, trend, price, budget):
    """Écran de risque en variation, distinct du compte de contrôle tenu par la Commission."""
    level = eu["primaire_nationale_2027"] * trend + price * budget["depenses"]
    delta = price * (budget["drm"] - prev_measures)
    growth = 100 * (level - prev_net - delta) / prev_net
    inclusive = growth - 100 * price * (budget["autres_produits"] - prev_extra) / prev_net
    cap = eu["plafonds_pct"].get(str(year))
    gap = (growth - cap) * prev_net / 100 if cap is not None else None
    return dict(primaire_nationale=level, mesures_recettes_incrementales=delta,
                variation_nette_pct=growth, plafond_pct=cap, ecart_annuel=gap,
                variation_avec_tous_produits_pct=inclusive,
                repere_indicatif_pct=eu["reperes_pct"].get(str(year)),
                ecart_cumule=prev_gap + gap if gap is not None else None)


def trajectory(params, budget, bps=0, amplitude=ONE):
    base, oat, eu = (params[k] for k in ("base", "oat", "europe"))
    require(bps in SHOCKS.values() and len(budget) == 5, "Stress ou horizon inconnu")
    start = base_accounts(base["2027"])
    previous = base_accounts(base["2026"])
    debt = start["dette"]
    price = start["indice_prix"]
    origin = debt
    book_rate = 2 * start["interets"] / (previous["dette"] + origin)
    marginal = oat["taux_marginal"] + D(bps) / 10000
    maturity = oat["duree_ans"] + D(oat["jours"]) / 365
    rest = (origin - oat["encours_aft"]) / maturity
    require(oat["encours_aft"] <= origin and sum(oat["echeances"]) + oat["court_terme"]
            <= oat["encours_aft"] and maturity > 5, "Stock et profil de maturité incompatibles")
    require(len(oat["echeances"]) == len(base["croissance_reelle"]) == len(base["deflateur"]) == 5,
            "Profil de tendance ou de taux incomplet")
    initial_sfa = debt - previous["dette"] + start["solde"]
    net_base = eu["primaire_nationale_2027"]
    gap = eu["ecart_cumule_2027"]
    paths = [dict(annee=2027, **start, ajustement_stock_flux=initial_sfa,
        croissance_reelle_pct=100 * (start["pib_reel"] / previous["pib_reel"] - ONE),
        pib_tendanciel=start["pib_reel"], effet_activite=ZERO, retour_po=ZERO,
        mesures_recettes=ZERO, mesures_depenses=ZERO, besoin_sectoriel=ZERO, financement=ZERO,
        marge_directe=ZERO, refinancement=ZERO, exposition_moyenne=ZERO,
        ecart_3_pct=-start["solde"] - D(".03") * start["pib_nominal"],
        ecart_stabilisation=debt - previous["dette_pib_pct"] / 100 * start["pib_nominal"],
        ue=dict(primaire_nationale=net_base, mesures_recettes_incrementales=eu["mesures_2027"],
                variation_nette_pct=eu["variation_nette_2027_pct"], plafond_pct=eu["plafonds_pct"]["2027"],
                ecart_annuel=eu["ecart_annuel_2027"], ecart_cumule=gap))]
    ytrend = start["pib_reel"]
    rolled = prev_drm = prev_extra = ZERO
    response = kernels(params)
    demand = defaultdict(list)
    previous_advance = ZERO
    repayments = []
    for j, year in enumerate(YEARS):
        q = budget[j]
        ytrend *= 1 + base["croissance_reelle"][j]
        price *= 1 + base["deflateur"][j]
        trend = ytrend * price / start["pib_nominal"]
        contrib = {}
        for kind, step in q["demande"].items():
            demand[kind].append(step)
            contrib[kind] = amplitude * impulse(demand[kind], response[kind])
        impact = sum(contrib.values())
        real = ytrend + impact
        nominal = real * price
        feedback = impact * base["2027"]["po_pib"] * base["elasticite_po"]
        receipts = start["recettes"] * trend + price * (q["recettes"] + feedback)
        spend = start["depenses_primaires"] * trend + price * q["depenses"]
        primary = receipts - spend
        # Les droits sont libellés en euros de l'exercice. Un stock reconduit
        # en volume demande aussi de financer sa variation de prix.
        advance = q["avance"] * price
        change_advance = advance - previous_advance
        previous_advance = advance
        deferred = q["differes"] * price
        change_claims = deferred - sum(repayments[-5:], ZERO)
        repayments.append(deferred / 5)
        sfa = q["achats_actifs"] * price + change_advance + change_claims
        interest, roll, exposure = cost_of_debt(origin, rest, oat["court_terme"] if not j else ZERO,
            oat["echeances"][j], rolled, debt, primary, sfa, book_rate, marginal)
        rolled += roll
        balance = primary - interest
        closing = debt - balance + sfa
        eu_row = eu_path(eu, year, net_base, prev_drm, prev_extra, gap, trend, price, q)
        prev_extra = q["autres_produits"]
        net_base, prev_drm, gap = eu_row["primaire_nationale"], q["drm"], eu_row["ecart_cumule"]
        paths.append(dict(annee=year, pib_reel=real, pib_tendanciel=ytrend, indice_prix=price,
            croissance_reelle_pct=100 * (real / paths[-1]["pib_reel"] - 1), pib_nominal=nominal,
            effet_activite=impact, contributions_activite=contrib, retour_po=feedback,
            recettes=receipts, depenses_primaires=spend, depenses=spend + interest, solde_primaire=primary,
            taux_marginal_pct=100 * marginal, interets=interest, solde=balance, dette=closing,
            ajustement_stock_flux=sfa, encours_avance_courant=advance, flux_avance_courant=change_advance,
            flux_creances_courant=change_claims, solde_pib_pct=100 * balance / nominal,
            deficit_pib_pct=-100 * balance / nominal, dette_pib_pct=100 * closing / nominal,
            refinancement=roll, exposition_moyenne=exposure, mesures_recettes=q["recettes"],
            emission_nette=closing - debt, taux_apparent_pct=100 * interest / debt,
            besoin_brut_long=closing - debt + rest + oat["echeances"][j],
            mesures_depenses=q["depenses"], besoin_sectoriel=q["besoin"], financement=q["national"],
            marge_directe=q["national"] - q["besoin"], ecart_3_pct=-balance - D(".03") * nominal,
            ecart_stabilisation=closing - debt * nominal / paths[-1]["pib_nominal"], ue=eu_row))
        debt = closing
    return paths


def scenario(params, program, bridge_inputs, legacy):
    pid = program["id"]
    policy = params["baremes"][pid]
    code = policy["code"]
    ledger = sector_ledger(params, code)
    if code in ("P1", "P2"):
        row = params["depenses_civiles"][{"P1": "P1-05", "P2": "P2-01"}[code]]
        require(row["ecart_calendrier_2032"] == -bridge_inputs["interets_deja_comptes"][-1],
                f"{code} · vérifier la neutralisation des intérêts sectoriels")
    decisions = p2_controls(params, ledger) if code == "P2" else {}
    national, effects = national_ledger(params, policy)
    sector = {level: sector_budget(params, code, ledger, bridge_inputs, level)
              for level in ("min", "net", "max")}
    accounts = {level: annual_budget(sector[level], effects[level]) for level in sector}
    paths = {name: trajectory(params, accounts["net"], bps) for name, bps in SHOCKS.items()}
    for name in paths:
        for x, center in zip(paths[name], paths["central"], strict=True):
            x["surcout_oat"] = x["interets"] - center["interets"]
    central = paths["central"]
    no_policies = trajectory(params, annual_budget(sector["net"], effects["net"], False, False))
    no_new_taxes = trajectory(params, annual_budget(sector["net"], effects["net"], True, False))
    conservative = trajectory(params, accounts["min"], 100)
    upside = trajectory(params, accounts["max"])
    # En cas d'absence de base vérifiable, provisions et moindres recettes subsistent.
    # Le dividende, son avance et les droits différés s'éteignent avec leur assiette.
    floor = []
    for x in ledger:
        entry = dict(x)
        entry.pop("par_etat", None)  # droits déjà liquidés, même si les encaissements échouent
        if entry["nature"] != "perte":
            entry["net"] = [ZERO] * 5
        floor.append(entry)
    residual = sector_budget(params, code, floor, bridge_inputs, "net")
    residual_budget = annual_budget(residual, effects["min"])
    no_sector_gains = trajectory(params, residual_budget, 100)
    # Surcoût subi après engagement. Aucune livraison et aucune demande réelle
    # supplémentaire. Le volume initial des droits et les pertes sont maintenus.
    rate = params["surcout_reel_fi"]
    require(ZERO < rate < ONE, "Surcoût de réalisation hors plage")
    joint = []
    for amount, row in zip(residual, residual_budget, strict=True):
        overrun = rate * (amount["fonctionnement"] + amount["investissement"])
        joint.append({**row, "depenses": row["depenses"] + overrun, "besoin": row["besoin"] + overrun})
    combined = trajectory(params, joint, 100)
    # Convention alternative : prendre l'impulsion de TVA après effets d'indexation.
    after_index = [{**row, "demande": {**row["demande"], "tva": -nat["tva_nette"]}}
                   for row, nat in zip(accounts["net"], effects["net"], strict=True)]
    alt = trajectory(params, after_index)[-1]
    strong_response = trajectory(params, accounts["net"], amplitude=D("1.25"))
    weak_response = trajectory(params, accounts["net"], amplitude=D(".75"))
    # Même taux de marché et même calendrier national pour isoler le coût des 18 choix.
    national_only = trajectory(params, annual_budget(sector["net"], effects["net"], False, True))
    targets = []
    for j, row in enumerate(legacy["trajectoire"], 1):
        a, b = central[j], no_policies[j]
        price = a["indice_prix"]
        # L'ancien objectif de déficit omettait l'emprunt d'investissement sectoriel.
        target_balance = -a["pib_nominal"] * row["deficit_cible"] / 100 - row["emprunt"] * price
        targets.append(dict(annee=a["annee"], effort_h=row["effort"], cible_dette_pct=row["dette"],
            cible_deficit_hors_emprunt_pct=row["deficit_cible"], emprunt_sectoriel=row["emprunt"],
            marge_sur_h=a["marge_directe"] - row["effort"],
            charge_sectorielle_nette=(national_only[j]["solde"] - a["solde"]) / price,
            cout_interets_incremental=(a["interets"] - b["interets"]) / price,
            ecart_cible_recalcule=(target_balance - a["solde"]) / price,
            gain_solde_complet=(a["solde"] - b["solde"]) / price))
    return rounded(dict(code=code, arbitrage=policy["arbitrage"], chemins=paths,
        controles_p2=decisions, sensibilite_tva_2032={
            k: alt[k] for k in ("effet_activite", "retour_po", "dette_pib_pct")},
        ressources=national + ledger, comptes_sectoriels=sector["net"], compte_national=effects["net"],
        comparaison_cibles=targets, temoin=no_policies, sans_couverture=no_new_taxes,
        prudent=conservative, favorable=upside, sans_produits_sectoriels=no_sector_gains,
        choc_combine=combined,
        sensibilite_multiplicateurs={
            "reponse_75": [x["dette_pib_pct"] for x in weak_response],
            "reponse_125": [x["dette_pib_pct"] for x in strong_response]}))


def simulate(audit, model, scenarios, inputs):
    """Indépendant des résultats publiés, qui sont comparés seulement à la vérification."""
    with localcontext() as ctx:
        ctx.prec = 34
        totals = bridge.compute(audit, model, scenarios, inputs, check_calendar=False)
        check_inputs(audit, model, scenarios, totals)
        return {p["id"]: scenario(model["simulation"], p, inputs["programmes"][p["id"]], totals[p["id"]])
                for p in scenarios["programmes"]}


def summary(results):
    """Série compacte du modèle. La totalité des lignes est conservée dans chaque scénario."""
    columns = ("annee", "pib_reel", "pib_nominal", "recettes", "depenses", "solde_primaire",
               "interets", "solde", "deficit_pib_pct", "dette", "dette_pib_pct", "surcout_oat")
    return {pid: {shock: [{k: row[k] for k in columns} for row in seq]
                  for shock, seq in item["chemins"].items()} for pid, item in results.items()}


def verify(audit, model, scenarios, inputs):
    results = simulate(audit, model, scenarios, inputs)
    require(model["simulation"].get("trajectoires") == summary(results),
            "Trajectoires du modèle périmées")
    for program in scenarios["programmes"]:
        pid = program["id"]
        require(program.get("simulation") == results[pid], f"{pid} · simulation publiée périmée")
        for t, x in zip(program["calendrier"], results[pid]["chemins"]["central"][1:], strict=True):
            require(t["dette_pib_pct"] == rounded(x["dette_pib_pct"], 2),
                    f"{pid} · dette au calendrier incohérente")
    return results


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--export", type=str, metavar="FICHIER",
                        help="Produire les résultats JSON seuls, sans modifier la publication.")
    args = parser.parse_args()
    inputs = (build_audit(), read_json(OUT / M), read_json(OUT / S), read_json(OUT / bridge.BRIDGE))
    if args.export:
        from pathlib import Path
        target = Path(args.export).resolve()
        require(target.suffix == ".json" and not target.exists(), "Choisir un nouveau fichier .json")
        results = simulate(*inputs)
        atomic_write(target, encode_json(results))
    else:
        results = verify(*inputs)
    for pid, row in results.items():
        end = [p[-1]["dette_pib_pct"] for p in row["chemins"].values()]
        print(f"{pid} · dette 2032 en % du PIB (central, +50, +100 pb) "
              + " / ".join(bridge.fr(v, 2) for v in end))


if __name__ == "__main__":
    main()
