---
trigger: always_on
---

# Règle d'orchestration hybride — `agy` (Gemini) + `codex exec` (GPT Pro 100)

1. **Répartition des rôles :**
   - **Codex (`scripts/codex_worker.py`, `max_concurrency: 2`, `read-only` via `-o`)** exécute :
     - `A1` / `A2` et compléments web (`exploration` → `gpt-6.2-sol` / `medium`, `--search`).
     - `B` (`architecte_variantes` → `gpt-6.2-astra` / `high`, `--no-search`).
     - `C` (`critique` → `gpt-6.3-astra` / `high`, `--search`).
     - `quality_gate` (`gpt-6.3-astra` / `high`, `--no-search`) pour les audits inter-modèles.
     - `D2` (`extraction` → `gpt-6.2-sol` / `medium`, `--no-search`, `--output-schema`).
     - `synthese_macro` (Étape 2 : `gpt-6.3-astra` / `high`, `--search`).
     - `fix_validation` (`gpt-6.2-sol` / `low`, escalade auto après 2 échecs).
   - **`agy` (Gemini natif)** assure l'orchestration, les micro-correctifs triviaux de validation (`E`) et la rédaction native de **`D1` (`dossier.md`)** selon le gabarit complet de `05-logement-urbanisme` et `11-drogues-addictions`.
2. **Timeouts & concurrence :**
   - `effort_timeouts_sec` : `low: 300s`, `medium: 900s`, `high: 1200s` (et au-delà pour `xhigh`/`max`/`ultra`/`persistent`).
   - Chevauchement autorisé : rédiger `D1` (Gemini) pour le thème N pendant que Codex exécute `A1`/`A2`/`B`/`C` ou `D2` sur le thème N+1, **sans jamais dépasser 2 workers Codex simultanés**.
3. **Qualité `D1` (URLs strictes & anti-surcorrection) :**
   - N'utiliser que des **URLs primaires directes** issues de `notes/01`–`04` (ou d'un micro-appel `codex_worker.py --search`). **Zéro** URL `vertexaisearch`, **zéro** URL racine générique (`https://domaine.tld/`).
   - Conserver intégralement la rigueur causale de `04_critique.md`, mais quand un levier est invalidé, proposer un **instrument de rechange conforme et chiffré** (plutôt que de mettre systématiquement les recettes à `0`) ou justifier explicitement pourquoi aucune alternative crédible n'existe.
4. **Lecture économe & reprise sur quota :**
   - Ne jamais lire les logs bruts `logs/codex/*.stderr.log` en fonctionnement normal — uniquement les résumés JSON compacts, les livrables validés et les erreurs de `validate_manifests.py`.
   - Sur code retour `42` (`rate_limited`), arrêt propre immédiat sans écraser aucun fichier ni démarrer de nouveau thème, mise à jour de `logs/progress.md` avec le point d'arrêt exact.
   - Ne jamais passer `--force` sans instruction explicite (sauf refonte ciblée demandée).
