# Vision France · Programme 2027–2037

L’application web permet de comparer 72 variantes, de lire 18 dossiers avec leur critique et de composer un programme à partir de quatre scénarios. Le [rapport d’audit](synthese/rapport-audit.md) classe les dossiers du plus fragile au plus solide.

## Ouvrir l’application

Depuis la racine du dépôt, avec Node.js 22.12 ou ultérieur, npm et uv, lancer dans PowerShell cette commande unique.

```powershell
npm.cmd --prefix web run launch:production
```

Elle installe les dépendances web, régénère les données locales, compile le bundle officiel et ouvre la prévisualisation Vite dans le navigateur. Sur macOS ou Linux, utiliser `npm` à la place de `npm.cmd`. Pour initialiser l’environnement Python sur une nouvelle machine, utiliser `uv sync --locked` avant le premier démarrage. Pour le développement avec mise à jour automatique, utiliser `npm.cmd --prefix web run dev`. Arrêter Vite avec Ctrl+C.

## Lire les résultats

- Les badges évaluent la qualité documentaire selon [cinq axes](scripts/jury_editorial.md). Le [fichier d’audit](synthese/audit-qualite.json) regroupe les mesures, les motifs des notes et les réserves du jury sur la cohérence globale.
- Un taux de liens **non mesuré** signale une vérification réseau incomplète. Les codes HTTP et les erreurs DNS figurent dans l’onglet *Idées reçues & sources* de chaque thème. L’accessibilité d’une URL ne valide pas l’affirmation citée.
- Le [tableau avant / après](synthese/rapport-audit.md#avant--après-par-thème) et les [URL écartées](synthese/instantane-audit/liens-v1.md) permettent de suivre les neuf réévaluations et les corrections de liens. La [référence V1](synthese/instantane-audit/README.md) reste disponible.
- La [vérification complémentaire du 23 décembre](synthese/controle-http-complementaire.md) distingue les changements de sources des fluctuations du réseau. Elle retrace les redirections et les incidents techniques par thème.
- Les [quatre programmes](synthese/scenarios-globaux.md) présentent six années de comptes, trois chemins de taux OAT et huit conditions critiques chacun en 2028. Le [registre](synthese/registre-financement.md) permet de retrouver chaque assiette et chaque décision. Le [suivi](synthese/_resume.md) récapitule les changements et le [rapprochement budgétaire](synthese/coherence-budgetaire.md) explicite les équations.
- Le verdict global mesure la qualité de la démonstration. Les hausses de CSG et de TVA et la moindre revalorisation des pensions restent à voter. Les quatre trajectoires dépassent le seuil de 3 % du PIB en 2029 et nécessitent une négociation européenne. Les besoins non couverts sont financés par dette dans la simulation.
- Les mesures sont en Md€ constants 2026 par an. Les budgets sectoriels comparent la cinquième annuité. Les comptes nationaux, les intérêts et la dette sont en Md€ courants, sauf le PIB réel. Les bornes croisées sont calculées hors corrélations. Le solde sectoriel ajusté des doubles comptes ne suffit pas à estimer le déficit public au sens du SEC 2010.

## Actualiser l’audit HTTP

Depuis une machine avec accès réseau, exécuter les deux premières commandes pour contrôler les sources puis agréger les résultats. La troisième régénère les données et ouvre l’application.

```powershell
uv run --no-sync python scripts/audit_deterministe.py
uv run --no-sync python scripts/aggregate_audit.py
npm.cmd --prefix web run dev
```

Le contrôle réseau traite au plus deux requêtes simultanées par hôte. Il conserve les diagnostics et retourne un code non nul si la mesure reste incomplète. Vérifier la sortie avant l’agrégation. Le [rapport par thème](synthese/rapport-audit.md#contrôle-des-liens-des-18-thèmes) distingue les réponses 2xx/3xx, les refus d’accès, les erreurs 404/410 ou DNS et les autres incidents. Dans le JSON, `http` et `bilan_liens` gardent le périmètre sectoriel initial. `http_synthese` et `bilan_synthese` couvrent les références de la synthèse. `http_global` et `bilan_global` comptent une seule fois les URL communes. Si les dossiers ou la synthèse ont changé, il faut actualiser les évaluations concernées et leurs empreintes. L’agrégation refuse de reporter automatiquement les anciennes notes.

## Vérifier la livraison

```powershell
uv run --no-sync python scripts/validate_manifests.py --strict-all
uv run --no-sync python scripts/simulate_macro_trajectories.py
uv run --no-sync python scripts/check_synthese.py
uv run --no-sync python scripts/passage_budgetaire.py
uv run --no-sync pytest -q
npm.cmd --prefix web test
npm.cmd --prefix web run build
npm.cmd --prefix web run qa
```

Vite charge sa configuration avec `runner` pour fonctionner aussi dans un répertoire dont les parents ne sont pas tous lisibles. La commande de recette démarre la prévisualisation du build sur le port 4173, vérifie le script compilé, les taux HTTP, les deux courbes, les trois chocs et les conditions du financement, parcourt les cinq vues dans Playwright, écrit les captures 1440 × 900 et 390 × 844 et le bilan dans [web/qa-screenshots](web/qa-screenshots/), puis ferme le navigateur et le serveur. Elle utilise Edge sous Windows. Sur les autres systèmes, installer Chromium depuis `web/` avec `npx playwright install chromium`. La variable `PW_CHANNEL` permet de choisir un autre canal disponible.

L’[architecture éditoriale](web/DESIGN_SPEC.md) décrit les parcours et conventions. Les données compilées dans `web/src/generated/` et `web/public/data/` sont régénérables et exclues de Git.
