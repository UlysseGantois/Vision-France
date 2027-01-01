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

## Phase 1 V2 · Validation technique du 24 décembre 2026
- Jalon bundle cumulatif `ad4ce9a`, dépôt Git réel en lecture seule et HEAD local `9f49df3` inchangé.
- Accueil 4+1, trois profondeurs, huit arbitrages, glossaire, quatre unités, 18 thèmes/72 options et quatre scénarios. « Solde ajusté partiel » clarifié. Formule de proximité du § 6 validée telle quelle pour la Phase 3.
- npm test 16, build, pytest 28, QA clavier, clair/sombre et deux formats + largeur divisée par deux, zéro erreur ou débordement.
- Relectures natives indépendantes du calcul et simulation novice sur textes seuls, aucune mesure humaine chronométrée. Synthèse provisoire, contrôles de paiement P2 indisponibles, validation utilisateur attendue avant pilote 2A, aucune collecte lancée.

## Phase 2A · Pilote politique · 24 décembre 2026
- Jalon bundle cumulatif `64bb330`, pilote RN/LFI/DLF sur les thèmes 01, 06 et 12, sans repli sur 2022.
- 9 fiches, 33 mesures et 72 variantes exportées. Validateur politique et 48 tests PASS. Huit URL de fiches répondent HTTP 200, zéro bloquée ou morte.
- Écart de fidélité corrigé en une passe (DLF, plan 110 €/MWh et livret 100). Recouvrement RN/DLF de 3 % sur 2 thèmes comparables, énergie exclue car RN entièrement hors spectre, 2 mesures distinctives sur 11 au critère prudent.
- Maintien de DLF proposé avec statut `a_evaluer`. Contre-audit Gemini Neon, décision utilisateur sur DLF et feu vert 2B attendus.

## Phase 2B · Vague 1 · 24 décembre 2026
- Jalon bundle cumulatif `8fdc9ef`. Dix acteurs obligatoires, 21 nouvelles fiches et 70 mesures, sans repli sur 2022.
- Avec le pilote, 30 fiches des 10 acteurs sur 01/06/12. La vague comprend 15 fiches de millésime 2027 et 6 `votes_declaratif`.
- Validateur politique avec contrôle HTTP PASS après passe ciblée sur LR énergie M3 non chiffrée. 47 URL HTTP 200, aucune bloquée ou morte, pytest politique + contrats 53 PASS.
- Contre-audit Gemini pilote 2A PASS communiqué par l’utilisateur, maintien de DLF acté. Registre `a_evaluer` conservé selon le contrat. Prochaine étape, contre-audit comparé Gemini Neon sur 3 thèmes × 10 acteurs.

## Phase 2B · Vague 2 · 24 décembre 2026
- Jalon bundle cumulatif `4125664`. 75 mesures sur 30 nouvelles fiches pour 02/04/05, dont 21 fiches du cycle 2027, 8 `votes_declaratif` et 1 `2024_legislatives`, sans repli sur 2022 ni `non_documente`.
- Avec 30 anciennes fiches intactes, cumul de 60 fiches pour 10 acteurs. Validateur `--wave2 --check-http` PASS, poids inchangés, 79 URL HTTP 200, aucune bloquée ou morte, pytest politique + contrats 61 PASS.
- Contre-audit Gemini Neon Vague 1 PASS communiqué par l’utilisateur. Prochaine étape, contre-audit comparé de neutralité sur la Vague 2 avant Vague 3.

## Phase 2B · Vague 3 · 24 décembre 2026
- Jalon bundle `9f1a1b8`. 30 nouvelles fiches sur 07/08/11, 93 mesures, 24 millésimes 2027, 5 `votes_declaratif` et 1 `2024_legislatives`, sans `non_documente` ni repli 2022.
- 60 anciennes fiches intactes, cumul de 90 fiches et 10 acteurs. Audit indépendant et passe ciblée (Horizons santé, dates de révision Renaissance, angle LR éducation), poids inchangés.
- `validate_politique.py --wave3 --check-http` PASS, 114 URL HTTP 200, zéro 403 ou morte, pytest politique + contrats 69 PASS. Deux liens de contexte RN de l’inventaire seuls sous défi 307 hors validateur, PDF source accessible.
- Contre-audit comparé Gemini Neon Vague 3 attendu avant la Vague 4. Aucun autre thème lancé.

## Phase 2B · Vague 4 · 25 décembre 2026
- Jalon bundle `00d4d03` (commit dans dépôt temporaire de bundle, `.git` réel protégé). 30 nouvelles fiches sur 03/09/10, 92 mesures, 25 millésimes 2027, 3 `votes_declaratif` et 2 `2024_legislatives`, sans `non_documente` ni repli 2022.
- 90 anciennes fiches intactes, cumul de 120 fiches et 10 acteurs. Audit indépendant et passe ciblée, pondérations rectifiées (RN justice, LFI défense, DLF sécurité).
- `validate_politique.py --wave4 --check-http` PASS, 140 URL HTTP 200, zéro 403 ou morte, pytest politique + contrats 78 PASS.
- Contre-audit comparé Gemini Neon Vague 3 PASS communiqué par l’utilisateur. Vague 4 en attente du contre-audit comparé avant Vague 5. Aucun autre thème lancé.

