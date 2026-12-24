#!/usr/bin/env python3
"""Rééquilibre la Couche 1 de `synthese/_resume.md` via Codex (gpt-6.2-astra / medium / --no-search)."""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
PROMPT_PATH = REPO_ROOT / "logs" / "phase_m1" / "prompts" / "_resume_rebalance.md"
OUT_PATH = REPO_ROOT / "synthese" / "_resume.md"


def main() -> int:
    scen = json.loads((REPO_ROOT / "synthese" / "scenarios-globaux.json").read_text(encoding="utf-8"))
    synth_audit = json.loads((REPO_ROOT / "synthese" / "phase-m1" / "_synthese.json").read_text(encoding="utf-8"))
    old_resume = OUT_PATH.read_text(encoding="utf-8")

    progs = []
    for idx, p in enumerate(scen["programmes"], 1):
        b = p["budget"]
        cal = p["calendrier"]
        progs.append(
            f"### P{idx} · `{p['id']}` — {p['nom']}\n"
            f"- Vision : {p['vision']}\n"
            f"- Talon d'Achille : {p['talon_achille']}\n"
            f"- Budget sectoriel central (Md€/an) : dép. {b['depenses']['central']} | rec. {b['recettes']['central']} | solde {b['solde_net']['central']}\n"
            f"- Trajectoire dette/PIB (2028→2032) : {cal[0]['dette_pib_pct']} % → {cal[-1]['dette_pib_pct']} %\n"
            f"- Conditions suspensives : {len(p['conditions_suspensives'])}\n"
        )

    prompt = (
        "INSTRUCTION D'EXÉCUTION (PRIORITAIRE — RÉÉQUILIBRAGE ÉDITORIAL COUCHE 1 DE `synthese/_resume.md`) :\n"
        "Environnement read-only sans recherche web. Retourne UNIQUEMENT le contenu Markdown complet de `synthese/_resume.md`.\n\n"
        "## Consignes Phase -1\n"
        "1. **Couche 1 en tête** : ouvre `_resume.md` par les **4 portraits de la France en 2037** issus des 4 nouveaux méta-programmes ci-dessous "
        "(promesse collective, arbitrages de valeurs, gagnants/perdants, renoncements majeurs et vulnérabilité sociétale du talon d'Achille), "
        "suivis d'une grille comparative multicritères (pouvoir de décision, libertés, solidarité, travail, ressources/écologie, souveraineté, "
        "et finances publiques comme 1 dimension parmi d'autres).\n"
        "2. **Couche 2 préservée intacte** : conserve en seconde partie le cadrage macro-budgétaire 2027–2032, la distinction solde sectoriel vs "
        "trajectoire de dette/PIB, les conditions suspensives, les liens vers `coherence-budgetaire.md` / `scenarios-globaux.md` et la section technique "
        "de reproduction des contrôles (`validate_manifests.py`, `check_synthese.py`, `passage_budgetaire.py`, `simulate_macro_trajectories.py`, `pytest`).\n"
        "3. Zéro jargon non expliqué en Couche 1, zéro classement implicite par déficit croissant, zéro chiffre inventé.\n\n"
        "## Recommandations de `synthese/phase-m1/_synthese.json`\n"
        + json.dumps(synth_audit["reequilibrage_editorial"], ensure_ascii=False, indent=2)
        + "\n\n## Les 4 nouveaux méta-programmes publiés (`synthese/scenarios-globaux.json`)\n"
        + "\n".join(progs)
        + "\n\n## Ancien `synthese/_resume.md` (pour conserver la couche technique et les liens)\n"
        + old_resume
    )
    PROMPT_PATH.parent.mkdir(parents=True, exist_ok=True)
    PROMPT_PATH.write_text(prompt, encoding="utf-8")

    venv_py = REPO_ROOT / ".venv" / "Scripts" / "python.exe"
    py = str(venv_py) if venv_py.is_file() else sys.executable
    cmd = [
        py,
        str(REPO_ROOT / "scripts" / "codex_worker.py"),
        "--role", "redaction_dossier",
        "--model", "gpt-6.2-astra",
        "--effort", "medium",
        "--no-search",
        "--prompt-file", str(PROMPT_PATH),
        "--output-path", str(OUT_PATH),
        "--force",
    ]
    proc = subprocess.run(cmd, cwd=str(REPO_ROOT))
    return proc.returncode


if __name__ == "__main__":
    raise SystemExit(main())
