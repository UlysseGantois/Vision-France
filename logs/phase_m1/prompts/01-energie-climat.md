Tu es un auditeur indépendant de la Phase -1 du projet **Vision France 2027** (mission de recadrage éditorial et de rééquilibrage vision / finances).

## Posture obligatoire
- **Zéro militantisme, zéro consensus mou.** Ne cherche pas un juste milieu confortable.
- **Raisonnement par principes premiers** (incitations, physique/énergie, démographie, droit, capacités administratives, choix de société).
- **Règle d'or Phase -1** : le but de Vision France n'est PAS de faire des plans de finances, mais d'**explorer des visions contrastées du futur de la France** et la façon dont elles s'articulent ou s'excluent. Les finances publiques sont **un indicateur précieux parmi d'autres** (arithmétiquement vérifiable et modulable par la fiscalité/les recettes), **jamais le filtre censeur des idées**.
- **On ne supprime rien** du travail financier existant : tu dois lister ce qui est précieux et doit être préservé.

## Ta mission sur le thème `01-energie-climat`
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

Réponds **exclusivement** en JSON valide respectant strictement le schéma fourni (avec `"theme_id": "01-energie-climat"`).

---

# Paquet d'audit Phase -1 · 01-energie-climat — Énergie et climat
- **Pôle** : Economie, transition et souverainete
- **Périmètre taxonomie** : Mix électrique, nucléaire et ENR, réseaux, marché européen de l'électricité, décarbonation de la chaleur et de l'industrie, signal-prix carbone, eau et adaptation climatique.
- **Brief** : # Brief — 01-energie-climat | ## Périmètre exact | Mix électrique (nucléaire, EPR2, ENR), réseaux, marché européen de l'électricité, chaleur et industrie décarbonées, signal-prix carbone, eau et adaptation climatique. Sont exclus la rénovation résidentielle (`05-logement-urbanisme`), la mobilité (`04-transports-mobilites`) et le méthane agricole (`13-agriculture-alimentation`).

## 1. Diagnostic & indicateurs
**Constat synthétique** : La France dispose d'une production électrique décarbonée à 95,2 % en 2025, mais les combustibles fossiles représentent encore 58,0 % de sa consommation finale énergétique. L'électrification des usages constitue donc un enjeu majeur de souveraineté, de compétitivité industrielle et de réduction des émissions. Les principaux obstacles sont…

**Chiffres clés** :
- Production électrique et part décarbonée : 547,5 TWh, dont 95,2 % décarbonés (521,1 TWh) (2025)
- Consommation électrique corrigée des effets climatiques : 451 TWh, soit +0,4 % par rapport à 2024 et −6 % par rapport à la moyenne pré-crise (2025)
- Exportations nettes d'électricité : 92,3 TWh (2025)
- Solde commercial électrique : +5,5 Md€ (2025)
- Intensité carbone directe de la production électrique : 19,6 gCO₂éq/kWh. À 547,5 TWh le produit donne 10,731 Mt. L’agrégat de 10,9 Mt publié… (2025)
- Prix spot moyen et nombre d'heures à prix négatif : 61 €/MWh et 513 heures négatives, contre 352 heures en 2024 (2025)
- Part des combustibles fossiles dans la consommation finale énergétique : 58,0 %, dont 2,4 points indirects (2025, provisoire)
- Taux d'indépendance énergétique : 62,7 % (2025)
- Émissions territoriales de gaz à effet de serre hors UTCATF : 359 MtCO₂e, soit −2,1 % par rapport à 2024 (estimation arrondie) (2025, estimation)
- Empreinte carbone de la demande finale : 571 MtCO₂e, soit 8,3 tCO₂e par habitant et 52 % d'émissions importées (2025)
- Prix finaux de l'électricité : 254,6 €/MWh TTC pour les ménages et 148,8 €/MWh HTVA pour les entreprises (2025)
- Coût complet du parc nucléaire historique : 60,3 € constants 2026/MWh pour la période 2026–2028 (2025–2026)
- Revenus nucléaires prévisionnels et activation du VNU : 65,63 €/MWh de revenus prévisionnels et minoration tarifaire proposée nulle pour 2027 (2026)
- Devis du programme de six EPR2 et calendrier : 72,8 Md€ constants 2020 de devis conditionnel, première mise en service visée en 2038 (Décembre 2026)
- Prélèvements bruts d'eau douce : 29,4 milliards de m³ hors hydroélectricité en France. Sur 28,9 milliards en métropol… (2023, publication 2026)
- Consommation nette d'eau douce : 3,8 milliards de m³ en métropole hors canaux et hydroélectricité, dont 61 % pour l’a… (2023)
- Prélèvements agricoles estimés forfaitairement : 23 % des volumes agricoles prélevés (2023, publication 2026)
- Facture énergétique extérieure nette : 45,8 Md€ (2025, provisoire)
- Investissements climatiques annuels : 102 Md€, en recul de 5 % par rapport à 2023 (2024)
- Population de référence pour le dividende climatique : 69,082 millions d'habitants (Janvier 2026)
- Charges de service public de l'énergie : 12,3 Md€ de charges prévisionnelles après réévaluation (2026)
- Dépenses fiscales défavorables de la catégorie transports du Budget vert : 3,1 Md€ sur 4,1 Md€ de dépenses défavorables de cette catégorie, périmètre partiel (PLF 2027, octobre 2026)
- Projets soutenus par le Fonds Chaleur : 1 200 projets aidés, distincts des capacités effectivement mises en service (2025)