## Phase 2B · Vague 5 · 25 décembre 2026
- Jalon bundle `271ae55` (commit dans dépôt temporaire de bundle, `.git` réel protégé). 30 nouvelles fiches sur 13/14/15, 94 mesures, 24 millésimes 2027 et 6 `votes_declaratif`, sans `non_documente` ni repli 2022.
- 120 anciennes fiches intactes, cumul de 150 fiches et 10 acteurs. Audit indépendant et passe ciblée, pondérations rectifiées (LFI culture, cotisation des diffuseurs hors spectre).
- `validate_politique.py --wave5 --check-http` PASS, 177 URL HTTP 200, zéro 403 ou morte, pytest politique + contrats 86 PASS.
- Contre-audit comparé Gemini Neon Vague 4 PASS communiqué par l’utilisateur. Attente du contre-audit comparé Gemini Neon Vague 5 avant Vague 6. Aucun autre thème lancé.

## Phase 2B · Clôture (180/180) · 25 décembre 2026
- Le jalon `b06d1af` du dépôt temporaire de bundle (`.git` local protégé) couvre 30 nouvelles fiches thèmes 16/17/18, 94 mesures, 25 millésimes 2027, 3 `2024_legislatives` et 2 `votes_declaratif` de 2026.
- Une seule passe de corrections de fidélité et symétrie a été faite, dont les quotas de travail du thème 17 pour Renaissance et Horizons. Les 150 anciennes fiches sont intactes. Le cumul atteint 551 mesures pour 10 acteurs × 18 thèmes, sans `non_documente` ni repli 2022. DLF est retenu et la décision est maintenue.
- `validate_politique.py --full --check-http` passe avec 207 URL HTTP 200 et zéro 403 ou morte. `pytest -q` passe avec 189 tests. Le contre-audit Gemini Neon de la Vague 5 est PASS, communiqué par l’utilisateur.
- La Phase 2B est close. Le brief Phase 3 « Intégration UI Politique, Panorama & Mixage » attend le contre-audit final Gemini Neon et le feu vert utilisateur. Aucune Phase 3 n’est lancée.

## Phase 2B · Passe corrective finale · 25 décembre 2026
- Jalon bundle `573efd5` (`.git` local protégé). Le contre-audit inter-familles Gemini Carbon/Helium a conduit à 8 corrections bloquantes et 4 retouches de présentation sur 16 fiches. Les 164 autres restent inchangées.
- Sept pondérations ajustées sur les thèmes 02/06/08/11. Inventaires des vagues 1 à 3 synchronisés. Aucun changement d’URL ni nouvelle collecte.
- `validate_politique.py --full` PASS (10 acteurs, 180 fiches, 207 URL distinctes, sans contrôle HTTP). `pytest -q` 189 PASS.
- Brief Phase 3 V2 Intégration UI Politique, Panorama 18×10 & Mixage prêt. Implémentation non lancée, en attente du feu vert utilisateur.
## Phase 3 V2 · Clôture · 25 décembre 2026
- Livraison locale dans `web/Vision-France-V2-Phase-3.bundle`, dépôt Git protégé.
- `--full` PASS : 10 acteurs, 180 fiches, 207 URL distinctes sans HTTP ; contrats + politique 95 PASS, `npm run data`, 29 tests, build et QA 20 captures PASS.
- Interface validée à 1 440×900 et 390×844, clair/sombre, clavier/focus ; reflow automatisé et zoom Edge 200 % contrôlé séparément, PASS.
- Panorama 18×10, face-à-face, ACP, mixage et Boussole sans renormalisation ; 138 faux prérequis supprimés. DLF drogues 17/83 et seuils 50/51 vérifiés. V2 close ; aucune V3 lancée.

## Clôture V2 complète (`b02167b`) · 25 décembre 2026
- Commit `b02167b` sur `feat/v2-recadrage-ux-politique` (35 fichiers) : livraison complète de la Phase 3 V2, suppression des 10 fichiers `*.bundle` temporaires et synchronisation chirurgicale de `STATE.md`, `README.md`, `TECHNICAL.md` et `ROADMAP.md`.
- Batterie finale post-commit 100 % PASS : `validate_politique.py --full` (10 acteurs, 180 fiches, 207 URL), `pytest -q` (189 tests), `npm run data`, `tsc --noEmit`, `vite build` et `node --test` (29 tests).
- V2 archivée, prête pour test humain et fusion sur `main`. Cadrage V3 préparé dans `ROADMAP.md` (extension du spectre analytique sur le hors-spectre mesuré à 85,2 % moyen, actualisation 2027 et ergonomie carte 2D) ; aucune implémentation V3 démarrée.


