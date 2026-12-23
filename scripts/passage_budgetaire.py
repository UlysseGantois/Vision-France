"""Rejouer les anciens objectifs conditionnels H et les ventilations en euros 2026.

Les cibles, le profil des décaissements et les hypothèses figurent dans
ventilation-programmes.json. Les dépenses et recettes viennent des manifestes.
L’annexe n'attribue aucune recette au simple retour de croissance.
"""
from decimal import Decimal as D, ROUND_HALF_UP

from audit_manifests import FLOWS, OUT, build_audit, read_json, require

BRIDGE = "ventilation-programmes.json"
ANNEX = "## Annexe de rapprochement des quatre programmes"
KINDS = ("fonctionnement", "investissement", "transferts")
ONE = D(1)


def fr(n, places=None):
    value = D(n)
    if places is not None:
        value = value.quantize(ONE.scaleb(-places), rounding=ROUND_HALF_UP)
    text = format(value, "f")
    if places is None and "." in text:
        text = text.rstrip("0").rstrip(".")
    return text.replace(".", ",").replace("-", "−")


def profile(inputs, policy):
    """Ratios en points de PIB. Variation des créances après remboursement des cohortes passées."""
    require(0 < inputs["part_depense_pib"] and inputs["depense_2027"] > 0, "Base de PIB invalide")
    require(min(inputs[k] for k in ("deflateur", "deflateur_2027", "croissance_reelle")) > -1,
            "Facteur de prix ou de volume invalide")
    price = ONE + inputs["deflateur_2027"]
    g = (ONE + inputs["croissance_reelle"]) * (ONE + inputs["deflateur"])
    y = inputs["depense_2027"] / inputs["part_depense_pib"] / price
    goal = inherited = inputs["dette_depart"]
    stock = D(0)
    repayments = []
    timeline = []
    for t, (rate, deficit, advance, assets, borrowing, reserve, paid) in enumerate(zip(
            inputs["taux_apparents"], policy["deficit_cible"], policy["encours_avance"],
            policy["actifs_financiers"], policy["emprunt_investissement"],
            policy["depot_tresorerie"], policy["interets_deja_comptes"], strict=True), 1):
        require(advance >= 0 and paid >= 0, "Encours ou intérêts sectoriels négatifs")
        y *= ONE + inputs["croissance_reelle"]
        price *= ONE + inputs["deflateur"]
        new_claims = D(policy["droits_differes_regime"]) * t / 5
        delta_claims = new_claims - sum(repayments, D(0))
        repayments.append(new_claims / 5)
        off_balance = assets + advance - stock + delta_claims + reserve
        stock = advance
        added = 100 * (off_balance + borrowing) / y
        residual = inputs["deficit_primaire_initial"] - 100 * paid / y
        effort = residual + rate * goal / g - deficit
        goal = goal / g + deficit + added
        inherited = inherited * (ONE + rate) / g + residual + added
        surcharge = inputs["refinancement"] * inputs["choc_taux"] * (t - D("0.5")) / price
        timeline.append(dict(annee=2027 + t, pib=y, deficit_cible=deficit,
                             effort=effort * y / 100, effort_points=effort, dette=goal,
                             sans_effort=inherited, hors_solde=off_balance, emprunt=borrowing,
                             variation_creances=delta_claims, surcout_taux=surcharge,
                             depot=reserve, interets_sectoriels=paid))
    require(len(timeline) == 5, "Calendrier de financement incomplet")
    return timeline


def activity(inputs, values, receipts, policy):
    """Sensibilités de demande à un an. Aucun effet de retour dans le solde de référence."""
    excluded = policy["hors_demande"]
    f, i, t = (values[k] - excluded[k] for k in KINDS)
    net = t - receipts
    response = []
    for q, mf, mi, mc, saving in zip(*(inputs[k] for k in (
            "capacite", "imports_f", "imports_i", "imports_c", "epargne")), strict=True):
        require(all(0 <= x <= 1 for x in (q, mf, mi, mc, saving)),
                "Taux de transmission hors intervalle")
        direct = (ONE - mf) * f
        capital = D("1.31") / D("0.80") * (ONE - mi) * i
        consumption = (ONE - saving) * (ONE - mc) * net
        gain = q * (D("1.25") * (direct + consumption) + capital)
        imports = mf * f + mi * i + mc * (ONE - saving) * net
        response.append({"activite": gain, "importations": imports})
    require(len(response) == 3, "Trois sensibilités requises")
    return response


