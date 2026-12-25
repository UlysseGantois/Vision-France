"""Tests contradictoires V3-−1 : R6 (registre Dxxx & 4 états), 4 empreintes, macro 72, R7 (ACP) et Cloudflare."""

from __future__ import annotations

import copy
import json
import re
import sys
from decimal import Decimal as D
from pathlib import Path

import numpy as np
import pytest

ROOT = Path(__file__).resolve().parents[1]
for _p in (str(ROOT), str(ROOT / "scripts"), str(ROOT / "web" / "scripts")):
    if _p not in sys.path:
        sys.path.insert(0, _p)

import audit_manifests as am
import check_synthese as cs
import dependency_registry as dr
import political_data as pd_mod
import run_synthese as rs
import synthese_constraints as sc
import update_ventilation_bridge as uvb
from app.engine import Engine


# ---------------------------------------------------------------------------
# R6 · Registre persistant D001-D113 / D114+, permutation, 2 vagues, 4 états
# ---------------------------------------------------------------------------

def test_r6_permutation_themes_zero_renumerotation():
    """Permuter l'ordre des 18 thèmes ne provoque AUCUNE renumérotation des D001..D113,
    ni dans dependency_registry ni dans app/engine.py."""
    reg = dr.load_registry(ROOT)
    taxonomy = json.loads((ROOT / "themes/taxonomy.json").read_text(encoding="utf-8-sig"))["themes"]
    manifests_normal = {
        t["id"]: json.loads((ROOT / "themes" / t["id"] / "manifest.json").read_text(encoding="utf-8-sig"))
        for t in taxonomy
    }
    manifests_reversed = {tid: manifests_normal[tid] for tid in reversed(list(manifests_normal))}

    deps_norm, _ = dr.resolve_dependencies(manifests_normal, reg, allow_append=False)
    deps_rev, _ = dr.resolve_dependencies(manifests_reversed, reg, allow_append=False)
    assert len(deps_norm) == 113
    assert deps_norm == deps_rev
    assert [d["id"] for d in deps_norm] == [f"D{i:03d}" for i in range(1, 114)]

    # Même garantie dans app.engine.Engine
    matrix = am.read_json(ROOT / "synthese/matrice-dependances.json")
    model = am.read_json(ROOT / "synthese/modele-macro.json")
    e_norm = Engine(manifests_normal, matrix, model, registry=reg)
    e_rev = Engine(manifests_reversed, matrix, model, registry=reg)
    map_norm = {(e.left, e.right, e.a, e.detail): e.origin for e in e_norm.required}
    map_rev = {(e.left, e.right, e.a, e.detail): e.origin for e in e_rev.required}
    assert map_norm == map_rev


