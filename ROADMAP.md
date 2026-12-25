# Vision France V3 · Roadmap, Méthode d'Intégration Philosophique & Architecture Multi-Agents

> **Statut** : feuille de route V3 auditée et consolidée (aucune implémentation V3 démarrée).  
> **Point de départ** : **Vision France V2 livrée, validée et fusionnée sur `main`** (`eddd701`, consignée dans [HISTORIQUE.md](HISTORIQUE.md), [STATE.md](STATE.md), [README.md](README.md) et [TECHNICAL.md](TECHNICAL.md)) ; développement V3 isolé sur la branche `feat/v3-extension-spectre`.  
> **Socle acquis** : 18 dossiers `SOLID`, 72 variantes conçues par principes premiers, 4 scénarios `P1`–`P4`, 1 139 interdépendances, trajectoires macro 2027–2032, couche `politique/` (10 acteurs × 18 thèmes = 180 fiches, 551 mesures, 207 URL HTTP 200), interface V2 complète (navigation 4+1, Panorama 18×10, Carte 2D ACP, Mixage, Boussole sans renormalisation).

---

## 0. Boussole philosophique de la V3 : les programmes se projettent dans les visions, jamais l'inverse

Vision France **n'est pas et ne doit pas devenir un site d'analyse ou de compilation des programmes électoraux**. Par construction ([AGENTS.md](AGENTS.md) § 1), le corpus part de **visions politico-philosophiques cohérentes** déduites par principes premiers (incitations économiques, démographie, physique/énergie, capacités administratives, droit), puis regarde **comment les offres partisanes réelles s'intègrent — ou non — dans cet espace de visions**.

Toute la difficulté de la V3 consiste donc à **résoudre le hors-spectre artificiel sans dénaturer ni faire exploser le corpus existant** :
1. **Ne pas multiplier les variantes proches** : passer à 8 ou 10 variantes par thème noierait le lecteur dans des nuances partisanes et détruirait la clarté des arbitrages de société. La majorité des thèmes a vocation à **rester à 4 variantes** (et le plafond absolu est fixé à **5 variantes, exceptionnellement 6** sur un très petit nombre de thèmes multipolaires).
2. **Exploiter d'abord la géométrie des variantes existantes (familles philosophiques & combinaisons `hybride_pondere`)** : avant d'imaginer une nouvelle variante, vérifier si une position partisane relève d'une **combinaison pondérée de 2 ou 3 variantes existantes** ou d'une variante existante exprimée via un sous-instrument voisin.
3. **Assumer qu'une part substantielle des propositions partisanes reste hors-spectre** : il n'y a **aucun objectif chiffré de réduction à tout prix de `hors_spectre_pct`**. Une proposition incohérente au regard de la logique/science empirique, ou une position partisane floue/hétéroclite sans colonne vertébrale doctrinale, **doit rester telle quelle hors-spectre** — à condition d'appliquer ces filtres avec une **symétrie et une impartialité absolues** entre les 10 acteurs.

---

## 1. Diagnostic factuel post-V2 : cinq constats structurels mesurés

L'exploitation statistique et technique des 180 fiches politiques (`politique/alignements/*.json`), des schémas et du code V2 met en évidence **cinq constats structurels** :

### 1.1 Un hors-spectre mesuré à 85,2 % qui mélange vrais angles morts doctrinaux, rigidité de rattachement et hors-spectre légitime
| Indicateur mesuré sur les 180 fiches et 72 variantes V2 | Valeur | Lecture critique pour la V3 |
|---|---:|---|
| Moyenne de `hors_spectre_pct` | **85,2 %** | Chiffre gonflé par le matching micro-instrumental strict ($1/M$ mot-à-mot) |
| Fiches avec `hors_spectre_pct >= 50 %` | **177 / 180** (98,3 %) | Seules 3 fiches dépassent 50 % de couverture (`lr/06`, `nouvelle-energie/02`, `rn/06`) |
| Fiches en mode `hors_spectre` (100 %) | **75 / 180** (41,7 %) | Exclues de la Boussole ; mêle vraies doctrines absentes et catalogues partisans flous |
| Fiches en mode `hybride_pondere` ($\ge 2$ variantes) | **23 / 180** (12,8 %) | **Sous-exploitation manifeste des combinaisons** de variantes existantes (82 `unique`, 75 `hors_spectre`) |
| Fiches avec `chiffrage_interpole` actif | **1 / 180** | Le solde budgétaire reste indisponible sur presque tous les mixages partisans |
| Variantes existantes à **0 % de poids cumulé** chez les 10 acteurs | **18 / 72** (25,0 %) | Sur **6 thèmes** (`01`, `09`, `10`, `14`, `16`, `18`), seules **2 variantes sur 4** captent des poids |