def compute(audit, macro, scenarios, bridge, *, check_calendar=True):
    splits = bridge["ventilation"]
    rules = {c["id"]: c for c in macro["corrections"]}
    require(len(rules) == len(macro["corrections"]), "Identifiant de correction répété")
    require(splits.keys() == audit["variantes"].keys(), "Ventilation sectorielle incomplète")
    require(bridge["reclassements"].keys() == rules.keys(), "Périmètre des corrections divergent")
    for key, row in splits.items():
        total = sum(row[k] for k in KINDS)
        require(total == audit["variantes"][key]["budget"]["depenses"]["central"],
                f"{key} — fonctionnement, investissement et transferts incohérents")
        require(bool(row["justification"].strip()), f"{key} — détail de ventilation absent")
    for key, row in bridge["reclassements"].items():
        rule = rules[key]
        if rule["motif"] == "perimetre_sec":
            changes = rule["delta_depenses"], rule["delta_recettes"]
            for d, r in (("min", "max"), ("central", "central"), ("max", "min")):
                require(changes[0][d] == changes[1][r],
                        f"{key} — le reclassement modifie le solde croisé")
        require(sum(row[k] for k in KINDS) == rules[key]["delta_depenses"]["central"],
                f"{key} — reclassement central incohérent")
    require(bridge["programmes"].keys() == {p["id"] for p in scenarios["programmes"]},
            "Programmes et hypothèses de financement divergents")
    results = {}
    for program in scenarios["programmes"]:
        pid = program["id"]
        selected = [c["variante_id"] for c in program["choix"]]
        require(len(selected) == len(audit["themes"])
                and {audit["variantes"][k]["theme_id"] for k in selected} == set(audit["themes"]),
                f"{pid} — sélection incomplète ou thème répété")
        active = [k for k, r in rules.items() if set(r["variantes_requises"]) <= set(selected)]
        require(active == program["corrections_appliquees"], f"{pid} — correction omise ou répétée")
        raw, delta = {}, {}
        budget = program["budget"]
        for flow in FLOWS:
            raw[flow] = sum(audit["variantes"][k]["budget"][flow]["central"] for k in selected)
            delta[flow] = sum(rules[k]["delta_" + flow]["central"] for k in active)
            require(raw[flow] + delta[flow] == budget[flow]["central"], f"{pid} — flux central divergent")
        amounts = {col: sum(splits[k][col] for k in selected)
                   + sum(bridge["reclassements"][k][col] for k in active) for col in KINDS}
        require(sum(amounts.values()) == budget["depenses"]["central"], f"{pid} — ventilation divergente")
        policy = bridge["programmes"][pid]
        path = profile(bridge["hypotheses"], policy)
        for actual, expected in zip(program["calendrier"], path, strict=True):
            target = actual.get("dette_cible_h_pct", actual["dette_pib_pct"])
            require(actual["an"] + 2027 == expected["annee"]
                    and target == expected["dette"].quantize(D("0.01"), rounding=ROUND_HALF_UP),
                    f"{pid} — dette à recalculer en {expected['annee']}")
            if check_calendar and "simulation" in program:
                row = program["simulation"]["chemins"]["central"][actual["an"]]
                require(row["annee"] == expected["annee"] and
                        actual["dette_pib_pct"] == D(row["dette_pib_pct"]).quantize(
                            D("0.01"), rounding=ROUND_HALF_UP),
                        f"{pid} — dette simulée divergente en {expected['annee']}")
        need = -budget["solde_net"]["central"]
        require(need == budget["depenses"]["central"] - budget["recettes"]["central"],
                f"{pid} — solde central divergent")
        productive = amounts["investissement"] - policy["hors_demande"]["investissement"]
        require(all(0 <= t["emprunt"] <= min(productive, max(need, 0)) for t in path),
                f"{pid} — plafond d'emprunt supérieur aux investissements ou au besoin")
        shocks = activity(bridge["hypotheses"], amounts, budget["recettes"]["central"], policy)
        results[pid] = dict(programme=program, choix=selected, corrections=active, brut=raw,
                            sensibilites=shocks, hors_demande=policy["hors_demande"],
                            delta=delta, nature=amounts, trajectoire=path, besoin=need,
                            tresorerie=need + path[-1]["hors_solde"],
                            tension=-budget["solde_net"]["min"] - need)
    return results


