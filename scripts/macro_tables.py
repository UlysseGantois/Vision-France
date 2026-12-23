"""Tableaux publiés à partir des entrées et sorties contrôlées du simulateur."""
from collections import Counter
from decimal import Decimal as D

from audit_manifests import require
from passage_budgetaire import KINDS, fr
from simulate_macro_trajectories import YEARS, SHOCKS

REGISTER = "registre-financement.md"
LEVELS = ("critique_an1", "structurelle_an2_3", "accompagnement")
SCALE = "**[Estimation ordre de grandeur]**"
LABEL = {"recette": "Recette", "perte": "Moindre recette", "economie": "Moindre dépense"}


def line(*cells):
    return "| " + " | ".join(str(x).replace("|", "&#124;").replace("\n", " ") for x in cells) + " |"


def header(*titles):
    return [line(*titles), "|---|" + "---:|" * (len(titles) - 1)]


def numbers(row, *fields, digits=2):
    return [fr(row[k], digits) if row[k] is not None else "—" for k in fields]


def series(items, digits=3):
    return " / ".join(fr(x, digits) for x in items)


def headline(programs):
    body = [*header("Programme", "Besoin civil", "Financement direct", "Retour sur prélèvements",
                    "Déficit 2029", "Déficit 2032", "Dette 2032", "+50 pb", "+100 pb")]
    for p in programs:
        sim = p["simulation"]
        paths = sim["chemins"]
        end = paths["central"][-1]
        body.append(line(sim["code"], *numbers(end, "besoin_sectoriel", "financement", "retour_po"),
                         fr(paths["central"][2]["deficit_pib_pct"], 2), fr(end["deficit_pib_pct"], 2),
                         *(fr(paths[k][-1]["dette_pib_pct"], 2) for k in SHOCKS)))
    body += ["", "Trois premières colonnes chiffrées en Md€ 2026 pour 2032. Le besoin civil comprend les "
             "pertes et les dépenses primaires, après revue des bases. Le financement direct réunit les trois "
             "instruments nationaux nets. Les cinq dernières colonnes donnent des pourcentages du PIB. "
             "Les deux chocs de taux concernent uniquement la dette de 2032 dans ce tableau."]
    return "\n".join(body)


def paths_table(sim):
    body = [*header("Exercice", "PIB réel", "PIB courant", "Recettes", "Dépenses", "Primaire",
                    "Intérêts", "Solde", "Solde / PIB", "Dette", "Dette / PIB")]
    for x in sim["chemins"]["central"]:
        body.append(line(x["annee"], *numbers(x, "pib_reel", "pib_nominal", "recettes", "depenses",
                                             "solde_primaire", "interets", "solde", "solde_pib_pct",
                                             "dette", "dette_pib_pct")))
    return "\n".join(body)


def stress_table(sim):
    body = header("Année", "Intérêts 0", "Int. +50", "Int. +100", "Déficit 0", "Déf. +50",
                  "Déf. +100", "Dette 0", "Dette +50", "Dette +100")
    for group in zip(*(sim["chemins"][k] for k in SHOCKS), strict=True):
        body.append(line(group[0]["annee"], *(fr(x[field], 2) for field in
                         ("interets", "deficit_pib_pct", "dette_pib_pct") for x in group)))
    return "\n".join(body)


def critical_table(program):
    body = [line("Code", "Décision bloquée en 2028", "Pourquoi commencer ici", "Si la preuve manque"),
            "|---|---|---|---|"]
    for row in program["conditions_suspensives"]:
        if row["criticite"] == LEVELS[0]:
            body.append(line(row["id"], row["intitule"], row["motif_priorite"], row["si_echec"]))
    return "\n".join(body)


