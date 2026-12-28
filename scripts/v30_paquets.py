"""Reconstruit en mémoire le gel puis les entrées aveugles du pilote. Aucun score lu."""
from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path
from collections import defaultdict

from scripts.partition_r4 import ROOT, POLE_BY_THEME_NUM, load_migrated_cards, load_protocol, partition_corpus

BASE = ROOT / "politique/v3"
AXES = ("acteur_id", "millesime_source", "pole_navigation", "mode_v2")


def sha(b):
    return hashlib.sha256(b).hexdigest()


def lire(p):
    return json.loads(p.read_bytes().decode("utf-8-sig"))


def octets(obj):
    return (json.dumps(obj, ensure_ascii=False, indent=2, allow_nan=False) + "\n").encode()


def sceller(p, obj):
    p.parent.mkdir(parents=True, exist_ok=True)
    if p.exists():
        if p.read_bytes() != octets(obj):
            raise ValueError(f"Scellé divergent {p}")
        return
    t = p.with_suffix(".tmp")
    t.write_bytes(octets(obj))
    if lire(t) != obj:
        raise ValueError(p)
    t.rename(p)


def verifier_gel():
    gel = lire(BASE / "partition_gelee_v3.json")
    trace = gel.pop("gel")
    for path, digest in trace["sha256_lf"].items():
        if sha((ROOT / path).read_bytes().replace(b"\r\n", b"\n")) != digest:
            raise ValueError(path)
    protocole = load_protocol()
    cards = load_migrated_cards()
    assert partition_corpus(cards, protocole) == gel == partition_corpus(cards[::-1], protocole)
    assert gel["counts"] == {"decouverte": 108, "cas_temoins": 27, "validation_externe_gelee": 45}
    for cl in gel["clusters"]:
        assert {gel["assignments"][m] for m in cl["members"]} == {gel["cluster_assignments"][cl["cluster_key"]]}
    for case in protocole["partition_corpus_anti_contamination"]["partitions"]["cas_temoins"]["cas_obligatoires"]:
        assert gel["assignments"]["::".join(case.split("/")[::-1])] == "cas_temoins"
    return gel, cards, protocole


def tirer(meta, seed):
    # Union des tirages marginaux et du tirage global, puis sur-échantillonnage intégral.
    groupes = defaultdict(list)
    for ident, m in meta.items():
        groupes["global"].append(ident)
        for axe in AXES:
            groupes[axe + "|" + str(m[axe])].append(ident)
    plan = {}
    for cle, ids in sorted(groupes.items()):
        rang = sorted(ids, key=lambda x: (sha(f"{seed}|{cle}|{x}".encode()), x))
        plan[cle] = {"ordre": rang, "aleatoire": rang[:(len(ids)+4)//5],
                     "rare": len(ids) < 10, "retenus": rang}
    return plan


def construire():
    gel, cards, protocole = verifier_gel()
    config = protocole["separation_plans_v3"]["plan_pilote_v3_1"]
    seed = protocole["double_evaluation_a_priori"]["perimetre_obligatoire"]["seed_tirage_aleatoire"]
    themes = [{k: t[k] for k in ("id", "perimetre_synthetique")}
              for t in lire(ROOT / "themes/taxonomy.json")["themes"]]
    paquets, meta, sources = {}, {}, {}
    for tid in config["perimetre"]:
        v = lire(ROOT / "themes" / tid / "manifest.json")["variantes"]
        refs = [{k: x[k] for k in ("id", "nom", "vision_directrice", "mecanismes_concrets")} for x in v]
        fiches = []
        for c in cards:
            key = c["theme_id"] + "::" + c["acteur_id"]
            if gel["assignments"][key] != "decouverte" or c["theme_id"] != tid:
                continue
            fid = "P" + sha(("vf30|" + key).encode())[:10]
            assert fid not in meta
            meta[fid] = dict(theme_id=tid, acteur_id=c["acteur_id"], millesime_source=c["millesime_source"],
                             pole_navigation=POLE_BY_THEME_NUM[int(tid[:2])], mode_v2=c["rattachement_vision_france"]["mode"])
            mesures = []
            for i, m in enumerate(c["mesures_phares"], 1):
                mid = f"{fid}-{i}"
                sid = "S" + sha(mid.encode())[:12]
                sources[sid] = dict(cle=key, mesure_index=i, mesure_id=mid, **m)
                mesures.append(dict(id=mid, source=sid, intitule=m["intitule"]))
            fiches.append(dict(id=fid, mesures=mesures))
        paq = dict(version="V3-0.1", theme_id=tid, variantes=refs, themes=themes,
                   fiches=sorted(fiches, key=lambda f: f["id"]))
        indice = re.search(r"https?://|#[0-9a-f]{6}\b|\b(?:RN|LFI|DLF|LR|PS|PCF|Horizons|Reconquête|Renaissance|Nouvelle [ÉE]nergie)\b|acteur_id|poids_pct|millesime|couleur|mode_v2",
                           octets(paq).decode(), re.I)
        if indice:
            raise ValueError(indice.group())
        paquets[tid[:2]] = paq
    assert len(meta) == 18 and len(sources) == sum(len(f["mesures"]) for p in paquets.values() for f in p["fiches"])
    plan = dict(version="V3-0.1", partition_sha256=gel["partition_sha256"], seed=seed,
                univers="Découverte des trois thèmes pilotes exclusivement. Toute fiche retenue est lue intégralement.",
                ordre="SHA256 UTF-8 de seed|cle_strate|id_fiche croissant, puis id. Premier plafond(n/5) par marge et global.",
                complement="Recensement intégral incluant strates rares, intersections, F3 et candidatures Niveau 2 des deux lectures.",
                axes=list(AXES), strates=tirer(meta, seed), doubles=sorted(meta),
                paquets_sha256={k: sha(octets(p)) for k, p in paquets.items()},
                guide_sha256=sha((BASE / "aveugle/guide.md").read_bytes().replace(b"\r\n", b"\n")))
    return {**{f"aveugle/{k}.json": v for k, v in paquets.items()},
            "coffre/meta.json": meta, "coffre/sources.json": sources, "coffre/tirage.json": plan}


if __name__ == "__main__":
    for path, data in construire().items():
        sceller(BASE / path, data)
        print(path, len(data), sha(octets(data)))
