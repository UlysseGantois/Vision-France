# Quatre promesses à l’épreuve des comptes

**Chantier B · 31 décembre 2026 · base `de332ec` · arrêt pour arbitrage**

Le point qui change le plus la lecture est le coût de la trajectoire héritée. En 2032, le moteur projette déjà **6,88 % de déficit et 134,09 % de dette sur PIB sans mesures nouvelles**. Les votes qui ramènent le déficit sous 3 % en 2029 demandent aux ménages et aux entreprises un effort qui dépasse largement le financement des seules variantes. Ils changent aussi le partage des gains annoncé par chaque scénario.

Le code de référence reproduit les comptes publiés. Plusieurs calendriers écrits divergent des flux simulés. La réalisation des économies, les embauches et la disponibilité des services restent à démontrer. **P1** n’explicite pas comment couvrir toute la dépense courante si l’emprunt est réservé aux actifs. **P2** dégage une marge à condition de retirer effectivement des prestations et des missions. **P3** garantit un revenu avant de garantir le trajet et reprend une partie des baisses fiscales dans le vote complémentaire. **P4** ne garantit le temps libéré que là où des remplaçants sont réellement disponibles. Ces limites n’imposent aucun classement.

[Comptes année par année](trajectoires.md) · [Registre des flux](flux.csv) · [Préalables et replis par couple](blocs.csv) · [Sources et portée des études](preuves.md) · [R1, R3 et R5](contrats.md) · [Dépendances et première année](dependances.md) · [Annexe de décision](annexe.md) · [Contrôles et contradictions](controle.md)

## 1 · Ce qui se passerait sans les quatre programmes

