Tu es un auditeur indépendant de la Phase -1 du projet **Vision France 2027** (mission de recadrage éditorial et de rééquilibrage vision / finances).

## Posture obligatoire
- **Zéro militantisme, zéro consensus mou.** Ne cherche pas un juste milieu confortable.
- **Raisonnement par principes premiers** (incitations, physique/énergie, démographie, droit, capacités administratives, choix de société).
- **Règle d'or Phase -1** : le but de Vision France n'est PAS de faire des plans de finances, mais d'**explorer des visions contrastées du futur de la France** et la façon dont elles s'articulent ou s'excluent. Les finances publiques sont **un indicateur précieux parmi d'autres** (arithmétiquement vérifiable et modulable par la fiscalité/les recettes), **jamais le filtre censeur des idées**.
- **On ne supprime rien** du travail financier existant : tu dois lister ce qui est précieux et doit être préservé.

## Ta mission sur le thème `04-transports-mobilites`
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

Réponds **exclusivement** en JSON valide respectant strictement le schéma fourni (avec `"theme_id": "04-transports-mobilites"`).

---

# Paquet d'audit Phase -1 · 04-transports-mobilites — Transports et mobilités
- **Pôle** : Economie, transition et souverainete
- **Périmètre taxonomie** : Rail (fret, RER métropolitains, petites lignes, concurrence), route et périurbain, électrification des flottes, aérien et maritime, tarification et péages, gouvernance AOM et SNCF.
- **Brief** : # Brief — 04-transports-mobilites | ## Périmètre exact | Rail (fret, RER métropolitains, petites lignes, concurrence), route et périurbain, électrification des flottes et bornes, aérien/maritime, tarification et péages, gouvernance AOM et SNCF. Sont exclus l'urbanisme foncier (`05-logement-urbanisme`) et la fiscalité générale (`12-fiscalite-finances-publiques`). | ## Questions…

## 1. Diagnostic & indicateurs
**Constat synthétique** : La France combine des infrastructures de transport développées, une forte dépendance automobile et un financement public structurellement important. La voiture représente 82 % des voyageurs-kilomètres intérieurs en 2025, tandis que le fret ferroviaire atteint seulement 10,2 % des tonnes-kilomètres. La dispersion géographique des emplois…

**Chiffres clés** :
- Dépense nationale de transport et dépenses des administrations publiques : 541,4 Md€ (18,1 % du PIB), dont 82,4 Md€ de dépenses publiques (2025)
- Part automobile dans les voyageurs-kilomètres intérieurs : 82 % (2025)
- Part modale et trafic du fret ferroviaire : 10,2 % des tonnes-kilomètres, 34,4 milliards de tonnes-kilomètres, trafic en hausse… (2025)
- Émissions territoriales de gaz à effet de serre des transports : 122,9 MtCO₂e, soit une baisse de 9 % par rapport à 2019 (2025)
- Longueur du réseau ferroviaire : 27 370 km, en diminution de 15 % depuis 1995 (2025)
- Offre ferroviaire de voyageurs : 414 millions de trains-kilomètres (2025)
- Concours publics aux TER et Intercités : 19,3 € par train-kilomètre (2025)
- Couverture tarifaire des dépenses de fonctionnement des transports collect… : 41 % au niveau national, 45 % en Île-de-France et 18 % dans les AOM de moins de 100… (2025)
- Produit du versement mobilité : 12,8 Md€ (2025)
- Circulation métropolitaine des poids lourds : 36 milliards de poids lourds-kilomètres, dont 25,2 milliards sous pavillon français… (2025)
- Circulation des véhicules lourds sur les autoroutes concédées : 15,2 milliards de véhicules-kilomètres lourds, selon un champ statistique distinct d… (2025)
- Parc d'autocars et d'autobus : 67 400 autocars et 27 900 autobus au 1er janvier 2026 (2026)
- Parc de voitures particulières et électrification du stock : 40 millions de voitures, âge moyen de 11,8 ans, part électrique de 3,5 % (2026)
- Part électrique des ventes de voitures neuves : 46,4 % en novembre 2026 (2026)
- Produit des malus automobiles : 985 M€ selon le rapport de l'Assemblée nationale, avec une divergence documentaire s… (2025)
- Points de recharge électrique ouverts au public : Plus de 200 000 points en métropole en juillet 2026 (2026)
- Vulnérabilité des ménages aux dépenses de carburant : 13,5 % des ménages ruraux consacrent plus d'un mois de revenu au carburant, contre 9… (2021)
- Résultats économiques des concessions autoroutières : 12,4 Md€ de péages, 4,3 Md€ de résultat net et taux de rentabilité interne moyen de… (2024)
- Programme annuel de renouvellement ferroviaire : 1 017 km de voies, 275 km de caténaires et 380 aiguillages prévus (2026)

