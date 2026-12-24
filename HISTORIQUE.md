# Comment Vision France a été construit

Du 20 au 23 décembre 2026 (54 commits jusqu’à `a5777cc`), le projet est passé d’une charte d’exploration politique en 18 thèmes à un dispositif complet mêlant dossiers sectoriels, audits qualité, simulations budgétaires 2027–2032 et application React.

Cette chronologie complète la version rédigée par Codex en ajoutant l’amorçage initial (`def776c` à `49f0aaf`), la corrélation entre évolution du pipeline et qualité V1, et une analyse chiffrée de la **dérive financière** progressive. Toutes les données proviennent de l’historique Git, de `logs/progress.md`, de `schemas/manifest.schema.json`, de `synthese/` et des mesures déjà consignées dans ce fichier.

---

## 1. 20 décembre (23 h 29) · L’amorçage et l’intention initiale

- **Bootstrap (`def776c`, `f64f21d`)** : création de `AGENTS.md` (43 l.), de `themes/taxonomy.json` (18 thèmes, horizon 2027–2037, v1.0), de 18 `brief.md`, de `schemas/manifest.schema.json`, de `scripts/validate_manifests.py` et de **8 agents spécialisés** sous `.agents/agents/*.md` :
  - *Étape 1 (par thème)* : `etat-des-lieux`, `benchmark-voisins`, `architecte-variantes`, `avocat-du-diable`, `redacteur-schema`.
  - *Étape 2 (transversale)* : `auditeur-interdependances`, `economiste-macro`, `assembleur-programmes`.
- **Invariants précoces** : `schemas/manifest.schema.json` n’a **jamais été modifié** depuis `def776c`. Dès le jour 1, chaque variante exige 13 champs obligatoires, mêlant exploration politique (`vision_directrice`, `arbitrages_et_perdants`, `benchmarks_references`, `mecanismes_concrets`) et chiffrage (`impact_budgetaire_annuel_mdeur` en Md€ constants 2026, fonctionnement/investissement/transferts).
- **Posture de départ** : « zéro militantisme, zéro consensus mou », axes non limités au clivage droite/gauche, 2 à 4 variantes distinctes (les 18 dossiers en retiendront 4 chacun).

---

## 2. 21 décembre (10 h 39 → 23 h 26) · Production des 18 thèmes et pivots d’orchestration

La journée compte **28 commits** et quatre architectures de production successives :

| Plage horaire | Commits clés | Architecture / pivot | Thèmes produits |
|---|---|---|---|
| 10 h 39 – 10 h 57 | `9a07dbd`, `9011467`, `da78186`, `9c6d35c` | Pipeline initial sous agents personnalisés ; arrêt **quota** et reset des thèmes bloqués. | `05` Logement, `11` Addictions |
| 14 h 57 – 17 h 30 | `4e6b8cf`, `f12ee53`, `f3b792f`, `0dd3602`, `e6a6484` | Ajout de `codex_worker.py` + `config/codex_routing.json` ; routage **hybride Gemini/Codex**, timeouts, retry cap, *quality gate* séquentiel puis différentiel v2. | `02` Industrie (v1 puis v2), `01` Énergie, `03` Défense |
| 18 h 24 – 20 h 03 | `4450b74`, `06bdd81`, `7939dd6` | Pivot majeur `06bdd81` : transfert de **`D1`/`D1_fix` vers Codex** et arrêt du chargement Markdown dans l’orchestrateur Gemini (`agy`). | `07` Éducation, `08` Santé, `04` Transports, `06` Travail |
| 20 h 15 – 23 h 26 | `5eb2253` → `49f0aaf` | Régime de croisière **`D1 Codex + QG1 PASS`** (~20–26 min par thème). | `09`, `10`, `12`, `13`, `14`, `15`, `16`, `17`, `18` Europe |