def test_r6_simulation_deux_vagues_d114_et_tombstone():
    """Simulation de 2 vagues successives :
    - Vague 1 : ajout d'une 5e variante en 18 créant D114 vers 01-energie-climat.
    - Vague 2 : ajout d'une 5e variante en 01-energie-climat -> la matrice doit classer
      la nouvelle 5e variante dans TOUTES les dépendances actives visant 01 (y compris D114).
    - Retrait/reformulation d'une dépendance -> tombe, jamais de réutilisation d'ID."""
    reg0 = dr.load_registry(ROOT)
    taxonomy = json.loads((ROOT / "themes/taxonomy.json").read_text(encoding="utf-8-sig"))["themes"]
    manifests = {
        t["id"]: json.loads((ROOT / "themes" / t["id"] / "manifest.json").read_text(encoding="utf-8-sig"))
        for t in taxonomy
    }

    # Vague 1 : ajouter v5 sur 18-europe-politique-etrangere avec dépendance bloquante vers 01-energie-climat
    v5_18 = copy.deepcopy(manifests["18-europe-politique-etrangere"]["variantes"][0])
    v5_18["id"] = "souverainete-energetique-v3"
    v5_18["dependances_entrantes"] = [
        {
            "dep_id": "v3-souverainete-vers-01",
            "theme_cible": "01-energie-climat",
            "condition_requise": "Garantir une trajectoire électrique pilotable de 550 TWh avant 2035.",
            "criticite": "bloquante",
        }
    ]
    manifests["18-europe-politique-etrangere"]["variantes"].append(v5_18)
    deps_w1, reg_w1 = dr.resolve_dependencies(manifests, reg0, allow_append=True, vague="V3-vague-1")
    assert len(deps_w1) == 114
    d114 = next(d for d in deps_w1 if d["id"] == "D114")
    assert d114["variante"] == "souverainete-energetique-v3"
    assert d114["theme_cible"] == "01-energie-climat"
    assert reg_w1["next_id"] == 115

    # Vague 2 : ajouter v5 sur 01-energie-climat -> D114 doit rester D114, et check_matrix rejette
    # toute matrice n'ayant pas classé la 5e variante de 01 dans D114 (et dans les D001-D113 visant 01) !
    v5_01 = copy.deepcopy(manifests["01-energie-climat"]["variantes"][0])
    v5_01["id"] = "nucleaire-base-etendu-v3"
    v5_01["dependances_entrantes"] = []
    manifests["01-energie-climat"]["variantes"].append(v5_01)
    deps_w2, reg_w2 = dr.resolve_dependencies(manifests, reg_w1, allow_append=True, vague="V3-vague-2")
    assert len(deps_w2) == 114
    assert next(d for d in deps_w2 if d["variante"] == "souverainete-energetique-v3")["id"] == "D114"

    # Construire audit synthétique + matrice incomplète sur D114 -> doit échouer
    audit_w2 = am.build_audit(ROOT)
    audit_w2["variantes"]["souverainete-energetique-v3"] = {
        **audit_w2["variantes"][manifests["18-europe-politique-etrangere"]["variantes"][0]["id"]],
        "theme_id": "18-europe-politique-etrangere",
    }
    audit_w2["variantes"]["nucleaire-base-etendu-v3"] = {
        **audit_w2["variantes"][manifests["01-energie-climat"]["variantes"][0]["id"]],
        "theme_id": "01-energie-climat",
    }
    audit_w2["dependances_bloquantes"] = deps_w2
    matrix_w2 = am.read_json(ROOT / "synthese/matrice-dependances.json")
    # Ajouter D114 en omettant volontairement nucleaire-base-etendu-v3
    matrix_w2["dependances_bloquantes"].append({
        "id": "D114",
        "compatibles": [v["id"] for v in manifests["01-energie-climat"]["variantes"][:4]],
        "sous_conditions": [],
        "incompatibles": [],
        "justification": "Test vague 1 sans la 5e variante de vague 2.",
        "avant_execution": "",
        "si_echec": "",
    })
    with pytest.raises(ValueError, match="classement incomplet"):
        cs.check_matrix(matrix_w2, audit_w2)

    # Classer souverainete-energetique-v3 (vague 1, thème 18) et nucleaire-base-etendu-v3
    # (vague 2, thème 01) dans TOUTES les dépendances actives visant 18 et 01 (D001-D113 + D114) -> PASS !
    targets_18 = {d["id"] for d in deps_w2 if d["theme_cible"] == "18-europe-politique-etrangere"}
    targets_01 = {d["id"] for d in deps_w2 if d["theme_cible"] == "01-energie-climat"}
    assert "D114" in targets_01 and len(targets_01) >= 2 and len(targets_18) >= 1
    for row in matrix_w2["dependances_bloquantes"]:
        if row["id"] in targets_18 and "souverainete-energetique-v3" not in (
            row["compatibles"] + row["sous_conditions"] + row["incompatibles"]
        ):
            row["compatibles"].append("souverainete-energetique-v3")
    # Tant que la 5e variante de 01 manque dans D114, check_matrix doit encore échouer !
    with pytest.raises(ValueError, match="classement incomplet"):
        cs.check_matrix(matrix_w2, audit_w2)
    for row in matrix_w2["dependances_bloquantes"]:
        if row["id"] in targets_01 and "nucleaire-base-etendu-v3" not in (
            row["compatibles"] + row["sous_conditions"] + row["incompatibles"]
        ):
            row["compatibles"].append("nucleaire-base-etendu-v3")
    cs.check_matrix(matrix_w2, audit_w2)

    # Tombstone : retirer v5_18 -> D114 passe en tombstone et un nouvel ajout prend D115 (jamais D114)
    manifests["18-europe-politique-etrangere"]["variantes"].pop()
    _, reg_tomb = dr.resolve_dependencies(manifests, reg_w2, allow_append=True, vague="V3-tomb")
    d114_entry = next(r for r in reg_tomb["dependances"] if r["id"] == "D114")
    assert d114_entry["statut"] == "tombstone"
    v5_bis = copy.deepcopy(v5_18)
    v5_bis["dependances_entrantes"][0]["dep_id"] = "v3-nouvelle-dep-apres-tombe"
    manifests["18-europe-politique-etrangere"]["variantes"].append(v5_bis)
    deps_after, reg_after = dr.resolve_dependencies(manifests, reg_tomb, allow_append=True, vague="V3-vague-3")
    assert any(d["id"] == "D115" for d in deps_after)
    assert all(d["id"] != "D114" for d in deps_after)


