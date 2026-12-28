"""Tests marginaux aux votes complémentaires. Aucun accès aux fichiers publiés."""
from decimal import Decimal as D, localcontext

import simulate_macro_trajectories as sim
from audit_manifests import require
from macro_tables import header, line, numbers, series
from passage_budgetaire import fr


ZERO = D(0)
# Revenu d'activité, panier HT, pension de base, garantie intégrale éventuelle.
MENAGES = {
    "Salarié modeste": (18_000, 6_000, 0, False),
    "Couple biactif": (60_000, 18_000, 0, False),
    "Petite pension garantie": (0, 5_000, 12_000, True),
    "Retraité hors garantie": (0, 10_000, 30_000, False),
}
# Ventes taxables aux ménages, marge unitaire initiale en part du prix HT,
# allègement net promis à plein régime dans chaque scénario concerné.
ENTREPRISES = {
    "Commerce local": (300_000, D(".20"), 0),
    "Fabricant imposé": (2_000_000, D(".30"), 40_000),
}
REPORTS = {
    "P1": ("12", "investissement", "Différer les nouveaux chantiers. Les entreprises de travaux perdent des commandes."),
    "P2": ("03", "investissement", "Repousser des commandes militaires. Les unités attendent leurs matériels."),
    "P3": ("02", "investissement", "Décaler la réhabilitation des friches. Les bassins retenus attendent leurs ateliers."),
    "P4": ("06", "transferts", "Différer les aides aux nouvelles branches. Les salariés attendent la réduction des horaires."),
}
DECISIONS = {
    "P1": ("18", "transferts", "Négocier une moindre contribution aux projets communs. Les partenaires européens "
           "doivent réduire les programmes ou apporter la différence. Sans accord, le gain tombe à zéro."),
    "P2": ("03", "investissement", "Renoncer à de nouvelles séries de matériels. Les fournisseurs perdent des marchés "
           "et les forces renouvellent moins vite leurs équipements. L’entretien reste financé."),
    "P3": ("12", "transferts", "Retirer le solde de l’allègement de C3S et de fiscalité foncière professionnelle. "
           "Les établissements imposés paient davantage. Les compensations aux ménages restent acquises."),
    "P4": ("02", "transferts", "Restreindre les nouveaux contrats de soutien industriel. Les exploitants financent "
           "la conversion ou reportent les travaux. Les prises de participation restent hors du calcul."),
}


def _cas(params, programme, j):
    c, v, r = (params[k] for k in ("csg", "tva", "retraites"))
    leviers = programme["leviers"]
    x = leviers[j]
    csg, tva = D(x["csg_points"]) / 100, D(x["tva_points"]) / 100
    transmission = v["part_repercutee"][1]
    taux = D(v["taux_depart_pct"]) / 100
    part = (1 - csg / (1 - c["taux_marginal_test"])) ** c["elasticites"][1]
    pension = sum(min(a["sous_indexation_points"], b) for a, b in zip(
        leviers[:j + 1], r["revalorisations_pct"])) / D(100)
    menages = {}
    for nom, (revenu, panier, retraite, garantie) in MENAGES.items():
        brut = retraite * pension
        compensation = brut if garantie else ZERO
        cout = panier * tva * transmission + brut - compensation
        menages[nom] = dict(csg=revenu * part * csg, tva=panier * tva * transmission,
                            pension=brut, compensation=compensation, statique=revenu * csg + cout,
                            prelevement=revenu * part * csg + cout)
    # Unité initiale à 1 € HT. La TVA non transmise réduit le prix HT encaissé.
    prix = 1 + transmission * tva / (1 + taux)
    volume = prix ** D("-1.5")
    absorption = (1 - transmission) * tva / (1 + taux + tva)
    entreprises = {}
    for nom, (ventes, marge, avantage) in ENTREPRISES.items():
        reprise = avantage * x["reprise"] / leviers[-1]["reprise"] if leviers[-1]["reprise"] else ZERO
        pertes = ventes * (1 - volume) * marge
        remise = ventes * volume * absorption
        entreprises[nom] = dict(reprise=reprise, marge_perdue=pertes, remise=remise,
                                total=pertes + remise + reprise)
    return dict(annee=x["annee"], menages=menages, entreprises=entreprises,
                baisse_assiette_pct=100 * (1 - part), baisse_volume_pct=100 * (1 - volume))