## Fusion V2 sur `main`, renommage Visions France (`9ce62c3`) & Ouverture Phase V3-−1 · 25 décembre 2026
- Fusion fast-forward de la V2 sur `main`, renommage du projet en « Visions France », ajout de `web/wrangler.jsonc` (`visions-france` Workers Static Assets) et ouverture de `feat/v3-extension-spectre` (`9ce62c3`).
- Double contre-audit indépendant Codex (`gpt-6.3-astra / high`) sur `ROADMAP.md` concluant `A_RENFORCER` (GO conditionnel sur V3-0, NO-GO avant résolution de 7 objections bloquantes R1–R7).
- Ouverture de la **Phase V3-−1 · Pré-requis bloquants (R1–R7) & Gel de référence** dans `ROADMAP.md` et `CURRENT_PHASE_DEV.md` : abolition de l'interpolation linéaire par `poids_pct` (R1), migration atomique des 180 fiches (R2), conservation à 4 masses (R3), protocole d'impartialité préenregistré (R4), porte juridique multi-niveaux + 3 scénarios (R5), registre `D001`–`D113`/`D114+` inter-vagues (R6) et spécification ACP corrigée + build fail-fast (R7).
- Aucune implémentation V3 ni nouvelle variante engagée avant levée complète de R1–R7 et GO humain.


## Phase V3-−1 · Pré-requis bloquants (R1–R7) & Gel de référence · 25 décembre 2026
- Gel déterministe `synthese/v3/baseline_ref.json` depuis `cf07fdf` (`16 SOLID / 2 A_RENFORCER`, `113` dépendances `D001`–`D113`, `180` fiches / `551` mesures, arbitrage humain `consolider_avant_v3_0` consigné) ; synchronisation de `STATE.md`, `README.md`, `ROADMAP.md`, `AGENTS.md`, `web/DESIGN_SPEC.md` et `config/codex_routing.json`.
- Contrats et infrastructures R1–R7 implémentés et prouvés par tests contradictoires : abolition de l'interpolation linéaire + `transfert_budgetaire` fail-closed Python/TS avec référentiel des mécanismes (R1), migration atomique R2 des `180` fiches (`0` écart sémantique vs `HEAD`, archive V2 séparée), 4 masses + F1/F3 (R3), protocole préenregistré `politique/protocole_v3.json` v1.3 + `scripts/partition_r4.py` (`45/27/108` invariant aux permutations sur les `180` fiches) et fragilité symétrique (R4), porte juridique 12 niveaux / 3 scénarios `scripts/porte_juridique.py` (R5), registre `D001`–`D113`/`D114+` append-only + 4 empreintes + faisabilité 4 états (R6), ACP `np.split` / mode acteurs seuls / parité TS `1e-9` et build Cloudflare fail-fast vérifié transitivement contre `uv.lock` (R7).
- Batterie complète 9/9 PASS (`18/18` manifestes, `180` fiches / `207` URL, `check_synthese`, `passage_budgetaire`, `simulate_macro_trajectories`, `225` `pytest`, `30/30` tests web, build Vite & `build-cloudflare.sh`) ; `0` fichier modifié sous `themes/`.
- Double contre-audit indépendant inter-familles **`SOLID`** (Codex `gpt-6.3-astra / high` `quality_gate` 7/7 CONFORME + Gemini isolé 7/7 PASS). Arrêt propre en attente du GO humain pour la consolidation `01`/`12`/`synthese` avant V3-0.

## Consolidation avant V3-0 · 25 décembre 2026
- Depuis `8df777d`, 40 ventilations et 72 profils modifiés, 7 neutralisations. Manifestes et protocole R4 inchangés. Les thèmes `01` et `12` obtiennent chacun 4/5, soit 18/18 `SOLID` et 4,07/5 en moyenne.
- Après une première revue `A_RENFORCER`, le [jury](synthese/jury/synthese.json) et le [contre-audit](synthese/v3/contre-audit-consolidation.json) concluent à `SOLID` en sessions GPT isolées, sans Gemini ni revue inter-familles. Les arbitrages et replis de 2029–2037 restent conditionnels. Seul P1 stabilise la dette en 2037 après une décision supplémentaire. La soutenabilité robuste reste à démontrer.
- Validations locales réussies (18 manifestes, 180 fiches, synthèse, passage budgétaire, simulation, agrégat, 241 tests Python, 30 tests web, Vite et `build:cf`). Contrôle HTTP du 24 décembre réutilisé. Livraison locale dans `Visions-France-consolidation-V3.bundle` à la racine (`.git` protégé, aucun push). [V3-0](synthese/v3/PROMPT_V3-0.md) non ouverte, en attente du feu vert humain pour un nouveau fil.

## V3-0 · Pilote exploratoire · 25 décembre 2026
- GO humain reçu pour V3-0. Gel `6166421` (108/27/45), tirage `f3fab63`, 18 fiches et 60 mesures en découverte sur `18`/`01`/`06`. Validation externe scellée.
- [Deux lectures GPT isolées](synthese/v3/pilote/rapport.md) concordent sur 57/60 étiquettes (κ = 0,911) et 18/18 décisions R1 (κ = 1). MAE demi-L1 de 7,22 points, aucun cas F3. Le tiers a revu tous les cas en aveugle. Arbitrages humains en attente.
- **Porte R4 BLOQUÉE** — Gemini Neon indisponible, aucun accord officiel. [Plan provisoire](synthese/v3/plan-pilote-v3-1.json) de niveaux 2/1/0 sans approbation, aucun ajout ni GO V3-1. Bundle cumulatif `Visions-France-V3-0.bundle`.