def annexe(audit, macro, scenarios, bridge):
    results = compute(audit, macro, scenarios, bridge)
    lines = [ANNEX, "", "**Référence des sélections et anciens objectifs H.** Les tableaux de dette "
             "ci-dessous reproduisent le test initial à croissance commune. Les taux de refinancement "
             "et le solde primaire de cette expérience ne pilotent pas la trajectoire civile révisée.", "",
             "**[Estimation ordre de grandeur]** Md€ constants 2026 par an, à cinq ans. "
             "La ventilation reprend chaque hypothèse sectorielle au centre. Les montants négatifs "
             "désignent des économies ou des pertes de recettes. Le classement économique reste "
             "soumis à l’examen des contrats, du détenteur de l’actif et du bénéficiaire final.", "",
             "F désigne le fonctionnement, I les investissements publics et T les transferts. "
             "Les corrections apparaissent après les 18 lignes brutes. Les colonnes D et R "
             "donnent les dépenses et les recettes. Le besoin avant couverture est D − R.", ""]
    for r in results.values():
        p = r["programme"]
        lines += [f"### {p['nom']}", "",
                  "| Thème ou correction | F | I | T | D | R | Justification |",
                  "|---|---:|---:|---:|---:|---:|---|"]
        for vid in r["choix"]:
            data = audit["variantes"][vid]
            values = bridge["ventilation"][vid]
            label = data["theme_id"][:2] + " · " + data["nom"]
            cells = [fr(values[k]) for k in KINDS] + [fr(data["budget"][f]["central"]) for f in FLOWS]
            lines.append(f"| {label} | " + " | ".join(cells) + f" | {values['justification']} |")
        for rule in macro["corrections"]:
            if rule["id"] in r["corrections"]:
                values = bridge["reclassements"][rule["id"]]
                cells = [fr(values[k]) for k in KINDS] + [fr(rule["delta_" + f]["central"]) for f in FLOWS]
                lines.append(f"| {rule['id']} | " + " | ".join(cells) + f" | {values['justification']} |")
        totals = [fr(r["nature"][k]) for k in KINDS] + [fr(p["budget"][f]["central"]) for f in FLOWS]
        lines += ["| **Total consolidé** | " + " | ".join(totals) + " | Après corrections |", "",
                  f"Besoin sectoriel de {fr(r['besoin'])} et besoin de trésorerie de {fr(r['tresorerie'])} avant couverture. "
                  f"Le passage à la borne défavorable augmente le besoin de {fr(r['tension'])}. "
                  "Le stress de taux porte séparément sur le refinancement national.", "",
                  "| Année | PIB réel | Déficit cible hors emprunt sectoriel (% PIB) | Effort national H | "
                  "Emprunt sectoriel | Hors solde | Dette cible (% PIB) | Dette sans H (% PIB) | Surcoût de taux |",
                  "|---|---:|---:|---:|---:|---:|---:|---:|---:|"]
        for year in r["trajectoire"]:
            cells = [fr(year[k], n) for k, n in (
                ("annee", 0), ("pib", 2), ("deficit_cible", 2), ("effort", 2), ("emprunt", None),
                ("hors_solde", None), ("dette", 2), ("sans_effort", 2), ("surcout_taux", 2))]
            lines.append("| " + " | ".join(cells) + " |")
        excluded = r["hors_demande"]
        details = " / ".join(fr(excluded[k]) for k in KINDS)
        impacts = " / ".join(fr(x["activite"], 3) for x in r["sensibilites"])
        trade = fr(r["sensibilites"][1]["importations"], 3)
        lines += ["", f"Montants F / I / T exclus de l’impulsion intérieure de première année, {details}. "
                  f"{excluded['justification']} L’effet sur l’activité est de {impacts} Md€ "
                  f"selon les trois calibrages. La variation centrale des importations atteint {trade} Md€. "
                  "Ces sensibilités précèdent les mesures de couverture et ne sont pas des recettes acquises.", ""]
    return "\n".join(lines).rstrip()


def check(directory, audit, macro, scenarios, body):
    doc = read_json(directory / BRIDGE)
    expected = annexe(audit, macro, scenarios, doc)
    require(body.count(ANNEX) == 1 and body.strip().endswith(expected),
            "Annexe de rapprochement divergente des programmes")


if __name__ == "__main__":
    from check_synthese import COHERENCE, MACRO, SCENARIOS
    check(OUT, build_audit(), read_json(OUT / MACRO), read_json(OUT / SCENARIOS),
          (OUT / COHERENCE).read_text(encoding="utf-8-sig"))
    print("OK · Ventilation, corrections et échéanciers des quatre programmes rapprochés.")
