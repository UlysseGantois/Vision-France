---
trigger: always_on
---

# Règle d'orchestration hybride — `agy` (Gemini) + `codex exec` (GPT Pro 100)

1. **Répartition des rôles :**
   - **Codex (`scripts/codex_worker.py`, `max_concurrency: 2`, `read-only` via `-o`)** : `A1`/`A2` et compléments web (`exploration` → `gpt-6.2-sol`/`medium`, `--search`), `B` (`architecte_variantes` → `gpt-6.2-astra`/`high`), `C` (`critique` → `gpt-6.3-astra`/`high`, `--search`), `quality_gate` (`gpt-6.3-astra`/`high`, `--no-search`), `D2` (`extraction` → `gpt-6.2-sol`/`medium`, `--no-search`, `--output-schema`), `synthese_macro` (`gpt-6.3-astra`/`high`), `fix_validation` (`gpt-6.2-sol`/`low`).
   - **`agy` (Gemini natif)** : orchestration, micro-correctifs triviaux de validation (`E`) et rédaction native de **`D1` (`dossier.md`)** au gabarit complet (`05`/`11`).
2. **Ordre strict par thème (ne JAMAIS lancer `D2` en parallèle du `quality_gate`) :**
   `A1` + `A2` → `B` → `C` → `D1` (Gemini) → contrôles déterministes → `quality_gate` (Codex `--no-search`) → `[1 seule passe de correction max + 2e quality_gate si FAIL]` → `D2` (`--no-search`, `--output-schema`) → `validate_manifests.py --strict-urls` → commit dédié.
3. **Plafond Quality Gate, mode différentiel & critères bloquants :**
   - **1 seule passe de correction max** (2 appels `quality_gate` au total par thème).
   - **Passe 1** : audit adversarial complet selon la grille compacte `logs/codex/prompts/quality_gate_rubric.md` (sans injecter `05`/`11`).
   - **Passe 2 (mode différentiel strict)** : injecte explicitement la liste JSON des `blocking_issues` de Passe 1 et l'extrait/diff corrigé ; vérifie **uniquement** (a) la résolution effective de chaque `blocking_issue` de Passe 1 et (b) l'absence de nouvelle régression arithmétique ou juridique introduite par le correctif (zéro nouveau point secondaire bloquant ; remarques mineures dans `warnings`).
   - **Bloquants uniquement** : double compte budgétaire, incohérence de phasage/horizon, confusion besoin de financement vs déficit SEC 2010, instrument juridique illégal ou non étayé, assiette non décomposée, URL invalide ou proxy (`vertexaisearch` / racine générique). Remarques stylistiques = non bloquantes.
   - Si le 2e `quality_gate` renvoie encore `FAIL` : ne pas committer, laisser en attente (`PENDING_REVIEW`) dans `logs/progress.md` et poursuivre.
4. **Chevauchement & garde-fou quota ChatGPT Pro 100 (réserve ~20 %) :**
   - Chevauchement autorisé **entre thèmes différents**, sans jamais dépasser `max_concurrency: 2` côté Codex.
   - Si le `%` restant est exposé par `codex.exe` : `>30%` vague de 2 thèmes ; `20–30%` 1 thème + re-contrôle ; `<=20%` STOP propre.
   - Sinon (repli obligatoire) : **6 thèmes max par run**, vérification interne après Vague 1 (`01`, `03`), puis STOP pour validation humaine.
   - Sur code retour `42` (`rate_limited`), arrêt propre immédiat sans écraser aucun fichier ni démarrer de nouveau thème.
5. **Lecture économe & URLs strictes :**
   - Ne jamais lire les logs bruts `logs/codex/*.stderr.log` en fonctionnement normal.
   - `D1` n'utilise que des URLs primaires directes (`0` `vertexaisearch`, `0` racine générique) et respecte la règle anti-surcorrection (instruments de rechange conformes et chiffrés).
