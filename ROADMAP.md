# Visions France V3 · Roadmap, Pré-requis R1–R7 & Architecture Multi-Agents

> Les prérequis R1–R7 sont clos au jalon `8df777d`. La [consolidation](STATE.md) précède le [pilote V3-0](synthese/v3/PROMPT_V3-0.md).
> **28 décembre 2026 · V3-0 close.** [Diagnostic .08](synthese/v3/pilote/diagnostic08/rapport.md) · [Décisions du porteur](synthese/v3/pilote/diagnostic08/arbitrages.json) · [Plan V3-1 approuvé](synthese/v3/PLAN_V3-1.md) · [Mandat de lancement V3-1a](synthese/v3/PROMPT_V3-1a.md). **V3-1a close.** [Rapport](synthese/v3/pilote/europe31a/rapport.md) · [Arbitrages européens](synthese/v3/ARBITRAGES_V3-1a.md) · [Démonstrateur de clôture hors site](synthese/v3/pilote/europe31a/demonstrateur-cloture.html). Le catalogue reste inchangé. V3-1b est livrée pour arbitrage. Le 29 décembre, la [méthode de recherche des philosophies](synthese/v3/METHODE_PHILOSOPHIES.md) ajoute une découverte indépendante avant lecture du catalogue. L’[essai V3-1c](synthese/v3/pilote/essai31c/rapport.md) est livré. Le [mandat V3-0C](synthese/v3/PROMPT_V3-0C.md) est exécuté et [validé localement](synthese/v3/situations/bilan.md). La [lecture V3-2a](synthese/v3/consolidation2a/README.md) est validée localement. L’[étude V3-2b](synthese/v3/consolidation2b2/README.md) est close localement le 29 décembre 2026. Le porteur doit arbitrer avant toute ouverture de V3-2c. L’activation et la publication requièrent des décisions distinctes. R4 .02 reste en échec, .03 à .05 suspendues. Les 45 fiches externes restent fermées.
> **Branche V3** : `feat/v3-extension-spectre` (déploiement cible sur `main` : Cloudflare Workers Static Assets `visions-france` via `web/wrangler.jsonc`).  
> La [référence historique gelée](synthese/v3/baseline_ref.json) précède la consolidation. Pour les verdicts et les trajectoires en vigueur, consulter [l’audit](synthese/rapport-audit.md) et les [scénarios](synthese/scenarios-globaux.md).

---

## 0. Boussole philosophique de la V3 : indépendance des visions, parcimonie et probité budgétaire

**Recherche scientifique proportionnée.** Appliquer le [complément à la charte](synthese/AGENTS.md) pour les études et protocoles à venir. Une recherche ciblée éclaire les hypothèses contestables et laisse place aux options inédites. Au plus cinq méta-analyses existantes par étude, sans minimum. Le [repère du thème 06](synthese/v3/reperes/06-niveau-de-vie.md) illustre la distinction entre pension, niveau de vie, logement et autonomie individuelle.

Visions France **n'est pas un comparateur ou un catalogue de programmes électoraux**. Par construction ([AGENTS.md](AGENTS.md) § 1), le corpus repose sur des **visions politico-philosophiques cohérentes** déduites par principes premiers (incitations économiques, démographie, physique/énergie, capacités administratives, droit). Les programmes des partis viennent ensuite se projeter dans cet espace — **jamais l'inverse**.

**Décision éditoriale du 29 décembre.** La [méthode](synthese/v3/METHODE_PHILOSOPHIES.md) recherche d’abord les philosophies sans catalogue (0A), les confronte à l’offre anonymisée (0B), puis éprouve leurs réponses à des situations concrètes (0C). Chaque question peut éclairer plusieurs variantes, rester sans catégorie ou signaler une priorité absente. La lecture fonctionne depuis les visions comme depuis les situations. La proximité d’une mesure ne vaut aucune adhésion globale. La campagne prépare les arbitrages sans changer le catalogue.

Chaque vision doit rester défendable si les programmes partisans disparaissent. Les fiches servent à repérer des angles morts et à expliquer des rapprochements qualitatifs vérifiés. Aucun taux de couverture ne commande l’ouverture, la conservation ou la suppression d’une variante.