## V3-0 · Reprise avec agy · 25 décembre 2026
- **[R4 FAIL](synthese/v3/pilote/decision.json)** après double lecture Codex et Gemini Neon High. Accord de 80 %, κ de 0,624, MAE de 19,83 points et un désaccord R1. Sonnet reste exploratoire. Les six réponses sont scellées, les tiers aveugles ont relu tout le pilote. Arbitrage humain et révision du guide avant réévaluation intégrale. Aucun GO V3-1. Bundle cumulatif `Visions-France-V3-0-contre-audit.bundle`, précédent conservé.


### 25 décembre 2026 · V3-0.2 · R4 FAIL

Gel `cffc18b` du dépôt temporaire, depuis `8df777d`. Barème humain prospectif documenté dans Méthode, avec 75 % de proximité si seul le moyen change et aucun transfert budgétaire automatique. [Double lecture](synthese/v3/pilote/reprise02/accord.json) des 18 fiches et 60 mesures par Codex et Gemini Neon, puis relecture en aveugle des 18 fiches par les tiers. Accord sur 53/60 étiquettes (κ de 0,811) et 17/18 statuts R1, zéro F3. La MAE de 15,17 points et le désaccord R1 bloquent R4. Le [rapport](synthese/v3/pilote/reprise02/rapport.md) soumet R1 énergie (`P8f1945a6f8`) et deux désaccords N2 (`P7a510b2295`, `Pd4405f2b56`) à arbitrage humain avant reprise. Europe, barrages et prix à l’étude sans décision de niveau. V3-1 et validation externe restent fermées.

### 26 décembre 2026 · V3-0.3 · NO-GO V3-1

Jalon isolé `09116b4` après `016d226`, base principale protégée `8df777d`. [Préparation et scellés](synthese/v3/pilote/reprise03/rapport.md) dans `Visions-France-V3-0-3.bundle`. 394 tests Python dont 57 ciblés, 30 tests web et deux builds réussis. Le R4 officiel V3-0.2 reste FAIL avec 53/60 étiquettes (κ = 0,811), MAE de 15,17 points, un désaccord R1 et deux désaccords Niveau 2. Avis historiques sans signature, aucune nouvelle campagne, validation externe fermée.


### 26 décembre 2026 · V3-0 · revue humaine

Base protégée `8df777d`, bundle précédent vérifié `8aadb2b` descendant de `016d226`. 110 et 152 écarts de champs recensés, deux R1 provisoirement validés par le porteur et règle de distance aux quatre historiques pour les candidatures. 407 tests Python, 30 tests web, deux builds et validateurs réussis. Revue inachevée, réserves et convention de départage en attente. Aucun changement de scellé ni campagne, R4 officiel V3-0.2 inchangé, validation externe fermée et NO-GO V3-1. Bundle prévu `Visions-France-V3-0-revue.bundle`.

### 26 décembre 2026 · V3-0 · Campagne 03

La validation humaine clôt le traitement des 262 écarts antérieurs. [Campagne unique](synthese/v3/pilote/campagne03/rapport.md) sur le gel formel `c676fd1f`, six lots scellés sans refus de quota et 120 traces de calcul vérifiées. Onze revues non résolues, aucune comparaison. R4 officiel V3-0.2 toujours en échec, validation externe fermée et NO-GO V3-1. Livraison locale dans `Visions-France-V3-0-campagne03.bundle`.

### 26 décembre 2026 · V3-0.4 · Préparation

[Préparation](synthese/v3/pilote/preparation04/rapport.md) vérifiée au jalon `3f8e359`, après `6c91f1c`. Onze réserves maintenues sur douze examens. Le jury et le contre-audit technique acceptent le gel préparatoire seul. Les 474 tests Python, 30 tests web, deux builds et six validateurs passent. [Deux décisions](synthese/v3/pilote/preparation04/arbitrage.md) restent au porteur. Aucune campagne lancée, R4 V3-0.2 en échec, validation externe fermée et NO-GO V3-1. Livraison dans `Visions-France-V3-0-preparation04.bundle`.

### 27 décembre 2026 · V3-0 · Campagne 04 · NO-GO V3-1

Jalon `0c72504` après gel formel `8cd1f50`. Six lectures indépendantes, 116 occurrences sur 120 recevables en forme, 16 réserves sur 55 examens, 17 occurrences distinctes bloquantes. Double avis favorable sur l’axe initial de 8 des 11 objections historiques. Aucun accord calculé, R4 V3-0.2 en échec, validation externe fermée. Les 507 tests Python dont 33 ciblés, 30 tests web et deux builds passent. [Rapport](synthese/v3/pilote/lecture04/rapport.md) et bundle `Visions-France-V3-0-lecture04.bundle`.

### 28 décembre 2026 · V3-0 · Campagne 05 · NO-GO V3-1

