Tu es un auditeur indépendant de la Phase -1 du projet **Vision France 2027** (mission de recadrage éditorial et de rééquilibrage vision / finances).

## Posture obligatoire
- **Zéro militantisme, zéro consensus mou.** Ne cherche pas un juste milieu confortable.
- **Raisonnement par principes premiers** (incitations, physique/énergie, démographie, droit, capacités administratives, choix de société).
- **Règle d'or Phase -1** : le but de Vision France n'est PAS de faire des plans de finances, mais d'**explorer des visions contrastées du futur de la France** et la façon dont elles s'articulent ou s'excluent. Les finances publiques sont **un indicateur précieux parmi d'autres** (arithmétiquement vérifiable et modulable par la fiscalité/les recettes), **jamais le filtre censeur des idées**.
- **On ne supprime rien** du travail financier existant : tu dois lister ce qui est précieux et doit être préservé.

## Ta mission sur le thème `13-agriculture-alimentation`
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

Réponds **exclusivement** en JSON valide respectant strictement le schéma fourni (avec `"theme_id": "13-agriculture-alimentation"`).

---

# Paquet d'audit Phase -1 · 13-agriculture-alimentation — Agriculture et alimentation
- **Pôle** : Territoires et cadre de vie
- **Périmètre taxonomie** : Revenu agricole et partage de la valeur, renouvellement des générations et foncier agricole, PAC, pesticides, eau, élevage et méthane, souveraineté protéique, agroécologie et agriculture de précision, accès à une alimentation saine.
- **Brief** : # Brief — 13-agriculture-alimentation | ## Périmètre exact | Revenu agricole et partage de la valeur, renouvellement des exploitations et foncier, PAC, pesticides, eau, élevage et méthane, souveraineté protéique, agroécologie et agriculture de précision, accès à une alimentation saine. Sont exclus l'énergie générale (`01-energie-climat`) et le système de soins (`08-sante-auton…

## 1. Diagnostic & indicateurs
**Constat synthétique** : La France conserve une base agricole diversifiée et d'importantes capacités exportatrices, mais connaît une concentration des exploitations, un vieillissement des actifs, une dégradation de son solde commercial agroalimentaire et des dépendances critiques dans certaines filières. Les soutiens publics stabilisent la production sans garant…

**Chiffres clés** :
- Production agricole hors subventions : 93,8 Md€ en euros courants (2025)
- Valeur ajoutée brute agricole au coût des facteurs : 44,4 Md€ (2025)
- Concours publics européens et nationaux à la production agricole : 16,1 Md€ (2024)
- Nombre d'exploitations agricoles métropolitaines : 489 977 en 2010 et 389 779 en 2020 (2010-2020)
- Nombre d'exploitations agricoles métropolitaines : Environ 350 000 (2023)
- Surface agricole utilisée en métropole : 26,96 millions d'hectares en 2010 et 26,75 millions en 2020 (2010-2020)
- Part des exploitants agricoles âgés d'au moins 55 ans : 43 %, contre 36 % en 2010 (2020)
- Taux de pauvreté monétaire des exploitants agricoles : 17,7 %, contre 14,4 % pour l'ensemble de la population (2020)
- Prix moyen des terres et prés libres non bâtis : 6 400 €/ha (2024)
- Solde commercial agricole et agroalimentaire tous partenaires : +181 M€, en recul de 4,8 Md€ sur un an (2025)
- Taux d'auto-approvisionnement par produit : 182 % pour le blé tendre, 72 % pour le poulet et 50 % pour les graines de soja (2022-2024)
- Ventes de substances phytosanitaires : 70 100 tonnes, dont 16 % de substances classées CMR (2024)
- Indicateur harmonisé de risque phytosanitaire HRI1 : 53, contre 50 en 2023, base 100 sur 2011-2013 (2024)
- Prélèvements agricoles d'eau douce en métropole : 2,8 milliards de m³, soit 9,8 % des prélèvements (2023)
- Part agricole de la consommation nette d'eau douce : 61 %, dans le périmètre retenu après restitutions estimées (2023)
- Émissions territoriales de gaz à effet de serre de l'agriculture : 77,5 MtCO₂e, dont 43 MtCO₂e de méthane, hors usages des terres (2024)
- Achats alimentaires et boissons non alcoolisées des ménages : 192,8 Md€, soit 12,5 % de leur dépense de consommation (2025)
- Nombre de personnes recourant à l'aide alimentaire en métropole : Entre 2 et 4 millions de personnes (2021)

**Idées reçues débunkées** :
- « Tous les agriculteurs sont pauvres. » → En 2020, leur niveau de vie médian atteint 22 900 € contre 22 400 € pour l'ensemble de la population, avec une dis…
- « La marge des distributeurs explique intégralement l'écart entre prix agricole et prix en rayon. » → Les marges brutes financent également le personnel, les pertes, la logistique et l'énergie.
- « Être le premier bénéficiaire de la PAC garantit des gains de parts de marché. » → La France reçoit les montants bruts de PAC les plus élevés tout en connaissant une stagnation des volumes et un dé…
- « Les excédents céréaliers garantissent l'autonomie alimentaire française. » → Sur 2022-2024, le taux d'auto-approvisionnement atteint 182 % pour le blé tendre, 72 % pour le poulet et 50 % pour…
- « Toute réduction des pesticides entraîne nécessairement une baisse des rendements. » → Une étude observationnelle de 946 exploitations françaises identifie une réduction potentielle de 42 % de l'usage…
- « L'agriculture exerce une faible pression sur l'eau puisqu'elle représente moins de 10 % des prélèvements. » → En 2023, l'agriculture représente 9,8 % des prélèvements et 61 % de la consommation nette d'eau dans les périmètre…
- « Chaque tonne de méthane évitée en France représente automatiquement un gain climatique mondial équivalent. » → La baisse du cheptel contribue à la réduction des émissions territoriales.