**[Estimation ordre de grandeur]** Le [moteur existant](../../../scripts/simulate_macro_trajectories.py#L464) appelle lui-même `annual_budget(..., False, False)` puis `trajectory`. Les quatre champs `temoin` sont identiques, y compris les intérêts, les prix et les ajustements stock-flux. Aucune intervention sur les entrées. Le [modèle](../../modele-macro.json) part en 2027 d’une dépense conventionnelle de 1 787 Md€ (1 786 dans le cadrage documentaire), d’un déficit de 5 % et d’une dette de 122 % du PIB. Les préparatifs du 06 sont supposés absorbés dans ce socle, pour 0,05 / 0,05 / 0,10 / 0,15 Md€ en P1–P4. La place réellement disponible reste inconnue.

| Témoin commun | 2027 | 2028 | 2029 | 2030 | 2031 | 2032 |
|---|---:|---:|---:|---:|---:|---:|
| Solde en % du PIB | −5,00 | −5,29 | −5,76 | −6,15 | −6,51 | −6,88 |
| Dette en % du PIB | 122,00 | 123,71 | 125,85 | 128,30 | 131,06 | 134,09 |

Les recettes et la dépense primaire suivent le PIB tendanciel, avec +1 % en volume et +2 % de prix chaque année. Leur différence reste à −2 % du PIB témoin. Le refinancement progressif à 4,656 % et les nouveaux emprunts portent les intérêts de 93,89 à 177,21 Md€ courants. Le taux marginal reste indépendant du scénario. L’[autre convention, § 9.2](../../scenarios-globaux.md#L1226), impose chaque année un déficit total de 5 % et un ajustement stock-flux nul. Elle donne 122 au départ, puis dette précédente / 1,0302 + 5, soit **128,71 %** en 2032. Les 5,38 points de différence existent avant tout choix sectoriel.

Le témoin est une extrapolation conditionnelle. Il ne chiffre séparément ni le vieillissement spontané, ni chaque engagement déjà voté, ni les chocs d’offre. Le moteur s’arrête en 2032. Les [prolongations à 2037](../../../scripts/arbitrages_macro.py#L117) ajoutent leurs propres conventions sur le refinancement, la réponse d’activité et l’arrêt des achats nets d’actifs. Leur chemin `sans_vote` conserve les 18 choix. Aucun témoin natif supplémentaire n’est fabriqué.

## 2 · Ce que les mesures ajoutent directement

**[Estimation ordre de grandeur]** En Md€ constants 2026 par an, signe positif pour une amélioration. Recettes après pertes moins fonctionnement, investissement et transferts nets des économies. Les trois barèmes nationaux supplémentaires sont nuls au centre. Les achats d’actifs financiers passent par la dette. Les cinq années sont des niveaux annuels, le cumul sans actualisation est calculé avant arrondi des lignes.

| Direct primaire | 2028 | 2029 | 2030 | 2031 | 2032 | Cumul |
|---|---:|---:|---:|---:|---:|---:|
| P1 | −25,67 | −28,23 | −37,68 | −46,49 | −52,02 | −190,09 |
| P2 | −1,05 | +1,42 | +4,91 | +8,62 | +14,05 | +27,95 |
| P3 | −2,40 | −4,86 | −9,62 | −14,24 | −17,52 | −48,64 |
| P4 | −2,26 | +0,16 | −3,91 | −3,28 | −4,95 | −14,23 |

**Trois périmètres à garder séparés.** Les soldes statiques des [paniers](../../scenarios-globaux.json), bornes croisées min / centre / max en 2032, sont P1 −99,34 / −55,33 / −18,30, P2 −14,60 / +14,05 / +43,22, P3 −50,30 / −17,52 / +9,48, P4 −31,33 / −4,95 / +28,59. P1 retire 3,29 du 12 et 0,018 du 05 déjà comptés en intérêts pour passer au primaire. Les intérêts effectifs du moteur sont recalculés sur la dette consolidée. L’ancien exercice de cibles H, avec emprunt sectoriel séparé, ne fournit ni un revenu ni le témoin. Les variantes prudent et favorable du moteur font varier les produits et économies en gardant l’essentiel des dépenses centrales. Elles ne reproduisent pas les bornes statiques.

## 3 · Ce que le moteur transforme en solde et en dette

**[Estimation ordre de grandeur]** Résultats centraux 2032. Les écarts comparent chaque scénario au témoin de la même année. Les deux colonnes en Md€ sont courantes.

| Panier | Solde % PIB | Δ solde en points | Δ solde Md€ | Δ dette Md€ | Dette % PIB | Δ dette en points |
|---|---:|---:|---:|---:|---:|---:|
| P1 | −7,90 | −1,02 | −41,11 | +121,98 | 135,58 | +1,49 |
| P2 | −6,52 | +0,36 | +13,45 | −19,56 | 133,81 | −0,28 |
| P3 | −7,12 | −0,24 | −10,44 | +25,63 | 133,95 | −0,15 |
| P4 | −6,84 | +0,04 | +0,52 | +2,25 | 133,65 | −0,45 |

Le modèle fait réagir l’activité aux variations des dépenses et prélèvements. Chaque Md€ réel d’activité supplémentaire rapporte par hypothèse 0,444 Md€ réels. Le déflateur est commun. Le [calcul annuel](trajectoires.md) sépare l’effet de l’encours de celui du PIB au dénominateur, y compris quand leurs signes divergent.

- **P1** emprunte 10,99 Md€ courants de plus dès 2028, mais le PIB simulé abaisse le ratio relatif de 1,38 point avant effet de l’encours. Le ratio passe au-dessus du témoin en 2031. Des ouvrages retardés peuvent faire disparaître ce premier avantage.
- **P2** réduit l’encours, mais la perte simulée de 6,19 Md€ de PIB réel en 2032 efface 0,26 point sur les 0,54 gagnés par l’encours. S’y ajoutent des actifs à financer, dont 4 Md€ 2026 de tirages en 2032, en dehors du solde.
- **P3** gagne 20,50 Md€ de PIB réel dans le calcul. L’encours ajoute 0,71 point, le PIB en retire 0,85. À 75 % de la réponse d’activité du modèle, la dette atteint **134,38 %**, au-dessus du témoin. Le signe est fragile.
- **P4** reçoit 5,45 Md€ réels de retours pour 4,95 de coût primaire, puis paie 0,05 Md€ courants d’intérêts supplémentaires. La légère amélioration du solde annuel coexiste avec une dette en euros plus élevée. Aucun tableau de garde n’entre dans cette réponse d’activité.

**Même contrôle pour les quatre paniers en 2032.** Le courant correspond ici aux recettes moins fonctionnement et transferts, hors intérêts et investissement. L’ajustement stock-flux (ASF) est annuel. Les trois sensibilités donnent des niveaux de dette. Le cas prudent inclut +100 points de base, le favorable conserve le taux central.

| Panier | Courant Md€ 2026 | ASF Md€ courants | Dette % avec réponse à 75 % | Prudente | Favorable |
|---|---:|---:|---:|---:|---:|
| P1 | −19,16 | +0,45 | 136,79 | 138,09 | 135,52 |
| P2 | +26,14 | +4,51 | 133,75 | 136,70 | 133,31 |
| P3 | −6,81 | 0 | 134,38 | 137,02 | 133,50 |
| P4 | +1,56 | +2,82 | 133,94 | 136,46 | 133,01 |

Les prélèvements sectoriels nets sont assimilés à du revenu disponible en moins. Cette simplification traite mal une taxe sur le capital, un prix carbone ou une baisse des coûts fixes. La dépense d’investissement produit une réponse avant preuve de livraison. L’offre de travail, les importations spécifiques et le risque de taux propre à chaque coalition restent hors de cette boucle. Sous +100 points de base, les niveaux de dette passent à 138,00 / 136,20 / 136,33 / 136,02 %. Ce stress frappe aussi la dette héritée. Il ne mesure pas un surcoût causal des seuls paniers. L’écran européen additionne les écarts de croissance de la dépense primaire nationale nette des variations de recettes discrétionnaires, convertis en euros sur la base de l’année précédente. Il est déjà à +55,52 Md€ courants en 2029 chez le témoin, contre +94,27 / +57,91 / +79,59 / +69,37. Le modèle ne fournit plus de plafond annuel après 2029. Aucun constat juridique n’en découle.

## 4 · Ce que coûterait le choix supplémentaire

Les [votes simulés](../../scenarios-globaux.md#L1632) visent un déficit inférieur à 3 % en **2029**. Ils commencent en 2028 et montent jusqu’en 2030. Les points indiqués s’ajoutent aux variantes. Gain direct de 2032 en Md€ 2026, reprises et pensions comprises. Le témoin seul présente en 2029 un écart comptable à 3 % de 91,60 Md€ courants au PIB initialement simulé. Le montant du vote qui le comblerait avec rétroactions reste inconnu.

| Vote éventuel | Points CSG activité / TVA normale | Gain bas / central / haut | Déficit 2029 → 2032 → 2037 en % | Dette 2032 en % |
|---|---:|---:|---:|---:|
| P1 | 15 / 10 | 181,96 / 226,14 / 251,07 | 2,76 → 2,97 → 3,78 | 123,24 |
| P2 | 4 / 14 | 138,69 / 151,23 / 159,98 | 2,90 → 3,13 → 4,74 | 124,67 |
| P3 | 10 / 11 | 160,74 / 188,25 / 204,30 | 2,73 → 2,96 → 4,25 | 123,10 |
| P4 | 17 / 0 | 125,40 / 175,60 / 203,03 | 2,68 → 2,95 → 4,30 | 123,48 |

L’écart à 3 % redevient positif dès 2029 dans les quatre stress de vote, qui cumulent rendements nationaux bas et taux majorés. P2 dépasse aussi ce seuil au centre en 2032. Le test de report donne en 2032 une dette de 131,53 / 130,39 / 130,06 / 130,46 % pour P1 à P4. Les reprises de P2 et P3 suivent le millésime courant après deux années d’attente, comme l’explique l’[annexe A7](annexe.md). Les simulations extrapolent très loin les réactions de revenu et de consommation. Le seuil, la vitesse d’ajustement et les payeurs sont trois choix distincts. Atteindre le seuil une année ne garantit aucune stabilisation durable.

**Incidence du vote.** La variation du PIB réel est mesurée par rapport au même panier sans vote en 2032. L’écran de 2029 est en Md€ courants. La première dette de 2037 conserve le vote seul, la seconde ajoute la décision de repli décrite pour chaque scénario.

| Panier | TVA normale théorique finale | Reprise 2032 | Économie nette pensions 2032 | Δ PIB réel 2032 | Écran 2029 après vote | Dette % 2037 vote / avec repli |
|---|---:|---:|---:|---:|---:|---:|
| P1 | 30 % | 0 | 0 | −192,16 | −44,72 | 122,52 / 122,34 |
| P2 | 34 % | 4,80 | 5,28 | −127,27 | −50,42 | 127,05 / 127,06 |
| P3 | 34 % | 5,50 | 0 | −159,85 | −45,18 | 123,69 / 123,47 |
| P4 | 20 % | 0 | 0 | −149,49 | −63,07 | 123,74 / 123,66 |

Les reprises, économies et variations d’activité sont en Md€ 2026. TVA de départ du test à 20 %, portée à 23 % par la variante P3 avant ajout des 11 points à terme. Le modèle garde le déflateur commun tout en faisant varier la transmission de TVA pour les indexations. Il ne chiffre pas un nouvel équilibre des prix. Dans P2, les deux minorations continuent de peser en 2032 sans nouvelle minoration cette année-là. Le gain combine 42,907 de CSG, 98,242 de TVA nette, 5,28 de pensions et 4,8 de reprise. Le rattrapage est supposé au sixième exercice. La réduction des commandes militaires de 2037 peut alléger la dette en euros tout en réduisant assez le PIB pour relever le ratio.

**Qui paie avant de voir le service ?** Pour le même [salarié fictif](../../../scripts/replis_macro.py#L10) à 18 000 € de revenu d’activité et 6 000 € de panier hors taxe, le surcroît annuel de prélèvement du vote en 2030 atteint environ 3 103 / 1 387 / 2 295 / 2 960 € pour P1 à P4. Le test applique au revenu une base corrigée par (1 − hausse CSG en fraction / 0,6) puissance 0,1, puis le supplément de CSG. Il ajoute au panier 80 % des points de TVA supplémentaires. Le prélèvement calculé exclut la perte de revenu liée au changement d’activité, les effets indirects sur les prestations et la valeur des services propres à chaque vision. Il ne chiffre donc ni un ménage moyen ni une perte nette après services.

### P1 · Investir et protéger ensemble en Europe

**La promesse tient-elle ?** Les achats communs peuvent éviter la duplication d’un équipement si le partenaire le livre aussi en crise. La conversion des primes peut financer des remboursements si elle coïncide avec leur migration. Ces deux conditions sont indépendantes. En 2032, même en réservant toutes les recettes au courant, fonctionnement et transferts dépassent les recettes de **19,16** (7,2265 + 47,30 − 35,3696). Toute la différence ne constitue pas un droit permanent. Il faut nommer les charges temporaires et les financements pérennes avant de présenter l’emprunt comme réservé aux actifs.

**Décision à l’ouverture.** Publier avec D098 l’accord financier avant investiture. Subordonner la tranche de 26,25 à D075 et D076, tester la défaillance d’un partenaire et la reprise des paiements de santé. Un départ anticipé peut retirer au chantier un technicien nécessaire à la maintenance. Suivre heures qualifiées disponibles et délais de relève, primes réellement supprimées et remboursements servis par cohorte. La migration reporte du privé vers le public une partie des paiements. Les 26,4 de primes évitées n’ouvrent aucun second crédit.

**Compromis.** Les assurés et les bénéficiaires de capacités communes gagnent en protection. Les actifs et consommateurs paient le vote, y compris ceux dont la prime diminue peu. Différer les marchés protège les droits acquis au prix des commandes locales. Réduire ensuite la contribution européenne jusqu’à 1,901 par an exige l’accord des partenaires et peut défaire la mutualisation recherchée.

### P2 · Liberté de produire, autorité de l’État

**La promesse tient-elle ?** Les retraits du 12 dégagent 12 d’achats et missions plus 26 de prestations nettes moins 3 de transition. Les autres choix absorbent 20,95 des 35. Une moindre économie de 14,05 efface donc la marge directe, toutes choses égales par ailleurs. Les économies ne libèrent ni un soudeur nucléaire ni une équipe hospitalière de nuit par simple transfert de crédits. Taxer le foncier ou la congestion peut en réduire l’assiette à mesure que le comportement recherché apparaît.

**Décision à l’ouverture.** Résoudre d’abord le décalage entre les premiers crédits de robotisation annoncés en 2029 et les 1,70 déjà comptés en 2028 (besoin du 02 de 1,58). Pour chaque suppression, rapprocher droits restant dus, substitution locale et économie encaissée avant nouvelle baisse. D008 et D009 doivent distinguer créances acquises et nouvelles entrées. Réserver les mêmes spécialistes une seule fois entre nucléaire, défense et maintenance. Mesurer délais de remise en service et investissements supplémentaires des établissements aidés, en contrôlant les marges. La recette peut manquer avant la livraison industrielle.

**Compromis.** Les entreprises bénéficiaires et les usagers de la continuité régalienne gagnent si les moyens arrivent. Les bénéficiaires évincés et les administrations de reprise portent la transition. Le vote reprend 4,8 d’allègement net à terme et minore de 1,5 point chacune des deux premières revalorisations de pensions de base. Les retraités non protégés et les acheteurs au taux normal contribuent. Réduire ensuite les séries militaires jusqu’à 4 par an préserve l’entretien et ralentit le renouvellement promis.

### P3 · Changer de métier sans quitter son territoire

**La promesse tient-elle ?** Pour une salariée sans voiture qui termine à 22 heures, le poste doit exister, le dernier retour fonctionner, la place de formation être disponible et le revenu rester suffisant après trajet et achats. Un atelier concentré dans un pôle peut élargir les débouchés des communes desservies tout en éloignant les autres. D025 désigne qui répond d’un retour manqué. Les premiers contrats sont annoncés en 2029, tandis que 0,275 de mobilité et la première cohorte de 160 000 équivalents bénéficiaires figurent dès 2028. Identifier les véhicules et contrats existants couvrant cet intervalle.

**La chaîne financière.** En 2032, 800 000 places additionnelles et la garantie résiduelle de cinq mois coûtent chacune 2,8. Avec 0,6 de conseil et d’équipement, le 06 coûte 6,2. Sur des tranches et employeurs distincts à rapprocher au niveau de la paie, +5 de cotisations restaurées, −6 d’allègements, +0,5 et −0,5 de bonus-malus, +3,8 de mutualisation donnent 2,8 de recettes, donc **3,4 de besoin**. Une baisse des coûts fixes du 12 et une hausse du coût d’une embauche peuvent toucher des établissements différents. Le [dossier 06](../../../themes/06-travail-retraites/dossier.md#L317) ne promet aucune recette nette de sanctions au centre.

Le 12 dégage seulement 27,448 de TVA − 15 de baisses productives − 12,20 de dépenses = **0,248** dès 2029, après 0,50 de préparation en 2028. Les 4,20 d’achats publics se compensent. Le dividende carbone consomme déjà les 3,6 de produit net de remboursements. Aucune de ces masses ne finance une seconde fois les dessertes de 1,255. Le vote reprend dès 2029 **5,5 des 11** de C3S et de foncier, en plus de la TVA supplémentaire. Si le commerçant absorbe la hausse, sa marge peut se contracter avant toute embauche. S’il la transmet, le ménage peut réduire ses achats. Le cas d’entreprise utilise encore 20 % au départ, limite détaillée en A5. Si le repli de 2037 est retenu intégralement, il reste les 4 de CFE sur les 15 initiaux.

**Décision à l’ouverture.** Croiser D041, D073 et D074 avec les paies, rôles fiscaux, prix et dates des compensations. Par bassin et horaire, compter les offres compatibles avec un aller-retour porte à porte, les places nouvelles effectivement suivies et l’emploi conservé à six mois sans déménagement. Comparer les résidents desservis et les autres avant et après ouverture, en tenant compte de la sélection des pôles. Mesurer revenu net de trajet, garde, TVA et prestations, y compris pour un ménage sans allègement. Les conducteurs des courses scolaires et sanitaires et les formateurs sont disputés. Sans retour ni compensation opérationnelle, maintenir les droits engagés et différer l’extension. Les ménages captifs et les entreprises imposées supportent le décalage. Préférer la proximité à une mobilité résidentielle plus large reste un choix collectif.

### P4 · Partager le temps et préserver les lieux de vie

**La promesse tient-elle ?** Réduire les horaires peut améliorer la fidélisation. Sans personnel supplémentaire, les mêmes heures manquantes reviennent en rappels, heures supplémentaires ou aide familiale. Les 240 000 postes de relève à 50 000 € représentent 12 par an en 2032. Les soins à domicile, les formations et les absences militaires mobilisent les mêmes compétences. Les plafonds d’eau et la rénovation du bâti limitent aussi les possibilités de substitution locale.

**Décision à l’ouverture.** D036, D037 et D054 demandent une semaine réelle avec gardes, trajets, repos et absences, suivie des interventions manquées et du temps reporté sur les proches. En 2032, 78 000 anciens × cinq jours donnent 390 000 journées, contre 600 000 financées. Le [scénario](../../scenarios-globaux.md#L838) assume 54 000 rappels de huit jours et 24 000 de sept, sous vote et relève civile. Sans ce vote, 210 000 jours disparaissent pour 0,042 de moindre dépense. Vérifier aussi les distributions après financement des relèves avant d’inscrire D077.

**Compromis.** Le 12 apporte 20 des 33,604 de recettes en 2032 et teste ensuite une érosion annuelle de 2 % du produit initial. Distinguer les prélèvements indépendants des clubs dont le refus ne retire aucune recette propre (D071). Les salariés effectivement remplacés et les personnes accompagnées bénéficient du temps libéré. Les actifs paient la CSG même dans les branches en attente. Différer un palier préserve les tournées et crée une inégalité temporaire. Retirer jusqu’à 2,215 de soutiens industriels annuels en 2037 reporte une part de la conversion sur les exploitants. L’égalité de calendrier et la continuité du service peuvent alors entrer en conflit.

## Décision proposée

Avant toute généralisation, traiter le contrôle des réorientations non documentées (A1), les replis inconnus (A2), le départ de TVA (A5) et le report des reprises (A7). Demander pour chaque ouverture la capacité livrable, le payeur et la conduite à tenir en cas d’échec. Arbitrer séparément les écarts de calendrier de l’[annexe](annexe.md) et la trajectoire de redressement héritée. Les [contrats](contrats.md) autorisent à tester la conservation des quatre masses R3 sur des exemples construits. Ils ne renseignent pas la répartition des mesures réelles dans les fiches réservées. Les 72 variantes et les 72 choix restent intacts. Aucun résultat de cette lecture ne vaut validation juridique, attribution partisane ou preuve de compréhension humaine.
