# Visions France V3 · Roadmap, Méthode d'Intégration Philosophique & Architecture Multi-Agents

> **Statut** : feuille de route V3 consolidée après contre-audit contradictoire indépendant (aucune implémentation V3 démarrée ; **porte Go/No-Go V3-0 requise avant toute exécution**).  
> **Branche V3** : `feat/v3-extension-spectre` (ouverte depuis `main`, hébergeant également `web/wrangler.jsonc` pour Cloudflare Workers Static Assets).  
> **Référence factuelle mesurée sur la branche active** *(voir [synthese/rapport-audit.md](synthese/rapport-audit.md) et [synthese/rapport-interdependances.md](synthese/rapport-interdependances.md), distincte de l'édition historique `7a1bfa9` encore citée par endroits dans `STATE.md`)* : **18 dossiers** (**16 `SOLID`**, **2 `A_RENFORCER`** : `01-energie-climat` et `12-fiscalite-finances-publiques`), **72 variantes** (72/72 chiffrages en faible confiance / ordre de grandeur), **4 scénarios `P1`–`P4`** (dette centrale 2032 : `135,02 / 133,81 / 133,59 / 133,66 %` du PIB ; revue macro `synthese/jury/synthese.json` en `A_RENFORCER` ; synthèse marquée `provisoire`), **113 dépendances bloquantes (`D001`–`D113`)**, **109 conditions suspensives activées** (dont 28 critiques en an 1), **983 relations compilées**, **1 519 URL** dans l'audit global (`72,4 %` 2xx/3xx), et couche `politique/` (**10 acteurs × 18 thèmes = 180 fiches**, **551 mesures**, **207 URL** vérifiées HTTP 200 en Phase 2B).

---

## 0. Boussole philosophique de la V3 : indépendance des visions, parcimonie et probité budgétaire

Visions France **n'est pas un comparateur ou un catalogue de programmes électoraux**. Par construction ([AGENTS.md](AGENTS.md) § 1), le corpus repose sur des **visions politico-philosophiques cohérentes** déduites par principes premiers (incitations économiques, démographie, physique/énergie, capacités administratives, droit). Les programmes des partis viennent ensuite se projeter dans cet espace — **jamais l'inverse**.

**Principe d'indépendance substantielle** : toute variante Visions France doit conserver sa pleine justification intellectuelle si l'ensemble des programmes partisans disparaît du corpus. Les fiches politiques servent uniquement à détecter des arbitrages absents et à éprouver le pouvoir discriminant des visions. **Le taux de couverture ne commande ni l'ouverture, ni la conservation, ni la suppression d'une variante.**

Quatre garde-fous non négociables gouvernent la V3 :
1. **Parcimonie radicale (0 à 9 ajouts max, aucun quota minimal)** : la majorité stricte des 18 thèmes reste à **4 variantes**. Le plafond indicatif est fixé à **0 à 9 nouvelles variantes** sur l'ensemble du corpus (au plus 7 thèmes enrichis, dont au maximum 2 thèmes passant à 6 variantes ; la possibilité de n'ajouter aucune variante sur un thème est explicitement assumée).
2. **Séparation stricte entre proximité doctrinale et transférabilité budgétaire** : un poids de rattachement politique mesure une fraction de propositions rattachées, **jamais** une fraction de dépenses ou de recettes publiques. Aucune proximité philosophique ne doit être convertie mécaniquement en flux budgétaire dans *Mon programme* sans preuve explicite de transférabilité des mécanismes et financements.
3. **Hors-spectre assumé et filtres falsifiables symétriques** : toute exclusion repose sur des critères auditables, factuels et sourcés, appliqués à niveau de précision documentaire comparable et dans un registre strictement neutre.
4. **Réconciliation explicite de la référence avant toute migration** : aucune phase V3 ne peut promettre simultanément l'invariance de `7a1bfa9` et l'invariance de la branche courante. La référence de départ est figée par un état calculé automatiquement en ouverture de V3-0.

---

## 1. Diagnostic factuel post-V2 : six constats mesurés sur la branche active

### 1.1 Écart documentaire sur le socle analytique (réconciliation obligatoire en ouverture de V3-0)
Les révisions de la Phase −1 (`897c05f`) ont fait évoluer le corpus par rapport à l'édition historique `7a1bfa9`, tandis que certains documents racine (`STATE.md`, `README.md`) conservaient encore les anciens indicateurs :

| Indicateur | Ancienne édition `7a1bfa9` (citée dans `STATE.md`) | État vérifié sur la branche active |
|---|---:|---:|
| Dossiers `SOLID` / `A_RENFORCER` | 18 / 0 | **16 / 2** (`01-energie-climat`, `12-fiscalite-finances-publiques`) |
| Revue macro globale (`synthese/jury/synthese.json`) | `SOLID` | **`A_RENFORCER`** (synthèse `provisoire`) |
| Chiffrages en faible confiance | 71 / 72 | **72 / 72** |
| Dépendances bloquantes / conditions activées / critiques an 1 | 105 / 105 / 32 | **113 (`D001`–`D113`) / 109 / 28** |
| Relations compilées (`build_data.py`) | 1 139 | **983** |
| URL dédupliquées de l'audit global | 1 474 | **1 519** (`72,4 %` 2xx/3xx) |
| Dette centrale 2032 (`P1 / P2 / P3 / P4`, % PIB) | `132,25 / 131,67 / 131,26 / 131,38` | **`135,02 / 133,81 / 133,59 / 133,66`** |

**Décision préalable exigée en V3-0** : produire un état de référence versionné calculé automatiquement depuis la branche active, resynchroniser `STATE.md` et `README.md` sur les chiffres réels, et **arbitrer explicitement** avant V3-1 si les réserves `A_RENFORCER` de `01`, `12` et `synthese` sont levées en préambule ou conservées avec affichage transparent pendant la V3.