def test_r6_faisabilite_en_quatre_etats():
    """Vérifie la classification de faisabilité en 4 états (R6)."""
    audit_mini = {
        "themes": ["t1", "t2"],
        "variantes": {
            "t1-a": {"theme_id": "t1"}, "t1-b": {"theme_id": "t1"},
            "t2-a": {"theme_id": "t2"}, "t2-b": {"theme_id": "t2"},
        },
        "dependances_bloquantes": [
            {"id": "D001", "variante": "t1-a", "theme_cible": "t2", "condition": "Condition test"},
        ],
    }

    # 1. compatibilite_structurelle
    m1 = {
        "conflits": [],
        "goulots_ressources": [],
        "dependances_bloquantes": [
            {"id": "D001", "compatibles": ["t2-a"], "sous_conditions": ["t2-b"], "incompatibles": []}
        ],
    }
    assert sc.classify_feasibility(audit_mini, m1)["etat"] == "compatibilite_structurelle"

    # 2. faisabilite_sous_conditions_explicites
    m2 = {
        "conflits": [
            {"variante_a": "t1-b", "variante_b": "t2-a", "severite": "bloquant"},
            {"variante_a": "t1-b", "variante_b": "t2-b", "severite": "bloquant"},
        ],
        "goulots_ressources": [],
        "dependances_bloquantes": [
            {"id": "D001", "compatibles": [], "sous_conditions": ["t2-a", "t2-b"], "incompatibles": []}
        ],
    }
    res2 = sc.classify_feasibility(audit_mini, m2)
    assert res2["etat"] == "faisabilite_sous_conditions_explicites"
    assert res2["conditions_actives"] == ["D001"]

    # 3. conditions_conjointement_irrealisables (plafond de ressource ou conflit d'échéance)
    m3 = copy.deepcopy(m2)
    m3["goulots_ressources"] = [
        {"ressource": "ingenieurs-nucleaire", "variantes_concernees": ["t1-a", "t2-a", "t2-b"]}
    ]
    res3 = sc.classify_feasibility(audit_mini, m3, resource_caps={"ingenieurs-nucleaire": 1})
    assert res3["etat"] == "conditions_conjointement_irrealisables"

    # 4. impossibilite_demontree
    m4 = copy.deepcopy(m2)
    m4["dependances_bloquantes"][0]["sous_conditions"] = []
    m4["dependances_bloquantes"][0]["incompatibles"] = ["t2-a", "t2-b"]
    assert sc.classify_feasibility(audit_mini, m4)["etat"] == "impossibilite_demontree"


def test_r6_engine_strict_registry_et_non_ecrasement(tmp_path):
    """Codex B5 : Engine refuse une dépendance hors registre par défaut (zéro dérive silencieuse)
    et init_registry_file refuse d'écraser un registre existant."""
    manifests_unknown = {
        "t1": {"variantes": [{
            "id": "v1", "impact_budgetaire_annuel_mdeur": {"type_depense": "neutre"},
            "dependances_entrantes": [{
                "theme_cible": "t2", "condition_requise": "Dépendance non enregistrée", "criticite": "bloquante",
            }],
            "effets_de_bord_sortants": [],
        }]},
        "t2": {"variantes": [{
            "id": "v2", "impact_budgetaire_annuel_mdeur": {"type_depense": "neutre"},
            "dependances_entrantes": [], "effets_de_bord_sortants": [],
        }]},
    }
    with pytest.raises(ValueError, match="absente du registre"):
        Engine(manifests_unknown, {}, {}, registry={"next_id": 1, "dependances": []})

    # Avec allow_ephemeral_registry=True (option de test explicite), fonctionne
    e_ok = Engine(manifests_unknown, {}, {}, registry={"next_id": 1, "dependances": []}, allow_ephemeral_registry=True)
    assert len(e_ok.required) == 1

    # Refus d'écrasement destructif du registre existant
    with pytest.raises(FileExistsError):
        dr.init_registry_file(ROOT, force_overwrite=False)


