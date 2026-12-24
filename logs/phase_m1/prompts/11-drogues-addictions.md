Tu es un auditeur indépendant de la Phase -1 du projet **Vision France 2027** (mission de recadrage éditorial et de rééquilibrage vision / finances).

## Posture obligatoire
- **Zéro militantisme, zéro consensus mou.** Ne cherche pas un juste milieu confortable.
- **Raisonnement par principes premiers** (incitations, physique/énergie, démographie, droit, capacités administratives, choix de société).
- **Règle d'or Phase -1** : le but de Vision France n'est PAS de faire des plans de finances, mais d'**explorer des visions contrastées du futur de la France** et la façon dont elles s'articulent ou s'excluent. Les finances publiques sont **un indicateur précieux parmi d'autres** (arithmétiquement vérifiable et modulable par la fiscalité/les recettes), **jamais le filtre censeur des idées**.
- **On ne supprime rien** du travail financier existant : tu dois lister ce qui est précieux et doit être préservé.

## Ta mission sur le thème `11-drogues-addictions`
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

Réponds **exclusivement** en JSON valide respectant strictement le schéma fourni (avec `"theme_id": "11-drogues-addictions"`).

---

# Paquet d'audit Phase -1 · 11-drogues-addictions — Drogues et addictions
- **Pôle** : Social et capital humain
- **Périmètre taxonomie** : Régime légal et régulation des substances (cannabis, cocaïne, opioïdes, drogues de synthèse, alcool, tabac) et addictions comportementales, réduction des risques, soins addictologiques, économie des trafics.
- **Brief** : # Brief — 11-drogues-addictions | ## Périmètre exact | Régime légal et sanitaire des substances psychoactives (cannabis, cocaïne, opioïdes, synthèse, alcool, tabac) et addictions comportementales, régulation des marchés, réduction des risques, soins addictologiques et économie des trafics. Sont exclus la police générale (`10-securite-maintien-ordre`) et la chaîne pénale hors s…

## 1. Diagnostic & indicateurs
**Constat synthétique** : En 2025, les services de sécurité ont enregistré 309 800 mises en cause pour usage de stupéfiants, avec des personnes pouvant apparaître plusieurs fois. La Cour des comptes relève les limites de l’amende forfaitaire et de son recouvrement. Son bilan ne permet pas de trancher l’effet causal de la pénalisation sur la consommation. En paral…

**Chiffres clés** :
- Coût social, tabac / alcool / drogues illicites : 156 / 102 / 7,7 Md€ de 2019, dont la majeure partie correspond aux pertes de bien-êt… (2019)
- Effet sur les finances publiques, même ordre : −1,691 / −3,332 / −2,042 Md€, y compris pensions non versées (2019)
- Vies perdues retenues par le modèle, même ordre : 73 189 / 41 080 / 1 230, estimations reprises pour cet exercice (2019)
- Tabagisme quotidien déclaré des 18–75 ans en France hexagonale : 25 % en 2021 puis 18 % en 2024 (2021–2024)
- Alcool pur mis en vente par habitant de 15 ans ou plus : 10,35 puis 9,75 puis 9,39 L. En 2025, 4,81 L de vin et 2,46 L de bière en équivalent… (2023–2025)
- Accises sur les boissons : Vin tranquille 4,19 €/hl, bière au taux normal 8,10 €/hl/degré. Taxe prémix spécifiq… (2026)
- Tabac consommé hors fiscalité nationale : 17,7 % en estimation centrale, dont achats transfrontaliers. Cette part ne mesure pa… (2023)
- Résine et herbe de cannabis : Résine à 8 €/g et 29,6 % de THC en moyenne dans les saisies. Herbe à 10 €/g et 14,3… (2024)
- Taille des marchés de cannabis et de cocaïne en France : Cannabis, 397 tonnes et 2,7 Md€. Cocaïne, 47 tonnes et 3,1 Md€. Estimations centrale… (2023)
- Mises en cause enregistrées pour usage de stupéfiants : 309 800, en hausse de 7 % sur un an. Ce flux dépend des pratiques de contrôle (2025)
- Amendes forfaitaires délictuelles (AFD) : 499 900 tous délits en 2024. Sur la période étudiée, 34,6 % de paiements au stade fo… (2018–2024 selon délit)
- Produit brut des jeux (PBJ) en France : 13,7 puis 14,1 Md€ sur la même série. +2,92 % sur les arrondis, +3 % publié. Le PBJ… (2024–2025)
- Accès au soin spécialisé : Deux mois en moyenne entre premier contact et rendez-vous soignant en CSAPA. La moye… (2026)
- Enquête des CSAPA : 253 centres répondants sur 497, plus de 190 000 patients décrits. La cocaïne motive… (2024)
- Coût de la lutte contre le trafic : 1,8 Md€ estimés par la Cour, qui souligne les lacunes du suivi des moyens. Périmètre… (Rapport 2024)
- Avoirs confisqués, toutes infractions : 212 M€ confisqués, dont 145 M€ versés au budget général. L’agence signale aussi 47 M… (2025)

