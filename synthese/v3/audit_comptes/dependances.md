# Quelles décisions précèdent le premier euro ?

**Audit interne du 31 décembre 2026 sur `de332ec`.** Les quatre sélections retrouvent exactement leurs 109 conditions suspensives, les pièces exigées et leurs clauses d’échec. La trajectoire suppose que les pièces arrivent à temps. Les comptes ne datent ni la levée de chaque condition ni la fraction du flux à suspendre en cas de refus. Un écart change le sens du solde de P3 sur le thème 11. Sur cinq exercices, la ligne sanitaire passe d’un besoin sectoriel de 1,191 Md€ à un excédent simulé de 0,6153 Md€. La recette commence avant la décision pénale nationale. Il faut d’abord vérifier le vote des accises et le financement des places.

## Du registre aux choix réellement réunis

Le [contrôle](dependances.py) repart des 18 manifestes désignés par la [taxonomie](../../../themes/taxonomy.json). Il recalcule les clés métier et confronte aux [113 entrées actives](../../registre-dependances.json) la variante, le thème source, la cible et le texte de la condition. Les identifiants D001 à D113 sont uniques, D114 reste libre. Pour chaque ligne de la [matrice](../../matrice-dependances.json), les quatre cibles du thème demandé sont classées une fois chacune. Les 452 couples dirigés comprennent 444 cas sous conditions, 8 compatibles et aucune incompatibilité.

Les [choix et ajustements](../../scenarios-globaux.json) couvrent chacun les 18 thèmes. Les 72 variantes apparaissent chacune une fois sur les quatre listes réunies. Pour chaque dépendance, on prend le choix du thème source, puis le choix du thème cible **dans le même programme**. Les ajustements citent aussi les quatre couples directement compatibles. La comparaison intégrale des autres couples retrouve condition, cible, préalable, repli et rang du [modèle, rubrique `simulation.priorites`](../../modele-macro.json).

| Programme | Couples retenus | Compatibles | Critiques an 1 | Structurelles ans 2–3 | Accompagnement | Suspensives |
|---|---:|---|---:|---:|---:|---:|
| P1 | 29 | D026 et D051 | 7 | 12 | 8 | 27 |
| P2 | 28 | Aucune | 7 | 13 | 8 | 28 |
| P3 | 30 | D089 | 7 | 14 | 8 | 29 |
| P4 | 26 | D080 | 7 | 10 | 8 | 25 |
| Ensemble | 113 | 4 | 28 | 49 | 32 | 109 |

Les quatre compatibilités conservent une vérification concrète. Pour D026, obtenir la puissance à l’heure de recharge. Pour D051, simuler une panne pendant la reprise des remboursements. Pour D089, identifier les retours déjà payés. Pour D080, rapprocher la recharge de la nappe et les prélèvements en amont. Conserver ces tests dans le dossier d’exécution des couples compatibles. D036, D087 et les deux compatibilités de D110 concernent des cibles différentes de celles retenues.

## Ce qui peut arrêter l’an 1

Le modèle prend 2027 pour point de départ, puis cinq exercices de 2028 à 2032. Le script contrôle le rattachement des 72 échéanciers civils, les conditions des 58 lignes d’assiette et les montants annuels de chaque série statique, basse, centrale et haute. Les 28 priorités portent sur **24 choix distincts**. Quatre paires portent sur une même variante, D008 et D009 dans P2, D004 et D005 puis D073 et D074 dans P3, D036 et D037 dans P4. Imputer deux fois le montant de cette enveloppe à deux échecs surestimerait le risque.

| Programme | Sept conditions à instruire avant le premier engagement concerné | Décision exposée et repli |
|---|---|---|
| P1 | D006 livraisons du réseau, D013 accords industriels, D030 dette des offices, D038 financement des départs, D050 couverture santé, D075 maîtrise d’ouvrage, D108 mandat européen | Écarter les lots dépourvus de capacités et les acquisitions sans couverture, décaler les nouvelles cohortes, maintenir les soins et droits ouverts, borner la coopération aux mandats consentis. |
| P2 | D001 fournisseurs nucléaires, D008 couverture du crédit industriel, D009 autorisations, D017 disponibilité militaire, D028 desserte des gares, D048 essai sanitaire de nuit, D110 fournisseurs de substitution | Protéger maintenance et créances acquises. Différer les lots et avantages sans décision, réduire les capacités annoncées, conserver la permanence locale et limiter le foncier ouvert. |
| P3 | D004 acompte du dividende, D005 différentiel carbone, D025 autorité de mobilité, D041 simulation sur les paies, D052 compétence pour réallouer les soins, D073 compensation locale, D074 TVA | Coupler dividende et collecte, limiter la mobilité aux contrats signés, conserver le barème et l’autorité sanitaire antérieurs en cas d’échec. Reporter la fraction fiscale sans compensation. |
| P4 | D007 compétences sur l’eau, D015 classement des participations, D036 tableaux de garde, D037 paies et financement, D054 tournées à domicile, D077 registre patrimonial, D100 financement des pactes | Maintenir les services existants, différer les acquisitions et paliers non couverts, limiter les tournées aux équipes garanties, retirer le produit fiscal dépendant du registre et préserver les droits obligatoires. |

