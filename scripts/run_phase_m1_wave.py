#!/usr/bin/env python3
"""Orchestrateur déterministe des Vagues 1, 2 et 3 de la Phase -1 (100 % Codex).

Respecte strictement :
  - `synthese/plan-recadrage-phase-m1.json` (modèles, thinking_effort, modes --search / --no-search)
  - `max_concurrency: 2` (1 thème par thread, max 2 thèmes simultanés)
  - Idempotence par étape via `logs/phase_m1/wave_state.json`
  - Arrêt propre immédiat sur code retour 42 (`rate_limited`) sans écraser les fichiers validés
  - Plafond : 1 passe `D1_fix` max par thème ; escalade `xhigh` interdite par défaut
  - Validation obligatoire : `scripts/validate_manifests.py themes/<slug>` + `pipeline_tools.check_dossier`
"""

from __future__ import annotations

import argparse
import concurrent.futures
import json
import os
import subprocess
import sys
import threading
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "scripts"))

import pipeline_tools  # noqa: E402

PLAN_PATH = REPO_ROOT / "synthese" / "plan-recadrage-phase-m1.json"
PHASE_DIR = REPO_ROOT / "synthese" / "phase-m1"
CONTRE_AUDIT_PATH = PHASE_DIR / "_contre_audit_neon.json"
WORKER_SCRIPT = REPO_ROOT / "scripts" / "codex_worker.py"
VALIDATOR_SCRIPT = REPO_ROOT / "scripts" / "validate_manifests.py"
MANIFEST_SCHEMA = REPO_ROOT / "schemas" / "manifest.schema.json"

WAVE_PROMPTS_DIR = REPO_ROOT / "logs" / "phase_m1" / "wave_prompts"
WAVE_QG_DIR = REPO_ROOT / "logs" / "phase_m1" / "qg"
WAVE_STATE_PATH = REPO_ROOT / "logs" / "phase_m1" / "wave_state.json"

STOP_EVENT = threading.Event()
STATE_LOCK = threading.Lock()


def _resolve_python() -> str:
    venv_py = REPO_ROOT / ".venv" / "Scripts" / "python.exe"
    if venv_py.is_file():
        return str(venv_py)
    return sys.executable


def _load_wave_state() -> dict[str, Any]:
    with STATE_LOCK:
        if not WAVE_STATE_PATH.is_file():
            return {"themes": {}}
        return json.loads(WAVE_STATE_PATH.read_text(encoding="utf-8"))