**Idées reçues débunkées** :
- « Les taxes sur le tabac et l’alcool rapportent net à l’État. » → En 2019, Kopp impute à l’alcool 7,849 Md€ de traitements et 4 Md€ de taxes.
- « Tout achat de tabac hors réseau est de la contrebande. » → L’écart estimé de 17,7 % inclut des achats frontaliers.
- « La répression suffit à expliquer le recul du cannabis adolescent. » → À 16 ans, l’expérimentation recule de 31 % à 8,4 % entre 2015 et 2024.
- « Les drogues illicites coûtent collectivement plus cher que l’alcool. » → Le modèle français de 2019 donne 102 Md€ pour l’alcool et 7,7 Md€ pour les drogues illicites.
- « Toute dépénalisation fait exploser l’usage chez les jeunes. » → La méta-analyse américaine distingue légalisation médicale et récréative.
- « La consommation en détention mesure le nombre de condamnations pour usage. » → Dans ESSPRI, 26 % des détenus interrogés déclarent un usage quotidien de cannabis en détention.
- « Multiplier les saisies suffit à mesurer la raréfaction de l’offre. » → Un tonnage saisi reflète aussi les moyens déployés et les routes empruntées.

## 2. Les 4 variantes actuelles
### `dissuasion-patrimoniale-ciblee` — Dissuasion patrimoniale ciblée
- **Axe** : Prohibition maintenue et enquête patrimoniale
- **Vision** : Cette doctrine assume le refus normatif de banaliser par la loi des substances addictives. Elle parie sur l’exécution des décisions et la perte des profits. Sa réussite se ju…
- **Mécanismes** : Frappe patrimoniale et contrôles portuaires ; Dissuasion graduée ; Coopération numérique et tabac ; Publicité des jeux ; Prévention scolaire et socle opioïdes
- **Budget central (Md€/an)** : dép. `0.573` | rec. `-0.015` | solde `-0.588` | type `mixte`
- **Arbitrages & perdants** : Gagnants possibles, les riverains des ports si les réseaux reculent et les filières vitic… ; Perdants, les intermédiaires de blanchiment, les usagers sanctionnés et les diffuseurs et… ; V1 coûte 0,588 Md€ au centre et laisse sans réponse fiscale le poids sanitaire de l’alcoo…
### `depenalisation-sanitaire-integrale` — Dépénalisation sanitaire intégrale
- **Axe** : Offre interdite et réponse sanitaire nationale pour tous les usages
- **Vision** : V2 juge prioritaire de rapprocher du soin les personnes à risque, tout en maintenant l’interdiction du commerce du cannabis. L’État accepte le coût politique d’un relèvement…
- **Mécanismes** : Dépénalisation séquencée et commissions ; Offre de soin et logement ; Droits sur le vin et la bière ; Contribution sur les jeux et droits tabac ; Prévention et cannabis médical
- **Budget central (Md€/an)** : dép. `1.446` | rec. `1.549` | solde `+0.103` | type `mixte`
- **Arbitrages & perdants** : Gagnants possibles, les patients en attente, les ménages touchés par les dommages de l’al… ; Les ménages modestes dépendants qui ne réduisent pas leurs achats perdent du pouvoir d’ac… ; Les exploitations d’entrée de gamme, les saisonniers, les cafés et les buralistes support…
### `monopole-public-cannabis-regule` — Monopole public du cannabis régulé
- **Axe** : Monopole public envisagé après accord et préparation nationale
- **Vision** : Face à l’incertitude sur la composition des produits et aux risques d’une promotion commerciale, V3 réserverait la distribution à une société publique soumise à un mandat san…
- **Mécanismes** : Deux étapes de droit et négociation ; Chaîne publique contrôlée après autorisation ; Tarification après autorisation ; Réallocation des heures et lutte contre les autres trafics ; Priorité sanitaire et clause de révision
- **Budget central (Md€/an)** : dép. `0.465` | rec. `0.036` | solde `-0.429` | type `mixte`
- **Arbitrages & perdants** : Gagnants en année 5, les patients bénéficiant de nouvelles consultations et les enquêtes… ; Les contribuables portent le coût même si aucun traité ne change. ; Après ouverture, les adultes éligibles gagneraient une garantie de composition.
### `voie-associative-subsidiarite` — Voie associative, subsidiarité et fiscalité pigouvienne
- **Axe** : Accès associatif sans commerce et prévention territoriale
- **Vision** : V4 réserve la production aux ménages et aux associations à but non lucratif, sous conditions. Elle écarte les concessions commerciales municipales, les enchères et la distrib…
- **Mécanismes** : Détention personnelle et autoculture ; Associations et compétence nationale ; Contrôle sanitaire et financier ; Fiscalité modérée ; Contrats pluriannuels ARS–communes
- **Budget central (Md€/an)** : dép. `0.61` | rec. `0.816` | solde `+0.206` | type `mixte`
- **Arbitrages & perdants** : Gagnants possibles, les adultes pouvant cultiver, les adhérents et les communes qui renfo… ; Perdants, les ménages sans espace, les acheteurs occasionnels exclus des clubs et les exp… ; Les réseaux conserveraient une part de la clientèle.