**Idées reçues débunkées** :
- « Le marché européen impose systématiquement aux Français un prix de l'électricité indexé sur le gaz. » → Le prix spot français moyen atteint 61 €/MWh en 2025 et les prix finaux restent sous la moyenne européenne.
- « Le faible coût du nucléaire historique démontre que le nucléaire neuf est systématiquement moins coûteux que… » → Le coût complet de 60,3 €/MWh concerne les réacteurs historiques.
- « Les centrales nucléaires sont les principales responsables de la consommation d'eau douce en France. » → Les centrales électriques représentent 45 % des prélèvements bruts métropolitains hors hydroélectricité et environ…
- « La France a pratiquement achevé sa décarbonation grâce à son parc électrique. » → L'électricité est décarbonée à 95,2 %, tandis que les fossiles représentent encore 58,0 % de l'énergie finale et q…
- « La suppression des niches fiscales défavorables à l'environnement suffirait à financer intégralement la trans… » → Le Budget vert recense 3,1 Md€ de dépenses fiscales défavorables au titre des transports dans le PLF 2027.
- « Le bouclier tarifaire protégeant les consommateurs constitue une solution durable et sans effets secondaires. » → Les dispositifs de crise ont amorti la hausse des prix, pour un coût cumulé estimé à près de 72 Md€ bruts et 36 Md…
- « La baisse récente de la consommation électrique dispense de renforcer les réseaux et les capacités de product… » → La consommation électrique corrigée atteint 451 TWh en 2025, en recul de 6 % par rapport à la moyenne pré-crise.