def _variante(params, chemin, debut, gains, nature, surcote=ZERO):
    """Différence de deux comptes au même échéancier de refinancement."""
    precedent = chemin[debut - 1]
    taux = params["oat"]["taux_marginal"] + surcote
    retour = params["base"]["2027"]["po_pib"] * params["base"]["elasticite_po"]
    reponse = [ZERO] * 5 if nature == "hors_demande" else sim.kernels(params)[nature]
    lignes = []
    for j, gain in enumerate(gains):
        x, avant = chemin[debut + j], chemin[debut + j - 1]
        choc = -sim.impulse(gains[:j + 1], reponse)
        pib = x["pib_nominal"] + choc * x["indice_prix"]
        delta = (gain + retour * choc) * x["indice_prix"]
        primaire = x["solde_primaire"] + delta
        # Le stock révisé porte le taux marginal, avec un demi-coupon sur le flux.
        interets = x["interets"] + taux * (precedent["dette"] - avant["dette"] - delta / 2) / (1 - taux / 2)
        charges = interets + x["ajustement_stock_flux"]
        dette = precedent["dette"] + charges - primaire
        cible = charges - precedent["dette"] * (pib / precedent["pib_nominal"] - 1)
        ecart_initial = x["dette"] - avant["dette"] * x["pib_nominal"] / avant["pib_nominal"]
        precedent = dict(annee=x["annee"], gain_direct=gain, effet_pib=choc, retour_po=choc * retour,
                         gain_primaire=delta, solde_primaire=primaire, primaire_stabilisant=cible,
                         pib_nominal=pib, dette=dette, interets=interets, dette_pib_pct=100 * dette / pib,
                         ecart_initial=ecart_initial, ecart_stabilisation=cible - primaire,
                         ecart_3_pct_initial=x["ecart_3_pct"], ecart_3_pct=interets - primaire - D(".03") * pib)
        lignes.append(precedent)
    return lignes


def calculer(resultat_arbitrages, modele):
    with localcontext() as ctx:
        ctx.prec = 34
        params = modele["simulation"]
        resultats = {}
        for code, p in resultat_arbitrages["programmes"].items():
            chemins = p["chemins"]
            theme, poste, report = REPORTS[code]
            base = params["depenses_civiles"][code + "-" + theme][poste][1]
            stress, rattrapage = _variante(params, chemins["stress"], 1, [D(base) / 2, -D(base) / 2],
                                          poste, D(".01"))
            cle_report = code + "-" + theme
            theme, poste, decision = DECISIONS[code]
            cle = code + "-" + theme
            if code == "P3":
                plafond = 11 - p["leviers"][-1]["reprise"]
            else:
                ligne = params["depenses_civiles"][cle]
                plafond = D(ligne[poste][-1]) / 2
                if cle == "P1-18":
                    require(ligne["hors_demande"][poste][-1] == ligne[poste][-1],
                            "Revoir le contenu en demande intérieure des contributions européennes")
                    poste = "hors_demande"
            require(plafond > 0 and base > 0, "Mesure sans assiette disponible")
            suite = _variante(params, chemins["vote"], 5, [plafond * i / 5 for i in range(1, 6)], poste)
            resultats[code] = dict(cas=[_cas(params, p, j) for j in (1, 2)], stress=stress,
                                   report=cle_report + " · " + report, base_report=base, rattrapage=rattrapage,
                                   decision=cle + " · " + decision, plafond=plafond, suite=suite)
        return sim.rounded(dict(programmes=resultats, transmission_pct=100 * params["tva"]["part_repercutee"][1],
                                elasticite=params["csg"]["elasticites"][1],
                                taux_marginal=params["csg"]["taux_marginal_test"]))


