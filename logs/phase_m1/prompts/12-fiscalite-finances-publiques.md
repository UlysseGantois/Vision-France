Tu es un auditeur indépendant de la Phase -1 du projet **Vision France 2027** (mission de recadrage éditorial et de rééquilibrage vision / finances).

## Posture obligatoire
- **Zéro militantisme, zéro consensus mou.** Ne cherche pas un juste milieu confortable.
- **Raisonnement par principes premiers** (incitations, physique/énergie, démographie, droit, capacités administratives, choix de société).
- **Règle d'or Phase -1** : le but de Vision France n'est PAS de faire des plans de finances, mais d'**explorer des visions contrastées du futur de la France** et la façon dont elles s'articulent ou s'excluent. Les finances publiques sont **un indicateur précieux parmi d'autres** (arithmétiquement vérifiable et modulable par la fiscalité/les recettes), **jamais le filtre censeur des idées**.
- **On ne supprime rien** du travail financier existant : tu dois lister ce qui est précieux et doit être préservé.

## Ta mission sur le thème `12-fiscalite-finances-publiques`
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

Réponds **exclusivement** en JSON valide respectant strictement le schéma fourni (avec `"theme_id": "12-fiscalite-finances-publiques"`).

---

# Paquet d'audit Phase -1 · 12-fiscalite-finances-publiques — Fiscalité et finances publiques
- **Pôle** : Economie, transition et souverainete
- **Périmètre taxonomie** : Structure des prélèvements (IR, TVA, IS, capital, successions, impôts locaux), niches fiscales, revue et maîtrise des dépenses publiques, trajectoire dette et déficit, conformité aux règles européennes.
- **Brief** : # Brief — 12-fiscalite-finances-publiques | ## Périmètre exact | Prélèvements obligatoires (IR, TVA, IS, capital, successions, impôts locaux), niches fiscales et sociales, maîtrise et qualité de la dépense publique, trajectoire dette/déficit et règles budgétaires européennes. Sont exclus les paramètres des cotisations retraites/chômage (`06-travail-retraites`) et les budgets s…

## 1. Diagnostic & indicateurs
**Constat synthétique** : La France combine un niveau élevé de mutualisation des risques sociaux, une fiscalité diversifiée, une redistribution efficace des revenus et un déficit public structurel persistant. La hausse de la dette réduit progressivement les marges budgétaires disponibles, tandis que les besoins d'entretien du patrimoine public et les difficultés…

**Chiffres clés** :
- Déficit public consolidé : 152,5 Md€ courants, soit 5,1 % du PIB (2025)
- Dépenses publiques consolidées : 1 714,1 Md€ courants dans la notification de mars 2026 (2025)
- Dette publique brute de Maastricht : 3 631,2 Md€, soit 119,6 % du PIB (2026-T3)
- Prélèvements obligatoires au sens de l'Insee : 43,6 % du PIB (2025)
- Charge annuelle des intérêts des administrations publiques : 64,7 Md€ courants (2025)
- Taux moyen pondéré des émissions de dette de l'État à moyen et long terme : 3,14 %, contre 2,91 % en 2024 (2025)
- Coefficient de Gini des niveaux de vie avant et après redistribution monét… : 0,378 avant redistribution et 0,302 après redistribution (2024)
- Confiance déclarée dans la bonne utilisation des fonds publics par l'État : 22 %, contre 33 % en 2023 (2025)
- Dépenses fiscales recensées : 474 dispositifs représentant un coût conventionnel de 105,6 Md€ courants (2025)
- Impôts de production : 96 Md€ courants, soit 3,3 % du PIB et 4,4 % de la valeur ajoutée des entreprises sur… (2024)
- Patrimoine non financier des administrations publiques : 2 945 Md€ courants (2025)
- Formation brute de capital fixe des administrations publiques : 132,2 Md€ courants, dont 70,7 Md€ réalisés par les administrations locales (2025)
- Patrimoine net des ménages : 148 100 € à la médiane, 750 400 € au neuvième décile et 2 728 900 € au 99e centile (2024)
- Recettes de TVA recouvrées par la DGFiP, toutes affectations : 211,7 Md€ courants (2025)
- Droits de mutation à titre gratuit recouvrés : 21,2 Md€ courants (2025)
- Patrimoine immobilier net imposable à l'IFI : 493 Md€ déclarés par environ 193 600 foyers, pour 2,3 Md€ d'impôt établi (2025)
- Part des dépenses courantes de santé directement supportée par les ménages : 9,7 %, soit 34,1 Md€ courants (2025)

**Idées reçues débunkées** :
- « Le niveau des dépenses publiques garantit automatiquement l'accessibilité des services publics. » → Les dépenses financent des prestations monétaires, des services en nature et des équipements collectifs.
- « La suppression des niches fiscales suffirait à équilibrer le budget. » → Le coût conventionnel des dépenses fiscales atteint 105,6 Md€ en 2025, contre un déficit public de 152,5 Md€.
- « La lutte contre la fraude fiscale fournit immédiatement des recettes certaines pour financer de nouvelles pol… » → Les estimations du manque à gagner de TVA vont de 6 à 10 Md€ selon la DGFiP et de 20 à 25 Md€ dans l'étude Insee d…
- « Une baisse de fiscalité des entreprises se transforme automatiquement en investissement productif. » → L'évaluation française des réformes de la fiscalité du capital identifie des réactions rapides de distribution de…
- « Les taux réduits de TVA constituent systématiquement une compensation efficace pour les ménages modestes. » → La baisse française de TVA dans la restauration en 2009 a bénéficié majoritairement aux propriétaires des établiss…
- « Un investissement public économiquement utile rembourse nécessairement son financement. » → Un investissement peut améliorer durablement la production ou la continuité d'un service tout en générant peu de r…
- « Le montant agrégé des impôts patrimoniaux suffit à mesurer la justice fiscale. » → L'OCDE recense environ 99,1 Md€ d'impôts français sur la propriété en 2024.