def test_r6_classify_feasibility_au_dela_32_feuilles_et_invariance_ordre():
    """Codex B6 & Gemini B4 : 6 thèmes binaires (2^6 = 64 feuilles) où les 63 premières
    feuilles violent le plafond de ressource (cap = 0 sur les options 'bad') et seule la
    64e feuille (toutes 'ok') est valide -> doit trouver compatibilite_structurelle,
    quel que soit l'ordre des domaines."""
    themes = [f"t{i}" for i in range(6)]
    variants = {}
    bad_vars = []
    for t in themes:
        variants[f"{t}-bad"] = {"theme_id": t}
        variants[f"{t}-ok"] = {"theme_id": t}
        bad_vars.append(f"{t}-bad")
    audit_64 = {"themes": themes, "variantes": variants, "dependances_bloquantes": []}
    matrix_64 = {
        "conflits": [],
        "dependances_bloquantes": [],
        "goulots_ressources": [{"ressource": "plafond-strict", "variantes_concernees": bad_vars}],
    }
    res_fwd = sc.classify_feasibility(audit_64, matrix_64, resource_caps={"plafond-strict": 0})
    assert res_fwd["etat"] == "compatibilite_structurelle"
    assert res_fwd["temoin"] == [f"{t}-ok" for t in themes]

    # Permutation inverse des thèmes et des variantes -> même verdict !
    audit_rev = {
        "themes": list(reversed(themes)),
        "variantes": {k: variants[k] for k in reversed(list(variants))},
        "dependances_bloquantes": [],
    }
    res_rev = sc.classify_feasibility(audit_rev, matrix_64, resource_caps={"plafond-strict": 0})
    assert res_rev["etat"] == "compatibilite_structurelle"
    assert set(res_rev["temoin"]) == {f"{t}-ok" for t in themes}


def test_r6_classify_feasibility_budget_borne_sans_faux_conditionnel():
    """Codex B6 & W5 : exerce explicitement la branche critique où la recherche structurelle
    épuise node_budget (exh1=True) tandis que la recherche conditionnelle trouve un témoin
    conditionnel dans ce même budget -> doit retourner indetermine_budget_recherche avec
    phase='recherche_structurelle_incomplete' (jamais faisabilite_sous_conditions_explicites)."""
    # t0 (3 options : t0-cond en tête, t0-bad, t0-ok) est choisi en premier par MRV (< 4).
    # Plafond cap=1 sur {t0-bad, t2-a..t2-d} :
    # - Phase 1 (allow_conditional=False) élimine t0-cond, essaie t0-bad puis les 4 branches t1-*
    #   (toutes en échec au niveau t2 -> >= 6 visites) => exh1=True pour node_budget=5.
    # - Phase 2 (allow_conditional=True) essaie t0-cond en premier -> feuille [t0-cond, t1-a, t2-a]
    #   en 4 visites (<= 5) avec conditions_actives=['D001'] !
    themes = ["t0", "t1", "t2"]
    variants = {
        "t0-cond": {"theme_id": "t0"},
        "t0-bad": {"theme_id": "t0"},
        "t0-ok": {"theme_id": "t0"},
        "t1-a": {"theme_id": "t1"}, "t1-b": {"theme_id": "t1"},
        "t1-c": {"theme_id": "t1"}, "t1-d": {"theme_id": "t1"},
        "t2-a": {"theme_id": "t2"}, "t2-b": {"theme_id": "t2"},
        "t2-c": {"theme_id": "t2"}, "t2-d": {"theme_id": "t2"},
    }
    audit_b = {
        "themes": themes,
        "variantes": variants,
        "dependances_bloquantes": [
            {"id": "D001", "variante": "t0-cond", "theme_cible": "t1", "condition": "Condition test B6"}
        ],
    }
    matrix_b = {
        "conflits": [],
        "dependances_bloquantes": [
            {"id": "D001", "compatibles": [], "sous_conditions": ["t1-a", "t1-b", "t1-c", "t1-d"], "incompatibles": []}
        ],
        "goulots_ressources": [
            {"ressource": "cap-t0-t2", "variantes_concernees": ["t0-bad", "t2-a", "t2-b", "t2-c", "t2-d"]}
        ],
    }
    # Sans plafond de nœuds : compatibilite_structurelle (via t0-ok, t1-a, t2-a)
    assert sc.classify_feasibility(audit_b, matrix_b, resource_caps={"cap-t0-t2": 1})["etat"] == "compatibilite_structurelle"

    # Avec node_budget=5 : exh1=True en phase 1, phase 2 trouve t0-cond en 4 visites !
    res_hit = sc.classify_feasibility(audit_b, matrix_b, resource_caps={"cap-t0-t2": 1}, node_budget=5)
    assert res_hit["etat"] == "indetermine_budget_recherche"
    assert res_hit["motifs"].get("phase") == "recherche_structurelle_incomplete"
    assert res_hit["conditions_actives"] == ["D001"]

    # Sous permutation inverse des thèmes : jamais de faux faisabilite_sous_conditions_explicites
    res_rev = sc.classify_feasibility(
        {**audit_b, "themes": list(reversed(themes))},
        matrix_b,
        resource_caps={"cap-t0-t2": 1},
        node_budget=5,
    )
    assert res_rev["etat"] in ("compatibilite_structurelle", "indetermine_budget_recherche")
    assert res_rev["etat"] != "faisabilite_sous_conditions_explicites"