## 2. Les 4 variantes actuelles
### `nucleaire-pilotable` — Parc pilotable sous conditions
- **Axe** : Planification nationale des capacités pilotables et engagement conditionnel du bilan souverain
- **Vision** : Préserver une capacité industrielle nationale de construction nucléaire en série et prolonger, sous contrôle indépendant de sûreté, la disponibilité du parc historique. L'Éta…
- **Mécanismes** : Financement garanti et bonifié des EPR2 ; Priorité aux arrêts programmés du parc historique ; Qualification professionnelle et contrôle indépendant ; Adaptation hydrique et thermique du parc historique ; Majoration de l'accise normale sur le gaz
- **Budget central (Md€/an)** : dép. `0.69` | rec. `0.608` | solde `-0.082` | type `mixte`
- **Arbitrages & perdants** : Gagnants parmi les fournisseurs de la filière, les salariés qualifiés et les équipes affe… ; Perdants : consommateurs de gaz soumis à une accise supplémentaire dès 2028 et contribuab… ; Risque politique et budgétaire assumé : engager des ressources publiques avant la product…
### `fiscalite-dividende` — Accises carbone et dividende climatique
- **Axe** : Signal-prix national, redistribution universelle et choix technologique décentralisé
- **Vision** : Modifier les décisions de remplacement des équipements fossiles par un signal-prix carbone prévisible, articulé avec le marché européen ETS2 et accompagné d'une restitution i…
- **Mécanismes** : Complément national d'accise carbone articulé à ETS2 ; Dividende climatique trimestriel uniforme ; Réduction recalibrée de l'accise électrique ; Réduction du remboursement gazole poids lourds ; Accès universel au dividende et transparence distributive
- **Budget central (Md€/an)** : dép. `2.10715` | rec. `2.10715` | solde `0` | type `mixte`
- **Arbitrages & perdants** : Gagnants : ménages sobres en combustibles fossiles, foyers modestes urbains et ménages dé… ; Perdants : ménages ruraux ou périurbains captifs du chauffage et des déplacements fossile… ; Une famille de quatre personnes percevrait environ 117 € de dividende annuel en central.…
### `contrats-flexibilite` — Électricité sous contrat et flexibilité de bassin
- **Axe** : Investissement privé sous contrats longs, coordination territoriale et flexibilité de la demande
- **Vision** : Confier aux producteurs, acheteurs industriels et banques le risque commercial des nouveaux investissements électriques, en facilitant les contrats privés de dix à quinze ans…
- **Mécanismes** : Plateformes de contrats privés de dix à quinze ans ; Transparence des raccordements et accès flexible au réseau ; Soutien concurrentiel au stockage thermique et à la flexibilité ; Ingénierie de bassin et expertise indépendante ; Majoration de l'accise gaz et extinction des guichets inefficaces
- **Budget central (Md€/an)** : dép. `0.275` | rec. `0.306` | solde `+0.031` | type `mixte`
- **Arbitrages & perdants** : Gagnants : industriels capables de moduler leur consommation, PME regroupées et producteu… ; Perdants : bassins dépourvus d'acheteurs solvables, entreprises à procédés continus peu m… ; Risque politique assumé : concentration des investissements dans les territoires économiq…
### `chaleur-eau-bassin` — Chaleur collective et partage de l'eau par bassin
- **Axe** : Planification territoriale des infrastructures collectives et tarification saisonnière des ressourc…
- **Vision** : Confier aux collectivités et aux institutions de bassin la mutualisation des infrastructures de chaleur et la gestion des conflits d'usage de l'eau. Les réseaux de chaleur fa…
- **Mécanismes** : Planification thermique communale et souscriptions fermes ; Subventions d'équipement aux réseaux de chaleur ; Investissements hydriques et métrologie contradictoire ; Redevance saisonnière sur la consommation nette d'eau ; Majoration recalibrée de l'accise gaz
- **Budget central (Md€/an)** : dép. `0.59` | rec. `0.615` | solde `+0.025` | type `mixte`
- **Arbitrages & perdants** : Gagnants : communes denses, hôpitaux, logements collectifs raccordés et usagers de l'eau… ; Perdants : consommateurs de gaz résidant hors des zones raccordables, irrigants fortement… ; Risque politique assumé : conflits territoriaux concernant les mesures de consommation ne…

## 3. Extraits critique (`notes/04_critique.md`)
Titres H2/H3 : 1. Failles communes aux quatre variantes ; 1.1. Une référence budgétaire insuffisamment définie ; 1.2. L’accise sur le gaz fabrique artificiellement des excédents ; 1.3. Un même euro nucléaire ne peut financer deux politiques ; 2. Variante A — Parc pilotable sous conditions ; 2.1. Effets pervers et comportements stratégiques ; 2.2. Chiffrage et financement — correction bloquante ; 2.3. Transposition étrangère ; 2.4. Droit français et européen ; 2.5. Exécution et acceptabilité Extraits financiers : > **Verdict général.** Les quatre variantes reposent sur des philosophies suffisa…

## 4. Verdict jury V1
- **Moyenne** : `4.2/5` | **Verdict** : `SOLID`
- Défaut 1 : Au § 6.1, confronter les heures de disponibilité récupérées en V1 et les effacements et recharges de V3 à des chroniques horaires…
- Défaut 2 : Au § 5.3, tester le plancher de la baisse électrique dès 2028. Avec 6 milliards de litres à titre de stress, le premier palier ra…
- Défaut 3 : Au § 5.5, établir par sous-bassin les volumes agricoles dont les restitutions sont vérifiables et isoler le scénario où seule l’a…

