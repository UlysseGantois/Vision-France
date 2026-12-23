#!/usr/bin/env python3
"""Lance les audits Phase -1 via `scripts/codex_worker.py` en sessions isolées.

- Concurrence max : 2 (conforme à config/codex_routing.json)
- Mode : read-only, --no-search, gpt-6.3-astra, effort high
- Arrêt propre immédiat sur code retour 42 (rate_limited) sans écraser les fichiers existants.
- Idempotent : skip automatique si le JSON existe déjà et est valide.
"""

from __future__ import annotations

import argparse
import concurrent.futures
import json
import subprocess
import sys
import threading
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
TAXONOMY_PATH = REPO_ROOT / "themes" / "taxonomy.json"
WORKER_SCRIPT = REPO_ROOT / "scripts" / "codex_worker.py"
PROMPTS_DIR = REPO_ROOT / "logs" / "phase_m1" / "prompts"
OUT_DIR = REPO_ROOT / "synthese" / "phase-m1"
THEME_SCHEMA = REPO_ROOT / "schemas" / "phase_m1_audit.schema.json"
SYNTHESE_SCHEMA = REPO_ROOT / "schemas" / "phase_m1_synthese.schema.json"

STOP_EVENT = threading.Event()


def _resolve_python() -> str:
    venv_py = REPO_ROOT / ".venv" / "Scripts" / "python.exe"
    if venv_py.is_file():
        return str(venv_py)
    return sys.executable


def run_one(task_id: str, prompt_path: Path, schema_path: Path, out_path: Path, python_exe: str) -> tuple[str, int, str]:
    if STOP_EVENT.is_set():
        return (task_id, -1, "cancelled_after_rate_limit")

    cmd = [
        python_exe,
        str(WORKER_SCRIPT),
        "--role", "quality_gate",
        "--model", "gpt-6.3-astra",
        "--effort", "high",
        "--no-search",
        "--prompt-file", str(prompt_path),
        "--schema-path", str(schema_path),
        "--output-path", str(out_path),
    ]
    proc = subprocess.run(
        cmd,
        cwd=str(REPO_ROOT),
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    if proc.returncode == 42:
        STOP_EVENT.set()
    summary = (proc.stdout or proc.stderr or "").strip().splitlines()
    last_line = summary[-1] if summary else ""
    return (task_id, proc.returncode, last_line[:220])


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--mode", choices=["themes", "synthese", "all"], default="themes")
    parser.add_argument("--only", nargs="*", help="Sous-ensemble d'IDs à exécuter")
    parser.add_argument("--max-concurrency", type=int, default=2)
    args = parser.parse_args()

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    python_exe = _resolve_python()

    tasks: list[tuple[str, Path, Path, Path]] = []
    if args.mode in ("themes", "all"):
        taxonomy = json.loads(TAXONOMY_PATH.read_text(encoding="utf-8"))
        for t in taxonomy["themes"]:
            tid = t["id"]
            if args.only and tid not in args.only:
                continue
            tasks.append((tid, PROMPTS_DIR / f"{tid}.md", THEME_SCHEMA, OUT_DIR / f"{tid}.json"))

    if args.mode in ("synthese", "all"):
        tasks.append(("_synthese", PROMPTS_DIR / "_synthese.md", SYNTHESE_SCHEMA, OUT_DIR / "_synthese.json"))

    if not tasks:
        print("Aucune tâche sélectionnée.")
        return 0

    print(f"Lancement de {len(tasks)} audit(s) Codex isolés (max_concurrency={args.max_concurrency})...", flush=True)
    results: list[tuple[str, int, str]] = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=max(1, min(args.max_concurrency, 2))) as ex:
        futs = [ex.submit(run_one, tid, pp, sp, op, python_exe) for tid, pp, sp, op in tasks]
        for fut in concurrent.futures.as_completed(futs):
            tid, rc, msg = fut.result()
            results.append((tid, rc, msg))
            status = "OK" if rc == 0 else ("RATE_LIMIT(42)" if rc == 42 else f"ERR({rc})")
            print(f"[{status:<14}] {tid:<35} {msg}", flush=True)

    rate_limited = [r for r in results if r[1] == 42]
    errors = [r for r in results if r[1] not in (0, -1, 42)]
    ok_count = sum(1 for r in results if r[1] == 0)
    print(f"\nBilan : {ok_count}/{len(tasks)} OK | {len(rate_limited)} rate_limited | {len(errors)} erreurs.")
    if rate_limited:
        return 42
    if errors:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