def test_r6_detection_derive_silencieuse_condition_dep_id_constant():
    """Codex B7 (Round 2) : modifier condition_requise à dep_id constant lève ValueError
    par défaut (zéro dérive silencieuse) et exige soit une tombe + nouvel ID, soit une
    reformulation explicitement approuvée et tracée."""
    reg = {
        "schema_version": "v3-registre-dependances-1.0",
        "mode": "append_only",
        "frozen_baseline_max_id": "D001",
        "next_id": 2,
        "dependances": [{
            "id": "D001",
            "cle_metier": "v1::t2::dep-stable-1",
            "dep_id": "dep-stable-1",
            "theme_source": "t1",
            "variante": "v1",
            "theme_cible": "t2",
            "condition": "Condition initiale exacte de 550 TWh.",
            "statut": "active",
            "vague": "V3-vague-1",
            "remplacee_par": [],
            "motif_tombstone": None,
        }],
    }
    manifests_drift = {
        "t1": {"variantes": [{
            "id": "v1",
            "dependances_entrantes": [{
                "dep_id": "dep-stable-1",
                "theme_cible": "t2",
                "condition_requise": "Condition substantiellement modifiée : sortie du marché UE.",
                "criticite": "bloquante",
            }],
        }]},
        "t2": {"variantes": [{"id": "v2", "dependances_entrantes": []}]},
    }
    # Rejeté en lecture comme en append sans décision explicite
    with pytest.raises(ValueError, match="Dérive silencieuse"):
        dr.resolve_dependencies(manifests_drift, reg, allow_append=False)
    with pytest.raises(ValueError, match="Dérive silencieuse"):
        dr.resolve_dependencies(manifests_drift, reg, allow_append=True)

    # Reformulation éditoriale explicite approuvée -> tracée dans historique_reformulations
    resolved, reg_ref = dr.resolve_dependencies(
        manifests_drift,
        reg,
        allow_append=True,
        vague="V3-reform",
        approved_reformulations={"D001": "Clarification rédactionnelle approuvée sans changement de portée."},
    )
    assert resolved[0]["id"] == "D001"
    assert len(reg_ref["dependances"][0]["historique_reformulations"]) == 1


# ---------------------------------------------------------------------------
# 4 empreintes (corpus / governance / execution / publication)
# ---------------------------------------------------------------------------

def test_quatre_empreintes_isolation_agents_md(tmp_path):
    """Modifier AGENTS.md fait varier governance_sha256 et le cache run_synthese,
    sans invalider corpus_sha256 ni check_synthese."""
    audit_real = am.build_audit(ROOT)
    emp = audit_real["empreintes"]
    assert set(emp) == {"corpus_sha256", "governance_sha256", "execution_sha256", "publication_sha256", "fichiers"}
    assert "AGENTS.md" in emp["fichiers"]["governance"]
    assert "AGENTS.md" not in emp["fichiers"]["corpus"]
    assert "synthese/registre-dependances.json" in emp["fichiers"]["corpus"]

    # Simuler un changement de governance_sha256 : _corpus_audit_view reste identique,
    # mais run_synthese.fingerprint() change !
    mutated = copy.deepcopy(audit_real)
    mutated["empreintes"]["governance_sha256"] = "0" * 64
    assert cs._corpus_audit_view(mutated) == cs._corpus_audit_view(audit_real)
    assert rs.fingerprint(mutated) != rs.fingerprint(audit_real)

    # Simuler un changement de corpus_sha256 : _corpus_audit_view diverge !
    mutated_corpus = copy.deepcopy(audit_real)
    mutated_corpus["empreintes"]["corpus_sha256"] = "f" * 64
    assert cs._corpus_audit_view(mutated_corpus) != cs._corpus_audit_view(audit_real)


# ---------------------------------------------------------------------------
# Macro : interdiction 30/35/35 & contrôle exact des 72 échéanciers P1-P4
# ---------------------------------------------------------------------------

def test_interdiction_cle_forfaitaire_30_35_35_v3():
    row_mixte = {
        "theme_id": "01-energie-climat",
        "type_depense": "mixte",
        "budget": {"depenses": {"central": D("10.0")}},
        "hypothese_chiffrage": "Nouvelle variante V3 sans ventilation explicite.",
    }
    with pytest.raises(ValueError, match="30/35/35"):
        uvb._split_variant("nouvelle-variante-v3", row_mixte)

    # Avec ventilation explicite réconciliée -> accepté
    explicit = {
        "nouvelle-variante-v3": {
            "fonctionnement": 2, "investissement": 6, "transferts": 2,
            "justification": "Ventilation documentée par mécanisme.",
        }
    }
    res = uvb._split_variant("nouvelle-variante-v3", row_mixte, explicit_splits=explicit)
    assert res["investissement"] == 6


