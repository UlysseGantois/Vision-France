# Vision France · Programme 2027–2037

L’application web permet de comparer 72 variantes, de lire 18 dossiers avec leur critique et de composer un programme à partir de quatre scénarios. Le [rapport d’audit](synthese/rapport-audit.md) classe les dossiers du plus fragile au plus solide.

## Ouvrir l’application

Depuis la racine du dépôt, avec Node.js 22.12 ou ultérieur, npm et uv, lancer dans PowerShell cette commande unique.

```powershell
npm.cmd --prefix web run launch
```

Elle installe les dépendances web, régénère les données locales et ouvre le navigateur. Sur macOS ou Linux, utiliser `npm` à la place de `npm.cmd`. Pour initialiser l’environnement Python sur une nouvelle machine, utiliser `uv sync --locked` avant le premier démarrage. Une fois les dépendances installées, `npm.cmd --prefix web run dev` suffit. Arrêter Vite avec Ctrl+C.

## Lire les résultats

- Les badges évaluent la qualité documentaire selon [cinq axes](scripts/jury_editorial.md). Le [fichier d’audit](synthese/audit-qualite.json) regroupe les mesures, les motifs des notes et les réserves du jury sur la cohérence globale.
- Un taux de liens **non mesuré** signale une vérification réseau incomplète. Les codes HTTP et les erreurs DNS figurent dans l’onglet *Idées reçues & sources* de chaque thème. L’accessibilité d’une URL ne valide pas l’affirmation citée.
- Le [tableau avant / après](synthese/rapport-audit.md#avant--après-par-thème) et les [URL écartées](synthese/instantane-audit/liens-v1.md) permettent de suivre les neuf réévaluations et les corrections de liens. La [référence V1](synthese/instantane-audit/README.md) reste disponible.
- La [vérification complémentaire du 23 décembre](synthese/controle-http-complementaire.md) distingue les changements de sources des fluctuations du réseau. Elle retrace les redirections et les incidents techniques par thème.
- Les [quatre programmes](synthese/scenarios-globaux.md) restent **provisoires**. Le [suivi de la synthèse](synthese/_resume.md) présente les conditions à lever et le [rapprochement budgétaire](synthese/coherence-budgetaire.md) documente les changements depuis la V1.
- Les montants représentent des Md€ constants 2026 par an, à cinq ans. Les bornes croisées sont calculées hors corrélations. Le solde sectoriel ajusté des doubles comptes ne suffit pas à estimer le déficit public au sens du SEC 2010.

## Actualiser l’audit HTTP

Depuis une machine avec accès réseau, exécuter les deux premières commandes pour contrôler les sources puis agréger les résultats. La troisième régénère les données et ouvre l’application.

```powershell
uv run --no-sync python scripts/audit_deterministe.py
uv run --no-sync python scripts/aggregate_audit.py
npm.cmd --prefix web run dev
```

Le contrôle réseau traite au plus deux requêtes simultanées par hôte. Il conserve les diagnostics et retourne un code non nul si la mesure reste incomplète. Vérifier la sortie avant l’agrégation. Le [rapport par thème](synthese/rapport-audit.md#contrôle-des-liens) distingue les réponses 2xx/3xx, les refus d’accès, les erreurs 404/410 ou DNS et les autres incidents. Le champ `bilan_liens` du JSON donne les codes, les parts sur l’ensemble des ressources et les URL à remplacer. Si les dossiers ou la synthèse ont changé, il faut actualiser les évaluations concernées et leurs empreintes. L’agrégation refuse de reporter automatiquement les anciennes notes.

## Vérifier la livraison

```powershell
uv run --no-sync python scripts/check_synthese.py
uv run --no-sync python scripts/passage_budgetaire.py
uv run --no-sync pytest -q
npm.cmd --prefix web test
npm.cmd --prefix web run build
npm.cmd --prefix web run qa
```

Vite charge sa configuration avec `runner` pour fonctionner aussi dans un répertoire dont les parents ne sont pas tous lisibles. La commande de recette démarre la prévisualisation du build sur le port 4173, vérifie le script compilé et les 18 taux, parcourt les cinq vues dans Playwright, écrit les captures 1440 × 900 et 390 × 844 et le bilan dans [web/qa-screenshots](web/qa-screenshots/), puis ferme le navigateur et le serveur. Elle utilise Edge sous Windows. Sur les autres systèmes, installer Chromium depuis `web/` avec `npx playwright install chromium`. La variable `PW_CHANNEL` permet de choisir un autre canal disponible.

L’[architecture éditoriale](web/DESIGN_SPEC.md) décrit les parcours et conventions. Les données compilées dans `web/src/generated/` et `web/public/data/` sont régénérables et exclues de Git.