### 1.2 Ce que montrent — et ne démontrent pas — les 180 fiches politiques V2
| Indicateur recalculé sur `politique/alignements/*.json` | Valeur | Interprétation rigoureuse |
|---|---:|---|
| Mesures sourcées / non chiffrées / chiffrées parti / organisme indépendant | **551** / 478 / 73 / 0 | 86,8 % des mesures partisanes ne comportent aucun chiffrage |
| Fiches de 2 / 3 / 4 mesures | 45 / 79 / 56 | Quantification mécanique par fractions de mesures (`25 %`, `17 %`, `13 %` dominent) |
| Modes `unique` / `hybride_pondere` / `hors_spectre` | **82 / 23 / 75** | 21 hybrides à 2 variantes, 2 hybrides à 3 variantes |
| `hors_spectre_pct` moyen / médian | **85,19 %** / **87 %** | Indice descriptif : ne prouve pas à lui seul que le hors-spectre est « excessif » |
| Fiches `> 50 %` / exactement `= 50 %` / `chiffrage_interpole` actif | **3 / 8 / 1** | Seules `lr/06` (63 %), `rn/06` (67 %) et `nouvelle-energie/02` (67 %) dépassent 50 % |
| Variantes existantes à **0 % de poids cumulé** chez les 10 acteurs | **18 / 72** (25,0 %) | Architectures de référence (`dividende-climatique`, `choc-offre-georgiste`, etc.) à **sanctuariser** |