**Neuf thèmes dépassent 87 % de part hors-spectre moyenne** : `18-europe-politique-etrangere` (95,2 %), `14-numerique-ia` (92,8 %), `07-education-recherche` (92,7 %), `03-defense-armee` (91,6 %), `16-institutions-decentralisation` (89,9 %), `05-logement-urbanisme` (89,4 %), `01-energie-climat` (89,2 %), `15-culture-tourisme-amenagement` (88,2 %) et `04-transports-mobilites` (87,5 %).

**Trois conclusions directrices** :
1. **Sanctuariser les 18 variantes à 0 % d'usage partisan** (`dividende-climatique`, `choc-offre-georgiste`, `route-tarifee`, `courtes-peines-milieu-ouvert`, etc.) : issues de la littérature scientifique et des benchmarks étrangers ([AGENTS.md](AGENTS.md) §§ 2–3), elles représentent précisément les options structurantes que la compétition électorale française délaisse. **Aucune variante V1/V2 ne sera supprimée ni affadie pour coller aux partis.**
2. **Corriger l'effet de loupe du matching V2** : en V2, chaque fiche pèse équipondérément ses 2 à 4 `mesures_phares` et n'accorde un poids que lorsque le *sous-instrument exact* figure dans `mecanismes_concrets`. Ainsi, un parti portant clairement une philosophie de justice fiscale patrimoniale ou de consolidation de la dépense publique — ou combinant deux variantes existantes — se retrouve à 75–85 % `hors_spectre` dès qu'il utilise un barème ou un levier adjacent.
3. **Distinguer cinq causes hétérogènes derrière le 85,2 %** :
   - *(a) Combinaison ou variante philosophique déjà présente* mais non reconnue par excès de littéralisme instrumental → **à absorber par `hybride_pondere` ou clarification mineure à iso-modèle (0 nouvelle variante)** ;
   - *(b) Mesure transversale relevant d'un autre thème $t'$ de `taxonomy.json`* (ex. TVA/accises énergie en `01` vs `12-fiscalite`, visas/APD en `18` vs `17-immigration`) → **zéro duplication sur $t$ (risque de double compte SEC 2010), renvoi croisé** ;
   - *(c) Pensée partisane floue, vœu pieux ou agrégat électoral sans ligne directrice* → **maintien hors-spectre assumé** ;
   - *(d) Proposition sans fondement logique, physique, juridique ou empirique justifiable* → **maintien hors-spectre assumé** ;
   - *(e) Vraie école politico-philosophique structurante absente de l'enveloppe des 4 variantes* (ex. souverainisme / primauté constitutionnelle nationale ou non-alignement militaire en Europe-Défense ; monopole public à tarifs administrés hors marché UE en Énergie ; moratoire / préférence nationale par révision constitutionnelle en Immigration) → **seul cas justifiant l'ouverture d'une 5e (très exceptionnellement 6e) variante**.

### 1.2 Un angle mort contractuel qui bloque le chiffrage interpolé sur `mode: "unique"` entre 51 % et 99 %
Sur les 3 fiches V2 dépassant 50 % de couverture, seule `nouvelle-energie/02` (hybride `50 % + 17 % = 67 %`) dispose d'un `chiffrage_interpole`. Les deux autres — `lr/06` (`63 %` `unique`) et `rn/06` (`67 %` `unique`) — tombent dans une **zone morte du contrat V2** : `wholeSelection()` refuse à juste titre de charger 100 % du budget sous 100 %, mais `schemas/alignement_politique.schema.json` et `interpolation()` (`web/src/political.ts`) interdisent `chiffrage_interpole` dès que `mode === "unique"`. Un parti rattaché à 55 % sur deux variantes est chiffré, mais un parti rattaché à **80 % sur une seule variante** affiche « Solde indisponible ».

### 1.3 Verrous « 4 variantes / 72 options / `'ABCD'` » et deux pièges critiques en cardinalité variable $N_t \in \{4, 5, 6\}$
Outre les assertions `== 4`, `== 72` et `'ABCD'[i]` recensées en § 4.1, deux mécanismes cassent dès que certains thèmes restent à 4 variantes pendant que d'autres passent à 5 ou 6 :
1. **Crash NumPy de l'ACP 2D (`web/scripts/political_data.py`)** : `axes.T.reshape(len(themes), 4, 2)` et `(np.asarray(means)[:, :, None] * coefficients)` exigent une forme rectangulaire homogène $18 \times 4$ et lèvent une `ValueError` sur des blocs thématiques de tailles mixtes $\{4, 5, 6\}$.
2. **Renumérotation en cascade de `D001..D105` (`scripts/audit_manifests.py`)** : l'attribution séquentielle en une seule passe (`01` → `18`) décalerait tous les identifiants `Dxxx` des thèmes suivants dès l'ajout d'une dépendance bloquante sur une 5e variante en amont, cassant `P1`–`P4` dans `scenarios-globaux.json` et `registre-financement.md`.

