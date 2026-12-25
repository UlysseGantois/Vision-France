# Vision France V3 · Roadmap, Objectifs & Architecture Multi-Agents

> **Statut** : feuille de route V3 cadrée (aucune implémentation V3 démarrée).  
> **Point de départ** : **Vision France V2 achevée et validée** sur `feat/v2-recadrage-ux-politique` (`b02167b`, consignée dans [HISTORIQUE.md](HISTORIQUE.md), [STATE.md](STATE.md), [README.md](README.md) et [TECHNICAL.md](TECHNICAL.md)) — à fusionner sur `main` après test humain, puis ouverture de la branche `feat/v3-extension-spectre`.  
> **Socle acquis** : 18 dossiers `SOLID`, 72 variantes, 4 scénarios `P1`–`P4`, 1 139 interdépendances, trajectoires macro 2027–2032, couche `politique/` (10 acteurs × 18 thèmes = 180 fiches, 551 mesures, 207 URL HTTP 200), interface V2 complète (navigation 4+1, Panorama 18×10, Carte 2D ACP, Mixage, Boussole sans renormalisation).

---

## 1. Diagnostic factuel post-V2 : pourquoi la V3 est nécessaire

L'exploitation statistique des 180 fiches politiques produites en V2 (`politique/alignements/*.json`) révèle **quatre limites structurelles mesurées** qu'aucune retouche cosmétique ne peut résoudre sans V3 :

### 1.1 Un taux hors-spectre massif (85,2 % en moyenne) qui bride le mixage et la boussole
| Indicateur mesuré sur les 180 fiches V2 | Valeur | Conséquence directe pour le lecteur |
|---|---:|---|
| Moyenne de `hors_spectre_pct` | **85,2 %** | La majorité des propositions partisanes réelles échappent encore aux 72 variantes |
| Fiches avec `hors_spectre_pct >= 50 %` | **177 / 180** (98,3 %) | Seules 3 fiches dépassent 50 % de couverture (`lr/06`, `nouvelle-energie/02`, `rn/06`) |
| Fiches en mode `hors_spectre` (100 %) | **75 / 180** (41,7 %) | Exclues des comparaisons de la Boussole (aucun poids commun) |
| Fiches `unique` à 100 % | **0 / 180** | Charger un acteur dans *Mon programme* ne charge aucune variante entière |
| Fiches avec `chiffrage_interpole` actif | **1 / 180** | Le solde budgétaire reste indisponible sur presque tous les mixages partisans |

**Neuf thèmes dépassent 87 % de part hors-spectre moyenne** :
- `18-europe-politique-etrangere` (**95,2 %**, 7/10 acteurs à 100 % hors spectre)
- `14-numerique-ia` (**92,8 %**, 6/10 à 100 %)
- `07-education-recherche` (**92,7 %**, 5/10 à 100 %)
- `03-defense-armee` (**91,6 %**, 5/10 à 100 %)
- `16-institutions-decentralisation` (**89,9 %**, 6/10 à 100 %)
- `05-logement-urbanisme` (**89,4 %**, 5/10 à 100 %)
- `01-energie-climat` (**89,2 %**, 5/10 à 100 %)
- `15-culture-tourisme-amenagement` (**88,2 %**, 6/10 à 100 %)
- `04-transports-mobilites` (**87,5 %**, 6/10 à 100 %)

Les neuf autres restent entre **63,5 %** (`02-industrie-souverainete`) et **85,1 %** (`17-immigration-integration`).

**Deux causes distinctes à ne pas confondre** :
1. **Des visions structurantes du débat 2027 réellement absentes des 4 variantes** (ex. souverainisme / primauté du droit national en Europe, moratoire / préférence nationale en Immigration, baisse massive de prélèvements / capitalisation pure en Retraites-Fiscalité, planification écologique / blocage des prix, réarmement massif ou non-alignement en Défense).
2. **Un écart de granularité légitime** : nos variantes sont des architectures complètes (3–5 mécanismes cohérents), alors qu'un parti combine souvent 2–4 mesures ciblées. Même en V3, une part hors-spectre résiduelle restera normale et honnête — l'objectif n'est pas d'atteindre artificiellement 100 %, mais de **couvrir les vraies visions structurantes manquantes** pour que les comparaisons, le mixage et les interpolations deviennent pleinement opérants.