**Deux biais de lecture à corriger dès le diagnostic** :
1. **Ne pas présumer que le hors-spectre est artificiel sans échantillon témoin** : `tests/test_politique.py` admet déjà des correspondances partielles (`1/4`, `1/2`, `3/4` d'une mesure). La part réelle de hors-spectre « évitable » par combinaisons existantes vs « légitime » doit être **mesurée** sur un échantillon de référence en V3-0, non postulée.
2. **Asymétrie documentaire par millésime** : sur 180 fiches, 140 sont en `2027` (`83,98 %` HS moyen ; 421/433 mesures issues de pièces 2026 et 12 de 2025), 33 en `votes_declaratif` (`87,97 %` HS) et 7 en `2024_legislatives` (`96,43 %` HS — toutes sur le RN, qui compte 0 fiche `2027` et 11 `votes_declaratif`). **Comparer des taux bruts d'exclusion entre acteurs sans contrôler le niveau de précision documentaire créerait un biais structurel.**

### 1.3 Danger méthodologique critique : conversion d'une proximité doctrinale en flux budgétaires fictifs
Dans le contrat V2 (`validate_politique.py`, `alignement_politique.schema.json`), `chiffrage_interpole` calcule $\hat{B} = \sum_k \frac{w_k}{100} B_k$, et `wholeSelection()` charge 100 % du budget d'une variante dès `poids_pct === 100`. **Étendre aveuglément cette formule à `mode: "unique"` (51–99 %) ou à des rattachements philosophiques élargis produirait des montants faux**, parfois de signe inversé :
- *Contre-exemple réel `rn/06` (67 % sur `retraite-soixante-deux-ans`)* : les 2 mesures rattachées portent sur l'âge et la durée d'assurance, **sans** les hausses de cotisations qui financent la variante analytique (`+11,07 Md€` de recettes). Une interpolation mécanique attribuerait **`+1,67 Md€/an` d'excédent budgétaire fictif** au RN.
- *Contre-exemple réel `lr/06` (63 %)* : confondrait collecte privée de capitalisation et flux publics.
- *Contre-exemple réel `nouvelle-energie/02` (hybride 67 % déjà interpolé en V2)* : `clusters-facteurs` (17 %) importe des dépenses de recherche, formation et foncier absentes des 3 mesures non chiffrées de la fiche.

**Conclusion** : `lr/06` et `rn/06` ne doivent **pas** être interpolées en V3-0 ; elles deviennent les **cas de contrôle négatifs** d'un nouveau verrou contractuel explicite (`comparabilite_budgetaire`, § 3.2 Étape 3).

### 1.4 Pièges techniques critiques identifiés dans le code
1. **Double générateur instable de `D001`–`D113`** : `D106` à `D113` existent déjà dans `matrice-dependances.json`, `modele-macro.json` et `scenarios-globaux.json` (première référence libre : **`D114`**). De plus, `app/engine.py:142–165` régénère indépendamment les `Dxxx` en parcourant `self.variants` (tout comme `audit_manifests.py`). Une numérotation en deux passes reste insuffisante entre vagues V3 successives : il faut un **registre persistant append-only partagé** entre audit, moteur Python et compilation web.
2. **Confusion catalogue vs échéanciers macro `P1`–`P4`** : dans `simulate_macro_trajectories.py:100–155` et `passage_budgetaire.py:86–115`, les 72 clés de `depenses_civiles` sont les **$4 \times 18 = 72$ choix des scénarios `P1`–`P4`** (`P1-01`..`P4-18`), et non le catalogue des variantes. Y ajouter une 73e clé fait échouer le simulateur. De même, `simulation.priorites` (`check_synthese.py:337–339`) porte exclusivement sur les conditions activées par `P1`–`P4`.
3. **ACP 2D instable et crash NumPy en cardinalité mixte** : `web/scripts/political_data.py:53–66` plante (`ValueError: cannot reshape`) dès que les thèmes n'ont plus tous 4 variantes. Sur le fond, **90,06 % de l'inertie ACP actuelle provient des 4 portefeuilles complets `P1`–`P4`** et $\sigma_2 / \sigma_3 = 1{,}00286$ (plan 2D quasi dégénéré et instable). Par ailleurs, à couverture égale, une hybridation (`50/50`) **rapproche** du centre ($\|(50,50)\|^2 = 5\,000 < \|(100,0)\|^2 = 10\,000$) au lieu de le désengorger.
4. **Faux positif de déploiement Cloudflare (`{"unavailable": true}`)** : `web/scripts/build_data.py:157–162` capture `ValueError`/`KeyError`/`TypeError` dans `political_data()` et laisse la compilation réussir avec une couche politique muette.
5. **Couplage strict manifestes ↔ synthèse ↔ empreintes** : modifier un manifeste en V3-2 avant de mettre à jour matrice, ventilation et jurys (`synthese/jury/synthese.json` inclus) casse `build_data.py` et `passage_budgetaire.py`. Le travail doit donc procéder par **vagues verticales intégrées** (ou en zone isolée jusqu'à publication atomique).
6. **Décalage entre `AGENTS.md` / `config/codex_routing.json` et la V3** : `AGENTS.md` §§ 4 & 6 impose encore exactement 4 variantes et l'idempotence stricte ; `config/codex_routing.json` fixe `max_concurrency: 2` et `critique = gpt-6.3-astra/high` ; `schemas/manifest.schema.json` n'autorise qu'un seul `niveau_normatif` par contrainte juridique (insuffisant pour cumuler article 89 de la Constitution et règlement UE / article 288 TFUE).

---

## 2. Cap produit V3 : gouvernance en 3 niveaux et conditions préalables

### Préalable normatif (en ouverture de V3-0)
Avant toute autorisation d'ajout de variante, amender explicitement :
- [AGENTS.md](AGENTS.md) § 4 (passage de « maintenir 4 variantes » à « 4 variantes par défaut, jusqu'à 5 — exceptionnellement 6 — sur validation explicite de Niveau 2 ») et § 6 (exception ciblée d'idempotence pour les thèmes explicitement ouverts en V3) ;
- [web/DESIGN_SPEC.md](web/DESIGN_SPEC.md) §§ 4 & 6 (contrats 4–6 variantes, verrou `comparabilite_budgetaire`, lecture de la Boussole et du Panorama).

### Hiérarchie stricte d'intervention en 3 niveaux (parcimonie sans quota minimal)
- **Niveau 0 · Invariance complète du dossier et du manifeste** *(cas par défaut, majorité stricte des 18 thèmes)* : aucune retouche des 4 variantes ni du texte sectoriel.
- **Niveau 1 · Clarification exclusivement interprétative dans une couche séparée** : les `themes/*/manifest.json` et `dossier.md` historiques restent **strictement intacts à l'octet près** (aucune modification de `vision_directrice`, des bénéficiaires, assiettes, instruments, financements ou conditions d'exécution). Les repères de correspondance doctrinale (sous-instruments équivalents ou frontières d'interprétation) sont externalisés dans un référentiel versionné dédié (`politique/guide-correspondances.json`). **Toute extension réelle d'assiette, de bénéficiaires, de droits ou de mécanismes sort du Niveau 1.**
- **Niveau 2 · Ajout d'une vision politico-philosophique substantiellement distincte** : ouvert uniquement sur justification indépendante des partis + contrôle d'irréductibilité. **Le nombre total d'ajouts peut être nul (`0` à `9` variantes max, au plus 7 thèmes enrichis et au maximum 2 sixièmes variantes).**

---

## 3. Chantier 1 · Protocole V3 en 4 étapes : Qualification formelle, Exclusions falsifiables, Contrats de proximité séparés & Conception indépendante

### 3.1 Rejet de l'optimisation aveugle et rôle exact des outils déterministes
Un *clustering* automatique ou une maximisation mécanique du taux de couverture fabriquerait des variantes composites incohérentes (« effet Frankenstein ») et détournerait Visions France de sa méthode par principes premiers. Les scripts déterministes en V3 servent exclusivement à : (1) extraire et versionner les paquets de mesures, (2) contrôler les incompatibilités non compensables et l'analyse de sensibilité, et (3) fournir un **outil d'aide au diagnostic** soumis à l'arbitrage humain — **jamais une boîte noire qui décide l'ouverture d'une variante**.

### 3.2 Le protocole opérationnel V3-0 (4 étapes auditables)

#### Étape 1 · Extraction déterministe, codage structuré et contrôle anti-reconnaissance
Distinction nette entre **extraction déterministe** (`scripts/audit_hors_spectre_v3.py`, 0 token LLM) et **qualification sémantique** (coût tracé séparément) :
- Chaque mesure des 180 fiches reçoit un **identifiant stable**, sa source, son unité d'analyse et un **codage structuré versionné avant qualification** séparant : *finalité*, *instrument* (en distinguant explicitement `investissement_public` et `monopole_public`), *cible/assiette*, *règle de décision*, *échelle/calibrage* et *contraintes juridiques*. Toute information absente de la source est codée explicitement `inconnu` (jamais imputée).
- **Protocole anti-biais en 5 contrôles** (l'anonymisation seule ne masquant pas les mesures-signatures comme un taux à 2 % au-delà de 100 M€, 14 tranches d'IR ou des EPR2) :
  1. Qualification initiale sur **mécanismes abstraits** dans un **contexte isolé neuf** (distinct de l'orchestrateur ayant lu les fiches nominatives) ;
  2. Seconde passe sur **paramètres exacts** après verrouillage de la première décision ;
  3. **Cas témoins** identiques présentés sous formulations variées et ordre aléatoire ;
  4. **Double évaluation indépendante** (inter-familles GPT + Gemini) sur **100 % des exclusions F3**, sur tous les désaccords et sur un échantillon stratifié des autres décisions ;
  5. Mesure des divergences de décision et de poids entre évaluateurs, avec **arbitrage humain motivé** (l'accord entre deux LLM est un indice de reproductibilité, non une preuve absolue d'impartialité).

#### Étape 2 · Exclusions et qualifications falsifiables (fin des étiquettes subjectives)
L'unité d'évaluation est **chaque mécanisme/mesure individuellement** (jamais un jugement global qualifiant une coalition de « patchwork »). Les expressions subjectives tolérées à tort par la regex `BIASED` (`pensée floue`, `pensée magique`, `sans colonne vertébrale`) sont **interdites** dans les fiches ; le motif repose sur une structure factuelle obligatoire :

| Qualification | Condition opératoire falsifiable | Preuve obligatoire consignée |
|---|---|---|
| **F1 · Hors-thème / Transversal** | Le levier relève principalement d'un autre thème $t'$ (en distinguant *propriété comptable du flux* et *rôle sectoriel de l'instrument* : une accise intégrée au bouclage d'une variante énergétique n'est pas renvoyée mécaniquement en `12`) | Identifiant `theme_id` cible, propriétaire comptable unique, ID commun de mesure |
| **F2 · Mécanisme indéterminable** | L'objet, l'assiette ou la règle de décision reste impossible à identifier après lecture de la source primaire *(ex. « La source consultée ne précise pas l'assiette du prélèvement »)* | Champ manquant exact + passage source cité |
| **F3-L · Contradiction logique ou comptable** | Contradiction formelle ou violation d'une identité comptable démontrée sur le même périmètre *(une absence de financement précisé n'est JAMAIS classée F3-L)* | Identité violée + calcul reproductible |
| **F3-P · Impossibilité physique** | Violation d'une contrainte physique, énergétique ou matérielle sous les hypothèses explicites | Contrainte, unité, horizon et source scientifique |
| **Incertitude empirique** *(hors exclusion F3)* | Effet plausible mais scientifiquement ou économiquement contesté | Hypothèses concurrentes + conditions de falsification |
| **Financement non précisé** *(hors exclusion F3)* | Dépense ou baisse de recette dont le financeur (emprunt, réallocation, prélèvement) n'est pas désigné | Mention factuelle sobre + blocage de la transférabilité budgétaire |
| **Obstacle juridique** *(hors exclusion F3)* | Réforme nécessitant révision constitutionnelle (art. 89), révision/dérogation de traité ou règlement UE (art. 288 TFUE) | Autorités compétentes, procédure, condition suspensive et repli |

Toute décision conserve sa justification, son passage source et la **condition explicite susceptible de la faire réviser**. Une information absente, insuffisante, contradictoire ou temporellement périmée ne constitue **jamais** une preuve d'incompatibilité ni un score nul implicite. L'audit d'impartialité publie tous les résultats des filtres avec leurs dénominateurs, ventilés par origine documentaire (`2027` vs `votes_declaratif` vs `2024_legislatives`) et par acteur, sans aucun quota.

#### Étape 3 · Séparation des trois contrats de proximité et verrou `comparabilite_budgetaire`
Le contrat JSON (`schemas/alignement_politique.schema.json`) sépare explicitement trois dimensions qui ne doivent plus jamais se confondre :
1. **Correspondance analytique / doctrinale** (`ponderation_variantes` + `hors_spectre_pct`, somme = `100 %`, combinaison **sous-convexe** $\sum \alpha_k \le 1$ avec reliquat explicite — jamais qualifiée abusivement de convexe si $\sum \alpha_k < 1$).
2. **Correspondance des mécanismes** (liste explicite des `mecanismes_concrets` réellement couverts vs absents).
3. **Transférabilité budgétaire démontrée** (`comparabilite_budgetaire`, nouvel objet obligatoire) :

```json
"comparabilite_budgetaire": {
  "statut": "comparable | partiellement_comparable | non_comparable | indeterminee",
  "mecanismes_couverts": [],
  "perimetre_identique": null,
  "financements_documentes": null,
  "calibrage_comparable": null,
  "justification": "Explication factuelle vérifiable."
}
```

**Règle d'accès au budget dans *Mon programme* (séparation comparabilité / disponibilité granulaire / réalisabilité juridique)** :
- Une variante classée `partiellement_comparable` **ne peut contribuer à aucun calcul budgétaire** tant que les flux admis ne sont pas identifiés, chiffrés séparément et réconciliés avec l'agrégat du manifeste (`manifest.json` ne portant aujourd'hui qu'un agrégat par variante, la décomposition inverse est mathématiquement impossible). En V3-0, **seul `comparabilite_budgetaire.statut === "comparable"`** autorise `chiffrage_interpole` (pour `hybride_pondere` ET `unique` entre 51 % et 99 %, couverture strictement $> 50\,\%$) **ainsi que** le chargement budgétaire intégral à 100 % (`wholeSelection()`, restauration et export compris).
- À défaut, le budget de la position est déclaré **indisponible** (`null` au sens JSON, jamais converti implicitement en zéro). Les simulations purement illustratives restent séparées du solde consolidé ; **`lr/06` et `rn/06` deviennent des cas de contrôle négatifs** vérifiant que des recettes absentes ne sont jamais importées.

#### Étape 4 · Aide au diagnostic d'irréductibilité (`scripts/optimize_v3_variants.py`) et porte Go/No-Go
L'outil de diagnostic travaille sur l'encodage versionné de l'Étape 1 avec **contraintes non compensables** (deux instruments juridiquement ou physiquement exclusifs ne peuvent jamais être combinés dans un même barycentre ni dans une même variante), une **distance explicite** et une **analyse de sensibilité**.
- Une candidature de **Niveau 2** exige : (1) un **arbitrage politico-philosophique irréductible** aux 4 variantes existantes et à leurs combinaisons admissibles, (2) une justification intellectuelle indépendante des partis, et (3) au moins un **contre-exemple discriminant**.
- **Arbitrage humain obligatoire** sur `synthese/v3/plan-extension-v3.json` avant toute rédaction (plafond `0` à `9` ajouts, max 2 sixièmes variantes).

### 3.3 Conception d'une variante de Niveau 2 : indépendance, porte juridique & test externe sur cas réservés
1. **Conception indépendante hors fiches partisanes** : `benchmark-voisins` (`--search`) + `architecte-variantes` reçoivent uniquement le **cahier des charges doctrinal abstrait** et les arbitrages manquants (jamais les JSON des partis) pour bâtir 3 à 5 mécanismes bouclés, gagnants/perdants, benchmarks comparables + 1 échec étranger et chiffrage `min/central/max`.
2. **Porte juridique multi-niveaux & dissociation des flux conditionnels** (`schemas/manifest.schema.json` étendu) : chaque contrainte juridique peut cumuler plusieurs niveaux normatifs distincts (articles 54, 55, 88-1 et 89 de la Constitution — en distinguant projet et proposition de révision —, loi organique/ordinaire, règlement/traité UE art. 288 TFUE), autorités compétentes, ordre des décisions, délais et scénario de repli (`si_echec`). **Règle comptable de suspension juridique** : tant que les conditions juridiques ne sont pas levées, le scénario applicable **exclut les rendements conditionnels et conserve les dépenses préparatoires inconditionnelles** (suspendre un agrégat global en le mettant à zéro effacerait à tort les coûts engagés) ; si la décomposition entre flux inconditionnels et conditionnels est impossible, le solde applicable est déclaré **indéterminé**, le scénario de réalisation intégrale demeurant présenté séparément.
3. **Crash-test, intégration isolée & jury `SOLID`** : `avocat-du-diable` → `redacteur-schema` (D1 `dossier.md` + D2 `manifest.json` `.tmp`, diff garantissant 0 modification de `variantes[:4]`) → `jury-editorial` (`xhigh`, lecture seule, contexte isolé).
4. **Test externe de pouvoir discriminant anti-contamination (cas réservés gelés)** : les cas réservés sont constitués et gelés **avant** conception ; `architecte-variantes` n'accède ni à leur contenu ni à leurs résultats détaillés avant le gel de la variante. Un évaluateur indépendant vérifie après rédaction que la variante (a) reconnaît les mécanismes ayant motivé son ouverture, (b) distingue les doctrines voisines, (c) rejette les contre-exemples abusifs, et (d) éclaire le lecteur. **Règle anti-fuite** : toute modification guidée par ces résultats entraîne le **déclassement immédiat** des cas concernés en corpus de diagnostic et impose une nouvelle validation indépendante (sans jamais ouvrir automatiquement un droit à créer une variante supplémentaire).

---

## 4. Chantier 2 · Contrats logiciels $N_t \in [4, 6]$, Registre `Dxxx`, Synthèse verticale & Publication fiable

### 4.1 Inventaire vérifié des verrous à adapter dès V3-0

| Zone / Fichiers exacts | Adaptation technique requise |
|---|---|
| **Schémas** · `schemas/manifest.schema.json` (`:93-96`, `:116`, `:120-124`, `:214-227`) & `schemas/alignement_politique.schema.json` (`:113-115`, `:145-155`, `:196-205`) | Passer `variantes` à `minItems: 4, maxItems: 6` ; harmoniser la regex d'ID entre les deux schémas ; aligner `mecanismes_concrets` sur `3–5` (ou documenter le plafond `6`) ; supporter des `niveaux_normatifs` multiples en `contraintes_juridiques` ; passer `ponderation_variantes.maxItems` à `6` ; ajouter `comparabilite_budgetaire` conditionnant `chiffrage_interpole` et le chargement `100 %` |
| **Registre persistant `Dxxx`** · `synthese/registre-dependances.json` *(nouveau)*, `scripts/audit_manifests.py:147-173`, `app/engine.py:142-165`, `app/data_loader.py:82-91` | **Supprimer les deux générateurs séquentiels parallèles** (`audit_manifests.py` et `app/engine.py`) ; initialiser le registre persistant append-only avec `D001`–`D113` gelés ; allouer `D114+` par clé métier stable (jamais par index de tableau), sans réattribution après retrait (conservation des tombes), et vérifier par **test de permutation** que changer l'ordre de parcours des thèmes ne provoque aucune renumérotation |
| **Validation & Cohérence** · `scripts/validate_manifests.py:268-276`, `scripts/validate_politique.py:74-107,199-205` | Aligner la tolérance de solde (`0,15 Md€` vs égalité exacte dans `audit_manifests.py`) ; passer `validate_politique.py` à `4..6` variantes ; lever la limite d'un seul `angles_morts` hors thèmes pilotes (pour accueillir plusieurs motifs factuels F2/financement) ; contrôler `comparabilite_budgetaire` ; ne plus considérer la regex `BIASED` (attention au faux positif `3/5`) comme seul garde-fou |
| **Chaîne de production & Synthèse** · `scripts/export_variantes_compact.py:20-25`, `pipeline_tools.py:107-133,186-188,288-297,470,565-577`, `run_synthese.py:55-68,132-158,172-177,465-467`, `codex_worker.py:344-392`, `dry_run_synthese.py:68-72,169-171`, `run_jury_v2.py:95-96`, `update_ventilation_bridge.py:32-79`, `aggregate_audit.py:261,357-360`, `macro_tables.py:184,311-326` | Étendre les sections Markdown `5.[2-7]`, prompts et schémas indexés par **identifiant de variante** (et non `A–D` fixes) ; retirer `run_phase_m1_wave.py` / `export_phase_m1_packets.py` / `build_phase_m1_plan.py` du chemin V3 ; **interdire la ventilation automatique 30/35/35** de `update_ventilation_bridge.py` sur les variantes V3 ; conserver les **4 programmes** et les **72 échéanciers `P1`–`P4`** dans `simulate_macro_trajectories.py:100-155` |
| **Compilation Web & ACP** · `web/scripts/build_data.py:118-132,157-162`, `web/scripts/political_data.py:53-66` | Accepter `4..6` variantes ; **faire échouer le build de production** si `political_data()` lève une erreur (interdire le fallback silencieux `{"unavailable": true}` en CI/prod) ; remplacer `axes.T.reshape(len(themes), 4, 2)` par `np.split` sur offsets cumulés et calcul des centres bloc par bloc ; vérifier l'identité exacte Python/TS |
| **Frontend React & CSS** · `web/src/political.ts`, `PoliticsContext.tsx:22-24`, `mix.ts:40-90`, `Panorama.tsx:41`, `Positions.tsx:53,105-130`, `ProximityMap.tsx:38`, `Reader.tsx:73-98`, `Cockpit.tsx:110`, `positions.css:12-22`, `reader.css:47` | Passer à `4..6` variantes et `'ABCDEF'` + ajouter les styles/couleurs contrastés WCAG AA des lettres `E`/`F` dans `positions.css` et les grilles 5–6 dans `reader.css` ; imposer égalité exacte et ordre des IDs dans `PoliticsContext.tsx` ; sécuriser l'extraction gagnants/payeurs/risques de `Reader.tsx` (sans exceptions codées par indice) ; adapter `mix.ts` et `Positions.tsx` au verrou `comparabilite_budgetaire` (y compris à 100 %) ; corriger le libellé « quatre réponses » de `Cockpit.tsx` |
| **Streamlit & Tests** · `app/readers.py:139-150`, `tests/test_app_engine.py`, `test_edition.py`, `test_simulate_macro_trajectories.py`, `test_audit_qualite.py`, `test_politique.py`, `test_contrats_phase0.py`, `web/tests/*.test.mjs`, `web/scripts/qa-political.mjs` | Adapter les colonnes de `app/readers.py` ; **séparer les tests de référence historique V2** (inventaires `vague_*`, `evaluation_dlf.json`, seuils `83 %`/`17 %`) des **tests de propriétés V3** sur jeux synthétiques `{4, 5, 6}` et édition active |

### 4.2 Séparation stricte des trois ensembles macro et intégration bidirectionnelle
1. **Trois périmètres distincts** :
   - *Catalogue des options* : $\sum_t N_t$ variantes (`72` à `81` max) ;
   - *Ventilation sectorielle (`ventilation-programmes.json`)* : 1 entrée explicite et documentée par variante publiée ;
   - *Échéanciers civils (`depenses_civiles`) et `simulation.priorites` (`modele-macro.json`)* : **strictement les $4 \times 18 = 72$ choix et les conditions activées des 4 scénarios `P1`–`P4`**. Tout éventuel échéancier des variantes libres est stocké dans un espace distinct.
2. **Interdépendances bidirectionnelles & test de faisabilité** :
   - Pour chaque variante V3 : enregistrer ses dépendances sortantes (`D114+`), classer la nouvelle variante dans toutes les `D001`–`D113` existantes qui ciblent son thème, mettre à jour `conflits`, `synergies`, `goulots_ressources` et les corrections selon les conventions existantes (**`SEC01`–`SEC05` / `DC01`–`DC02`**, et non `C008+`).
   - **Nouveau contrôle bloquant (`synthese_constraints.py`)** : vérifier pour chaque variante ajoutée qu'il existe **au moins une sélection complète compatible de 18 thèmes** la contenant (sinon publier explicitement son caractère conditionnel ou revoir son intégration).
   - **Faux prérequis (`mix.ts:52-90`)** : ne jamais supprimer les arêtes de prérequis à la compilation (`build_data.py`), qui restent indispensables aux sélections analytiques entières ; conserver le filtrage dynamique côté `mix.ts` / `engine.ts` / `Configurator.tsx`.

### 4.3 Empreintes à 4 niveaux, chaîne documentaire complète & déploiement Cloudflare
1. **Quatre empreintes distinctes** (`audit_manifests.py`, `check_synthese.py`, `run_synthese.py`) :
   - `corpus_sha256` (manifestes, taxonomie, calculs — bloquant pour la reproductibilité),
   - `governance_sha256` (`AGENTS.md`, `config/codex_routing.json` — traçabilité),
   - `execution_sha256` (prompts, scripts, modèles — contrôle la réutilisation des caches de `run_synthese.py` pour ne jamais réutiliser un travail produit sous d'anciennes consignes),
   - `publication_sha256` (cohérence atomique du lot diffusé).
2. **Chaîne d'audit complète exigée à chaque vague verticale** : `synthese/jury/<theme>.json` **et** `synthese/jury/synthese.json` (dès que la matrice ou la ventilation change) → `audit_deterministe.py` (URL actives) → `synthese/empreintes-audit.json` → `aggregate_audit.py` (`audit-qualite.json`, `rapport-audit.md`) → `macro_tables.py` (`registre-financement.md`).
3. **Déploiement Cloudflare reproductible & intégrité de publication** :
   - Clarifier et tester la cible unique retenue (**Cloudflare Workers Static Assets** via `web/wrangler.jsonc` `assets.directory = "./dist"` ou Cloudflare Pages), en vérifiant le pipeline distant complet (répertoire racine, commande de compilation et commande de déploiement, afin d'éviter une double compilation entre Workers Builds et `build.command` Wrangler) ;
   - Déclarer explicitement `numpy` dans `pyproject.toml`, **épingler les versions exactes de `numpy` et `jsonschema`** dans `web/scripts/build-cloudflare.sh`, supprimer les replis pip non reproductibles (`--break-system-packages`), et faire échouer le build sur toute empreinte incohérente, référence orpheline, population macro inexpliquée ou couche politique invalide (zéro repli silencieux).

---

## 5. Chantier 3 · Validation mathématique (ACP & Boussole), Re-projection politique & Ergonomie V3

### 5.1 Re-projection politique & vie du corpus 2027
- Conservation intégrale des `mesures_phares` et URL HTTP 200 sur les fiches `2027` ; mise à jour incrémentale des 40 fiches non-2027 (`33 votes_declaratif`, `7 2024_legislatives`) au fil des publications officielles.
- Séparation systématique dans le bilan de couverture (purement descriptif, sans cible forcée) entre : (a) thèmes doctrinalement comparables, (b) thèmes budgétairement transférables (`comparabilite_budgetaire`), (c) part des flux dont le financement est documenté, (d) comparaisons reposant sur $\ge 2$ thèmes communs, et (e) stabilité face à une perturbation raisonnable des poids.

### 5.2 Diagnostics ACP 2D, lisibilité de la Boussole et du Panorama
- **ACP 2D (`web/scripts/political_data.py`)** :
  - Publier pour chaque périmètre (global + 4 pôles × `all`/`2027`) : variance expliquée, inertie par thème et par type d'observation (`P1`–`P4` vs acteurs), couverture et **diagnostic de stabilité** (rapport $\sigma_2/\sigma_3$).
  - **Expérimentation obligatoire avant V3-4** : comparer l'ACP actuelle (où `P1`–`P4` portent 90 % de l'inertie) avec une **ACP calculée sur les acteurs avec `P1`–`P4` projetés en individus supplémentaires**, sur stabilité, distances préservées et lisibilité — sans normalisation automatique par nombre de variantes.
  - Tester sur jeux synthétiques : cardinalités mixtes `{4, 5, 6}`, nouvelles variantes à 0 %, sommets purs, barycentres, sélections lacunaires et identité exacte Python/TypeScript.
  - Ajouter un placement déterministe anti-collision des étiquettes et un zoom sur la zone dense centrale, en conservant coordonnées exactes et liste accessible équivalente.
- **Boussole & Panorama (`web/src/political.ts`, `Panorama.tsx`)** :
  - Conserver le recouvrement brut sans renormalisation, mais **afficher conjointement les masses couvertes et le nombre de paires/thèmes comparables** ;
  - Signaler explicitement une catégorie **« comparaison fragile »** lorsque le dénominateur ou la masse couverte est trop faible (ex. Europe avec 3 paires sur 45), et renommer les tris du Panorama en **« Recouvrement faible / élevé »** (au lieu de « Plus clivants / consensuels »).

---

## 6. Roadmap phasée V3 (5 phases étanches, intégration par vagues verticales)

Pour garantir un **build 100 % valide et publiable à chaque jalon**, aucune phase intermédiaire ne mélange manifestes V3 et synthèse V2 : toute ouverture de variante s'intègre **verticalement** (manifeste + registre `Dxxx` + matrice + ventilation + jury/empreintes).

| Phase | Objectif | Livrables principaux | Porte de sortie (« Done ») |
|---|---|---|---|
| **Phase V3-0 · Réconciliation de référence, Contrats & Protocole falsifiable** | Produire l'état de référence calculé automatiquement, arbitrer les 2 thèmes `A_RENFORCER` (`01`, `12`) et la synthèse macro, amender `AGENTS.md` §§ 4 & 6 et `DESIGN_SPEC.md`, livrer les contrats N-variantes, le registre `D001`–`D113`, `comparabilite_budgetaire` (avec `lr/06` & `rn/06` en contrôles négatifs), les 4 empreintes, le fail-fast Cloudflare et un pilote méthodologique restreint des Étapes 1–2 | État de référence versionné + `STATE.md`/`README.md` resynchronisés, registre `registre-dependances.json`, schémas & scripts V3-0 (§ 4.1–4.3), tests synthétiques `{4, 5, 6}`, `audit_hors_spectre_v3.py`, grille de qualification versionnée | Référence approuvée, zéro régression sur `pytest -q`, `npm test`, `npm run build` & `build:cf`, protocole F1–F3 falsifiable validé par **Go/No-Go humain** |
| **Phase V3-1 · Pilote Tri-Pôles complet (jusqu'à l'UI et aux budgets)** | Éprouver bout en bout les 3 risques majeurs sur 3 pôles distincts — **pilote recommandé** : `18-europe-politique-etrangere` *(candidat Niveau 2, rupture UE/internationale)*, `01-energie-climat` *(candidat Niveau 1 ou 2, tarifaire/physique)* et `06-travail-retraites` *(candidat Niveau 0, contrôle négatif d'interpolation & financements absents)* — le niveau définitif résultant du diagnostic sans forcer de Niveau 1 artificiel | Intégration verticale complète sur les 3 thèmes (manifestes si Niveau 2, `guide-correspondances.json` si Niveau 1, matrice bidirectionnelle, ventilation, `jury` sectoriel + synthèse, re-projection des 30 fiches avec `comparabilite_budgetaire`, test externe sur cas réservés, UI & budgets) | Thèmes pilote `SOLID`, faisabilité 18-thèmes vérifiée, `P1`–`P4` intacts, contre-audit d'impartialité inter-familles PASS, **arbitrage humain** sur erreurs d'attribution, doctrine et utilité |
| **Phase V3-2 · Qualification globale & Production par vagues verticales ($\le 3$ thèmes)** | Exécuter la qualification (Étapes 1–4) sur les 15 thèmes restants (en conservant les paquets versionnés pour ne jamais requalifier inutilement), valider le plan final (`0` à `9` ajouts max), puis produire les seuls thèmes Niveau 2 retenus par **vagues verticales de $\le 3$ thèmes** | `synthese/v3/plan-extension-v3.json` approuvé ; à chaque vague : dossiers/manifestes `SOLID`, test externe discriminant, registre `D114+`, matrice bidirectionnelle, ventilation, jurys & empreintes synchronisés | À chaque fin de vague : `validate_manifests.py --strict-all --strict-urls`, `check_synthese.py`, `passage_budgetaire.py`, `simulate_macro_trajectories.py`, `pytest -q` & `npm run build` 100 % PASS |
| **Phase V3-3 · Consolidation différentielle, Re-projection globale & Millésime 2027** | Finaliser la synthèse transversale (`synthese/jury/synthese.json` inclus), projeter les fiches politiques restantes avec `comparabilite_budgetaire`, actualiser les fiches non-2027 disponibles et régénérer l'audit qualité complet | `matrice-dependances.json`, `ventilation-programmes.json`, `modele-macro.json`, `politique/alignements/*.json`, `politique/guide-correspondances.json`, `empreintes-audit.json`, `audit-qualite.json` | Contrôles de symétrie à précision documentaire comparable, cohérence juridique, transférabilité budgétaire, `validate_politique.py --full --check-http` & non-régression `P1`–`P4` 100 % PASS |
| **Phase V3-4 · Stabilisation ergonomique, Contrôle ACP & Recette Cloudflare V3** | Finaliser l'UI 4–6 variantes (`positions.css` E/F, `reader.css`, `Reader.tsx`), trancher l'ACP (acteurs + `P1`–`P4` supplémentaires vs actuelle) et les labels Panorama/Boussole, exécuter la recette Playwright et Cloudflare, puis synchroniser la documentation racine | UI `web/` complète, diagnostics ACP publiés, tests unitaires & QA Playwright (1440×900, 390×844, clair/sombre, zoom 200 %), build Cloudflare vérifié (`wrangler.jsonc` / `build-cloudflare.sh`), `sync-docs-phase` | `npm test`, `npm run build`, `npm run build:cf`, `npm run qa`, `qa-visuelle` PASS, `jury-editorial` `SOLID`, publication complète vérifiée avec réserves résiduelles explicitement déclarées |

---

## 7. Architecture multi-agents, alignement `codex_routing.json` & maîtrise effective des coûts

Avant l'exécution de V3-1, synchroniser explicitement `config/codex_routing.json`, `.codex/agents/*.toml` et `.agents/agents/*.md` (`architecte-variantes.md` et `redacteur-schema.md` passés à 4–6 variantes ; ajout formel des profils `analyste-alignement` et `collecteur-programme` ; harmonisation de la politique d'escalade entre `escalate_after_validation_failures: 2` et le plafond de 1 passe corrective avant escalade explicite) :

| Rôle / Tâche V3 | Modèle & effort effectif (`codex_routing.json`) | Isolement & usage strict |
|---|---|---|
| **Orchestrateur / Arbitrages macro & Go/No-Go** | `gpt-6.3-astra` / **`high`** | Pilotage de phase, arbitrages interdépendances/macro ; **jamais utilisé comme évaluateur aveugle** dès qu'il a consulté des fiches nominatives |
| **Évaluateurs aveugles (Étapes 1–2) & Critique (`avocat-du-diable`)** | `gpt-6.3-astra` / **`high`** (aligné sur `roles.critique`) | **Contexte neuf isolé sans identités partisanes** pour la qualification abstraite et F1–F3 ; crash-test contradictoire des variantes Niveau 2 |
| **Jury indépendant (`jury-editorial`)** | `gpt-6.3-astra` / **`xhigh`** (lecture seule, contexte isolé) | Validation `SOLID` des thèmes Niveau 2, de `synthese/jury/synthese.json` et relecture finale UI V3 (sans lecture des anciens jurys) |
| **Conception de variantes (`architecte-variantes`), Rédaction D1 & Re-projection (`analyste-alignement`)** | `gpt-6.2-astra` / **`high`** | Conception hors partis (Étape 3.3), rédaction D1, re-projection politique avec `comparabilite_budgetaire` |
| **Code, scripts, collecte, D2 JSON & Frontend** | `gpt-6.2-sol` / **`medium`** | Scripts Python déterministes, `benchmark-voisins` (`--search`), `collecteur-programme`, D2 JSON, `dev-frontend` (sous-tâches < 100 K contexte) |
| **QA Visuelle Playwright (`qa-visuelle`)** | `gpt-6.1-terra` / **`medium`** | 2–4 captures ciblées par passe (1440×900 & 390×844, clair/sombre) |
| **Extraction / Contrôles mécaniques & Journal (`journal-phase`)** | `gpt-6-luna` / **`low`** | Contrôles de format/symétrie, journal en fin de vague uniquement |
| **Contre-audit inter-familles & Sync docs** | `Gemini Neon` (`Medium`/`High`) · `Gemini Helium` (`Medium` pour `sync-docs-phase`) | Double évaluation indépendante de 100 % des F3, des désaccords et d'un échantillon stratifié (sur paquets JSON compacts) ; synchronisation documentaire finale |

### Contrôles effectifs de coût et de parallélisme
1. **Concurrence alignée sur le routeur** : respecter `max_concurrency: 2` dans `config/codex_routing.json` pour les workers lourds Codex (ne pas lancer 6 workers lourds simultanés).
2. **Zéro requalification redondante** : les qualifications sont persistées dans des **paquets versionnés par mesure et par thème** dès V3-0/V3-2 ; une nouvelle passe n'est déclenchée qu'en cas de modification des preuves, du référentiel, des règles de qualification ou de désaccord documenté.
3. **Comptabilité de coûts ventilée** : suivre séparément les tokens consommés en *extraction*, *qualification*, *arbitrage*, *rédaction*, *jury* et *reprises*.
4. **Hygiène de publication** : vagues verticales de $\le 3$ thèmes maximum, **1 session = 1 phase ou vague claire**, `npm run build` et `npm run build:cf` vérifiés (avec fail-fast sur `political.json`) à chaque jalon.
