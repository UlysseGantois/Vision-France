Tu es un auditeur indépendant de la Phase -1 du projet **Vision France 2027** (mission de recadrage éditorial et de rééquilibrage vision / finances).

## Posture obligatoire
- **Zéro militantisme, zéro consensus mou.** Ne cherche pas un juste milieu confortable.
- **Raisonnement par principes premiers** (incitations, physique/énergie, démographie, droit, capacités administratives, choix de société).
- **Règle d'or Phase -1** : le but de Vision France n'est PAS de faire des plans de finances, mais d'**explorer des visions contrastées du futur de la France** et la façon dont elles s'articulent ou s'excluent. Les finances publiques sont **un indicateur précieux parmi d'autres** (arithmétiquement vérifiable et modulable par la fiscalité/les recettes), **jamais le filtre censeur des idées**.
- **On ne supprime rien** du travail financier existant : tu dois lister ce qui est précieux et doit être préservé.

## Ta mission sur le thème `08-sante-autonomie`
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

Réponds **exclusivement** en JSON valide respectant strictement le schéma fourni (avec `"theme_id": "08-sante-autonomie"`).

---

# Paquet d'audit Phase -1 · 08-sante-autonomie — Santé et autonomie
- **Pôle** : Social et capital humain
- **Périmètre taxonomie** : Hôpital et cliniques, médecine de ville et déserts médicaux, prévention, santé mentale, régulation Ondam et complémentaires, médicament, perte d'autonomie et grand âge.
- **Brief** : # Brief — 08-sante-autonomie | ## Périmètre exact | Hôpitaux et cliniques, médecine de ville et déserts médicaux, prévention, santé mentale, régulation ONDAM et complémentaires santé, prix et stocks du médicament, perte d'autonomie et grand âge. Sont exclus les drogues (`11-drogues-addictions`), les retraites (`06-travail-retraites`) et les filières agricoles (`13-agriculture-…

## 1. Diagnostic & indicateurs
**Constat synthétique** : La France combine une mutualisation étendue du risque sanitaire et de bonnes performances curatives avec une pénurie territorialement concentrée de temps médical, des déficits hospitaliers récurrents et une fragmentation des responsabilités financières. La progression démographique de la perte d'autonomie accentue les besoins en personne…

**Chiffres clés** :
- Dépense courante de santé au sens international (DCSi) : 353,2 Md€, soit 11,8 % du PIB (2025)
- Consommation de soins et de biens médicaux (CSBM) : 256,5 Md€, dont 203,3 Md€ financés par les administrations publiques (2025)
- Dépenses de soins de médecine générale : 12,072 Md€, dont 1,788 Md€ financés par les complémentaires et 0,782 Md€ par les mén… (2025)
- Charges de gestion des organismes complémentaires : 9,2 Md€ (2025)
- Déficit de la branche maladie : Environ 15,9 Md€ (2025)
- Rendement d'un point de cotisation patronale déplafonnée du secteur privé… : 7,4 Md€ (2025)
- Espérance de vie sans incapacité à 65 ans : 11,8 ans pour les femmes et 10,5 ans pour les hommes (2024)
- Accessibilité potentielle localisée aux médecins généralistes : 3,3 consultations accessibles par an et par habitant en moyenne. Déciles extrêmes de… (2024)
- Évolution annuelle du nombre de lits hospitaliers : −2 000 lits, soit −0,5 % (2023-2024)
- Déficit du budget principal des hôpitaux publics : 2,6 Md€, données provisoires (2025)
- Prévention, y compris produits immunisants : 9,2 Md€, environ 2,6 % de la DCSi (2025)
- Dépenses remboursées associées à la santé mentale : 27,8 Md€ (2023)
- Évolution projetée du nombre de personnes de 75 à 84 ans en perte d'autono… : +42 % entre 2021 et 2031 (2021-2031)
- Financement de la branche autonomie, handicap compris : Environ 42 Md€, financés à 88,8 % par la CSG (2025)
- Mon soutien psy, prix et nombre moyen de séances : 50 € par séance et six séances en moyenne par bénéficiaire. Les deux décomptes cumul… (2026)
- Volume de travail associé à l'aide humaine à domicile : 19,7 millions d'heures mensuelles, environ 179 400 ETP et 23 minutes de travail conn… (2021)
- Tarif national plancher de l'APA à domicile : 25 €/heure de service. Majoration pour répit sous conditions de 583,52 €. (2026)
- Logements adaptés et subvention moyenne d’adaptation : 36 740 logements, aide moyenne de 5 988 €. Le reste à payer n’est pas déduit de cett… (2025)

**Idées reçues débunkées** :
- « La France dépense beaucoup pour des résultats sanitaires médiocres. » → Les résultats français en matière d'espérance de vie et de mortalité évitable par les soins sont favorables.
- « La suppression du numerus clausus résoudra rapidement les déserts médicaux. » → La durée des formations crée une forte inertie démographique.
- « Toute fermeture de lit constitue nécessairement une destruction de capacité de soins. » → Une prise en charge ambulatoire adaptée peut se substituer à certains séjours.
- « La tarification à l'activité explique intégralement la crise hospitalière. » → La T2A a amélioré la mesure des coûts tout en créant des incitations au volume.
- « Les charges de gestion des complémentaires peuvent être intégralement converties en économies publiques. » → Les fonctions de liquidation, de contrôle, de relation avec les assurés et de gestion informatique subsistent aprè…
- « Chaque euro consacré à la prévention produit automatiquement plusieurs euros d'économies pour l'ONDAM. » → Le rendement social médian de 14,3 pour 1 recensé dans la littérature agrège des effets sociaux, productifs et san…
- « Les pénuries de médicaments résultent exclusivement des prix administrés français. » → Les difficultés de production, la demande et les retards de livraison peuvent intervenir.