## 3. Extraits critique (`notes/04_critique.md`)
Titres H2/H3 : 1. Crash-test de V1 — `dissuasion-patrimoniale-ciblee` ; 2. Crash-test de V2 — `depenalisation-sanitaire-integrale` ; 3. Crash-test de V3 — `monopole-public-cannabis-regule` ; 4. Crash-test de V4 — `concessions-locales-marche-encadre` ; 5. Synthèse transversale : proximités, sources faibles et garde-fous ; 5.1. Proximité entre variantes ; 5.2. Affirmations et sources faibles à corriger/re-vérifier par le rédacteur ; 5.3. Garde-fous concrets par variante (sans trahir leur philosophie) ; 6. Sources complémentaires vérifiées lors de cet audit Extraits financiers : | **2. Audit du…

## 4. Verdict jury V1
- **Moyenne** : `4.4/5` | **Verdict** : `SOLID`
- Défaut 1 : Au § 5.3, relier la borne basse de 600 ETP des commissions à un volume explicite. Avec 20 ETP de coordination et même 50 renforts…
- Défaut 2 : Au § 5.3, compléter le calcul des heures des commissions par celui des soins en aval. Pour chaque bassin, rapprocher la file init…
- Défaut 3 : Au § 3.2 et dans les références comparatives du manifeste, distinguer les bilans de déploiement des évaluations de résultats. Pou…