Après reprise de `f788ced`, gel `bc80060` et six scellés `b57cfb5`. Les 18 fiches et 60 mesures ont été relues, avec 13 précisions ajoutées dans 11 fiches. Les 120 réponses passent la forme. Les 240 examens laissent 69 occurrences sous réserve sur 52 mesures, dont 21 erreurs corroborées. Cinq des seize objections sont levées sur leur axe. Deux des 17 occurrences restent sans objection. Une collision de nom avec .04 est bloquante malgré un contexte neuf. Aucun calcul R4 ni relance. La dernière référence .02 reste en échec, MAE 15,17 points. Les 45 fiches externes restent fermées. Six validateurs, 550 tests Python, 30 tests web et deux builds réussis. Gemini a déclaré 301 127 jetons. [Rapport](synthese/v3/pilote/lecture05/rapport.md) et [contre-audit](synthese/v3/pilote/lecture05/contre-audit.md). Bundle `Visions-France-V3-0-lecture05.bundle`.

### 28 décembre 2026 · V3-0.6 · Diagnostic interne · NO-GO V3-1

À partir de `3ad34a4`, le [diagnostic rétrospectif](synthese/v3/pilote/diagnostic06/rapport.md) compare les 18 fiches et 60 mesures des thèmes 01, 06 et 18. Sur 17 fiches communes, la MAE évolue de 15,29 à 10,53, puis 9,71 et 11,76 points. L’[avenant](synthese/v3/pilote/diagnostic06/avenant.md) distingue instruction éditoriale et usage public. [Trois questions](synthese/v3/pilote/diagnostic06/tri.json) restent au porteur. R4 .02 en échec, suspensions .03 à .05 maintenues. Six contrôles locaux, 573 tests Python, 30 tests web et deux builds réussis. Aucune nouvelle notation, aucune publication, validation externe fermée. Bundle `Visions-France-V3-0-diagnostic06.bundle`.

### 28 décembre 2026 · V3-0.7 · Expérience interne · NO-GO V3-1

Depuis `a51d66d`, douze lectures Codex et Gemini sur 27 mesures donnent un accord strict et douze rapprochements avec inférences. [Aide rédactionnelle ciblée proposée](synthese/v3/pilote/experience07/rapport.md), quatre choix humains ouverts. Second contrôle de fond par Claude puis Gemini après troncature et quota. 585 tests Python, 30 tests web, validateurs et deux builds réussis. R4 .02 en échec, suspensions .03 à .05 préservées, validation externe fermée. Bundle `Visions-France-V3-0-experience07.bundle`.

### 28 décembre 2026 · Clôture méthodologique de V3-0.1 à .07

Depuis `bd9cd35`, [décisions A/A/B/A et découplage](synthese/v3/CLOTURE_V3-0.md). Option B qualitative et proportions descriptives. R4 .02 en échec, .03 à .05 suspendues, 45 fiches externes fermées. Le [diagnostic .08](synthese/v3/PROMPT_V3-0-8.md) doit examiner les 18 thèmes et les choix P1–P4 avec Neon. Aucun GO V3-1 ni publication. Bundle `Visions-France-V3-0-cloture.bundle`.

### 28 décembre 2026 · V3-0.8 · Diagnostic transversal · NO-GO V3-1

Depuis `f2048c6`, le [diagnostic](synthese/v3/pilote/diagnostic08/rapport.md) couvre 18 thèmes, 108 paires, 72 retraits et 72 choix de scénario. Six lots et six contre-épreuves Neon High, deux lectures transversales retenues. Europe contestée, minimum de pension ouvert, barrages à instruire comme instrument. [Sept arbitrages](synthese/v3/pilote/diagnostic08/arbitrages.json) en attente. Aucun score nouveau ni ajout décidé. R4 .02 en échec, .03 à .05 suspendues et 45 fiches externes fermées. 609 tests Python, 30 tests web, validateurs et deux builds réussis. Bundle `Visions-France-V3-0-diagnostic08.bundle`.

### 28 décembre 2026 · Préparation V3-1 · Plan approuvé

Reprise de `93b4420` sur base `8df777d`. Livraison dans le bundle `Visions-France-V3-1-preparation.bundle`.
V3-0 close et plan [V3-1](synthese/v3/PLAN_V3-1.md) approuvé. Six décisions de méthode. La question de la dernière chance est reformulée sans préférence imposée.
Europe puis retraites et énergie. Profil `evaluateur-aveugle` et Neon sur contexte commun. Aucun changement de catalogue ni ouverture des 45 fiches externes.
V3-1a reste non lancée, en attente d’une instruction distincte en nouvelle session.

### 28 décembre 2026 · V3-1a · Livraison pilote Europe

Depuis `0d7b04e`, bundle `Visions-France-V3-1a.bundle`. 6 cartes, 15 paires, 11 témoins et 8 lectures scellées. Jury SOLID en lecture, A_RENFORCER en activation.
18 manifestes, 30 tests web, builds locaux et clavier 320/390/1440 réussis. R4 .02 inchangé, fiches externes fermées. Pas de publication ni V3-1b. Nouvelle décision humaine requise.

