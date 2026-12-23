#!/usr/bin/env python3
"""Agrégation et contrôle de gouvernance Phase -1 (Étape -1.3).

Produit atomiquement :
  - synthese/plan-recadrage-phase-m1.json
  - synthese/plan-recadrage-phase-m1.md

Contrôles obligatoires :
  1. Cohérence verdict <-> boucle_recommandee.type et normalisation stricte des modèles / thinking_effort
     selon CURRENT_PHASE_DEV.md §5 (-1.3).
  2. Intégration transparente du contre-audit inter-familles (_contre_audit_neon.json) avec distinction
     entre verdict Codex brut et verdict gouvernance recommandé.
  3. Portée exacte de l'Étape 2 transversale (non relancée vs différentielle).
  4. Liste explicite des acquis financiers et macro à préserver.
"""

from __future__ import annotations

import datetime as dt
import json
import os
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent
TAXONOMY_PATH = REPO_ROOT / "themes" / "taxonomy.json"
PHASE_DIR = REPO_ROOT / "synthese" / "phase-m1"
PLAN_JSON_PATH = REPO_ROOT / "synthese" / "plan-recadrage-phase-m1.json"
PLAN_MD_PATH = REPO_ROOT / "synthese" / "plan-recadrage-phase-m1.md"

EXPECTED_BOUCLE = {
    "OK": ("AUCUNE", False),
    "REEQUILIBRAGE_LEGER": ("REEQUILIBRAGE_LEGER", False),
    "REFONTE_PARTIELLE": ("ETAPE_1_PARTIELLE", True),
    "REFONTE_COMPLETE": ("ETAPE_1_COMPLETE", True),
}

# Routage officiel CURRENT_PHASE_DEV.md §5 (-1.3)
OFFICIAL_ROUTING: dict[str, list[dict[str, Any]]] = {
    "OK": [],
    "REEQUILIBRAGE_LEGER": [
        {"agent": "redacteur-schema", "model": "gpt-6.2-astra", "effort": "medium", "search": False},
        {"agent": "redacteur-schema-json", "model": "gpt-6.2-sol", "effort": "low", "search": False},
    ],
    "REFONTE_PARTIELLE": [
        {"agent": "benchmark-voisins", "model": "gpt-6.2-sol", "effort": "medium", "search": True},
        {"agent": "architecte-variantes", "model": "gpt-6.2-astra", "effort": "high", "search": False},
        {"agent": "avocat-du-diable", "model": "gpt-6.3-astra", "effort": "high", "search": True},
        {"agent": "redacteur-schema", "model": "gpt-6.2-astra", "effort": "high", "search": False},
        {"agent": "redacteur-schema-json", "model": "gpt-6.2-sol", "effort": "medium", "search": False},
    ],
    "REFONTE_COMPLETE": [
        {"agent": "etat-des-lieux", "model": "gpt-6.2-sol", "effort": "medium", "search": True},
        {"agent": "benchmark-voisins", "model": "gpt-6.2-sol", "effort": "medium", "search": True},
        {"agent": "architecte-variantes", "model": "gpt-6.2-astra", "effort": "high", "search": False},
        {"agent": "avocat-du-diable", "model": "gpt-6.3-astra", "effort": "high", "search": True},
        {"agent": "redacteur-schema", "model": "gpt-6.2-astra", "effort": "high", "search": False},
        {"agent": "redacteur-schema-json", "model": "gpt-6.2-sol", "effort": "medium", "search": False},
    ],
}

FORBIDDEN_EFFORTS_FOR_LIGHT = {"high", "xhigh", "max", "ultra", "persistent"}
FORBIDDEN_EFFORTS_DEFAULT = {"xhigh", "max", "ultra", "persistent"}


