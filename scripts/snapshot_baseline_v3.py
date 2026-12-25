#!/usr/bin/env python3
"""Génère atomiquement le gel de référence V3 (`synthese/v3/baseline_ref.json`).

Capture de manière déterministe l'état du corpus, des jurys, des simulations macro P1-P4,
des dépendances D001-D113, de la couche politique (180 fiches, 551 mesures),
des diagnostics ACP (variance expliquée, inertie P1-P4 vs acteurs, sigma2/sigma3)
et du bilan des suites de tests existantes.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import statistics
import subprocess
import sys
from collections import Counter
from decimal import Decimal
from pathlib import Path
from typing import Any

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
SCRIPTS_DIR = ROOT / "scripts"
WEB_SCRIPTS_DIR = ROOT / "web" / "scripts"
for _p in (str(SCRIPTS_DIR), str(WEB_SCRIPTS_DIR)):
    if _p not in sys.path:
        sys.path.insert(0, _p)

from audit_manifests import read_json

DEFAULT_OUTPUT = ROOT / "synthese" / "v3" / "baseline_ref.json"


def _json_default(value: Any) -> Any:
    if isinstance(value, Decimal):
        return float(value)
    raise TypeError(f"Type non sérialisable : {type(value).__name__}")


def _git_output(*args: str) -> str:
    proc = subprocess.run(
        ["git", *args],
        cwd=str(ROOT),
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        check=True,
    )
    return proc.stdout.strip()


def _atomic_write_json(path: Path, payload: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(f"{path.name}.tmp")
    tmp.write_text(
        json.dumps(payload, ensure_ascii=False, indent=2, default=_json_default) + "\n",
        encoding="utf-8",
    )
    os.replace(tmp, path)


def _collect_corpus() -> dict[str, Any]:
    taxonomy = read_json(ROOT / "themes" / "taxonomy.json")
    theme_ids = [t["id"] for t in taxonomy["themes"]]
    variantes_par_theme: dict[str, int] = {}
    confiance_dist: Counter[str] = Counter()
    total_variantes = 0
    for tid in theme_ids:
        manifest = read_json(ROOT / "themes" / tid / "manifest.json")
        variantes = manifest["variantes"]
        variantes_par_theme[tid] = len(variantes)
        total_variantes += len(variantes)
        for v in variantes:
            confiance_dist[v["impact_budgetaire_annuel_mdeur"]["niveau_confiance"]] += 1

    jury_dir = ROOT / "synthese" / "jury"
    verdicts_themes: dict[str, dict[str, Any]] = {}
    solid_themes: list[str] = []
    renforcer_themes: list[str] = []
    moyennes: list[float] = []
    for tid in theme_ids:
        j = read_json(jury_dir / f"{tid}.json")
        axes = j.get("axes", {})
        notes = [v["note"] if isinstance(v, dict) else v for v in axes.values()]
        moy = round(sum(notes) / len(notes), 4) if notes else None
        if moy is not None:
            moyennes.append(moy)
        verdict = j["verdict"]
        if verdict == "SOLID":
            solid_themes.append(tid)
        else:
            renforcer_themes.append(tid)
        verdicts_themes[tid] = {
            "verdict": verdict,
            "moyenne": moy,
            "modele": j.get("modele"),
            "effort": j.get("effort"),
        }

    jury_global = read_json(jury_dir / "global.json")
    jury_synthese = read_json(jury_dir / "synthese.json")
    empreintes = read_json(ROOT / "synthese" / "empreintes-audit.json")
    audit_qualite = read_json(ROOT / "synthese" / "audit-qualite.json")

    return {
        "themes_count": len(theme_ids),
        "variantes_count": total_variantes,
        "variantes_par_theme": variantes_par_theme,
        "niveau_confiance_distribution": dict(sorted(confiance_dist.items())),
        "verdicts_sectoriels": {
            "solid_count": len(solid_themes),
            "a_renforcer_count": len(renforcer_themes),
            "themes_a_renforcer": sorted(renforcer_themes),
            "moyenne_globale_notes": round(sum(moyennes) / len(moyennes), 4) if moyennes else None,
            "par_theme": verdicts_themes,
        },
        "jury_global": {
            "verdict": jury_global.get("verdict"),
            "modele": jury_global.get("modele"),
            "effort": jury_global.get("effort"),
        },
        "jury_synthese": {
            "verdict": jury_synthese.get("verdict"),
            "modele": jury_synthese.get("modele"),
            "effort": jury_synthese.get("effort"),
            "provisoire": bool(empreintes.get("provisoire")),
            "defauts_majeurs_count": len(jury_synthese.get("defauts_majeurs", [])),
        },
        "audit_http_global": {
            "date_utc": audit_qualite.get("date_utc"),
            "total": audit_qualite["http_global"]["total"],
            "controles": audit_qualite["http_global"]["controles"],
            "accessibles": audit_qualite["http_global"]["accessibles"],
            "taux_accessibles": round(audit_qualite["http_global"]["taux"], 6),
            "repartition": audit_qualite["bilan_global"]["repartition"],
            "urls_mortes_count": len(audit_qualite["bilan_global"]["urls_mortes"]),
        },
    }


def _collect_synthese() -> dict[str, Any]:
    scenarios = read_json(ROOT / "synthese" / "scenarios-globaux.json")
    macro = read_json(ROOT / "synthese" / "modele-macro.json")
    input_audit = read_json(ROOT / "synthese" / "_input_audit.json")
    matrice = read_json(ROOT / "synthese" / "matrice-dependances.json")

    programmes: list[dict[str, Any]] = []
    total_conditions = 0
    total_critiques_an1 = 0
    for idx, p in enumerate(scenarios["programmes"], 1):
        sim = p["simulation"]
        chemins = sim["chemins"]
        by_year_central = {y["annee"]: y for y in chemins["central"]}
        by_year_p50 = {y["annee"]: y for y in chemins["plus50"]}
        by_year_p100 = {y["annee"]: y for y in chemins["plus100"]}
        conds = p["conditions_suspensives"]
        crit_an1 = sum(1 for c in conds if c.get("criticite") == "critique_an1")
        total_conditions += len(conds)
        total_critiques_an1 += crit_an1
        programmes.append({
            "code": f"P{idx}",
            "id": p["id"],
            "nom": p["nom"],
            "budget_mdeur_central": {
                "depenses": p["budget"]["depenses"]["central"],
                "recettes": p["budget"]["recettes"]["central"],
                "solde_net": p["budget"]["solde_net"]["central"],
            },
            "conditions_suspensives_count": len(conds),
            "critique_an1_count": crit_an1,
            "corrections_appliquees": list(p["corrections_appliquees"]),
            "macro_2029_central": {
                "deficit_pib_pct": round(by_year_central[2029]["deficit_pib_pct"], 4),
                "dette_pib_pct": round(by_year_central[2029]["dette_pib_pct"], 4),
            },
            "macro_2032": {
                "deficit_pib_pct_central": round(by_year_central[2032]["deficit_pib_pct"], 4),
                "dette_pib_pct_central": round(by_year_central[2032]["dette_pib_pct"], 4),
                "dette_pib_pct_plus50": round(by_year_p50[2032]["dette_pib_pct"], 4),
                "dette_pib_pct_plus100": round(by_year_p100[2032]["dette_pib_pct"], 4),
            },
        })

    deps = input_audit["dependances_bloquantes"]
    dep_ids = [d["id"] for d in deps]
    corrections = [
        {
            "id": c["id"],
            "motif": c["motif"],
            "variantes_requises": list(c["variantes_requises"]),
        }
        for c in macro["corrections"]
    ]
    return {
        "programmes": programmes,
        "conditions_suspensives_total": total_conditions,
        "critique_an1_total": total_critiques_an1,
        "corrections": corrections,
        "dependances_bloquantes": {
            "count": len(dep_ids),
            "first_id": dep_ids[0] if dep_ids else None,
            "last_id": dep_ids[-1] if dep_ids else None,
            "ids": dep_ids,
        },
        "matrice_counts": {
            "conflits": len(matrice["conflits"]),
            "synergies": len(matrice["synergies"]),
            "goulots_ressources": len(matrice["goulots_ressources"]),
            "dependances_bloquantes": len(matrice["dependances_bloquantes"]),
        },
        "simulation_populations": {
            "depenses_civiles_count": len(macro["simulation"]["depenses_civiles"]),
            "priorites_count": len(macro["simulation"]["priorites"]),
        },
    }


def _collect_politique() -> tuple[dict[str, Any], dict[str, dict[str, dict[str, Any]]]]:
    acteurs_doc = read_json(ROOT / "politique" / "acteurs.json")
    acteurs = sorted(acteurs_doc["acteurs"], key=lambda a: a["id"])
    positions: dict[str, dict[str, dict[str, Any]]] = {}

    modes: Counter[str] = Counter()
    millesimes: Counter[str] = Counter()
    chiffrages: Counter[str] = Counter()
    hs_values: list[int] = []
    hs_buckets: Counter[str] = Counter()
    fiches_count = 0
    mesures_count = 0
    fiches_gt_50 = 0
    fiches_eq_50 = 0
    fiches_interpolees: list[str] = []

    for actor in acteurs:
        aid = actor["id"]
        rows = read_json(ROOT / "politique" / "alignements" / f"{aid}.json")
        positions[aid] = {}
        for card in rows:
            tid = card["theme_id"]
            positions[aid][tid] = card
            fiches_count += 1
            mesures = card.get("mesures_phares", [])
            mesures_count += len(mesures)
            for m in mesures:
                chiffrages[m["statut_chiffrage"]] += 1
            ms = card.get("millesime_source")
            millesimes[str(ms) if ms is not None else "null"] += 1
            rat = card["rattachement_vision_france"]
            modes[rat["mode"]] += 1
            hs = rat.get("hors_spectre_pct")
            if isinstance(hs, int):
                hs_values.append(hs)
                couv = 100 - hs
                if couv > 50:
                    fiches_gt_50 += 1
                elif couv == 50:
                    fiches_eq_50 += 1
                if hs == 100:
                    hs_buckets["100"] += 1
                elif hs >= 75:
                    hs_buckets["75_99"] += 1
                elif hs >= 50:
                    hs_buckets["50_74"] += 1
                elif hs >= 1:
                    hs_buckets["1_49"] += 1
                else:
                    hs_buckets["0"] += 1
            if rat.get("chiffrage_interpole") is not None:
                fiches_interpolees.append(f"{aid}/{tid}")

    def _case_snapshot(actor_id: str, theme_id: str) -> dict[str, Any]:
        c = positions[actor_id][theme_id]
        r = c["rattachement_vision_france"]
        return {
            "acteur_id": actor_id,
            "theme_id": theme_id,
            "millesime_source": c["millesime_source"],
            "mesures_count": len(c["mesures_phares"]),
            "mode": r["mode"],
            "ponderation_variantes": r["ponderation_variantes"],
            "hors_spectre_pct": r["hors_spectre_pct"],
            "degre_proximite": r["degre_proximite"],
            "chiffrage_interpole_present": r.get("chiffrage_interpole") is not None,
            "chiffrage_interpole": r.get("chiffrage_interpole"),
        }

    hs_sorted = sorted(hs_values)
    q = statistics.quantiles(hs_sorted, n=4) if len(hs_sorted) >= 4 else [0, 0, 0]

    summary = {
        "acteurs_count": len(acteurs),
        "fiches_count": fiches_count,
        "mesures_count": mesures_count,
        "modes_distribution": dict(sorted(modes.items())),
        "millesimes_distribution": dict(sorted(millesimes.items())),
        "statut_chiffrage_distribution": dict(sorted(chiffrages.items())),
        "hors_spectre_pct": {
            "mean": round(sum(hs_sorted) / len(hs_sorted), 4) if hs_sorted else None,
            "median": statistics.median(hs_sorted) if hs_sorted else None,
            "min": min(hs_sorted) if hs_sorted else None,
            "max": max(hs_sorted) if hs_sorted else None,
            "q1": q[0],
            "q3": q[2],
            "buckets": dict(sorted(hs_buckets.items())),
            "fiches_couverture_gt_50": fiches_gt_50,
            "fiches_couverture_eq_50": fiches_eq_50,
        },
        "fiches_interpolees_v2": sorted(fiches_interpolees),
        "cas_controle_negatif": {
            "nouvelle-energie/02": _case_snapshot("nouvelle-energie", "02-industrie-souverainete"),
            "lr/06": _case_snapshot("lr", "06-travail-retraites"),
            "rn/06": _case_snapshot("rn", "06-travail-retraites"),
        },
    }
    return summary, positions


def _acp_diagnostics_for_scope(
    themes: dict[str, list[str]],
    positions: dict[str, dict[str, dict[str, Any]]],
    programs: list[dict[str, Any]],
    only_2027: bool,
) -> dict[str, Any] | None:
    actor_ids = sorted(positions.keys())
    rows: dict[str, dict[str, dict[str, int]]] = {actor: {} for actor in actor_ids}
    for actor in actor_ids:
        for tid, card in positions[actor].items():
            if only_2027 and card["millesime_source"] != "2027":
                continue
            parts = card["rattachement_vision_france"]["ponderation_variantes"]
            if parts:
                rows[actor][tid] = {part["variante_id"]: part["poids_pct"] for part in parts}
    program_keys: list[str] = []
    for i, program in enumerate(programs, 1):
        pk = f"P{i}"
        program_keys.append(pk)
        rows[pk] = {c["theme_id"]: {c["variante_id"]: 100} for c in program["choix"]}

    blocks = []
    for tid, variants in themes.items():
        block = np.zeros((len(rows), len(variants)))
        present = []
        for i, (_, row) in enumerate(rows.items()):
            if tid in row:
                block[i] = [row[tid].get(v, 0) for v in variants]
                present.append(i)
        if not present:
            return None
        mean = block[present].mean(axis=0)
        block[present] -= mean
        blocks.append(block)

    matrix = np.hstack(blocks)
    _, singular, _ = np.linalg.svd(matrix, full_matrices=False)
    total_inertia = float((matrix ** 2).sum())
    if total_inertia == 0.0 or len(singular) < 2:
        return None

    row_keys = list(rows.keys())
    row_inertias = (matrix ** 2).sum(axis=1)
    inertia_programs = float(sum(row_inertias[i] for i, k in enumerate(row_keys) if k in program_keys))
    inertia_actors = float(sum(row_inertias[i] for i, k in enumerate(row_keys) if k not in program_keys))
    s2_s3 = float(singular[1] / singular[2]) if len(singular) >= 3 and singular[2] > 1e-12 else None

    return {
        "n_observations": len(row_keys),
        "n_themes": len(themes),
        "n_colonnes": int(matrix.shape[1]),
        "singular_values_top5": [round(float(v), 6) for v in singular[:5]],
        "variance_expliquee_pc1_pct": round(float((singular[0] ** 2) / total_inertia * 100.0), 4),
        "variance_expliquee_pc2_pct": round(float((singular[1] ** 2) / total_inertia * 100.0), 4),
        "variance_expliquee_2d_pct": round(float(((singular[0] ** 2) + (singular[1] ** 2)) / total_inertia * 100.0), 4),
        "ratio_sigma2_sigma3": round(s2_s3, 6) if s2_s3 is not None else None,
        "inertie_totale": round(total_inertia, 4),
        "inertie_p1_p4": round(inertia_programs, 4),
        "inertie_acteurs": round(inertia_actors, 4),
        "part_inertie_p1_p4_pct": round(inertia_programs / total_inertia * 100.0, 4),
        "part_inertie_acteurs_pct": round(inertia_actors / total_inertia * 100.0, 4),
    }


def _collect_acp(positions: dict[str, dict[str, dict[str, Any]]]) -> dict[str, Any]:
    taxonomy = read_json(ROOT / "themes" / "taxonomy.json")
    scenarios = read_json(ROOT / "synthese" / "scenarios-globaux.json")["programmes"]
    variants_by_theme: dict[str, list[str]] = {}
    pole_by_theme: dict[str, str] = {}
    for t in taxonomy["themes"]:
        tid = t["id"]
        pole_by_theme[tid] = t["pole"]
        manifest = read_json(ROOT / "themes" / tid / "manifest.json")
        variants_by_theme[tid] = [v["id"] for v in manifest["variantes"]]

    out: dict[str, Any] = {}
    scopes = ["", *dict.fromkeys(pole_by_theme.values())]
    for scope in scopes:
        label = "global" if scope == "" else scope
        scoped_themes = {
            tid: variants_by_theme[tid]
            for tid in variants_by_theme
            if not scope or pole_by_theme[tid] == scope
        }
        out[label] = {
            "all": _acp_diagnostics_for_scope(scoped_themes, positions, scenarios, only_2027=False),
            "2027": _acp_diagnostics_for_scope(scoped_themes, positions, scenarios, only_2027=True),
        }
    return out


def _run_test_suites() -> dict[str, Any]:
    results: dict[str, Any] = {}

    py_proc = subprocess.run(
        [sys.executable, "-m", "pytest", "-q"],
        cwd=str(ROOT),
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    py_out = (py_proc.stdout or "") + "\n" + (py_proc.stderr or "")
    m_pass = re.search(r"(\d+)\s+passed", py_out)
    m_fail = re.search(r"(\d+)\s+failed", py_out)
    results["pytest"] = {
        "command": "uv run --no-sync pytest -q",
        "exit_code": py_proc.returncode,
        "passed": int(m_pass.group(1)) if m_pass else 0,
        "failed": int(m_fail.group(1)) if m_fail else 0,
    }

    npm_cmd = "npm.cmd" if os.name == "nt" else "npm"
    web_proc = subprocess.run(
        [npm_cmd, "--prefix", "web", "test"],
        cwd=str(ROOT),
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    web_out = (web_proc.stdout or "") + "\n" + (web_proc.stderr or "")
    m_w_total = re.search(r"tests\s+(\d+)", web_out)
    m_w_pass = re.search(r"pass\s+(\d+)", web_out)
    m_w_fail = re.search(r"fail\s+(\d+)", web_out)
    results["web_test"] = {
        "command": "npm.cmd --prefix web test",
        "exit_code": web_proc.returncode,
        "total": int(m_w_total.group(1)) if m_w_total else 0,
        "passed": int(m_w_pass.group(1)) if m_w_pass else 0,
        "failed": int(m_w_fail.group(1)) if m_w_fail else 0,
    }

    val_pol = subprocess.run(
        [sys.executable, str(ROOT / "scripts" / "validate_politique.py"), "--full"],
        cwd=str(ROOT),
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    results["validate_politique_full"] = {
        "command": "uv run --no-sync python scripts/validate_politique.py --full",
        "exit_code": val_pol.returncode,
    }

    chk_syn = subprocess.run(
        [sys.executable, str(ROOT / "scripts" / "check_synthese.py")],
        cwd=str(ROOT),
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    results["check_synthese"] = {
        "command": "uv run --no-sync python scripts/check_synthese.py",
        "exit_code": chk_syn.returncode,
        "stderr_summary": (chk_syn.stderr or "").strip().splitlines()[-1] if (chk_syn.stderr or "").strip() else "",
    }
    return results


def build_snapshot(*, run_tests: bool = True, arbitrage_reserves: str = "consolider_avant_v3_0") -> dict[str, Any]:
    politique_summary, positions = _collect_politique()
    snapshot: dict[str, Any] = {
        "schema_version": "v3-baseline-1.0",
        "git": {
            "branch": _git_output("rev-parse", "--abbrev-ref", "HEAD"),
            "head_sha": _git_output("rev-parse", "HEAD"),
            "head_short": _git_output("rev-parse", "--short", "HEAD"),
        },
        "arbitrage_humain": {
            "reserves_historiques_01_12_synthese": arbitrage_reserves,
            "themes_concernes": ["01-energie-climat", "12-fiscalite-finances-publiques"],
            "synthese_concernee": "synthese/jury/synthese.json",
            "regle": (
                "Les 72 variantes historiques restent intactes pendant V3--1 (périmètre R1-R7). "
                "Une passe éditoriale/macro dédiée devra consolider 01, 12 et synthese avant l'ouverture de V3-0."
                if arbitrage_reserves == "consolider_avant_v3_0"
                else "Les réserves A_RENFORCER de 01, 12 et synthese restent affichées pendant V3--1 et V3-0."
            ),
        },
        "corpus": _collect_corpus(),
        "synthese": _collect_synthese(),
        "politique": politique_summary,
        "acp": _collect_acp(positions),
    }
    if run_tests:
        snapshot["tests_baseline"] = _run_test_suites()
    return snapshot


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT, help="Chemin du JSON de sortie.")
    parser.add_argument("--skip-tests", action="store_true", help="Ne pas exécuter pytest / npm test.")
    args = parser.parse_args()

    snapshot = build_snapshot(run_tests=not args.skip_tests)
    out = args.output if args.output.is_absolute() else (ROOT / args.output)
    _atomic_write_json(out, snapshot)
    print(f"OK : gel de référence écrit dans {out.relative_to(ROOT).as_posix()} (HEAD {snapshot['git']['head_short']})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