### 1.2 Un verrou technique « exactement 4 variantes » partout dans le code
La V2 s'est appuyée sur un invariant strict de 4 variantes par thème (72 au total) :
- `schemas/manifest.schema.json` impose `variantes: { minItems: 2, maxItems: 4 }`.
- `web/src/political.ts` exige `ids.length === 4` et `Object.keys(axes).length === 4`.
- `web/scripts/build_data.py`, `web/scripts/political_data.py`, les vues `Panorama.tsx` / `Reader.tsx` et plusieurs tests Python/Node supposent 4 variantes fixes.

### 1.3 Quarante fiches politiques en attente de millésime 2027 officiel
Sur 180 fiches : **140** sont en millésime `2027` (77,8 %), **33** reposent sur `votes_declaratif` (18,3 %) et **7** sur `2024_legislatives` (3,9 %). À mesure que les candidats et partis publient leurs programmes officiels 2027, ces 40 fiches doivent pouvoir être actualisées de façon incrémentale et traçable.

### 1.4 Deux dettes techniques mineures héritées de la V2
1. **Empreinte `check_synthese.py`** : modifier `AGENTS.md` (règles d'orchestration) déclenche aujourd'hui « Audit périmé ou altéré » alors qu'aucune donnée analytique n'a changé.
2. **Densité au centre de la Carte 2D** *(réserve mineure QA visuelle Phase 3)* : plusieurs acteurs à faible couverture projetée se regroupent près de l'origine ; l'amélioration du spectre réduira mécaniquement cet écrasement, mais un zoom/décalage anti-collision des étiquettes reste nécessaire.

---

## 2. Cap produit V3 : 3 objectifs et 4 principes non négociables

### Objectifs
1. **Élargir le spectre analytique (4 → 4 à 6 variantes par thème)** en intégrant les grandes visions de société aujourd'hui hors-spectre, chiffrées, sourcées, benchmarkées et passées au crash-test `avocat-du-diable` + `jury-editorial` `SOLID`.
2. **Recalculer proprement la cohérence systémique et le pont politique** : étendre la matrice d'interdépendances, la ventilation budgétaire et le ré-alignement des 10 acteurs sans jamais dégrader les 72 variantes existantes ni `P1`–`P4`.
3. **Industrialiser la vie du corpus 2027 et polir l'ergonomie** : mise à jour incrémentale des 40 fiches non-2027, séparation des empreintes organisationnelles vs analytiques, support UI dynamique de 4 à 6 variantes et lisibilité accrue de la Carte 2D.

### Principes non négociables (hérités de [AGENTS.md](AGENTS.md))
- **Règle anti-surapprentissage partisan** : aucune variante V3 n'est créée « pour un parti ». Chaque nouvelle variante doit incarner une **philosophie politique structurante** (principes premiers, 3–5 mécanismes concrets, gagnants/perdants, benchmark étranger + échec documenté, chiffrage min/central/max), même si elle est initialement inspirée par des propositions hors-spectre récurrentes.
- **Rétro-compatibilité stricte du socle V1/V2** : les 72 variantes existantes et les 4 scénarios `P1`–`P4` restent intacts et reproductibles (non-régression vérifiée par `simulate_macro_trajectories.py` et `passage_budgetaire.py`).
- **Anti-censure financière & symétrie politique** : une variante V3 n'est ni censurée pour motif budgétaire ni privilégiée selon un camp ; aucun parti ne reçoit de note ni d'étiquette idéologique.
- **Pilote obligatoire avant passage à l'échelle** : toute la chaîne (nouvelle variante → interdépendances → ventilation → ré-alignement politique → build/UI) est verrouillée sur **3 thèmes pilotes** avant d'étendre aux thèmes restants.

---

## 3. Chantier 1 · Extension du spectre analytique (4 → 4 à 6 variantes)

### 3.1 Audit déterministe du hors-spectre (0 token LLM)
Un script dédié (`scripts/audit_hors_spectre_v3.py`) extrait pour chacun des 18 thèmes un **paquet JSON compact (~4 à 6 Ko/thème)** contenant :
- le taux hors-spectre moyen, le nombre d'acteurs à 100 % hors-spectre et les 4 variantes actuelles (`id`, `nom`, `axe_strategique`, `vision_directrice`) ;
- les `mesures_phares` et `divergences_et_hors_spectre` des 10 acteurs sur ce thème, anonymisées ou groupées par proximité thématique.

### 3.2 Critères stricts d'ouverture d'une 5e ou 6e variante
Un évaluateur inspecte chaque paquet thématique **en contexte isolé** (18 appels légers, reset de contexte) et propose **0, 1 ou 2 nouvelles variantes** uniquement si les **3 critères cumulatifs** sont remplis :
1. **Rupture doctrinale réelle** : l'axe stratégique est distinct des 4 variantes existantes (pas un simple réglage de taux ou de plafond).
2. **Poids réel dans le débat 2027** : la famille de propositions regroupe des mesures structurantes portées par au moins 2 acteurs OU une offre majeure du débat public national.
3. **Faisabilité analytique** : traduisible en 3–5 mécanismes concrets chiffrables, avec au moins une référence étrangère comparable et des effets de bord identifiables.

> **Plafond de sobriété recommandé** : **+12 à +24 nouvelles variantes** sur l'ensemble des 18 thèmes (soit un corpus final de **84 à 96 variantes**, jamais plus de 6 par thème), afin de préserver la lisibilité citoyenne et de maîtriser la consommation de tokens.

### 3.3 Pipeline de production d'une variante V3 (réutilisation du pipeline éprouvé)
Pour chaque nouvelle variante validée au Go/No-Go :
1. `benchmark-voisins` (ciblé sur la nouvelle variante, `--search`) : références étrangères comparables + 1 échec documenté + transposabilité France.
2. `architecte-variantes` : conception de la variante (vision, 3–5 mécanismes concrets, chiffrage min/central/max, gagnants/perdants, dépendances entrantes/sortantes).
3. `avocat-du-diable` : crash-test complet (effets pervers, budget, droit UE/Constitution, biais d'importation) → résumé structuré compact ajouté à `notes/04_critique.md`.
4. `redacteur-schema` : intégration dans `dossier.md` (D1) et `manifest.json` (D2) sans altérer les 4 variantes existantes.
5. `jury-editorial` (lecture seule, contexte isolé, `xhigh`) : verdict **`SOLID`** obligatoire avant validation du thème.

---

## 4. Chantier 2 · Contrats N-variantes, Synthèse différentielle & Empreintes

### 4.1 Levée contrôlée du verrou « 4 variantes »
| Composant | Évolution V3 requise |
|---|---|
| `schemas/manifest.schema.json` | `variantes.maxItems`: `4` → `6` (conserver `minItems: 4` pour garantir au moins 4 visions contrastées) |
| `scripts/validate_manifests.py` | Accepter 4 à 6 variantes par thème, unicité globale des identifiants inchangée |
| `web/scripts/build_data.py` & `political_data.py` | Générer dynamiquement `N ∈ [4, 6]` variantes et axes ACP par thème |
| `web/src/political.ts` | Remplacer `ids.length === 4` et `Object.keys(axes).length === 4` par `>= 4 && <= 6` et correspondance exacte avec `data.variants[id]` |
| `tests/` & `web/tests/` | Mettre à jour les assertions de cardinalité fixe (72 → dynamique ou borne V3) tout en ajoutant des tests dédiés à 5 et 6 variantes |

### 4.2 Mise à jour différentielle de `synthese/` (sans casser `P1`–`P4`)
- **Interdépendances (`auditeur-interdependances`)** : analyser *uniquement* les nouvelles variantes V3 pour ajouter leurs arêtes (conflits, conditions suspensives, synergies) dans `synthese/matrice-dependances.json` et `synthese/rapport-interdependances.md`.
- **Ventilation & budget (`passage_budgetaire.py`)** : ajouter la ventilation (fonctionnement / investissement / transferts) des nouvelles variantes dans `synthese/ventilation-programmes.json` et les éventuelles corrections de double compte dans `synthese/modele-macro.json`.
- **Non-régression `P1`–`P4`** : `simulate_macro_trajectories.py` et `macro_tables.py` doivent passer à l'identique sur `P1`–`P4`. *(Un éventuel scénario `P5` reste hors périmètre par défaut ; il ne serait étudié qu'en option séparée après clôture V3-2 si un bloc cohérent de nouvelles variantes l'exige.)*

### 4.3 Correctif structurel des empreintes (`check_synthese.py`)
Dans `scripts/audit_manifests.py` et `scripts/check_synthese.py`, séparer explicitement :
- `corpus_sha256` : `themes/*/manifest.json`, `themes/taxonomy.json`, hypothèses de calcul (`modele-macro.json`, `ventilation-programmes.json`) → **bloquant** pour la validité de la synthèse ;
- `governance_sha256` : `AGENTS.md`, `config/codex_routing.json` → **informatif** (n'invalide plus la synthèse quand seule la charte d'orchestration évolue).

---

## 5. Chantier 3 · Ré-alignement politique, Vie du corpus 2027 & Ergonomie V3

### 5.1 Ré-alignement politique ciblé (sur thèmes enrichis uniquement)
- **Conservation des preuves** : ne pas réécrire les `mesures_phares` ni les 207 URL déjà validées ; recalculer uniquement `rattachement_vision_france` (`mode`, `ponderation_variantes`, `hors_spectre_pct`, `degre_proximite`, `chiffrage_interpole`, `convergences`, `divergences_et_hors_spectre`) face aux 5 ou 6 variantes du thème.
- **Indicateur de succès mesurable** : suivre avant/après par thème la baisse de `hors_spectre_pct`, le nombre de fiches passant sous le seuil de 50 % (activant `chiffrage_interpole`) et la réduction du nombre de fiches à 100 % hors-spectre (actuellement 75/180).

### 5.2 Actualisation incrémentale 2027 (les 40 fiches non-2027)
- Priorité aux **33 fiches `votes_declaratif`** et **7 fiches `2024_legislatives`** dès publication de textes programmatiques officiels 2027.
- Workflow incrémental : `collecteur-programme` (`--search`) → `analyste-alignement` → `validate_politique.py --full --check-http` (0 lien 403/mort) → contre-audit inter-familles Gemini sur les seules fiches modifiées.

### 5.3 Évolutions UI V3 (`web/`)
- **Support fluide 4 à 6 variantes** : grilles de *Thèmes*, pastilles/barres du *Panorama 18×10* (codes `A` à `F` accessibles, contraste AA clair/sombre vérifié) et sélecteur de *Mon programme*.
- **Lisibilité du centre de la Carte 2D** : conserver strictement les coordonnées ACP exactes et la liste accessible équivalente, tout en ajoutant un **zoom/recadrage contrôlé** ou un **placement anti-collision des étiquettes** (avec lignes de rappel courtes) pour lever la réserve mineure QA de la V2.

---

## 6. Roadmap phasée V3 (5 phases étanches, pilote avant passage à l'échelle)

| Phase | Objectif | Livrables principaux | Critère de sortie (« Done ») |
|---|---|---|---|
| **Phase V3-0 · Cadrage, Audit hors-spectre & Contrats** | Mesurer précisément où ouvrir des variantes V3, lever le verrou « 4 variantes » et corriger `check_synthese.py` | `scripts/audit_hors_spectre_v3.py`, 18 audits isolés → `synthese/v3/plan-extension-v3.json`, mise à jour contrats/schémas (4–6 variantes), correctif empreintes `check_synthese.py`, **Go/No-Go humain** | `validate_manifests.py`, `validate_politique.py --full`, `check_synthese.py`, `pytest` & `npm test` 100 % PASS + plan d'extension approuvé |
| **Phase V3-1 · Pilote Extension Spectre (3 thèmes)** | Valider toute la chaîne bout en bout sur 3 thèmes critiques (recommandé : `18-europe-politique-etrangere`, `01-energie-climat`, `05-logement-urbanisme`) | Nouvelles variantes `SOLID`, arêtes `matrice-dependances.json`, ventilation budgétaire, ré-alignement des 30 fiches politiques correspondantes, contre-audit inter-familles Gemini | 3/3 thèmes `SOLID`, non-régression `P1`–`P4` PASS, baisse mesurée du hors-spectre vérifiée, feu vert humain avant passage à l'échelle |
| **Phase V3-2 · Passage à l'échelle Extension Spectre** | Déployer les nouvelles variantes validées au Go/No-Go par **vagues de 3 thèmes max** | Variantes V3 restantes + `jury-editorial` `SOLID` par thème + contre-audit Gemini par vague | Tous les thèmes retenus `SOLID`, `validate_manifests.py --strict-all --strict-urls` PASS |
| **Phase V3-3 · Synthèse transversale, Ré-alignement & 2027** | Consolider `synthese/`, ré-aligner l'ensemble des fiches politiques impactées et actualiser les fiches non-2027 disponibles | `matrice-dependances.json`, `ventilation-programmes.json`, `politique/alignements/*.json` ré-alignés + actualisation 2027, contrôle HTTP complet | `check_synthese.py`, `simulate_macro_trajectories.py`, `validate_politique.py --full --check-http` & `pytest` 100 % PASS + contre-audit neutralité Gemini PASS |
| **Phase V3-4 · Intégration UI N-variantes, Carte 2D & Recette V3** | Adapter l'interface à 4–6 variantes, améliorer la lisibilité du centre de la Carte 2D et livrer la V3 | UI `web/` (Thèmes, Panorama 18×10, Mixage, Carte 2D anti-collision/zoom), tests unitaires étendus, QA Playwright clair/sombre bureau/mobile, `sync-docs-phase` | `npm test`, `npm run build`, `npm run qa`, `qa-visuelle` PASS, `jury-editorial` SOLID, docs racine synchronisées |

---

## 7. Architecture multi-agents, routage des modèles & garde-fous tokens V3

La V3 reconduit la stratégie **GPT-first (~85–90 %) + Gemini ciblé (~10–15 %)** éprouvée en V2, dans le strict respect de [AGENTS.md](AGENTS.md) § 7 :

| Rôle / Phase V3 | Modèle & effort | Usage strict |
|---|---|---|
| **Orchestrateur / Cadrage V3-0 & Arbitrages** | `gpt-6.3-astra` / **`high`** *(pas `xhigh` par défaut)* | Cadrage V3-0, audit des 18 paquets compacts hors-spectre, arbitrages interdépendances/macro, escalade `xhigh` uniquement après échec concret documenté |
| **Jury indépendant (`jury-editorial`)** | `gpt-6.3-astra` / **`xhigh`** (lecture seule, contexte isolé) | Validation `SOLID` de chaque thème enrichi et relecture finale UI V3 |
| **Rédaction de variantes & Ré-alignement complexe** | `gpt-6.2-astra` / **`high`** | `architecte-variantes`, `redacteur-schema` (D1), `analyste-alignement` sur thèmes enrichis |
| **Production code, scripts, collecte, JSON** | `gpt-6.2-sol` / **`medium`** | Scripts Python (`audit_hors_spectre_v3.py`, schémas, `check_synthese.py`), `benchmark-voisins` (`--search`), `dev-frontend` (sous-tâches courtes < 100 K contexte), D2 JSON |
| **QA Visuelle Playwright (`qa-visuelle`)** | `gpt-6.1-terra` / **`medium`** | 2–4 captures ciblées par passe (1440×900 & 390×844, clair/sombre, carte 2D & grilles 5–6 variantes) |
| **Triage & Journal (`journal-phase`)** | `gpt-6-luna` / **`low`** | Symétrie, dédoublonnage, mise à jour `CURRENT_PHASE_DEV.md` et `HISTORIQUE.md` en fin de vague uniquement |
| **Contre-audit inter-familles & Orchestration légère** | `Gemini Neon` (`Medium`/`High`) · `Gemini Helium` (`Medium` pour `sync-docs-phase`) | Contre-audit neutralité/symétrie par vague (sur paquets JSON compacts uniquement), validation de la porte Go/No-Go V3-0 et synchronisation documentaire finale |

### Garde-fous tokens V3
1. **Zéro chargement intégral de `dossier.md`** dans les audits ou le ré-alignement : utiliser uniquement des paquets JSON compacts générés par script Python.
2. **Vagues de 3 thèmes maximum** (`max_concurrent_threads_per_session = 6`), arrêt propre à la fin de chaque phase avec résumé compact avant le fil suivant.
3. **Plafond de retouches** : maximum **1 passe de correction ciblée** après audit avant escalade explicite.
4. **Hygiène Git** : travailler sur `feat/v3-extension-spectre` (créée depuis `main` après fusion de la V2) ; si `.git` est en lecture seule dans la sandbox, produire un unique bundle cumulatif vérifié en fin de phase.
