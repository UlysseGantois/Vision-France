Tu es un auditeur indépendant de la Phase -1 du projet **Vision France 2027** (mission de recadrage éditorial et de rééquilibrage vision / finances).

## Posture obligatoire
- **Zéro militantisme, zéro consensus mou.** Ne cherche pas un juste milieu confortable.
- **Raisonnement par principes premiers** (incitations, physique/énergie, démographie, droit, capacités administratives, choix de société).
- **Règle d'or Phase -1** : le but de Vision France n'est PAS de faire des plans de finances, mais d'**explorer des visions contrastées du futur de la France** et la façon dont elles s'articulent ou s'excluent. Les finances publiques sont **un indicateur précieux parmi d'autres** (arithmétiquement vérifiable et modulable par la fiscalité/les recettes), **jamais le filtre censeur des idées**.
- **On ne supprime rien** du travail financier existant : tu dois lister ce qui est précieux et doit être préservé.

## Ta mission sur le thème `14-numerique-ia`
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

Réponds **exclusivement** en JSON valide respectant strictement le schéma fourni (avec `"theme_id": "14-numerique-ia"`).

---

# Paquet d'audit Phase -1 · 14-numerique-ia — Numérique et intelligence artificielle
- **Pôle** : Economie, transition et souverainete
- **Périmètre taxonomie** : Infrastructures (cloud, data centers, fibre et 5G), IA (capacités de calcul, modèles, adoption PME et État), régulation des plateformes (DSA/DMA, mineurs, désinformation), cybersécurité civile, État plateforme.
- **Brief** : # Brief — 14-numerique-ia | ## Périmètre exact | Infrastructures numériques (cloud, data centers, fibre, 5G), écosystème IA (calcul, modèles, adoption PME et État), régulation des plateformes (DSA/DMA, mineurs, désinformation), cybersécurité civile et État plateforme. Sont exclus la cyberdéfense militaire (`03-defense-armee`) et la clinique des addictions (`11-drogues-addictio…

## 1. Diagnostic & indicateurs
**Constat synthétique** : La France dispose d'une infrastructure numérique largement déployée et d'une base scientifique significative en intelligence artificielle. Les principaux verrous structurels concernent désormais la qualité effective des raccordements, la dépendance aux fournisseurs de cloud, les coûts fixes d'intégration de l'IA dans les PME, la fragment…

**Chiffres clés** :
- Locaux raccordables à la fibre optique : 43,3 millions de locaux, soit 95,7 % (T3 2026)
- Investissements annuels des opérateurs télécoms hors achats de fréquences : 10,3 Md€ (2025)
- Cartes SIM actives sur les réseaux 5G : 33 millions, soit 39 % des cartes SIM (2025)
- Parts de revenus des principaux fournisseurs de cloud IaaS et PaaS sur le… : Amazon 46 %, Microsoft 17 % (2021)
- Consommation électrique annuelle des centres de données français : Environ 5 TWh (2025)
- Prélèvements directs d'eau des centres de données couverts par l'enquête e… : 575 000 m³ avant restitution éventuelle (2024)
- Entreprises d'au moins dix salariés utilisant une technologie d'intelligen… : 6 % en 2023, 10 % en 2024 et 18 % en 2025 (2023-2025)
- Adoption de l'IA selon la taille de l'entreprise : 15 % pour 10 à 49 salariés, 31 % pour 50 à 249 salariés, 58 % à partir de 250 salari… (2025)
- Base scientifique et entrepreneuriale française en intelligence artificiel… : Plus de 4 000 chercheurs et plus de 1 000 startups (2025)
- Illectronisme dans la population de quinze ans ou plus vivant en logement… : 15,7 % de l'ensemble de la population étudiée et 62,2 % des personnes âgées de 75 an… (2023)
- Connexions annuelles à FranceConnect : 500 millions de connexions, connexions répétées comprises (2025)
- Événements de sécurité traités par l'ANSSI : 3 586 événements, dont 1 366 incidents (2025)
- Attaques par rançongiciel connues de l'ANSSI : 141 en 2024 et 128 en 2025 (2024-2025)
- Répartition des victimes identifiées de rançongiciels : 37 % de TPE, PME et ETI et 17 % de collectivités territoriales (2024)

**Idées reçues débunkées** :
- « Le retard numérique français résulte principalement d'une insuffisance des infrastructures de réseau. » → La fibre couvre 95,7 % des locaux raccordables au sens de l'indicateur de couverture, tandis que l'adoption de l'I…
- « La formation de davantage de chercheurs suffit à faire émerger des entreprises technologiques mondiales. » → La Cour des comptes identifie déjà plus de 4 000 chercheurs et plus de 1 000 startups en IA.
- « L'hébergement des données en France garantit la souveraineté numérique. » → La localisation physique répond seulement à une partie du problème.
- « La réglementation numérique européenne favorise nécessairement les entreprises dominantes. » → Les coûts fixes de conformité peuvent favoriser les entreprises établies.
- « La dématérialisation d'une démarche administrative permet mécaniquement de supprimer son coût d'accueil. » → Les connexions à FranceConnect mesurent l'utilisation d'une fonction numérique.
- « Un gain de productivité de 15 % sur une activité implique la suppression de 15 % des emplois correspondants. » → L'étude sur le support client mesure un gain de productivité horaire d'environ 15 % dans une activité particulière.
- « Les petites organisations présentent trop peu d'intérêt pour les cyberattaquants pour justifier une capacité… » → Les TPE, PME, ETI et collectivités représentent ensemble 54 % des victimes identifiées de rançongiciels par l'ANSS…

