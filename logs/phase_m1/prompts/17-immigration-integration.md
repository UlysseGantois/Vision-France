Tu es un auditeur indépendant de la Phase -1 du projet **Vision France 2027** (mission de recadrage éditorial et de rééquilibrage vision / finances).

## Posture obligatoire
- **Zéro militantisme, zéro consensus mou.** Ne cherche pas un juste milieu confortable.
- **Raisonnement par principes premiers** (incitations, physique/énergie, démographie, droit, capacités administratives, choix de société).
- **Règle d'or Phase -1** : le but de Vision France n'est PAS de faire des plans de finances, mais d'**explorer des visions contrastées du futur de la France** et la façon dont elles s'articulent ou s'excluent. Les finances publiques sont **un indicateur précieux parmi d'autres** (arithmétiquement vérifiable et modulable par la fiscalité/les recettes), **jamais le filtre censeur des idées**.
- **On ne supprime rien** du travail financier existant : tu dois lister ce qui est précieux et doit être préservé.

## Ta mission sur le thème `17-immigration-integration`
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

Réponds **exclusivement** en JSON valide respectant strictement le schéma fourni (avec `"theme_id": "17-immigration-integration"`).

---

# Paquet d'audit Phase -1 · 17-immigration-integration — Immigration et intégration
- **Pôle** : Regalien et affaires etrangeres
- **Périmètre taxonomie** : Gestion des flux (travail, études, famille, asile), contrôle des frontières et OQTF, Schengen et Pacte Asile-Migration, intégration (langue, emploi, reconnaissance des diplômes, laïcité, mixité), accès aux droits sociaux.
- **Brief** : # Brief — 17-immigration-integration | ## Périmètre exact | Flux d'entrée (travail, études, famille, asile), frontières et éloignements (OQTF), Schengen et Pacte Asile-Migration, intégration (langue, emploi, diplômes, laïcité, mixité) et accès aux droits sociaux. Sont exclus la sécurité intérieure générale (`10-securite-maintien-ordre`) et la diplomatie bilatérale hors migrati…

## 1. Diagnostic & indicateurs
**Constat synthétique** : La politique migratoire française repose sur plusieurs régimes d'admission juridiquement distincts et sur une chaîne administrative fragmentée. La population immigrée représente 11,6 % de la population en 2025, mais les recrutements salariés depuis l'étranger constituent une fraction limitée des premières délivrances de titres. Les princ…

**Chiffres clés** :
- Population immigrée : 7,970 millions de personnes, soit 11,6 % de la population, estimation provisoire (2025)
- Part historique de la population immigrée : 8,1 %, avec réserves liées au champ géographique et aux ruptures de série (2006)
- Population étrangère : Environ 6,3 millions de personnes, soit 9,1 % de la population (2025)
- Premiers titres de séjour tous motifs confondus : 384 230 (2025)
- Premiers titres économiques : 51 190, dont 32 660 salariés, incluant des personnes déjà présentes en France (2025)
- Visas professionnels classés salarié : 19 808, dont 4 017 visas talent (2025)
- Premiers titres pour études, famille et motif humanitaire : Respectivement 116 835, 90 959 et 88 001 selon la série provisoire de juin 2026 (2025)
- Admissions exceptionnelles au séjour pour travail : 9 696, avec changement de périmètre statistique à considérer (2025)
- Demandes et décisions de protection internationale : 145 270 demandes et 156 509 décisions portant potentiellement sur des cohortes diffé… (2025)
- Délai moyen et taux de reconnaissance en première instance : 163 jours et 41,2 % (2025)
- Mesures d'éloignement et éloignements forcés en métropole : 156 180 mesures et 15 253 éloignements forcés. Le quotient de 9,8 % rapproche des fl… (2025)
- Retours forcés de ressortissants de pays tiers vers des pays tiers : 6 180 contre 6 513 en 2024, malgré une augmentation du total des éloignements forcés (2025)
- Éloignements aidés en métropole : 4 564 (2025)
- Taux d'emploi des femmes âgées de 15 à 64 ans : 54 % pour les immigrées et 69 % pour les non-immigrées, France hors Mayotte (2025)
- Taux d'emploi des primo-détenteurs de titres suivis par ELIPA 2 : 93 % pour le motif économique, 63 % pour les réfugiés et 51 % pour les femmes. Les c… (2022)
- Discrimination à l'embauche mesurée par testing : Écart relatif de rappel de −31,5 % pour une candidature à identité supposée maghrébi… (2021)
- Contrats d'intégration républicaine signés : Environ 102 800 en 2025 et 65 200 au premier semestre 2026 (2025-2026)
- Crédits de paiement de la mission Immigration, asile et intégration : 2,0581 Md€ exécutés en 2025 et 2,1306 Md€ en LFI 2026 (2025-2026)
- Contribution nette aux finances publiques des personnes nées à l'étranger : Entre −0,85 % et +0,25 % du PIB selon les conventions d'imputation des biens publics (2006-2018)