**Idées reçues débunkées** :
- « La voiture relève partout d'un simple confort individuel. » → Les espaces ruraux disposent de 64 emplois pour 100 actifs résidents.
- « La concurrence ferroviaire dégrade systématiquement le service public. » → Les prix réels de la liaison Madrid–Valence ont diminué de 50 % entre 2019 et 2025 après la libéralisation espagno…
- « La quasi-gratuité des transports collectifs suffit à provoquer un report massif depuis la voiture. » → Le billet allemand à 9 € de l'été 2022 a augmenté les voyages ferroviaires de 35 %, tandis que le trafic automobil…
- « Toute nouvelle ligne à grande vitesse est automatiquement rentable et écologiquement pertinente. » → Sur six LGV françaises étudiées, le trafic réalisé était inférieur de 24 % aux prévisions.
- « Le véhicule électrique émet autant de gaz à effet de serre que le véhicule thermique en France. » → L'ADEME estime une empreinte carbone environ 2,25 fois inférieure sur 240 000 km grâce notamment au mix électrique…
- « Les bénéfices des concessions autoroutières constituent une recette publique immédiatement récupérable. » → Les concessions ont dégagé 4,3 Md€ de résultat net en 2024, avec un taux de rentabilité interne historique moyen d…
- « Une écotaxe poids lourds peut financer à elle seule une politique ambitieuse de mobilité. » → L'abandon de l'écotaxe française a entraîné environ 958 M€ d'indemnités.

