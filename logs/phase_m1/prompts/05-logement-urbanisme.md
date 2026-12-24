Tu es un auditeur indépendant de la Phase -1 du projet **Vision France 2027** (mission de recadrage éditorial et de rééquilibrage vision / finances).

## Posture obligatoire
- **Zéro militantisme, zéro consensus mou.** Ne cherche pas un juste milieu confortable.
- **Raisonnement par principes premiers** (incitations, physique/énergie, démographie, droit, capacités administratives, choix de société).
- **Règle d'or Phase -1** : le but de Vision France n'est PAS de faire des plans de finances, mais d'**explorer des visions contrastées du futur de la France** et la façon dont elles s'articulent ou s'excluent. Les finances publiques sont **un indicateur précieux parmi d'autres** (arithmétiquement vérifiable et modulable par la fiscalité/les recettes), **jamais le filtre censeur des idées**.
- **On ne supprime rien** du travail financier existant : tu dois lister ce qui est précieux et doit être préservé.

## Ta mission sur le thème `05-logement-urbanisme`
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

Réponds **exclusivement** en JSON valide respectant strictement le schéma fourni (avec `"theme_id": "05-logement-urbanisme"`).

---

# Paquet d'audit Phase -1 · 05-logement-urbanisme — Logement et urbanisme
- **Pôle** : Territoires et cadre de vie
- **Périmètre taxonomie** : Construction, foncier et ZAN, densification, logement social (HLM), locatif privé et encadrement des loyers, DPE et rénovation thermique, copropriétés, sans-abrisme.
- **Brief** : # Brief — 05-logement-urbanisme | ## Périmètre exact | Construction neuve, foncier et ZAN, densification, logement social (HLM), locatif privé et encadrement des loyers, DPE et rénovation thermique, copropriétés dégradées, sans-abrisme. Sont exclus les réseaux de transport (`04-transports-mobilites`), le tourisme (`15-culture-tourisme-amenagement`) et la fiscalité globale (`12…

## 1. Diagnostic & indicateurs
**Constat synthétique** : Avec 38,6 millions de logements en France hors Mayotte, la coexistence de logements vides et de ménages qui ne trouvent pas à se loger tient à une triple fracture. La vacance se concentre dans des territoires moins dynamiques tandis que l’offre manque près des emplois. Un locataire privé consacre en moyenne 25,4 % de ses revenus au logem…

**Chiffres clés** :
- Parc et occupation : 38,6 M, dont 82,7 % de résidences principales, 2,9 M de vacants et 3,8 M de résidenc… (2026)
- Propriété occupante : 57,3 % des ménages propriétaires, dont 19,8 points d’accédants contre 21,4 en 2020 (2026)
- Taille moyenne des ménages : 2,14 personnes (2023)
- Dépense nationale et aides : 620,7 Md€ et 45,9 Md€ (2025)
- Construction : 379 222 logements autorisés, 274 611 commencés, respectivement −8,8 % et −21,3 % par… (2025)
- Crédit immobilier : Près de 99,6 % de la production annuelle à taux fixe (2025)
- Parc locatif social : 5,4 M de logements, loyer moyen de 6,76 €/m² par mois, mobilité de 7,1 % contre 9,3… (2025)
- Effort des ménages : 25,4 % pour les locataires privés et 7,4 % pour les propriétaires non accédants (2024)
- Passoires énergétiques F et G : 3,1 M de résidences principales, soit 10,0 % (2026)
- Aides de l’Anah : 379 428 logements rénovés, 4,39 Md€ d’aides (2025)
- Intermédiation locative : 93 000 places financées par l’État (mars 2026)
- Hébergement hôtelier : 22,10 € par personne et par nuit en moyenne, soit 8 066,50 € pour 365 nuits (2024)
- Mutation immobilière : 11,9 Md€ de droits départementaux, +20,4 % sur un an (2025)
- Fiscalité patrimoniale : IFI de 2,3 Md€ (2025)
- TVA à 10 % sur travaux : Dépense fiscale prévue de 2,465 Md€ (2026)
- THRS : Baisse de 9,7 % des montants mis à charge (2025)
- Nouveaux crédits à l’habitat hors renégociations : 3,08 % en décembre (2025)

**Idées reçues débunkées** :
- « « Mobiliser les logements vacants suffirait à résoudre la crise. » » → Le volume brut comprend les intervalles entre deux locations, les successions et des bâtiments à restaurer.
- « « L’encadrement protège tous les locataires ou détruit tout le marché. » » → Les évaluations françaises identifient un effet moyen sur la hausse du loyer.
- « « Un surloyer suffit à libérer les HLM. » » → Il peut modifier un arbitrage financier.
- « « Les normes expliquent à elles seules la chute du neuf. » » → Coût du foncier, solvabilité à crédit et délai d’autorisation jouent simultanément.
- « « Les aides profitent intégralement aux ménages modestes. » » → Dans l’expérience française des années 1990, une partie est passée dans les loyers.
- « « Gagner une classe de DPE prédit la baisse de facture. » » → Un changement de convention peut modifier le classement à travaux constants.
- « « Chaque permis vaut un logement supplémentaire. » » → Les abandons, démolitions et déplacements depuis la commune voisine produisent des écarts.