## 2. Les 4 variantes actuelles
### `consolidation-structurelle-depense` — Consolidation structurelle de la dépense
- **Axe** : Réduction des engagements publics présents pour préserver les capacités futures de financement
- **Vision** : Donner la priorité à la soutenabilité budgétaire en réduisant explicitement certaines interventions publiques. L'effort porte sur les achats, les missions administratives, le…
- **Mécanismes** : Plafond triennal de dépenses et réserve conjoncturelle ; Revue des missions et extinction des interventions ; Modernisation des achats et du suivi patrimonial ; Contrôle des substitutions fiscales ; Coordination des trajectoires nationales et européennes
- **Budget central (Md€/an)** : dép. `-35` | rec. `0` | solde `+35` | type `mixte`
- **Arbitrages & perdants** : Gagnants principaux : les contribuables futurs, les générations exposées au financement d… ; Perdants principaux : les bénéficiaires des conventions et prestations réduites, les agen… ; Les territoires disposant de peu de services de substitution peuvent subir une augmentati…
### `bascule-production-consommation` — Bascule fiscale de la production vers la consommation
- **Axe** : Allègement des coûts fixes des établissements financé par une fiscalité accrue de la consommation f…
- **Vision** : Réduire les prélèvements pesant sur les établissements indépendamment de leurs bénéfices en déplaçant une partie de la contribution collective vers la consommation finale. Le…
- **Mécanismes** : Hausse du taux normal de TVA et allègement des impôts de product… ; Compensation ciblée des ménages ; Garantie de financement des collectivités ; Adaptation des systèmes fiscaux et sociaux ; Sécurisation européenne de la réforme
- **Budget central (Md€/an)** : dép. `12.2` | rec. `12.448` | solde `+0.248` | type `mixte`
- **Arbitrages & perdants** : Gagnants principaux : les établissements effectivement redevables d'impôts assis sur leur… ; Perdants principaux : les consommateurs fortement exposés aux produits reclassés, certain… ; Les propriétaires de locaux professionnels peuvent capter une partie des allègements fisc…
### `investissement-public-regle-or` — Investissement public et règle d'or temporaire
- **Axe** : Endettement productif temporaire associé à une programmation d'actifs et à un financement explicite…
- **Vision** : Accepter un endettement temporaire pour transmettre des infrastructures utilisables et accroître durablement les capacités de production. Les projets sont sélectionnés selon…
- **Mécanismes** : Programmation quinquennale d'investissements publics ; Enveloppe temporaire d'emprunt productif ; Responsabilisation des maîtres d'ouvrage ; Contribution fiscale de sortie ; Articulation avec la trajectoire budgétaire européenne
- **Budget central (Md€/an)** : dép. `29.54` | rec. `0` | solde `-29.54` | type `mixte`
- **Arbitrages & perdants** : Gagnants principaux : les usagers des infrastructures rénovées, les collectivités bénéfic… ; Les entreprises de travaux et leurs salariés bénéficient d'une demande additionnelle, sou… ; Perdants principaux : les contribuables futurs chargés du remboursement et des intérêts,…
### `justice-fiscale-capital-transmissions` — Justice fiscale du capital et des transmissions
- **Axe** : Redressement budgétaire par élargissement ciblé des bases contributives et rapprochement de l'impôt…
- **Vision** : Consolider les finances publiques en augmentant la contribution des sociétés bénéficiaires et des personnes disposant de revenus réalisés, de patrimoines nets ou de transmiss…
- **Mécanismes** : Compléments d'imposition des sociétés, revenus personnels et pat… ; Révision ciblée des dépenses fiscales et sociales ; Fiscalité prospective des transmissions cumulées ; Registre fiscal sécurisé et procédures de valorisation ; Coordination fiscale européenne
- **Budget central (Md€/an)** : dép. `0` | rec. `20` | solde `+20` | type `mixte`
- **Arbitrages & perdants** : Gagnants principaux : les contribuables disposant de peu de patrimoine hérité, dont la po… ; Perdants principaux : les grands héritiers, les foyers détenteurs de patrimoines nets éle… ; Les bénéficiaires actuels du crédit d'impôt recherche, de l'emploi à domicile, du pacte D…

## 3. Extraits critique (`notes/04_critique.md`)
Titres H2/H3 : 1. Verdict général ; 2. Contrôle du socle commun ; 2.1. Les fonctions collectives et les contributions doivent rester en première lecture ; 2.2. Préservation des séries macro-budgétaires et correction des millésimes ; 2.3. Les quatre comptabilités à réconcilier ; 2.4. La contrainte européenne doit être calculée chaque année ; 3. V1 — Consolidation structurelle de la dépense ; 3.1. Effets pervers et sacrifices réels ; 3.2. Audit du chiffrage ; 3.3. Biais de transposition Extraits financiers : # Audit contradictoire — Fiscalité et finances publiques // **Thème** `12-fiscalite-fin…

## 4. Verdict jury V1
- **Moyenne** : `4.0/5` | **Verdict** : `SOLID`
- Défaut 1 : Aux § 5.2 et 5.4, établir un inventaire commun des conventions par bénéficiaire, échéance, obligation résiduelle et montant exter…
- Défaut 2 : Au § 5.3 et dans l’hypothèse budgétaire du manifeste, simuler le décalage d’un an de la CFE. Si la TVA supplémentaire passe de 1,…
- Défaut 3 : Au § 5.5, simuler conjointement les droits ordinaires et la contribution par bénéficiaire. Ventiler les pertes dues au plafond, a…