### 1.4 Quarante fiches politiques en attente de millésime 2027 officiel
Sur 180 fiches : **140** sont en millésime `2027` (77,8 %), **33** en `votes_declaratif` (18,3 %) et **7** en `2024_legislatives` (3,9 %), à actualiser incrémentalement au fil des publications officielles de campagne.

### 1.5 Empreintes couplées, densité centrale de la Carte 2D et sobriété Cloudflare Pages
1. **Couplage des empreintes (`check_synthese.py`, `run_synthese.py`, `empreintes-audit.json`)** : modifier `AGENTS.md` invalide `_input_audit.json`, et toute retouche d'un thème impose de resynchroniser `jury/<theme>.json` → `audit_deterministe.py` → `empreintes-audit.json` → `aggregate_audit.py`.
2. **Densité au centre de la Carte 2D** *(réserve mineure QA Phase 3)* : l'utilisation accrue des combinaisons `hybride_pondere` et de quelques variantes nouvelles étalera les points aujourd'hui écrasés à l'origine, à compléter par un placement anti-collision / zoom contrôlé.
3. **Invariant Cloudflare Pages (`web/scripts/build-cloudflare.sh`)** : `build_data.py` doit compiler uniquement avec Python standard + `numpy` + `jsonschema`.

---

## 2. Cap produit V3 : sobriété du corpus, symétrie absolue et rétro-compatibilité

### Trois règles d'or de gouvernance éditoriale V3
1. **Hiérarchie stricte d'intervention en 3 niveaux par thème (parcimonie maximale)** :
   - **Niveau 0 · Zéro retouche du dossier/manifeste *(cible : majorité des thèmes, ~10 à 13 / 18)*** : les 4 variantes existantes suffisent ; l'amélioration passe uniquement par la projection sur les **combinaisons `hybride_pondere`** de variantes existantes et les filtres de hors-spectre assumé.
   - **Niveau 1 · Élargissement léger de formulation à iso-modèle *(~2 à 4 thèmes)*** : clarifier la portée philosophique (`vision_directrice` / sous-instruments équivalents dans `dossier.md`) d'une variante existante trop étroitement rédigée, **sous contrainte stricte d'invariance** de son `id`, de son chiffrage `min/central/max`, de ses `dependances_entrantes` et de `P1`–`P4`. *(Si le budget ou les dépendances doivent changer, le Niveau 1 est interdit.)*
   - **Niveau 2 · Ajout d'une 5e variante, très exceptionnellement 6e *(~4 à 7 thèmes, budget global sobre de +5 à +12 variantes sur tout le site, soit 77 à 84 variantes au total)*** : réservé aux vraies visions politico-philosophiques cohérentes et irréductibles à toute combinaison convexe des 4 variantes existantes.
2. **Neutralité et symétrie de traitement à l'aveugle** : les filtres d'exclusion (proposition non justifiable scientifiquement/logiquement ou pensée partisane floue) comportent une part irréductible d'appréciation ; ils ne sont légitimes que s'ils sont appliqués **sur énoncés anonymisés et abstraits**, selon des **critères falsifiables identiques pour les 10 acteurs**, vérifiés par contre-audit croisé GPT + Gemini, et formulés dans un **registre factuel sobre** (aucun adjectif disqualifiant, respect strict du validateur lexical `validate_politique.py`).
3. **Invariance bit-à-bit du socle macro V1/V2** : les 72 variantes existantes, `D001..D105` et les trajectoires 2027–2032 de `P1`–`P4` restent intacts.

---

## 3. Chantier 1 · Méthode en 4 étapes : Qualification philosophique, Filtres symétriques, Combinaisons existantes & Ouverture parcimonieuse

### 3.1 Pourquoi un algorithme purement mathématique échoue seul — et où placer l'outil formel
Un *clustering* automatique ou une maximisation brute de couverture sur les 551 mesures partisanes produirait l'inverse de l'objectif de Vision France : il fabriquerait des « variantes Frankenstein » collant des slogans populaires incompatibles, dupliquerait la fiscalité générale dans les thèmes sectoriels et pousserait à créer 8–10 variantes par thème pour épouser les programmes.

À l'inverse, **une approche en entonnoir (qualification philosophique $\to$ filtrage symétrique à l'aveugle $\to$ projection barycentrique sur les 4 variantes existantes $\to$ test géométrique d'irréductibilité)** utilise le formalisme mathématique à sa juste place : **vérifier si une vision candidate est déjà engendrée par la combinaison des variantes existantes, et sélectionner avec parcimonie les seules visions réellement orthogonales**.

### 3.2 Le protocole opérationnel V3-0 (4 étapes reproductibles)