Quatre garde-fous non négociables gouvernent la V3 :
1. **Même exigence pour toute vision.** Le citoyen choisit les priorités politiques. Le porteur décide de la représentation des alternatives et tranche les conventions éditoriales non résolues. Le pilote peut recommander conservation, ajout, retrait, fusion, scission ou rapprochement sans quota intellectuel. La charte et les limites techniques du catalogue courant s’appliquent à toute activation tant qu’une migration explicite n’a pas été approuvée.
2. **Séparation définitive entre poids doctrinaux et flux budgétaires (`R1`)** : un poids de rattachement (`poids_pct`) mesure une fraction de propositions rattachées, **jamais** une fraction de dépenses ou de recettes publiques. Toute interpolation financière linéaire fondée sur `poids_pct` est interdite par défaut.
3. **Conservation explicite des masses d'incertitude (`R3`) et filtres falsifiables symétriques (`R4`)** : l'absence de preuve documentaire augmente l'indétermination déclarée — jamais le hors-spectre doctrinal ni une incompatibilité implicite.
4. **Distinction entre trois verdicts indépendants** : la *validation éditoriale* d'une variante (`SOLID`), l'*intégrité technique de sa simulation* (non-régression `P1`–`P4`) et la *soutenabilité macroéconomique* du programme consolidé (déficits 2032 entre 6,52 % et 7,90 % PIB, dette non stabilisée, 109 conditions suspensives) ne doivent jamais être confondues.

---

## 1. Référence historique V3-−1 · Prérequis R1–R7 levés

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

## 2. Diagnostic historique avant consolidation

### 2.1 Écart entre les deux éditions antérieures
| Indicateur | Édition historique (`STATE.md` pré-V3-−1) | Gel initial V3 (`baseline_ref.json`) |
|---|---:|---:|
| Dossiers `SOLID` / `A_RENFORCER` | 18 / 0 | **16 / 2** (`01-energie-climat`, `12-fiscalite-finances-publiques`) |
| Revue macro globale (`synthese/jury/synthese.json`) | `SOLID` | **`A_RENFORCER`** (synthèse `provisoire`) |
| Dépendances bloquantes / conditions activées / critiques an 1 | 105 / 105 / 32 | **113 (`D001`–`D113`) / 109 / 28** |
| URL dédupliquées de l'audit global | 1 474 | **1 519** (`72,42 %` 2xx/3xx) |
| Dette centrale 2032 (`P1 / P2 / P3 / P4`, % PIB) | `132,25 / 131,67 / 131,26 / 131,38` | **`135,02 / 133,81 / 133,59 / 133,66`** |

### 2.2 État de la couche politique (180 fiches, 551 mesures)
- **Répartition vérifiée** : 180 fiches (82 `unique`, 23 `hybride_pondere`, 75 `hors_spectre`) ; 551 mesures (478 non chiffrées soit `86,8 %`, 73 chiffrées par le parti, 0 par organisme indépendant) ; `hors_spectre_pct` moyen `85,19 %` ; 3 fiches `> 50 %` de couverture, 8 à `50 %`, 1 seule fiche interpolée en V2 (`nouvelle-energie/02`, qui servira de cas de contrôle négatif R1/R2).
- **Asymétrie documentaire par millésime** : 140 fiches `2027`, 33 `votes_declaratif`, 7 `2024_legislatives` — imposant une ventilation systématique par origine documentaire et par acteur dans tout contrôle d'impartialité (R4).
- **Protection contre le biais partisan**. Une absence de rattachement ne justifie jamais un retrait. Toute vision peut faire l’objet du même examen de fond.

---

## 3. Gouvernance éditoriale après V3-0.8

L’[avenant de clôture](synthese/v3/CLOTURE_V3-0.md) dissocie l’instruction éditoriale de la publication de scores partisans. Les contrats et archives du [protocole quantitatif](politique/protocole_v3.json) demeurent. Le [plan V3-1](synthese/v3/PLAN_V3-1.md) reprend la [proposition .08](synthese/v3/pilote/diagnostic08/plan-pilote-propose.md) avec les décisions du porteur. Le [plan .03](synthese/v3/plan-pilote-v3-1.json) reste une référence historique. Les contrôles R1, R3, R4, R5 et le tiers requis pour les litiges continuent de s’appliquer dans leur domaine.

### 3.0 Ce que l’on cherche à représenter