## 2. Les 4 variantes actuelles
### `disponibilite-nationale-soins` — Service national de disponibilité des soins
- **Axe** : Allocation nationale des moyens et garantie effective de capacités médicales disponibles
- **Vision** : Garantir la présence effective d'équipes soignantes dans les bassins déficitaires par le financement national explicite du temps médical, des permanences hospitalières et des…
- **Mécanismes** : Emploi public de premier recours ; Dotations hospitalières de disponibilité ; Rééquipement et maintenance des sites de proximité ; Équipes publiques nocturnes d'autonomie ; Contribution patronale de disponibilité sanitaire
- **Budget central (Md€/an)** : dép. `2.39` | rec. `2.441075` | solde `+0.051` | type `mixte`
- **Arbitrages & perdants** : Gagnants : habitants des bassins sous-dotés, patients nécessitant des soins nocturnes, pr… ; Perdants : établissements à fort volume perdant la fraction implicite de financement des… ; Sacrifice normatif : réduction de la latitude tarifaire et organisationnelle des établiss…
### `payeur-public-unique-essentiel` — Panier essentiel à payeur public unique
- **Axe** : Mutualisation nationale et garantie d'un droit individuel aux soins essentiels sans reste à charge
- **Vision** : Garantir une prise en charge publique intégrale au tarif opposable pour un panier positif de soins essentiels comprenant la médecine générale, certains parcours psychothérape…
- **Mécanismes** : Panier positif de médecine générale au tarif opposable ; Psychothérapie et prévention ciblée ; Répit standardisé des aidants ; Liquidation publique unique et systèmes d'information ; Contribution patronale et compensation de la perte de TSA
- **Budget central (Md€/an)** : dép. `2.375` | rec. `2.414636` | solde `+0.04` | type `mixte`
- **Arbitrages & perdants** : Gagnants : ménages exposés au renoncement financier, retraités et inactifs insuffisamment… ; Perdants : organismes complémentaires perdant une partie de leur activité, salariés dont… ; Sacrifice normatif : réduction de la diversité des garanties complémentaires sur le panie…
### `budget-territorial-soins` — Budget territorial de soins et d'autonomie
- **Axe** : Responsabilité territoriale de l'allocation et garantie de continuité des parcours par une envelopp…
- **Vision** : Confier à un responsable de bassin une enveloppe additionnelle permettant de financer les capacités manquantes entre l'hôpital, la médecine de ville, le domicile et l'approvi…
- **Mécanismes** : Gouvernance territoriale expérimentale et financement dédié ; Équipes de liaison sans forfait individuel de sortie ; Conversion hospitalière avec fonctionnement transitoire ; Relais territoriaux à domicile sept jours sur sept ; Contrats de continuité pharmaceutique additionnelle
- **Budget central (Md€/an)** : dép. `2.04` | rec. `2.045225` | solde `+0.005` | type `mixte`
- **Arbitrages & perdants** : Gagnants : patients confrontés à des sorties complexes, aidants, services ambulatoires, o… ; Perdants : établissements et personnels directement concernés par les reconversions hospi… ; Sacrifice normatif : acceptation d'organisations territorialement différenciées et de tra…
### `droit-tirage-domicile` — Droit de tirage local pour vivre à domicile
- **Axe** : Liberté individuelle de choix et garantie locale d'un droit additionnel au maintien à domicile
- **Vision** : Accorder aux personnes en perte d'autonomie un droit additionnel mobilisable auprès de services autorisés, avec maîtrise des horaires, choix du prestataire, soutien à l'adapt…
- **Mécanismes** : Droit individuel additionnel de 120 heures annuelles ; Supplément de desserte et garantie de remplacement ; Adaptation du logement ; Accompagnement du choix et recours ; Contribution patronale autonomie
- **Budget central (Md€/an)** : dép. `1.63285` | rec. `1.649375` | solde `+0.017` | type `mixte`
- **Arbitrages & perdants** : Gagnants : personnes dépendantes souhaitant rester chez elles, aidants familiaux, service… ; Perdants : employeurs supportant la contribution additionnelle et opérateurs institutionn… ; Sacrifice normatif : renoncement à une optimisation exclusivement centralisée des tournée…

## 3. Extraits critique (`notes/04_critique.md`)
Titres H2/H3 : 1. Conclusions exécutives ; Trois conclusions qui modifient l’arbitrage politique ; 2. Audit transversal des comptes, du financement et du droit ; 2.1. Actualiser le diagnostic à partir des comptes 2025 ; 2.2. L'assiette sociale de 600 Md€ doit être remplacée ; 2.3. Le coût économique du financement patronal reste occulté ; 2.4. SEC 2010, investissement et besoin de financement ; 2.5. Le calendrier 2027–2032 n'est pas un budget quinquennal ; 3. Variante A — Service national de disponibilité des soins ; 3.1. Effets pervers et comportements stratégiques Extraits financiers : > **…

## 4. Verdict jury V1
- **Moyenne** : `4.0/5` | **Verdict** : `SOLID`
- Défaut 1 : Définir en B1 les cohortes ou dates d’ouverture du droit national et aligner la prévision de TSA sur les renouvellements effectif…
- Défaut 2 : Réconcilier l’assiette du §5.1 avec les rémunérations réellement assujetties et estimer la déductibilité par catégorie d’employeu…
- Défaut 3 : Établir pour B3 et D1–D2 un plan de recrutement par bassin, métier et créneau, déduction faite des départs voisins et des remplac…

