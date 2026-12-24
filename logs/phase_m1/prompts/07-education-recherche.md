Tu es un auditeur indépendant de la Phase -1 du projet **Vision France 2027** (mission de recadrage éditorial et de rééquilibrage vision / finances).

## Posture obligatoire
- **Zéro militantisme, zéro consensus mou.** Ne cherche pas un juste milieu confortable.
- **Raisonnement par principes premiers** (incitations, physique/énergie, démographie, droit, capacités administratives, choix de société).
- **Règle d'or Phase -1** : le but de Vision France n'est PAS de faire des plans de finances, mais d'**explorer des visions contrastées du futur de la France** et la façon dont elles s'articulent ou s'excluent. Les finances publiques sont **un indicateur précieux parmi d'autres** (arithmétiquement vérifiable et modulable par la fiscalité/les recettes), **jamais le filtre censeur des idées**.
- **On ne supprime rien** du travail financier existant : tu dois lister ce qui est précieux et doit être préservé.

## Ta mission sur le thème `07-education-recherche`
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

Réponds **exclusivement** en JSON valide respectant strictement le schéma fourni (avec `"theme_id": "07-education-recherche"`).

---

# Paquet d'audit Phase -1 · 07-education-recherche — Éducation et recherche
- **Pôle** : Social et capital humain
- **Périmètre taxonomie** : Enseignement primaire, secondaire et professionnel, carte scolaire, public et privé sous contrat, statut des enseignants, enseignement supérieur et grandes écoles, recherche publique et transfert.
- **Brief** : # Brief — 07-education-recherche | ## Périmètre exact | Primaire, secondaire, filière professionnelle, carte scolaire, public et privé sous contrat, statut enseignant, enseignement supérieur (universités et grandes écoles), recherche publique et transfert technologique. Sont exclus la formation continue (`06-travail-retraites`) et la R&D industrielle (`02-industrie-souverainet…

## 1. Diagnostic & indicateurs
**Constat synthétique** : La France consacre des ressources importantes à l'éducation, mais la dépense publique par élève du primaire est inférieure à la moyenne OCDE, comme au premier cycle du secondaire. Le recul des acquis mathématiques, la ségrégation scolaire, les difficultés localisées de fidélisation des enseignants et la fragmentation administrative de la…

**Chiffres clés** :
- Dépense intérieure d'éducation : 199,2 Md€, soit 6,7 % du PIB, donnée provisoire (2025)
- Dépense publique moyenne par élève ou étudiant, du primaire au supérieur : 13 787 USD PPA en France contre 13 601 dans l'OCDE (2023)
- Dépense publique par élève du primaire : 11 565 USD PPA en France contre 12 893 dans l'OCDE (2023)
- Effectifs du premier degré : 6,018 millions d’élèves, en baisse de 2,2 % sur un an, dont 3 794 818 élèves dans la… (2026)
- Projection démographique des effectifs scolaires : −14,2 % selon le scénario intermédiaire entre 2025 et 2035 (2025–2035)
- Score TIMSS en mathématiques au CM1 : 484 points contre 525 pour les pays participants de l'OCDE (2023)
- Score PISA en mathématiques et proportion d'élèves sous le niveau 2 : 458 points et 36 % des élèves sous le niveau 2 (2025)
- Écart de performance mathématique entre quartiles sociaux extrêmes : 113 points en France contre 93 dans l'OCDE (2022)
- Salaire effectif des enseignants du primaire rapporté à celui des diplômés… : 74 % en France contre 83 % dans l'OCDE (2024)
- Taux de couverture des postes au concours externe du premier degré : 98,5 %, avec rupture de série liée à la coexistence des concours bac+3 et bac+5 (2026)
- Insertion salariée à six mois des sortants de CAP à BTS : 61 % des apprentis contre 38 % des élèves de la voie scolaire, écart brut soumis à u… (2025)
- Accès aux classes préparatoires selon l'origine sociale : 14,1 % des nouveaux bacheliers inscrits enfants de cadres contre 4,1 % des enfants d… (2024)
- Dépense nationale pour l'enseignement supérieur : 44,9 Md€, soit 13 300 € par étudiant en moyenne, apprentissage inclus (2024)
- Dépense intérieure de recherche et développement des administrations : 22,1 Md€ sur une dépense intérieure totale de R&D de 64,1 Md€ (2024)
- Part mondiale de la France dans les citations scientifiques : 2,7 % contre 4 % en 2010 (2024)
- Proportion de collégiens boursiers selon le secteur : 30,3 % dans le public contre 10,3 % dans le privé, pour 880 777 boursiers au total (2024–2025)
- Bourses de collège, France et Saint-Pierre-et-Miquelon : 891 614, dont 819 037 dans le public et 72 577 dans le privé. Le total représente 26… (2025–2026)
- Enseignants ayant pour mission la classe élémentaire, hors mission de remp… : 157 993 dans le public et 24 222 dans le privé sous contrat. Ces 182 215 personnes n… (2025–2026)

