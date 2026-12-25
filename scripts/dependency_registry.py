#!/usr/bin/env python3
"""Registre persistant append-only des dépendances bloquantes D001..D113 / D114+ (R6).

Remplace définitivement la double numérotation séquentielle (`audit_manifests.py` et
`app/engine.py`) par une clé métier stable indépendante de l'ordre des thèmes.
Gère les créations inter-vagues, les reformulations, scissions, fusions et tombes.
"""

from __future__ import annotations

import argparse
import copy
import hashlib
import json
import os
import unicodedata
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
REGISTRY_PATH = ROOT / "synthese" / "registre-dependances.json"


def _normalize(text: str) -> str:
    collapsed = " ".join(text.strip().lower().split())
    return "".join(c for c in unicodedata.normalize("NFKD", collapsed) if not unicodedata.combining(c))


def stable_key(variante: str, theme_cible: str, condition: str, dep_id: str | None = None) -> str:
    """Clé métier stable, strictement indépendante de l'ordre des thèmes."""
    if dep_id and isinstance(dep_id, str) and dep_id.strip():
        return f"{variante}::{theme_cible}::{dep_id.strip()}"
    digest = hashlib.sha256(_normalize(condition).encode("utf-8")).hexdigest()[:12]
    return f"{variante}::{theme_cible}::{digest}"


def _dep_num(code: str) -> int:
    return int(code[1:])


def load_registry(root: Path = ROOT) -> dict[str, Any]:
    path = root / "synthese" / "registre-dependances.json"
    if not path.is_file():
        raise FileNotFoundError(f"Registre des dépendances introuvable : {path}")
    return json.loads(path.read_text(encoding="utf-8-sig"))


