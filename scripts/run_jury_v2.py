#!/usr/bin/env python3
"""Passe finale `jury-editorial` V2 sur les thèmes refondus (100 % Codex, lecture seule, contexte isolé).

Règles strictes :
  - Ne lit JAMAIS les anciens `synthese/jury/*.json` ni les justifications de `D1_fix`.
  - Injecte uniquement `dossier.md`, `manifest.json` et `notes/04_critique.md` du thème évalué.
  - Intègre le contrôle anti-neutralisation financière (Phase -1 / AGENTS.md §4).
  - Modèle : `gpt-6.3-astra`, effort `high` (ou `xhigh` via --effort), `--no-search`, `max_concurrency: 2`.
  - Arrêt propre sur code retour `42`.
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
WORKER_SCRIPT = REPO_ROOT / "scripts" / "codex_worker.py"
JURY_DIR = REPO_ROOT / "synthese" / "jury"
PROMPTS_DIR = REPO_ROOT / "logs" / "phase_m1" / "jury_v2_prompts"
JURY_SCHEMA_PATH = REPO_ROOT / "logs" / "phase_m1" / "jury_v2.schema.json"

STOP_EVENT = threading.Event()

JURY_SCHEMA = {
    "$schema": "http://json-schema.org/draft-07/schema#",
    "type": "object",
    "additionalProperties": False,
    "required": ["theme_id", "modele", "effort", "axes", "verdict", "defauts_majeurs"],
    "properties": {
        "theme_id": {"type": "string", "minLength": 3},
        "modele": {"type": "string"},
        "effort": {"type": "string"},
        "axes": {
            "type": "object",
            "additionalProperties": False,
            "required": [
                "rigueur_empirique",
                "differenciation_variantes",
                "transposabilite_france",
                "integration_avocat_du_diable",
                "credibilite_chiffrage",
            ],
            "properties": {
                k: {
                    "type": "object",
                    "additionalProperties": False,
                    "required": ["note", "justification"],
                    "properties": {
                        "note": {"type": "integer", "minimum": 0, "maximum": 5},
                        "justification": {"type": "string", "minLength": 20},
                    },
                }
                for k in (
                    "rigueur_empirique",
                    "differenciation_variantes",
                    "transposabilite_france",
                    "integration_avocat_du_diable",
                    "credibilite_chiffrage",
                )
            },
        },
        "verdict": {"type": "string", "enum": ["SOLID", "A_RENFORCER", "A_REFAIRE"]},
        "defauts_majeurs": {
            "type": "array",
            "minItems": 3,
            "maxItems": 3,
            "items": {"type": "string", "minLength": 15},
        },
    },
}


def _resolve_python() -> str:
    venv_py = REPO_ROOT / ".venv" / "Scripts" / "python.exe"
    return str(venv_py) if venv_py.is_file() else sys.executable


def _build_prompt(slug: str, effort: str) -> Path:
    theme_dir = REPO_ROOT / "themes" / slug
    dossier = (theme_dir / "dossier.md").read_text(encoding="utf-8")
    manifest = (theme_dir / "manifest.json").read_text(encoding="utf-8")
    critique = (theme_dir / "notes" / "04_critique.md").read_text(encoding="utf-8")
    protocol = (REPO_ROOT / "scripts" / "jury_editorial.md").read_text(encoding="utf-8")

    content = f"""INSTRUCTION D'EXÉCUTION (PRIORITAIRE — JURY ÉDITORIAL V2 ISOLÉ) :
Environnement read-only sans recherche web. Ne tente d'écrire aucun fichier et ne lance aucune commande.
Tu n'as accès à AUCUNE ancienne note `synthese/jury/*.json` ni à aucune justification `D1_fix` (indépendance stricte).

### CONTRÔLE ANTI-NEUTRALISATION FINANCIÈRE (PHASE -1 / AGENTS.md §4)
- Vérifie explicitement dans `differenciation_variantes` que les 4 variantes proposent de **vraies visions de société contrastées à échelle pertinente**, et n'ont PAS été artificiellement micro-neutralisées autour de 0 Md€ par prudence comptable.
- Les finances publiques sont un indicateur rigoureux et vérifiable parmi d'autres (évalué dans `credibilite_chiffrage`), jamais un filtre censeur.
- Chaque `note` est un entier de **0 à 5** (jamais sur 100).
- Mets `"theme_id": "{slug}"`, `"modele": "gpt-6.3-astra"`, `"effort": "{effort}"`.

### PROTOCOLE COMMUN
{protocol}

---
## CRITIQUE SOURCE (`themes/{slug}/notes/04_critique.md`)
{critique}

---
## MANIFEST (`themes/{slug}/manifest.json`)
{manifest}

---
## DOSSIER (`themes/{slug}/dossier.md`)
{dossier}
"""
    PROMPTS_DIR.mkdir(parents=True, exist_ok=True)
    p = PROMPTS_DIR / f"{slug}.md"
    p.write_text(content, encoding="utf-8")
    return p


def run_one(slug: str, effort: str, python_exe: str) -> tuple[str, int, str]:
    if STOP_EVENT.is_set():
        return (slug, -1, "cancelled_after_rate_limit")
    prompt_path = _build_prompt(slug, effort)
    out_path = JURY_DIR / f"{slug}.json"
    cmd = [
        python_exe,
        str(WORKER_SCRIPT),
        "--role", "quality_gate",
        "--model", "gpt-6.3-astra",
        "--effort", effort,
        "--no-search",
        "--prompt-file", str(prompt_path),
        "--schema-path", str(JURY_SCHEMA_PATH),
        "--output-path", str(out_path),
        "--force",
    ]
    proc = subprocess.run(cmd, cwd=str(REPO_ROOT), capture_output=True, text=True, encoding="utf-8", errors="replace")
    if proc.returncode == 42:
        STOP_EVENT.set()
    if proc.returncode == 0 and out_path.is_file():
        d = json.loads(out_path.read_text(encoding="utf-8"))
        notes = [a["note"] for a in d["axes"].values()]
        moy = round(sum(notes) / len(notes), 2)
        return (slug, 0, f"verdict={d['verdict']} moy={moy}/5 notes={notes}")
    tail = (proc.stdout or proc.stderr or "").strip().splitlines()
    return (slug, proc.returncode, tail[-1][:200] if tail else "error")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--themes", nargs="+", required=True)
    parser.add_argument("--effort", default="high", choices=["high", "xhigh"])
    parser.add_argument("--max-concurrency", type=int, default=2)
    args = parser.parse_args()

    JURY_DIR.mkdir(parents=True, exist_ok=True)
    JURY_SCHEMA_PATH.parent.mkdir(parents=True, exist_ok=True)
    JURY_SCHEMA_PATH.write_text(json.dumps(JURY_SCHEMA, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    python_exe = _resolve_python()
    print(f"=== Jury éditorial V2 ({len(args.themes)} thèmes, gpt-6.3-astra/{args.effort}, max_concurrency={args.max_concurrency}) ===", flush=True)
    results = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=max(1, min(args.max_concurrency, 2))) as ex:
        futs = [ex.submit(run_one, tid, args.effort, python_exe) for tid in args.themes]
        for fut in concurrent.futures.as_completed(futs):
            res = fut.result()
            results.append(res)
            print(f"[JURY {res[0]:<34}] rc={res[1]} :: {res[2]}", flush=True)

    if any(r[1] == 42 for r in results):
        return 42
    if any(r[1] != 0 for r in results):
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
