#!/usr/bin/env python3
"""Implémentation de référence de la partition déterministe anti-contamination R4 (pré-V3-0).

Opère EXCLUSIVEMENT sur les 180 fiches migrées R2 (lecture seule, aucune qualification V3-0)
et sur les paramètres figés de `politique/protocole_v3.json` :
- normalisation NFKD ASCII minuscules + liste figée `stopwords_fr` (aucun lemmatiseur externe),
- composantes connexes (Union-Find) des fiches d'un même thème partageant >= 1 mesure quasi-doublon,
- affectation prioritaire des témoins obligatoires (`nouvelle-energie/02`, `lr/06`, `rn/06`),
- tri déterministe par strate `(pole_navigation, mode_v2_majoritaire, millesime_dominant)` via
  `SHA-256("{seed}|{cluster_key}")`,
- allocation en tourniquet lexicographique sur les strates : priorité stricte à l'atomicité des
  clusters, recherche d'un cluster ne dépassant pas la cible exacte (45 validation, 27 témoins,
  108 découverte sur N=180) avec départage déterministe en faveur de <= cible.
"""

from __future__ import annotations

import hashlib
import json
import re
import unicodedata
from collections import Counter
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]

POLE_BY_THEME_NUM = {
    1: "Économie, travail et finances",
    2: "Économie, travail et finances",
    6: "Économie, travail et finances",
    12: "Économie, travail et finances",
    13: "Économie, travail et finances",
    14: "Économie, travail et finances",
    4: "Services publics et vie quotidienne",
    5: "Services publics et vie quotidienne",
    7: "Services publics et vie quotidienne",
    8: "Services publics et vie quotidienne",
    11: "Services publics et vie quotidienne",
    15: "Services publics et vie quotidienne",
    3: "État, justice et sécurité",
    9: "État, justice et sécurité",
    10: "État, justice et sécurité",
    16: "État, justice et sécurité",
    17: "Europe et frontières",
    18: "Europe et frontières",
}


def load_protocol(root: Path = ROOT) -> dict[str, Any]:
    return json.loads((root / "politique/protocole_v3.json").read_text(encoding="utf-8-sig"))


def normalize_measure_features(title: str, stopwords: frozenset[str]) -> tuple[str, frozenset[str], frozenset[str]]:
    """Normalisation lexicale exacte préenregistrée (zéro dépendance externe)."""
    decomposed = "".join(
        c for c in unicodedata.normalize("NFKD", title.lower()) if not unicodedata.combining(c)
    )
    anchors = frozenset(re.findall(r"\d+(?:[.,]\d+)?%?", decomposed))
    cleaned = re.sub(r"[^a-z0-9]+", " ", decomposed).strip()
    tokens = frozenset(
        tok for tok in cleaned.split()
        if len(tok) >= 3 and tok not in stopwords and not tok.isdigit()
    )
    return cleaned, tokens, anchors


def _jaccard(a: frozenset[str], b: frozenset[str]) -> float:
    if not a and not b:
        return 0.0
    return len(a & b) / len(a | b)


def is_quasi_duplicate(
    title_a: str,
    title_b: str,
    stopwords: frozenset[str],
    threshold: float = 0.80,
) -> bool:
    clean_a, tok_a, num_a = normalize_measure_features(title_a, stopwords)
    clean_b, tok_b, num_b = normalize_measure_features(title_b, stopwords)
    if clean_a == clean_b:
        return True
    if num_a or num_b:
        score = 0.70 * _jaccard(tok_a, tok_b) + 0.30 * _jaccard(num_a, num_b)
    else:
        score = _jaccard(tok_a, tok_b)
    return score >= threshold


def _dominant(values: list[str]) -> str:
    counts = Counter(values)
    # Plus forte fréquence, départage lexicographique strict
    return sorted(counts.items(), key=lambda kv: (-kv[1], kv[0]))[0][0]