#### Étape 1 · Anonymisation abstraite et qualification par descripteurs politico-philosophiques
Un script (`scripts/audit_hors_spectre_v3.py`, 0 token LLM) extrait par thème les 4 variantes existantes et l'ensemble des propositions partisanes. Pour neutraliser à la fois le biais partisan direct et la « dé-anonymisation implicite » des mesures-signatures (ex. nom propre d'une taxe ou slogan connu), un pré-traitement reformule chaque mesure en **mécanisme générique abstrait** (objet, instrument, assiette/cible, règle de décision) sans `acteur_id`.

En contexte isolé par thème, chaque mécanisme abstrait — ainsi que chacune des 4 variantes existantes — est qualifié par un **vecteur de descripteurs philosophiques neutres** propres au thème (3 dimensions structurantes hors axe droite/gauche, reprises d'[AGENTS.md](AGENTS.md) § 4, par ex. : *logique d'action* `[prix_incitation | norme_interdiction | investissement_monopole_public | transfert_assurance]`, *échelle de souveraineté* `[intégration_UE | subsidiarité_coopération | primauté_nationale | décentralisation_locale]`, *philosophie allocative* `[universel | ciblé_sous_conditions | contributif_capitalisation | sobriété_rationnement]`). Ce regroupement par qualificatifs fait émerger les **familles de visions** plutôt qu'une poussière de mesures.

#### Étape 2 · Passage aux trois filtres d'exclusion symétriques (hors-spectre légitime et assumé)
Avant toute tentative de rattachement élargi ou de création de variante, chaque proposition ou position d'acteur passe **à l'aveugle** devant trois filtres objectifs. Tout ce qui est retenu par un filtre **n'entraîne aucune modification des variantes Vision France** :

| Filtre symétrique | Critère falsifiable (identique pour les 10 acteurs) | Traitement dans Vision France |
|---|---|---|
| **F1 · Hors-thème / Transversal** | L'instrument principal relève d'un autre thème $t'$ de `taxonomy.json` (ex. TVA/accises générales en `12`, politique des visas en `17`) | **Exclu de la création sur $t$** (zéro double compte SEC 2010) ; renvoi factuel vers $t'$ dans `divergences_et_hors_spectre` |
| **F2 · Pensée floue, indécise ou agrégat sans vision** | La position sur le thème juxtapose des mesures ponctuelles hétéroclites sans mécanisme directeur, reste purement déclarative/contradictoire, ou ne tranche aucun arbitrage | **Laissé tel quel hors-spectre** (ou rattachement partiel minimal) : aucun effort artificiel pour « reconstruire » une doctrine que l'acteur n'a pas formulée ; constat factuel sobre dans `angles_morts` |
| **F3 · Absence de justification logique, physique ou empirique** | La proposition viole une identité comptable, physique/énergétique ou un mécanisme causal élémentaire sans levier de bouclage, ou contredit frontalement l'état établi des connaissances ([AGENTS.md](AGENTS.md) § 2 niveau 1) sans hypothèse alternative testable | **Maintenu hors-spectre assumé** ; aucune variante Vision France ne peut reposer sur une prémisse logiquement ou scientifiquement invalide |

> **Garde-fou crucial d'impartialité sur le filtre F3 (distinction radicalité $\neq$ inconsistance)** : une vision politique **radicale ou hétérodoxe** qui implique une révision constitutionnelle, la dénonciation d'un traité européen, un changement profond de régime de propriété ou un coût transitoire élevé **n'est JAMAIS exclue par F3** dès lors que sa chaîne causale est explicite et que ses coûts, contraintes juridiques et perdants sont assumables dans le cadre du crash-test `avocat-du-diable`. F3 ne filtre que l'incohérence logique/physique (« pensée magique » sans mécanisme), jamais une préférence normative tranchée ([AGENTS.md](AGENTS.md) § 2 niveau 3).

#### Étape 3 · Projection prioritaire sur les combinaisons de variantes existantes (`hybride_pondere`)
Pour toutes les propositions cohérentes ayant franchi F1–F3, on teste d'abord leur **décomposabilité dans le simplexe des 4 variantes existantes** $V_t^{(0)} = \{v_1, v_2, v_3, v_4\}$ :
- Si la philosophie et la famille fonctionnelle d'instruments d'un acteur correspondent à une variante existante $v_k$ ou à une **combinaison convexe $\sum_{k=1}^4 \alpha_k v_k$ (`hybride_pondere`)** ($\sum \alpha_k \le 100\,\%$), la position est rattachée à cette variante ou combinaison existante (**Niveau 0**, ou **Niveau 1** si une légère clarification textuelle à iso-budget suffit).
- **Garde-fou d'échelle budgétaire sur le rattachement par famille philosophique** : rattacher un acteur à `40 % A + 30 % C` au titre de la convergence de vision et de famille d'instruments impose de vérifier la **commensurabilité des ordres de grandeur**. Si l'acteur partage la philosophie et le levier d'une variante mais propose un calibrage budgétaire radicalement différent (ex. $\times 3$), l'écart de calibrage est explicitement signalé dans `divergences_et_hors_spectre` à côté de la mention légale du `chiffrage_interpole` (*« Estimation pondérée à partir des variantes Vision France, hors mesures non couvertes »*), et le chiffrage publié par le parti reste affiché séparément.