### 28 décembre 2026 · Clôture V3-1a

Le porteur valide [les deux arbitrages](synthese/v3/ARBITRAGES_V3-1a.md). Le guide compare à égalité les trois conduites après refus. La lecture par questions indépendantes montre le sacrifice, conserve l’accès aux visions et sépare compatibilité et simulation par ensembles complets.
Le [mandat V3-1b](synthese/v3/PROMPT_V3-1b.md) ouvre l’examen symétrique de toutes les variantes. Trois à six variantes, guide ou recomposition sont envisageables. Le catalogue et P1–P4 restent gelés jusqu’à arbitrage après livraison. GO en attente. Aucun lancement, publication ni test externe. Bundle `Visions-France-V3-1a-cloture.bundle`.

### 28 décembre 2026 · Remise pilote V3-1b

Bundle cumulatif `Visions-France-V3-1b.bundle`, sur la clôture V3-1a `d11c7da`. Thèmes 06 puis 01 instruits hors catalogue. 8 avis CLI Codex/Neon, 6 cartes et 15 paires par lecture, 72 choix inchangés.
629 tests Python, 30 tests web et deux builds réussis. Quatre visions proposées par thème. Deux arbitrages 06 ouverts.
Remise pour arbitrage. Aucun changement de catalogue, activation ni passage en V3-2.

### 29 décembre 2026 · Jalon de méthode V3-1c

V3-1b livrée dans `ad1fc7a`. Deux arbitrages du thème 06 restent ouverts.
Nouvelle méthode et mandat de test préparés hors catalogue pour 06, avec contrôle 01. Test en attente.
Relecture V1 légère recommandée après essai. Aucun arbitrage de fond ni GO V3-2.
Bundle `Visions-France-V3-methode.bundle`.

### 29 décembre 2026 · Jalon V3-1c validé

Jalon bundle `6344367`, après `5dd38b0`. Thèmes 06 puis 01, étape 0. 12 avis scellés Codex et Neon High, 21 cartes par thème, 18 manifestes.
35 tests ciblés, tsc et Vite hors site validés. Restent à décider la place du plancher de pension, le traitement du reclassement infructueux, la portée de la maîtrise des barrages et la relecture des 16 autres thèmes.
Aucun changement de catalogue ni V3-2. Bundle cumulatif `Visions-France-V3-1c.bundle`.

### 29 décembre 2026 · Préparation V3-0C

Après la livraison V3-1c (`3d0aecc`), le porteur approuve [les mises en situation](synthese/v3/PROMPT_V3-0C.md). Compléter 06 et 01 puis enchaîner les seize autres thèmes si aucun blocage, en commençant par 04, 08 et 16. Deux cas visés par thème et un troisième seulement sur justification. Campagne à lancer. Point humain avant V3-2. Bundle `Visions-France-V3-0C-preparation.bundle`.

### 29 décembre 2026 · Pilotes et vague 1 V3-0C

Jalon bundle 4005511 (commit temporaire vérifié). Pilotes 06/01 et 04/08/16 contrôlés. Les 5 thèmes couvrent 20 visions, 30 questions et 26 lectures. Le contre-audit est favorable.
Rapprochements publics encore en vérification. La vague 2 commence. Aucun arbitrage ni changement de catalogue. V3-2 reste en attente.

### 29 décembre 2026 · Vague 2 V3-0C

Jalon bundle 474f700 (commit temporaire vérifié). Thèmes 02/03/14, 17 questions nouvelles et 20 avis, dont deux complémentaires sur le socle de secours en défense.
Le bilan atteint 8 thèmes, 32 visions, 47 questions, 46 avis vérifiés et sept rapprochements partiels sur textes publics. Aucune décision. Vague 3 en cours.

### 29 décembre 2026 · Vague 3 V3-0C

Jalon bundle 417904f (commit cumulatif intermédiaire vérifié). Thèmes 05/13/15, 15 questions et 18 avis nouveaux.
Le bilan atteint 11 thèmes, 44 visions, 62 questions et 64 avis contrôlés. Aucun arbitrage ni changement de catalogue. La vague 4 commence.

### 29 décembre 2026 · Vague 4 V3-0C

Jalon bundle 8cbbc09 (commit cumulatif intermédiaire vérifié). Thèmes 07/09/10, 13 questions et 18 avis nouveaux.
Le bilan atteint 14 thèmes, 56 visions, 75 questions et 82 avis contrôlés. Aucun arbitrage ni changement de catalogue. La vague 5 commence.

### 29 décembre 2026 · Vague 5 V3-0C

Jalon bundle 265f5c9 (commit cumulatif intermédiaire vérifié). Thèmes 11/12/17, 17 questions et 18 avis nouveaux.
Le bilan atteint 17 thèmes, 68 visions, 92 questions et 100 avis contrôlés. Aucun arbitrage ni changement de catalogue. La vague 6 commence.

### 29 décembre 2026 · Vague 6 et clôture V3-0C

