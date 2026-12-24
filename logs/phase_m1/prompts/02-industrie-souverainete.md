Tu es un auditeur indépendant de la Phase -1 du projet **Vision France 2027** (mission de recadrage éditorial et de rééquilibrage vision / finances).

## Posture obligatoire
- **Zéro militantisme, zéro consensus mou.** Ne cherche pas un juste milieu confortable.
- **Raisonnement par principes premiers** (incitations, physique/énergie, démographie, droit, capacités administratives, choix de société).
- **Règle d'or Phase -1** : le but de Vision France n'est PAS de faire des plans de finances, mais d'**explorer des visions contrastées du futur de la France** et la façon dont elles s'articulent ou s'excluent. Les finances publiques sont **un indicateur précieux parmi d'autres** (arithmétiquement vérifiable et modulable par la fiscalité/les recettes), **jamais le filtre censeur des idées**.
- **On ne supprime rien** du travail financier existant : tu dois lister ce qui est précieux et doit être préservé.

## Ta mission sur le thème `02-industrie-souverainete`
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

Réponds **exclusivement** en JSON valide respectant strictement le schéma fourni (avec `"theme_id": "02-industrie-souverainete"`).

---

# Paquet d'audit Phase -1 · 02-industrie-souverainete — Industrie et souveraineté économique
- **Pôle** : Economie, transition et souverainete
- **Périmètre taxonomie** : Réindustrialisation, chaînes de valeur critiques, compétitivité hors-prix et coût, financement productif, commande publique, foncier et normes industrielles, politique commerciale.
- **Brief** : # Brief — 02-industrie-souverainete | ## Périmètre exact | Réindustrialisation, chaînes de valeur critiques (batteries, semi-conducteurs, santé, métaux), compétitivité coût/hors-coût, financement productif, commande publique, foncier et normes industrielles, politique commerciale. Sont exclus la fiscalité générale (`12-fiscalite-finances-publiques`), cloud/IA (`14-numerique-ia…

## 1. Diagnostic & indicateurs
**Constat synthétique** : En 2025, la branche manufacturière représente 11,2 % de la valeur ajoutée totale selon la définition de l’Insee hors raffinage. Les extensions nettes (+76) compensent le recul du nombre de sites (−57) dans le baromètre de la DGE. Les Douanes constatent un déficit manufacturier CAF/FAB de 46,1 Md€. Le poids causal de la fiscalité, des équ…

**Chiffres clés** :
- Part manufacturière dans la valeur ajoutée totale : 11,2 %, soit 298 Md€ hors raffinage (2025)
- Variation nette de l'emploi industriel hors intérim : −18 000 emplois (2025)
- Variation annuelle de l’emploi salarié industriel privé hors intérim : −17 700 emplois (T3 2026)
- Variation mensuelle de la production manufacturière CVS-CJO : +2,2 % (Octobre 2026)
- Solde industriel élargi, hors outre-mer : +19, dont −57 ouvertures nettes et +76 extensions nettes (2025)
- Solde commercial des biens FAB/FAB : −69,2 Md€ (2025)
- Solde commercial manufacturier CAF/FAB : −46,1 Md€, dégradation de 2,4 Md€ sur un an (2025)
- Rendement de la contribution sociale de solidarité des sociétés : 5,337 Md€ réalisés en 2025, prévisions nominales de 5,364 en 2026 et 5,466 en 2027 (2025–2027)
- Calendrier législatif d'extinction de la CVAE : Suppression programmée en 2030 (2026–2030)
- Coût complet de production du nucléaire historique : 60,3 €/MWh sur 2026–2028 et 63,4 €/MWh sur 2029–2031, en euros constants 2026 (2026–2031)
- Seuils du Versement nucléaire universel : 78 et 110 € 2026/MWh, seuils indexés en 2027 et 2028. Minoration proposée nulle pour… (2026–2028)
- Engagements France 2030 et composition des instruments : Environ 33 Md€ contractualisés sur 54 Md€, dont 82 % de subventions, 12 % d'avances… (Fin 2025)
- Volume des marchés publics conclus : 233,3 Md€ de contrats, toutes durées confondues. [Estimation ordre de grandeur] Four… (2024)
- Variation cumulée du coût salarial unitaire nominal manufacturier : +15,7 % en France contre +24,7 % en Allemagne et +17,0 % en Italie (2012–2024)
- Simulation du CIR groupé à 95 % de détention, actualisation de données 2019 : 569 M€ (2025)
- Estimation de la réduction de cotisations salariales sur les heures supplé… : 2,48 Md€ (2025)
- Part de C3S directement payée par l’industrie au sens large : 29,6 % soit environ 1,4 Md€ sur 4,8 Md€ au total (2023)
- Impôts sur la production nets des autres subventions, branche C manufactur… : 8 336,3 M€ courants sur 298 287,7 M€ de VA, soit 2,79 % en France contre 0,85 % en A… (2024)