#### Étape 4 · Test d'irréductibilité et sélection combinatoire parcimonieuse des rares nouvelles variantes (`scripts/optimize_v3_variants.py`)
Ce n'est que sur le **résidu irréductible** (les familles philosophiques cohérentes ayant franchi F1–F3 **et** situées hors de l'enveloppe convexe des 4 variantes existantes) qu'un script déterministe léger évalue l'opportunité d'ouvrir $k_t \in \{0, 1\}$ (exceptionnellement $2$) nouvelle(s) variante(s) sous budget global strict $K_{\max} \in [5, 12]$ sur l'ensemble des 18 thèmes :
- Chaque vision candidate $S$ doit former un **noyau cohérent sans conflit interne** ($C_{i,j} = 0$ entre ses mécanismes sur le plan incitatif, physique et juridique) et pouvoir s'incarner en **3 à 5 mécanismes concrets** indépendamment de tout parti.
- **Critère d'ouverture très sélectif** : une 5e variante n'est proposée au Go/No-Go humain que si elle incarne **une école politico-philosophique majeure du débat français/européen réellement absente des 4 axes du thème** (orthogonalité doctrinale) **ET** permet d'éclairer au moins un pôle structurant du paysage 2027 sans doublonner un autre thème. Une 6e variante reste l'exception absolue (au plus 1 à 2 thèmes sur 18 si deux écoles antagonistes irréductibles manquent simultanément, ex. `18-europe-politique-etrangere`).
- **Porte Go/No-Go humaine** sur `synthese/v3/plan-extension-v3.json` (classant les 18 thèmes en Niveau 0 / Niveau 1 / Niveau 2 + audit d'impartialité des filtres F1–F3) avant toute rédaction.

### 3.3 Pipeline de conception d'une variante de Niveau 2 (« Vision d'abord, partis ensuite »)
Lorsqu'une 5e (ou 6e) variante est validée au Go/No-Go sur un thème :
1. **Conception abstraite hors partis** : `benchmark-voisins` (`--search`) + `architecte-variantes` construisent la variante **à partir de la doctrine philosophique et des précédents internationaux** (succès + 1 échec étranger documenté + transposabilité France, 3–5 mécanismes bouclés, gagnants/perdants, chiffrage `min/central/max`), **sans copier le programme d'un parti**.
2. **Crash-test & intégration isolée** : `avocat-du-diable` (résumé structuré mis à jour dans `notes/04_critique.md`) → `redacteur-schema` (D1 `dossier.md` + D2 `manifest.json` par écriture atomique `.tmp`, **diff déterministe garantissant 0 modification sur `variantes[:4]`**) → `jury-editorial` (`xhigh`, contexte isolé, verdict **`SOLID`** requis).
3. **Projection a posteriori des partis** : ce n'est qu'**une fois la variante analytique figée et validée `SOLID`** que `analyste-alignement` projette les 10 acteurs sur l'espace des variantes du thème.

---

## 4. Chantier 2 · Contrats $N_t \in [4, 6]$, Stabilité `D001..D105`, Synthèse différentielle & Empreintes

### 4.1 Levée exhaustive du verrou « 4 variantes / 72 options / `'ABCD'` » et correction du chiffrage `unique`
Même avec une majorité de thèmes restant à 4 variantes, toute l'architecture doit supporter proprement une cardinalité **hétérogène** $N_t \in \{4, 5, 6\}$ par thème :

| Composant | Évolution V3-0 requise |
|---|---|
| `schemas/manifest.schema.json` | `variantes`: passer à `minItems: 4, maxItems: 6` |
| `schemas/alignement_politique.schema.json` | `ponderation_variantes.maxItems`: `4` → `6` ; **corriger `allOf` de `chiffrage_interpole`** pour l'exiger dès que `hors_spectre_pct <= 49` en `hybride_pondere` **OU** `1 <= hors_spectre_pct <= 49` en `mode: "unique"` (en gardant `null` pour `unique` à `100 %` où `wholeSelection()` charge déjà le budget exact) |
| `scripts/audit_manifests.py` | Autoriser `4 <= len(manifest["variantes"]) <= 6` ; **numéroter `dependances_bloquantes` en deux passes** : Passe 1 sur `variantes[:4]` (figeant `D001..D105`), Passe 2 sur `variantes[4:]` (allouant `D106+` sans décalage) |
| `scripts/validate_manifests.py` & `scripts/validate_politique.py` | Autoriser 4 à 6 variantes par thème ; vérifier `chiffrage_interpole` sur `unique` 51–99 % comme sur `hybride_pondere` > 50 % ; conserver le filtre lexical anti-biais `BIASED` |
| `scripts/simulate_macro_trajectories.py` | Remplacer `len(keys) == 72` par l'égalité stricte d'ensemble `keys.keys() == expected.keys()` sur toutes les variantes publiées |
| `scripts/export_variantes_compact.py`, `pipeline_tools.py`, `run_synthese.py`, `dry_run_synthese.py`, `aggregate_audit.py`, `macro_tables.py` | Remplacer les assertions `== 4` / `== 72`, les chaînes figées `"72 options"` / `"72 choix"` et `zip("ABCD", ...)` par des bornes dynamiques et l'alphabet `"ABCDEF"[:len(ids)]` |
| `web/scripts/political_data.py` & `web/scripts/build_data.py` | **Corriger le crash NumPy en cardinalité hétérogène** : remplacer `axes.T.reshape(len(themes), 4, 2)` par un découpage par offsets cumulés `np.split(axes.T, offsets)` et calculer `lower`, `upper` et `centers[tid]` bloc par bloc |
| `web/src/political.ts` | Autoriser `4 <= ids.length <= 6`, `Object.keys(axes).length === data.variants[id].length`, et étendre `interpolation()` à `mode === 'unique'` lorsque `1 <= hors_spectre_pct <= 49` |
| `web/src/Panorama.tsx`, `Positions.tsx`, `ProximityMap.tsx` | Remplacer `'ABCD'[i]` par `'ABCDEF'[i]` (cohérent avec `String.fromCharCode(65 + index)` dans `Reader.tsx`) |
| `app/` (Streamlit) & `tests/` + `web/tests/` | Maintenir la compatibilité de `app/engine.py` et `app/streamlit_app.py` ; adapter les assertions fixes `72` / `4` et ajouter des tests dédiés à cardinalité mixte `{4, 5, 6}` et à `unique` 51–99 % |

### 4.2 Mise à jour différentielle et bidirectionnelle de `synthese/` (sans casser `P1`–`P4`)
Sur les seuls thèmes de **Niveau 2** (+5 à +12 nouvelles variantes au total, surface de modification très contenue) :
- **Interdépendances bidirectionnelles (`auditeur-interdependances` + `check_matrix`)** :
  1. *Sens sortant* : instruire les nouvelles dépendances bloquantes `D106+` émises par les variantes V3.
  2. *Sens entrant (exigence bloquante de `check_synthese.py`)* : dans chacune des dépendances existantes `D001..D105` ciblant un thème enrichi, classer `v_5` (et éventuelle `v_6`) dans `compatibles`, `sous_conditions` ou `incompatibles` pour préserver la partition complète de `domains[target]`.
  3. Compléter `conflits`, `synergies` et `goulots_ressources` pour les seules paires touchant une nouvelle variante.
- **Doubles comptes (`C0xx`) et ventilation (`passage_budgetaire.py`)** : ajouter la ventilation et l'échéancier 2028–2032 des nouvelles variantes dans `ventilation-programmes.json` et `modele-macro.json` (`depenses_civiles`), ainsi que les éventuelles règles `C008+` détectées via `assiettes_partagees` pour le configurateur libre.
- **Non-régression stricte `P1`–`P4`** : résultats bit-à-bit identiques sur `simulate_macro_trajectories.py`, `passage_budgetaire.py` et `macro_tables.py`.

### 4.3 Découplage des empreintes, chaîne d'audit documentaire & invariant Cloudflare
1. **Séparation `corpus_sha256` vs `governance_sha256`** dans `audit_manifests.py`, `check_synthese.py` et `run_synthese.py` : `AGENTS.md` et `config/codex_routing.json` passent dans `governance_sha256` (informatif) et n'invalident plus la synthèse macro.
2. **Resynchronisation de l'audit qualité** : sur tout thème de Niveau 1 ou 2, mettre à jour dans l'ordre `synthese/jury/<theme_id>.json` → `audit_deterministe.py` (nouvelles URL) → `synthese/empreintes-audit.json` → `aggregate_audit.py` pour compiler `build_data.py` en statut `ready`.
3. **Invariant Cloudflare Pages** : conserver zéro dépendance hors Python standard + `numpy` + `jsonschema` dans `build_data.py` (`npm run build` / `npm run build:cf`).

---

## 5. Chantier 3 · Re-projection politique symétrique, Vie du corpus 2027 & Ergonomie V3

### 5.1 Re-projection des positions partisanes dans l'espace des visions
- **Conservation intégrale des preuves primaires** : sur les 140 fiches déjà en millésime `2027`, les `mesures_phares` et les 207 URL validées HTTP 200 restent intactes.
- **Rattachement par vision et combinaison de variantes (`hybride_pondere`)** :
  - mobiliser pleinement `hybride_pondere` lorsqu'un programme articule cohéremment des briques relevant de 2 ou 3 visions existantes ;
  - rattacher les variantes d'instruments relevant de la même philosophie directrice tout en consignant avec précision les différences de barème, d'ampleur ou de sous-instrument dans `divergences_et_hors_spectre` ;
  - laisser **sans forçage** en `hors_spectre` (partiel ou 100 %) les propositions relevant des filtres **F1** (autre thème), **F2** (pensée floue / patchwork sans colonne vertébrale) et **F3** (absence de justification logique/empirique), avec explication factuelle neutre et symétrique.
- **Contrôle d'impartialité inter-acteurs** : vérifier statistiquement et par contre-audit indépendant (GPT + Gemini) que l'application des filtres F2/F3 et le recours aux combinaisons `hybride_pondere` obéissent aux mêmes seuils de preuve pour les 10 acteurs (zéro asymétrie de sévérité ou de charité interprétative).

### 5.2 Actualisation incrémentale 2027
- Mise à jour incrémentale des **33 fiches `votes_declaratif`** et **7 fiches `2024_legislatives`** au fil des publications programmatiques officielles 2027 (`collecteur-programme --search` → `analyste-alignement` → `validate_politique.py --full --check-http` → contre-audit Gemini sur le seul diff JSON).

### 5.3 Évolutions UI V3 (`web/`) et Carte 2D
- **Support fluide 4 à 6 variantes (`A`–`F`)** : grilles adaptatives de *Thèmes*, pastilles/barres du *Panorama 18×10*, fiches *Positions* et *Mon programme* sans alourdir les thèmes restés à 4 variantes.
- **Carte 2D ACP** : contrôle de l'équilibre de variance entre thèmes à 4 et 5–6 variantes + placement déterministe anti-collision des étiquettes (avec lignes de rappel courtes) et zoom sur la zone centrale, tout en conservant les coordonnées ACP exactes et la liste accessible équivalente.

---

## 6. Roadmap phasée V3 (5 phases étanches, pilote avant déploiement ciblé)

| Phase | Objectif | Livrables principaux | Critère de sortie (« Done ») |
|---|---|---|---|
| **Phase V3-0 · Contrats N-variantes, Qualification philosophique & Go/No-Go** | Lever les verrous `4`/`72`/`'ABCD'`, figer `D001..D105`, débloquer `chiffrage_interpole` sur `unique` 51–99 %, découpler les empreintes et exécuter les Étapes 1 à 4 à l'aveugle sur les 18 thèmes | Contrats & scripts V3-0 (§ 4.1 & § 4.3), `lr/06` & `rn/06` interpolées, `audit_hors_spectre_v3.py`, `optimize_v3_variants.py`, `synthese/v3/plan-extension-v3.json` (classement Niveau 0/1/2 + contre-audit d'impartialité F1–F3), **Go/No-Go humain** | Tous les validateurs Python, `pytest -q`, `npm test` & `npm run build` 100 % PASS + liste sobre des thèmes Niveau 1/2 approuvée |
| **Phase V3-1 · Pilote Tri-Pôles (3 thèmes couvrant Niveau 0, Niveau 1 et Niveau 2)** | Tester en conditions réelles les 3 niveaux d'intervention sur 3 pôles distincts (ex. 1 thème Niveau 2 à 5–6 variantes comme `18-europe` ou `01-energie`, 1 thème Niveau 1, et 1 thème Niveau 0 re-projeté via `hybride_pondere` + filtres F1–F3) | Nouvelle(s) variante(s) pilote `SOLID` (conçue(s) hors partis), dépendances bidirectionnelles, ventilation, re-projection des 30 fiches politiques correspondantes, contre-audit de symétrie Gemini | Thèmes touchés `SOLID`, `D001..D105` & `P1`–`P4` intacts, validation humaine de la justesse des combinaisons `hybride_pondere` et de la neutralité des filtres F2/F3 |
| **Phase V3-2 · Production ciblée des variantes manquantes (Niveau 1 & 2 uniquement)** | Rédiger uniquement les quelques nouvelles variantes (ou clarifications Niveau 1) retenues au Go/No-Go (+5 à +12 variantes max au total, vagues de 3 thèmes max) | Dossiers et manifestes enrichis `SOLID` + diff déterministe garantissant `variantes[:4]` intactes + contrôle HTTP des nouvelles sources | 100 % des thèmes Niveau 1/2 `SOLID`, `validate_manifests.py --strict-all --strict-urls` PASS |
| **Phase V3-3 · Synthèse différentielle, Re-projection politique globale & 2027** | Consolider `synthese/`, appliquer la re-projection symétrique (combinaisons `hybride_pondere` + filtres F1–F3) sur les 18 thèmes, actualiser les fiches non-2027 disponibles et régénérer l'audit qualité | `matrice-dependances.json`, `ventilation-programmes.json`, `modele-macro.json`, `politique/alignements/*.json`, `empreintes-audit.json`, `audit-qualite.json` | `check_synthese.py`, `simulate_macro_trajectories.py`, `validate_politique.py --full --check-http` & `pytest -q` 100 % PASS + contre-audit neutralité inter-familles PASS |
| **Phase V3-4 · Intégration UI 4–6 variantes, Carte 2D & Recette V3** | Adapter l'UI aux thèmes à 5–6 variantes (`A`–`F`), désengorger le centre de la Carte 2D et clôturer la V3 | UI `web/`, tests unitaires étendus, QA Playwright clair/sombre bureau/mobile/zoom 200 %, `sync-docs-phase` | `npm test`, `npm run build`, `npm run build:cf`, `npm run qa`, `qa-visuelle` PASS, `jury-editorial` SOLID, docs racine synchronisées |