Jalon bundle e1abc43 (commit cumulatif intermédiaire vérifié). Europe, 6 questions et 6 avis nouveaux.
Le bilan atteint 18 thèmes, 72 visions, 36 situations, 98 questions, 106 avis contrôlés et 23 rapprochements partiels. Aucun motif suffisant de rouvrir 1a. Arrêt pour arbitrage humain avant V3-2.

### 29 décembre 2026 · Relais après V3-0C

Retour du porteur sur les huit premiers thèmes et accord de principe pour une cinquième vision du 06. Le [mandat V3-2](synthese/v3/PROMPT_V3-2.md) distingue les choix politiques, les règles existantes et la prévention des pénuries. La nouvelle session commencera par la passe éditoriale 2a. Aucune activation. Bundle `Visions-France-V3-2-preparation.bundle`.

### 29 décembre 2026 · Consolidation V3-2a

La [lecture citoyenne](synthese/v3/consolidation2a/README.md) conserve les 36 situations, avec 62 questions en seconde lecture et les 392 statuts inchangés. Contrôles locaux réussis. Le [cahier du 06](synthese/v3/consolidation2a/cahier-06.md) prépare la cinquième vision approuvée dans son principe. Quatre décisions restent ouvertes. Arrêt avant V3-2b. Livraison `63d9f83` dans `Visions-France-V3-2a.bundle`.

### 29 décembre 2026 · Clôture de l’étude V3-2b

L’[étude hors catalogue](synthese/v3/conception2b/README.md) reconnaît une priorité d’autonomie. Le jury rend un avis `A_RENFORCER` et recommande provisoirement un instrument transversal. Le financement et la nécessité d’une cinquième option exclusive restent à établir. Le [bilan](synthese/v3/conception2b/bilan.md) consigne les quatre avis scellés, les contrôles et l’arrêt pour arbitrage humain. Jalon `3e42e8b` après `50e753b`, livraison cumulative `Visions-France-V3-2b.bundle` sur `e8c09ff`. Aucune activation ni ouverture de V3-2c.

### 29 décembre 2026 · Dernière passe V3-2b.2

Le [bilan du 06](synthese/v3/consolidation2b2/README.md) clôt V3-2b. Le jury est favorable au test de lecture sous réserve de précisions, intégrées aux deux textes. Financement et faisabilité restent ouverts.
Les rejeux, les 108 soldes de test, les 18 manifestes, 48 tests Python ciblés, deux tests web, TypeScript et Vite ont été vérifiés. Les 72 variantes et 72 choix de P1–P4 sont intacts.
Jalon `bb547d3` sur `a28071d` dans `Visions-France-V3-2b.2.bundle`. Arrêt pour arbitrage humain avant V3-2c, sans test humain ni activation.

### 29 décembre 2026 · Prototype technique V3-2c

Les 244 pages libres donnent accès à 36 cas, 98 questions, 392 lectures, 10 principes, 18 thèmes, 72 visions, 4 scénarios et 127 pièces. Parité de l’entretien isolé vérifiée. Rejeux 0C à 2b.2, 18 manifestes, 164 tests Python ciblés, deux tests web, TypeScript, build temporaire, Playwright et QA validés.
Prototype `f347f48` sur `df91432`, bilan `84a626c`, depuis `6716d6f`, bundle cumulatif `Visions-France-V3-2c.bundle`. Quatre arbitrages ouverts et 45 fiches fermées. Deux lectures avec une personne connaissant les textes. Aucune première découverte. [Bilan](synthese/v3/prototype2c/bilan.md) pour arbitrage. Arrêt avant V3-2d, phase non close.

### 29 décembre 2026 · Préparation des essais V3-2c

Jalon `9522071` après `bf94935`, dans la livraison cumulative `Visions-France-V3-2c-essais.bundle`.
Fiche A4 prête. Accès local à `/projet` et à `/` vérifié. Contrôle du prototype réussi.
Aucune nouvelle séance ni note, premier essai conservé à part. [Bilan d’étape](synthese/v3/prototype2c/bilan-essais.md). Arrêt pour arbitrage avant V3-2d.


### 30 décembre 2026 · Relecture citoyenne V3-2c

Livraison locale `112943b` dans `Visions-France-V3-2c-relecture-citoyenne.bundle`, sur la base `6716d6f`.
Après le retour du porteur, la fiche du 06 présente le principe avant les exemples et explicite les unités et les renoncements. Le profil `relecteur-citoyen` est disponible.
Aucune nouvelle première découverte ni navigation humaine observée. Phase V3-2c ouverte, aucun GO V3-2d ni activation.

### 30 décembre 2026 · Soumission de la préparation V3-2d

Jalon `dc3f513` après `7c17ba6`, témoin `112943b`, base `6716d6f`, livraison cumulative `Visions-France-V3-2d-preparation.bundle`.
Les scellés et les rejeux 2b.2 et 2c sont conformes. Les contrôles couvrent 18 thèmes, 72 variantes, 72 choix et ajustements, 72 échéanciers et 109 conditions.
Validation des 18 manifestes, 47 tests Python ciblés, deux tests web, TypeScript et Vite en temporaire.
Le choix du 06 et quatre arbitrages restent ouverts. V3-2c ouverte, première découverte non vérifiée. Aucune activation, 45 fiches fermées. Arrêt pour arbitrage humain.

