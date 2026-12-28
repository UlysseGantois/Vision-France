"""Votes alternatifs, hors des trajectoires publiées. Aucun accès disque ni réseau."""
from decimal import Decimal as D, localcontext

import simulate_macro_trajectories as sim
from audit_manifests import require
from macro_tables import header, line, numbers, series
from passage_budgetaire import fr


TITLE = "## Arbitrages complémentaires de 2029 à 2037"
ZERO = D(0)
# Points supplémentaires en 2028, 2029 puis à partir du second vote en 2030.
# Seules les deux premières revalorisations peuvent être minorées.
CHOIX = {
    "P1": ([4, 9, 15], [3, 6, 10], 0,
           "Préserver les chantiers et la couverture maladie. Les actifs financent une part accrue des droits "
           "des assurés, y compris des retraités. Le cumul avec la TVA ampute aussi les achats des ménages modestes. "
           "Si les recettes manquent, suspendre les nouveaux marchés avant de toucher aux droits ouverts.",
           "Arrêter les tranches de 25 en 2033 et conserver les 1,25 d’entretien déjà inscrits. "
           "Remplacer les 0,50 annuels des consortiums B4 par leurs échéances de 0,40 / 0,25 / 0,05 / 0,05 / 0, "
           "dont 10 % de gestion et 90 % de recherche, sans nouveaux contrats. Chaque nouvelle cohorte ajoute par hypothèse "
           "2 % du transfert 2032 du thème 06. Aucune seconde contribution de sortie acquise."),
    "P2": ([1, 3, 4], [5, 10, 14], D("1.5"),
           "Maintenir les crédits régaliens. Renoncer à la perte fiscale nette de P2-02 selon son échéancier. "
           "Les entreprises perdent une partie de l’allègement promis. Les acheteurs au taux normal et les retraités "
           "hors compensation paient davantage. Si les marchés publics ne dégagent pas les économies prévues, "
           "geler les commandes encore révocables et publier les capacités militaires différées.",
           "Clore les travaux pénitentiaires de 0,225 et ajouter 0,030 d’exploitation. Chaque année, "
           "l’entretien des matériels s’accroît de 2 % des investissements de défense de 2032. "
           "Aucune livraison nucléaire anticipée."),
    "P3": ([3, 6, 10], [4, 8, 11], 0,
           "Protéger les ménages déjà indemnisés et les conventions de formation. Dès 2029, reprendre la moitié "
           "des 11 de baisse de C3S et de fiscalité foncière professionnelle au prorata du profil P3-12. "
           "Les établissements imposés perdent en trésorerie et la TVA supplémentaire déborde la compensation initiale. "
           "Suspendre les nouvelles implantations si les collectivités ne peuvent servir les droits acquis.",
           "Clore les travaux, dépollutions et ateliers de P3-02 en maintenant 0,40 de recherche. "
           "Porter l’entretien de 0,228 à 0,304 par an. Chaque cohorte "
           "ajoute 2 % des transferts de transition professionnelle de 2032. Le dividende reste adossé "
           "à la collecte carbone centrale."),
    "P4": ([6, 12, 17], [0, 0, 0], 0,
           "Préserver les relèves, les prestations d’autonomie et les taux de TVA. L’effort supplémentaire porte "
           "sur les revenus d’activité, y compris ceux des salariés dont les horaires ne baissent pas encore. "
           "L’avantage en temps se paie en revenu disponible. Si les recrutements ou la collecte échouent, "
           "différer les nouvelles branches et maintenir les tournées déjà assurées.",
           "Augmenter chaque année les dépenses de remplacement de 2 % du fonctionnement de P4-06 en 2032. "
           "Après les travaux initiaux de P4-03, consacrer chaque année 20 % de la tranche 2032 au renouvellement. Les promotions "
           "de 30 000, 48 000 puis 60 000 appelés par an forment un vivier glissant de cinq promotions "
           "antérieures. Compter cinq jours à 200 € par ancien et retrancher les 600 000 jours déjà financés. "
           "Éroder chaque année de 2 % du produit initial le rendement patrimonial de P4-12."),
}


