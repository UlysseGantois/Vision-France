# Visions France V3 · Roadmap, Pré-requis R1–R7 & Architecture Multi-Agents

> **Statut** : feuille de route V3 cadrée après double contre-audit indépendant Codex (`gpt-6.3-astra / high`) — **Phase V3-−1 (R1–R7) ouverte en pré-requis bloquant** avant tout lancement V3-0 / V3-1.  
> **Branche V3** : `feat/v3-extension-spectre` (déploiement cible sur `main` : Cloudflare Workers Static Assets `visions-france` via `web/wrangler.jsonc`).  
> **Référence factuelle sur la branche active** *(à authentifier automatiquement en tâche 1 de V3-−1 ; voir [synthese/rapport-audit.md](synthese/rapport-audit.md) et [synthese/rapport-interdependances.md](synthese/rapport-interdependances.md))* : **18 dossiers** (**16 `SOLID`**, **2 `A_RENFORCER`** : `01-energie-climat` et `12-fiscalite-finances-publiques`), **72 variantes**, **4 scénarios `P1`–`P4`** (dette centrale 2032 : `135,02 / 133,81 / 133,59 / 133,66 %` du PIB ; revue macro `synthese/jury/synthese.json` en `A_RENFORCER` ; synthèse `provisoire`), **113 dépendances bloquantes (`D001`–`D113`)**, **109 conditions suspensives activées** (dont 28 critiques en an 1), **1 519 URL** dans l'audit global (`72,4 %` 2xx/3xx), et couche `politique/` (**10 acteurs × 18 thèmes = 180 fiches**, **551 mesures** dont 478 non chiffrées et 73 chiffrées par le parti).

---

## 0. Boussole philosophique de la V3 : indépendance des visions, parcimonie et probité budgétaire

Visions France **n'est pas un comparateur ou un catalogue de programmes électoraux**. Par construction ([AGENTS.md](AGENTS.md) § 1), le corpus repose sur des **visions politico-philosophiques cohérentes** déduites par principes premiers (incitations économiques, démographie, physique/énergie, capacités administratives, droit). Les programmes des partis viennent ensuite se projeter dans cet espace — **jamais l'inverse**.

**Principe d'indépendance substantielle** : toute variante Visions France doit conserver sa pleine justification intellectuelle si l'ensemble des programmes partisans disparaît du corpus. Les fiches politiques servent uniquement à détecter des arbitrages absents et à éprouver le pouvoir discriminant des visions. **Le taux de couverture ne commande ni l'ouverture, ni la conservation, ni la suppression d'une variante.**

Quatre garde-fous non négociables gouvernent la V3 :
1. **Parcimonie stricte (`0` à `9` ajouts max, aucun quota minimal)** : la majorité stricte des 18 thèmes conserve exactement **4 variantes** (Niveaux 0 et 1 réunis). Le **plafond strict** est fixé à **9 nouvelles variantes** sur l'ensemble du corpus (au plus 7 thèmes de Niveau 2, dont au maximum 2 thèmes passant à 6 variantes ; total maximal `81` variantes ; l'ajout nul est explicitement admis).
2. **Séparation définitive entre poids doctrinaux et flux budgétaires (`R1`)** : un poids de rattachement (`poids_pct`) mesure une fraction de propositions rattachées, **jamais** une fraction de dépenses ou de recettes publiques. Toute interpolation financière linéaire fondée sur `poids_pct` est interdite par défaut.
3. **Conservation explicite des masses d'incertitude (`R3`) et filtres falsifiables symétriques (`R4`)** : l'absence de preuve documentaire augmente l'indétermination déclarée — jamais le hors-spectre doctrinal ni une incompatibilité implicite.
4. **Distinction entre trois verdicts indépendants** : la *validation éditoriale* d'une variante (`SOLID`), l'*intégrité technique de sa simulation* (non-régression `P1`–`P4`) et la *soutenabilité macroéconomique* du programme consolidé (déficits 2032 entre 6,53 % et 7,70 % PIB, dette non stabilisée, 109 conditions suspensives) ne doivent jamais être confondues.

---

## 1. Phase V3-−1 · Pré-requis bloquants (R1–R7) & Gel de référence *(NO-GO V3 tant que non levés)*

