# Protocole préenregistré d’impartialité et de qualification V3 (R4)

> **Version** : `v3-protocole-r4-1.3` · **Date de préenregistrement** : 25 décembre 2026 · **Source machine** : [politique/protocole_v3.json](protocole_v3.json) · **Référence gelée** : [synthese/v3/baseline_ref.json](../synthese/v3/baseline_ref.json).

Ce document fige **avant toute qualification V3-0** les règles opérationnelles permettant à un tiers indépendant de déterminer sans ambiguïté quelles observations évaluer, quels désaccords arbitrer et si une porte est `PASS` ou `FAIL`.

## 1. Arbitrage préalable sur les réserves historiques (`01`, `12`, `synthese`)
- **Décision humaine consignée** : `consolider_avant_v3_0`.
- Pendant **Phase V3-−1**, les 72 variantes historiques restent strictement intactes.
- Avant l’ouverture de **Phase V3-0**, une passe dédiée consolide `01-energie-climat`, `12-fiscalite-finances-publiques` et `synthese/jury/synthese.json`.

## 2. Taxonomie de qualification séparée (hors `manifest.json`) & gestion exacte de F3
Pour qualifier les propositions partisanes sans modifier l’ontologie des manifestes, la taxonomie d’instruments distingue explicitement **`investissement_public`** et **`monopole_public`** (aux côtés de `fiscalite`, `reglementation`, `organisation_etat`, `incitation_marche`, `diplomatie_ue`, `transfert_social`, `inconnu`).

Seuls **quatre motifs falsifiables** sont admis :
- **F1 (`reoriente_inter_themes_pct`)** : réorientation vers un `theme_cible` officiel avec **`proprietaire_comptable` unique par `mesure_index`** (interdiction stricte de double comptage inter-thèmes ou multi-propriétaires).
- **F2 (`indetermine_pct`)** : champ manquant exact + citation du passage source ; accroît `indetermine_pct` sans jamais augmenter `hors_spectre_etabli_pct`.
- **F3-L / F3-P (`hors_denominateur_4_masses`)** : contradiction logique/comptable démontrée par calcul reproductible ou impossibilité physique sourcée. **Toute mesure classée F3 est exclue du dénominateur des 4 masses** (journalisée dans `exclusions_f3`, sans contaminer $HS_{\text{établi}}$ ni $U_{\text{indéterminé}}$). Les 4 masses totalisent `100` sur les mesures évaluables restantes $N_{\text{évaluable}} = N - |F3|$ (ou `0` dans le cas limite où 100 % des mesures sont F3). **Sont strictement exclus de F3** : l’incertitude empirique, l’absence de financement précisé et l’obstacle juridique (traité par R5).
- Tout lexique subjectif (`pensée floue`, `pensée magique`, `sans colonne vertébrale`, `irréaliste`, etc.) est interdit.

## 3. Partition déterministe anti-contamination & regroupement des quasi-doublons
- **Unité partitionnée** : fiche (`acteur_id × theme_id`) regroupée en **composante connexe atomique** (Union-Find) dès que deux fiches d’un même thème partagent au moins une mesure quasi-doublon.
- **Calculabilité pré-V3-0 (zéro dépendance aux futures qualifications ni lemmatiseur externe)** : implémentation de référence dans [scripts/partition_r4.py](../scripts/partition_r4.py) directement sur `mesures_phares[].intitule` des 180 fiches migrées R2 (normalisation NFKD ASCII minuscules, liste figée `stopwords_fr` dans `protocole_v3.json`, tokens alphanumériques $\ge 3$ caractères et ancres numériques) : $0{,}70\,\text{Jaccard}(\text{tokens}) + 0{,}30\,\text{Jaccard}(\text{ancres}) \ge 0{,}80$ (ou $\text{Jaccard}(\text{tokens}) \ge 0{,}80$ sans ancre numérique, ou égalité normalisée).
- **Algorithme unique d’affectation (graine `visions-france-v3-r4-seed-20261225`)** : (1) affectation prioritaire des clusters contenant `nouvelle-energie/02`, `lr/06` ou `rn/06` à `cas_temoins` ; (2) tri unique des clusters restants par strate `(pole_navigation, mode_v2, millesime)` selon `(SHA-256("{seed}|{cluster_key}"), cluster_key)` ; (3) priorité stricte à l’atomicité : tourniquet lexicographique sur les strates allouant le premier cluster vérifiant $\text{size} \le \text{reste\_cible}$ à `validation_externe_gelee` (cible `45` fiches / 25 %), puis `cas_temoins` (cible `27` fiches / 15 %), le reliquat rejoignant `decouverte` (`108` fiches / 60 %). Artefact gelé et signé SHA-256 : `politique/v3/partition_gelee_v3.json`.
  - **Règle de déclassement** : `validation_externe_gelee` n’est jamais communiquée à `benchmark-voisins` ni `architecte-variantes`. Toute retouche guidée par un échec déclasse immédiatement les cas touchés en diagnostic et exige une nouvelle validation indépendante, sans ouvrir de droit automatique à créer une nouvelle variante.