- Les [108 comparaisons](synthese/v3/pilote/diagnostic08/themes.md) signalent [onze cas à réexaminer](synthese/v3/pilote/diagnostic08/recouvrements.md). Une réponse commune sur un exemple peut masquer une différence de principe ou deux décisions cumulables. Étudier le gain et la perte d’information si l’on retire chaque option.
- Codex et Gemini Neon jugent en aveugle sur un socle de connaissances commun, sans provenance, rang, statut ni conclusion attendue. Même qualité de présentation et mêmes objections pour toutes les options. Les agents proposent un verdict motivé. Le porteur tranche les conventions de représentation, les désaccords normatifs et toute modification effective du catalogue.
- Explorer plusieurs choix dans un thème est légitime. Décomposer les décisions et établir les relations de compatibilité avant tout cumul. Un même bénéficiaire, un effectif rare ou une enveloppe partagée exigent un contrôle de cohérence distinct.
- Les [familles transversales](synthese/v3/pilote/diagnostic08/familles.md) décrivent des règles susceptibles de se recouper. Une vision locale peut relever de plusieurs familles ou d’aucune. P1–P4 restent des scénarios nationaux avec leurs propres compromis. Aucun produit systématique familles × thèmes.

### 3.1 Décisions possibles et portée du pilote

- **Niveau 0 · Maintien.** Justifier l’utilité de chaque option et la condition qui rouvrirait le cas.
- **Niveau 1 · Clarification externe.** Expliquer les priorités ou les compatibilités sans modifier droits, bénéficiaires, assiettes, instruments ou flux.
- **Niveau 2 · Recompositions proposées.** Éprouver la meilleure combinaison compatible, le cas de rupture et la variation des paramètres. Documenter les droits perdus et les droits nouveaux. Les variantes examinées ont toutes vocation à justifier trois à cinq mécanismes cohérents. Consigner séparément un instrument manquant qui changerait les droits sans constituer une vision.
- **Activation distincte.** Les historiques restent consultables et reproductibles. Les plafonds actuels (4 à 6 par thème, 9 ajouts, 7 thèmes étendus, 2 sixièmes, 81 au total) encadrent la version publiée. Une révision affectant la charte, les cardinalités ou les scénarios requiert une décision du porteur et un plan de migration. Comptabiliser séparément entrées et sorties. Aucun effacement de l’historique.

### 3.2 Qualification des pièces, exclusions et conception indépendante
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
- **Catalogue courant** · Les schémas acceptent de 4 à 6 variantes par thème. Les lettres sont locales. Voir les [impacts techniques](synthese/v3/IMPACTS_V3-1.md) avant de changer une cardinalité, une référence ou la règle de composition. La comparaison éditoriale est distincte du panier simulable.
- **Ventilation sectorielle (`ventilation-programmes.json`)** : 1 entrée documentée par variante publiée (interdiction de la clé par défaut 30/35/35 de `update_ventilation_bridge.py`).
- **Échéanciers civils (`depenses_civiles`) & `simulation.priorites`** : strictement les **$4 \times 18 = 72$ choix** et conditions activées de `P1`–`P4` (contrôle ensembliste exact des identifiants, jamais par simple cardinalité). Tout échéancier libre vit dans un espace distinct.
- **Corrections inter-thèmes** : conventions existantes `SEC01`–`SEC05` et `DC01`–`DC02`, avec règle explicite d'affectation pour toute correction multi-variantes.

### 4.2 Lecture des rapprochements et des scénarios

La cible B1 est une comparaison qualitative par mesure. Afficher la source, la priorité partagée, le point de rupture, les inconnues et les hypothèses réversibles. Vérification humaine avant toute attribution. Montrer les cas sans rapprochement et les renvois. Présenter les choix par thème et permettre d’ouvrir les preuves. Les proportions descriptives doivent donner le numérateur, le dénominateur, le périmètre et les cas non examinés. Les distinguer des scores doctrinaux.

Lors de la transition B2, isoler les anciennes proximités partisanes, leur classement et leur ACP dans une archive V2 clairement datée ou les masquer tant que le nouveau parcours reste incomplet. Vérifier aussi Panorama, Boussole, initialisation du panier, alertes, exports et reprise budgétaire. Conserver les calculs historiques pour le rejeu. La comparaison directe avec les scénarios sur des choix de variantes identifiables peut subsister séparément. Éprouver une matrice de symboles et de libellés accessibles, sans longueur de barre ni gradient qui suggérerait une intensité inventée. Tester la compréhension avant de figer le visuel.

### 4.3 Publication & Cloudflare Workers (`web/wrangler.jsonc`)
- La compilation destinée à la publication échoue sur toute empreinte incohérente, référence orpheline, population macro inexpliquée ou couche politique invalide (zéro repli silencieux).
- Vérifier le pipeline distant complet (`visions-france` sur Cloudflare Workers Builds : répertoire racine, commande de compilation unique sans double build avec Wrangler, environnement Python/Node verrouillé de bout en bout).