# ---------------------------------------------------------------------------
# R7 · ACP 2D (contre-exemple mu=(80,20), cardinalités {4,5,6}, rang < 2)
# ---------------------------------------------------------------------------

def test_r7_contre_exemple_recentrage_hybride():
    """Preuve numérique du contre-exemple R7 : pour mu=(80, 20), l'hybride (50, 50)
    est PLUS éloigné du centre mu que le sommet pur (100, 0) : 1800 > 800."""
    mu = np.array([80.0, 20.0])
    hybride = np.array([50.0, 50.0])
    pur = np.array([100.0, 0.0])
    d2_hybride = float(np.sum((hybride - mu) ** 2))
    d2_pur = float(np.sum((pur - mu) ** 2))
    assert d2_hybride == 1800.0
    assert d2_pur == 800.0
    assert d2_hybride > d2_pur


def test_r7_acp_cardinalites_mixtes_4_5_6_et_parite_ts():
    """Jeu synthétique à cardinalités mixtes {4, 5, 6}, thème vide et rang < 2."""
    themes = {
        "t4": ["a1", "a2", "a3", "a4"],
        "t5": ["b1", "b2", "b3", "b4", "b5"],
        "t6": ["c1", "c2", "c3", "c4", "c5", "c6"],
    }

    def _pos(millesime, parts):
        return {
            "millesime_source": millesime,
            "rattachement_vision_france": {
                "ponderation_variantes": [{"variante_id": k, "poids_pct": v} for k, v in parts.items()]
            },
        }

    positions = {
        "act1": {"t4": _pos("2027", {"a1": 60, "a2": 40}), "t5": _pos("2027", {"b5": 80}), "t6": _pos("2027", {"c6": 50})},
        "act2": {"t4": _pos("2027", {"a3": 70}), "t5": _pos("2027", {"b2": 50, "b4": 30}), "t6": _pos("2027", {"c1": 40, "c5": 40})},
        "act3": {"t4": _pos("2027", {}), "t5": _pos("2027", {"b1": 100}), "t6": _pos("2027", {"c3": 90})},
    }
    programs = [
        {"selection": {"t4": "a1", "t5": "b1", "t6": "c1"}},
        {"selection": {"t4": "a2", "t5": "b2", "t6": "c2"}},
        {"selection": {"t4": "a3", "t5": "b3", "t6": "c3"}},
        {"selection": {"t4": "a4", "t5": "b4", "t6": "c4"}},
    ]

    fr = pd_mod.frame(themes, positions, programs, only_2027=False, actors_only=False)
    assert fr is not None
    assert fr["diagnostics"]["n_colonnes"] == 15
    assert set(fr["axes"]["t4"]) == set(themes["t4"])
    assert set(fr["axes"]["t5"]) == set(themes["t5"])
    assert set(fr["axes"]["t6"]) == set(themes["t6"])
    assert fr["diagnostics"]["tolerance_python_ts"] == {"atol": 1e-9, "rtol": 1e-9}

    # Vérifier la parité RÉELLE Python -> TypeScript (web/src/political.ts::projection)
    # sur les deux modes (conjoint et actors_only) via Node.js !
    import subprocess
    atol = fr["diagnostics"]["tolerance_python_ts"]["atol"]
    rtol = fr["diagnostics"]["tolerance_python_ts"]["rtol"]
    fr_act = pd_mod.frame(themes, positions, programs, only_2027=False, actors_only=True)
    assert fr_act is not None
    assert fr_act["diagnostics"]["mode"] == "acteurs_seuls_p_supp"
    assert fr_act["diagnostics"]["part_inertie_p1_p4_pct"] == 0.0
    assert "P1" in fr_act["points"]

    ts_payload = {
        "edition": {
            "actors": [{"id": a, "nom": a, "repere_texte": a, "couleurs": {"clair": "#000000", "sombre": "#ffffff"}} for a in positions],
            "positions": positions,
            "variants": themes,
            "frames": {"": {"all": fr, "2027": fr}},
            "framesActorsOnly": {"": {"all": fr_act, "2027": fr_act}},
        },
        "positions": positions,
    }
    node_script = r"""
import { projection } from './web/src/political.ts'
const input = JSON.parse(await new Promise(r => { let s = ''; process.stdin.on('data', d => s += d); process.stdin.on('end', () => r(s)) }))
const out = { conjoint: {}, actors_only: {} }
for (const [act, cards] of Object.entries(input.positions)) {
  out.conjoint[act] = projection(input.edition, '', false, cards, false).me
  out.actors_only[act] = projection(input.edition, '', false, cards, true).me
}
process.stdout.write(JSON.stringify(out))
"""
    proc = subprocess.run(
        ["node", "--experimental-strip-types", "--input-type=module", "-e", node_script],
        input=json.dumps(ts_payload),
        cwd=str(ROOT),
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=True,
    )
    ts_res = json.loads(proc.stdout)
    for mode_key, py_frame in (("conjoint", fr), ("actors_only", fr_act)):
        for act in positions:
            pt_ts = ts_res[mode_key][act]
            pt_py = py_frame["points"][act]
            assert np.isclose(pt_ts["x"], pt_py["x"], atol=atol, rtol=rtol)
            assert np.isclose(pt_ts["y"], pt_py["y"], atol=atol, rtol=rtol)

    # Thème vide (aucun acteur sur t6) mais reste de rang >= 2 -> valide sans crash
    pos_empty_t6 = copy.deepcopy(positions)
    for act in pos_empty_t6:
        pos_empty_t6[act]["t6"] = _pos("2027", {})
    fr_empty_t6 = pd_mod.frame(themes, pos_empty_t6, programs=[], only_2027=False, actors_only=True)
    assert fr_empty_t6 is not None
    assert fr_empty_t6["centers"]["t6"] == [0.0, 0.0]

    # Rang < 2 (1 seul point distinct ou périmètre vide) -> None proprement
    pos_rank1 = {
        "act1": {"t4": _pos("2027", {"a1": 100})},
        "act2": {"t4": _pos("2027", {"a2": 100})},
    }
    assert pd_mod.frame({"t4": themes["t4"]}, pos_rank1, programs=[], only_2027=False, actors_only=True) is None
    assert pd_mod.frame({}, positions, programs=[], only_2027=False) is None