def partition_corpus(cards: list[dict[str, Any]], protocol: dict[str, Any]) -> dict[str, Any]:
    """Calcule la partition déterministe complète (decouverte / cas_temoins / validation_externe_gelee).

    Strictement invariante à toute permutation de `cards`.
    """
    cfg = protocol["partition_corpus_anti_contamination"]
    algo = cfg["algorithme_deterministe"]
    dup_cfg = cfg["regle_quasi_doublons"]
    parts_cfg = cfg["partitions"]

    seed: str = algo["seed"]
    stopwords = frozenset(dup_cfg["stopwords_fr"])
    threshold = float(dup_cfg["seuil"])
    mandatory_pairs = {
        (item.split("/", 1)[1], item.split("/", 1)[0])
        for item in parts_cfg["cas_temoins"]["cas_obligatoires"]
    }

    # Index canonique indépendant de l'ordre d'entrée
    by_key: dict[str, dict[str, Any]] = {}
    for card in cards:
        k = f"{card['theme_id']}::{card['acteur_id']}"
        if k in by_key:
            raise ValueError(f"Fiche dupliquée dans le corpus : {k}")
        by_key[k] = card
    keys = sorted(by_key)

    # 1. Composantes connexes (Union-Find) intra-thème sur les quasi-doublons
    parent = {k: k for k in keys}

    def find(x: str) -> str:
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def union(a: str, b: str) -> None:
        ra, rb = find(a), find(b)
        if ra != rb:
            parent[max(ra, rb)] = min(ra, rb)

    by_theme: dict[str, list[str]] = {}
    for k in keys:
        by_theme.setdefault(by_key[k]["theme_id"], []).append(k)

    for tid, tkeys in sorted(by_theme.items()):
        for i, k1 in enumerate(tkeys):
            m1_list = [m["intitule"] for m in by_key[k1].get("mesures_phares", [])]
            for k2 in tkeys[i + 1 :]:
                m2_list = [m["intitule"] for m in by_key[k2].get("mesures_phares", [])]
                if any(is_quasi_duplicate(a, b, stopwords, threshold) for a in m1_list for b in m2_list):
                    union(k1, k2)

    clusters_map: dict[str, list[str]] = {}
    for k in keys:
        clusters_map.setdefault(find(k), []).append(k)

    clusters: list[dict[str, Any]] = []
    for members in clusters_map.values():
        members.sort()
        ckey = members[0]
        tid0 = by_key[ckey]["theme_id"]
        pole = POLE_BY_THEME_NUM[int(tid0[:2])]
        mode_dom = _dominant([by_key[m]["rattachement_vision_france"]["mode"] for m in members])
        mill_dom = _dominant([str(by_key[m].get("millesime_source") or "null") for m in members])
        strate = f"{pole}|{mode_dom}|{mill_dom}"
        rank_hash = hashlib.sha256(f"{seed}|{ckey}".encode("utf-8")).hexdigest()
        is_mandatory = any(
            (by_key[m]["theme_id"], by_key[m]["acteur_id"]) in mandatory_pairs
            for m in members
        )
        clusters.append({
            "cluster_key": ckey,
            "members": members,
            "size": len(members),
            "strate": strate,
            "rank_hash": rank_hash,
            "mandatory_witness": is_mandatory,
        })

    # 2. Affectation prioritaire des témoins obligatoires
    assignments: dict[str, str] = {}
    cluster_assignments: dict[str, str] = {}
    strata_queues: dict[str, list[dict[str, Any]]] = {}
    counts = {"validation_externe_gelee": 0, "cas_temoins": 0, "decouverte": 0}

    for cl in sorted(clusters, key=lambda c: c["cluster_key"]):
        if cl["mandatory_witness"]:
            cluster_assignments[cl["cluster_key"]] = "cas_temoins"
            for m in cl["members"]:
                assignments[m] = "cas_temoins"
            counts["cas_temoins"] += cl["size"]
        else:
            strata_queues.setdefault(cl["strate"], []).append(cl)

    for strate, q in strata_queues.items():
        q.sort(key=lambda c: (c["rank_hash"], c["cluster_key"]))

    # 3. Cibles exactes proportionnelles à N
    n_total = len(cards)
    target_val = round(n_total * parts_cfg["validation_externe_gelee"]["part_cible_pct"] / 100)
    target_wit = round(n_total * parts_cfg["cas_temoins"]["part_cible_pct"] / 100)
    target_dec = n_total - target_val - target_wit

    def _allocate_round_robin(bucket: str, target: int) -> None:
        """Tourniquet lexicographique sur les strates : respecte strictement l'atomicité des
        clusters et refuse tout dépassement de `target` tant qu'un cluster <= reste existe."""
        strata_names = sorted(strata_queues)
        if not strata_names:
            return
        while counts[bucket] < target:
            remaining_need = target - counts[bucket]
            progress = False
            for sname in strata_names:
                q = strata_queues[sname]
                if not q:
                    continue
                # Choisit le premier cluster déterministe de la strate qui ne dépasse pas la cible
                pick_idx = next((idx for idx, c in enumerate(q) if c["size"] <= remaining_need), None)
                if pick_idx is None:
                    continue
                cl = q.pop(pick_idx)
                cluster_assignments[cl["cluster_key"]] = bucket
                for m in cl["members"]:
                    assignments[m] = bucket
                counts[bucket] += cl["size"]
                remaining_need = target - counts[bucket]
                progress = True
                if remaining_need == 0:
                    break
            if not progress:
                break

    _allocate_round_robin("validation_externe_gelee", target_val)
    _allocate_round_robin("cas_temoins", target_wit)

    # 4. Tous les clusters restants vont dans decouverte
    for sname in sorted(strata_queues):
        for cl in strata_queues[sname]:
            cluster_assignments[cl["cluster_key"]] = "decouverte"
            for m in cl["members"]:
                assignments[m] = "decouverte"
            counts["decouverte"] += cl["size"]

    canonical_payload = json.dumps(
        {"assignments": dict(sorted(assignments.items())), "counts": counts},
        ensure_ascii=False,
        sort_keys=True,
        separators=(",", ":"),
    ).encode("utf-8")
    return {
        "seed": seed,
        "n_fiches": n_total,
        "n_clusters": len(clusters),
        "targets": {
            "validation_externe_gelee": target_val,
            "cas_temoins": target_wit,
            "decouverte": target_dec,
        },
        "counts": counts,
        "assignments": dict(sorted(assignments.items())),
        "cluster_assignments": dict(sorted(cluster_assignments.items())),
        "clusters": sorted(clusters, key=lambda c: c["cluster_key"]),
        "partition_sha256": hashlib.sha256(canonical_payload).hexdigest(),
    }


def load_migrated_cards(root: Path = ROOT) -> list[dict[str, Any]]:
    cards: list[dict[str, Any]] = []
    for path in sorted((root / "politique/alignements").glob("*.json")):
        cards.extend(json.loads(path.read_text(encoding="utf-8-sig")))
    return cards