def _secteurs(params, simulation):
    """Les coûts de renouvellement sont des hypothèses marginales sur les volumes de 2032."""
    code = simulation["code"]
    rows = [dict(x) for x in simulation["comptes_sectoriels"]]
    last = rows[-1]
    require(not any(x["nouveaux_differes"] or x["encours_avance"] for x in rows),
            "Modéliser les cohortes de créances et d’avances avant de prolonger ces comptes")

    def montant(theme, nature):
        return params["depenses_civiles"][code + "-" + theme][nature][-1]

    for an in range(1, 6):
        row = dict(last, annee=2032 + an, actifs=ZERO, depot=ZERO)
        fraction = D(".02") * an
        if code == "P1":
            row["investissement"] -= montant("12", "investissement")
            variation = D((".4", ".25", ".05", ".05", "0")[an-1]) - D(".5")
            row["fonctionnement"] += D(".10") * variation
            row["investissement"] += D(".90") * variation
            row["transferts"] += fraction * montant("06", "transferts")
        elif code == "P2":
            row["investissement"] -= montant("09", "investissement")
            row["fonctionnement"] += D(".030") + fraction * montant("03", "investissement")
        elif code == "P3":
            row["investissement"] -= montant("02", "investissement") - D(".4")
            row["fonctionnement"] += D(".304") - D(".228")
            row["transferts"] += fraction * montant("06", "transferts")
        else:
            row["fonctionnement"] += fraction * montant("06", "fonctionnement")
            promotions = [30_000, 48_000] + [60_000] * an
            jours = 5 * sum(promotions[-5:])
            row["fonctionnement"] += D(jours - 600_000) * 200 / 1_000_000_000
            row["jours_rappel"] = jours
            row["investissement"] -= D(".80") * montant("03", "investissement")
            capital = next(x for x in simulation["ressources"] if x["cle"] == "P4-12" and x["nature"] == "recette")
            row["recettes"] -= fraction * capital["net"][-1]
        rows.append(row)
    for row in rows:
        row["depenses"] = sum(row[k] for k in sim.KINDS)
        row["besoin"] = row["depenses"] - row["recettes"]
    return rows


def _leviers(params, simulation):
    code = simulation["code"]
    csg, tva, retraite, *_ = CHOIX[code]
    policy = dict(code=code, activite_points=csg + csg[-1:] * 2, tva_points=tva + tva[-1:] * 2,
                  sous_indexation_points=[retraite] * 2 + [0] * 3)
    _, effets = sim.national_ledger(params, policy)
    reprise = [ZERO] * 5
    if code == "P2":
        perte = next(r for r in simulation["ressources"] if r["cle"] == "P2-02" and r["nature"] == "perte")
        reprise = [-x for x in perte["net"]]
    if code == "P3":
        base = next(r for r in params["assiettes"] if r["cle"] == "P3-12" and r["nature"] == "recette")
        reprise = [ZERO] + [D("5.5") * x for x in base["profil"][1:]]
    for rows in effets.values():
        # Après cinq exercices, rattrapage intégral des revalorisations minorées.
        fin = dict(rows[-1], moindre_depense=ZERO, perte_prelevements=ZERO, retraites_nettes=ZERO,
                   rendement=rows[-1]["csg"] + rows[-1]["tva_nette"])
        rows.extend([fin] * 5)
    return policy, effets, reprise + [reprise[-1]] * 5


