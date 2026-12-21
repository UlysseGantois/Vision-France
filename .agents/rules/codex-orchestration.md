# Règle d'orchestration — `agy` (orchestrateur léger) + `codex exec` (production complète)

1. **Répartition des rôles :**
   - **Codex (`scripts/codex_worker.py`, `max_concurrency: 2`, `read-only` via `-o`)** exécute toute la production :
     - `A1`/`A2` et compléments web (`exploration` → `gpt-6.2-sol`/`medium`, `--search`, consigne explicite `read-only` + `web_search`).
     - `B` (`architecte_variantes` → `gpt-6.2-astra`/`high`, `--no-search`).
     - `C` (`critique` → `gpt-6.3-astra`/`high`, `--search`, borné `15–20` recherches / `~3 500–5 500` mots).
     - `D1` (`redaction_dossier` → `gpt-6.2-astra`/`high`, `--no-search`, cible `~7 500–10 500` mots, contrat complet anti-compression et anti-surcorrection).
     - `D1_fix` (`fix_dossier` → `gpt-6.2-astra`/`high`, `--no-search`, correction chirurgicale des `blocking_issues` sans compression).
     - `quality_gate` (`gpt-6.3-astra`/`high`, `--no-search`).
     - `D2` (`extraction` → `gpt-6.2-sol`/`medium`, `--no-search`, `--output-schema schemas/manifest.schema.json`).
     - `synthese_macro` (`gpt-6.3-astra`/`high`), `fix_validation` (`gpt-6.2-sol`/`low`).
   - **`agy` (Gemini natif)** : orchestration légère, lecture exclusive de JSON compacts (`scripts/pipeline_tools.py check_dossier`, `quality_gate_*.json`, `logs/codex/state.json`, erreurs `validate_manifests.py`), exécution de `validate_manifests.py --strict-urls`, gestion de `logs/progress.md` et commits Git.
   - **Interdiction de lecture lourde dans `agy` :** ne JAMAIS charger `themes/*/notes/*.md` ni `themes/*/dossier.md` complets dans le contexte Gemini (`read_file` interdit sur ces fichiers en fonctionnement normal).
2. **Ordre strict par thème (ne JAMAIS lancer `D2` en parallèle du `quality_gate`) :**
   `A1` + `A2` → `B` → `C` → `D1` (Codex `--no-search`) → `scripts/pipeline_tools.py check_dossier` → `quality_gate` Passe 1 (Codex `--no-search`) → `[1 seule passe D1_fix + check_dossier + 2e quality_gate différentiel si FAIL]` → `D2` (`--no-search`, `--output-schema`, `--force`) → `validate_manifests.py --strict-urls` → commit dédié.
3. **Plafond Quality Gate, mode différentiel & critères bloquants :**
   - **1 seule passe de correction max** (2 appels `quality_gate` au total par thème).
   - **Passe 1** : audit adversarial complet selon la grille compacte `logs/codex/prompts/quality_gate_rubric.md` (sans injecter `05`/`11`).
   - **Passe 2 (mode différentiel strict)** : injecte explicitement la liste JSON des `blocking_issues` de Passe 1 et le diff/résumé des correctifs ; vérifie **uniquement** (a) la résolution effective de chaque `blocking_issue` de Passe 1 et (b) l'absence de nouvelle régression arithmétique ou juridique introduite par le correctif (zéro nouveau point secondaire bloquant ; remarques mineures dans `warnings`).
   - **Bloquants uniquement** : double compte budgétaire, incohérence de phasage/horizon, confusion besoin de financement vs déficit SEC 2010, instrument juridique illégal ou non étayé, assiette non décomposée (avec nuance `AGENTS.md` §2 : les pivots prospectifs `[Estimation ordre de grandeur]` nécessitant des microdonnées non publiques vont en `warnings`), URL invalide ou proxy (`vertexaisearch` / racine générique).
   - Si le 2e `quality_gate` renvoie encore `FAIL` : ne pas committer, laisser en attente (`PENDING_REVIEW`) dans `logs/progress.md` et poursuivre.
4. **Chevauchement & garde-fou quota ChatGPT Pro 100 :**
   - Chevauchement autorisé **entre thèmes différents**, sans jamais dépasser `max_concurrency: 2` côté Codex.
   - Timeouts : `medium: 900`, `high: 1200`.
   - Sur code retour `42` (`rate_limited`), arrêt propre immédiat sans écraser aucun fichier ni démarrer de nouveau thème.
5. **Lecture économe & URLs strictes :**
   - Ne jamais lire les logs bruts `logs/codex/*.stderr.log` en fonctionnement normal.
   - `D1` et `D1_fix` n'utilisent que des URLs primaires directes issues de `notes/01`–`04` (`0` `vertexaisearch`, `0` racine générique) et respectent la règle anti-surcorrection (instruments de rechange conformes et chiffrés). Si une URL primaire manque pour un pivot juridique, lancer un micro-appel `codex_worker.py --search` (`gpt-6.2-sol`/`medium`).