**Idées reçues débunkées** :
- « L'échec scolaire français s'explique uniquement par un manque global de moyens. » → La dépense publique moyenne par élève ou étudiant est proche de la moyenne de l'OCDE, tandis que la dépense du pri…
- « Réduire la taille des classes ne produit aucun bénéfice scolaire. » → Les effets internationaux moyens sont faibles.
- « Les résultats du privé sous contrat démontrent une supériorité pédagogique intrinsèque. » → En 2021, 55,4 % des élèves du privé sous contrat appartenaient aux catégories favorisées ou très favorisées, contr…
- « L'autonomie des établissements améliore systématiquement les apprentissages. » → Certaines conversions anglaises en academies ont amélioré les résultats dans le secondaire.
- « Une augmentation générale des salaires enseignants suffit à améliorer les apprentissages. » → Le doublement expérimental des salaires en Indonésie a amélioré la satisfaction financière sans gain scolaire déte…
- « L'apprentissage est intrinsèquement supérieur à la formation professionnelle scolaire. » → L'écart brut d'insertion salariée à six mois, 61 % contre 38 %, reflète aussi les spécialités, les diplômes prépar…
- « Distribuer des équipements numériques améliore mécaniquement les apprentissages. » → Au Pérou, le programme One Laptop per Child a amélioré les compétences informatiques sans gain général d'acquis sc…

