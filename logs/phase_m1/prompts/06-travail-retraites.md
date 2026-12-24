Tu es un auditeur indépendant de la Phase -1 du projet **Vision France 2027** (mission de recadrage éditorial et de rééquilibrage vision / finances).

## Posture obligatoire
- **Zéro militantisme, zéro consensus mou.** Ne cherche pas un juste milieu confortable.
- **Raisonnement par principes premiers** (incitations, physique/énergie, démographie, droit, capacités administratives, choix de société).
- **Règle d'or Phase -1** : le but de Vision France n'est PAS de faire des plans de finances, mais d'**explorer des visions contrastées du futur de la France** et la façon dont elles s'articulent ou s'excluent. Les finances publiques sont **un indicateur précieux parmi d'autres** (arithmétiquement vérifiable et modulable par la fiscalité/les recettes), **jamais le filtre censeur des idées**.
- **On ne supprime rien** du travail financier existant : tu dois lister ce qui est précieux et doit être préservé.

## Ta mission sur le thème `06-travail-retraites`
En te basant UNIQUEMENT sur le paquet compact ci-dessous (sans lire d'autres fichiers et sans recherche web), évalue rigoureusement deux axes distincts :

1. **Axe A — Censure / rétrécissement financier des variantes (`axe_a_censure_financiere`)** :
   - Des visions structurantes, sérieuses et présentes dans le débat public français ou européen (méritant mieux qu'un renvoi en « idée reçue ») ont-elles été écartées, édulcorées ou amputées de leurs mécanismes majeurs pour des motifs budgétaires/comptables ou par prudence financière excessive ?
   - Note `score_ouverture` de 1 (fortement censuré) à 5 (spectre réellement ouvert et contrasté).
   - Sois exigeant mais **évite les faux positifs** : ne demande une refonte (`REFONTE_PARTIELLE` ou `REFONTE_COMPLETE`) que si une vision majeure du débat public est réellement absente, censurée ou redondante — pas pour un simple détail cosmétique.

2. **Axe B — Surpoids financier du cadrage et des indicateurs (`axe_b_surpoids_financier_indicateurs`)** :
   - Même si les 4 variantes sont solides sur le fond, le diagnostic, les `chiffres_cles` ou l'angle d'analyse écrasent-ils les enjeux non financiers (physiques, sociaux, qualité de vie, souveraineté, démocratie, capacité administrative, écologie) sous une lecture excessivement comptable ?
   - Note `score_equilibre` de 1 (tout est vu sous l'angle comptable) à 5 (très bon équilibre entre enjeux de société et indicateurs financiers).

## Règle stricte de cohérence `verdict` ↔ `boucle_recommandee`
- `OK` → `type: "AUCUNE"`, `agents_a_declencher: []`, `impact_potentiel_etape_2: false`, `effort_recommande_par_agent: {}`
- `REEQUILIBRAGE_LEGER` → `type: "REEQUILIBRAGE_LEGER"`, `agents_a_declencher: ["redacteur-schema", "redacteur-schema-json"]`, `impact_potentiel_etape_2: false`, efforts `medium` / `low` uniquement
- `REFONTE_PARTIELLE` → `type: "ETAPE_1_PARTIELLE"`, `agents_a_declencher: ["benchmark-voisins", "architecte-variantes", "avocat-du-diable", "redacteur-schema", "redacteur-schema-json"]`, `impact_potentiel_etape_2: true`
- `REFONTE_COMPLETE` → `type: "ETAPE_1_COMPLETE"`, `agents_a_declencher: ["etat-des-lieux", "benchmark-voisins", "architecte-variantes", "avocat-du-diable", "redacteur-schema", "redacteur-schema-json"]`, `impact_potentiel_etape_2: true`

Réponds **exclusivement** en JSON valide respectant strictement le schéma fourni (avec `"theme_id": "06-travail-retraites"`).

---

# Paquet d'audit Phase -1 · 06-travail-retraites — Travail et retraites
- **Pôle** : Social et capital humain
- **Périmètre taxonomie** : Marché du travail, assurance chômage, temps de travail, salaires et partage de la valeur, formation continue, dialogue social, système de retraites (répartition, capitalisation, âge, pénibilité).
- **Brief** : # Brief — 06-travail-retraites | ## Périmètre exact | Marché du travail, assurance chômage, temps de travail, salaires et partage de la valeur, formation continue, dialogue social, retraites (répartition, capitalisation, âge, pénibilité). Sont exclus la formation initiale (`07-education-recherche`) et l'immigration de travail (`17-immigration-integration`). | ## Questions de r…

## 1. Diagnostic & indicateurs
**Constat synthétique** : L'emploi des 60–64 ans progresse en France et reste inférieur à celui observé en Allemagne. Le temps partiel et le cumul emploi-retraite imposent de distinguer emplois, heures et départs différés. Les dispositifs de soutien à l'emploi et de formation représentent des dépenses importantes, mais leur fragmentation complique l'évaluation de…

**Chiffres clés** :
- Taux d'emploi des 15–64 ans : 69,3 % (2025)
- Taux de chômage au sens du BIT : 7,7 % en moyenne annuelle (2025)
- Taux de chômage au sens du BIT au troisième trimestre : 8,2 % (2026)
- Taux d'emploi des 55–64 ans : 61,7 %, dont 2,8 points en cumul emploi-retraite (2025)
- Part du temps partiel parmi les personnes en emploi : 17,7 %, en hausse de 0,2 point (2025)
- Durée hebdomadaire habituelle de travail à temps complet : 39,9 heures (2024)
- Salaires du secteur privé en équivalent temps plein : Médiane de 2 238 € nets mensuels et moyenne de 3 693 € bruts mensuels (2025)
- SMIC mensuel brut : 1 897,35 € en décembre (2026)
- Coût horaire du travail dans les secteurs marchands non agricoles : 44,7 €/heure (2025)
- Productivité du travail par personne : 1,1 point sous le niveau de 2019, estimation provisoire (2025)
- Dépenses de l'assurance chômage : Environ 45 Md€, dont 5 Md€ de contribution à France Travail (2025)
- Dépenses publiques en faveur de l'emploi et du marché du travail : 193,4 Md€, dont 95 Md€ d'incitations et allègements, 50,2 Md€ de soutien au revenu e… (2024)
- Dépense nationale de formation continue et d'apprentissage : 56,6 Md€ (2024)
- Accès à la formation non formelle selon la catégorie professionnelle : 68 % des cadres, 39 % des employés et 33 % des ouvriers (2022)
- Épargne salariale : 27,2 Md€ de primes et d’abondements dans le privé non agricole (2024)
- Entreprises d'au moins dix salariés ayant négocié collectivement : 17,2 % (2024)
- Entreprises de 10 à 49 salariés dépourvues d'instance représentative du pe… : 71,5 % (2024)
- Dépenses du système de retraite et solde hors charges et produits financie… : 422,2 Md€, soit 14,1 % du PIB, et solde de −5,1 Md€ (2025)
- Solde projeté du système de retraite : −6,8 Md€ courants en 2030, selon les hypothèses du COR 2026 (2030 (projection 2026))
- Retraités de droit direct : 17,3 millions, dont 16,4 millions résidant en France (2024)
- Pension mensuelle brute moyenne de droit direct des résidents, majorations… : 1 752 € (2024)
- Part des retraités de droit direct résidents dont la pension dépasse 3 000… : 8 % selon l'EIR 2020 (2020)
- Taux de pauvreté des retraités : 10,1 %, contre 15,4 % pour toute la population et 17,8 % pour les retraités sans con… (2023)
- Groupements d'employeurs hors agriculture : Environ 900 structures, pour un volume d’emploi de 25 000 salariés (2021)
- Retraite supplémentaire : 21,4 Md€ de cotisations et 8,9 Md€ de prestations, soit 2,2 % des prestations de ret… (2024)

**Idées reçues débunkées** :
- « Les Français travaillent seulement 35 heures par semaine. » → En 2024, les personnes en emploi à temps complet déclarent 39,9 heures habituelles par semaine.
- « Les exonérations patronales sont des cadeaux sans effet sur l'emploi. » → Les évaluations établissent des effets favorables à l'emploi autour du SMIC.
- « Baisser les allocations chômage crée automatiquement de l'emploi durable. » → Pour les allocataires affectés par le calcul du SJR, l’Unédic estime une baisse moyenne de 18 % de l’allocation jo…
- « Reculer l'âge de la retraite ne crée aucun emploi senior. » → Selon l’IFS, le passage de 65 à 66 ans au Royaume-Uni accroît l’emploi à 65 ans de 7,4 points chez les hommes et d…
- « La capitalisation résout immédiatement le financement des retraites. » → Le transfert de cotisations de la répartition vers la capitalisation crée un besoin immédiat de financement des pe…
- « La faiblesse syndicale empêche toute négociation collective. » → Plus de 107 000 textes d'entreprise ont été enregistrés en 2023 et 17,2 % des entreprises d'au moins dix salariés…
- « Le taux de pauvreté des retraités excède celui de la population générale. » → En 2023, le taux est de 10,1 % chez les retraités contre 15,4 % dans la population générale.

## 2. Les 4 variantes actuelles
### `reconversion-assuree` — Assurance nationale de reconversion
- **Axe** : Mutualisation nationale du risque professionnel et mobilité choisie entre employeurs
- **Vision** : Organiser une assurance portable de reconversion permettant aux actifs confrontés à une rupture contractuelle d'acquérir les compétences recherchées par plusieurs employeurs.…
- **Mécanismes** : Entretien individuel précoce ; Formations certifiantes à débouchés documentés ; Relais temporaire de revenu ; Contribution patronale marginale sur la tranche de deux à quatre… ; Portabilité des droits et expérimentation territoriale
- **Budget central (Md€/an)** : dép. `0.3376` | rec. `0.3582` | solde `+0.021` | type `mixte`
- **Arbitrages & perdants** : Gagnants directs. Les actifs subissant une rupture contractuelle bénéficient de droits de… ; Perdants directs. Les entreprises employant des techniciens et cadres intermédiaires supp… ; Risque salarial et industriel. La contribution se superpose à la dégressivité des exonéra…
### `fin-carriere-amenagee` — Droit national à une fin de carrière aménagée
- **Axe** : Maintien en emploi et solidarité intergénérationnelle ciblée sur l'usure professionnelle
- **Vision** : Ouvrir le droit opposable au diagnostic et à une réponse motivée à tous les salariés du champ privé dans chaque bassin retenu à compter de son ouverture. Expérimenter de 2028…
- **Mécanismes** : Droit opposable au diagnostic et à une réponse motivée ; Renforcement de l'expertise ergonomique et médicale ; Prestation différentielle de réduction d'activité ; Équipements ergonomiques prêtés aux TPE et PME ; Contribution marginale sur les pensions personnelles élevées
- **Budget central (Md€/an)** : dép. `0.332` | rec. `0.435` | solde `+0.103` | type `mixte`
- **Arbitrages & perdants** : Les salariés encore en poste et gravement exposés peuvent recevoir une compensation, sans… ; Perdants directs. Les retraités percevant des pensions personnelles admissibles supérieur… ; Limite distributive. Les personnes déjà sorties de l'emploi avant l'ouverture du droit et…
### `groupements-employeurs` — Continuité d'emploi entre entreprises
- **Axe** : Mutualisation professionnelle du risque de saisonnalité et continuité salariale territoriale
- **Vision** : Permettre à des entreprises aux calendriers d'activité complémentaires de partager des salariés employés durablement par un groupement. Le risque des périodes creuses est pri…
- **Mécanismes** : Déploiement de CDI au sein de groupements d'employeurs ; Réserve privée préalable et diversification des employeurs ; Gestion multisite des horaires et de la prévention ; Appui territorial et formation à cofinancement paritaire ; Certification préalable des économies de redéploiement
- **Budget central (Md€/an)** : dép. `0.0042` | rec. `0` | solde `-0.004` | type `mixte`
- **Arbitrages & perdants** : Gagnants directs. Les salariés saisonniers et intermittents bénéficient d'une paie mensue… ; Perdants directs. Les entreprises membres supportent les périodes creuses et une expositi… ; Les acteurs traditionnels de l'intérim peuvent perdre une partie de leur activité au prof…
### `pacte-retraite-branche` — Pacte de carrière et retraite professionnelle de branche
- **Axe** : Mutualisation professionnelle de l'épargne différée et partage de la gouvernance économique
- **Vision** : Construire par la négociation de branche un complément de patrimoine-retraite financé par une cotisation supplémentaire, associé à une représentation salariale renforcée dans…
- **Mécanismes** : Séparation juridique du pacte en trois dispositifs ; Pluralité de gestionnaires agréés et portabilité ; Cotisation supplémentaire sans déduction fiscale à l'entrée ; Contrôle public financé directement par le budget de l'État ; Information sur les frais et les revenus futurs
- **Budget central (Md€/an)** : dép. `0.01` | rec. `0` | solde `-0.01` | type `fonctionnement`
- **Arbitrages & perdants** : Gagnants directs. Les salariés disposant de carrières longues et de rémunérations supérie… ; Perdants directs. Les actifs proches de la retraite disposent d'une durée d'accumulation… ; Les épargnants supportent un effort financier immédiat et une exposition aux fluctuations…

## 3. Extraits critique (`notes/04_critique.md`)
Titres H2/H3 : 1. Conclusions exécutives ; 2. Contrôles communs préalables ; 2.1. Actualisation des données et de la législation ; 2.2. Les grandeurs financières des notes 01 et 02 ne sont pas des réserves budgétaires ; 2.3. SEC 2010, trésorerie et dette ; 2.4. Phasage et cumul ; 3. Variante A — Assurance nationale de reconversion ; Verdict — Assiette contributive invalidée dans sa formulation actuelle ; A1. Effets pervers et comportements stratégiques ; A2. Audit du chiffrage Extraits financiers : > **Verdict général — Réécriture budgétaire nécessaire avant D1.** Les quatre philosophies sont…

## 4. Verdict jury V1
- **Moyenne** : `4.0/5` | **Verdict** : `SOLID`
- Défaut 1 : V1, § 5.2 et critique A2.3. Apparier les mois de formation aux droits France Travail effectivement servis et publier la distribut…
- Défaut 2 : V2, § 5.3 et critique B2.1 à B2.2. Remplacer les clés conventionnelles de répartition par les effectifs uniques et dépassements p…
- Défaut 3 : V2, § 5.3, calendrier et cohortes. Chiffrer la sortie sans généralisation après 2031. Avec les entrées de janvier et les droits d…