- **Anomalie de suivi** : `logs/progress.md` est resté figé à **17/18** (`18-europe-politique-etrangere` en `TODO`), alors que `49f0aaf` l’a bien livré à 23 h 26 (15 051 mots en V1).
- **Exemple d’évolution de variante (`02-industrie-souverainete`, `comp-horizontale`)** : dans `fc45d43`, 8,10 Md€ de dépenses et 0 recette en 2031 (solde −8,10). Dans `0dd3602`, 6,10 Md€ de dépenses et 2,17 de recettes en 2032 après extinction du crédit temporaire de robotisation (solde −3,93). L’exercice de référence et le périmètre ont changé : lire l’écart comme une économie aurait été trompeur.
- **Corrélation rétrospective nette** : à l’audit V1, **8 thèmes sur 8** produits en régime `D1 Codex` (`09`, `10`, `12`–`17`) obtiennent `SOLID` dès la première passe (4,0 à 4,2/5), sans réécriture de fond ensuite (`+0,0 %` de mots). À l’inverse, **8 thèmes sur 9** produits avant `06bdd81` (`01`, `02`, `03`, `05`, `06`, `07`, `08`, `11` : 7 545 à 10 718 mots) sortent `A_RENFORCER` (3,0 à 3,8/5) — seule exception : `04-transports-mobilites` (9 590 mots, `D1_fix légal D2`, 4,0). Le thème `18` (15 051 mots en V1) est lui aussi sorti `A_RENFORCER` (3,6) puis porté à 20 300 mots.

---

## 3. 21 et 22 décembre · Synthèse, Streamlit V1 et premier audit

- **Première synthèse** : des matrices initiales ne permettaient aucune sélection et certains fichiers étaient inaccessibles aux agents. Les correctifs introduisent `synthese_constraints.py`, `dry_run_synthese.py` et la distinction *incompatibilité bloquante* vs *condition suspensive*. Quatre programmes distincts sont assemblés librement par l’agent sous ces contraintes (ce n’est donc pas un optimum global). Le run automatisé initial échoue avec 14 objections majeures (`B01`–`B14`) et 22 avertissements (`synthese/_run_summary.json`, `status: failed`, conservé comme historique).
- **Première application (`3290840`, 22 déc. 15 h 16)** : prototype **Streamlit** (`app/`, 4 onglets) adossé à un moteur décimal indépendant (`app/engine.py`). Ce découplage permettra sa réutilisation directe par le site web.
- **Profils Codex, audit V1 et bascule React (`f467d40`, `f6a3c7e`, `9442cee`, `82928c8`)** : 4 profils spécialisés dans `.codex/agents/*.toml` (`architecte-ux`, `dev-frontend`, `jury-editorial`, `qa-visuelle`). L’audit V1 (`82928c8`, référence archivée dans `synthese/instantane-audit/`) mesure 9 `SOLID` / 9 `A_RENFORCER` et 910 / 1 291 liens accessibles (70,5 %, **29 URL mortes**). Le site React 19 / Vite (`web/`) ajoute la vue **Cockpit & Qualité** et la recette Playwright.

---

## 4. 23 décembre · Passage à 18/18 `SOLID`, comptes 2027–2032 et docs

- **Rattrapage sectoriel (`b8f717d` → `4caaa7a`, 13 h 30)** : 3 vagues renforcent les 9 dossiers `A_RENFORCER` (+37 % à +95 % de mots pour les 8 thèmes pré-`D1 Codex`, `18` passe de 15 051 à 20 300 mots) ; 6 thèmes `SOLID` (`04`, `10`, `13`, `14`, `16`, `17`) reçoivent des corrections d’URL directes. Les **72 identifiants et les 18 choix des 4 programmes restent inchangés** (36 mécanismes réécrits, 25 montants ajustés, conditions : 100 → 105). Les chiffrages classés `[Estimation ordre de grandeur]` passent de 60 à 71.

| Solde sectoriel central à 5 ans (Md€ 2026/an) | V1 (`82928c8`) | V2 (`4caaa7a`+) |
|---|---:|---:|
| `capacites-essentielles` (P1) | −15,45 | −12,11 |
| `liberte-entree-transitions` (P2) | −3,61 | −5,48 |
| `bassins-emploi-services` (P3) | −8,57 | −9,52 |
| `sobriete-resilience-territoires` (P4) | −8,90 | −8,42 |

- **Financement annuel et comparaison (`363cbb6`, `7a1bfa9`, 15 h 23)** : l’enveloppe nationale « H » déduite d’une cible de dette (`synthese/instantane-audit/financement-4caaa7a.json`) est jugée insuffisamment étayée et remplacée par des barèmes explicites 2027–2032 (ex. en 2032 : +3,75 pt CSG / +2,5 pt TVA / −0,5 pt pensions pour P1 ; +2 / +4,5 / −0,8 pour P2), avec chocs OAT (+0,5 et +1 pt). Le comparateur web intègre courbes, assiettes et conditions critiques.
- **Documentation (`a5777cc`, 18 h 24)** : ajout de `HISTORIQUE.md`, `STATE.md`, `TECHNICAL.md`, refonte de `README.md`, mise à jour de `AGENTS.md` (§7) et `.codex/config.toml`.