**Idées reçues débunkées** :
- « La désindustrialisation française provient principalement des délocalisations directes. » → En 2018–2020, 1,7 % des entreprises de plus de 50 employés en France ont délocalisé au moins une activité.
- « L'industrie française bénéficie de 211 Md€ de subventions annuelles sans contrepartie. » → Le chiffre de 211 Md€ pour 2023 couvre l'ensemble des secteurs économiques et inclut les allègements généraux de c…
- « Les salaires français rendent mécaniquement l'industrie moins compétitive que l'industrie allemande. » → De 2019 à 2024, le coût salarial unitaire nominal augmente de 9,8 % en France et 14,6 % en Allemagne dans la branc…
- « Le nucléaire historique permet de garantir gratuitement une électricité industrielle à 42 €/MWh. » → Le coût complet du parc historique atteint 60,3 € constants 2026/MWh sur 2026–2028 et 63,4 €/MWh sur 2029–2031.
- « La réindustrialisation française se poursuit à plein régime en 2025. » → Le solde industriel élargi de +19 résulte des extensions nettes de sites existants, tandis que le solde des ouvert…
- « L'amélioration du déficit commercial en 2025 démontre un redressement manufacturier. » → Les biens en FAB/FAB passent de −79,2 à −69,2 Md€.
- « Le crédit d'impôt recherche suffit à assurer le leadership technologique français. » → Les incitations fiscales à la recherche ont des effets plus forts chez les PME.