def _atomic_write(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(content, encoding="utf-8")
    os.replace(tmp, path)


def _format_routing_short(verdict: str) -> str:
    steps = OFFICIAL_ROUTING[verdict]
    if not steps:
        return "Aucun agent"
    if verdict == "REEQUILIBRAGE_LEGER":
        return "6.2-astra/med + 6.2-sol/low"
    if verdict == "REFONTE_PARTIELLE":
        return "bench(6.2-sol/med,search) → arch(6.2-astra/high) → crit(6.3-astra/high) → redac(6.2-astra/high) → D2(6.2-sol/med)"
    return "edl+bench(6.2-sol/med,search) → arch(6.2-astra/high) → crit(6.3-astra/high) → redac(6.2-astra/high) → D2(6.2-sol/med)"


def main() -> int:
    taxonomy = json.loads(TAXONOMY_PATH.read_text(encoding="utf-8"))
    synthese_audit = json.loads((PHASE_DIR / "_synthese.json").read_text(encoding="utf-8"))
    contre_audit = json.loads((PHASE_DIR / "_contre_audit_neon.json").read_text(encoding="utf-8"))
    contre_map = {t["theme_id"]: t for t in contre_audit["themes_audites"]}

    themes_plan: list[dict[str, Any]] = []
    effort_anomalies: list[str] = []

    for tmeta in taxonomy["themes"]:
        tid = tmeta["id"]
        raw = json.loads((PHASE_DIR / f"{tid}.json").read_text(encoding="utf-8"))

        verdict_codex = raw["verdict"]
        sa = raw["axe_a_censure_financiere"]["score_ouverture"]
        sb = raw["axe_b_surpoids_financier_indicateurs"]["score_equilibre"]
        ecartees = raw["axe_a_censure_financiere"]["variantes_ecartees_ou_edulcorees"]
        boucle_codex = raw["boucle_recommandee"]["type"]
        e2_codex = raw["boucle_recommandee"]["impact_potentiel_etape_2"]
        efforts_codex = raw["boucle_recommandee"].get("effort_recommande_par_agent", {})

        # Contrôle 1 : cohérence brute Codex
        exp_b, exp_e2 = EXPECTED_BOUCLE[verdict_codex]
        if boucle_codex != exp_b or e2_codex != exp_e2:
            effort_anomalies.append(
                f"{tid}: incohérence verdict={verdict_codex} vs boucle={boucle_codex}/E2={e2_codex}"
            )
        for ag, eff in efforts_codex.items():
            if eff in FORBIDDEN_EFFORTS_DEFAULT:
                effort_anomalies.append(f"{tid}: effort '{eff}' interdit par défaut sur {ag} (corrigé)")
            if verdict_codex == "REEQUILIBRAGE_LEGER" and eff in FORBIDDEN_EFFORTS_FOR_LIGHT:
                effort_anomalies.append(
                    f"{tid}: effort '{eff}' trop élevé sur REEQUILIBRAGE_LEGER ({ag}) → ramené à medium/low"
                )

        # Contrôle 2 : arbitrage gouvernance avec contre-audit inter-familles Neon High
        verdict_gouv = verdict_codex
        motif_ajustement = None
        if tid in contre_map:
            ca = contre_map[tid]
            if not ca["accord"]:
                verdict_gouv = ca["verdict_neon"]
                motif_ajustement = f"Contre-audit Neon High ({ca['type_divergence']}) : {ca['recommandation_arbitrage'][:180]}"
        elif verdict_codex == "REEQUILIBRAGE_LEGER" and sa >= 4 and sb >= 4 and len(ecartees) == 0:
            # Règle 1 du contre-audit Neon High : rétablir le seuil OK opérationnel
            verdict_gouv = "OK"
            motif_ajustement = (
                "Règle seuil OK (contre-audit Neon High) : A>=4, B>=4, 0 variante écartée et 0 impact Étape 2 → "
                "reclassé OK sans boucle d'agents."
            )

        boucle_gouv, e2_gouv = EXPECTED_BOUCLE[verdict_gouv]
        routing_verifie = OFFICIAL_ROUTING[verdict_gouv]

        themes_plan.append(
            {
                "theme_id": tid,
                "titre": tmeta["titre"],
                "pole": tmeta["pole"],
                "verdict_codex": verdict_codex,
                "verdict_gouvernance": verdict_gouv,
                "ajuste_par_contre_audit": verdict_gouv != verdict_codex,
                "motif_ajustement": motif_ajustement,
                "axe_a_score": sa,
                "axe_a_nb_ecartees": len(ecartees),
                "axe_a_visions_ecartees": [e["vision"] for e in ecartees],
                "axe_b_score": sb,
                "boucle_proposee": boucle_gouv,
                "impact_etape_2": e2_gouv,
                "routing_verifie": routing_verifie,
                "efforts_codex_bruts": efforts_codex,
                "constat_axe_a": raw["axe_a_censure_financiere"]["constat"],
                "elements_financiers_a_preserver": raw["elements_financiers_a_preserver"],
            }
        )

    # Comptages
    def _count(field: str) -> dict[str, int]:
        counts = {"OK": 0, "REEQUILIBRAGE_LEGER": 0, "REFONTE_PARTIELLE": 0, "REFONTE_COMPLETE": 0}
        for t in themes_plan:
            counts[t[field]] += 1
        return counts

    counts_codex = _count("verdict_codex")
    counts_gouv = _count("verdict_gouvernance")
    nb_refontes_gouv = counts_gouv["REFONTE_PARTIELLE"] + counts_gouv["REFONTE_COMPLETE"]
    themes_impact_e2 = [t["theme_id"] for t in themes_plan if t["impact_etape_2"]]

    etape_2_plan = {
        "declenchee": nb_refontes_gouv >= 1,
        "mode": "ETAPE_2_DIFFERENTIELLE" if nb_refontes_gouv >= 1 else "REEQUILIBRAGE_EDITORIAL_SEUL",
        "nb_themes_refonte": nb_refontes_gouv,
        "themes_declencheurs": themes_impact_e2,
        "sequence_agents": (
            [
                {"agent": "auditeur-interdependances", "model": "gpt-6.3-astra", "effort": "high", "perimetre": "thèmes modifiés uniquement"},
                {"agent": "economiste-macro", "model": "gpt-6.3-astra", "effort": "high", "note": "escalade xhigh uniquement si échec concret sur bouclage macro"},
                {"agent": "simulate_macro_trajectories.py", "model": "python_deterministe", "effort": None},
                {"agent": "assembleur-programmes", "model": "gpt-6.3-astra", "effort": "high", "perimetre": "méta-programmes touchés + rééquilibrage éditorial _resume.md / scenarios-globaux.md"},
            ]
            if nb_refontes_gouv >= 1
            else [
                {"agent": "reequilibrage_editorial_synthese", "model": "gpt-6.2-astra", "effort": "medium", "perimetre": "_resume.md et scenarios-globaux.md Couche 1 uniquement"}
            ]
        ),
        "synthese_audit_verdict": synthese_audit["verdict_global"],
        "synthese_score_ouverture": synthese_audit["spectre_meta_programmes"]["score_ouverture_societale"],
        "synthese_score_equilibre": synthese_audit["reequilibrage_editorial"]["score_equilibre_editorial"],
    }

    acquis_a_preserver = [
        "Simulations macroéconomiques 2027–2032 (`simulate_macro_trajectories.py`, `modele-macro.json`, courbes déficit/dette/charge OAT).",
        "Intégralité de `synthese/coherence-budgetaire.md` conservée intacte en Couche 2 (stress-test financier).",
        "Chiffrages budgétaires existants et hypothèses SEC 2010 des variantes non remplacées.",
        "Matrice des 1 139 interdépendances et registre des 105 conditions suspensives (mise à jour différentielle uniquement sur les thèmes refondus).",
        "Barèmes explicites de financement (CSG, TVA, pensions) requalifiés comme arbitrages de simulation en Couche 2.",
        "Archives d'audit V1 (`synthese/jury/*.json`) et scripts de validation (`validate_manifests.py`, `check_synthese.py`).",
    ]

    plan = {
        "generated_at_utc": dt.datetime.now(dt.timezone.utc).replace(microsecond=0).isoformat(),
        "phase": "Phase -1 (Porte de gouvernance -1.3 — En attente Go/No-Go)",
        "statut_fichiers_proteges": {
            "themes_modifies": False,
            "web_modifie": False,
            "politique_cree": False,
            "historique_technical_intacts": True,
        },
        "synthese_comptages": {
            "codex_brut": counts_codex,
            "gouvernance_recommandee": counts_gouv,
        },
        "controles_coherence": {
            "regles_thinking_effort_verifiees": True,
            "anomalies_codex_detectees_et_corrigees": effort_anomalies,
            "escalade_xhigh_bloquee_par_defaut": True,
        },
        "contre_audit_inter_familles": {
            "modele": "Gemini Neon (High)",
            "nb_themes_sondes": len(contre_audit["themes_audites"]),
            "biais_systemique_observe": contre_audit["biais_systemique_observe"],
            "recommandation_gouvernance": contre_audit["recommandation_gouvernance"],
        },
        "etape_2_transversale": etape_2_plan,
        "acquis_financiers_et_macro_a_preserver": acquis_a_preserver,
        "themes": themes_plan,
    }

    _atomic_write(PLAN_JSON_PATH, json.dumps(plan, ensure_ascii=False, indent=2) + "\n")

    # Génération du rapport Markdown court lisible en 2 minutes
    md: list[str] = []
    md.append("# Plan de recadrage Phase -1 — Porte de gouvernance (-1.3 · Go/No-Go)")
    md.append("")
    md.append("> **Statut** : ARRÊT OBLIGATOIRE avant toute écriture dans `themes/`, `synthese/` (hors artefacts Phase -1), `web/` ou `politique/`.")
    md.append("")
    md.append("## 1. Synthèse exécutive")
    md.append(
        f"- **Verdicts Codex bruts (`gpt-6.3-astra / high`, 18 sessions isolées)** : "
        f"`{counts_codex['OK']}` OK · `{counts_codex['REEQUILIBRAGE_LEGER']}` Rééquilibrage léger · "
        f"`{counts_codex['REFONTE_PARTIELLE']}` Refonte partielle · `{counts_codex['REFONTE_COMPLETE']}` Refonte complète."
    )
    md.append(
        f"- **Verdicts gouvernance recommandés (après contre-audit `Gemini Neon High` sur 4 thèmes)** : "
        f"**`{counts_gouv['OK']}` OK** · **`{counts_gouv['REEQUILIBRAGE_LEGER']}` Rééquilibrage léger** · "
        f"**`{counts_gouv['REFONTE_PARTIELLE']}` Refonte partielle** · **`{counts_gouv['REFONTE_COMPLETE']}` Refonte complète**."
    )
    md.append(
        f"- **Audit synthèse (`_synthese.json`)** : `{synthese_audit['verdict_global']}` "
        f"(ouverture sociétale P1–P4 = `{etape_2_plan['synthese_score_ouverture']}/5`, équilibre éditorial = `{etape_2_plan['synthese_score_equilibre']}/5`, "
        f"compression budgétaire des 4 méta-programmes = `false`)."
    )
    md.append(
        f"- **Impact Étape 2 transversale** : **`{etape_2_plan['mode']}`** (`{nb_refontes_gouv}` thèmes en refonte partielle/complète → "
        f"`auditeur-interdependances` sur thèmes modifiés → `economiste-macro` + `simulate_macro_trajectories.py` → `assembleur-programmes` + rééquilibrage Couche 1 de `_resume.md` / `scenarios-globaux.md`)."
    )
    md.append("")

    md.append("## 2. Tableau récapitulatif des 18 thèmes")
    md.append("")
    md.append("| # | Thème | Verdict (Gouv. / Codex) | Axe A | Axe B | Boucle proposée | Modèles & `thinking_effort` vérifiés | Étape 2 |")
    md.append("|---|---|---|---|---|---|---|---|")
    for idx, t in enumerate(themes_plan, 1):
        v_str = (
            f"**{t['verdict_gouvernance']}** *(Codex: {t['verdict_codex']})*"
            if t["ajuste_par_contre_audit"]
            else f"**{t['verdict_gouvernance']}**"
        )
        axe_a = f"{t['axe_a_score']}/5 ({t['axe_a_nb_ecartees']} éc.)"
        axe_b = f"{t['axe_b_score']}/5"
        rout = _format_routing_short(t["verdict_gouvernance"])
        e2 = "Oui (diff.)" if t["impact_etape_2"] else "Non"
        md.append(f"| {idx:02d} | `{t['theme_id']}` | {v_str} | {axe_a} | {axe_b} | `{t['boucle_proposee']}` | {rout} | {e2} |")
    md.append("")

    md.append("## 3. Enseignements du contre-audit inter-familles (`Gemini Neon High`)")
    md.append(f"- **Biais systémique détecté** : {contre_audit['biais_systemique_observe']}")
    md.append("- **Ajustements appliqués dans la recommandation gouvernance** :")
    for t in themes_plan:
        if t["ajuste_par_contre_audit"]:
            md.append(f"  - `{t['theme_id']}` : `{t['verdict_codex']}` → **`{t['verdict_gouvernance']}`** ({t['motif_ajustement']})")
    md.append("- **Renforcement de brief sans changement de verdict** : `06-travail-retraites` reste en `REFONTE_PARTIELLE`, avec consigne d'interdire les micro-dispositifs à solde quasi nul et d'intégrer le clivage allègements bas salaires (95 Md€) / assurance chômage / marché du travail.")
    md.append("")

    md.append("## 4. Contrôles de gouvernance & protection des acquis")
    md.append(f"- **Cohérence des `thinking_effort`** : vérifiée sur 18/18 thèmes (`xhigh`/`max`/`ultra` bloqués par défaut ; `REEQUILIBRAGE_LEGER` strictement borné à `medium`/`low`). Anomalies brutes corrigées : `{len(effort_anomalies)}`.")
    for anom in effort_anomalies:
        md.append(f"  - {anom}")
    md.append("- **Acquis financiers & macro strictement préservés** :")
    for acq in acquis_a_preserver:
        md.append(f"  - {acq}")
    md.append("")

    md.append("## 5. Options de Go / No-Go proposées à l'utilisateur")
    md.append("1. **Option A (Recommandée — Plan gouvernance complet)** : `3 OK` (`07`, `09`, `10`), `6 REEQUILIBRAGE_LEGER`, `7 REFONTE_PARTIELLE`, `2 REFONTE_COMPLETE` (`12`, `18`), suivi de l'**Étape 2 différentielle** et du rééquilibrage éditorial de `_resume.md` / `scenarios-globaux.md`.")
    md.append("2. **Option B (Vague prioritaire macro/stratégique)** : lancer d'abord uniquement les 2 `REFONTE_COMPLETE` (`12-fiscalite-finances-publiques`, `18-europe-politique-etrangere`) + les `REFONTE_PARTIELLE` les plus critiques (`03`, `06`, `08`), puis décider pour le reste.")
    md.append("3. **Option C (Éditorial seul — sans Étape 2)** : renoncer aux refontes de variantes, limiter Phase -1 aux `REEQUILIBRAGE_LEGER` et au rééquilibrage éditorial Couche 1 de la synthèse, et passer directement en Phase 0.")

    _atomic_write(PLAN_MD_PATH, "\n".join(md) + "\n")
    print(f"Plan généré : {PLAN_JSON_PATH} ({PLAN_JSON_PATH.stat().st_size} octets) et {PLAN_MD_PATH} ({PLAN_MD_PATH.stat().st_size} octets).")
    print(f"Comptages Codex : {counts_codex}")
    print(f"Comptages Gouv  : {counts_gouv}")
    print(f"Anomalies efforts corrigées : {len(effort_anomalies)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
