# Vision France V3 · Roadmap, Méthode d'Extension du Spectre & Architecture Multi-Agents

> **Statut** : feuille de route V3 auditée et consolidée (aucune implémentation V3 démarrée).  
> **Point de départ** : **Vision France V2 livrée, validée et fusionnée sur `main`** (consignée dans [HISTORIQUE.md](HISTORIQUE.md), [STATE.md](STATE.md), [README.md](README.md) et [TECHNICAL.md](TECHNICAL.md)) ; développement V3 isolé sur la branche `feat/v3-extension-spectre`.  
> **Socle acquis** : 18 dossiers `SOLID`, 72 variantes, 4 scénarios `P1`–`P4`, 1 139 interdépendances, trajectoires macro 2027–2032, couche `politique/` (10 acteurs × 18 thèmes = 180 fiches, 551 mesures, 207 URL HTTP 200), interface V2 complète (navigation 4+1, Panorama 18×10, Carte 2D ACP, Mixage, Boussole sans renormalisation).

---

## 1. Diagnostic factuel post-V2 : cinq constats structurels mesurés

L'audit statistique et technique des 180 fiches politiques (`politique/alignements/*.json`), des schémas et du code de compilation V2 met en évidence **cinq constats structurels** qu'aucune retouche cosmétique ne peut résoudre sans V3 :

### 1.1 Un hors-spectre massif (85,2 % moyen) doublé d'une concentration asymétrique sur les variantes existantes
| Indicateur mesuré sur les 180 fiches et 72 variantes V2 | Valeur | Conséquence directe pour le lecteur |
|---|---:|---|
| Moyenne de `hors_spectre_pct` | **85,2 %** | La majorité des mesures partisanes réelles échappent encore aux 72 variantes |
| Fiches avec `hors_spectre_pct >= 50 %` | **177 / 180** (98,3 %) | Seules 3 fiches dépassent 50 % de couverture (`lr/06`, `nouvelle-energie/02`, `rn/06`) |
| Fiches en mode `hors_spectre` (100 %) | **75 / 180** (41,7 %) | Exclues des comparaisons de la Boussole (aucun poids commun) |
| Fiches `unique` à 100 % | **0 / 180** | Charger un acteur dans *Mon programme* ne charge aucune variante entière |
| Fiches avec `chiffrage_interpole` actif | **1 / 180** | Le solde budgétaire reste indisponible sur presque tous les mixages partisans |
| Variantes existantes à **0 % de poids cumulé** chez les 10 acteurs | **18 / 72** (25,0 %) | Sur **6 thèmes** (`01`, `09`, `10`, `14`, `16`, `18`), seules **2 variantes sur 4** sont utilisées |

**Neuf thèmes dépassent 87 % de part hors-spectre moyenne** :
- `18-europe-politique-etrangere` (**95,2 %**, 7/10 acteurs à 100 % hors spectre, 2/4 variantes utilisées)
- `14-numerique-ia` (**92,8 %**, 6/10 à 100 %, 2/4 variantes utilisées)
- `07-education-recherche` (**92,7 %**, 5/10 à 100 %, 3/4 variantes utilisées)
- `03-defense-armee` (**91,6 %**, 5/10 à 100 %, 4/4 variantes utilisées)
- `16-institutions-decentralisation` (**89,9 %**, 6/10 à 100 %, 2/4 variantes utilisées)
- `05-logement-urbanisme` (**89,4 %**, 5/10 à 100 %, 3/4 variantes utilisées)
- `01-energie-climat` (**89,2 %**, 5/10 à 100 %, 2/4 variantes utilisées)
- `15-culture-tourisme-amenagement` (**88,2 %**, 6/10 à 100 %, 4/4 variantes utilisées)
- `04-transports-mobilites` (**87,5 %**, 6/10 à 100 %, 3/4 variantes utilisées)

Les neuf autres se situent entre **63,5 %** (`02-industrie-souverainete`) et **85,1 %** (`17-immigration-integration`).