def p2_tables(sim):
    """Les règles d’admission et de remboursement utilisent les mêmes flux que le compte."""
    controls = sim["controles_p2"]
    central = controls["net"]
    lines = ["#### D003 · Recettes disponibles pour la baisse électrique", "",
             SCALE + " Md€ 2026. La dernière colonne teste six milliards de litres, les autres huit. "
             "Un besoin primaire négatif est une ressource réservée au portage.", "",
             *header("Année", "Fret net", "Gestion et pilote", "Pertes antérieures", "Encours", "Portage réservé",
                     "Baisse liquidable", "Besoin primaire", "Manque avec portage", "Manque à 6 Md L")]
    for r in central:
        lines.append(line(r["annee"], *numbers(r, "fret", "gestion_pilote", "erosion", "encours",
            "portage_reserve", "baisse_electrique", "credit_primaire", "manque", "manque_fret_reduit", digits=6)))
    lines += ["", "Le stock de clôture est le quart des droits. La variation de volume est en Md€ 2026. "
              "La dernière colonne donne le montant additionnel à emprunter aux prix de l’année. "
              "L’avance n’est ni une prestation supplémentaire ni une charge d’intérêts.", "",
              *header("Année", "Encours, Md€ 2026", "Variation de volume", "Indice des prix",
                      "Encours, Md€ courants", "Flux, Md€ courants")]
    for item, path in zip(sim["comptes_sectoriels"], sim["chemins"]["central"][1:], strict=True):
        lines.append(line(path["annee"], *numbers(item, "encours_avance", "variation_avance", digits=6),
                          *numbers(path, "indice_prix", "encours_avance_courant", "flux_avance_courant", digits=6)))
    lines += ["", "#### D034 · Moyens nationaux et capacité de reconversion", "",
              SCALE + " Md€ 2026. Les trois derniers plafonds sont en entrées, sans arriéré. "
              "Le contrôle déduit les engagements antérieurs avant de calculer les places.", "",
              *header("Année", "Amorçage", "Crédits de parcours", "Perte d’IS réservée", "Besoin du budget général",
                      "4 220 €", "4 600 €", "6 720 €")]
    for r in central:
        fields = ("amorcage", "parcours", "perte_is")
        lines.append(line(r["annee"], *numbers(r, *fields, digits=5), fr(sum(r[k] for k in fields), 5),
                          *(f"{r['admissions'][k]['places']:,}".replace(",", " ") for k in ("base", "relais_haut", "long"))))
    lines += ["", "#### D066 · Droit à dégrèvement de CFE", "",
              SCALE + " Md€ 2026. Pour chaque base de TVA, le dégrèvement liquidable est indiqué en positif. "
              "Le solde retranche cet allègement et les dépenses de compensation et de mise en œuvre.", "",
              *header("Année", "Dépenses", "TVA basse", "CFE", "Solde", "TVA centrale", "CFE", "Solde",
                      "TVA haute", "CFE", "Solde")]
    for j, r in enumerate(central):
        cells = [amount for key in ("min", "net", "max")
                 for amount in numbers(controls[key][j], "tva_hebergement", "cfe", "solde_hebergement", digits=6)]
        lines.append(line(r["annee"], fr(r["cout_hebergement"], 3), *cells))
    return "\n".join(lines)


def vat_test(programs):
    lines = [*header("Choix", "PIB avec choc initial", "PIB après indexation", "Retour initial",
                    "Retour après indexation", "Dette centrale", "Dette après indexation")]
    for p in programs:
        x = p["simulation"]
        base, other = x["chemins"]["central"][-1], x["sensibilite_tva_2032"]
        lines.append(line(x["code"], *(fr(row[k], 3) for k in ("effet_activite", "retour_po", "dette_pib_pct")
                                      for row in (base, other))))
    return "\n".join(lines)


