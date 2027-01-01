# P3, prix payés et marges · P1 à P4, dates des reprises

**31 décembre 2026 · [Estimation ordre de grandeur].** Deux décisions restent ouvertes. Pour P3, quels produits passent au taux normal et quel versement protège le foyer après le vote supplémentaire ? Pour un vote différé, reprend-on l’allègement prévu deux ans auparavant ou celui de l’année en cours ? Les calculs ci-dessous sont des sensibilités isolées. [Annexe initiale A5 et A7](../audit_comptes/annexe.md) · [Calcul et reproduction](votes.py).

## A5 · La TVA sur deux catégories de ventes

Le compte de P3-12 porte 0,50 Md€ de préparation en 2028 et situe la bascule au début de 2029 sous condition de compensation. Le vote complémentaire illustré ici commence dès 2028. Un produit déjà au taux normal et une prestation sélectionnée pour reclassement ont donc deux parcours. Les prestations qui gardent le taux réduit de 10 % et les ventes à 5,5 % restent à leur taux dans cet exercice. Les nombres suivants sont des taux annuels cumulés. [Calendrier et assiette P3-12](../../modele-macro.json) · [Paniers et catégories du thème 12, § 5.3](../../../themes/12-fiscalite-finances-publiques/dossier.md#L494) · [Paliers du vote](../../../scripts/arbitrages_macro.py#L29).

| Année | Déjà au taux normal, ancien → P3 sans vote → avec vote | Catégorie sélectionnée initialement à 10 %, ancien → P3 sans vote → avec vote |
|---|---|---|
| 2028 | 20 → 20 → 24 % | 10 → 10 → 10 % |
| 2029 | 20 → 23 → 31 % | 10 → 23 → 31 % |
| 2030 à 2037, chaque année | 20 → 23 → 34 % | 10 → 23 → 34 % |

**Convention de prix.** Pour une unité initialement à 1 € HT, le prix TTC augmente de 80 % du supplément mécanique à chaque étage. À chaque exercice, on calcule le prix sous la seule bascule du 12, puis le prix avec le vote de l’exercice. À taux initial `i` et taux de bascule `b` exprimés en fractions, le TTC avant vote vaut `1+i+0,8×(b−i)` et le HT encaissé par le vendeur vaut ce TTC divisé par `1+b`. Le vote de `v` points en fraction multiplie ce TTC par `1+0,8×v/(1+b)`. En 2030, ce rapport est **1,071545** au dénominateur 1,23. Le test historique au dénominateur 1,20 donne 1,073333. La contraction du volume attribuable au seul vote passe de 10,071 % à 9,846 % avec la même élasticité de −1,5. Les paliers successifs de 4, 8 et 11 points correspondent à des niveaux annuels, sans capitalisation des hausses d’une année sur la suivante. [Test historique des prix et des volumes](../../../scripts/replis_macro.py#L42).

**Le même foyer.** La famille D3–D5 a un revenu disponible de 44 100 €, deux enfants et 24 000 € d’achats annuels HT initialement au taux normal. Le dossier teste deux montants de prestations à reclasser, 700 ou 2 700 €. Nous conservons les quantités. L’écart de dépense est donc la somme, pour les deux catégories, des quantités de départ multipliées par la variation du prix TTC unitaire. À partir de 2029, le droit annuel de 548 € comprend 200 € × 2,1 unités de consommation et 64 € × 2 enfants. L’indexation modélisée pour cette famille est nulle. Le versement est compté une seule fois et tenu constant en euros 2026 après 2032. [Cellule et sensibilité du panier](../../../themes/12-fiscalite-finances-publiques/dossier.md#L576) · [Montants annuels par produit](votes_foyer.csv).

| Année | Achats reclassables HT | Surcoût de la seule bascule | Surcoût du vote après bascule | Compensation | Perte annuelle après versement |
|---|---:|---:|---:|---:|---:|
| 2028 | 700 ou 2 700 € | 0 € | 768,00 € | 0 € | 768,00 € |
| 2029 | 700 € | 648,80 € | 1 572,36 € | 548 € | 1 673,16 € |
| 2029 | 2 700 € | 856,80 € | 1 697,65 € | 548 € | 2 006,45 € |
| 2030 à 2037 | 700 € | 648,80 € | 2 162,00 € | 548 € | 2 262,80 € |
| 2030 à 2037 | 2 700 € | 856,80 € | 2 334,28 € | 548 € | 2 643,08 € |

La première hausse seule coûte 648,80 € sur le petit panier, dont 576 € sur les achats ordinaires et 72,80 € sur les prestations reclassées. Le dossier lui associe un gain privé hypothétique de 68,10 € sur les prix et les revenus. Si ce gain survit à la reprise des allègements, la perte en 2030 est de 2 194,70 € ou de 2 574,98 € selon le panier. Si le versement prévu manque, elle augmente de 548 €. La CSG supplémentaire, les effets de substitution et les changements de revenu ou de service restent hors de ce calcul de TVA. L’application du vote au prix HT effectivement encaissé précise la convention du test historique à panier HT fixe. Une convention qui garde aussi le prix HT initial comme base arithmétique du vote donnerait 0,8 × 11 % × 24 700 = 2 173,60 € de surcoût additionnel en 2030 pour le petit panier.

**Le même établissement.** Nous reprenons le fabricant fictif du test, avec 2 M€ de ventes annuelles HT aux consommateurs, 30 % de marge et 0,70 € de coût unitaire fixe par euro HT initial. Son mix de ventes éligibles est inconnu. Les deux colonnes ci-dessous appliquent alternativement chaque catégorie aux mêmes ventes. Pour un établissement mixte, multiplier chaque perte de marge par la fraction de ses ventes initiales relevant de la catégorie, puis ajouter une seule fois la reprise d’avantage. Des ventes maintenues au taux réduit auraient ici une variation de marge nulle. [Paramètres du fabricant et portée des 40 000 €](../../../scripts/replis_macro.py#L150) · [Volumes, prix HT, marge et reprise par exercice](votes_etablissement.csv).

| Année | Ventes restantes, tout normal / tout reclassable | Marge perdue sur volume, normal / reclassable | Marge absorbée sur ventes maintenues, normal / reclassable | Reprise de l’avantage | Perte due au seul vote par rapport à P3 sans vote, reprise incluse |
|---|---:|---:|---:|---:|---:|
| 2028 | 96,13 / 100,00 % | 23 224 / 0 € | 12 404 / 0 € | 0 € | 35 628 / 0 € |
| 2029 | 89,96 / 80,93 % | 60 232 / 114 424 € | 30 645 / 53 565 € | 40 000 € | 103 846 / 95 034 € |
| 2030 à 2037 | 87,52 / 78,73 % | 74 908 / 127 627 € | 37 134 / 58 589 € | 40 000 € | 125 011 / 113 260 € |

**Deux bases de comparaison.** Les deux pertes de marge commerciale se mesurent depuis l’état initial. La dernière colonne en retranche la perte déjà subie sous P3 sans vote (27 031 € ou 112 956 € à partir de 2029), puis ajoute la seule reprise de l’avantage. Calcul avant arrondi. La marge de départ vaut 600 000 € avant charges fixes. Il manque le montant total des allègements du fabricant pour établir sa variation de résultat après fiscalité depuis l’état initial. Les 40 000 € représentent seulement la fraction reprise dans le test.

Le volume restant `q` est le rapport entre TTC final et TTC initial à la puissance −1,5. La première perte est `2 M€ × (1−q) × 30 %`. La seconde est `2 M€ × q × (1−HT final)`, avec `HT final = TTC final / (1+taux final)`. La somme mesure l’écart de marge commerciale à l’année de départ. La reprise de 40 000 € représente l’avantage hypothétique retiré au fabricant, au prorata des 5,50 Md€ repris sur les 11 de C3S et de foncier. L’allègement que l’établissement conserve, ses autres impôts et sa marge nette après impôts exigent ses rôles et ses déclarations. Les deux cas individuels ont des bases indépendantes. Le maintien d’un panier familial fixe et la baisse du volume agrégé de l’établissement peuvent coexister. Ni les 40 000 € ni le versement individuel ne s’ajoutent aux flux publics consolidés.

**Pièces pour décider.** Identifier les produits par taux initial et date d’effet, vérifier les factures TTC et HT comparables et les volumes avant et après chaque palier, puis rapprocher rôles de l’établissement, versements au foyer et mois d’ouverture de ses droits. L’équilibre du 12 compte déjà 7,50 Md€ de transferts, indexations comprises, et 4,20 Md€ d’achats publics des deux côtés. Le test individuel n’établit aucun rendement national de la TVA additionnelle sur la catégorie reclassée. Le recours, le taux de répercussion réel et la variation des marges restent à mesurer.

## A7 · Deux calendriers pour le même vote

**Effets individuels du report.** Les deux reports laissent le taux normal à 20 % en 2028 et les produits sélectionnés à 10 %. Les deux catégories passent à 23 % en 2029, 27 % en 2030, 31 % en 2031 et 34 % dès 2032. Le foyer perd alors, compensation déduite, 0 en 2028, 100,80 ou 308,80 € en 2029, 886,98 ou 1 157,63 € en 2030, puis les montants des deux derniers paliers du tableau avec deux ans de décalage. En 2030, le fabricant perd du fait du vote seul 33 364 ou 28 769 € en report intégral et 73 364 ou 68 769 € avec reprise au millésime courant. L’écart de 40 000 € disparaît en 2031. Les CSV individuels distinguent les trois calendriers.

Le calcul publié décale de deux ans les barèmes de CSG, TVA et minoration des pensions ainsi que leurs effets. En 2030, première année active, il prend cependant la reprise d’allègements du millésime **2030**. L’autre décision consiste à appliquer aussi à cette ligne le millésime **2028**, puis à dérouler son échéancier sans rappel. La bascule sectorielle de P3 en 2029 demeure dans les deux cas. [Règle publiée](../../../scripts/arbitrages_macro.py#L152) · [40 comparaisons par exercice et par programme](votes_report.csv).

| Année | P2 reprise courante / intégrale | P2 gain direct courant / intégral | P3 reprise courante / intégrale | P3 gain direct courant / intégral |
|---|---:|---:|---:|---:|
| 2028–2029, chaque année | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 |
| 2030 | 3,45 / 0,75 | 52,22 / 49,52 | 5,50 / 0 | 65,83 / 60,33 |
| 2031 | 4,80 / 2,10 | 112,99 / 110,29 | 5,50 / 5,50 | 125,67 / 125,67 |
| 2032 | 4,80 / 3,45 | 151,71 / 150,36 | 5,50 / 5,50 | 188,25 / 188,25 |
| 2033 | 4,80 / 4,80 | 151,55 / 151,55 | 5,50 / 5,50 | 188,25 / 188,25 |
| 2034 | 4,80 / 4,80 | 151,23 / 151,23 | 5,50 / 5,50 | 188,25 / 188,25 |
| 2035–2037, chaque année | 4,80 / 4,80 | 145,95 / 145,95 | 5,50 / 5,50 | 188,25 / 188,25 |

Les reprises et les gains sont en Md€ 2026. Pour P2, les deux minorations de 1,5 point en 2030 et 2031 laissent des économies nettes de pensions de 5,76, 5,60 et 5,28 en 2032, 2033 et 2034. Le rattrapage du sixième exercice tombe en 2035. Les deux lectures du report donnent à P1 et P4 des gains identiques à chaque exercice, car leurs reprises sont nulles. Pour P2, le report intégral laisse aux établissements 2,70 + 2,70 + 1,35 = **6,75 Md€** de plus en cumul 2028–2037. Pour P3, il leur laisse **5,50 Md€** de plus en 2030. Les années suivantes ne comprennent aucun recouvrement rétroactif.

| Dette en % du PIB | 2032, courant / intégral | 2037, courant / intégral | Dette 2037 supplémentaire en Md€ courants, intégral moins courant |
|---|---:|---:|---:|
| P1 | 131,528 / 131,528 | 133,680 / 133,680 | 0 |
| P2 | 130,387 / 130,462 | 133,961 / 134,122 | +6,537 |
| P3 | 130,056 / 130,162 | 132,761 / 132,896 | +5,441 |
| P4 | 130,455 / 130,455 | 132,458 / 132,458 | 0 |

**Calcul des écarts.** Le point de départ est le résultat stocké du report au millésime courant. L’écart de reprise `e` vaut intégral moins courant. Comme dans le vote publié, la demande en transferts varie de `−e`. La réponse d’activité s’applique aux variations successives du niveau, avec réponse de cinquième année prolongée jusqu’en 2037. Au taux marginal commun `r`, l’écart de primaire courant `p` vaut l’indice des prix fois la somme de `e` et du retour des prélèvements sur le PIB réel additionnel. L’écart d’intérêts vaut `r × (écart de dette à l’ouverture − p/2)/(1−r/2)`. Les ajustements stock-flux sont communs. La dette varie de l’écart d’intérêts moins `p`, et les ratios utilisent le PIB révisé. Un écart de dette subsiste après convergence des reprises annuelles. Le CSV donne les deux déficits en % du PIB avec un signe positif pour un besoin. Le suffixe « courant » des ratios désigne le calendrier de reprise, celui des écarts de solde et de dette désigne des Md€ de l’exercice. [Réponse de la demande et dette](../../../scripts/simulate_macro_trajectories.py#L49) · [Prolongation à 2037](../../../scripts/arbitrages_macro.py#L117).

**Pourquoi la dette supplémentaire peut sembler faible.** En cumul 2028–2037, tout en Md€ courants, la perte directe de P2 est de 7,431 après conversion par les indices annuels. Le retour de prélèvements sur l’activité supplémentaire réduit le besoin de 2,690 et les intérêts ajoutent 1,796, soit 6,537 de dette. Pour P3, 5,959 − 2,157 + 1,639 = 5,441. Il s’agit du mécanisme du modèle. La réponse de la demande à une reprise d’allègements d’entreprise y suit conventionnellement celle des transferts. Les résultats sont sensibles à cette hypothèse.

**Arbitrage à inscrire dans le vote.** Pour P2, désigner les cohortes d’allègements P2-02 concernées dès la première année active et les droits déjà acquis. Pour P3, préciser si les 5,50 Md€ deviennent exigibles en 2030 ou en 2031. Les taux de TVA et de CSG et les dates de minoration des pensions sont identiques entre les deux reports. L’arbitrage porte sur la première reprise exigible et ses effets cumulés.

**Contrôle local.** Depuis la racine, avec TEMP et TMP privés, `uv run --no-sync --no-cache python -B synthese/v3/consolidation_comptes/votes.py` contrôle les trois CSV. `uv run --no-sync --no-cache python -B -m pytest -p no:cacheprovider -q tests/test_fil1_votes.py` contrôle dates, prix, volumes, marges, versement, identité de la translation sur dix ans et stocks. Les montants des CSV précèdent l’arrondi de lecture des tables.