## 2. Les 4 variantes actuelles
### `fiscalite-dommages-agricoles` — Faire payer les dommages et protéger les achats alimentaires
- **Axe** : Fiscalité environnementale nationale et compensation alimentaire ciblée selon les ressources
- **Vision** : Internaliser les dommages environnementaux dans les décisions de production tout en protégeant l'accès des ménages modestes aux aliments ciblés. Les exploitants conservent le…
- **Mécanismes** : Majoration différenciée de la redevance pour pollutions diffuses ; Campagnes expérimentales de liquidation du méthane ; Équipements de mesure et essais agronomiques comparatifs ; Remise alimentaire individuelle et contrats de conversion ; Coordination européenne des références et des échanges
- **Budget central (Md€/an)** : dép. `0.84` | rec. `0.08` | solde `-0.76` | type `mixte`
- **Arbitrages & perdants** : Gagnants : ménages modestes utilisant la remise alimentaire et exploitants capables de su… ; Perdants : producteurs et vendeurs de substances fortement majorées, exploitations dépour… ; Le contribuable supporte le financement résiduel des droits alimentaires et de la convers…
### `transformation-proteines` — Reconstruire les capacités de transformation et les débouchés protéiques
- **Axe** : Politique industrielle agricole nationale ciblée sur les capacités additionnelles et les débouchés…
- **Vision** : Résoudre les défauts de coordination entre production agricole et transformation en finançant des capacités industrielles dont le besoin est démontré. La priorité porte sur l…
- **Mécanismes** : Réduction fiscale non remboursable contingentée ; Contrats fournisseurs vérifiables et signalements confidentiels ; Plateformes d'essai et cofinancement d'actifs additionnels ; Sélection industrielle associée à la transmission des exploitati… ; Sécurisation européenne des régimes d'aide
- **Budget central (Md€/an)** : dép. `0.435` | rec. `-0.03` | solde `-0.465` | type `mixte`
- **Arbitrages & perdants** : Gagnants : producteurs obtenant un nouveau débouché, repreneurs effectivement contraints… ; Perdants : acheteurs dominants dont le pouvoir de négociation diminue, bassins trop dispe… ; Le contribuable assume une fraction du risque de surinvestissement, de sous-utilisation d…
### `contrats-ecologiques-bassin` — Acheter des services écologiques sous plafond de bassin
- **Axe** : Décentralisation hydrologique et rémunération contractuelle de services environnementaux additionne…
- **Vision** : Faire de la capacité écologique d'un bassin le préalable à toute décision d'usage, puis rémunérer les prestations agricoles supplémentaires au-delà des obligations existantes…
- **Mécanismes** : Supplément saisonnier de redevance hydrique ; Plafond physique opposable préalable ; Réseau public de comptage et d'observation ; Contrats écologiques de cinq ans ; Registre des engagements et articulation européenne
- **Budget central (Md€/an)** : dép. `0.585` | rec. `0.012` | solde `-0.573` | type `mixte`
- **Arbitrages & perdants** : Gagnants : exploitants capables de fournir des services écologiques additionnels à coût m… ; Perdants : irrigants dépendants des cultures estivales, entreprises de transformation ass… ; Le programme assume une contraction possible des volumes agricoles dans les bassins les p…
### `service-territorial-repas` — Garantir un repas accessible par un service territorial
- **Axe** : Investissement public territorial et restauration non marchande à tarification sociale
- **Vision** : Garantir un accès concret à des repas préparés dans les territoires où l'insécurité alimentaire résulte simultanément de contraintes économiques et matérielles. Les collectiv…
- **Mécanismes** : Contribution fiscale sur les hauts revenus ; Tarification sociale et accessibilité du service ; Adaptation progressive des cuisines et points de retrait ; Régie non marchande et évaluation comparative ; Commande publique alimentaire ouverte et structurée
- **Budget central (Md€/an)** : dép. `0.9` | rec. `0.35` | solde `-0.55` | type `mixte`
- **Arbitrages & perdants** : Gagnants : ménages confrontés au manque de revenu, à l'isolement ou à l'impossibilité de… ; Perdants : contribuables au-dessus du seuil fiscal retenu, restaurateurs et commerces con… ; La fourniture collective d'un repas réduit la liberté de choix dont bénéficierait un tran…

## 3. Extraits critique (`notes/04_critique.md`)
Titres H2/H3 : 1. Verdict général ; 2. Contrôles transversaux préalables ; 2.1. Actualisation des données et limites des assiettes ; 2.2. Droit européen commun aux quatre variantes ; 2.3. Constitution, égalité devant les charges publiques et protection des biens ; 2.4. SEC 2010, trésorerie et doubles comptes ; 3. Variante A — Faire payer les dommages agricoles ; 3.1. Effets pervers et comportements stratégiques ; 3.2. Audit fiscal et budgétaire ; 3.3. Biais de transposition Extraits financiers : La faiblesse principale de la première version tient au traitement des assiettes. Plusieurs recett…

## 4. Verdict jury V1
- **Moyenne** : `4.0/5` | **Verdict** : `SOLID`
- Défaut 1 : V4 (§ 5.1 et 5.5). À 20 % du déploiement, 20 millions de repas sur 200 jours exigeraient 2 500 repas par jour et par site si seul…
- Défaut 2 : V2 (§ 5.3 et 04, § 7.2). Les 30 projets annuels et les 18 plateformes cumulées ne mesurent pas la capacité manquante. Chiffrer pa…
- Défaut 3 : Financement (§ 5.1, 6.1 et 6.2). Les besoins centraux de 465 à 760 M€ en 2032 restent à couvrir. Pour chaque option prise isoléme…