def save_registry(registry: dict[str, Any], path: Path = REGISTRY_PATH) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(f"{path.name}.tmp")
    tmp.write_text(json.dumps(registry, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    os.replace(tmp, path)


def build_initial_registry(root: Path = ROOT) -> dict[str, Any]:
    """Construit le registre initial gelé D001..D113 depuis les 18 manifestes."""
    taxonomy = json.loads((root / "themes" / "taxonomy.json").read_text(encoding="utf-8-sig"))
    entries: list[dict[str, Any]] = []
    counter = 0
    for theme in taxonomy["themes"]:
        tid = theme["id"]
        manifest = json.loads((root / "themes" / tid / "manifest.json").read_text(encoding="utf-8-sig"))
        for v in manifest["variantes"]:
            vid = v["id"]
            for dep in v.get("dependances_entrantes", []):
                if dep["criticite"] != "bloquante":
                    continue
                counter += 1
                code = f"D{counter:03d}"
                entries.append({
                    "id": code,
                    "cle_metier": stable_key(vid, dep["theme_cible"], dep["condition_requise"], dep.get("dep_id")),
                    "dep_id": dep.get("dep_id"),
                    "theme_source": tid,
                    "variante": vid,
                    "theme_cible": dep["theme_cible"],
                    "condition": dep["condition_requise"],
                    "statut": "active",
                    "vague": "V1-V2-gelee",
                    "remplacee_par": [],
                    "motif_tombstone": None,
                })
    return {
        "schema_version": "v3-registre-dependances-1.0",
        "mode": "append_only",
        "frozen_baseline_max_id": f"D{counter:03d}",
        "next_id": counter + 1,
        "dependances": entries,
    }


def apply_tombstone(
    registry: dict[str, Any],
    code: str,
    motif: str,
    remplacee_par: list[str] | None = None,
) -> dict[str, Any]:
    """Marque une dépendance en tombe sans jamais libérer ni réutiliser son identifiant Dxxx."""
    reg = copy.deepcopy(registry)
    for row in reg["dependances"]:
        if row["id"] == code:
            row["statut"] = "tombstone"
            row["motif_tombstone"] = motif
            row["remplacee_par"] = list(remplacee_par or [])
            return reg
    raise KeyError(f"Dépendance inconnue dans le registre : {code}")


def resolve_dependencies(
    manifests: dict[str, dict[str, Any]],
    registry: dict[str, Any],
    *,
    allow_append: bool = False,
    vague: str = "V3",
    approved_reformulations: dict[str, str] | None = None,
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Résout toutes les dépendances bloquantes des manifestes contre le registre persistant.

    Garanties R6 :
    - L'identifiant Dxxx d'une dépendance connue ne dépend JAMAIS de l'ordre des thèmes.
    - Une dépendance absente des manifestes n'est jamais réattribuée : si allow_append=True,
      elle passe en tombe (`statut: "tombstone"`).
    - Une nouvelle dépendance reçoit `D{next_id:03d}` (`D114+`) si allow_append=True,
      sinon lève ValueError (empêchant toute dérive silencieuse hors registre).
    - Toute modification de `condition_requise` à clé stable / `dep_id` constant est
      détectée et rejetée par défaut (zéro dérive silencieuse, B7), sauf décision de
      reformulation éditoriale explicite tracée via `approved_reformulations` (en mode
      `allow_append=True`) ou création d'une nouvelle dépendance + tombe.
    """
    reg = copy.deepcopy(registry)
    reformulations = approved_reformulations or {}
    by_key: dict[str, dict[str, Any]] = {}
    by_dep_id: dict[tuple[str, str, str], dict[str, Any]] = {}
    max_seen = 0
    for row in reg["dependances"]:
        max_seen = max(max_seen, _dep_num(row["id"]))
        if row["statut"] == "active":
            by_key[row["cle_metier"]] = row
            if row.get("dep_id"):
                by_dep_id[(row["variante"], row["theme_cible"], row["dep_id"])] = row

    if reg.get("next_id", 1) <= max_seen:
        reg["next_id"] = max_seen + 1

    matched_ids: set[str] = set()
    resolved: list[dict[str, Any]] = []

    # Parcourir dans l'ordre fourni (même permuté) : la résolution par clé reste invariante !
    for tid, manifest in manifests.items():
        for v in manifest["variantes"]:
            vid = v["id"]
            for dep in v.get("dependances_entrantes", []):
                if dep["criticite"] != "bloquante":
                    continue
                target = dep["theme_cible"]
                cond = dep["condition_requise"]
                dep_id = dep.get("dep_id")
                key = stable_key(vid, target, cond, dep_id)
                entry = by_key.get(key)
                if entry is None and dep_id:
                    entry = by_dep_id.get((vid, target, dep_id))

                if entry is None:
                    if not allow_append:
                        raise ValueError(
                            f"Dépendance bloquante absente du registre persistant : "
                            f"{vid} -> {target} (clé {key})"
                        )
                    code = f"D{reg['next_id']:03d}"
                    reg["next_id"] += 1
                    entry = {
                        "id": code,
                        "cle_metier": key,
                        "dep_id": dep_id,
                        "theme_source": tid,
                        "variante": vid,
                        "theme_cible": target,
                        "condition": cond,
                        "statut": "active",
                        "vague": vague,
                        "remplacee_par": [],
                        "motif_tombstone": None,
                    }
                    reg["dependances"].append(entry)
                    by_key[key] = entry
                    if dep_id:
                        by_dep_id[(vid, target, dep_id)] = entry
                else:
                    if entry["id"] in matched_ids:
                        raise ValueError(f"Clé métier de dépendance dupliquée : {entry['id']} ({key})")
                    if _normalize(cond) != _normalize(entry["condition"]):
                        motif = reformulations.get(entry["id"])
                        if not (allow_append and isinstance(motif, str) and len(motif.strip()) >= 10):
                            raise ValueError(
                                f"Dérive silencieuse de condition détectée sur {entry['id']} ({key}) : "
                                "pour un changement substantiel, passer l'ancienne dépendance en tombe "
                                "et créer un nouvel ID ; pour une reformulation purement éditoriale, "
                                "fournir approved_reformulations avec motif explicite en mode allow_append."
                            )
                        entry.setdefault("historique_reformulations", []).append({
                            "vague": vague,
                            "ancienne_condition": entry["condition"],
                            "nouvelle_condition": cond,
                            "motif": motif.strip(),
                        })
                        entry["condition"] = cond

                matched_ids.add(entry["id"])
                resolved.append({
                    "id": entry["id"],
                    "cle_metier": entry["cle_metier"],
                    "variante": vid,
                    "theme_cible": target,
                    "condition": entry["condition"],
                })

    if allow_append:
        for row in reg["dependances"]:
            if row["statut"] == "active" and row["id"] not in matched_ids:
                row["statut"] = "tombstone"
                if not row.get("motif_tombstone"):
                    row["motif_tombstone"] = f"Retirée ou reformulée lors de {vague}"

    resolved.sort(key=lambda d: _dep_num(d["id"]))
    return resolved, reg


def init_registry_file(root: Path = ROOT, *, force_overwrite: bool = False) -> dict[str, Any]:
    """Initialise le registre persistant en refusant tout écrasement destructif par défaut (R6)."""
    target = root / "synthese" / "registre-dependances.json"
    if target.is_file() and not force_overwrite:
        raise FileExistsError(
            f"Refus d'écrasement destructif du registre persistant existant : {target}. "
            "Le registre Dxxx est strictement append-only."
        )
    reg = build_initial_registry(root)
    save_registry(reg, target)
    return reg


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--init", action="store_true", help="Initialiser synthese/registre-dependances.json (refuse d'écraser un registre existant).")
    parser.add_argument("--force-overwrite", action="store_true", help="Autoriser explicitement l'écrasement lors de --init (réservé tests).")
    parser.add_argument("--verify", action="store_true", help="Vérifier l'alignement des 18 manifestes avec le registre.")
    args = parser.parse_args()

    if args.init:
        reg = init_registry_file(ROOT, force_overwrite=args.force_overwrite)
        print(f"OK : registre initialisé ({len(reg['dependances'])} dépendances, next_id=D{reg['next_id']:03d})")
        return 0

    reg = load_registry(ROOT)
    taxonomy = json.loads((ROOT / "themes" / "taxonomy.json").read_text(encoding="utf-8-sig"))
    manifests = {
        t["id"]: json.loads((ROOT / "themes" / t["id"] / "manifest.json").read_text(encoding="utf-8-sig"))
        for t in taxonomy["themes"]
    }
    resolved, _ = resolve_dependencies(manifests, reg, allow_append=False)
    active = [r for r in reg["dependances"] if r["statut"] == "active"]
    if len(resolved) != len(active):
        raise ValueError(f"Écart registre/manifestes : {len(resolved)} résolues vs {len(active)} actives")
    print(f"OK : {len(resolved)} dépendances bloquantes vérifiées contre synthese/registre-dependances.json.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