---

## 5. Analyse : y a-t-il eu une dérive financière ?

**Oui, mais elle est localisée — et les chiffres le prouvent.** Le projet a bien glissé d’un *explorateur de choix de société* vers un *dossier de soutenabilité budgétaire pré-PLF*, non pas dans les dossiers thématiques eux-mêmes, mais dans la **synthèse** et l’**interface comparative** :

1. **Dans les 18 dossiers sectoriels : pas de dérive.** Entre la V1 (`3290840`) et aujourd’hui (`HEAD`), les dossiers passent de 220 401 à 272 809 mots (+24 %), mais le ratio lexical *termes financiers / termes exploratoires* reste quasi stable (**3,31 → 3,24**). Les 72 variantes et leurs axes structurants ont survécu intacts.
2. **Dans la synthèse (`synthese/`) : forte financiarisation.** Entre l’archive V1 (`instantane-audit/`) et la version actuelle :

| Artefact | V1 (`instantane-audit/`) | Actuel (`synthese/`) | Facteur |
|---|---:|---:|---:|
| `matrice-dependances.json` *(relations entre politiques)* | 108,9 Ko | 116,2 Ko | **×1,07** |
| `scenarios-globaux.md` | 199,7 Ko | 235,5 Ko | ×1,18 |
| `coherence-budgetaire.md` | 115,3 Ko | 231,7 Ko | **×2,01** |
| `modele-macro.json` | 72,8 Ko | 342,5 Ko | **×4,70** |
| `scenarios-globaux.json` | 142,7 Ko | 811,4 Ko | **×5,69** |
| `registre-financement.md` + `ventilation-programmes.json` | 0 Ko | 285,9 Ko | *nouveaux* |

   Le ratio lexical *financier / exploratoire* dans les `.md` de synthèse a **doublé** : **4,64 → 9,64** (41 943 → 112 600 mots ; la part des mots exploratoires — *variante, vision, arbitrage, gagnant, perdant, société, benchmark…* — chute de **0,54 % à 0,23 %**).
3. **Dans le code et la charge cognitive.** `scripts/` consacre **1 347 lignes** au calcul macro/budget (`simulate_macro_trajectories.py`, `passage_budgetaire.py`, `macro_tables.py`, `synthese_constraints.py`). Dans `web/src/`, le bloc comparatif/macro (`Compare.tsx`, `MacroComparison.tsx`, `macro.ts`, `macro.css`, `compare.css`) pèse **1 118 lignes**, soit autant que tout le reste de l’exploration (`Cockpit.tsx`, `Reader.tsx`, `Configurator.tsx`, `Graph.tsx`, `graph.css` = **1 114 lignes**). Dans `web/public/data/comparison.json` (1,14 Mo), `programs` (578 Ko) et `coherence` (230 Ko) dominent.
4. **Pourquoi ce glissement s’est-il produit ?** La graine existait dès `def776c` (`impact_budgetaire_annuel_mdeur` obligatoire dans le schéma). Puis deux mécanismes d’amplification se sont cumulés : (a) l’audit du jury (`credibilite_chiffrage`, 1 axe sur 5) et les 14 objections initiales (`B01`–`B14`) ont concentré l’effort sur ce qui est *réfutable arithmétiquement* (plafonds, avances de 11,13 M€, barèmes CSG/TVA, taux OAT) plutôt que sur l’*imagination programmatique* ou la faisabilité politique ; (b) viser le verdict `SOLID` a poussé à verrouiller les équations plutôt qu’à enrichir la lecture citoyenne des visions et des valeurs.
5. **Risque associé** : donner une illusion de précision comptable (sur 71 estimations d’ordre de grandeur) et noyer les grands choix de société sous des hypothèses fiscales techniques (`SEC 2010`, décaissements par cohorte, spread OAT).

---

## 6. Où les tokens ont été consommés (relevés Codex)

Volumes cumulés observés dans `~/.codex/sessions` (66 journaux, 3 fils principaux et 63 sous-agents avant la révision documentaire ; en millions, arrondis indépendamment — **ne suffit pas à calculer la facture**). Les usages Gemini et `logs/codex/state.json` (59,56 M le 21 déc., 7,05 M le 22 déc., partiels et possiblement chevauchants) restent hors tableau.