## 2. Les 4 variantes actuelles
### `comp-horizontale` — Compétitivité horizontale et capital productif
- **Axe** : Horizontalité fiscale et financière, ouverture compétitive et allocation décentralisée du capital
- **Vision** : Restaurer le rendement de l'investissement productif privé en supprimant la fiscalité cumulative sur le chiffre d'affaires, en facilitant la croissance des PME et en accéléra…
- **Mécanismes** : Extinction intégrale de la C3S avec compensation de la CNAV ; Crédit d’impôt robotisation limité aux PME ; PEA-Industrie réservé aux souscriptions primaires ; Sécurisation des seuils d’effectif ; CIR de groupe et réduction des exonérations salariales
- **Budget central (Md€/an)** : dép. `6.1` | rec. `2.17` | solde `-3.93` | type `mixte`
- **Arbitrages & perdants** : Gagnants : PME et ETI manufacturières, chaînes de sous-traitance domestiques soumises à l… ; Perdants : grands groupes utilisant plusieurs plafonds de CIR, salariés bénéficiant de l'… ; Risque territorial : les entreprises déjà dotées de trésorerie et de capacités d'intégrat…
### `clusters-facteurs` — Pôles industriels, transfert et compétences
- **Axe** : Investissement dans les biens publics productifs et subsidiarité territoriale autour de dix pôles
- **Vision** : Concentrer les moyens publics sur les facteurs de production collectifs dont la rareté bloque la croissance industrielle : foncier équipé, infrastructures de transport et d'é…
- **Mécanismes** : Dix contrats de bassin ; Friches et instruction environnementale ; Consortiums Carnot–COMET ; 35 000 places techniques en alternance ; Baux sur terrains aménagés
- **Budget central (Md€/an)** : dép. `6.028` | rec. `0.3` | solde `-5.728` | type `mixte`
- **Arbitrages & perdants** : Gagnants : dix bassins industriels sélectionnés, PME et ETI intégrées aux consortiums de… ; Perdants parmi les bassins écartés, les établissements et employeurs tertiaires supportan… ; Risque territorial et politique : la concentration des moyens peut accentuer les écarts e…
### `souverainete-ue` — Souveraineté industrielle européenne
- **Axe** : Pilotage sectoriel de l'offre et de la demande, garanties conditionnelles et intégration européenne
- **Vision** : Construire à l'échelle européenne des capacités industrielles critiques capables de résister aux ruptures d'approvisionnement et aux politiques de subvention étrangères. La d…
- **Mécanismes** : Marchés de résilience ; Garanties de dette à jalons ; Crédit d’impôt industrie verte après 2028 ; Ajustement carbone et défense commerciale ; Démonstrateurs publics et licences partagées
- **Budget central (Md€/an)** : dép. `3.645` | rec. `0.15` | solde `-3.495` | type `mixte`
- **Arbitrages & perdants** : Gagnants : producteurs européens de batteries, d'acier bas-carbone, de chimie verte, de c… ; Perdants : acheteurs publics, hôpitaux et industries aval supportant le renchérissement d… ; Risque budgétaire : les contribuables assument des pertes potentiellement corrélées sur l…
### `planification-nationale` — Maîtrise nationale des capacités essentielles
- **Axe** : Actionnariat public stratégique, contrôle des actifs critiques et souveraineté physique nationale
- **Vision** : Garantir la disponibilité nationale d'un ensemble fermé de capacités indispensables à la sécurité économique, sanitaire et militaire, y compris lorsque leur rentabilité privé…
- **Mécanismes** : Fonds souverain de résilience ; Continuité après acquisition ; Achats de sécurité civile et de santé ; Garanties CAPN et contrats pour différence carbone ; Cotisations salariales et restitution proportionnée
- **Budget central (Md€/an)** : dép. `4.75` | rec. `1.25` | solde `-3.5` | type `mixte`
- **Arbitrages & perdants** : Gagnants : salariés et fournisseurs des sites industriels essentiels préservés, bassins s… ; Perdants : contribuables finançant les recapitalisations et les pertes récurrentes, salar… ; Risque budgétaire : les acquisitions publiques peuvent accroître la dette brute même lors…

## 3. Extraits critique (`notes/04_critique.md`)
Titres H2/H3 : 1. Verdict transversal — Les quatre soldes budgétaires doivent être repris ; 2. V1 — `comp-horizontale` — Une baisse générale d'impôts dont le rendement industriel reste indémontré ; 2.1. Effets pervers et comportements stratégiques ; 2.2. Audit du chiffrage ; 2.3. Biais de transposition ; 2.4. Obstacles juridiques ; 2.5. Exécution et acceptabilité ; 2.6. Angles morts intersectoriels ; 3. V2 — `clusters-facteurs` — La sobriété budgétaire repose sur des dépenses déplacées ; 3.1. Effets pervers et comportements stratégiques Extraits financiers : **Faits établis.** La [Cour des co…

## 4. Verdict jury V1
- **Moyenne** : `4.2/5` | **Verdict** : `SOLID`
- Défaut 1 : V1, § 5.2 et manifeste, hypothèse de chiffrage. La chronique centrale retient 1,70 Md€ de crédit robotisation à saturation, alors…
- Défaut 2 : V2, § 5.3. Les quatre tranches équivalentes de dix pôles impliquent au centre 180 000 logements à desservir, sans inventaire des…
- Défaut 3 : V3, § 5.4 et manifeste, garanties de dette. L’encours de 15 Md€ en 2032 suppose cinq tirages annuels au plafond sans défaut antér…