def program_tables(program):
    sim = program["simulation"]
    path = sim["chemins"]["central"]
    extra = sim["comparaison_cibles"]
    lines = ["**Bouclage annuel des mesures.** Md€ 2026. La dernière colonne mesure l’amélioration du "
             "solde national face au témoin sans aucune politique nouvelle, après activité et intérêts.", "",
             *header("Année", "F", "I", "T", "Recettes sectorielles", "Besoin primaire",
                     "CSG nette", "TVA nette", "Retraites nettes", "Retour sur prélèvements", "Gain final")]
    for j, s in enumerate(sim["comptes_sectoriels"]):
        lines.append(line(s["annee"], *numbers(s, *KINDS, "recettes", "besoin", digits=3),
                          *numbers(sim["compte_national"][j], "csg", "tva_nette", "retraites_nettes", digits=3),
                          fr(path[j+1]["retour_po"], 3), fr(extra[j]["gain_solde_complet"], 3)))
    lines += ["", "**Comptes des administrations publiques.** Md€ courants, sauf PIB réel en Md€ 2026 "
              "et ratios en %. Les dépenses comprennent les intérêts. Un solde négatif indique un déficit.",
              "", paths_table(sim), "", "**Choc permanent de taux à compter de 2028.** Intérêts en Md€ courants. "
              "Déficit et dette en % du PIB. 0 désigne le taux central. Les écarts de 50 et 100 points "
              "de base portent sur la fraction refinancée et les emprunts nouveaux.", "", stress_table(sim)]
    return "\n".join(lines)


def decisions(programs):
    lines = [*header("Programme", *LEVELS, "Total")]
    counts = Counter()
    for p in programs:
        group = Counter(x["criticite"] for x in p["conditions_suspensives"])
        counts.update(group)
        lines.append(line(p["simulation"]["code"], *(group[k] for k in LEVELS), sum(group.values())))
    lines.append(line("Total", *(counts[k] for k in LEVELS), sum(counts.values())))
    return "\n".join(lines)


def civil_bridge(sim):
    lines = [*header("Année", "Besoin civil", "Marge directe", "H initial", "Marge moins H",
                     "Écart à la cible recalculé", "Plus-value de solde", "Écart à 3 %", "Écart stabilisant")]
    for q, x in zip(sim["comparaison_cibles"], sim["chemins"]["central"][1:], strict=True):
        lines.append(line(x["annee"], *numbers(x, "besoin_sectoriel", "marge_directe"),
                          *numbers(q, "effort_h", "marge_sur_h", "ecart_cible_recalcule", "gain_solde_complet"),
                          *numbers(x, "ecart_3_pct", "ecart_stabilisation")))
    return "\n".join(lines)


def eu_table(programs):
    lines = header("Programme · année", "Base avant mesures", "Δ recettes discrétionnaires",
                   "Croissance nette", "Tous produits¹", "Plafond", "Écart annuel", "Cumul")
    for p in programs:
        sim = p["simulation"]
        for x in sim["chemins"]["central"][1:]:
            r = x["ue"]
            limit = r["plafond_pct"]
            caption = (fr(limit, 1) if limit is not None else
                       ("indicatif " + fr(r["repere_indicatif_pct"], 1) if r["repere_indicatif_pct"] else "—"))
            lines.append(line(f"{sim['code']} · {x['annee']}",
                              *numbers(r, "primaire_nationale", "mesures_recettes_incrementales",
                                       "variation_nette_pct", "variation_avec_tous_produits_pct"),
                              caption, *numbers(r, "ecart_annuel", "ecart_cumule")))
    return "\n".join(lines)


def risk_table(programs):
    rows = header("Programme", "Témoin", "Sans couverture", "Central", "Rendements hauts",
                  "Bas et +100 pb", "Aucun produit sectoriel¹", "Réponse 75 %", "Réponse 125 %")
    for p in programs:
        x = p["simulation"]
        paths = [x["temoin"], x["sans_couverture"], x["chemins"]["central"],
                 x["favorable"], x["prudent"], x["sans_produits_sectoriels"]]
        rows.append(line(x["code"], *(fr(q[-1]["dette_pib_pct"], 2) for q in paths),
                         *(fr(v[-1], 2) for v in x["sensibilite_multiplicateurs"].values())))
    return "\n".join(rows)