def test_r7_perturbation_alignement_et_plan_quasi_degenere():
    """Gemini B5 : vérifie la stabilité du sous-espace 2D sous petite perturbation (Procrustes /
    angles principaux) sur un jeu bien conditionné vs la détection d'un plan quasi dégénéré
    (sigma2/sigma3 proche de 1) sans NaN ni crash."""
    themes = {"t1": ["v1", "v2", "v3", "v4"], "t2": ["w1", "w2", "w3", "w4"]}

    def _p(parts1, parts2):
        return {
            "t1": {"millesime_source": "2027", "rattachement_vision_france": {
                "ponderation_variantes": [{"variante_id": k, "poids_pct": v} for k, v in parts1.items() if v]
            }},
            "t2": {"millesime_source": "2027", "rattachement_vision_france": {
                "ponderation_variantes": [{"variante_id": k, "poids_pct": v} for k, v in parts2.items() if v]
            }},
        }

    def _coords_matrix(frame_obj, keys):
        return np.array([[frame_obj["points"][k]["x"], frame_obj["points"][k]["y"]] for k in keys], dtype=float)

    def _procrustes_error(A, B):
        Ac = A - A.mean(axis=0)
        Bc = B - B.mean(axis=0)
        U, _, Vt = np.linalg.svd(Ac.T @ Bc)
        R = U @ Vt
        return float(np.linalg.norm(Ac @ R - Bc) / max(np.linalg.norm(Ac), 1e-12))

    # 1. Jeu bien conditionné (2 axes dominants nettement séparés de l'axe 3)
    pos_well = {
        "a1": _p({"v1": 90, "v2": 10}, {"w1": 90, "w2": 10}),
        "a2": _p({"v1": 10, "v2": 90}, {"w1": 10, "w2": 90}),
        "a3": _p({"v3": 90, "v4": 10}, {"w1": 50, "w2": 50}),
        "a4": _p({"v1": 50, "v2": 50}, {"w3": 80, "w4": 20}),
        "a5": _p({"v2": 70, "v3": 30}, {"w2": 70, "w3": 30}),
    }
    pos_well_eps = copy.deepcopy(pos_well)
    pos_well_eps["a1"]["t1"]["rattachement_vision_france"]["ponderation_variantes"] = [
        {"variante_id": "v1", "poids_pct": 89}, {"variante_id": "v2", "poids_pct": 11}
    ]
    f0 = pd_mod.frame(themes, pos_well, programs=[], only_2027=False, actors_only=True)
    f1 = pd_mod.frame(themes, pos_well_eps, programs=[], only_2027=False, actors_only=True)
    assert f0 is not None and f1 is not None
    assert f0["diagnostics"]["ratio_sigma2_sigma3"] > 1.3
    err = _procrustes_error(_coords_matrix(f0, list(pos_well)), _coords_matrix(f1, list(pos_well)))
    assert err < 0.05

    # 2. Jeu quasi dégénéré (4 programmes orthogonaux purs P1-P4 -> sigma1 == sigma2 == sigma3,
    #    légèrement cassé à ~1.001 par une petite contribution acteur)
    programs_deg = [
        {"selection": {"t1": "v1", "t2": "w1"}},
        {"selection": {"t1": "v2", "t2": "w2"}},
        {"selection": {"t1": "v3", "t2": "w3"}},
        {"selection": {"t1": "v4", "t2": "w4"}},
    ]
    pos_deg = {"act": _p({"v1": 51, "v2": 49}, {"w1": 51, "w2": 49})}
    f_deg = pd_mod.frame(themes, pos_deg, programs=programs_deg, only_2027=False, actors_only=False)
    assert f_deg is not None
    assert 1.0 <= f_deg["diagnostics"]["ratio_sigma2_sigma3"] < 1.05
    for pt in f_deg["points"].values():
        assert np.isfinite(pt["x"]) and np.isfinite(pt["y"])