**Idées reçues débunkées** :
- « L'immigration a peu changé depuis vingt ans. » → La population immigrée est passée de 5,136 millions en 2006 à 7,970 millions en 2025.
- « L'immigration explique l'essentiel du déficit public. » → Les évaluations comptables historiques situent la contribution nette à un niveau relativement limité à l'échelle d…
- « L'immigration fait baisser tous les salaires. » → Les effets salariaux moyens sont hétérogènes et dépendent des complémentarités, des possibilités de substitution e…
- « La justice explique à elle seule les OQTF inexécutées. » → L'exécution dépend de la validité juridique de la décision, de l'identification, de la localisation, des documents…
- « Tout étranger a immédiatement droit à toutes les prestations sociales. » → Pour de nombreux ressortissants de pays tiers, le RSA suppose notamment cinq ans de détention d'un titre autorisan…
- « Réduire les prestations assure une insertion professionnelle durable. » → L'expérience danoise documente des effets initiaux sur l'emploi qui s'atténuent, avec une augmentation de la pauvr…
- « La deuxième génération efface automatiquement les écarts d'intégration. » → Les gains éducatifs intergénérationnels sont documentés, tandis que des expérimentations de recrutement mettent en…

## 2. Les 4 variantes actuelles
### `plafond-professionnel-national` — Plafond professionnel et décisions exécutables
- **Axe** : Pilotage national restrictif des admissions professionnelles contingentables et renforcement de la…
- **Vision** : L'État fixe une limite opposable à certains recrutements professionnels depuis des pays tiers et accepte que des postes demeurent vacants lorsque le contingent est atteint. I…
- **Mécanismes** : Maintien des taxes ordinaires et financement explicite ; Contingent professionnel national ; Aménagement des capacités d'instruction ; Instruction et suivi longitudinal des décisions ; Coopération consulaire et européenne
- **Budget central (Md€/an)** : dép. `0.118` | rec. `-0.0014` | solde `-0.119` | type `mixte`
- **Arbitrages & perdants** : Gagnants potentiels : usagers de l'administration et juridictions bénéficiant de dossiers… ; Perdants directs : candidats étrangers évincés par le contingent, entreprises dont les be… ; Sacrifice politique assumé : accepter des vacances de postes malgré une demande solvable…
### `recrutement-engagement-territorial` — Recrutement sur engagement territorial
- **Axe** : Réallocation territoriale des recrutements professionnels selon les capacités économiques et réside…
- **Vision** : La priorité de traitement des recrutements extérieurs revient aux bassins d'emploi capables de démontrer conjointement l'existence d'un poste convenable, d'un logement dispon…
- **Mécanismes** : Guichet prioritaire gratuit ; Critères vérifiables de priorité ; Réhabilitation de logements vacants ; Instruction mutualisée par bassin d'emploi ; Authentification internationale des qualifications
- **Budget central (Md€/an)** : dép. `0.0315` | rec. `0` | solde `-0.032` | type `mixte`
- **Arbitrages & perdants** : Gagnants : entreprises disposant de postes convenables et de capacités locales documentée… ; Perdants : bassins sans solutions de logement ou de transport, petites entreprises insuff… ; Arbitrage assumé : réserver les moyens supplémentaires aux recrutements présentant les co…
### `garantie-nationale-formation` — Garantie nationale de formation linguistique et civique
- **Axe** : Obligation nationale d'offre accessible et investissement dans les compétences des résidents
- **Vision** : L'État assume une obligation d'accès effectif à la formation lorsqu'il impose des exigences linguistiques et civiques. La priorité revient aux personnes dont l'insertion est…
- **Mécanismes** : Dégrèvement fiscal sous condition de ressources ; Garantie de formation accessible sous trois mois ; Adaptation des locaux de formation ; Achat de parcours et suppression des obstacles matériels ; Évaluation comparative européenne
- **Budget central (Md€/an)** : dép. `0.18` | rec. `-0.004` | solde `-0.184` | type `mixte`
- **Arbitrages & perdants** : Gagnants : adultes peu scolarisés, réfugiés, parents empêchés par l'absence de garde et r… ; Perdants et coûts immédiats : contribuables, apprenants qui doivent réduire temporairemen… ; Arbitrage assumé : privilégier l'acquisition durable de compétences et l'accessibilité de…
### `formalisation-travail-resident` — Formalisation du travail résident
- **Axe** : Sécurisation légale des relations de travail existantes et déploiement territorial des contrôles
- **Vision** : L'État ouvre une voie de demande individuelle aux travailleurs durablement présents qui satisfont à des critères nationaux explicites. La procédure vise à réduire la dépendan…
- **Mécanismes** : Prélèvements ordinaires sur les rémunérations nouvellement décla… ; Voie légale de demande individuelle ; Équipement sécurisé des guichets ; Permanences et inspection du travail ; Coopération européenne des inspections
- **Budget central (Md€/an)** : dép. `0.054175` | rec. `0.0212625` | solde `-0.033` | type `mixte`
- **Arbitrages & perdants** : Gagnants : travailleurs pouvant quitter un employeur abusif, entreprises respectant les o… ; Perdants : employeurs et donneurs d'ordre dont les marges reposent sur la sous-déclaratio… ; Arbitrage assumé : ouvrir une voie légale d'admission au séjour pour reconnaître une acti…