## 2. Les 4 variantes actuelles
### `choc_offre_georgiste` — Choc d'offre libéral-géorgiste
- **Axe** : Marché concurrentiel, signal-prix foncier et centralisation régalienne des droits à bâtir
- **Vision** : La variante donne la priorité aux entrants mobiles et à l’offre privée autour des emplois. Elle déplace progressivement la fiscalité des constructions et mutations vers la te…
- **Mécanismes** : Densification de plein droit autour des gares ; Taxe sur la valeur foncière ; Sortie du plafonnement expérimental et aides personnelles ; Rénovation ciblée et transition ETS2 ; Écoles et réseaux des gares
- **Budget central (Md€/an)** : dép. `0.94` | rec. `0.8` | solde `-0.14` | type `mixte`
- **Arbitrages & perdants** : Gain potentiel pour les entrants et les propriétaires qui divisent. Les riverains et les… ; Risque de liquidité pour les propriétaires retraités, même avec report de la future taxe. ; Les locataires privés supportent la fin anticipée du plafonnement et la réduction d’APL a…
### `service_public_foncier` — Service public foncier et coopératif unifié
- **Axe** : Démarchandisation durable du sol neuf et gouvernance métropolitaine unifiée
- **Vision** : La terre urbaine étant rare, cette variante retire durablement une partie du foncier neuf du marché. Des offices louent le sol à des bailleurs sociaux et des coopératives. La…
- **Mécanismes** : Offices fonciers publics métropolitains ; Moitié abordable dans les grandes opérations publiques ; Fin de la RLS contre engagements de production ; Mandat de service public et coopératives ; Attribution et récupération de la rente
- **Budget central (Md€/an)** : dép. `3.982` | rec. `0.493` | solde `-3.489` | type `mixte`
- **Arbitrages & perdants** : Gagnants parmi les attributaires sociaux et les bailleurs bien capitalisés. Les ménages e… ; Les contribuables financent l’acquisition foncière, les redevables de l’IFI et certains v… ; Les promoteurs privés et les communes en carence perdent une part du contrôle des opérati…
### `subsidiarite_incitative` — Subsidiarité incitative et stabilité réglementaire
- **Axe** : Incitation contractuelle aux communes et stabilité pluriannuelle du bailleur privé
- **Vision** : La paralysie peut venir du calendrier des dépenses locales et de l’instabilité des aides. La commune garde le choix de construire. Le programme rémunère l’accueil additionnel…
- **Mécanismes** : Dotation Maires bâtisseurs ; Prolongation ciblée de Jeanbrun ; Programmation de MaPrimeRénov’ et mesure au compteur ; TVA des travaux de confort ; Intermédiation locative et fiabilisation du surloyer
- **Budget central (Md€/an)** : dép. `1.491` | rec. `0.8` | solde `-0.691` | type `mixte`
- **Arbitrages & perdants** : Gagnants parmi les communes volontaires, les bailleurs éligibles et les artisans de rénov… ; Les clients des travaux de confort et les artisans déclarés supportent la hausse de TVA e… ; Les communes qui refusent de construire conservent leur veto, au détriment des entrants.
### `sobriete_reallocation` — Sobriété foncière et réallocation du stock existant
- **Axe** : Régulation de la sous-utilisation du déjà-bâti sous contrainte ZAN 2050 stricte
- **Vision** : La priorité sous objectif de zéro artificialisation nette (ZAN) en 2050 est de réemployer le bâti situé là où existent des emplois et des services. Cette variante privilégie…
- **Mécanismes** : Loi de sobriété et réemploi des bureaux ; Réemploi et fiscalité des résidences secondaires ; Mobilité des résidences principales ; Surloyer progressif et droit au maintien ; Copropriétés très dégradées et Logement d’abord
- **Budget central (Md€/an)** : dép. `1.84` | rec. `0.365` | solde `-1.475` | type `mixte`
- **Arbitrages & perdants** : Gagnants parmi les seniors volontaires, acheteurs de résidences principales et habitants… ; Résidences familiales littorales visées par la fiscalité et constructeurs de maisons indi… ; Risque de désincitation au travail près du seuil de surloyer. Aucun nouveau surloyer pour…

## 3. Extraits critique (`notes/04_critique.md`)
Titres H2/H3 : 1. Variante A — `choc_offre_georgiste` ; 2. Variante B — `service_public_foncier` ; 3. Variante C — `subsidiarite_incitative` ; 4. Variante D — `sobriete_reallocation` ; 5. Proximité entre variantes et diagnostics de recouvrement ; 6. Affirmations et sources faibles à re-vérifier par le rédacteur ; 7. Garde-fous concrets recommandés (2 à 3 par variante) ; Sources complémentaires vérifiées en session Extraits financiers : *Audit sceptique (économie, droit constitutionnel/UE, exécution administrative) des notes `01` à `03` (`AGENTS.md`). Écritures en Md€ constants 2026/an à horiz…

## 4. Verdict jury V1
- **Moyenne** : `4.2/5` | **Verdict** : `SOLID`
- Défaut 1 : En B, compléter le § 5.3 et les perdants du manifeste par l’incidence de la suppression de la RLS. Sur 0,900 Md€ de réduction sup…
- Défaut 2 : Aux § 5.2, 5.4 et 6.1, documenter par bassin les secteurs de gare équipés, les communes volontaires et leur production antérieure…
- Défaut 3 : En D, préciser au § 5.5 le nouveau barème d’abattement des plus-values et sa montée en charge par durée de détention, compte tenu…