## 2. Les 4 variantes actuelles
### `socle-primaire-garanti` — Un socle garanti dès le primaire
- **Axe** : Allocation nationale et garantie prioritaire des apprentissages fondamentaux
- **Vision** : Donner la priorité aux élèves qui éprouvent des difficultés en lecture et en calcul dès le primaire, indépendamment du classement de leur établissement en éducation prioritai…
- **Mécanismes** : A1 — Tutorat intensif ciblé ; A2 — Fidélisation des enseignants sur les postes difficiles ; A3 — Aménagement de salles pédagogiques ; A4 — Passerelles scientifiques dans le supérieur ; A5 — Équipement des petites unités de recherche
- **Budget central (Md€/an)** : dép. `1.0132` | rec. `0` | solde `-1.013` | type `mixte`
- **Arbitrages & perdants** : Gagnants : élèves fragiles, notamment hors REP et REP+, enseignants affectés aux postes d… ; Perdants : personnels situés juste sous les seuils indemnitaires et filières scientifique… ; Risque social et d’exécution. Sur 142 857 missions équivalentes nécessaires au central, l…
### `filieres-scientifiques-nationales` — Des filières scientifiques nationales
- **Axe** : Allocation nationale et concentration sélective des capacités scientifiques
- **Vision** : Constituer des filières scientifiques de niveau international, reliant les lycées, les formations supérieures, les infrastructures instrumentales et les laboratoires publics…
- **Mécanismes** : B1 — Ateliers scientifiques avancés ; B2 — Bourse de mobilité étudiante ; B3 — Plateformes instrumentales partagées ; B4 — Consortiums scientifiques quinquennaux ; B5 — Preuves de concept scientifiques et technologiques
- **Budget central (Md€/an)** : dép. `1.1085` | rec. `0` | solde `-1.109` | type `mixte`
- **Arbitrages & perdants** : Gagnants : consortiums scientifiques inter-tutelles, disciplines nécessitant des équipeme… ; Perdants : universités périphériques, étudiants dont la mobilité reste contrainte malgré… ; Risque social : les filières avancées et les formations prestigieuses peuvent accentuer l…
### `garantie-territoriale-parcours` — Une garantie territoriale de parcours
- **Axe** : Allocation par bassin territorial et continuité effective des parcours éducatifs
- **Vision** : Garantir à chaque jeune la possibilité concrète d'achever sa formation malgré son éloignement géographique, une absence prolongée d'enseignant ou une rupture d'apprentissage.…
- **Mécanismes** : C1 — Conventions de bassin éducatif ; C2 — Équipes mobiles et enseignements spécialisés ; C3 — Dessertes contractuelles de transport ; C4 — Filet pratique après rupture d'apprentissage ; C5 — Ateliers publics mutualisés
- **Budget central (Md€/an)** : dép. `0.6744` | rec. `0` | solde `-0.674` | type `mixte`
- **Arbitrages & perdants** : Gagnants : jeunes ruraux et périurbains, apprentis concernés par une rupture de contrat,… ; Perdants : communes perdant l'exclusivité d'un atelier ou d'une spécialité, établissement… ; Risque social : les équipes mobiles peuvent subir une intensification des déplacements et…
### `choix-regule-contrats-locaux` — Un choix régulé et des contrats locaux
- **Axe** : Allocation territoriale, liberté de choix encadrée et autonomie sur projet
- **Vision** : Élargir les possibilités de choix des familles et la capacité des équipes éducatives à construire des projets différenciés, tout en attribuant davantage de ressources aux éta…
- **Mécanismes** : D1 — Affectation régulée et recours humain ; D2 — Financement pondéré et mobilité ; D3 — Contrats locaux de redressement ; D4 — Semestres partagés dans le supérieur ; D5 — Recherche exploratoire locale
- **Budget central (Md€/an)** : dép. `0.42` | rec. `0` | solde `-0.42` | type `mixte`
- **Arbitrages & perdants** : Gagnants : familles bénéficiant d'un choix scolaire élargi, élèves éligibles aux moyens p… ; Perdants : établissements très demandés dont les pratiques de sélection sont encadrées, é… ; Risque social : les stratégies résidentielles, les frais résiduels et la maîtrise inégale…

## 3. Extraits critique (`notes/04_critique.md`)
Titres H2/H3 : 1. Audit transversal des assiettes et des conventions budgétaires ; 1.1. Actualisation du diagnostic français ; 1.2. Les quatre additions sont justes, leur interprétation économique reste insuffisante ; 1.3. Déficit SEC, besoin de financement et trésorerie ; 2. Variante A — Un socle garanti dès le primaire ; 2.1. Effets pervers et comportements stratégiques ; 2.2. Audit budgétaire et pivot chiffré ; 2.3. Biais de transposition ; 2.4. Obstacles juridiques ; 2.5. Exécution et acceptabilité Extraits financiers : > **Verdict général.** Les quatre variantes présentent des philosophi…

## 4. Verdict jury V1
- **Moyenne** : `4.0/5` | **Verdict** : `SOLID`
- Défaut 1 : Réconcilier au § 5.2 et dans le manifeste V1 les crédits annualisés par rentrée et les dépenses en exercice civil. À titre de sen…
- Défaut 2 : Établir pour A1 un plan de recrutement par bassin à partir des créneaux compatibles et des intervenants habilités disponibles. Ch…
- Défaut 3 : Tester conjointement en V4 le recours au soutien et les engagements d’admission du privé. Les bassins fictifs du § 5.5 comptent 2…