**Deux enseignements fondamentaux pour la V3** :
1. **Ne jamais supprimer les 18 variantes à 0 % d'usage partisan** (`dividende-climatique`, `choc-offre-georgiste`, `route-tarifee`, `courtes-peines-milieu-ouvert`, etc.) : elles incarnent des architectures économiques et des benchmarks internationaux de référence issus des principes premiers ([AGENTS.md](AGENTS.md) §§ 1 & 3) que les partis français écartent pour des motifs électoraux. Elles constituent la valeur ajoutée analytique propre de Vision France.
2. **Ne pas confondre les quatre sources distinctes du 85,2 % hors-spectre** :
   - *(a) Pôles doctrinaux structurants réellement absents* des 4 variantes (ex. souverainisme / primauté du droit national ou non-alignement / retrait commandement intégré OTAN en Europe-Défense ; pôle public / tarifs réglementés hors marché UE ou dérégulation fossile / moratoire EnR en Énergie ; moratoire migratoire / préférence nationale en Immigration ; règle constitutionnelle de dépense + baisse massive d'impôts ou barème progressif IS/IR + fin du PFU en Fiscalité). **Seule cette cause justifie l'ouverture d'une 5e ou 6e variante.**
   - *(b) Mesures transversales / hors-thème* présentées par un parti sous un thème $t$ alors que Vision France modélise l'instrument dans un thème $t'$ (ex. baisse de TVA/accises sur l'énergie ou les carburants en `01`/`04` vs `12-fiscalite`, conditionnalité de l'APD aux laissez-passer consulaires en `18` vs `17-immigration`). Dupliquer ces leviers en `01` ou `18` créerait des **doubles comptes budgétaires SEC 2010**.
   - *(c) Écarts paramétriques et règle de pondération par instrument ($1/M$)* : chaque fiche pèse équipondérément ses 2 à 4 `mesures_phares` au niveau de l'instrument concret (`mecanismes_concrets`). Un parti partageant la philosophie d'une variante mais avec un réglage de barème différent ou 1 mesure couverte sur 4 plafonne mécaniquement à 25 %.
   - *(d) Mesures électorales ponctuelles non systémiques* (slogan isolé d'un seul acteur sans architecture sectorielle), qui doivent **rester honnêtement hors-spectre** en V3.

### 1.2 Un angle mort contractuel qui bloque le chiffrage interpolé sur `mode: "unique"` entre 51 % et 99 %
Sur les 3 fiches V2 dépassant strictement 50 % de couverture, seule `nouvelle-energie/02` (hybride `50 % + 17 % = 67 %`) dispose d'un `chiffrage_interpole`. Les deux autres — `lr/06` (`63 %` sur une seule variante) et `rn/06` (`67 %` sur une seule variante) — tombent dans une **zone morte du contrat V2** :
- `wholeSelection()` (`web/src/political.ts`) refuse à juste titre de charger 100 % du budget de la variante quand le poids est `< 100 %` ;
- **mais** `schemas/alignement_politique.schema.json` (§ `$defs.rattachement.allOf`) et `interpolation()` interdisent `chiffrage_interpole` dès que `mode === "unique"`.

Paradoxalement, un acteur rattaché à 55 % sur deux variantes (`30 % + 25 %`) obtient un budget pondéré dans *Mon programme*, tandis qu'un acteur aligné à **75 % ou 85 % sur une unique variante V3** tombe en « Solde indisponible ». **Sans correction de cet angle mort en Phase V3-0, la création de nouvelles variantes V3 échouerait à débloquer le chiffrage du mixage.**

### 1.3 Des verrous « 4 variantes / 72 options / `'ABCD'` » et deux pièges d'architecture en cardinalité variable $N_t \in \{4, 5, 6\}$
Au-delà des bornes `== 4` et `== 72` réparties dans les schémas, scripts, composants React (`'ABCD'[i]`) et tests (inventaire exhaustif en § 4.1), l'audit du code révèle **deux pièges critiques** si tous les thèmes n'ont pas le même nombre de variantes ($N_t \in \{4, 5, 6\}$) :
1. **Crash NumPy de l'ACP 2D (`web/scripts/political_data.py`)** : `axes.T.reshape(len(themes), 4, 2)` et `(np.asarray(means)[:, :, None] * coefficients)` supposent une matrice rectangulaire homogène $18 \times 4$ et lèvent une `ValueError` dès qu'un thème passe à 5 ou 6 variantes pendant qu'un autre reste à 4.
2. **Renumérotation en cascade de `D001..D105` (`scripts/audit_manifests.py`)** : les dépendances bloquantes sont numérotées séquentiellement en une seule passe par ordre de thème (`01` → `18`). Ajouter une dépendance bloquante sur une 5e variante du thème `01-energie-climat` décalerait tous les identifiants `D010..D105` des thèmes `02` à `18`, brisant `scenarios-globaux.json` (`P1`–`P4`), `matrice-dependances.json` et `registre-financement.md`.

### 1.4 Quarante fiches politiques en attente de millésime 2027 officiel
Sur 180 fiches : **140** sont en millésime `2027` (77,8 %), **33** reposent sur `votes_declaratif` (18,3 %) et **7** sur `2024_legislatives` (3,9 %). Ces 40 fiches — ainsi que les programmes 2027 déjà collectés qui évolueraient d'ici le scrutin — doivent pouvoir être actualisés de façon incrémentale et traçable.

### 1.5 Chaîne d'empreintes, densité centrale de la Carte 2D et contrainte de build Cloudflare
1. **Couplage des empreintes (`check_synthese.py`, `run_synthese.py`, `empreintes-audit.json`)** : modifier `AGENTS.md` invalide `sources_sha256` dans `_input_audit.json`, et toute édition d'un thème en V3 impose de resynchroniser `synthese/jury/<theme>.json` → `audit_deterministe.py` → `empreintes-audit.json` → `aggregate_audit.py` sous peine de basculer `build_data.py` en état `draft` ou en échec.
2. **Densité au centre de la Carte 2D** *(réserve mineure QA Phase 3)* : regroupement près de l'origine des acteurs à forte part hors-spectre, nécessitant à la fois l'extension du spectre et un placement anti-collision / zoom contrôlé.
3. **Sobriété du build Cloudflare Pages (`web/scripts/build-cloudflare.sh`)** : la compilation publique (`build_data.py`) doit continuer à tourner exclusivement avec la bibliothèque standard Python + `numpy` + `jsonschema` (zéro dépendance lourde type `scipy`, `pulp`, `pandas` ou `streamlit` au moment du build web).

---

## 2. Cap produit V3 : 3 objectifs et 4 principes non négociables

### Objectifs
1. **Élargir sélectivement le spectre analytique ($4 \to 4, 5 \text{ ou } 6$ variantes selon le thème)** en couvrant les vraies doctrines manquantes du débat 2027 sans inflation combinatoire, avec le même standard `SOLID` (`benchmark-voisins`, chiffrage `min/central/max`, `avocat-du-diable`, `jury-editorial`).
2. **Maintenir une cohérence systémique et budgétaire exacte** : figer `D001..D105` et `P1`–`P4`, étendre bidirectionnellement `matrice-dependances.json`, gérer les doubles comptes inter-thèmes (`C0xx`), et débloquer le `chiffrage_interpole` sur `mode: "unique"` (51–99 %).
3. **Industrialiser la vie du corpus 2027 et polir l'ergonomie N-variantes** : actualisation incrémentale des 40 fiches non-2027, découplage des empreintes de gouvernance vs corpus, support UI fluide de 4 à 6 variantes (`A`–`F`) et lisibilité accrue de la Carte 2D.

### Principes non négociables (hérités de [AGENTS.md](AGENTS.md))
- **Règle anti-surapprentissage partisan & anti-Frankenstein** : aucune variante V3 n'est créée « pour un parti », ni assemblée par collage de mesures disparates. Chaque nouvelle variante incarne une **philosophie politique cohérente** (principes premiers, 3–5 mécanismes bouclés techniquement et juridiquement, gagnants/perdants, benchmark étranger + échec documenté).
- **Intégrité des poids (zéro gonflement artificiel)** : l'objectif de couverture ne doit jamais conduire `analyste-alignement` à sur-pondérer artificiellement une convergence lâche. Une mesure ponctuelle hors architecture reste hors-spectre.
- **Rétro-compatibilité stricte du socle V1/V2** : les 72 variantes existantes (y compris les 18 à 0 % partisan), les identifiants `D001..D105` et les 4 scénarios `P1`–`P4` restent intacts et bit-à-bit reproductibles sur leurs trajectoires 2027–2032.
- **Pilote tri-pôles obligatoire avant passage à l'échelle** : toute la chaîne (triage → optimisation → variante `SOLID` → dépendances bidirectionnelles → ventilation → ré-alignement → ACP hétérogène → build/UI) est validée sur **3 thèmes couvrant 3 pôles distincts** avant déploiement par vagues.

---

## 3. Chantier 1 · Intégrer les propositions partisanes sans faire exploser les variantes : analyse mathématique et méthode hybride V3

### 3.1 Existe-t-il un « optimum mathématique pur » ? Pourquoi l'optimisation aveugle échoue
On pourrait être tenté de formuler l'ajout de variantes comme un pur problème de *clustering* ($k$-means / ACP sur les vecteurs de mesures) ou de couverture d'ensembles (*Maximum Weighted Set Cover*) maximisant mécaniquement `100 - hors_spectre_pct`. **Appliquée directement aux 551 mesures brutes, une optimisation purement mathématique échoue pour quatre raisons structurelles** :
1. **L'effet « variante Frankenstein » (incohérence interne)** : deux partis partagent fréquemment une mesure populaire isolée (ex. baisse de taxes sur l'énergie, sortie du marché européen de l'électricité, taxation des rachats d'actions) au sein d'architectures macroéconomiques ou juridiques **mutuellement contradictoires** (ex. pôle public 100 % socialisé + sortie des fossiles vs dérégulation fiscale pro-fossiles + arrêt des EnR). Un centroïde mathématique fusionne ces leviers en une variante incohérente rejetée au crash-test `avocat-du-diable` / `jury-editorial`.
2. **Le plafond structurel de 3–5 mécanismes face à la dispersion électorale** : chaque variante comporte 3 à 5 mécanismes cohérents, tandis que 10 acteurs dispersent ~30 mesures par thème. Vouloir couvrir $> 85\,\%$ des propositions brutes exigerait 8 à 10 variantes par thème ($> 150$ variantes au total), faisant exploser la matrice d'interdépendances en $O(N^2)$ ($> 5\,000$ paires à auditer) et détruisant la lisibilité citoyenne.
3. **La pollution par les mesures transversales (doubles comptes SEC 2010)** : un algorithme sans triage sectoriel créerait dans `01-energie` ou `04-transports` des variantes de baisse de TVA/accises déjà portées par `12-fiscalite`, faussant l'addition budgétaire dans `Engine.calculate()`.
4. **La sous-modularité (rendements marginaux fortement décroissants)** : sur nos 18 thèmes, la 1re nouvelle variante capte le principal pôle doctrinal absent ($+15$ à $+30$ pts de couverture moyenne), la 2e capte l'éventuel second pôle absent ($+12$ à $+20$ pts), mais dès $k_t \ge 3$ le gain marginal chute sous $5\text{--}8$ pts (mesure idiosyncrasique d'un seul parti).

