---
trigger: always_on
---

# Règle d'orchestration — Délégation vers `codex exec`

1. L'agent principal reste **orchestrateur** (planification, routage, validation des schémas, gestion de `logs/progress.md` et `logs/codex/state.json`, commits Git).
2. Toute exécution lourde de sous-agent (exploration thématique, benchmarks, conception de variantes, critique contradictoire, rédaction de dossier, synthèse macro-budgétaire, corrections de validation) **DOIT** être déléguée via `scripts/codex_worker.py` (en CLI ou via `run_codex_worker` / `run_codex_batch`) en s'appuyant sur `config/codex_routing.json`.
3. L'orchestrateur **ne lit en retour que les fichiers JSON/MD validés** et le résumé JSON compact retourné par `codex_worker.py` (status, exit_code, model, effort, duration_sec, output_path). Il ne charge **jamais** les logs bruts `logs/codex/*.stderr.log` en fonctionnement normal.
4. Respecter impérativement :
   - `max_concurrency: 2` (fenêtre glissante du quota ChatGPT).
   - Code retour `42` (`rate_limited`) : arrêt propre immédiat du batch sans corrompre aucun fichier ni marquer en échec définitif.
   - Idempotence : ne jamais passer `--force` sans demande explicite.
   - Escalade de `effort` uniquement après 2 échecs de validation sur le même livrable (gérée automatiquement par `codex_worker.py`).