## 2. Les 4 variantes actuelles
### `rail-fiable` — Fiabiliser le rail existant avant d’étendre le réseau
- **Axe** : Investissement public et amélioration de l'offre sur les corridors ferroviaires existants
- **Vision** : Concentrer les ressources publiques sur la fiabilité, la capacité et la fréquence du réseau ferroviaire existant afin d'améliorer sa compétitivité pour les voyageurs régulier…
- **Mécanismes** : Régénération ferroviaire prioritaire ; Traitement ciblé des goulets de capacité ; Soutien aux terminaux de fret ; Services conventionnés et substitutions pendant les travaux ; Gouvernance des capacités et des horaires
- **Budget central (Md€/an)** : dép. `1.47` | rec. `0` | solde `-1.47` | type `mixte`
- **Arbitrages & perdants** : Gagnants : navetteurs réguliers, chargeurs industriels et portuaires, entreprises dépenda… ; Perdants : promoteurs de LGV nouvelles et territoires situés hors des corridors prioritai… ; Les voyageurs subissent des perturbations temporaires liées aux travaux, même avec des se…
### `route-tarifee` — Faire payer l’usage routier aux lieux et heures de saturation
- **Axe** : Tarification des externalités routières et de la congestion avec alternatives préalables
- **Vision** : Utiliser les prix pour réduire la congestion et faire contribuer les usagers aux coûts collectifs de la circulation routière. La stratégie combine une taxation kilométrique d…
- **Mécanismes** : Taxe kilométrique des poids lourds ; Droit urbain autonome de congestion ; Compensation forfaitaire non discriminatoire ; Déploiement préalable de bus express ; Collecte réversible et facturation à blanc
- **Budget central (Md€/an)** : dép. `0.5509` | rec. `0.66` | solde `+0.109` | type `mixte`
- **Arbitrages & perdants** : Gagnants : usagers des bus express, travailleurs disposant d'alternatives crédibles et ch… ; Perdants : travailleurs automobiles captifs hors barème de compensation, sous-traitants d… ; Un automobiliste franchissant deux fois par jour un cordon à 3 € pendant 220 jours acquit…
### `acces-garanti` — Garantir l’accès aux services essentiels par bassin de vie
- **Axe** : Solidarité territoriale et commande publique d'une offre de mobilité accessible
- **Vision** : Garantir aux habitants de chaque bassin de vie une possibilité effective d'aller et revenir vers les principaux pôles d'emploi, de santé et de formation, y compris sans voitu…
- **Mécanismes** : Contrats territoriaux de cars réguliers ; Transport à la demande et garantie de retour ; Pôles de rabattement accessibles ; Complément de tarification sociale ; Centrales de réservation accessibles et coordination des bassins
- **Budget central (Md€/an)** : dép. `1.255` | rec. `0` | solde `-1.255` | type `mixte`
- **Arbitrages & perdants** : Gagnants : personnes sans voiture, ménages ne pouvant financer un second véhicule, jeunes… ; Perdants : contribuables et usagers de communes dont certaines dessertes directes peuvent… ; Le programme assume des coûts élevés par usager en faible densité afin de garantir l'accè…
### `kilometres-electrifies` — Électrifier les kilomètres automobiles contraints
- **Axe** : Incitations économiques ciblées pour décarboner la mobilité automobile dispersée
- **Vision** : Préserver l'autonomie de déplacement des ménages modestes effectuant de nombreux kilomètres contraints et des professionnels dépendants de leur véhicule, tout en accélérant l…
- **Mécanismes** : Aide ciblée à l'acquisition de véhicules électriques ; Recharge résidentielle en copropriété et location ; Conversion des véhicules utilitaires légers ; Bornes publiques dans les zones de carence ; Conservation du barème de malus et microsimulation préalable
- **Budget central (Md€/an)** : dép. `0.575` | rec. `-0.0549` | solde `-0.63` | type `mixte`
- **Arbitrages & perdants** : Gagnants : ménages modestes gros rouleurs disposant d'un financement et d'un stationnemen… ; Perdants relatifs : ménages sans stationnement adapté, personnes exclues du crédit et ach… ; Les contribuables financent les aides et supportent la diminution progressive des recette…

## 3. Extraits critique (`notes/04_critique.md`)
Titres H2/H3 : 1. Verdict comparatif ; 1.1. Comparaison des soldes annuels ; 2. Rectifications factuelles et conventions communes ; 2.1. Actualisation des données disponibles ; 2.2. Comptabilité nationale et financement ; 2.3. Assiette réelle du versement mobilité ; 2.4. Faiblesse commune des scénarios ±20 % ; 3. Variante A — Fiabiliser le rail existant avant d’étendre le réseau ; A.1. Effets pervers et comportements stratégiques ; A.2. Audit budgétaire et industriel Extraits financiers : > **Avis général — Révision substantielle nécessaire avant rédaction du dossier final.** Les quatre philo…

## 4. Verdict jury V1
- **Moyenne** : `4.0/5` | **Verdict** : `SOLID`
- Défaut 1 : V1 A4 et critique §8.1. Rapprocher sur un contrat régional la compensation brute, les péages supplémentaires reçus par SNCF Résea…
- Défaut 2 : V2 B1–B5. Tester un tronçon et un cordon pilotes avec comptages par catégorie, exclusions locales et hypothèses de détour distinc…
- Défaut 3 : V3 C1–C2 et critique C.5. Chiffrer par bassin les moyens du transport à la demande en plus des 2 250 conducteurs de cars. La crit…