---

## 5. Phases V3 et conditions de passage

| Phase | Objectif | Livrables principaux | Porte de sortie (« Done ») |
|---|---|---|---|
| **Phase V3-−1 · Pré-requis bloquants (R1–R7) & Gel de référence** | Lever intégralement **R1 à R7** avant tout lancement V3 : geler la référence automatisée, arbitrer `01`/`12`/`synthese`, amender la charte et le routage, livrer les contrats V3 (`transfert_budgetaire`, 4 masses, porte juridique 3 scénarios, registre `D001`–`D113`, 4 empreintes, ACP R7, fail-fast Cloudflare), migrer atomiquement les 180 fiches et écrire tous les tests négatifs | `baseline_ref.json`, `STATE.md`/`README.md` synchronisés, `AGENTS.md`/`DESIGN_SPEC.md`/`codex_routing.json` amendés, `registre-dependances.json`, schémas & code V3-−1, 180 fiches migrées (`indeterminee`), batterie de tests négatifs (`nouvelle-energie/02`, `lr/06`, `rn/06`, R1–R7) | **R1–R7 levés 100 %**, `validate_politique.py --full`, `pytest -q`, `npm test`, `npm run build` & `build:cf` 100 % PASS + **contre-audit indépendant (Codex + Gemini) `SOLID`** + **GO humain** |
| **V3-0.1 à .07 · Clôture méthodologique** | Clore la série de lectures et consigner ses limites | Avenant éditorial et arbitrages A/A/B/A | Clôture sans PASS R4. Évaluation quantitative suspendue, aucun GO V3-1 |
| **V3-0.8 · Diagnostic clos** | 18 thèmes, 108 paires et 72 choix de P1–P4 | Avis Codex et Neon, décisions éditoriales et plan approuvé | Démarrage de V3-1a sur demande explicite. Aucun ajout acquis |
| **V3-1a · Europe · Clôture validée** | Six cartes européennes et onze paires témoins examinées à l’aveugle | Guide de premier niveau avec trois conduites à égalité et repère de droit constant. Questions séparées pour les seuls choix indépendants, sacrifice visible immédiatement et accès direct aux visions | Vérifier la compatibilité opérationnelle avant de simuler les ensembles complets |
| **V3-1b · [Remise pour arbitrage](synthese/v3/pilote/energie31b/bilan-commun.md)** | Étudier successivement `06-travail-retraites` puis `01-energie-climat` | Examen symétrique des options historiques et nouvelles. Trois à six variantes, guide transversal ou recomposition substantielle | Arbitrage humain explicite après livraison avant toute modification du catalogue, de la charte, des schémas, de P1–P4 ou recalcul macro |
| **[V3-1c · Étape 0 validée localement](synthese/v3/pilote/essai31c/rapport.md)** | [Essai](synthese/v3/PROMPT_V3-1c.md) sans catalogue sur 06 puis 01, suivi d’une confrontation anonyme avec les variantes | 21 cartes par thème et 12 avis scellés. Choix des horaires en équipe et priorités de raccordement explicités | Trancher la garantie de pension, le reclassement infructueux et la portée de la maîtrise des barrages. Relecture approuvée |
| **[V3-0C · Validée localement le 29 décembre 2026](synthese/v3/situations/bilan.md)** | Les deux pilotes et les seize autres thèmes couvrent 36 situations et 98 questions confrontées aux 72 visions | [Cartographie](synthese/v3/situations/cartographie.html), 106 avis contrôlés et 23 rapprochements partiels avec les programmes | [Registre scellé](synthese/v3/situations/arbitrages.json). Accord de principe sur une cinquième vision en 06, quatre autres décisions ouvertes. La compréhension humaine reste à vérifier |
| **[V3-2a · Validée localement le 29 décembre 2026](synthese/v3/consolidation2a/README.md)** | Les 36 entrées distinguent conflit de valeurs, pouvoir de décision existant et pénurie à prévenir | 98 questions reliées, dont 62 en seconde lecture | 392 statuts inchangés et quatre décisions encore ouvertes. |
| **[V3-2b · Étude close localement le 29 décembre 2026](synthese/v3/consolidation2b2/README.md)** | Partir du [cahier du 06](synthese/v3/consolidation2a/cahier-06.md) et comparer hors catalogue un droit personnel et une garantie familiale à coût égal | [Deux textes et protocole de lecture](synthese/v3/consolidation2b2/lecture.md) et [annexe](synthese/v3/consolidation2b2/annexe.md) | Avis éditorial favorable à un test de compréhension. Financement et faisabilité à établir. Arbitrage humain requis avant V3-2c |
| **V3-2c · Prototype** | Thèmes et visions, situations, principes transversaux | Parcours hors site, retour aux preuves et aux compromis de P1–P4 | Compréhension humaine à vérifier |
| **V3-2d · Intégration conditionnelle** | Soumettre `synthese/v3/plan-extension-v3.json` avant activation. Appliquer le plan de migration aux seules décisions approuvées, par trois thèmes maximum | Références, dépendances, budgets, jury SOLID, contrôles du § 3, non-régression et retour arrière | Arbitrage humain explicite, tests réservés sur autorisation distincte, aucune publication automatique |
| **V3-3 · Consolidation** | Actualiser les sources partisanes et vérifier les rapprochements qualitatifs par mesure, y compris les abstentions. Consolider les dépendances et la synthèse | Guide de correspondances, sources datées, limites par acteur et millésime, matrice et audit macro | Contrôle humain des attributions, R1 et R5, non-régression P1–P4, vérification des sources et de la symétrie du traitement |
| **V3-4 · Interface et recette** | Finaliser la lecture B1 et la transition depuis B2, le catalogue approuvé et la comparaison aux scénarios | Tests de compréhension, accessibilité et Playwright sur mobile et bureau, vérification des exports et de Cloudflare | Aucune précision partisane injustifiée, tests web et builds réussis, validation de publication distincte |