## 3. Extraits critique (`notes/04_critique.md`)
Titres H2/H3 : 1. Verdict général ; 2. Contrôles communs préalables ; 2.1. Les assiettes migratoires doivent être reconstruites ; 2.2. Le cadre européen du quinquennat a changé ; 2.3. Les références budgétaires excluent toute promesse d’autofinancement ; 2.4. SEC 2010 et financement de trésorerie ; 3. Variante A — Plafond professionnel et décisions exécutables ; 3.1. Effets pervers et contournements ; 3.2. Audit fiscal et budgétaire ; 3.3. Biais de transposition suisse Extraits financiers : > **Statut épistémologique.** Les données administratives et les dispositions juridiques vérifiées sont…

## 4. Verdict jury V1
- **Moyenne** : `4.0/5` | **Verdict** : `SOLID`
- Défaut 1 : Variante 1, § 5.2. Relier la perte fiscale à une demande sans réforme par catégorie de titre. Sur le périmètre indicatif et si ch…
- Défaut 2 : Variante 2, § 5.3. Établir pour un bassin pilote un bilan annuel des ménages déjà logés, des logements réellement libres, des rot…
- Défaut 3 : Variante 4, § 5.5 et critique § 6.2. Chiffrer séparément les dossiers relevant de la poursuite du régime temporaire, ceux ajoutés…