> **Conclusion méthodologique** : il n'existe **pas** d'optimum purement automatique sans jugement doctrinal préalable ; en revanche, **une fois les mesures hors-spectre triées et leurs incompatibilités doctrinales qualifiées, la sélection du nombre optimal de variantes $k_t \in \{0, 1, 2\}$ par thème et de leur noyau d'instruments se résout de façon mathématiquement exacte** (programmation combinatoire entière sur graphe de compatibilité + frontière de Pareto globale).

### 3.2 Protocole hybride V3 en 4 étapes (Triage → Optimum combinatoire sous contrainte → Re-synthèse → Arbitrage Pareto)

#### Étape A · Décomposition taxonomique du hors-spectre en 4 paniers exclusifs
Un script déterministe (`scripts/audit_hors_spectre_v3.py`, 0 token LLM) extrait pour chaque thème un paquet JSON compact (~5 Ko) regroupant les 4 variantes actuelles, les statistiques hors-spectre et toutes les `mesures_phares` / `divergences_et_hors_spectre` non couvertes. En contexte isolé (1 appel léger par thème), chaque proposition hors-spectre est classée dans **un seul des 4 paniers** :

| Panier | Définition | Traitement V3 |
|---|---|---|
| **1. Paramétrique / variante existante** | Même mécanisme structurel qu'une des 4 variantes existantes, avec un réglage de curseur ou d'assiette différent | **0 nouvelle variante** — traité au ré-alignement V3-3 avec écart paramétrique explicite (et activation de `chiffrage_interpole` sur `unique` 51–99 %) |
| **2. Transversal / autre thème $t'$** | Instrument relevant dans Vision France d'un autre thème de `taxonomy.json` (ex. fiscalité générale `12`, visas `17`) | **Interdiction de dupliquer sur le thème $t$** (prévention des doubles comptes SEC 2010) — renvoi inter-thèmes documenté dans la fiche |
| **3. Slogan / mesure ponctuelle isolée** | Levier étroit porté par 1 seul acteur sans architecture sectorielle reconstructible | **Maintien hors-spectre assumé** — préserve l'honnêteté intellectuelle et évite l'inflation du corpus |
| **4. Atome doctrinal structurant orphelin ($\mathcal{I}_t$)** | Mécanisme structurant du thème $t$ réellement absent des 4 variantes existantes | Regroupé en $R_t \le 12$ **instruments canoniques** candidats à l'optimisation de l'Étape B |