---

## 6. Architecture multi-agents, alignement `codex_routing.json` & maîtrise des coûts

| Rôle / Tâche V3 | Circuit & modèle effectif | Isolement & usage strict |
|---|---|---|
| **Orchestration principale** | `Gemini Neon` / **`high`** *(session Antigravity, propriété `agy`)* | Pilotage de phase, exécution des contrôles déterministes, lancement des workers Codex bornés et coordination des contre-audits ; **jamais évaluateur aveugle** sur les fiches nominatives |
| **Critique et contrôle de procédure** | Codex `gpt-6.3-astra` / **`high`** (`roles.critique` & `roles.quality_gate`) | Vérification du masquage, fidélité des cartes, objections et audit technique intermédiaire. Lecteurs distincts du jury et des évaluateurs aveugles. |
| **Jury éditorial indépendant (`jury-editorial`)** | Codex `gpt-6.3-astra` / **`xhigh`** (lecture seule, contexte isolé) | Distinct de `quality_gate/high` : validation finale `SOLID` des thèmes Niveau 2, de `synthese/jury/synthese.json` et relecture UI V3 |
| **Conception Niveau 2, Rédaction D1 & Re-projection** | Codex `gpt-6.2-astra` / **`high`** | `architecte-variantes` (hors partis), `redacteur-schema` (D1), `analyste-alignement` |
| **Code, scripts, collecte, D2 JSON & Frontend** | Codex `gpt-6.2-sol` / **`medium`** | Scripts Python/TS, schémas, tests contradictoires, `benchmark-voisins` (`--search`), `collecteur-programme`, D2 JSON, `dev-frontend` (< 100 K contexte) |
| **QA Visuelle Playwright (`qa-visuelle`)** | Codex `gpt-6.1-terra` / **`medium`** | 2–4 captures ciblées par passe (1440×900 & 390×844, clair/sombre) |
| **Contrôles mécaniques & Journal (`journal-phase`)** | `Gemini Helium` / **`low`** *(ou Codex `gpt-6-luna` / `low`)* | Journal `CURRENT_PHASE_DEV.md` + append `HISTORIQUE.md` en fin de vague/jalon uniquement |
| **Évaluation en aveugle et documentation** | `evaluateur-aveugle` sur Codex et Gemini Neon High via agy en contexte séparé | [Consigne commune](synthese/v3/GRILLE_V3-1.md), deux résultats scellés puis contradiction. `quality-gate` contrôle la procédure, `jury-editorial` reste distinct. Synchronisation documentaire en fin de phase validée. |

### Garde-fous opérationnels
- **Concurrence bornée** : respecter `max_concurrency: 2` pour les workers lourds Codex (`config/codex_routing.json`).
- **Zéro requalification redondante** : persister les paquets de qualification versionnés par mesure et par thème ; comptabilité de tokens ventilée (*extraction / qualification / arbitrage / rédaction / jury / reprises*).
- **1 session = 1 phase ou vague verticale claire** ($\le 3$ thèmes max), avec arrêt propre et contrôle complet avant la phase suivante.