def _prolonger(params, budget, bps):
    """Même compte national que le simulateur, avec cinq échéances conventionnelles supplémentaires."""
    chemin = sim.trajectory(params, budget[:5], bps)
    base = params["base"]
    initial = chemin[0]
    origine = initial["dette"]
    ancien = 2 * initial["interets"] / (origine + sim.base_accounts(base["2026"])["dette"])
    taux = params["oat"]["taux_marginal"] + D(bps) / 10000
    revise = sum(x["refinancement"] for x in chemin)
    tranche = (origine - revise) / 5
    noyaux = sim.kernels(params)
    for j in range(5, 10):
        avant = chemin[-1]
        prix = avant["indice_prix"] * (1 + base["deflateur"][-1])
        tendance = avant["pib_tendanciel"] * (1 + base["croissance_reelle"][-1])
        ratio = tendance * prix / initial["pib_nominal"]
        choc = sum(sim.impulse([x["demande"][k] for x in budget[:j + 1]], valeurs + [valeurs[-1]] * 5)
                   for k, valeurs in noyaux.items())
        pib = (tendance + choc) * prix
        retour = choc * base["2027"]["po_pib"] * base["elasticite_po"]
        recettes = initial["recettes"] * ratio + prix * (budget[j]["recettes"] + retour)
        depenses = initial["depenses_primaires"] * ratio + prix * budget[j]["depenses"]
        primaire = recettes - depenses
        interets, flux, _ = sim.cost_of_debt(origine, 0, 0, tranche if j < 9 else origine - revise,
                                             revise, avant["dette"], primaire, ZERO, ancien, taux)
        revise += flux
        solde = primaire - interets
        dette = avant["dette"] - solde
        chemin.append(dict(annee=2028 + j, pib_nominal=pib, pib_tendanciel=tendance, indice_prix=prix,
                           effet_activite=choc, retour_po=retour, solde_primaire=primaire, interets=interets,
                           ajustement_stock_flux=ZERO, solde=solde, dette=dette, dette_pib_pct=100 * dette / pib,
                           deficit_pib_pct=-100 * solde / pib, ecart_3_pct=-solde - D(".03") * pib))
    return chemin[1:]


def _calcul(params, simulation):
    secteurs = _secteurs(params, simulation)
    policy, effets, reprise = _leviers(params, simulation)
    vide = dict.fromkeys(effets["net"][0], ZERO)
    chemins = {}
    for nom, delai, niveau, bps in (("sans_vote", 10, "net", 0), ("vote", 0, "net", 0),
                                     ("report", 2, "net", 0), ("stress", 0, "min", 100)):
        national = ([vide] * delai + effets[niveau])[:10]
        budget = sim.annual_budget(secteurs, national)
        for j, q in enumerate(budget):
            gain = reprise[j] if j >= delai else ZERO
            q["recettes"] += gain
            q["drm"] += gain
            q["demande"]["transferts"] -= gain
        chemin = _prolonger(params, budget, bps)
        lignes = []
        for j, x in enumerate(chemin):
            ligne = {k: x[k] for k in ("annee", "indice_prix", "pib_nominal", "effet_activite", "retour_po",
                    "solde_primaire", "interets", "solde", "ajustement_stock_flux", "dette", "dette_pib_pct",
                    "deficit_pib_pct", "ecart_3_pct")}
            ligne["ecart_ue_cumule"] = x.get("ue", {}).get("ecart_cumule")
            ligne["gain_direct"] = national[j]["rendement"] + (reprise[j] if j >= delai else ZERO)
            lignes.append(ligne)
        chemins[nom] = lignes
    for original, copie in zip(simulation["chemins"]["central"][1:], chemins["sans_vote"][:5], strict=True):
        require(abs(original["dette"] - copie["dette"]) < D(".00001"), "Écart au chemin initial sans vote")
    leviers = []
    for j in range(5):
        leviers.append(dict(annee=2028 + j, csg_points=policy["activite_points"][j],
            tva_points=policy["tva_points"][j], sous_indexation_points=policy["sous_indexation_points"][j],
            reprise=reprise[j], **{k: effets["net"][j][k] for k in ("csg", "tva_nette", "retraites_nettes")},
            bornes=[effets[k][j]["rendement"] + reprise[j] for k in ("min", "net", "max")]))
    charges = [{k: row[k] for k in ("annee", *sim.KINDS, "recettes", "besoin", "jours_rappel") if k in row}
               for row in secteurs[5:]]
    return dict(incidence=CHOIX[simulation["code"]][3], hypothese=CHOIX[simulation["code"]][4],
                leviers=leviers, charges=charges, chemins=chemins)


