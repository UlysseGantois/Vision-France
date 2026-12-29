# Visions France · Architecture et fonctionnement du code

Ce guide décrit l’application **Visions France V2** (phases −1 à 3 closes sur la branche `feat/v2-recadrage-ux-politique`, référence historique `7a1bfa9`) et les contrôles de la branche V3. Pour simplement ouvrir le site, voir le [guide de démarrage](README.md).

**Le site fonctionne en deux temps.** Avant publication, Python lit les dossiers, vérifie les calculs et prépare des fichiers JSON. Après publication, React charge ces fichiers et calcule les effets d’une sélection libre dans le navigateur. Les trajectoires nationales des quatre programmes, plus complexes, sont calculées à l’avance.

Un serveur HTTP qui distribue le contenu de `web/dist/` suffit donc pour le site. Il n’y a ni base de données à démarrer, ni API Python à appeler à chaque clic. L’ancienne interface Streamlit suit un autre chemin et nécessite un processus Python pendant la consultation.

[Vue d’ensemble](#1-vue-densemble) · [Données](#2-données-de-référence) · [Scripts Python](#3-ce-que-font-les-scripts-python) · [Calculs](#4-du-coût-des-variantes-aux-comptes-nationaux) · [Compilation](#5-comment-python-fabrique-le-site) · [React](#6-ce-qui-se-passe-dans-le-navigateur) · [Streamlit](#7-place-de-streamlit) · [Vérifications](#8-développer-vérifier-et-diagnostiquer)

## 1. Vue d’ensemble

```mermaid
flowchart TD
    T["themes/ · dossiers et manifestes"] --> S["synthese/ · programmes et comptes"]
    T --> A["Audit des sources et avis du jury"]
    S --> A
    T --> B["web/scripts/build_data.py"]
    S --> B
    A --> B
    POL["politique/ · 10 acteurs × 18 thèmes"] --> B
    E["app/engine.py · calcul Python"] --> B
    B --> C["Catalogue et fichiers JSON"]
    C --> V["Vite · compilation de React"]
    V --> W["web/dist/ · site statique"]
    T --> P["app/data_loader.py"]
    S --> P
    P --> L["Interface Streamlit"]
    E --> L
```

Les flèches représentent des dépendances de données ou de code. **Lancer la compilation web ne réécrit ni les dossiers ni la synthèse.** La production éditoriale, la vérification d’une édition et la construction du site sont trois opérations distinctes.

Pour suivre un choix de bout en bout, partez du [manifeste du logement](themes/05-logement-urbanisme/manifest.json), passez à [build_data.py](web/scripts/build_data.py), puis à [main.tsx](web/src/main.tsx) et au [moteur du navigateur](web/src/engine.ts). Pour suivre une courbe de dette, commencez directement à la section 4.

## 2. Données de référence

### Un même choix existe sous plusieurs formes

Dans `themes/05-logement-urbanisme/`, le [dossier](themes/05-logement-urbanisme/dossier.md) expose le raisonnement et la [critique](themes/05-logement-urbanisme/notes/04_critique.md) en relève les fragilités. Le manifeste JSON fournit les valeurs exploitables par le code. **Modifier un montant dans le seul texte du dossier ne modifie pas le budget calculé.**

Le [référentiel](themes/taxonomy.json) fixe les identifiants des 18 thèmes. Un identifiant de variante doit être unique dans tout le corpus. Le moteur s’en sert pour retrouver le thème propriétaire et appliquer les corrections. Les quatre pôles de navigation sont définis séparément dans `build_data.py`.

| Où se trouve le choix de logement de P2 ? | Représentation |
|---|---|
| Manifeste du thème | L’entrée de `variantes` dont `id` vaut `choc_offre_georgiste` contient les mécanismes et `impact_budgetaire_annuel_mdeur`. |
| [Scénarios publiés](synthese/scenarios-globaux.json) | Chaque entrée de `programmes[].choix[]` associe `theme_id`, `variante_id` et un ajustement propre au programme. |
| Catalogue web | `themes[].options[]` conserve le budget sous `budget` et une version courte des effets macroéconomiques. La justification complète reste dans la fiche du thème. |
| État de React | Le type [Selection](web/src/types.ts) associe chaque thème choisi à une variante. Un thème absent reste à choisir. |

Exemple de sélection partielle, valide pendant la composition d’un programme.

```json
{
  "02-industrie-souverainete": "comp-horizontale",
  "05-logement-urbanisme": "choc_offre_georgiste"
}
```

### Les fichiers de synthèse ont des rôles différents

| Fichier dans `synthese/` | Question à laquelle il répond |
|---|---|
| [_input_audit.json](synthese/_input_audit.json) | À partir de quels manifestes et de quelles règles la synthèse a-t-elle été préparée ? Cet inventaire contient aussi les budgets normalisés et les dépendances. |
| [matrice-dependances.json](synthese/matrice-dependances.json) | Quels choix se renforcent, se concurrencent ou exigent un préalable ? Le [rapport associé](synthese/rapport-interdependances.md) expose les arbitrages. |
| [modele-macro.json](synthese/modele-macro.json) | Quelles corrections, hypothèses économiques, bases fiscales et règles de financement sont appliquées ? Le modèle contient aussi un résumé des trajectoires attendues. |
| [ventilation-programmes.json](synthese/ventilation-programmes.json) | Comment répartir les dépenses entre fonctionnement, investissement et transferts, puis les inscrire dans le temps ? |
| [scenarios-globaux.json](synthese/scenarios-globaux.json) | Quels choix et conditions composent chaque programme ? On y trouve également les budgets consolidés et les résultats annuels détaillés. |
| [audit-qualite.json](synthese/audit-qualite.json) | Quels documents ont été évalués, avec quelles notes, réserves et mesures réseau ? |

Le dossier [instantane-audit/](synthese/instantane-audit/README.md) conserve la référence antérieure. Le [résumé](synthese/_resume.md) reprend les résultats centraux et renvoie aux décisions complémentaires. Le gel antérieur à la consolidation reste dans [baseline_ref.json](synthese/v3/baseline_ref.json).

### La couche politique (`politique/`, isolée du corpus)

`politique/acteurs.json` recense les 10 acteurs retenus (nom officiel, repère textuel, palettes clair/sombre vérifiées WCAG, sans étiquette idéologique). `politique/alignements/<acteur_id>.json` stocke 18 fiches thématiques par acteur (180 fiches, 551 mesures sourcées, 207 URL distinctes), validées contre [schemas/alignement_politique.schema.json](schemas/alignement_politique.schema.json) par [scripts/validate_politique.py](scripts/validate_politique.py) (`--full`, avec option `--check-http`). Cette couche ne modifie ni `themes/` ni `synthese/`.

## 3. Ce que font les scripts Python

### Produire une édition

Les outils de production servent à rédiger ou à réviser le corpus. Leur exécution peut appeler des modèles et modifier des livrables. Il n’est pas nécessaire de les lancer pour développer l’interface.

1. [pipeline_tools.py](scripts/pipeline_tools.py) prépare les consignes de rédaction et de correction par thème. `check_dossier()` extrait notamment les identifiants, les liens et des contrôles de budget. [codex_worker.py](scripts/codex_worker.py) choisit le modèle selon la [configuration de routage](config/codex_routing.json), lance Codex et conserve l’état des tâches et les compteurs d’usage.
2. [validate_manifests.py](scripts/validate_manifests.py) contrôle la présence et la longueur du dossier, le [schéma JSON](schemas/manifest.schema.json), les identifiants, les bornes et le solde. `--strict-all` exige les 18 thèmes. `--strict-urls` rend obligatoires certains champs de liens. La réponse des serveurs est mesurée séparément.
3. [audit_manifests.py](scripts/audit_manifests.py) construit l’inventaire par `build_audit()`. Cette fonction renvoie les données en mémoire. Lancer le script directement écrit `_input_audit.json`. Les rapprochements de mots entre thèmes signalent des risques de double compte à examiner.
4. [run_synthese.py](scripts/run_synthese.py) orchestre la production de la matrice, du modèle et des programmes, puis la critique et une éventuelle correction. [synthese_constraints.py](scripts/synthese_constraints.py) élimine les choix incompatibles et cherche des sélections réalisables. Ces exemples vérifient la faisabilité sans classer les politiques.
5. Le traitement travaille dans un répertoire intermédiaire. Avant publication, il vérifie les résultats et s’assure que les entrées n’ont pas changé. Le mode `uv run --no-sync python scripts/run_synthese.py --dry-run` utilise les cas simulés de [dry_run_synthese.py](scripts/dry_run_synthese.py). Il teste l’enchaînement des étapes. Les comptes réels disposent de leurs propres contrôles.

### Recalculer les quatre trajectoires et les décisions complémentaires

Depuis la racine, `uv run --no-sync python scripts/publish_macro.py` recalcule les comptes annuels, leur résumé et les tableaux avant publication locale. [arbitrages_macro.py](scripts/arbitrages_macro.py) produit quatre chemins par vision de 2028 à 2037. [replis_macro.py](scripts/replis_macro.py) mesure l’incidence sur les cas types, les reports en cas de choc et l’écart au solde primaire qui stabiliserait la dette. Les résultats se trouvent dans `modele-macro.json`, sous `simulation.arbitrages_complementaires` et `simulation.replis_complementaires`. Les trajectoires centrales 2027–2032 restent dans `scenarios-globaux.json`. Le test H garde ses propres cibles.

`check_synthese.py` reproduit les calculs et les tableaux. Après modification des pièces évaluées, un nouvel avis indépendant et la vérification des empreintes sont nécessaires avant agrégation. `audit_deterministe.py --reuse-http` conserve la date et les réponses du relevé initial et refuse toute URL inconnue. La publication locale ne déploie rien sur Cloudflare.

Deux utilitaires concernent l’environnement de travail. [check_codex_profiles.py](scripts/check_codex_profiles.py) vérifie les profils d’agents et [integrate_delivery.py](scripts/integrate_delivery.py) sert à intégrer les livraisons Git.

### Vérifier une édition existante

```mermaid
flowchart TD
    I["Charte, référentiel et manifestes"] --> F["build_audit · inventaire recalculé"]
    F --> K["check_synthese.py"]
    D["Inventaire publié et comptes"] --> K
    F --> R["audit_deterministe.py"]
    D --> R
    T["Dossiers, critiques et liens"] --> R
    R --> N["audit-deterministe.json"]
    N --> G["aggregate_audit.py"]
    J["Avis du jury et empreintes"] --> G
    G --> Q["audit-qualite.json et rapport-audit.md"]
```

**Cohérence de la synthèse.** [check_synthese.py](scripts/check_synthese.py) reconstruit l’inventaire et le compare à celui publié. Il contrôle ensuite les références, la matrice, les programmes, les budgets et les documents associés. Dans l’édition actuelle, il appelle aussi les contrôles du passage budgétaire, du simulateur et des tableaux.

**Évaluation documentaire.** [audit_deterministe.py](scripts/audit_deterministe.py) collecte les liens, contrôle leur accessibilité et enregistre les résultats dans `audit-deterministe.json`. Les champs `http`, `http_synthese` et `http_global` couvrent respectivement les thèmes, la synthèse et leur union dédoublonnée. Un lien commun aux deux ensembles ne compte qu’une fois au niveau global.

[aggregate_audit.py](scripts/aggregate_audit.py) rapproche ces mesures des [avis du jury](synthese/jury/) et des [empreintes de la revue](synthese/empreintes-audit.json). Une empreinte SHA-256 sert ici à reconnaître le contenu d’un fichier. Si le texte évalué change, une nouvelle mesure réseau ne suffit pas à justifier la reprise de son ancienne note. La commande écrit le JSON de qualité et le [rapport lisible](synthese/rapport-audit.md).

## 4. Du coût des variantes aux comptes nationaux

### Budget à cinq ans et alertes de compatibilité

[app/engine.py](app/engine.py) définit le calcul Python de référence, indépendant de Streamlit. `Engine` indexe les variantes, construit les relations et vérifie que chaque variante choisie appartient au bon thème. `choices()` transforme les lignes d’un programme en dictionnaire de sélection.

`Engine.calculate()` additionne les dépenses et les recettes des variantes, puis applique chaque correction dont **toutes** les `variantes_requises` sont présentes. Le moteur conserve le brut, l’ajusté et la liste des corrections actives. Les bornes du solde croisent les extrêmes.

```text
Solde défavorable = recettes minimales − dépenses maximales
Solde central     = recettes centrales − dépenses centrales
Solde favorable   = recettes maximales − dépenses minimales
```

**Exemple vérifiable avec P2.** [Estimation ordre de grandeur] Montants annuels en milliards d’euros constants 2026 à cinq ans, avant financement national. Calcul à partir des 18 choix du [programme](synthese/scenarios-globaux.json) et des corrections du [modèle](synthese/modele-macro.json).

| Étape | Dépenses | Recettes | Solde |
|---|---:|---:|---:|
| Somme des variantes | 17,106050 | 11,628786 | −5,477264 |
| Effet cumulé de C001, C004, C016 et C017 | −7,770000 | −7,770000 | 0 |
| Après consolidation | 9,336050 | 3,858786 | −5,477264 |

Ici, les quatre corrections retirent le même montant des deux côtés. Un test limité au solde laisserait passer leur omission. C’est pourquoi la compilation compare également les dépenses, les recettes et les identifiants des corrections.

Le navigateur applique les mêmes règles de sélection dans [engine.ts](web/src/engine.ts). Python utilise `Decimal`. TypeScript emploie des nombres JavaScript et arrondit les opérations à neuf décimales. Les [tests web](web/tests/engine.test.mjs) confrontent les résultats aux programmes publiés et couvrent aussi des sélections partielles.

| Structure | Règle de lecture |
|---|---|
| `edges` | `left` et `right` identifient les thèmes, `a` et `b` les variantes. Si `b` est vide, toute variante choisie à droite peut activer le lien. |
| `required` | Si la variante de départ est choisie et son thème cible encore vide, un conflit signale le choix manquant. Une fois la cible remplie, les règles de compatibilité prennent le relais. |
| `alerts` | Les liens actifs sont regroupés par catégorie et paire de thèmes, ou par ressource en concurrence. Le nombre d’alertes peut donc être inférieur au nombre de liens actifs. |

Par exemple, la dépendance D001 relie `nucleaire-pilotable` au thème de l’industrie. Choisir le nucléaire sans variante industrielle déclenche une alerte. Choisir ensuite une variante industrielle peut laisser une condition à instruire. L’alerte ne modifie pas automatiquement le montant du budget.

### Trajectoires annuelles de 2027 à 2032

[passage_budgetaire.py](scripts/passage_budgetaire.py) vérifie que la ventilation des 72 options et des corrections retombe sur les montants des manifestes et des programmes. Il rapproche le budget à cinq ans des échéanciers et contrôle l’annexe des [comptes](synthese/coherence-budgetaire.md).

[simulate_macro_trajectories.py](scripts/simulate_macro_trajectories.py) part de ces données et des hypothèses de `modele-macro.json`. Le calcul passe par `scenario()` pour chaque programme, puis par `verify()` pour vérifier l’ensemble.

1. `sector_ledger()` et `sector_budget()` répartissent les mesures sectorielles selon leur calendrier réel ou proposé.
2. `national_ledger()` évalue le financement national, dont la CSG, la TVA et la revalorisation des pensions.
3. `annual_budget()` réunit les flux. `trajectory()` calcule leur effet sur l’activité, les recettes, les intérêts et la dette. Le choc de taux touche les nouveaux emprunts et les montants refinancés.
4. `verify()` compare les résultats recalculés aux trajectoires du modèle, aux simulations détaillées des programmes et au ratio de dette de chaque année du calendrier.

Le calcul distingue les mesures exprimées aux prix de 2026 des comptes nationaux en euros courants. Le déficit dépend également des comptes de départ et des effets sur l’économie. Le solde sectoriel de P2 ne suffit donc pas à tracer sa courbe de dette.

[macro_tables.py](scripts/macro_tables.py) contrôle la correspondance entre ces résultats, les tableaux Markdown publiés et le [registre de financement](synthese/registre-financement.md). Un changement de modèle peut obliger à actualiser à la fois les JSON et les tableaux destinés au lecteur.

## 5. Comment Python fabrique le site

Les commandes de [web/package.json](web/package.json) appellent `npm run data`, qui exécute [web/scripts/build_data.py](web/scripts/build_data.py) avec uv. La fonction `compile_data()` lit les sources, construit les objets et écrit uniquement les fichiers dont le contenu a changé, par remplacement atomique.

1. Elle vérifie que les 18 thèmes correspondent aux notes disponibles. Elle retrouve la synthèse avec `audit_deterministe.synthesis()`, en privilégiant la publication complète, puis le traitement final indiqué par le résumé, puis l’archive.
2. Elle vérifie les empreintes des trois pièces de chaque thème et celles de la synthèse. Quand les empreintes de l’édition active sont disponibles, elle compare également l’audit enregistré à `aggregate_audit.assemble()`.
3. Elle contrôle les trajectoires et transforme la ventilation en catégories utilisables par React. Par exemple, la clé Python `investissement` devient `investissement_productif` dans `allocations`.
4. Elle recalcule chaque programme avec `Engine.calculate()`. Les 18 choix, l’absence de conflit bloquant, le budget ajusté et les corrections doivent correspondre à la publication.
5. Via [web/scripts/political_data.py](web/scripts/political_data.py), elle joint les 10 acteurs et 180 fiches politiques au catalogue, précalcule les 10 cadres de projection ACP 2D déterministe (global + 4 pôles × `all` / `2027`, distance euclidienne, poids non renormalisés) et filtre les faux prérequis sur positions pondérées.

| Sortie générée | Contenu et utilisation |
|---|---|
| `web/src/generated/catalog.json` | Index des thèmes, variantes, pôles, programmes, notes et taux HTTP. Importé directement dans le code JavaScript. |
| `web/public/data/<theme_id>.json` | Une fiche par thème avec diagnostic, variantes complètes, dossier, critique, notes par axe et sources. |
| `relations.json` | 1 139 relations, 105 prérequis, sept corrections et les ventilations de l’édition actuelle. |
| `comparison.json` | Programmes complets, trajectoires, hypothèses fiscales, références, avis global et texte de cohérence budgétaire. |
| `political.json` | 10 acteurs, 180 fiches politiques validées et les 10 projections ACP 2D déterministes. |
| `book.json` et `register.json` | Textes Markdown des scénarios et du registre, disponibles si les documents sources existent. |

Tous les fichiers de ce tableau sauf le catalogue sont placés dans `web/public/data/`. Le catalogue distingue `ready`, qui indique la présence des pièces de synthèse requises, et `draft`, qui signale une source de travail ou une édition provisoire. Une synthèse disponible peut donc être provisoire.

La commande `build` enchaîne la génération, `tsc --noEmit` pour contrôler les types, puis Vite. La [configuration Vite](web/vite.config.ts) active React et Tailwind CSS et utilise des chemins relatifs. Le résultat dans `web/dist/` comprend la page HTML, le JavaScript, les styles et `data/`. Publiez cet ensemble depuis la même compilation pour que le catalogue corresponde aux fiches servies.

## 6. Ce qui se passe dans le navigateur

[main.tsx](web/src/main.tsx) lit la partie de l’adresse après `#` et écoute `hashchange`. Le composant principal conserve en mémoire la sélection, le dernier thème consulté et les filtres de navigation. Un changement de vue préserve les choix. Un rechargement complet les réinitialise. Seule la préférence de thème clair ou sombre est ici conservée dans `localStorage`, sous la clé `vf-mode`.

```mermaid
sequenceDiagram
    participant U as Lecteur
    participant R as React
    participant S as Serveur statique
    participant M as engine.ts
    U->>R: Ouvrir le configurateur
    opt Relations absentes du cache
        R->>S: GET ./data/relations.json
        S-->>R: Relations et corrections
    end
    U->>R: Changer la variante logement
    R->>M: calculate avec la nouvelle sélection
    M-->>R: Budget brut, ajusté et alertes
    R-->>U: Actualiser les montants et les alertes
```

[shared.tsx](web/src/shared.tsx) importe le catalogue et définit `Resource<T>`. Ce composant charge `./data/<nom>.json` avec `fetch`, conserve le résultat dans une `Map` en mémoire et permet de réessayer après une erreur. Ainsi, le configurateur et la carte peuvent partager le même fichier déjà chargé. Les formes attendues des données sont décrites dans [types.ts](web/src/types.ts).

| Adresse | Composant et responsabilité |
|---|---|
| `#accueil` | Page de garde citoyenne et trois portes d’entrée (navigation V2 4+1, trois profondeurs de lecture, sélecteur d’unités `Md€/an` et glossaire inline). |
| `#theme/05-logement-urbanisme` | [Reader.tsx](web/src/Reader.tsx) et [Positions.tsx](web/src/Positions.tsx) chargent la fiche du thème, présentent les 4 variantes et les rattachements partisans masqués par défaut (révélation locale ou globale). |
| `#programme` | [Configurator.tsx](web/src/Configurator.tsx), [MixViews.tsx](web/src/MixViews.tsx), [mix.ts](web/src/mix.ts) et [political.ts](web/src/political.ts) gèrent la sélection et le mixage (zéro, P1–P4 ou acteur), l’annulation, le chargement strict `unique` à 100 %, l’interpolation hybride > 50 % et la Boussole sans renormalisation. |
| `#comparaison` | [Compare.tsx](web/src/Compare.tsx), [Panorama.tsx](web/src/Panorama.tsx) et [ProximityMap.tsx](web/src/ProximityMap.tsx) confrontent les 4 scénarios (et leur stress-test macro 2027–2032 séparé) ainsi que le Panorama 18×10, le face-à-face mobile à 390 px et la Carte de proximité 2D (avec liste accessible équivalente). |
| `#methode` / `#cockpit` / `#carte` | [Cockpit.tsx](web/src/Cockpit.tsx) et [Graph.tsx](web/src/Graph.tsx) regroupent l’entrée *Méthode & Audit* : qualité du corpus, liens HTTP et graphe complet des 1 139 interdépendances. |

[PoliticsContext.tsx](web/src/PoliticsContext.tsx) et [programState.ts](web/src/programState.ts) gèrent l’état indépendant de révélation des partis par vue ainsi que l’historique d’annulation du mixage.

**Pour suivre une courbe**, ouvrez [MacroComparison.tsx](web/src/MacroComparison.tsx) et [macro.ts](web/src/macro.ts). La fonction `macroYear()` retrouve une année dans `programme.simulation.chemins[shock]`. Les clés `central`, `plus50` et `plus100` désignent le scénario de référence et deux hausses de taux de 0,5 et 1 point. Dans la [simulation de P2](synthese/scenarios-globaux.json) pour 2032, `dette_pib_pct` vaut respectivement 131,67 %, 132,83 % et 134,01 % du PIB après arrondi. Changer de courbe sélectionne une série déjà calculée. Une sélection libre ne possède pas ces séries.

**Pour corriger le rendu d’un dossier**, [document.ts](web/src/document.ts) analyse le Markdown avec `marked` et traite les séparateurs qui risqueraient de devenir des titres. [Markdown.tsx](web/src/Markdown.tsx) reconstruit les éléments React à partir des balises admises et crée le sommaire. Les styles communs résident dans [styles.css](web/src/styles.css), avec des feuilles dédiées à la comparaison, aux courbes et au graphe.

## 7. Place de Streamlit

Le prototype reste exécutable et couvert par [test_app_engine.py](tests/test_app_engine.py), notamment avec `AppTest`. Depuis la racine, après installation des dépendances Python, lancez-le séparément.

```powershell
uv run --no-sync streamlit run app/streamlit_app.py
```

- [data_loader.py](app/data_loader.py) lit directement les fichiers du dépôt, convertit les nombres décimaux JSON en `Decimal` et tient compte de la date de modification et de la taille pour son cache. Il choisit le répertoire de synthèse indépendamment du compilateur web.
- [streamlit_app.py](app/streamlit_app.py) crée le moteur et gère quatre onglets, l’explorateur, le programme à la carte, le comparateur et la carte. Les choix sont conservés dans `st.session_state` et le calcul s’exécute en Python.
- [readers.py](app/readers.py) présente les thèmes, [charts.py](app/charts.py) construit les graphiques et [documents.py](app/documents.py) prépare notamment les exports JSON et Markdown.

Le compilateur web importe `app.engine` sans exécuter `streamlit_app.py`. Une évolution de l’interface Streamlit peut donc rester locale. Une évolution du moteur Python impose de vérifier aussi les résultats du site React.

## 8. Développer, vérifier et diagnostiquer

Consultez les instructions de reproduction du [diagnostic V3-0.6](synthese/v3/pilote/diagnostic06/reproduction.md) et de l’[expérience interne V3-0.7](synthese/v3/pilote/experience07/reproduction.md). Les [déterminants de l’accord](synthese/v3/pilote/experience07/determinants.md) précisent le rôle des inférences.

La [clôture du 28 décembre 2026](synthese/v3/CLOTURE_V3-0.md) conserve le [protocole quantitatif](politique/protocole_v3.json) pour le rejeu. R4 a échoué en .02 et les comparaisons .03 à .05 restent suspendues. La [feuille de route](ROADMAP.md#42-lecture-des-rapprochements-et-des-scénarios) prévoit une lecture qualitative par mesure et l’isolement des anciennes proximités partisanes et de leur ACP. Pour le [diagnostic V3-0.8](synthese/v3/pilote/diagnostic08/rapport.md), Neon High a examiné six lots et six contre-épreuves via `agy`. Le [contre-audit](synthese/v3/pilote/diagnostic08/contre-audit.md) documente les deux lectures transversales retenues. Les validateurs et les deux builds ont réussi.

### Évaluation en aveugle du pilote V3-1

Le profil configuré `evaluateur-aveugle` suit la [grille commune](synthese/v3/GRILLE_V3-1.md). Selon le [plan approuvé](synthese/v3/PLAN_V3-1.md), Codex et Gemini Neon High via `agy` reçoivent le même dossier de fond et les mêmes cartes anonymisées dans deux contextes indépendants. Seuls les pseudonymes et l’ordre varient. Chaque évaluateur scelle son avis avant la confrontation anonymisée. Le contrôle de procédure et le jury éditorial interviennent séparément.

V3-1a a soumis six cartes européennes et onze paires témoins à huit lectures en aveugle. [Rapport](synthese/v3/pilote/europe31a/rapport.md) · [Décisions du porteur](synthese/v3/ARBITRAGES_V3-1a.md) · [Rejeu](synthese/v3/pilote/europe31a/rejeu.md). Le [démonstrateur de clôture hors site](synthese/v3/pilote/europe31a/demonstrateur-cloture.html) applique les décisions du porteur. Les questions indépendantes permettent d’explorer les choix. Avant toute simulation, il faut vérifier la compatibilité opérationnelle des mesures. Seuls les ensembles complets peuvent être simulés. Le [plan de migration](synthese/v3/IMPACTS_V3-1.md) précise les contrôles requis avant activation.

Le rejeu historique conserve le registre sans décisions et le démonstrateur scellé. Pour contrôler séparément la version de clôture, exécuter `uv run --no-sync node scripts/v31_recette_cloture.mjs`. La [recette de clôture](synthese/v3/pilote/europe31a/recette-cloture.json) vérifie au clavier les quatre visions et les trois conduites, y compris leur comparaison simultanée. La compréhension par des citoyens reste à tester.

Après le [bilan V3-1b](synthese/v3/pilote/energie31b/bilan-commun.md), l’[essai V3-1c](synthese/v3/PROMPT_V3-1c.md) a appliqué la [méthode révisée](synthese/v3/METHODE_PHILOSOPHIES.md) sur 06 puis 01. Le [rapport de l’étape 0](synthese/v3/pilote/essai31c/rapport.md) documente 21 cartes par thème et 12 avis scellés de Codex et Neon High. La validation locale du 29 décembre 2026 a couvert les 18 manifestes, 35 tests ciblés, la vérification TypeScript (`tsc`) et la compilation Vite hors site. La [grille commune](synthese/v3/GRILLE_V3-1.md) éprouve chaque option sans distinction d’origine. Trois à six variantes, un guide ou une recomposition peuvent être proposés hors catalogue. Conserver les 72 choix de P1–P4 comme référence. Un arbitrage humain explicite conditionne toute migration, y compris la révision éventuelle de la charte et de `minItems`, les substitutions dans P1–P4 et le recalcul macro de la proposition.

**V3-0C · Validation locale du 29 décembre 2026.** Les lecteurs isolés ont reçu la [consigne en situation](synthese/v3/GRILLE_SITUATIONS.md) du [mandat](synthese/v3/PROMPT_V3-0C.md). La [grille de découverte et de confrontation](synthese/v3/GRILLE_PHILOSOPHIES.md) reste disponible pour le rejeu de V3-1c. Les [18 dossiers](synthese/v3/situations/README.md) documentent 106 avis et 23 rapprochements partiels avec les programmes. Les attributions exigent une vérification humaine avant diffusion.

Le contrôle strict se relance avec `uv run --no-sync python synthese/v3/situations/verifier.py`. Il a réussi, ainsi que 44 tests Python et deux tests d’état de l’interface. TypeScript sans émission et Vite ont validé les données déjà générées. La suite intégrale et le test de compréhension humaine restent à effectuer.

**[V3-2a](synthese/v3/consolidation2a/README.md) · Validation locale du 29 décembre 2026.** La commande `uv run --no-sync python synthese/v3/consolidation2a/verifier.py` vérifie les liens locaux, le registre et les sept scellés antérieurs. Elle rejoue le contrôle strict V3-0C. Les contrôles séparés ont réussi pour les 18 manifestes, 37 tests Python ciblés et deux tests d’état web. TypeScript et Vite ont validé la compilation hors site sur les données existantes.

**[V3-2b.2](synthese/v3/consolidation2b2/README.md) · Clôture locale du 29 décembre 2026.** La confrontation entre Codex et Gemini Neon High via `agy` a produit quatre avis scellés sous masquage partiel. Chaque avis porte sur six cartes et six paires. Le rejeu hors ligne `uv run --no-sync python -B synthese/v3/consolidation2b2/verifier.py` a réussi, y compris les contrôles V3-2b, V3-2a et V3-0C, les seuils et les 108 soldes. Les contrôles distincts ont réussi pour les 18 manifestes, 48 tests Python ciblés et deux tests d’état web. TypeScript a vérifié les types sans émission et Vite a compilé dans un répertoire temporaire sans données publiques ni régénération.

Depuis la racine, utilisez Python 3.12 ou ultérieur, uv, Node.js 22.12 ou ultérieur et npm. Sur macOS ou Linux, remplacez `npm.cmd` par `npm`. Les versions Python sont définies dans [pyproject.toml](pyproject.toml) et `uv.lock`. L’ancien `requirements.txt` est incomplet.

```powershell
# Installation initiale depuis les fichiers de verrouillage
uv sync --locked
npm.cmd --prefix web ci

# Développement local
npm.cmd --prefix web run dev
```

Vite actualise l’interface pendant les modifications de React et des styles. Après une modification des sources Python ou éditoriales, régénérez les données avec `npm.cmd --prefix web run data`. Les commandes `dev`, `build` et `test` lancent également cette génération, via `pretest` dans le dernier cas.

### Contrôles d’une édition existante

```powershell
uv run --no-sync python scripts/validate_manifests.py --strict-all --strict-urls
uv run --no-sync python scripts/validate_politique.py --full
uv run --no-sync python scripts/check_synthese.py
uv run --no-sync python scripts/passage_budgetaire.py
uv run --no-sync python scripts/simulate_macro_trajectories.py
uv run --no-sync pytest -q
npm.cmd --prefix web test
npm.cmd --prefix web run build
npm.cmd --prefix web run qa
```

Les commandes de passage budgétaire et de simulation isolent deux contrôles déjà inclus dans la vérification globale de l’édition actuelle. Le simulateur accepte aussi `--export chemin/nouveau.json` pour écrire les calculs dans un fichier inexistant sans remplacer la publication.

Les 609 tests Python validés en V3-0.8 couvrent le moteur, Streamlit, les audits, la couche politique, l’édition et les trajectoires. Les 30 tests Node (`web/tests/*.test.mjs`) vérifient le moteur TypeScript, le mixage, l’état et `political.ts` face aux données générées. La [recette Playwright](web/scripts/qa.mjs) (complétée par [qa-political.mjs](web/scripts/qa-political.mjs)) ouvre le site compilé sur le port 4173, produit 20 captures bureau/mobile en clair/sombre avec contrôles clavier/focus et écrit son bilan dans `web/qa-screenshots/`. Elle utilise Edge sous Windows. Ailleurs, installez Chromium depuis `web/` avec `npx playwright install chromium`.

### Où chercher en cas d’écart ?

| Symptôme | Premier contrôle utile |
|---|---|
| « Audit périmé ou altéré » | Comparer `sources_sha256` dans l’inventaire publié et celui de `build_audit()`. Le commit `89aa107` diffère de la référence `7a1bfa9` sur la seule empreinte d’`AGENTS.md` dans cet inventaire. |
| Le site compile malgré cet écart | `build_data.py` utilise l’inventaire recalculé en mémoire pour la simulation. `check_synthese.py` exige en plus l’égalité avec l’inventaire archivé. Un succès de compilation ne couvre donc pas tous les contrôles de publication. |
| « Programme divergent » | Vérifier les 18 choix, les conflits bloquants, les trois bornes du budget et les corrections appliquées. |
| Note ou revue périmée | Identifier les pièces modifiées. Faire réexaminer le contenu concerné avant d’actualiser les empreintes et de réagréger les avis. |
| L’accueil s’affiche mais une fiche échoue | Vérifier dans l’onglet Réseau du navigateur la requête vers `data/<theme_id>.json`. Servir tout `dist/` par HTTP et recharger la page pour vider le cache en mémoire. |

Pour examiner les empreintes sans modifier l’inventaire, cette commande affiche les noms des entrées qui diffèrent.

```powershell
@'
import sys
sys.path.insert(0, "scripts")
import audit_manifests as audit

old = audit.read_json(audit.OUT / audit.AUDIT)["sources_sha256"]
new = audit.build_audit()["sources_sha256"]
for name in sorted(old.keys() | new.keys()):
    if old.get(name) != new.get(name):
        print(name)
'@ | uv run --no-sync python -
```

### Actualiser les liens

Cette opération nécessite Internet et modifie les fichiers d’audit. Si la première commande signale une mesure incomplète, examinez les diagnostics avant de poursuivre. Les résultats disponibles sont conservés.

```powershell
uv run --no-sync python scripts/audit_deterministe.py
uv run --no-sync python scripts/aggregate_audit.py
npm.cmd --prefix web run build
```

Voir aussi [l’état des contrôles](STATE.md) et [l’historique des versions](HISTORIQUE.md).