# ---------------------------------------------------------------------------
# Accessibilité E/F WCAG AA & Cloudflare fail-fast
# ---------------------------------------------------------------------------

def _luminance(hex_color: str) -> float:
    def lin(c: int) -> float:
        x = c / 255.0
        return x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4
    r, g, b = map(lin, bytes.fromhex(hex_color[1:]))
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def _contrast(c1: str, c2: str) -> float:
    l1, l2 = sorted((_luminance(c1), _luminance(c2)))
    return (l2 + 0.05) / (l1 + 0.05)


def test_couleurs_e_f_wcag_aa():
    css = (ROOT / "web/src/positions.css").read_text(encoding="utf-8")
    m_e_day = re.search(r'\[data-part="E"\]\s*\{\s*--part-tone:\s*(#[0-9a-fA-F]{6})', css)
    m_f_day = re.search(r'\[data-part="F"\]\s*\{\s*--part-tone:\s*(#[0-9a-fA-F]{6})', css)
    m_e_dark = re.search(r'data-mode="dark"\]\s+\.distribution\s+\[data-part="E"\]\s*\{\s*--part-tone:\s*(#[0-9a-fA-F]{6})', css)
    m_f_dark = re.search(r'data-mode="dark"\]\s+\.distribution\s+\[data-part="F"\]\s*\{\s*--part-tone:\s*(#[0-9a-fA-F]{6})', css)
    assert all((m_e_day, m_f_day, m_e_dark, m_f_dark))
    for bg in ("#FAF9F5", "#FFFFFF"):
        assert _contrast(m_e_day.group(1), bg) >= 4.5
        assert _contrast(m_f_day.group(1), bg) >= 4.5
    for bg in ("#111A29", "#192536"):
        assert _contrast(m_e_dark.group(1), bg) >= 4.5
        assert _contrast(m_f_dark.group(1), bg) >= 4.5


def test_cloudflare_fail_fast_et_reproductibilite():
    import verify_build_env as vbe

    build_py = (ROOT / "web/scripts/build_data.py").read_text(encoding="utf-8")
    assert '"unavailable": True' not in build_py
    assert '"2026-12-24"' not in build_py
    pyproject = (ROOT / "pyproject.toml").read_text(encoding="utf-8")
    assert "numpy" in pyproject
    cf_sh = (ROOT / "web/scripts/build-cloudflare.sh").read_text(encoding="utf-8")
    assert "verify_build_env.py" in cf_sh
    assert "uv sync --frozen --no-dev" in cf_sh
    assert "--no-deps" in cf_sh
    wrangler = json.loads((ROOT / "web/wrangler.jsonc").read_text(encoding="utf-8"))
    assert wrangler["name"] == "visions-france"
    assert wrangler["assets"]["directory"] == "./dist"

    # Codex B8 : vérification transitive exacte contre uv.lock (succès sur env courant,
    # échec fail-fast sur un environnement volontairement divergent)
    closure = vbe.verify_installed_environment(ROOT / "uv.lock")
    assert closure["numpy"] == "2.5.5"
    assert closure["jsonschema"] == "4.26.0"
    assert "referencing" in closure and "attrs" in closure
    divergent = dict(closure)
    divergent["referencing"] = "0.0.1-divergent"
    with pytest.raises(ValueError, match="Divergence d'environnement"):
        vbe.verify_installed_environment(ROOT / "uv.lock", installed_versions=divergent)