### 30 décembre 2026 · Arbitrage du périmètre V3-2d

Après la remise `04b71a0`, le porteur [retient A pour V3-2](synthese/v3/ARBITRAGES_V3-2d.md). Le complément personnel reste visible hors calcul, les 72 variantes simulables sont conservées et B et C seront réexaminées avant V3-4. Reclassement à documenter, guide des barrages, continuité et entraide transversales sont actés pour V3 sauf élément nouveau. Rejeux 2b.2, 2c et 2d conformes. Essais humains encore ouverts, sans activation ni lancement de V3-3.

### 30 décembre 2026 · Pilote de lisibilité V3-2c

[Douze variantes et six questions](synthese/v3/essais2c/lisibilite.md) au jalon `babc572` après `725235d`, dans `Visions-France-V3-2c-lisibilite.bundle` sur `62ea595`.
Le contrôle en aveugle avec repli Codex a repéré les deux altérations. Deux propositions fidèles, une en réserve, aucune appliquée.
Vérificateurs 2b.2, 2c et 2d et 18 manifestes conformes. Arrêt pour arbitrage sans généralisation, essais humains ouverts.

### 31 décembre 2026 · Fin de série proposée V3-2

[Bilan et passation](synthese/v3/BILAN_V3-2.md) au jalon `7663308` après `4dad55e`, dans `Visions-France-V3-2c-bilan-final.bundle` sur `62ea595`.
Dernier retour intégré à la fiche locale du 06. Vingt témoins intacts, Playwright à trois largeurs, vérificateurs 2b.2, 2c et 2d et 18 manifestes conformes.
Clôture exploratoire à décider, compréhension autonome à vérifier. Option A et 72 variantes inchangées. V3-3 préparée sans lancement ni publication. Reprise des scénarios prévue en fin de V3.

### 31 décembre 2026 · Clôture exploratoire de V3-2 et lancement de V3-3

Le porteur a validé la clôture exploratoire et autorisé le [premier lot du 06](synthese/v3/lot06/README.md). Six lignes examinées, dont le cas de Camille. Contrôles de synthèse et 45 tests ciblés réussis. Vérification humaine et arbitrage attendus avant généralisation. Option A maintenue, aucune activation. Livraison cumulative `Visions-France-V3-3-lot06.bundle` après `8872de7` sur `62ea595`.

### 31 décembre 2026 · Pilote V3-3 sur les thèmes 06, 01 et 18

Après validation des orientations, [trois pages soumises à arbitrage](synthese/v3/vague3/README.md) sur 23 couples ouverts. Deux lectures Neon High, 18 manifestes et 45 tests ciblés conformes. 72 variantes, P1–P4 et option A inchangés. Les 45 fiches restent fermées. Attributions à vérifier, compréhension non observée. Arrêt avant extension et audit macro global, aucune publication. Livraison cumulative `Visions-France-V3-3-pilote-06-01-18.bundle` après `09e20e4` sur `62ea595`.

### 31 décembre 2026 · V3-3 · Vagues A et B

Base `de332ec`. B1 et l’audit interne remis pour arbitrage ; deux lectures Neon par chantier, 15 pièces, 18 passages, 23 usages, 41 décisions prévues.
67 tests ciblés A (36 rejoués dans B), 18 manifestes, 72 variantes et choix P1–P4 inchangés, 113 dépendances, 109 conditions dont 28 critiques an 1.
A1–A7 et calendriers 11/13 ouverts ; aucun flux modifié. Option A, B/C ouverts, 45 fiches fermées. Phase non close ; aucune extension, publication ni V3-4.

### 31 décembre 2026 · V3-3 post-calibration et arrêt pour arbitrage

Base ac5ca41. A1/A2 corrigés ; 72 échéanciers examinés, 65 comparables, besoin inférieur dans 41 cas, 7 points isolés ; A3–A7 à arbitrer.
B1 v2 : 14 cartes, calibration sur 4 cas, 5 attributions confirmées, deux attentes ; socle à arbitrer, compréhension citoyenne non testée.
Rejeu isolé, 38 + 55 + 45 tests, 18 manifestes et synthèse conformes ; 72 variantes et P1–P4 inchangés. Option A, B/C ouverts, 45 fiches fermées ; arrêt sur arbitrage, pas d’extension, V3-4 ni mise en production.

### 1er janvier 2027 · V3-3 · B1 avant relecture
Jalon bundle 7383948 vérifié. CLI avec reprise, 70 tests B1, 38 contrats, 45 scénarios, 18 manifestes, synthèse et 279 renvois réussis. 72 variantes et P1–P4 intacts.
Dix cartes en attente humaine, cinq textes reçus, quatre 403 et une maintenance. Une contradiction Neon High. Socle 06-03-1 adopté avec historique, lien suspendu et réserve I-748 maintenue.
V3-3 ouverte, arrêt avant la séance et la décision sur la clôture limitée aux quatre thèmes. Quatorze thèmes reportés, 45 fiches fermées, A hors simulation, B/C non départagé. Pas de V3-4 ni publication.