def rendre(resultat):
    programmes = resultat["programmes"]
    texte = ["## Qui supporte les votes de 2029 et 2030 ?", "",
        "**[Estimation ordre de grandeur]** Cas hypothétiques en euros 2026 par an, par rapport à chaque vision "
        "avant vote complémentaire. Les paniers restent fixes pour les ménages. Les tests de ventes des entreprises "
        "sont indépendants. Aucun de ces exemples ne s’ajoute aux comptes nationaux.", "",
        *header("Ménage", "Activité assujettie", "Achats HT au taux normal", "Pension de base")]
    for nom, (revenu, panier, pension, _) in MENAGES.items():
        texte.append(line(nom, revenu, panier, pension))
    texte += ["", f"La CSG porte sur le revenu multiplié par (1 − hausse de CSG en fraction / "
              f"(1 − {fr(resultat['taux_marginal'])})) à la puissance {fr(resultat['elasticite'])}. "
              f"Le ménage paie {fr(resultat['transmission_pct'])} % de la hausse de TVA sur son panier HT. "
              "Les minorations de pension s’additionnent dans la limite de chaque revalorisation. La petite pension "
              "récupère toute sa perte, l’autre aucune. La compensation moyenne du modèle ne se cumule pas avec "
              "cette garantie. Les montants excluent la perte de revenu liée au changement d’activité, les effets "
              "indirects sur les prestations et les impôts antérieurs.", "",
              "Le commerce vend 300 000 € HT avec une marge de 20 %, le fabricant 2 M€ avec une marge de 30 %. "
              "À coût unitaire fixe, les volumes suivent le rapport des prix TTC à la puissance −1,5. La perte "
              "de marge sur ventes disparues s’ajoute à la baisse du prix HT encaissé sur les ventes restantes. "
              "Seul le fabricant perd aussi un avantage net hypothétique de 40 000 € au prorata de la reprise "
              "votée dans P2 ou P3. Dans P3, ces 40 000 € visent la seule moitié déjà reprise.", "",
              *header("Vote", "Assiette / ventes perdues (%)", *MENAGES, *ENTREPRISES)]
    for code, p in programmes.items():
        for x in p["cas"]:
            texte.append(line(f"{code} · {x['annee']}", series([x["baisse_assiette_pct"], x["baisse_volume_pct"]], 2),
                              *(fr(x["menages"][k]["prelevement"], 0) for k in MENAGES),
                              *(fr(x["entreprises"][k]["total"], 0) for k in ENTREPRISES)))
    texte += ["", "## Que différer si les recettes manquent en 2029 ?", "",
              "**[Estimation ordre de grandeur]** Sous stress, reporter à 2030 la moitié des crédits indiqués "
              "si les contrats restent révocables. Chaque report déplace le paiement d’un an. Il ne procure "
              "aucune économie permanente. Les recettes sectorielles sont supposées indépendantes des marchés "
              "reportés. Les montants directs et le PIB réel sont en Md€ 2026, les autres en Md€ courants.", "",
              *header("Report", "Crédits", "Reporté", "Δ PIB réel", "Δ primaire", "Écart à 3 % avant", "Après")]
    for p in programmes.values():
        texte.append(line(p["report"], fr(p["base_report"], 2), *numbers(p["stress"], "gain_direct",
                          "effet_pib", "gain_primaire", "ecart_3_pct_initial", "ecart_3_pct")))
    texte += ["", "En 2030, les paiements reportés s’ajoutent aux crédits prévus. La variation de PIB combine le "
              "rebond des commandes et l’effet persistant du report. Les deux colonnes d’écart se rapportent "
              "au même scénario de stress en 2030.", "",
              *header("Vision", "Paiement supplémentaire", "Δ PIB réel", "Δ primaire", "Écart à 3 % avant", "Après")]
    for code, p in programmes.items():
        x = p["rattrapage"]
        texte.append(line(code, fr(-x["gain_direct"], 2), *numbers(x, "effet_pib", "gain_primaire",
                          "ecart_3_pct_initial", "ecart_3_pct")))
    texte += ["", "## Quel effort stabiliserait la dette après 2032 ?", "",
              "**[Estimation ordre de grandeur]** Chaque décision repart du vote central de 2032, indépendamment "
              "du report sous stress. Dès 2033, le Parlement retire chaque année un cinquième supplémentaire "
              "du plafond annuel. Celui-ci vaut la moitié des crédits de 2032 reconduits, ou dans P3 les 11 Md€ "
              "d’allègements moins la reprise déjà votée. Les engagements signés restent protégés. Sans crédits "
              "libres, l’écart initial demeure.", "",
              "Le gain direct réduit la demande selon les réponses du modèle pour les investissements ou les "
              "transferts, ces derniers servant aussi pour la reprise fiscale. La contribution européenne P1-18 "
              "reste intégralement hors demande intérieure, avec un effet nul sur le PIB français. "
              "Le calcul réintègre les pertes de "
              "prélèvements, puis les intérêts sur la dette révisée. Le primaire stabilisant vaut les intérêts "
              "plus l’ajustement stock-flux moins la dette de début d’année multipliée par la croissance nominale "
              "du PIB. Un écart positif mesure le manque pour maintenir le ratio de l’année précédente. Un écart "
              "négatif indique une marge. Le seuil de déficit de 3 % fait l’objet d’un calcul séparé. Les soldes "
              "et les écarts sont en Md€ courants.", ""]
    for code, p in programmes.items():
        texte += [f"**{p['decision']}** Plafond de {fr(p['plafond'])} Md€ 2026 par an.", "",
                  *header("Année", "Direct (Md€ 2026)", "Δ primaire courant", "Primaire obtenu", "Primaire requis",
                          "Manque initial", "Manque après décision", "Écart à 3 %", "Dette (% PIB)")]
        for x in p["suite"]:
            texte.append(line(x["annee"], *numbers(x, "gain_direct", "gain_primaire", "solde_primaire",
                              "primaire_stabilisant", "ecart_initial", "ecart_stabilisation", "ecart_3_pct", "dette_pib_pct")))
        texte.append("")
    return "\n".join(texte).rstrip()