Avant toute qualification politique ou ouverture de variante V3, **sept pré-requis bloquants (`R1`–`R7`)** issus du contre-audit indépendant `gpt-6.3-astra / high` doivent être intégralement spécifiés, implémentés, testés et audités dans une **Phase V3-−1 dédiée** :

| ID | Pré-requis bloquant à résoudre en Phase V3-−1 | Critère de levée vérifiable (« Test de levée ») |
|---|---|---|
| **R1** *(Critique)* | **Abolir l'interpolation financière par `poids_pct` & instaurer `transfert_budgetaire`** : séparer définitivement `ponderation_variantes` (poids doctrinaux) des flux budgétaires. Interdire par défaut toute multiplication d'agrégats par `poids_pct`. N'autoriser la reprise intégrale d'une variante (`wholeSelection()`, restauration, export) que si 100 % des flux (dépenses + financements + périmètre + calibrage) sont démontrés transférables ; interdire toute reprise partielle sans flux identifiés, chiffrés séparément et réconciliés avec le manifeste (sinon budget `null`, jamais `0`). | Ajouter une proposition doctrinale sans incidence financière à une fiche ne modifie aucun montant transférable. **`nouvelle-energie/02`, `lr/06` et `rn/06`** passent en contrôles négatifs (`budget = null` / non importé). |
| **R2** *(Critique)* | **Migration structurelle atomique des 180 fiches politiques** : migrer d'un seul bloc les 180 fiches vers le nouveau contrat V3 sans attendre la requalification sémantique (fiches non réévaluées en `statut: "indeterminee"`, `chiffrage_interpole: null`, archive historique V2 séparée, suppression intentionnelle des anciens montants non prouvés documentée comme correction méthodologique, invalidation/migration des sauvegardes locales). | Les 180 fiches passent simultanément `validate_politique.py --full`, `political.ts` et un build production **sans repli silencieux** (`{"unavailable": true}` supprimé en production). |
| **R3** *(Majeur)* | **Conservation explicite à 4 masses** : remplacer $\sum_k w_k + HS = 100$ par $\sum_k w_k + HS_{\text{établi}} + U_{\text{indéterminé}} + T_{\text{réorienté}} = 100$ (avec gestion explicite de F3 et règle anti-double-comptage inter-thèmes pour F1), afin que F2 (mécanisme indéterminable) n'influe jamais artificiellement sur `HS`. | Dégrader la documentation d'une mesure accroît $U_{\text{indéterminé}}$ sans augmenter $HS_{\text{établi}}$. |
| **R4** *(Majeur)* | **Préenregistrement du protocole d'impartialité & séparation des plans** : figer avant toute qualification : (1) séparation stricte *corpus de découverte / cas témoins / corpus de validation externe gelé* (avec regroupement des quasi-doublons) ; (2) plan d'échantillonnage stratifié, règles de codage fractionnaire/arrondi/distance/sensibilité ; (3) double évaluation définie *a priori* (100 % des F3 + 100 % des candidatures Niveau 2 + strate aléatoire $\ge 20\,\%$ dès V3-0) et seuils chiffrés de reprise ; (4) séparation **Plan Pilote V3-1** vs **Plan Global V3-2** et statut explicite des réserves historiques (`01`, `12`, `synthese`). | Un tiers disposant du protocole peut déterminer sans ambiguïté quelles observations évaluer, quels désaccords arbitrer et si la porte est `PASS` ou `FAIL`. |
| **R5** *(Majeur)* | **Porte juridique multi-niveaux exacte & suspension symétrique de tous les flux conditionnels** : corriger les références juridiques (**art. 54, 55, 88-1 et 89** de la Constitution — projet vs proposition / Congrès 3/5 —, **art. 288 TFUE** pour nature/applicabilité des actes UE, **art. 48 TUE** révision traités, **art. 50 TUE** retrait UE) ; associer à chaque flux sa condition d'exécution, échéance, autorité, preuve et repli ; distinguer **3 scénarios** : *(1) à droit constant*, *(2) après réalisation des conditions*, *(3) refus/repli*, en propageant l'indétermination si la décomposition est impossible. | Une réforme juridiquement bloquée conserve tous ses coûts préparatoires inconditionnels et suspend **l'ensemble** de ses flux conditionnels (dépenses, économies, recettes, coûts de transition), quel que soit leur signe. |
| **R6** *(Majeur)* | **Registre persistant inter-vagues `Dxxx` & faisabilité en 4 états** : remplacer les deux générateurs séquentiels (`audit_manifests.py` et `app/engine.py`) par `synthese/registre-dependances.json` append-only (`D001`–`D113` gelés, `D114+`, clé métier stable, gestion des reformulations/scissions/fusions/tombes) ; imposer le classement de toute nouvelle variante dans **toutes les dépendances actives** (y compris `D114+` créées par une vague antérieure) ; définir la faisabilité par témoin de sélection complète en **4 états** (*compatibilité structurelle / faisabilité sous conditions explicites / conditions conjointement irréalisables / impossibilité démontrée*) en incluant ressources et échéances. | Test de permutation de l'ordre des thèmes = 0 renumérotation ; simulation de 2 vagues successives (dépendance `D114` créée en vague 1 vers thème cible enrichi en vague 2) = matrice complète, stable, zéro orphelin. |
| **R7** *(Majeur)* | **Spécifications mathématiques corrigées de l'ACP 2D** : supprimer l'affirmation fausse sur le recentrage des hybrides (le centrage autour de $\mu$ peut éloigner un hybride du centre : pour $\mu=(80,20)$, $\|(50,50)-\mu\|^2 = 1\,800 > \|(100,0)-\mu\|^2 = 800$) ; remplacer `reshape(len(themes), 4, 2)` par découpage par offsets cumulés ; spécifier une **tolérance numérique absolue/relative** documentée Python/TS ; ajouter des tests de perturbation/alignement des plans et le comportement exact en cas de thème sans acteur ou de rang $< 2$ dans l'ACP acteurs seuls. | Jeux synthétiques incluant le contre-exemple $\mu=(80,20)$, cardinalités mixtes `{4,5,6}`, plans quasi dégénérés et périmètres vides = 100 % PASS. |