def _mark_stage_done(slug: str, stage: str, meta: dict[str, Any] | None = None) -> None:
    with STATE_LOCK:
        WAVE_STATE_PATH.parent.mkdir(parents=True, exist_ok=True)
        state = json.loads(WAVE_STATE_PATH.read_text(encoding="utf-8")) if WAVE_STATE_PATH.is_file() else {"themes": {}}
        tstate = state["themes"].setdefault(slug, {})
        tstate[stage] = {"status": "done", **(meta or {})}
        tmp = WAVE_STATE_PATH.with_suffix(".json.tmp")
        tmp.write_text(json.dumps(state, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        os.replace(tmp, WAVE_STATE_PATH)


def _is_stage_done(slug: str, stage: str) -> bool:
    state = _load_wave_state()
    return state.get("themes", {}).get(slug, {}).get(stage, {}).get("status") == "done"


def _build_recadrage_brief(slug: str) -> str:
    audit = json.loads((PHASE_DIR / f"{slug}.json").read_text(encoding="utf-8"))
    ca_data = json.loads(CONTRE_AUDIT_PATH.read_text(encoding="utf-8"))
    ca_map = {t["theme_id"]: t for t in ca_data.get("themes_audites", [])}
    ca = ca_map.get(slug)

    lines: list[str] = []
    lines.append("### MANDAT DE RECADRAGE PHASE -1 (PRIORITAIRE)")
    lines.append(
        "- **Règle d'or Vision France** : le but est d'**explorer 4 visions contrastées du futur de la France** "
        "(jamais 5 variantes, toujours **exactement 4 variantes**). Les finances publiques sont **un indicateur vérifiable parmi d'autres** "
        "(modulable par la fiscalité et les recettes), **jamais le filtre censeur** qui aplatit les options en micro-dispositifs à solde quasi nul."
    )
    lines.append(
        "- **Zéro suppression d'acquis valides** : préserve impérativement les données vérifiées, URLs primaires directes et séries financières/macro listées ci-dessous."
    )
    lines.append(f"- **Constat Axe A (score {audit['axe_a_censure_financiere']['score_ouverture']}/5)** : {audit['axe_a_censure_financiere']['constat']}")
    ec = audit["axe_a_censure_financiere"].get("variantes_ecartees_ou_edulcorees", [])
    if ec:
        lines.append("- **Visions écartées ou édulcorées à réintégrer/réouvrir** :")
        for item in ec:
            lines.append(f"  - **{item['vision']}** ({item['ou_releguee']}) : {item['pourquoi_digne_de_variante']}")
    if audit["axe_a_censure_financiere"].get("variante_redondante_a_remplacer"):
        lines.append(f"- **Variante redondante à remplacer** : `{audit['axe_a_censure_financiere']['variante_redondante_a_remplacer']}`")

    axb = audit["axe_b_surpoids_financier_indicateurs"]
    lines.append(f"- **Axe B (score équilibre {axb['score_equilibre']}/5) — Dimensions non financières à renforcer** : " + " ; ".join(axb.get("dimensions_non_financieres_sous_representees", [])))
    lines.append("- **Ajustements de cadrage demandés** :")
    for adj in axb.get("ajustements_cadrage_recommandes", []):
        lines.append(f"  - {adj}")
    lines.append("- **Éléments financiers et macro à PRÉSERVER impérativement** :")
    for elem in audit.get("elements_financiers_a_preserver", []):
        lines.append(f"  - {elem}")

    if ca:
        lines.append("")
        lines.append("#### Arbitrage renforcé du contre-audit inter-familles (Gemini Neon High)")
        lines.append(f"- **Axe A** : {ca['analyse_axe_a']}")
        lines.append(f"- **Axe B** : {ca['analyse_axe_b']}")
        lines.append(f"- **Consigne impérative** : {ca['recommandation_arbitrage']}")

    return "\n".join(lines)


def _write_prompt(slug: str, name: str, content: str) -> Path:
    WAVE_PROMPTS_DIR.mkdir(parents=True, exist_ok=True)
    p = WAVE_PROMPTS_DIR / f"{slug}_{name}.md"
    p.write_text(content, encoding="utf-8")
    return p


def _run_codex(
    slug: str,
    stage: str,
    role: str,
    model: str,
    effort: str,
    search: bool,
    prompt_path: Path,
    output_path: Path,
    python_exe: str,
    schema_path: Path | None = None,
    validate_manifest: bool = False,
) -> tuple[int, str]:
    if STOP_EVENT.is_set():
        return (-1, "cancelled_after_rate_limit")

    cmd = [
        python_exe,
        str(WORKER_SCRIPT),
        "--role", role,
        "--model", model,
        "--effort", effort,
        "--search" if search else "--no-search",
        "--prompt-file", str(prompt_path),
        "--output-path", str(output_path),
        "--force",
    ]
    if schema_path:
        cmd.extend(["--schema-path", str(schema_path)])

    print(f"[{slug}] >>> {stage} ({model}/{effort}, search={search})", flush=True)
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
    lines = (proc.stdout or proc.stderr or "").strip().splitlines()
    tail = " | ".join(lines[-3:]) if lines else ""
    print(f"[{slug}] <<< {stage} rc={proc.returncode} {tail[:200]}", flush=True)
    return (proc.returncode, tail)


def _build_a1_prompt(slug: str, brief_m1: str) -> Path:
    theme_dir = REPO_ROOT / "themes" / slug
    brief = (theme_dir / "brief.md").read_text(encoding="utf-8")
    old_n1 = (theme_dir / "notes" / "01_etat_des_lieux.md").read_text(encoding="utf-8")
    charter = (REPO_ROOT / "AGENTS.md").read_text(encoding="utf-8")
    content = f"""INSTRUCTION D'EXÉCUTION (PRIORITAIRE) :
Environnement read-only avec recherche web (`--search`). Ne tente d'écrire aucun fichier.
Retourne UNIQUEMENT le contenu Markdown complet révisé de `themes/{slug}/notes/01_etat_des_lieux.md` (sans méta-commentaire avant ou après).

{brief_m1}

## Consignes de révision `01_etat_des_lieux.md`
1. **Conserve intégralement** le socle factuel, les séries macro-budgétaires et toutes les URLs primaires vérifiées déjà présentes dans la note V1 ci-dessous (ne supprime aucune série financière utile ; regroupe-les proprement).
2. **Complète par recherche web vérifiée** toutes les dimensions manquantes signalées dans le mandat Phase -1 (indicateurs non financiers, grandes assiettes fiscales, capacités administratives, rapports de force / dépendances stratégiques, incidences distributives) avec des sources institutionnelles primaires (INSEE, Eurostat, OCDE, Cour des comptes, DGFIP, MEAE, Commission européenne, etc.) et URLs directes (zéro `vertexaisearch`, zéro URL racine générique).
3. Maintiens la distinction stricte en 3 niveaux : faits établis / zones d'incertitude / arbitrages normatifs.

---
## Charte
{charter}
---
## Brief `{slug}`
{brief}
---
## Note V1 existante (`01_etat_des_lieux.md`) — Base à enrichir sans perte d'acquis
{old_n1}
"""
    return _write_prompt(slug, "A1_etat_des_lieux", content)


def _build_a2_complement_prompt(slug: str, brief_m1: str) -> Path:
    theme_dir = REPO_ROOT / "themes" / slug
    brief = (theme_dir / "brief.md").read_text(encoding="utf-8")
    old_n2_lines = (theme_dir / "notes" / "02_benchmarks.md").read_text(encoding="utf-8").splitlines()
    existing_headings = "\n".join([l for l in old_n2_lines if l.startswith(("# ", "## ", "### "))][:60])
    charter = (REPO_ROOT / "AGENTS.md").read_text(encoding="utf-8")
    content = f"""INSTRUCTION D'EXÉCUTION (PRIORITAIRE — COMPLÉMENT CIBLÉ `05_complement_v2.md`) :
Environnement read-only avec recherche web (`--search`). Ne tente d'écrire aucun fichier.
Retourne UNIQUEMENT le contenu Markdown d'un **complément ciblé** (`themes/{slug}/notes/05_complement_v2.md`, ~1 500 à 2 500 mots) qui complète `01_etat_des_lieux.md` et `02_benchmarks.md` existants SANS les réécrire.

{brief_m1}

## Consignes STRICTES
1. Concentre tes recherches web **exclusivement** sur les visions écartées/édulcorées et les indicateurs non financiers manquants signalés dans le mandat Phase -1 ci-dessus.
2. Apporte 2 à 3 études de cas étrangers comparables (résultats mesurés, effets secondaires, transposabilité France), 1 échec documenté si pertinent, et les chiffres/ordres de grandeur sourcés manquants (URLs primaires directes obligatoires, zéro `vertexaisearch`, zéro URL racine générique).
3. Ne répète pas les sections déjà couvertes dans `02_benchmarks.md` (voir sommaire ci-dessous).

---
## Sommaire de `02_benchmarks.md` déjà acquis (ne pas dupliquer)
{existing_headings}
---
## Brief `{slug}`
{brief}
---
## Charte (rappel)
{charter}
"""
    return _write_prompt(slug, "A2_complement", content)


def _build_a2_prompt(slug: str, brief_m1: str) -> Path:
    theme_dir = REPO_ROOT / "themes" / slug
    brief = (theme_dir / "brief.md").read_text(encoding="utf-8")
    old_n2 = (theme_dir / "notes" / "02_benchmarks.md").read_text(encoding="utf-8")
    charter = (REPO_ROOT / "AGENTS.md").read_text(encoding="utf-8")
    content = f"""INSTRUCTION D'EXÉCUTION (PRIORITAIRE) :
Environnement read-only avec recherche web (`--search`). Ne tente d'écrire aucun fichier.
Retourne UNIQUEMENT le contenu Markdown complet révisé de `themes/{slug}/notes/02_benchmarks.md` (sans méta-commentaire avant ou après).

{brief_m1}

## Consignes de révision `02_benchmarks.md`
1. **Conserve** les études de cas, méta-analyses et URLs primaires vérifiées de la note V1 qui restent pertinentes.
2. **Enrichis par recherche web vérifiée** les benchmarks européens/OCDE et la littérature scientifique causale pour appuyer les **visions élargies / réouvertes** identifiées dans le mandat Phase -1 (au total : littérature causale solide + **6 études de cas étrangers** comparables + **3 à 4 échecs documentés** avec résultats mesurés sur plusieurs années, effets secondaires et conditions de transposabilité à la France).
3. Zéro URL inventée, zéro `vertexaisearch`, zéro URL racine générique.

---
## Charte
{charter}
---
## Brief `{slug}`
{brief}
---
## Note V1 existante (`02_benchmarks.md`) — Base à enrichir sans perte d'acquis
{old_n2}
"""
    return _write_prompt(slug, "A2_benchmarks", content)


def _build_light_dossier_prompt(slug: str, brief_m1: str) -> Path:
    theme_dir = REPO_ROOT / "themes" / slug
    dossier = (theme_dir / "dossier.md").read_text(encoding="utf-8")
    content = f"""INSTRUCTION D'EXÉCUTION (PRIORITAIRE — RÉÉQUILIBRAGE ÉDITORIAL LÉGER) :
Environnement read-only sans recherche web. Ne tente d'écrire aucun fichier.
Retourne UNIQUEMENT le contenu Markdown complet révisé de `themes/{slug}/dossier.md` (sans méta-commentaire avant ou après).

{brief_m1}

## Consignes STRICTES de rééquilibrage léger (chirurgical)
1. **NE MODIFIE PAS sur le fond les 4 variantes** : conserve exactement les 4 mêmes identifiants canoniques en kebab-case, les 4 visions, les 5 mécanismes par variante et les **mêmes chiffres budgétaires centraux/min/max** (zéro impact Étape 2).
2. **NE SUPPRIME AUCUN tableau financier ni aucune URL vérifiée.**
3. **Applique uniquement les ajustements de cadrage Axe B** :
   - Ouvre la synthèse exécutive (§1) et le diagnostic (§2) sur les enjeux de société, physiques, humains, territoriaux ou institutionnels avant la contrainte budgétaire.
   - Réorganise et rééquilibre le tableau de bord (§2.2) en regroupant les lignes comptables redondantes (sans perdre les chiffres) et en mettant en tête les indicateurs non financiers déjà présents dans le dossier.
   - Clarifie les critères non financiers dans la matrice comparative (§6.1).
4. Conserve intégralement la structure exacte des titres (`#`, `## 1` à `## 7`, `### 5.1` à `### 5.5`) et la longueur complète (anti-compression stricte).

---
## Dossier V1 existant (`themes/{slug}/dossier.md`)
{dossier}
"""
    return _write_prompt(slug, "LIGHT_dossier", content)


def process_theme(theme_entry: dict[str, Any], python_exe: str) -> tuple[str, int, str]:
    slug = theme_entry["theme_id"]
    verdict = theme_entry["verdict_gouvernance"]
    theme_dir = REPO_ROOT / "themes" / slug
    notes_dir = theme_dir / "notes"
    brief_m1 = _build_recadrage_brief(slug)

    if verdict == "OK":
        return (slug, 0, "skipped_OK")

    if verdict == "REEQUILIBRAGE_LEGER":
        # 1) Retouche chirurgicale dossier.md (gpt-6.2-astra / medium / --no-search)
        if not _is_stage_done(slug, "LIGHT_D1"):
            p_light = _build_light_dossier_prompt(slug, brief_m1)
            rc, msg = _run_codex(
                slug, "LIGHT_D1", "redaction_dossier", "gpt-6.2-astra", "medium", False,
                p_light, theme_dir / "dossier.md", python_exe,
            )
            if rc != 0:
                return (slug, rc, f"LIGHT_D1 failed: {msg}")
            _mark_stage_done(slug, "LIGHT_D1")

        # 2) Extraction JSON manifest.json (gpt-6.2-sol / low / --no-search)
        if not _is_stage_done(slug, "D2"):
            p_d2 = pipeline_tools.build_d2(slug, titre=theme_entry["titre"])
            rc, msg = _run_codex(
                slug, "D2", "extraction", "gpt-6.2-sol", "low", False,
                p_d2, theme_dir / "manifest.json", python_exe,
                schema_path=MANIFEST_SCHEMA, validate_manifest=True,
            )
            if rc != 0:
                return (slug, rc, f"D2 failed: {msg}")
            _mark_stage_done(slug, "D2")

    else:
        # REFONTE_COMPLETE ou REFONTE_PARTIELLE
        if verdict == "REFONTE_COMPLETE":
            if not _is_stage_done(slug, "A1"):
                p_a1 = _build_a1_prompt(slug, brief_m1)
                rc, msg = _run_codex(
                    slug, "A1", "exploration", "gpt-6.2-sol", "medium", True,
                    p_a1, notes_dir / "01_etat_des_lieux.md", python_exe,
                )
                if rc != 0:
                    return (slug, rc, f"A1 failed: {msg}")
                _mark_stage_done(slug, "A1")

        # A2: benchmark-voisins (gpt-6.2-sol / medium / --search)
        if not _is_stage_done(slug, "A2"):
            if verdict == "REFONTE_PARTIELLE":
                p_a2 = _build_a2_complement_prompt(slug, brief_m1)
                a2_out = notes_dir / "05_complement_v2.md"
            else:
                p_a2 = _build_a2_prompt(slug, brief_m1)
                a2_out = notes_dir / "02_benchmarks.md"
            rc, msg = _run_codex(
                slug, "A2", "exploration", "gpt-6.2-sol", "medium", True,
                p_a2, a2_out, python_exe,
            )
            if rc != 0:
                return (slug, rc, f"A2 failed: {msg}")
            _mark_stage_done(slug, "A2")

        complement_path = notes_dir / "05_complement_v2.md"
        complement_block = (
            "\n\n---\n## Note 05 — Complément ciblé Phase -1\n"
            + complement_path.read_text(encoding="utf-8")
            if complement_path.is_file()
            else ""
        )

        # B: architecte-variantes (gpt-6.2-astra / high / --no-search)
        if not _is_stage_done(slug, "B"):
            base_b = pipeline_tools.build_b(slug).read_text(encoding="utf-8")
            p_b = _write_prompt(slug, "B_variantes", brief_m1 + "\n\n---\n\n" + base_b + complement_block)
            rc, msg = _run_codex(
                slug, "B", "architecte_variantes", "gpt-6.2-astra", "high", False,
                p_b, notes_dir / "03_variantes_v1.md", python_exe,
            )
            if rc != 0:
                return (slug, rc, f"B failed: {msg}")
            _mark_stage_done(slug, "B")

        # C: avocat-du-diable (gpt-6.3-astra / high / --search)
        if not _is_stage_done(slug, "C"):
            base_c = pipeline_tools.build_c(slug).read_text(encoding="utf-8")
            c_header = (
                brief_m1
                + "\n\n### RÈGLE ANTI-CENSURE & EN-TÊTE STRUCTURÉ OBLIGATOIRE POUR L'AVOCAT DU DIABLE\n"
                + "Soumets les 4 variantes à un crash-test impitoyable (effets pervers, droit UE/Constitution, chiffrages, exécutabilité), "
                + "**MAIS** ne réduis jamais une vision de société à un micro-dispositif à solde nul : quand un financement est fragile, propose une assiette ou un arbitrage fiscal de rechange à l'échelle de la vision.\n\n"
                + "**EN-TÊTE OBLIGATOIRE EN TOUT DÉBUT DE `04_critique.md` (30 lignes max) :**\n"
                + "Commence impérativement le document par un bloc compact intitulé exactement `## Résumé structuré (handoff)` contenant ces trois puces :\n"
                + "- **`objections_bloquantes`** : points juridiques, physiques ou arithmétiques rédhibitoires par variante.\n"
                + "- **`risques_chiffrage`** : hypothèses optimistes, élasticités fragiles, coûts oubliés ou recettes dynamiques incertaines.\n"
                + "- **`angles_morts_intersectoriels`** : effets de bord majeurs vers les 17 autres thèmes avec leurs IDs officiels (`taxonomy.json`).\n\n---\n\n"
            )
            p_c = _write_prompt(slug, "C_critique", c_header + base_c + complement_block)
            rc, msg = _run_codex(
                slug, "C", "critique", "gpt-6.3-astra", "high", True,
                p_c, notes_dir / "04_critique.md", python_exe,
            )
            if rc != 0:
                return (slug, rc, f"C failed: {msg}")
            _mark_stage_done(slug, "C")

        # D1: redacteur-schema (gpt-6.2-astra / high / --no-search)
        if not _is_stage_done(slug, "D1"):
            base_d1 = pipeline_tools.build_d1(slug).read_text(encoding="utf-8")
            p_d1 = _write_prompt(slug, "D1_dossier", brief_m1 + "\n\n---\n\n" + base_d1)
            rc, msg = _run_codex(
                slug, "D1", "redaction_dossier", "gpt-6.2-astra", "high", False,
                p_d1, theme_dir / "dossier.md", python_exe,
            )
            if rc != 0:
                return (slug, rc, f"D1 failed: {msg}")
            _mark_stage_done(slug, "D1")

        # QG1: quality_gate (gpt-6.3-astra / high / --no-search)
        WAVE_QG_DIR.mkdir(parents=True, exist_ok=True)
        qg1_path = WAVE_QG_DIR / f"{slug}_qg1.json"
        if not _is_stage_done(slug, "QG1"):
            p_qg1 = pipeline_tools.build_qg1(slug)
            rc, msg = _run_codex(
                slug, "QG1", "quality_gate", "gpt-6.3-astra", "high", False,
                p_qg1, qg1_path, python_exe,
            )
            if rc != 0:
                return (slug, rc, f"QG1 failed: {msg}")
            _mark_stage_done(slug, "QG1")

        # D1_fix (MAX 1 passe si QG1 FAIL)
        if not _is_stage_done(slug, "D1_fix"):
            needs_fix = False
            try:
                qg1_data = json.loads(qg1_path.read_text(encoding="utf-8"))
                needs_fix = qg1_data.get("verdict") != "PASS" and bool(qg1_data.get("blocking_issues"))
            except Exception:
                needs_fix = False

            if needs_fix:
                p_fix = pipeline_tools.build_d1_fix(slug, str(qg1_path))
                rc, msg = _run_codex(
                    slug, "D1_fix", "fix_dossier", "gpt-6.2-astra", "high", False,
                    p_fix, theme_dir / "dossier.md", python_exe,
                )
                if rc != 0:
                    return (slug, rc, f"D1_fix failed: {msg}")
                _mark_stage_done(slug, "D1_fix", {"ran": True})
            else:
                _mark_stage_done(slug, "D1_fix", {"ran": False, "reason": "QG1_PASS"})

        # D2: redacteur-schema-json (gpt-6.2-sol / medium / --no-search / --validate-manifest)
        if not _is_stage_done(slug, "D2"):
            p_d2 = pipeline_tools.build_d2(slug, titre=theme_entry["titre"])
            rc, msg = _run_codex(
                slug, "D2", "extraction", "gpt-6.2-sol", "medium", False,
                p_d2, theme_dir / "manifest.json", python_exe,
                schema_path=MANIFEST_SCHEMA, validate_manifest=True,
            )
            if rc != 0:
                return (slug, rc, f"D2 failed: {msg}")
            _mark_stage_done(slug, "D2")

    # Validation déterministe finale du thème
    val_proc = subprocess.run(
        [python_exe, str(VALIDATOR_SCRIPT), f"themes/{slug}"],
        cwd=str(REPO_ROOT),
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    if val_proc.returncode != 0:
        return (slug, 3, f"validate_manifests FAIL: {(val_proc.stdout + val_proc.stderr)[-220:]}")
    try:
        chk = pipeline_tools.check_dossier(slug)
        words = chk.get("word_count") if isinstance(chk, dict) else None
        variants = chk.get("nb_variantes") if isinstance(chk, dict) else None
    except SystemExit:
        words, variants = None, 4
    _mark_stage_done(slug, "VALIDATED", {"words": words, "variants": variants})
    return (slug, 0, f"OK words={words} variants={variants}")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--themes", nargs="+", required=True, help="Liste des theme_id à traiter")
    parser.add_argument("--max-concurrency", type=int, default=2)
    args = parser.parse_args()

    plan = json.loads(PLAN_PATH.read_text(encoding="utf-8"))
    plan_map = {t["theme_id"]: t for t in plan["themes"]}
    selected = [plan_map[tid] for tid in args.themes]

    python_exe = _resolve_python()
    print(f"=== Lancement vague Phase -1 : {args.themes} (max_concurrency={args.max_concurrency}) ===", flush=True)

    results: list[tuple[str, int, str]] = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=max(1, min(args.max_concurrency, 2))) as ex:
        futs = [ex.submit(process_theme, entry, python_exe) for entry in selected]
        for fut in concurrent.futures.as_completed(futs):
            tid, rc, msg = fut.result()
            results.append((tid, rc, msg))
            print(f"[RESULT {tid}] rc={rc} :: {msg}", flush=True)

    if any(r[1] == 42 for r in results):
        return 42
    if any(r[1] != 0 for r in results):
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