**Premier contrôle à ajouter.** Dater le fait générateur par ligne, le responsable, la pièce attendue, les engagements irrévocables et le produit ou crédit effectivement reportable. Un flux dès 2028 sur une variante sans priorité d’an 1 appelle un examen. Le test relève respectivement 7, 4, 9 et 8 clés comportant au moins une recette, perte ou économie de montant central non nul. Cela inclut les flux indépendants d’une autorisation ultérieure. Le champ `flux_2028_sans_priorite_an1` donne les clés exactes.

### Contrôles de calendrier et de financement par programme

Les montants ci-dessous reprennent les hypothèses internes au centre en Md€ constants 2026. Pour retrouver chaque ligne, utiliser la clé Pn–thème dans `simulation.depenses_civiles`, `simulation.assiettes` et les `simulation.ressources` du scénario. Les [calendriers écrits](../../scenarios-globaux.md) détaillent l’ordre des opérations aux sections 1 à 4.

* **P1.** La première tranche de 26,25 dès 2028 comprend 25 de travaux et 1,25 de fonctionnement. Le calendrier 2028 la soumet à D075 **et D076**, classée structurelle des ans 2–3. La clause de D076 vise toute tranche supplémentaire. Identifier avant le premier vote le montant déjà autorisé et la fraction additionnelle qui exige une couverture. D082–D083 supposent dessertes et assiette résiduelle avant le service de repas. Le modèle retient déjà 0,065 en 2028. Ventiler tarifs encaissés sur repas livrés et contribution effectivement votée. Les études de santé peuvent en revanche commencer avec une recette de migration nulle en 2028.
* **P2.** Le calendrier 2029 parle des premiers crédits de robotisation. Le compte P2-02 inclut 1,70 de transferts dès 2028. Les besoins nets annuels de 1,58 / 2,93 / 4,28 / 5,63 / 3,93 se retrouvent en ajoutant 0,10 de gestion et la perte fiscale puis en retranchant 0,97 de moindre dépense. Aligner la date d’ouverture sous D008–D009 et identifier les droits déjà acquis. L’extinction du crédit en 2032 supprime le gain d’un nouveau gel. Le thème 14 inscrit 0,012 de transferts dès 2028. Déterminer la part relevant du crédit payable d’intégration de l’IA sous D086. Obtenir la couverture de chaque cohorte avant son ouverture. D078 concorde avec deux années de déclaration à blanc puis une première recette en 2030.
* **P3.** D069 figure en accompagnement. Les 0,3098 de recettes de P3-11 en 2028 supposent déjà des votes fiscaux et une avance de trésorerie. Séparer ces votes des délais de soins et des recours D066–D068, qui conditionnent la décision nationale en 2032. Les services utiles peuvent se poursuivre même si cette décision est reportée. D073–D074 montrent comment distinguer les étapes. En 2028, P3-12 porte 0,50 de préparation et zéro recette. Le basculement fiscal commence en 2029. Sur P3-01, le produit carbone de 0,72 en 2028 couvre déjà 0,72 de dividende, avant la perte d’accise de 0,20. Réviser ensemble acompte et produit si D004 ou D005 échoue.
* **P4.** D080 est compatible avec le choix énergétique, mais D081 attend la désignation des autorités du bassin. Les 0,030 inscrits dès 2028 en P4-13 précèdent la contractualisation des volumes annoncée en 2029. Isoler les volumes déjà taxables, contrôler les tarifs et prévoir un financement de remplacement si la collecte est différée. Le calendrier patrimonial place les premières liquidations contrôlées en 2029. La ligne P4-12 affiche 3,85 dès 2028. Son calcul décompose 19,25 / 5 et zéro sur les transmissions cette année-là. Ventiler les produits dépendant de D077 avant de les suspendre. Les droits à domicile et les relèves doivent partager des plannings vérifiés sous D036, D037 et D054.

## Deux échéanciers à rapprocher avant de conclure

**[Estimation ordre de grandeur]** Cumuls des cinq exercices, Md€ constants 2026. D regroupe fonctionnement, investissement et transferts civils bruts. R additionne les ressources sectorielles nettes centrales du poste, pertes signées incluses. Écart de besoin = (D − R) simulé − (D − R) sectoriel. Un écart négatif indique un besoin simulé plus faible sur la période. Les profils de déploiement peuvent relever d’une décision de programmation. Il manque le passage annuel entre conventions, avec obligations antérieures, dates d’ouverture et charge reportée après 2032. Les écarts ne s’additionnent pas aux trajectoires publiées.