---

## 7. Architecture multi-agents, routage des modèles & garde-fous tokens V3

La V3 reconduit la stratégie **GPT-first (~85–90 %) + Gemini ciblé (~10–15 %)** dans le strict respect de [AGENTS.md](AGENTS.md) § 7 :

| Rôle / Phase V3 | Modèle & effort | Usage strict |
|---|---|---|
| **Orchestrateur / Qualification à l'aveugle & Arbitrages** | `gpt-6.3-astra` / **`high`** *(pas `xhigh` par défaut)* | Qualification philosophique anonymisée (Étapes 1–2), test de décomposabilité `hybride_pondere` (Étape 3), arbitrages macro ; escalade `xhigh` uniquement après échec documenté |
| **Jury indépendant (`jury-editorial`)** | `gpt-6.3-astra` / **`xhigh`** (lecture seule, contexte isolé) | Validation `SOLID` des seuls thèmes Niveau 1/2 (sans lecture des anciens rapports jury) et relecture finale UI V3 |
| **Conception de variantes (hors partis) & Re-projection** | `gpt-6.2-astra` / **`high`** | `architecte-variantes`, `avocat-du-diable`, `redacteur-schema` (D1), `analyste-alignement` (re-projection symétrique Étape 3 & V3-3) |
| **Production code, scripts, collecte, JSON** | `gpt-6.2-sol` / **`medium`** | Scripts Python (`audit_hors_spectre_v3.py`, `optimize_v3_variants.py`, contrats N-variantes, `check_synthese.py`), `benchmark-voisins` (`--search`), `collecteur-programme`, `dev-frontend` (< 100 K contexte), D2 JSON |
| **QA Visuelle Playwright (`qa-visuelle`)** | `gpt-6.1-terra` / **`medium`** | 2–4 captures ciblées par passe (1440×900 & 390×844, clair/sombre, carte 2D & thèmes à 5–6 variantes) |
| **Contrôles mécaniques & Journal (`journal-phase`)** | `gpt-6-luna` / **`low`** | Anonymisation mécanique préalable, contrôle lexical, mise à jour `CURRENT_PHASE_DEV.md` et `HISTORIQUE.md` en fin de vague uniquement |
| **Contre-audit d'impartialité inter-familles & Sync docs** | `Gemini Neon` (`Medium`/`High`) · `Gemini Helium` (`Medium` pour `sync-docs-phase`) | Contre-audit systématique d'impartialité sur l'application des filtres F1–F3 et des poids `hybride_pondere` entre les 10 acteurs (sur paquets JSON compacts) ; synchronisation documentaire finale |

### Garde-fous tokens & intégrité éditoriale V3
1. **Conception strictement décorrélée des fiches partisanes** : lorsqu'un thème est ouvert au Niveau 2, `architecte-variantes` reçoit **l'axe philosophique abstrait manquant** et les contraintes du thème, **jamais** les fiches JSON des partis, afin de préserver la rédaction par principes premiers.
2. **Zéro chargement intégral de `dossier.md` hors rédaction/jury** : les Étapes 1–4 et la re-projection politique travaillent exclusivement sur des paquets JSON compacts générés en Python.
3. **Diff déterministe d'invariance** : contrôle automatique que les 72 variantes V1/V2 conservent leurs identifiants, budgets et dépendances (et que les thèmes Niveau 0 restent intacts à l'octet près).
4. **Vagues de 3 thèmes maximum** (`max_concurrent_threads_per_session = 6`), **1 session = 1 phase claire**, maximum **1 passe corrective ciblée** avant escalade.
5. **Hygiène Git & Cloudflare** : travailler sur `feat/v3-extension-spectre` ; maintenir `npm run build` et `npm run build:cf` fonctionnels à chaque jalon.
