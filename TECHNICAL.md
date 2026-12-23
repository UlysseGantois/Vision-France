# Vision France · Guide technique

Pour ouvrir le site, suivez le [guide de démarrage](README.md). Ce document explique où retrouver un chiffre, comment vérifier une édition et quoi régénérer après modification.

## Comment les données arrivent à l’écran

**Python prépare et vérifie les données. Le navigateur affiche les résultats et recalcule les choix libres.** Une fois le site compilé, un serveur de fichiers suffit pour servir `web/dist/`. L’application React ne lance ni serveur de calcul Python ni agent d’IA pendant la lecture.

| Pour retrouver… | Consulter… |
|---|---|
| Les 18 thèmes et leurs identifiants | [Référentiel](themes/taxonomy.json). Les quatre pôles de navigation sont définis dans [la compilation web](web/scripts/build_data.py). |
| Une proposition et son coût | Dans `themes/<id>/`, lire `dossier.md`, puis `manifest.json`. Ce manifeste est la fiche structurée utilisée pour les calculs. `notes/04_critique.md` porte la contradiction. |
| Une incompatibilité ou un prérequis | [Rapport des interdépendances](synthese/rapport-interdependances.md) et [matrice de calcul](synthese/matrice-dependances.json). Une relation a un sens, du choix concerné vers le thème dont il dépend. |
| Le passage des mesures au budget | [Ventilation](synthese/ventilation-programmes.json), [modèle](synthese/modele-macro.json) et [comptes commentés](synthese/coherence-budgetaire.md). |
| Une note ou une erreur de lien | [Audit de qualité](synthese/audit-qualite.json), issu des mesures réseau et des [avis du jury](synthese/jury/). |

### Deux calculs à distinguer

- **Sélection libre.** Le [moteur du navigateur](web/src/engine.ts) additionne les variantes retenues, applique les corrections de double compte et signale les tensions. À la compilation, le [moteur Python](app/engine.py) vérifie les quatre programmes publiés avec des nombres décimaux. Le prototype [Streamlit](app/streamlit_app.py) partage ce moteur. Supprimer tout `app/` casserait la compilation web.
- **Programmes publiés.** Le [simulateur Python](scripts/simulate_macro_trajectories.py) tient compte des dates de paiement, des réactions aux prélèvements, des intérêts et du refinancement. La comparaison charge les trajectoires précalculées de 2027 à 2032. Une sélection libre exigerait son propre calendrier et ses propres hypothèses de financement pour obtenir une telle trajectoire.

### Fichiers produits

[build_data.py](web/scripts/build_data.py) compare les empreintes des documents audités, vérifie l’agrégation des notes et rapproche les programmes du calcul Python. Une empreinte est une valeur calculée à partir d’un fichier. Elle change quand son contenu change.

- `web/src/generated/catalog.json` fournit l’index embarqué dans l’application.
- `web/public/data/` contient les 18 fiches et quatre fichiers chargés à la demande. `relations.json` alimente les alertes et la carte, `comparison.json` la comparaison, `book.json` et `register.json` les textes des scénarios et du financement.
- Vite assemble ces données et le code React/TypeScript dans `web/dist/`. Corrigez la source, car la prochaine compilation remplace les fichiers générés.

Les [cinq vues](web/src/main.tsx) utilisent la partie de l’adresse après `#` pour naviguer. Par exemple, `#theme/05-logement-urbanisme` ouvre directement le lecteur du logement. L’adresse `#programme` ne contient pas les choix personnalisés.

## Vérifier une édition

Depuis la racine, utilisez [pyproject.toml](pyproject.toml) et `uv.lock` pour Python. Le fichier historique `requirements.txt` est incomplet. Les [commandes web](web/package.json) utilisent npm. Sous macOS ou Linux, remplacez `npm.cmd` par `npm`.

```powershell
# Installation reproductible sur une nouvelle machine
uv sync --locked
npm.cmd --prefix web ci

# Vérifications hors ligne des données et des comptes
uv run --no-sync python scripts/validate_manifests.py --strict-all
uv run --no-sync python scripts/simulate_macro_trajectories.py
uv run --no-sync python scripts/check_synthese.py
uv run --no-sync python scripts/passage_budgetaire.py
uv run --no-sync pytest -q

# Tests du moteur web, compilation et parcours dans le navigateur
npm.cmd --prefix web test
npm.cmd --prefix web run build
npm.cmd --prefix web run qa
```

Les commandes `test`, `build` et `dev` régénèrent les données web. Pour développer, lancez `npm.cmd --prefix web run dev`. Après une modification des données sources, relancez cette commande. La [recette Playwright](web/scripts/qa.mjs) utilise le dernier site compilé sur le port 4173 et écrit ses résultats dans `web/qa-screenshots/`. Elle utilise Edge sous Windows. Ailleurs, installez Chromium depuis `web/` avec `npx playwright install chromium`.

## Si un contrôle échoue

**« Audit périmé ou altéré »** concerne l’inventaire des entrées dans `synthese/_input_audit.json`. Comparez ses empreintes avec les fichiers modifiés, y compris `AGENTS.md`. Pour reproduire une édition, utilisez une copie propre du commit correspondant. Pour publier des changements intentionnels, examinez les écarts avant de régénérer l’inventaire avec `uv run --no-sync python scripts/audit_manifests.py`, puis relancez les contrôles.

**Une note est périmée.** Si le fond a changé, faites réexaminer les dossiers ou la synthèse concernés et actualisez les [empreintes](synthese/empreintes-audit.json). L’agrégation seule ne reconduit pas les anciens avis.

**Seuls les liens sont à recontrôler.** Les commandes suivantes mettent à jour les fichiers d’audit. La première nécessite Internet. Si elle signale une mesure incomplète, examinez ses diagnostics avant de poursuivre.

```powershell
uv run --no-sync python scripts/audit_deterministe.py
uv run --no-sync python scripts/aggregate_audit.py
npm.cmd --prefix web run build
```

Consultez [l’état des contrôles](STATE.md) pour connaître les écarts déjà identifiés et [l’historique](HISTORIQUE.md) pour retrouver l’édition de référence.