### Thème 13, mêmes exercices 2028–2032

| Choix du programme et variante du dossier | D simulation | R simulation | D dossier | R dossier | Écart de besoin |
|---|---:|---:|---:|---:|---:|
| P1 · V4 | 3,1495 | 0,975 | 3,330 | 0,925 | −0,2305 |
| P2 · V1 | 2,5173 | 0,900 | 3,210 | 1,000 | −0,5927 |
| P3 · V2 corrigée | 1,7948 | 0,0828 | 2,100 | 0,066 | −0,3220 |
| P4 · V3 | 2,3133 | 0,450 | 2,670 | 0,375 | −0,4317 |

Le [tableau sectoriel](../../../themes/13-agriculture-alimentation/dossier.md#L156) distingue les produits fiscaux, les fermages et les repas servis. La préparation de 2027 est exclue des deux colonnes du dossier. Les quatre couples retrouvent le point central terminal du thème. Le cumul peut changer malgré cette égalité. Pour P1, le modèle cumule 0,57 d’investissement, le dossier 0,84. Pour P2, le produit décalé à 2030 atteint 0,20 puis 0,30 et 0,40. Pour P3, la recette foncière suit les transactions et les [fermages le stock louable](../../../themes/13-agriculture-alimentation/dossier.md#L261), qui démarre à zéro. Pour P4, l’hypothèse par cinquièmes anticipe le premier produit. Publier les coefficients révisés par instrument et leur justification avant toute substitution au profil de référence.

### Thème 11, cinq exercices à origines différentes

Le [tableau sectoriel, en M€ arrondis par administration](../../../themes/11-drogues-addictions/dossier.md#L462), va de 2027 à 2031. Le moteur va de 2028 à 2032. On compare cinq rangs de montée en charge, avec conversion des M€ en Md€. Un décalage uniforme d’un an conserverait les cumuls. Les différences observées dépassent les arrondis.

| Choix et variante | D simulation | R simulation | D dossier | R dossier | Écart de besoin sur cinq rangs |
|---|---:|---:|---:|---:|---:|
| P1 · V3 | 1,065 | 0,108 | 1,395 | 0,228 | −0,2100 |
| P2 · V1 | 1,6634 | −0,045 | 1,789 | −0,118 | −0,1986 |
| P3 · V2 | 4,0317 | 4,647 | 6,138 | 4,947 | −1,8063 |
| P4 · V4 | 1,5868 | 2,448 | 2,730 | 2,568 | −1,0232 |

Pour P3, les dépenses diminuent de 2,1063 et les recettes de 0,300. Les trois premières annuités sectorielles comprennent le financement des soins et du fonds transitoire. La trajectoire simule une montée différente et lisse le produit terminal par cinquièmes. Rapprocher séparément places livrées, commissions, fonds, recettes votées et amendes perdues. Renseigner la date réelle de bascule et son coût par administration avant de solder D069. Pour P1, maintenir l’exclusion des ventes commerciales sous D070. Pour P2, tester les charges de probation et les pertes d’amende avant D064–D065.

**Repli D071 à préciser.** La [matrice](../../matrice-dependances.json) demande de retirer les cotisations, accises et capacités de l’étape suspendue. Le [choix P4-11 et le repli détaillé](../../scenarios-globaux.md#L789) fixent à zéro les recettes publiques propres aux clubs. Si seuls les clubs échouent et que les autres mesures restent applicables, retirer au plus 0,160 de capacités entièrement évitables laisserait 0,450 de dépenses et 0,816 de recettes, soit +0,366 au lieu de +0,206 au régime central. Proposer dans la clause une mention explicite de la part nulle, du maintien des prélèvements indépendants et du réexamen des amendes si l’usage personnel change. Aucun gain automatique, les charges irrévocables restent à établir.

## Quels doubles comptes restent possibles ?

Les cinq reclassements SEC s’appliquent chacun une fois dans les programmes concernés. Les paires DC01 et DC02 exigent le choix industriel de P2 avec le choix fiscal de P3 ou de P4. Elles restent hors des quatre sélections. Une assiette commune, une même équipe ou un chantier partagé peuvent néanmoins faire échouer la trajectoire. Sur 16 conflits et 17 synergies, les choix réunissent trois conflits forts et dix synergies. Les onze ressources de la matrice sont examinées en retenant au moins deux variantes concernées par scénario. Cette règle décrit une concurrence possible, sans mesure du déficit de capacité.

| Programme | Corrections | Conflits et synergies par thèmes | Goulots retenus | Preuve à produire et conduite en cas d’échec |
|---|---|---|---:|---|
| P1 | Aucune | Conflit 05/17. Synergies 01/04 et 03/18 | 3 | D104 et D030. Affectation unique de chaque logement de sortie à la date d’entrée, avec distinction entre dette des offices et coût de l’aide. Ajuster les vagues d’accueil aux sorties garanties. D075. Donner un seul identifiant aux actifs sectoriels et à la tranche d’investissement du 12. |
| P2 | SEC01, SEC02 | Synergie 10/11 | 4 | D017, D001 et D110. Tester les réservations simultanées de fournisseurs, réduire les disponibilités promises en cas de collision. D064–D065. Un enquêteur, une affaire et un financeur par vacation. Protéger la permanence de nuit D048 des coupes du 12. Identifier contrat par contrat les 5 d’économies brutes dès 2028 et retirer les économies déjà imputées au logement ou au CIR. |
| P3 | SEC03 | Conflit 06/07. Synergies 02/07, 04/15, 08/11 et 09/07 | 5 | D011, D045 et D046. Réserver la place et l’heure du formateur une seule fois entre apprenti et adulte en reconversion. Décaler les admissions excédentaires. D089. Déduire les places de retour déjà achetées. D041. Recalculer les allègements et cotisations sur les mêmes paies. |
| P4 | SEC04, SEC05 | Conflit et synergie 01/13. Synergies 05/15 et 05/08 | 4 | D007, D080 et D081. Apparier par compteur le prélèvement brut, les restitutions et le volume résiduel, puis voter la charge cumulée. La baisse de volume peut toucher les deux recettes. Suspendre les autorisations non sécurisées. D036–D037. Simuler les paies et distributions après les autres barèmes. |

Le goulot « Puissance électrique locale disponible en pointe » cite le thème 01 dans `themes_en_competition`, tandis que ses cinq variantes concernées relèvent des thèmes 02, 04 et 14. Un filtre par thème peut donc exposer un avertissement absent d’un filtre par variante. Documenter le rôle du gestionnaire de réseau, puis distinguer le thème fournisseur des variantes utilisatrices ou indiquer les variantes pertinentes après instruction. D026 en P1 illustre l’intérêt d’une vérification au poste de raccordement.

## Quelle décision a réellement été chiffrée ?

Les 109 clauses `si_echec` décrivent une décision à prendre. Le [test de report et de décision supplémentaire](../../../scripts/replis_macro.py) chiffre deux expériences séparées. La première diffère la moitié d’un poste 2029 et la rattrape en 2030. La seconde suppose une nouvelle décision appliquée par cinquièmes de 2033 à 2037. Elle s’appuie sur les [arbitrages complémentaires](../../../scripts/arbitrages_macro.py). **[Estimation ordre de grandeur]** Les montants directs suivants sont en Md€ 2026. Ils sont antérieurs aux effets de demande et aux intérêts.

| Programme | Gain en 2029 puis dépense en 2030 | Plafond annuel en 2037 et incidence |
|---|---|---|
| P1 | 12,5 sur 25 de travaux du 12, puis −12,5. Les entreprises attendent les commandes. | 1,901 sur 3,802 du 18 sous réserve de négociation. Les partenaires réduisent les projets ou financent l’écart. Sans accord, gain nul. |
| P2 | 1,6 sur 3,2 d’achats militaires, puis −1,6. Les unités attendent. | 4 sur 8 d’investissement militaire. Les fournisseurs perdent des séries et les équipements sont renouvelés plus lentement. La reprise de 4,8 d’allègement industriel figure déjà dans l’arbitrage. |
| P3 | 0,57065 sur 1,1413 d’investissement industriel, puis −0,57065. Les bassins attendent leurs ateliers. | 11 d’allègements moins les 5,5 déjà repris, soit 5,5 au maximum. Les établissements supportent la reprise résiduelle, les compensations aux ménages subsistent. |
| P4 | 0,24 sur 0,48 d’aides du 06, puis −0,24. Les nouvelles branches attendent. | 2,215 sur 4,43 de transferts industriels. Les exploitants supportent davantage la conversion. Les acquisitions financières restent hors du montant. |

Le code contrôle ces bases et les cinq paliers. Un report n’annule ni la dette contractuelle ni les intérêts du décalage. Un refus de projet avant engagement peut supprimer simultanément une recette et une dépense, maintenir les préparatifs ou obliger à financer un service antérieur. Avant un nouveau calcul, associer à chaque condition les lignes touchées et la date du refus, réserver les droits déjà acquis, puis rejouer séparément le solde primaire, la trésorerie et la dette. Une date d’instruction, une décision de vote et une preuve d’exécution restent trois informations distinctes.