def calculer(programmes, modele):
    """Entrées décimales du dépôt, après simulation. Sérialisation via audit_manifests.encode_json."""
    with localcontext() as ctx:
        ctx.prec = 34
        params = modele["simulation"]
        resultats = {p["simulation"]["code"]: _calcul(params, p["simulation"]) for p in programmes}
        require(len(programmes) == 4 and resultats.keys() == CHOIX.keys(), "Quatre visions requises")
        prix = 1 + params["base"]["hausse_prix_2026"]
        assiettes = dict(point_csg=params["csg"]["point_total"] * params["csg"]["part_activite"] * prix,
                         point_tva=params["tva"]["point_net"] * prix,
                         point_pensions=params["retraites"]["point_2026"])
        return sim.rounded(dict(programmes=resultats, assiettes=assiettes,
            references_internes="modele-macro.json · simulation et scénarios §§ 1–4, 9–11, thème 12 variante de bascule fiscale "
                    "et thème 03 variante de mobilisation territoriale"))


def rendre(resultat):
    a = resultat["assiettes"]
    texte = [TITLE, "",
        "**[Estimation ordre de grandeur]** Chaque vote ci-dessous s’ajoute à une seule vision. "
        "Les quatre trajectoires de référence restent inchangées. Le test cherche des barèmes capables "
        "de passer sous 3 % en 2029 en conservant les engagements essentiels. Leur ampleur dépasse largement "
        "les variations qui servent à estimer les réactions des ménages. Ces rendements sont très incertains.", "",
        "**Lecture du test.** Le Parlement voterait un premier palier en 2028, son extension en 2029 puis "
        "un renforcement en 2030, maintenu en volume jusqu’en 2037. Un report de deux ans décale les barèmes "
        "et laisse en place les allègements jusqu’en 2030, sans rappel rétroactif. Le stress cumule les "
        "rendements nationaux bas et 100 points de base sur les émissions et refinancements dès 2028. "
        "Hors reprises explicites, les recettes et économies sectorielles restent au centre.", "",
        "Les écarts au seuil de 3 % sont en Md€ courants. Une valeur positive mesure le besoin restant, "
        "une valeur négative la marge. Le contrôle cumulé des dépenses nettes de 2029 est un écran indicatif "
        "distinct. Aucun plafond européen futur ni accord de report n’est présumé.", "",
        *header("Vision", "Écart 2029 initial", "Après vote", "Déficit voté (% PIB)", "Écart UE cumulé",
                "Écart à 3 % en stress", "Déficit voté 2032 (%)", "Écart à 3 % en 2037")]
    for code, p in resultat["programmes"].items():
        q = p["chemins"]
        vote = q["vote"]
        texte.append(line(code, fr(q["sans_vote"][1]["ecart_3_pct"], 2),
                          *numbers(vote[1], "ecart_3_pct", "deficit_pib_pct", "ecart_ue_cumule"),
                          fr(q["stress"][1]["ecart_3_pct"], 2), fr(vote[4]["deficit_pib_pct"], 2),
                          fr(vote[-1]["ecart_3_pct"], 2)))
    texte += ["", "**Calcul des instruments.** Les points de CSG et de TVA sont des hausses cumulées par rapport "
        "à chaque vision. La minoration des pensions porte sur la seule revalorisation de l’année. "
        f"Avant réactions, un point de CSG sur l’activité rapporte {fr(a['point_csg'], 3)} Md€ 2026 "
        f"et un point de TVA normale hors achats publics {fr(a['point_tva'], 3)}. Multiplier chaque valeur "
        f"par les points votés. Un point de moindre revalorisation des pensions de base économise "
        f"{fr(a['point_pensions'])} Md€ la première année. Le modèle retranche les pertes de base, "
        "les effets d’indexation et les compensations des petites pensions selon l’instrument. "
        "Le pouvoir d’achat des pensions retrouve le niveau de référence au sixième exercice du vote. "
        "Les reprises correspondent aux allègements abandonnés. Les bornes portent sur le rendement direct "
        "avant effets du PIB et des intérêts.", "",
        "**Hypothèses après 2032.** Le calcul repart de la dette de chaque chemin. La croissance tendancielle "
        "et le déflateur gardent leurs dernières valeurs, la réponse de chaque impulsion se stabilise à son "
        "niveau de cinquième année. Un cinquième du stock de 2027 encore à ancien taux fin 2032 est refinancé "
        "par an. Le remboursement du principal par réémission ne réduit pas le déficit. La dette de la règle "
        "d’or porte déjà intérêt dans le total national. Les achats nets d’actifs cessent après 2032, "
        "sans produit de cession ni appel de garantie. Les flux sectoriels non détaillés gardent leur volume "
        "2032. Ces conventions servent à mesurer le risque, sans préjuger des échéanciers contractuels.", "",
        "Les tableaux de charges séparent fonctionnement (F), investissement (I), transferts (T) et recettes "
        "sectorielles en Md€ 2026. Le besoin sectoriel vaut F + I + T moins les recettes. Le déficit et la dette "
        "couvrent toutes les administrations en % du PIB. Les intérêts et le résidu à 3 % sont en Md€ courants."]
    for code, p in resultat["programmes"].items():
        q = p["chemins"]
        vote = q["vote"]
        texte += ["", f"### {code} · Qui finance le redressement ?", "", p["incidence"], "",
            *header("Année", "Points CSG / TVA / pension", "CSG nette", "TVA nette", "Pensions nettes",
                    "Reprises", "Total min / central / max (Md€ 2026)")]
        for x in p["leviers"]:
            texte.append(line(x["annee"], series([x["csg_points"], x["tva_points"], x["sous_indexation_points"]], 1),
                         *numbers(x, "csg", "tva_nette", "retraites_nettes", "reprise"), series(x["bornes"], 2)))
        initial = q["sans_vote"][1]
        y = vote[1]
        taux = p["leviers"][1]
        texte += ["", f"En 2029, pour 1 000 € de revenu d’activité assujetti, la CSG supplémentaire coûte "
            f"{fr(taux['csg_points'] * 10)} €. Pour 1 000 € d’achats hors taxe au taux normal, le supplément "
            f"de TVA atteint {fr(taux['tva_points'] * 10)} € si le vendeur le répercute intégralement.", "",
            f"En 2029, le rendement direct de {fr(y['gain_direct'], 2)} Md€ 2026 "
            f"s’accompagne d’un écart de PIB réel de {fr(y['effet_activite'] - initial['effet_activite'], 2)} "
            f"et d’un retour sur prélèvements de {fr(y['retour_po'] - initial['retour_po'], 2)} Md€ 2026 "
            f"par rapport à la vision initiale. La charge d’intérêts varie de "
            f"{fr(y['interets'] - initial['interets'], 2)} Md€ courants.", "", p["hypothese"], "",
            *header("Année", "F", "I", "T", "Recettes", "Besoin", "Vote net", "Intérêts", "Déficit (%)",
                    "Dette (%)", "Résidu à 3 %")]
        for charge, x in zip(p["charges"], vote[5:], strict=True):
            texte.append(line(x["annee"], *numbers(charge, *sim.KINDS, "recettes", "besoin", digits=3),
                              *numbers(x, "gain_direct", "interets", "deficit_pib_pct", "dette_pib_pct", "ecart_3_pct")))
        texte += ["", *header("Choix", "Déficit 2029 (%)", "Dette 2032 (%)", "Intérêts 2037", "Dette 2037 (%)",
                              "Résidu 2037")]
        for cle, nom in (("sans_vote", "Sans vote"), ("vote", "Vote dès 2028"),
                         ("report", "Vote en 2030"), ("stress", "Vote dès 2028 sous stress")):
            chemin = q[cle]
            texte.append(line(nom, fr(chemin[1]["deficit_pib_pct"], 2), fr(chemin[4]["dette_pib_pct"], 2),
                              *numbers(chemin[-1], "interets", "dette_pib_pct", "ecart_3_pct")))
    texte += ["", f"Sources internes du calcul — {resultat['references_internes']}. Les taux votés et les profils "
              "2033–2037 sont des choix de simulation. Tout résidu positif reste à financer."]
    return "\n".join(texte)