## 4. Échantillonnage stratifié, codage & seuils de comparaison fragile
- **Strates** : `millesime_source`, `acteur_id`, `pole_navigation`, `mode_v2`.
- **Sous-fractions par mesure** : `1/4`, `1/2`, `3/4`, `1` appliquées à l’unité de base $1 / N_{\text{évaluable}}$, arrondies par la méthode du plus fort reste (Hamilton) sur les 4 masses.
- **Seuils préenregistrés de « comparaison fragile »** (affichés dans la Boussole et le Panorama avec le motif exact, la valeur observée et le seuil) : $< 6$ thèmes comparables au global, $< 2$ thèmes comparables sur un pôle, indétermination moyenne $> 30\,\%$ — calculée symétriquement par $\max(\bar{U}_A, \bar{U}_B)$ sur les thèmes comparables de la Boussole et sur les positions comparables du Panorama — ou $< 10$ paires comparables dans le Panorama.

## 5. Double évaluation symétrique inter-familles *a priori* dès V3-0 & seuils `PASS`/`FAIL`
- **Aveuglement symétrique strict** : **Codex (`gpt-6.3-astra / high`)** et **Gemini (`Gemini Neon / high`)** reçoivent tous deux un paquet strictement anonymisé (aucune identité partisane, aucun score de l’autre famille).
- **Périmètre obligatoire** : **100 % des exclusions F3**, **100 % des candidatures Niveau 2**, **100 % des strates rares ($n < 10$, ex. `2024_legislatives`)** et **strate aléatoire $\ge 20\,\%$** (graine `visions-france-v3-r4-double-eval-20261225`) dès V3-0.
- **Variables évaluées & critères `PASS`** : sur l’étiquette par mesure (`{couvert, HS_etabli, F1, F2, F3-L, F3-P}`) et `transfert_budgetaire.statut`, accord brut $\ge 85\,\%$ et $\kappa$ de Cohen $\ge 0{,}75$ ; MAE L1/2 sur les 4 masses $\le 10$ pts ; biais moyen signé par strate ($n \ge 10$) $\le 8$ pts ; **0 désaccord non arbitré sur F3 ou R1**.
- **Protocole d’arbitrage** : tout désaccord F3/R1/Niveau 2 est tranché par une passe d’arbitrage aveugle (tiers indépendant + validation humaine finale ; aucun évaluateur initial n’arbitre son propre désaccord). Tout manquement déclenche `FAIL`.

## 6. Séparation Plan Pilote V3-1 vs Plan Global V3-2
- **Plan Pilote V3-1** (`synthese/v3/plan-pilote-v3-1.json`) : 3 pôles (`18`, `01`, `06`), approuvé en sortie de V3-0 ; arbitrage humain obligatoire avant V3-2.
- **Plan Global V3-2** (`synthese/v3/plan-extension-v3.json`) : 15 thèmes restants par vagues verticales $\le 3$ thèmes, sous plafond strict corpus : **0 à 9 ajouts max**, au plus **7 thèmes Niveau 2**, au plus **2 thèmes à 6 variantes**, **$\ge 11$ thèmes conservés à 4 variantes** (total max `81` variantes).