## 2. Les 4 variantes actuelles
### `calcul-strategique-public` — Calcul stratégique public
- **Axe** : Constitution centralisée d'une capacité publique stratégique de calcul et de continuité
- **Vision** : L'État investit dans une capacité nationale de calcul et de secours destinée à une liste restreinte de charges civiles critiques. La maîtrise stratégique s'apprécie par la ca…
- **Mécanismes** : Financement budgétaire de droit commun ; Qualification fonctionnelle des charges critiques ; Acquisition publique par paires de sites ; Exploitant public et allocation contrôlée du calcul ; Accords européens de reprise réciproque
- **Budget central (Md€/an)** : dép. `0.478` | rec. `0` | solde `-0.478` | type `mixte`
- **Arbitrages & perdants** : Gagnants : administrations responsables de charges critiques et laboratoires scientifique… ; Perdants : administrations contraintes de réécrire des applications incompatibles avec le… ; Les contribuables supportent le coût fixe d'une assurance de continuité, y compris pendan…
### `diffusion-ia-par-les-metiers` — Diffusion de l'IA par les métiers
- **Axe** : Diffusion décentralisée par les PME, les salariés et les centres techniques sectoriels
- **Vision** : La priorité est d'identifier les usages de l'IA qui apportent une valeur économique réelle dans les métiers. Les entreprises et leurs salariés sélectionnent les tâches, confr…
- **Mécanismes** : Bon budgétaire unique d'expérimentation ; Conditions de réversibilité et d'éligibilité des dépenses ; Équipement de centres techniques publics ; Collèges de métiers et évaluation indépendante ; Méthodes européennes communes d'évaluation et de migration
- **Budget central (Md€/an)** : dép. `0.307` | rec. `0` | solde `-0.307` | type `mixte`
- **Arbitrages & perdants** : Gagnants : PME disposant d'un projet d'intégration pertinent, salariés formés aux nouveau… ; Perdants : entreprises incapables de financer le reste à charge ou de consacrer du temps… ; Les salariés peuvent bénéficier d'une autonomie accrue ou subir une intensification des c…
### `etat-acheteur-services-accessibles` — État acheteur de services accessibles
- **Axe** : Transformation centralisée de la commande publique autour de l'accès effectif aux droits
- **Vision** : L'État fait de l'aboutissement correct, compréhensible et contestable des démarches administratives son objectif principal. Les règles et pièces demandées sont simplifiées av…
- **Mécanismes** : Contribution additionnelle sur l'impôt sur le revenu ; Droit effectif au dépôt alternatif et au réexamen ; Modernisation des chaînes administratives complètes ; Responsable unique de démarche et contrôle indépendant ; Coopération européenne sur les droits des utilisateurs de platef…
- **Budget central (Md€/an)** : dép. `0.336` | rec. `0.156` | solde `-0.18` | type `mixte`
- **Arbitrages & perdants** : Gagnants : personnes âgées, personnes handicapées, usagers confrontés à des dossiers atyp… ; Perdants : foyers dont l'impôt sur le revenu net excède 5 000 €, prestataires d'interface… ; L'État accepte un coût durable d'accueil et de correction des dossiers, ainsi qu'une poss…
### `continuite-numerique-territoriale` — Coopérations publiques de continuité numérique
- **Axe** : Mutualisation territoriale des capacités publiques de secours et de continuité des services essenti…
- **Vision** : Les collectivités, établissements publics et services essentiels d'un même bassin organisent conjointement leurs moyens de secours numérique. Ils déterminent les fonctions pr…
- **Mécanismes** : Péréquation budgétaire et participation des adhérents ; Conventions de continuité et obligations de restauration ; Acquisition mutualisée de capacités de secours indépendantes ; Groupements de commandes et permanences partagées ; Exercices et coopérations transfrontalières de secours
- **Budget central (Md€/an)** : dép. `0.315` | rec. `0` | solde `-0.315` | type `mixte`
- **Arbitrages & perdants** : Gagnants : petites communes, services hospitaliers isolés, associations de proximité et p… ; Perdants : établissements déjà bien dotés devant partager la disponibilité de leurs techn… ; Les collectivités et établissements adhérents assument une participation financière durab…

## 3. Extraits critique (`notes/04_critique.md`)
Titres H2/H3 : 1. Verdict comparatif ; 2. Contrôles transversaux préalables ; 2.1. Les assiettes observées imposent de reprendre les trois contributions nouvelles ; 2.2. Constitution et égalité devant les charges publiques ; 2.3. Aides d’État et commande publique ; 2.4. SEC 2010, financement et investissements ; 3. Variante A — Calcul stratégique public ; 3.1. Effets pervers et stratégie des acteurs ; 3.2. Audit du chiffrage et pivot de remplacement ; 3.3. Biais de transposition Extraits financiers : > **Avis général — Révision substantielle nécessaire avant rédaction définitive.** Les quatre…

## 4. Verdict jury V1
- **Moyenne** : `4.0/5` | **Verdict** : `SOLID`
- Défaut 1 : En A (§ 5.2 et critique 04, § 10.1), chiffrer la première paire de sites à partir de charges à reprendre, des délais exigés et de…
- Défaut 2 : En C (§ 5.4 et critique 04, § 5.6 et § 9), désigner l’autorité qui tranche un refus de correction, fixer le délai de réponse et p…
- Défaut 3 : Dans le manifeste, revoir les tendances de PIB de B, C et D et d’emploi de C à la lumière du § 6.3. Coder les effets nets incerta…