| Phase | Entrées en cache | Autres entrées | Sorties | Total |
|---|---:|---:|---:|---:|
| Préparation de la synthèse | 13,01 | 0,45 | 0,07 | 13,53 |
| Streamlit | 5,01 | 0,10 | 0,04 | 5,14 |
| Audit initial et site React | 60,35 | 1,91 | 0,22 | 62,47 |
| Contrôle réseau et révisions sectorielles | 264,85 | 4,76 | 0,77 | 270,38 |
| Financement et comparaison | 82,02 | 1,47 | 0,29 | 83,78 |
| **Total observé** | **425,24** | **8,68** | **1,38** | **435,30** |

*Point notable : les 9 agents de réécriture sectorielle ont consommé **139,68 M** de tokens contre **14,60 M** pour les 18 premiers jurés. Et le volet « Financement et comparaison » représente **19,2 %** (83,78 M) du total observé.*

---

## 7. Ce qu’il aurait fallu faire différemment

1. **Verrouiller le bon pipeline plus tôt (temps & tokens)** : le régime `D1 Codex` (`06bdd81`) a produit **8/8 `SOLID` du premier coup** sur les thèmes `09`–`17` (~20–26 min/thème), évitant les 139,68 M de tokens de réécriture subis par les thèmes écrits avant. Tester ce pipeline sur 1 thème pilote avant d’en lancer 8 aurait divisé les reprises.
2. **Tester un cas miniature de bout en bout avant les 18 dossiers** : valider une mesure temporaire, une recette partagée, une vraie contradiction bloquante et une année de référence unique (2031 vs 2032) dès `02-industrie-souverainete`.
3. **Séparer deux couches étanches contre la dérive financière** : garder une *Couche 1* centrée sur l’exploration (visions, mécanismes, gagnants/perdants, benchmarks, arbitrages de valeurs, ordres de grandeur lisibles) et placer la *Couche 2* (trajectoires annuelles 2027–2032, barèmes CSG/TVA, chocs OAT) dans une vue « Stress-test budgétaire » optionnelle.
4. **Cibler les réécritures et séparer la note du but** : ne transmettre aux rédacteurs que les objections et extraits concernés plutôt que tout le dossier, et confier un échantillon de calculs à un relecteur externe sans objectif explicite `SOLID`.
5. **Tenir les compteurs de statut à jour** : mettre à jour `logs/progress.md` (bloqué à 17/18) et archiver `synthese/_run_summary.json` (`status: failed`) dès le basculement vers la version consolidée.

**[À COMPLÉTER]** Quels critères normatifs ou politiques ont guidé le choix des quatre familles de programmes (`capacites-essentielles`, `liberte-entree-transitions`, `bassins-emploi-services`, `sobriete-resilience-territoires`) parmi toutes les combinaisons compatibles ? Les archives ne documentent pas l’arbitrage entre alternatives écartées.

## Phase -1 · Clôture technique du 24 décembre 2026
- Le recalibrage `cf5a30a` couvre 4 programmes de 18 thèmes et 109 conditions. Les 94 tests et la compilation des données web passent.
- L’audit `cab9e28` réindexe avec `--reuse-http` 1 519 URL actives du relevé de 1 600 URL de la vague 4, sans nouvelle mesure HTTP.
- Le jury maintient la synthèse provisoire (`synthese/jury/synthese.json`, SHA-256 vérifiés, `A_RENFORCER`). Les ventilations, calendriers et financements restent à préciser.
- Les 5 profils sont validés (`fd101d3`). La Phase 0 V2 reste à démarrer.

## Phase 0 V2 · Clôture technique du 24 décembre 2026
- Le jalon `ecf0706` figure dans le bundle local. La branche reste sur `897c05f`, sans commit dans le dépôt ni envoi distant.
- La spécification V2 fixe la navigation 4+1, trois profondeurs et huit arbitrages. Le schéma JSON Schema 2020-12 couvre les 18 thèmes.
- Les 28 tests de contrat passent pour 10 acteurs, dont DLF à évaluer. Le minimum des 40 contrastes mesurés est de 5,53:1.
- La collecte politique et le développement React restent en attente. Le démarrage de la Phase 1 dépend de la validation explicite du cadrage.
