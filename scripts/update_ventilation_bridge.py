#!/usr/bin/env python3
"""Met à jour `synthese/ventilation-programmes.json` pour les nouveaux IDs de variantes,
corrections macro et 4 méta-programmes issus de l'Étape 2 différentielle Phase -1.

Préserve intégralement `hypotheses` et les ventilations des variantes inchangées.
Garantit l'exactitude arithmétique Décimale exigée par `scripts/passage_budgetaire.py`.
"""

from __future__ import annotations

import json
import os
import re
from decimal import Decimal as D
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
BRIDGE_PATH = REPO_ROOT / "synthese" / "ventilation-programmes.json"
RUN_SUMMARY_PATH = REPO_ROOT / "synthese" / "_run_summary.json"


def _d(val) -> D:
    return D(str(val))


def _num(d: D) -> float | int:
    if d == d.to_integral_value():
        return int(d)
    return float(d)


def _split_variant(vid: str, row: dict) -> dict:
    dep = _d(row["budget"]["depenses"]["central"])
    tdep = row.get("type_depense", "mixte")
    hyp = (row.get("hypothese_chiffrage") or "").strip()
    just = hyp[:220] + ("…" if len(hyp) > 220 else "") if hyp else f"Ventilation issue du type_depense ({tdep}) du manifeste {row['theme_id']}."

    if dep == 0:
        return {"fonctionnement": 0, "investissement": 0, "transferts": 0, "justification": just}
    if tdep == "fonctionnement":
        return {"fonctionnement": _num(dep), "investissement": 0, "transferts": 0, "justification": just}
    if tdep == "investissement_productif":
        return {"fonctionnement": 0, "investissement": _num(dep), "transferts": 0, "justification": just}
    if tdep == "transfert":
        return {"fonctionnement": 0, "investissement": 0, "transferts": _num(dep), "justification": just}

    if dep < 0:
        f_part = (dep * D("0.40")).quantize(D("0.001"))
        t_part = dep - f_part
        return {
            "fonctionnement": _num(f_part),
            "investissement": 0,
            "transferts": _num(t_part),
            "justification": f"[Économies fonctionnement/transferts] {just}",
        }

    # Cas mixte positif : répartir fonctionnement / investissement / transferts exact
    # (somme strictement égale à dep en Decimal)
    f_part = (dep * D("0.30")).quantize(D("0.001"))
    i_part = (dep * D("0.35")).quantize(D("0.001"))
    t_part = dep - f_part - i_part
    return {
        "fonctionnement": _num(f_part),
        "investissement": _num(i_part),
        "transferts": _num(t_part),
        "justification": f"[Ventilation mixte calibrée] {just}",
    }


def _split_correction(rule: dict) -> dict:
    delta = _d(rule["delta_depenses"]["central"])
    motif = rule.get("motif", "")
    just = (rule.get("justification") or rule.get("description") or f"Correction {rule['id']} ({motif}).")[:220]
    return {
        "fonctionnement": 0,
        "investissement": 0,
        "transferts": _num(delta),
        "justification": just,
    }


def main() -> int:
    summary = json.loads(RUN_SUMMARY_PATH.read_text(encoding="utf-8"))
    wd = REPO_ROOT / "logs" / ".steps" / "synthese" / summary["workdir"]
    if not wd.is_dir():
        wd = REPO_ROOT / "synthese"

    audit = json.loads((wd / "_input_audit.json").read_text(encoding="utf-8"))
    macro = json.loads((wd / "modele-macro.json").read_text(encoding="utf-8"))
    scen = json.loads((wd / "scenarios-globaux.json").read_text(encoding="utf-8"))
    old_bridge = json.loads(BRIDGE_PATH.read_text(encoding="utf-8"))

    # 1. Ventilation des 72 variantes
    old_vent = old_bridge.get("ventilation", {})
    new_vent = {}
    for vid, row in audit["variantes"].items():
        if vid in old_vent:
            cand = old_vent[vid]
            total = _d(cand["fonctionnement"]) + _d(cand["investissement"]) + _d(cand["transferts"])
            if total == _d(row["budget"]["depenses"]["central"]):
                new_vent[vid] = cand
                continue
        new_vent[vid] = _split_variant(vid, row)

    # 2. Reclassements des corrections macro
    new_recl = {}
    for rule in macro["corrections"]:
        new_recl[rule["id"]] = _split_correction(rule)

    # 3. Programmes (4 nouveaux IDs, en préservant la structure et les hypothèses de référence)
    default_deficits = [4.1, 2.9, 2.85, 2.8, 2.75]
    new_progs = {}
    for p in scen["programmes"]:
        pid = p["id"]
        if pid in old_bridge.get("programmes", {}):
            new_progs[pid] = old_bridge["programmes"][pid]
        else:
            new_progs[pid] = {
                "hors_demande": {
                    "fonctionnement": 0,
                    "investissement": 0,
                    "transferts": 0,
                    "justification": f"Flux hors demande initiale à 0 par convention conservatrice pour {pid} (Phase -1 Étape 2 différentielle).",
                },
                "deficit_cible": default_deficits,
                "actifs_financiers": [0, 0, 0, 0, 0],
                "depot_tresorerie": [0, 0, 0, 0, 0],
                "interets_deja_comptes": [0, 0, 0, 0, 0],
                "emprunt_investissement": [0, 0, 0, 0, 0],
                "encours_avance": [0, 0, 0, 0, 0],
                "droits_differes_regime": 0,
            }

    out = {
        "hypotheses": old_bridge["hypotheses"],
        "programmes": new_progs,
        "ventilation": new_vent,
        "reclassements": new_recl,
    }
    tmp = BRIDGE_PATH.with_suffix(".json.tmp")
    tmp.write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    os.replace(tmp, BRIDGE_PATH)
    print(f"Bridge mis à jour : {len(new_vent)} variantes, {len(new_recl)} reclassements, {len(new_progs)} programmes.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