Chaque atome canonique $i \in \mathcal{I}_t$ du Panier 4 reçoit :
- son **poids partisan non couvert exact** $W_i = \sum_{a=1}^{10} \sum_{m \in i} u_{a,m}$ (en points de % de rattachement réellement récupérables) ;
- sa **famille doctrinale** et la **matrice binaire d'incompatibilité** $C_{i,j} \in \{0, 1\}$ entre atomes ($C_{i,j} = 1$ si $i$ et $j$ reposent sur des incitations opposées, une contrainte physique contradictoire ou des régimes juridiques UE/Constitution incompatibles).

#### Étape B · Optimisation combinatoire exacte sous contrainte (`scripts/optimize_v3_variants.py`)
Sur chaque thème $t$, une variante candidate valide est un **sous-ensemble indépendant** $S \subseteq \mathcal{I}_t$ du graphe de conflits ($C_{i,j} = 0\ \forall i,j \in S$), de cardinal $2 \le |S| \le 5$ (complétable à 3–5 mécanismes à l'Étape C) et partageant une même cohérence doctrinale.

Comme $|\mathcal{I}_t| \le 12$ ($\sum_{r=2}^{5} \binom{12}{r} = 1\,573$ sous-ensembles au maximum par thème), un script Python standard (0 dépendance externe, exécution $< 50\text{ ms}$ pour les 18 thèmes) résout **exactement** par programmation dynamique le problème d'allocation sous budget global $\sum_{t=1}^{18} k_t \le K_{\max}$ avec $k_t \in \{0, 1, 2\}$ :

$$\max_{\{S_{t,1}, \dots, S_{t,k_t}\}} \sum_{t=1}^{18} \left( \Delta \overline{\text{Couv}}_t + \alpha \, \Delta N_{t, \text{acteurs} > 0\%} + \beta \, \Delta N_{t, \text{couv} > 50\%} - \lambda \, k_t \right)$$

où, pour chaque thème $t$ et chaque acteur $a$, le gain simulé tient compte du plafond par mesure et du franchissement réel du seuil $> 50\,\%$ (déclenchant un budget chiffrable dans *Mon programme*).

**Règle d'arrêt parcimonieuse (seuil de rentabilité marginale $\tau_{\min}$)** — Une variante supplémentaire ($k_t = 1$, puis $k_t = 2$) n'est retenue par le solveur que si son **gain marginal propre** vérifie **au moins une** des trois conditions :
1. **Gain de couverture moyenne** : baisse d'au moins **12 points** de `hors_spectre_pct` moyen sur le thème ($\ge 120$ points cumulés sur les 10 acteurs) ;
2. **Déblocage de la Boussole** : sortie d'au moins **2 acteurs** de l'état `100 % hors_spectre` sur ce thème ;
3. **Déblocage du Mixage chiffré** : passage d'au moins **2 fiches** au-dessus du seuil strict de **50 % de couverture**.

Si aucune combinaison cohérente d'atomes du Panier 4 n'atteint $\tau_{\min}$ (par exemple sur un thème où le hors-spectre relève majoritairement des Paniers 1, 2 et 3), **l'optimum est $k_t = 0$ : le thème conserve ses 4 variantes**.

#### Étape C · Re-synthèse par principes premiers (règle « Anti-Frankenstein »)
Le noyau optimal d'atomes $S_{t,r}$ retenu à l'Étape B constitue un **cahier des charges minimal d'instruments à couvrir**, jamais une variante rédigée :
- `architecte-variantes` + `benchmark-voisins` refondent ce noyau en une **vision de gouvernement complète** (philosophie directrice explicite, 3 à 5 mécanismes bouclés incluant le levier de financement, de gouvernance ou de transition souvent omis par les programmes partisans, perdants assumés, benchmark OCDE/UE + 1 échec étranger documenté).
- Si un noyau optimal ne peut pas être bouclé sans contradiction majeure lors du crash-test `avocat-du-diable`, il est scindé ou abandonné plutôt que publié sous forme dégradée.

#### Étape D · Arbitrage humain Go/No-Go sur la frontière de Pareto
Le script génère `synthese/v3/plan-extension-v3.json` traçant la courbe de Pareto pour $K_{\max} \in [10, 24]$. Le **coude de Pareto attendu** se situe autour de **+14 à +20 nouvelles variantes** sur l'ensemble des 18 thèmes (corpus final de **86 à 92 variantes**, jamais plus de 6 sur un thème : ~4–6 thèmes restant à 4 variantes, ~8–10 thèmes passant à 5, et seuls 3–5 thèmes multipolaires montant à 6). **Aucune rédaction V3-1/V3-2 ne démarre avant validation humaine de ce plan.**

### 3.3 Pipeline de production d'une variante V3 (réutilisation du pipeline éprouvé)
Pour chaque thème où $k_t \in \{1, 2\}$ est approuvé au Go/No-Go :
1. `benchmark-voisins` (ciblé sur la ou les nouvelles variantes, `--search`) : références étrangères comparables + 1 échec documenté + conditions de transposabilité à la France.
2. `architecte-variantes` : conception complète des $k_t$ variantes (vision, 3–5 mécanismes concrets, chiffrage `min/central/max` en Md€ constants 2026/an à 5 ans, gagnants/perdants, dépendances entrantes/sortantes).
3. `avocat-du-diable` : crash-test complet (effets pervers, budget, droit UE/Constitution, biais d'importation) → mise à jour du résumé structuré en tête de `notes/04_critique.md`.
4. `redacteur-schema` : intégration chirurgicale dans `dossier.md` (D1) et `manifest.json` (D2) par écriture atomique `.tmp`, **sans modifier aucun identifiant, montant ni mécanisme des 4 variantes existantes** (vérifié par diff déterministe).
5. `jury-editorial` (lecture seule, contexte isolé, `xhigh`) : verdict **`SOLID`** obligatoire sur le dossier enrichi complet.

---

## 4. Chantier 2 · Contrats $N_t \in [4, 6]$, Stabilité `D001..D105`, Synthèse différentielle & Empreintes

### 4.1 Levée exhaustive du verrou « 4 variantes / 72 options / `'ABCD'` » et correction du chiffrage `unique`
L'audit du dépôt recense l'ensemble exact des fichiers à adapter en Phase V3-0 pour supporter une cardinalité **hétérogène** $N_t \in \{4, 5, 6\}$ par thème :

| Composant | Évolution V3-0 requise |
|---|---|
| `schemas/manifest.schema.json` | `variantes`: passer à `minItems: 4, maxItems: 6` |
| `schemas/alignement_politique.schema.json` | `ponderation_variantes.maxItems`: `4` → `6` ; **corriger `allOf` de `chiffrage_interpole`** pour l'exiger dès que `hors_spectre_pct <= 49` en `hybride_pondere` **OU** `1 <= hors_spectre_pct <= 49` en `mode: "unique"` (en gardant `null` pour `unique` à `100 %` où `wholeSelection()` charge déjà le budget exact) |
| `scripts/audit_manifests.py` | Autoriser `4 <= len(manifest["variantes"]) <= 6` ; **numéroter `dependances_bloquantes` en deux passes** : Passe 1 sur `variantes[:4]` (figeant `D001..D105`), Passe 2 sur `variantes[4:]` (allouant `D106+` sans décalage) |
| `scripts/validate_manifests.py` & `scripts/validate_politique.py` | Autoriser 4 à 6 variantes par thème ; vérifier `chiffrage_interpole` sur `unique` 51–99 % comme sur `hybride_pondere` > 50 % |
| `scripts/simulate_macro_trajectories.py` | Remplacer `len(keys) == 72` par l'égalité stricte d'ensemble `keys.keys() == expected.keys()` sur toutes les variantes publiées |
| `scripts/export_variantes_compact.py`, `pipeline_tools.py`, `run_synthese.py`, `dry_run_synthese.py`, `aggregate_audit.py`, `macro_tables.py` | Remplacer les assertions `== 4` / `== 72`, les chaînes figées `"72 options"` / `"72 choix"` et `zip("ABCD", ...)` par des bornes dynamiques et l'alphabet `"ABCDEF"[:len(ids)]` |
| `web/scripts/political_data.py` & `web/scripts/build_data.py` | **Corriger le crash NumPy en cardinalité hétérogène** : remplacer `axes.T.reshape(len(themes), 4, 2)` par un découpage par offsets cumulés `np.split(axes.T, offsets)` et calculer `lower`, `upper` et `centers[tid]` bloc par bloc |
| `web/src/political.ts` | Autoriser `4 <= ids.length <= 6`, `Object.keys(axes).length === data.variants[id].length`, et étendre `interpolation()` à `mode === 'unique'` lorsque `1 <= hors_spectre_pct <= 49` |
| `web/src/Panorama.tsx`, `Positions.tsx`, `ProximityMap.tsx` | Remplacer `'ABCD'[i]` par `'ABCDEF'[i]` (cohérent avec `String.fromCharCode(65 + index)` dans `Reader.tsx`) |
| `app/` (Streamlit) & `tests/` + `web/tests/` | Maintenir la compatibilité de `app/engine.py` et `app/streamlit_app.py` ; adapter les assertions fixes `72` / `4` et ajouter des tests unitaires dédiés à cardinalité mixte `{4, 5, 6}` et à `unique` 51–99 % |

### 4.2 Mise à jour différentielle et bidirectionnelle de `synthese/` (sans casser `P1`–`P4`)
- **Interdépendances bidirectionnelles (`auditeur-interdependances` + `check_matrix`)** :
  1. *Sens sortant* : instruire les nouvelles dépendances bloquantes `D106+` émises par les variantes V3 vers les thèmes cibles.
  2. *Sens entrant (exigence bloquante de `check_synthese.py`)* : pour chacune des dépendances existantes `D001..D105` dont le `theme_cible` gagne une 5e ou 6e variante, classer explicitement `v_5` / `v_6` dans `compatibles`, `sous_conditions` ou `incompatibles` (car `check_matrix` exige la partition exacte de `domains[target]`).
  3. Compléter `conflits`, `synergies` et `goulots_ressources` pour les paires impliquant au moins une variante V3, sans altérer les paires existantes entre les 72 variantes V1/V2.
- **Doubles comptes (`C0xx`) et ventilation (`passage_budgetaire.py`)** :
  - Exploiter `assiettes_partagees` (`audit_manifests.py`) sur les variantes V3 pour ajouter dans `synthese/modele-macro.json` les éventuelles corrections `C008+` (actives lors du mixage libre dans *Mon programme* dès que `variantes_requises` est réuni, sans impacter `P1`–`P4`).
  - Ajouter la ventilation (fonctionnement / investissement / transferts) et l'échéancier 2028–2032 de chaque nouvelle variante dans `synthese/ventilation-programmes.json` et `modele-macro.json` (`depenses_civiles`).
- **Non-régression stricte `P1`–`P4`** : `simulate_macro_trajectories.py`, `passage_budgetaire.py` et `macro_tables.py` doivent reproduire **exactement les mêmes chiffres** sur `P1`–`P4`. *(Un éventuel scénario `P5` reste hors périmètre par défaut et ne serait évalué qu'en option distincte après V3-3 si un bloc macro-cohérent complet émerge.)*

### 4.3 Découplage des empreintes, resynchronisation d'audit & invariant Cloudflare
1. **Séparation `corpus_sha256` vs `governance_sha256`** dans `scripts/audit_manifests.py`, `scripts/check_synthese.py` **et** `scripts/run_synthese.py` :
   - `corpus_sha256` (`themes/*/manifest.json`, `themes/taxonomy.json`, convention budgétaire) → **bloquant** pour la validité de `_input_audit.json` et de la synthèse ;
   - `governance_sha256` (`AGENTS.md`, `config/codex_routing.json`) → **informatif** (tracer la charte active sans invalider les calculs macro quand seule l'orchestration évolue).
2. **Chaîne d'audit documentaire complète** : après chaque vague V3-1 / V3-2 et en clôture V3-3, exécuter dans l'ordre : `jury-editorial` (`synthese/jury/<theme_id>.json`) → contrôle HTTP incrémental des nouvelles URL (`audit_deterministe.py`) → mise à jour de `synthese/empreintes-audit.json` → `aggregate_audit.py` (`audit-qualite.json` & `rapport-audit.md`), afin que `web/scripts/build_data.py` compile en statut `ready` vérifié.
3. **Invariant de déploiement Cloudflare Pages** : `web/scripts/build_data.py` et `web/scripts/political_data.py` ne doivent importer aucun paquet hors Python standard + `numpy` + `jsonschema` (`npm run build` / `npm run build:cf`).

---

## 5. Chantier 3 · Ré-alignement politique, Vie du corpus 2027 & Ergonomie V3

### 5.1 Ré-alignement politique ciblé et déblocage du mixage chiffré
- **Conservation intégrale des preuves** : sur les fiches déjà en millésime `2027`, ne pas réécrire les `mesures_phares` ni les 207 URL validées HTTP 200 ; recalculer uniquement `rattachement_vision_france` face aux $N_t \in \{4, 5, 6\}$ variantes du thème (et générer dès V3-0 le `chiffrage_interpole` des fiches `unique` 51–99 % existantes `lr/06` et `rn/06`).
- **Traçabilité des 4 paniers** : dans `divergences_et_hors_spectre`, distinguer explicitement les reliquats relevant d'un autre thème (Panier 2, avec mention du thème porteur) des mesures ponctuelles non couvertes (Panier 3).
- **Ordres de grandeur d'atterrissage attendus (indicateurs d'observation, jamais quotas forcés)** :
  - abaisser la moyenne globale de `hors_spectre_pct` de **85,2 %** vers la zone **45 %–60 %** ;
  - réduire les fiches à `100 % hors_spectre` de **75 / 180** à **< 20 / 180** ;
  - porter les fiches disposant d'un budget exploitable dans *Mon programme* (`unique` 100 % ou `chiffrage_interpole` > 50 %) de **1 / 180** à **50–90 / 180**.

### 5.2 Actualisation incrémentale 2027
- Priorité aux **33 fiches `votes_declaratif`** et **7 fiches `2024_legislatives`** dès publication de textes programmatiques officiels 2027 (ainsi qu'aux rectifications officielles d'un programme 2027 déjà collecté).
- Workflow incrémental : `collecteur-programme` (`--search`) → `analyste-alignement` → `validate_politique.py --full --check-http` (0 lien 403/mort) → contre-audit inter-familles Gemini sur le seul diff JSON des fiches modifiées.

### 5.3 Évolutions UI V3 (`web/`) et stabilité géométrique de la Carte 2D
- **Support fluide 4 à 6 variantes (`A`–`F`)** : grilles adaptatives dans *Thèmes* (`Reader.tsx`), pastilles/barres empilées du *Panorama 18×10* (`Panorama.tsx`), fiches de *Positions* et sélecteur de *Mon programme* (contraste WCAG AA clair/sombre et reflow 390 px / zoom 200 % vérifiés).
- **Équilibre de variance ACP & lisibilité de la Carte 2D** :
  - vérifier lors du pilote V3-1 qu'un thème à 6 variantes ne sur-pondère pas indûment l'inertie de l'ACP par rapport à un thème à 4 variantes (la norme au carré d'un sommet pur restant $100^2$ quelle que soit la dimension $N_t$, contrôler le ratio de variance inter-thèmes après centrage) ;
  - conserver strictement les coordonnées ACP exactes des points et la liste accessible équivalente, tout en ajoutant un **placement déterministe anti-collision des étiquettes** (avec lignes de rappel courtes) et un **zoom/recadrage sur la zone dense centrale** pour lever la réserve mineure QA de la V2.

---

## 6. Roadmap phasée V3 (5 phases étanches, pilote tri-pôles avant passage à l'échelle)

| Phase | Objectif | Livrables principaux | Critère de sortie (« Done ») |
|---|---|---|---|
| **Phase V3-0 · Cadrage, Contrats N-variantes & Optimisation Pareto** | Lever les verrous `4`/`72`/`'ABCD'`, figer `D001..D105`, débloquer `chiffrage_interpole` sur `unique` 51–99 %, découpler les empreintes et calculer le plan d'extension optimal (Étapes A–D) | Contrats & scripts V3-0 (§ 4.1 & § 4.3), `lr/06` & `rn/06` interpolées, `scripts/audit_hors_spectre_v3.py`, `scripts/optimize_v3_variants.py`, `synthese/v3/plan-extension-v3.json`, **Go/No-Go humain** | `validate_manifests.py`, `validate_politique.py --full`, `check_synthese.py`, `pytest -q`, `npm test` & `npm run build` 100 % PASS + plan Pareto approuvé |
| **Phase V3-1 · Pilote Tri-Pôles (3 thèmes sur 3 pôles distincts)** | Valider toute la chaîne bout en bout en cardinalité mixte `{4, 5, 6}` sur 3 pôles distincts (recommandé : `18-europe-politique-etrangere` [*Régalien*], `01-energie-climat` [*Écologie*, test `D001..D105` + Panier 2 fiscal], `12-fiscalite-finances-publiques` [*Économie*, pivot `assiettes_partagees`/`C0xx`] ou `07-education-recherche` [*Social*]) | Nouvelles variantes `SOLID`, mise à jour bidirectionnelle `matrice-dependances.json`, ventilation + corrections `C0xx`, ré-alignement des 30 fiches politiques, ACP par pôle `{4,5,6}`, resynchronisation `empreintes-audit.json` | 3/3 thèmes `SOLID`, `D001..D105` & `P1`–`P4` inchangés, baisse mesurée du hors-spectre conforme aux prévisions du solveur, contre-audit Gemini PASS, feu vert humain |
| **Phase V3-2 · Passage à l'échelle Extension Spectre** | Produire les nouvelles variantes retenues au Go/No-Go sur les thèmes restants ($k_t \in \{1, 2\}$) par **vagues de 3 thèmes max** | Variantes V3 `SOLID` par thème + `jury-editorial` isolé + contrôle HTTP incrémental des nouvelles sources + contre-audit Gemini par vague | Tous les thèmes enrichis `SOLID`, 4 variantes historiques intactes par diff déterministe, `validate_manifests.py --strict-all --strict-urls` PASS |
| **Phase V3-3 · Synthèse transversale, Ré-alignement & Millésime 2027** | Consolider `synthese/`, ré-aligner toutes les fiches des thèmes enrichis, actualiser les fiches non-2027 disponibles et régénérer l'audit qualité complet | `matrice-dependances.json`, `ventilation-programmes.json`, `modele-macro.json`, `politique/alignements/*.json`, `empreintes-audit.json`, `audit-qualite.json` & `rapport-audit.md` | `check_synthese.py`, `simulate_macro_trajectories.py`, `validate_politique.py --full --check-http` & `pytest -q` 100 % PASS + contre-audit neutralité Gemini PASS |
| **Phase V3-4 · Intégration UI 4–6 variantes, Carte 2D & Recette V3** | Adapter l'interface aux thèmes à 4–6 variantes (`A`–`F`), désengorger le centre de la Carte 2D et livrer la V3 | UI `web/` (Thèmes, Panorama 18×10, Positions, Mixage, Carte 2D anti-collision + zoom), tests Node/Python étendus, QA Playwright clair/sombre bureau/mobile/zoom 200 %, `sync-docs-phase` | `npm test`, `npm run build`, `npm run build:cf`, `npm run qa`, `qa-visuelle` PASS, `jury-editorial` SOLID, docs racine synchronisées |

---

## 7. Architecture multi-agents, routage des modèles & garde-fous tokens V3

La V3 reconduit la stratégie **GPT-first (~85–90 %) + Gemini ciblé (~10–15 %)** éprouvée en V2, dans le strict respect de [AGENTS.md](AGENTS.md) § 7 :

| Rôle / Phase V3 | Modèle & effort | Usage strict |
|---|---|---|
| **Orchestrateur / Triage Étape A & Arbitrages** | `gpt-6.3-astra` / **`high`** *(pas `xhigh` par défaut)* | Cadrage V3-0, qualification des 18 paquets compacts (4 paniers + matrice $C_{i,j}$), arbitrages interdépendances/macro ; escalade `xhigh` uniquement après échec concret documenté |
| **Jury indépendant (`jury-editorial`)** | `gpt-6.3-astra` / **`xhigh`** (lecture seule, contexte isolé) | Validation `SOLID` de chaque thème enrichi (sans lecture des anciens rapports jury) et relecture finale UI V3 |
| **Conception de variantes, Critique & Ré-alignement** | `gpt-6.2-astra` / **`high`** | `architecte-variantes` (Étape C), `avocat-du-diable`, `redacteur-schema` (D1), `analyste-alignement` sur thèmes enrichis |
| **Production code, solveur Pareto, collecte, JSON** | `gpt-6.2-sol` / **`medium`** | Scripts Python (`audit_hors_spectre_v3.py`, `optimize_v3_variants.py`, contrats N-variantes, `check_synthese.py`), `benchmark-voisins` (`--search`), `collecteur-programme`, `dev-frontend` (sous-tâches < 100 K contexte), D2 JSON |
| **QA Visuelle Playwright (`qa-visuelle`)** | `gpt-6.1-terra` / **`medium`** | 2–4 captures ciblées par passe (1440×900 & 390×844, clair/sombre, carte 2D & grilles 5–6 variantes) |
| **Triage mécanique & Journal (`journal-phase`)** | `gpt-6-luna` / **`low`** | Contrôles de symétrie lexicale, mise à jour `CURRENT_PHASE_DEV.md` et `HISTORIQUE.md` en fin de vague uniquement |
| **Contre-audit inter-familles & Sync docs** | `Gemini Neon` (`Medium`/`High`) · `Gemini Helium` (`Medium` pour `sync-docs-phase`) | Contre-audit neutralité/symétrie sur le plan Pareto V3-0 (anti-biais sur la matrice $C_{i,j}$) et par vague sur paquets JSON compacts ; synchronisation documentaire finale |

### Garde-fous tokens & qualité V3
1. **Zéro chargement intégral de `dossier.md` hors rédaction/jury** : le triage V3-0, le solveur Pareto et le ré-alignement politique travaillent exclusivement sur des paquets JSON compacts générés par script Python.
2. **Diff déterministe de non-altération** : un script vérifie après chaque passe D1/D2 d'un thème enrichi que les 4 objets `variantes[:4]` de `manifest.json` sont strictement identiques à leur version V2.
3. **Vagues de 3 thèmes maximum** (`max_concurrent_threads_per_session = 6`), **1 session = 1 phase ou vague claire**, arrêt propre après validation locale.
4. **Plafond de retouches** : maximum **1 passe de correction ciblée** après audit avant escalade explicite.
5. **Hygiène Git & Cloudflare** : travailler sur `feat/v3-extension-spectre` ; maintenir `npm run build` et `npm run build:cf` fonctionnels à chaque jalon sans dépendance hors Python standard + `numpy` + `jsonschema`.