### Ordre exécutable des 5 tâches de Phase V3-−1 (sans dépendance circulaire)
1. **Tâche −1.1 · Gel automatique de la référence** : générer sur le `HEAD` un instantané automatisé reproductible (`synthese/v3/baseline_ref.json` : SHA, verdicts, dettes `P1`–`P4`, corrections `SEC01`–`SEC05`/`DC01`–`DC02`, `D001`–`D113`, populations politiques, médiane/distribution HS, inertie ACP et résultats `pytest`/`npm test`) et resynchroniser `STATE.md` / `README.md` sur ces chiffres vérifiés. **Arbitrage humain enregistré** : `consolider_avant_v3_0` (les 72 variantes historiques restent intactes pendant V3-−1 ; une passe dédiée consolide `01`, `12` et `synthese` avant l'ouverture de V3-0).
2. **Tâche −1.2 · Amendements normatifs et routage** : amender `AGENTS.md` §§ 4 & 6 (plafond strict 9 ajouts, 4–6 variantes, exception d'idempotence V3), `web/DESIGN_SPEC.md`, `config/codex_routing.json` (`quality_gate/high` vs `jury-editorial/xhigh`, propriété `agy`, machine d'états d'escalade, profils `analyste-alignement` et `collecteur-programme`) et `.agents/agents/*.md` (`architecte-variantes`, `redacteur-schema`).
3. **Tâche −1.3 · Contrats R1, R3, R4, R5 & tests contradictoires (avant migration)** : mettre à jour `schemas/manifest.schema.json` (4–6 variantes, regex d'ID harmonisée, clé stable de dépendance, contraintes juridiques cumulables, taxonomie de qualification séparée pour `monopole_public`) et `schemas/alignement_politique.schema.json` (`transfert_budgetaire`, 4 masses, `ponderation_variantes` jusqu'à 6) ; préenregistrer le protocole R4 ; écrire tous les tests négatifs (`nouvelle-energie/02`, `lr/06`, `rn/06`, R1, R3, R5, seuils, double comptage).
4. **Tâche −1.4 · Infrastructure de cohérence R6, R7, empreintes & Cloudflare** : créer `synthese/registre-dependances.json` (`D001`–`D113`), raccorder `audit_manifests.py`, `app/engine.py`, `app/data_loader.py` et `build_data.py` ; implémenter les **4 empreintes** (`corpus`, `governance`, `execution`, `publication` avec listes exhaustives de dépendances) ; adapter `political_data.py` (R7), `build_data.py` (fail-fast politique + date dynamique liée à l'audit), `simulate_macro_trajectories.py` (préservation des 72 échéanciers `P1`–`P4` et affectation des corrections multi-variantes), `pyproject.toml` (`numpy` explicite) et verrouillage transitif Cloudflare Workers (`web/wrangler.jsonc` `visions-france` + `build-cloudflare.sh` cohérent avec `uv.lock`).
5. **Tâche −1.5 · Migration atomique R2 des 180 fiches & porte Go/No-Go** : migrer atomiquement les 180 fiches (`statut: "indeterminee"`, `chiffrage_interpole: null`, archive V2), exécuter toute la batterie de tests Python/TS + builds locaux & Cloudflare, et soumettre le lot à un **contre-audit indépendant (Codex + Gemini)** avant ouverture de V3-0.

---

## 2. Diagnostic factuel consolidé (à certifier par la Tâche −1.1)

### 2.1 Écart historique et réserves actives de la branche
| Indicateur | Édition historique (`STATE.md` pré-V3-−1) | État sur la branche active (`rapport-audit.md`) |
|---|---:|---:|
| Dossiers `SOLID` / `A_RENFORCER` | 18 / 0 | **16 / 2** (`01-energie-climat`, `12-fiscalite-finances-publiques`) |
| Revue macro globale (`synthese/jury/synthese.json`) | `SOLID` | **`A_RENFORCER`** (synthèse `provisoire`) |
| Dépendances bloquantes / conditions activées / critiques an 1 | 105 / 105 / 32 | **113 (`D001`–`D113`) / 109 / 28** |
| URL dédupliquées de l'audit global | 1 474 | **1 519** (`72,42 %` 2xx/3xx) |
| Dette centrale 2032 (`P1 / P2 / P3 / P4`, % PIB) | `132,25 / 131,67 / 131,26 / 131,38` | **`135,02 / 133,81 / 133,59 / 133,66`** |

### 2.2 État de la couche politique (180 fiches, 551 mesures)
- **Répartition vérifiée** : 180 fiches (82 `unique`, 23 `hybride_pondere`, 75 `hors_spectre`) ; 551 mesures (478 non chiffrées soit `86,8 %`, 73 chiffrées par le parti, 0 par organisme indépendant) ; `hors_spectre_pct` moyen `85,19 %` ; 3 fiches `> 50 %` de couverture, 8 à `50 %`, 1 seule fiche interpolée en V2 (`nouvelle-energie/02`, qui servira de cas de contrôle négatif R1/R2).
- **Asymétrie documentaire par millésime** : 140 fiches `2027`, 33 `votes_declaratif`, 7 `2024_legislatives` — imposant une ventilation systématique par origine documentaire et par acteur dans tout contrôle d'impartialité (R4).
- **Sanctuarisation des variantes délaissées** : aucune variante V1/V2 à 0 % de rattachement partisan ne sera supprimée ni affadie.

---

## 3. Gouvernance éditoriale en 3 niveaux & Protocole de qualification (Phases V3-0 → V3-2)

### 3.1 Hiérarchie stricte d'intervention par thème
- **Niveau 0 · Invariance complète du dossier et du manifeste** *(cas par défaut)* : aucune retouche des 4 variantes ni du texte sectoriel.
- **Niveau 1 · Clarification exclusivement interprétative dans une couche séparée** (`politique/guide-correspondances.json`) : `themes/*/manifest.json` et `dossier.md` restent **strictement intacts à l'octet près** (aucun élargissement des bénéficiaires, assiettes, instruments, financements ou conditions d'exécution). Les thèmes de Niveau 0 et Niveau 1 réunis constituent une **majorité stricte ($\ge 11 / 18$)** conservant exactement 4 variantes.
- **Niveau 2 · Ajout d'une vision politico-philosophique substantiellement distincte** : ouvert uniquement sur justification indépendante des partis + contrôle d'irréductibilité. **Plafond strict : 0 à 9 nouvelles variantes au total** (au plus 7 thèmes de Niveau 2, au plus 2 thèmes passant à 6 variantes ; total maximal `81` variantes).

### 3.2 Qualification, exclusions falsifiables & indépendance de conception
1. **Qualification structurée versionnée (hors `manifest.json`)** : chaque mesure reçoit un ID stable, une source, une unité d'analyse et un codage explicite (*finalité*, *instrument* sur taxonomie de qualification séparée distinguant `investissement_public` et `monopole_public`, *cible/assiette*, *règle de décision*, *échelle*, *contraintes juridiques*, `inconnu` explicite).
2. **Qualifications falsifiables par mécanisme** (toute formulation subjective telle que `pensée floue`, `pensée magique`, `sans colonne vertébrale` est interdite) :
   - **F1 · Réorienté inter-thèmes** ($T_{\text{réorienté}}$) : `theme_id` cible, propriétaire comptable unique et règle anti-double-comptage.
   - **F2 · Indéterminable** ($U_{\text{indéterminé}}$) : champ manquant exact + passage source cité.
   - **F3-L / F3-P · Contradiction logique-comptable ou impossibilité physique** : identité violée + calcul reproductible ou contrainte physique/source (une absence de financement n'est jamais classée F3-L).
   - **Hors exclusion F3** : *incertitude empirique*, *financement non précisé* et *obstacle juridique* sont qualifiés séparément.
3. **Conception Niveau 2 indépendante & test externe anti-contamination** :
   - `benchmark-voisins` (`--search`) + `architecte-variantes` reçoivent uniquement le cahier des charges doctrinal abstrait (jamais les fiches partisanes ni le corpus de validation externe).
   - **Porte juridique R5** appliquée dès la conception (scénarios *à droit constant / réalisé / repli*).
   - **Test externe sur cas réservés gelés avant découverte** : toute modification guidée par un échec sur ces cas entraîne leur déclassement immédiat en corpus de diagnostic et exige une nouvelle validation indépendante (sans ouvrir de droit automatique à créer une nouvelle variante).
   - Jury indépendant `jury-editorial` (`gpt-6.3-astra / xhigh`, contexte isolé, verdict `SOLID`).

---

## 4. Architecture logicielle, Synthèse verticale, ACP & Cloudflare

### 4.1 Périmètres macro strictement séparés
- **Catalogue** : $\sum_t N_t \in [72, 81]$ variantes (`minItems: 4, maxItems: 6`, lettres `A`–`F` réservées à l'affichage ; styles WCAG AA ajoutés pour `E`/`F` dans `positions.css` et grilles 5–6 dans `reader.css`).
- **Ventilation sectorielle (`ventilation-programmes.json`)** : 1 entrée documentée par variante publiée (interdiction de la clé par défaut 30/35/35 de `update_ventilation_bridge.py`).
- **Échéanciers civils (`depenses_civiles`) & `simulation.priorites`** : strictement les **$4 \times 18 = 72$ choix** et conditions activées de `P1`–`P4` (contrôle ensembliste exact des identifiants, jamais par simple cardinalité). Tout échéancier libre vit dans un espace distinct.
- **Corrections inter-thèmes** : conventions existantes `SEC01`–`SEC05` et `DC01`–`DC02`, avec règle explicite d'affectation pour toute correction multi-variantes.

### 4.2 Diagnostics ACP 2D, Boussole & Panorama
- **ACP 2D (`web/scripts/political_data.py`, R7)** : publier par périmètre la variance expliquée, l'inertie par thème et par type d'observation (`P1`–`P4` vs acteurs), la stabilité sous perturbations (alignement des plans et distances) et tester en parallèle une **ACP acteurs seuls avec `P1`–`P4` projetés en individus supplémentaires** (en conservant la dissociation stricte entre projection 2D et calculs de la Boussole).
- **Boussole & Panorama (`web/src/political.ts`, `Panorama.tsx`)** : conserver le recouvrement brut sans renormalisation, afficher conjointement les masses couvertes (dont $U_{\text{indéterminé}}$ et $T_{\text{réorienté}}$) et le nombre de paires/thèmes comparables, préenregistrer les seuils de « comparaison fragile » avant observation et renommer les tris en « Recouvrement faible / élevé ».

### 4.3 Publication & Cloudflare Workers (`web/wrangler.jsonc`)
- La compilation destinée à la publication échoue sur toute empreinte incohérente, référence orpheline, population macro inexpliquée ou couche politique invalide (zéro repli silencieux).
- Vérifier le pipeline distant complet (`visions-france` sur Cloudflare Workers Builds : répertoire racine, commande de compilation unique sans double build avec Wrangler, environnement Python/Node verrouillé de bout en bout).

---

## 5. Roadmap phasée V3 (6 phases étanches : V3-−1 puis V3-0 à V3-4)

| Phase | Objectif | Livrables principaux | Porte de sortie (« Done ») |
|---|---|---|---|
| **Phase V3-−1 · Pré-requis bloquants (R1–R7) & Gel de référence** | Lever intégralement **R1 à R7** avant tout lancement V3 : geler la référence automatisée, arbitrer `01`/`12`/`synthese`, amender la charte et le routage, livrer les contrats V3 (`transfert_budgetaire`, 4 masses, porte juridique 3 scénarios, registre `D001`–`D113`, 4 empreintes, ACP R7, fail-fast Cloudflare), migrer atomiquement les 180 fiches et écrire tous les tests négatifs | `baseline_ref.json`, `STATE.md`/`README.md` synchronisés, `AGENTS.md`/`DESIGN_SPEC.md`/`codex_routing.json` amendés, `registre-dependances.json`, schémas & code V3-−1, 180 fiches migrées (`indeterminee`), batterie de tests négatifs (`nouvelle-energie/02`, `lr/06`, `rn/06`, R1–R7) | **R1–R7 levés 100 %**, `validate_politique.py --full`, `pytest -q`, `npm test`, `npm run build` & `build:cf` 100 % PASS + **contre-audit indépendant (Codex + Gemini) `SOLID`** + **GO humain** |
| **Phase V3-0 · Pilote méthodologique & Plan Pilote V3-1** | Exécuter le pilote méthodologique de qualification (Étapes 1–2) avec double évaluation opérationnelle inter-familles dès V3-0, mesurer l'accord inter-évaluateurs et approuver le **Plan Pilote V3-1** distinct du plan global | Paquets versionnés du pilote méthodologique, rapport d'accord/impartialité ventilé par millésime et acteur, **Plan Pilote V3-1** approuvé | Seuils d'accord préenregistrés atteints, zéro biais documentaire non expliqué, **GO humain V3-1** |
| **Phase V3-1 · Pilote Tri-Pôles complet (intégration verticale jusqu'à l'UI)** | Éprouver bout en bout les 3 risques majeurs sur 3 pôles distincts (`18-europe-politique-etrangere`, `01-energie-climat`, `06-travail-retraites` — niveaux déterminés par le diagnostic sans forcer de Niveau 1 artificiel) | Intégration verticale complète : manifestes/guide, registre `D114+`, matrice bidirectionnelle, faisabilité 4 états, ventilation, jurys sectoriels + `synthese.json`, re-projection des 30 fiches, test externe anti-contamination, UI & budgets | Variantes nouvelles `SOLID` (et statut explicite des réserves historiques), `P1`–`P4` intacts, contre-audit inter-familles PASS, **arbitrage humain** avant passage à l'échelle |
| **Phase V3-2 · Qualification globale & Vagues verticales ($\le 3$ thèmes)** | Qualifier les 15 thèmes restants (paquets versionnés réutilisables), approuver le **Plan Global V3-2** (`0` à `9` ajouts max strict), puis exécuter les seuls thèmes Niveau 2 retenus par **vagues verticales intégrées** ($\le 3$ thèmes) | `synthese/v3/plan-extension-v3.json` approuvé ; à chaque vague : dossiers `SOLID`, test externe, registre `Dxxx` inter-vagues, matrice bidirectionnelle complète, ventilation, jurys & empreintes synchronisés | À chaque fin de vague : tous validateurs Python, `check_synthese.py`, `passage_budgetaire.py`, `simulate_macro_trajectories.py`, `pytest -q` & `npm run build` 100 % PASS |
| **Phase V3-3 · Consolidation transversale, Re-projection globale & Millésime 2027** | Consolider `synthese/` (`jury/synthese.json` inclus), projeter les fiches politiques restantes (4 masses + `transfert_budgetaire`), actualiser les fiches non-2027 disponibles (avec horodatage/archivage des liens) et régénérer l'audit qualité complet | `matrice-dependances.json`, `ventilation-programmes.json`, `modele-macro.json`, `politique/alignements/*.json`, `politique/guide-correspondances.json`, `empreintes-audit.json`, `audit-qualite.json` | Symétrie vérifiée par origine documentaire et acteur, cohérence juridique R5, `validate_politique.py --full --check-http` & non-régression `P1`–`P4` 100 % PASS |
| **Phase V3-4 · Stabilisation UI 4–6 variantes, ACP & Recette Cloudflare V3** | Finaliser l'UI (`positions.css` E/F, `reader.css`, `Reader.tsx`, masses couvertes Boussole/Panorama), trancher l'ACP acteurs seuls vs actuelle, exécuter la recette Playwright et Cloudflare (`visions-france`), puis synchroniser la documentation racine | UI `web/` complète, diagnostics ACP publiés, QA Playwright (1440×900, 390×844, clair/sombre, zoom 200 %), recette Cloudflare Workers vérifiée, `sync-docs-phase` | `npm test`, `npm run build`, `npm run build:cf`, `npm run qa`, `qa-visuelle` PASS, `jury-editorial` `SOLID`, publication complète vérifiée avec réserves résiduelles affichées |

---

## 6. Architecture multi-agents, alignement `codex_routing.json` & maîtrise des coûts

| Rôle / Tâche V3 | Circuit & modèle effectif | Isolement & usage strict |
|---|---|---|
| **Orchestration principale** | `Gemini Neon` / **`high`** *(session Antigravity, propriété `agy`)* | Pilotage de phase, exécution des contrôles déterministes, lancement des workers Codex bornés et coordination des contre-audits ; **jamais évaluateur aveugle** sur les fiches nominatives |
| **Qualification aveugle, Critique & `quality_gate`** | Codex `gpt-6.3-astra` / **`high`** (`roles.critique` & `roles.quality_gate`) | Contextes neufs isolés sans identités partisanes pour les qualifications, crash-test contradictoire et audits techniques intermédiaires |
| **Jury éditorial indépendant (`jury-editorial`)** | Codex `gpt-6.3-astra` / **`xhigh`** (lecture seule, contexte isolé) | Distinct de `quality_gate/high` : validation finale `SOLID` des thèmes Niveau 2, de `synthese/jury/synthese.json` et relecture UI V3 |
| **Conception Niveau 2, Rédaction D1 & Re-projection** | Codex `gpt-6.2-astra` / **`high`** | `architecte-variantes` (hors partis), `redacteur-schema` (D1), `analyste-alignement` |
| **Code, scripts, collecte, D2 JSON & Frontend** | Codex `gpt-6.2-sol` / **`medium`** | Scripts Python/TS, schémas, tests contradictoires, `benchmark-voisins` (`--search`), `collecteur-programme`, D2 JSON, `dev-frontend` (< 100 K contexte) |
| **QA Visuelle Playwright (`qa-visuelle`)** | Codex `gpt-6.1-terra` / **`medium`** | 2–4 captures ciblées par passe (1440×900 & 390×844, clair/sombre) |
| **Contrôles mécaniques & Journal (`journal-phase`)** | `Gemini Helium` / **`low`** *(ou Codex `gpt-6-luna` / `low`)* | Journal `CURRENT_PHASE_DEV.md` + append `HISTORIQUE.md` en fin de vague/jalon uniquement |
| **Contre-audit inter-familles & Sync docs** | `Gemini Neon` (`high`) · `Gemini Helium` (`medium` pour `sync-docs-phase`) | Double évaluation indépendante sur paquets JSON compacts (100 % des F3, candidatures Niveau 2, strate aléatoire) et porte Go/No-Go ; synchronisation documentaire en fin de phase validée |

### Garde-fous opérationnels
- **Concurrence bornée** : respecter `max_concurrency: 2` pour les workers lourds Codex (`config/codex_routing.json`).
- **Zéro requalification redondante** : persister les paquets de qualification versionnés par mesure et par thème ; comptabilité de tokens ventilée (*extraction / qualification / arbitrage / rédaction / jury / reprises*).
- **1 session = 1 phase ou vague verticale claire** ($\le 3$ thèmes max), avec arrêt propre et contrôle complet avant la phase suivante.