def cost_test(programs):
    rows = header("Programme", "Surcoût 2028 à 2032", "Marge directe minimale", "Déficit 2032, % PIB",
                  "Dette 2032, % PIB", "Coût d’intérêts additionnel en 2032")
    for p in programs:
        x = p["simulation"]
        base, joint = x["sans_produits_sectoriels"], x["choc_combine"]
        delta = [j["besoin_sectoriel"] - b["besoin_sectoriel"] for b, j in zip(base[1:], joint[1:], strict=True)]
        rows.append(line(x["code"], series(delta), fr(min(j["marge_directe"] for j in joint[1:]), 3),
                         *numbers(joint[-1], "deficit_pib_pct", "dette_pib_pct"),
                         fr(joint[-1]["interets"] - base[-1]["interets"], 3)))
    return "\n".join(rows)


def source_line(row):
    return f"[{row['institution']}, {row['annee']}]({row['url']})"


def register(audit, model, programs):
    """Registre ligne par ligne, sans recopier dans le code une seconde série de montants."""
    params = model["simulation"]
    rules = {c["id"]: c for c in model["corrections"]}
    lines = ["# Registre des assiettes, des dépenses et des conditions", "",
             "Le [modèle](modele-macro.json) donne les entrées, les [quatre programmes](scenarios-globaux.json) "
             "les résultats. La [note budgétaire](coherence-budgetaire.md) documente le calcul et les abandons "
             "de financement. Une ligne comptable peut avoir plusieurs sources et un même impôt plusieurs effets. "
             "Les montants des mesures sont en milliards d’euros constants 2026.", "",
             "## Contrôle d’entrée au commit 4caaa7a", "",
             "Les 18 manifestes ont été rapprochés des 72 options sélectionnées. Pour chaque ligne, le solde "
             "central retraité est vérifié contre le budget du manifeste. Les sept corrections enlèvent le même "
             "montant de chaque côté au centre et conservent les bornes croisées. On distingue cette opération "
             "comptable de la réestimation des flux civils après examen des assiettes.", "",
             SCALE + " Le solde est signé. Le besoin de financement est positif en cas de déficit.", "",
             *header("Sélection · variante", "D brute", "R brute", "Correction", "ΔD = ΔR",
                     "D après", "R après", "Solde", "Écart au manifeste")]
    for p in programs:
        code = p["simulation"]["code"]
        for item in p["choix"]:
            vid = item["variante_id"]
            budget = audit["variantes"][vid]["budget"]
            f, r = (budget[k]["central"] for k in ("depenses", "recettes"))
            active = [rules[k] for k in p["corrections_appliquees"] if vid in rules[k]["variantes_requises"]]
            d = sum(c["delta_depenses"]["central"] for c in active)
            receipts = sum(c["delta_recettes"]["central"] for c in active)
            balance = r + receipts - f - d
            lines.append(line(f"{code}-{item['theme_id'][:2]} · {vid}", fr(f), fr(r),
                              ", ".join(c["id"] for c in active) or "—", fr(d), fr(f + d), fr(r + receipts),
                              fr(balance), fr(balance - budget["solde_net"]["central"])))
    lines += ["", "## Ordre de décision", "", decisions(programs), "",
              "Les verrous de 2028 engagent une assiette transversale, un droit ou une commande difficile à "
              "annuler. Les conditions structurelles bornent la montée en charge en 2029–2030. Les contrôles "
              "d’accompagnement valent pour chaque opérateur ou chaque dossier. La date de l’acte l’emporte "
              "dans tous les cas, y compris si un lot démarre plus tôt. Un échec suspend l’acte selon la "
              "[fiche de la dépendance](rapport-interdependances.md).", ""]
    lines += ["## De la cinquième annuité à l’exercice 2032", "",
              "À prix de 2026, G est le besoin après reclassements, avant nouvelle expertise. "
              "La colonne Dates isole les échéances et le transfert des charges d’intérêts au compte national. "
              "Les colonnes suivantes mesurent l’effet sur le besoin du changement des économies, du dividende "
              "restitué et des recettes. Un signe positif accroît le besoin. La dernière colonne se réconcilie "
              "avec le compte primaire avant les trois votes nationaux. Les arrondis portent sur l’affichage.", "",
              *header("Choix", "G", "Dates", "Économies", "Dividende", "Recettes", "Besoin civil 2032")]
    for p in programs:
        x = p["simulation"]
        totals = [D(0)] * 6
        for item in p["choix"]:
            vid = item["variante_id"]
            key = x["code"] + "-" + item["theme_id"][:2]
            amount = -audit["variantes"][vid]["budget"]["solde_net"]["central"]
            date = params["depenses_civiles"][key].get("ecart_calendrier_2032", 0)
            savings = carbon = income = D(0)
            for entry in x["ressources"]:
                if entry["cle"] != key:
                    continue
                change = entry["manifeste"] - entry["net"][-1]
                if entry["nature"] == "economie":
                    savings += change
                else:
                    income += change
                if entry.get("dividende"):
                    carbon -= change
            fields = [amount, date, savings, carbon, income]
            fields.append(sum(fields))
            totals = [a + b for a, b in zip(totals, fields, strict=True)]
            lines.append(line(key, *(fr(v, 6) for v in fields)))
        require(abs(totals[-1] - x["comptes_sectoriels"][-1]["besoin"]) < D("0.000001"),
                f"{x['code']} · passage au besoin primaire 2032 inexact")
        require(totals[0] == -p["budget"]["solde_net"]["central"], "Écart au solde sectoriel")
        lines.append(line("**" + x["code"] + "**", *(fr(v, 6) for v in totals)))
    lines += ["", "Les deux charges de portage retirées correspondent aux intérêts déjà isolés dans la "
              "[ventilation](ventilation-programmes.json). Les écarts d’installation en sécurité et la fin "
              "des aides transitoires sont explicités sous chaque profil civil.", ""]
    names = {r["cle"] + "|" + r["nom"]: r for r in params["assiettes"]}
    for p in programs:
        x = p["simulation"]
        code = x["code"]
        policy = params["baremes"][p["id"]]
        lines += [f"## {code} · {p['nom']}", "", x["arbitrage"], "",
                  "### Barèmes à voter", "", *header("Points", *YEARS),
                  line("CSG d’activité supplémentaire", *map(fr, policy["activite_points"])),
                  line("Hausse cumulée du taux normal de TVA", *map(fr, policy["tva_points"])),
                  line("Minoration annuelle de la revalorisation des pensions",
                       *map(fr, policy["sous_indexation_points"])), "",
                  "### Passage aux flux civils", "",
                  "F, I et T désignent les montants primaires en 2032 avant économies, sans les intérêts comptés "
                  "au niveau national. Les cinq colonnes datées donnent leur somme pour chaque exercice. "
                  "Le dividende P2 est ensuite ajouté pour le montant collecté. La colonne précédente des dépenses "
                  "brutes à cinq ans reste la référence pour comparer les dossiers.", "",
                  *header("Choix", "F 2032", "I 2032", "T 2032", *YEARS, "Hypothèse civile")]
        for key, row in params["depenses_civiles"].items():
            if key.startswith(code + "-"):
                flows = [sum(row[k][j] for k in KINDS) for j in range(5)]
                lines.append(line(key, *(fr(row[k][-1]) for k in KINDS),
                                  *(fr(v, 5) for v in flows), row["calcul"]))
        lines += ["", "### Rendements et pertes par année", "",
                  "Chaque profil donne le rendement net direct 2028 à 2032, avant retour global de l’activité. "
                  "Une perte reste négative. Une économie positive se retranche des dépenses une seule fois. "
                  "Pour la TVA, le statique est déjà net des achats publics. Pour chaque sélection, la référence "
                  "est le concours au compte des recettes après reclassements, ou l’économie déjà incluse dans "
                  "la dépense. Les rendements nuls sont maintenus pour rendre les retraits visibles. "
                  "Pour les deux dégrèvements conditionnels de P2, les bornes individuelles sont ordonnées "
                  "par effet sur les recettes. Le compte agrégé recalcule chaque perte avec la recette "
                  "correspondante de son état, sans sommer des extrêmes indépendants.", "",
                  *header("Ligne", "Nature", "Référence", "Statique 2032", "Net bas 2032", "Net central 2032",
                          "Net haut 2032", "Net central par exercice")]
        for idx, row in enumerate(x["ressources"], 1):
            lines.append(line(f"{code}.{idx:02d} · {row['nom']}", LABEL[row["nature"]],
                              fr(row["manifeste"]) if "manifeste" in row else "hors secteur",
                              *(fr(row[k][-1], 6) for k in ("statique", "min", "net", "max")),
                              series(row["net"], 5)))
        lines += ["", "### Hypothèses et preuve requise avant vote", "",
                  "Pour les lignes sectorielles, assiette × coefficient donne le statique à pleine charge "
                  "en Md€ 2026. Appliquer le profil de chaque année puis la part conservée. Les coefficients "
                  "intègrent les conversions d’unités. Les hypothèses de calcul sont des tests, y compris "
                  "lorsqu’une étude publique en fournit le point de départ.", ""]
        for idx, row in enumerate(x["ressources"], 1):
            lines += [f"#### {code}.{idx:02d} · {row['cle']} · {row['nom']}", "",
                      row["calcul"], ""]
            if v := names.get(row["cle"] + "|" + row["nom"]):
                lines += [f"{fr(v['assiette'])} {v['unite']} × {fr(v['coefficient'])}. "
                          f"Profil annuel de {series(v['profil'], 4)}. "
                          + (f"Part conservée basse, centrale et haute de {series(v['retention'], 6)}."
                             if "retention" in v else "Liquidation conditionnelle selon les plafonds de P2."), ""]
            lines += [row["justification"], "", "**Décision.** " + row["condition"], "",
                      "Sources " + ", ".join(row["sources"]) + ".", ""]
        if x["controles_p2"]:
            lines += ["### Contrôles de liquidation de P2", "", p2_tables(x), ""]
        lines += ["### Conditions par échéance", ""]
        for level in LEVELS:
            gates = [g for g in p["conditions_suspensives"] if g["criticite"] == level]
            lines += [f"#### {level} · {len(gates)}", "",
                      line("ID", "Condition à réunir", "Contrôle avant décision", "Repli"),
                      "|---|---|---|---|"]
            for g in gates:
                lines.append(line(g["id"], g["condition"], g["avant_execution"], g["si_echec"]))
            lines.append("")
    lines += ["## Références primaires et repères de calcul", "",
              "Les identifiants sont stables à l’intérieur du registre. Plusieurs repères du même document "
              "peuvent étayer des opérations différentes. L’audit HTTP regroupe leurs URL hors fragment.", ""]
    for row in model["sources"]:
        lines += ["- " + source_line(row)]
    return "\n".join(lines).rstrip() + "\n"


def verify(directory, audit, model, scenarios, coherence, book):
    programs = scenarios["programmes"]
    ref = register(audit, model, programs)
    require((directory / REGISTER).read_text(encoding="utf-8-sig") == ref,
            "Registre de financement périmé")
    for page in [book, coherence]:
        require(headline(programs) in page and decisions(programs) in page, "Comparaison périmée")
    require(eu_table(programs) in coherence and risk_table(programs) in coherence,
            "Contrôles UE et sensibilités périmés")
    require(vat_test(programs) in coherence and cost_test(programs) in coherence,
            "Sensibilité TVA ou coûts périmée")
    for p in programs:
        x = p["simulation"]
        if x["code"] == "P2":
            require(p2_tables(x) in book and p2_tables(x) in coherence, "Contrôles de P2 périmés")
        require(program_tables(p) in book and critical_table(p) in book, f"{p['id']} · tableaux périmés")
        require(civil_bridge(x) in coherence and paths_table(x) in coherence and stress_table(x) in coherence,
                f"{p['id']} · rapprochement macro périmé")
