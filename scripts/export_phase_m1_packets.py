#!/usr/bin/env python3
"""Extraction déterministe des paquets compacts et prompts autonomes pour la Phase -1.

Produit :
  - logs/phase_m1/packets/<theme_id>.md  (cible ~3 à 5 Ko, alerte si > 12 Ko)
  - logs/phase_m1/packets/_synthese.md   (cible ~5 à 8 Ko, alerte si > 12 Ko)
  - logs/phase_m1/prompts/<theme_id>.md  (prompts autonomes inline pour codex_worker.py)
  - logs/phase_m1/prompts/_synthese.md   (prompt autonome inline pour l'audit synthèse)

0 token LLM consommé. 100 % déterministe.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent
TAXONOMY_PATH = REPO_ROOT / "themes" / "taxonomy.json"
THEMES_DIR = REPO_ROOT / "themes"
SYNTHESE_DIR = REPO_ROOT / "synthese"
PACKETS_DIR = REPO_ROOT / "logs" / "phase_m1" / "packets"
PROMPTS_DIR = REPO_ROOT / "logs" / "phase_m1" / "prompts"

MAX_PACKET_BYTES = 12 * 1024  # 12 Ko
FINANCIAL_KEYWORDS = re.compile(
    r"(budget|financ|co[uû]t|recette|d[eé]pense|d[eé]ficit|dette|fiscal|imp[oô]t|"
    r"taxe|md€|m€|solde|assiette|sec\s*2010|oat|chiffrage|rendement|garantie|subvention)",
    re.IGNORECASE,
)


def _truncate(text: str, max_chars: int) -> str:
    clean = re.sub(r"\s+", " ", (text or "").strip())
    if len(clean) <= max_chars:
        return clean
    return clean[: max_chars - 1].rstrip() + "…"


def _first_sentence(text: str, max_chars: int = 180) -> str:
    clean = re.sub(r"\s+", " ", (text or "").strip())
    m = re.match(r"^(.+?[.!?])(\s|$)", clean)
    sent = m.group(1) if m else clean
    return _truncate(sent, max_chars)


def _extract_brief_summary(brief_path: Path) -> str:
    if not brief_path.is_file():
        return "_brief.md absent_"
    lines = brief_path.read_text(encoding="utf-8").splitlines()
    kept: list[str] = []
    for line in lines:
        s = line.strip()
        if not s:
            continue
        if s.startswith("#") or any(
            k in s.lower()
            for k in ("périmètre", "perimetre", "enjeu", "question", "objectif", "tension", "thème", "theme")
        ):
            kept.append(s)
        elif len(kept) < 8:
            kept.append(s)
        if sum(len(x) for x in kept) > 360:
            break
    return _truncate(" | ".join(kept), 380)


def _extract_critique_financial_slice(critique_path: Path, max_chars: int = 800) -> str:
    if not critique_path.is_file():
        return "_notes/04_critique.md absent_"
    lines = critique_path.read_text(encoding="utf-8").splitlines()
    headings: list[str] = []
    fin_excerpts: list[str] = []
    for line in lines:
        s = line.strip()
        if not s:
            continue
        if re.match(r"^#{2,3}\s+", s):
            headings.append(re.sub(r"^#{2,3}\s+", "", s))
        elif FINANCIAL_KEYWORDS.search(s) and len(s) > 40:
            if len(fin_excerpts) < 4:
                fin_excerpts.append(_truncate(s, 170))

    parts: list[str] = []
    if headings:
        parts.append("Titres H2/H3 : " + " ; ".join(headings[:10]))
    if fin_excerpts:
        parts.append("Extraits financiers : " + " // ".join(fin_excerpts))
    return _truncate("\n".join(parts), max_chars)


def _fmt_num(val: Any) -> str:
    if val is None:
        return "?"
    if isinstance(val, (int, float)):
        return f"{val:+.3f}".rstrip("0").rstrip(".") if val != 0 else "0"
    return str(val)


def build_theme_packet(theme_meta: dict[str, Any]) -> str:
    theme_id = theme_meta["id"]
    theme_dir = THEMES_DIR / theme_id
    manifest_path = theme_dir / "manifest.json"
    brief_path = theme_dir / "brief.md"
    critique_path = theme_dir / "notes" / "04_critique.md"
    jury_path = SYNTHESE_DIR / "jury" / f"{theme_id}.json"

    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    diag = manifest.get("diagnostic_france", manifest.get("diagnostic", {}))

    out: list[str] = []
    out.append(f"# Paquet d'audit Phase -1 · {theme_id} — {manifest.get('titre', theme_meta['titre'])}")
    out.append(f"- **Pôle** : {theme_meta.get('pole', '')}")
    out.append(f"- **Périmètre taxonomie** : {theme_meta.get('perimetre_synthetique', '')}")
    out.append(f"- **Brief** : {_extract_brief_summary(brief_path)}")
    out.append("")

    # Diagnostic
    out.append("## 1. Diagnostic & indicateurs")
    out.append(f"**Constat synthétique** : {_truncate(diag.get('constat_synthetique', ''), 340)}")
    out.append("")
    out.append("**Chiffres clés** :")
    for cc in diag.get("chiffres_cles", []):
        out.append(
            f"- {_truncate(str(cc.get('indicateur', '?')), 75)} : {_truncate(str(cc.get('valeur', '?')), 85)} ({cc.get('annee', '?')})"
        )
    out.append("")
    out.append("**Idées reçues débunkées** :")
    for ir in diag.get("idees_recues_debunkees", []):
        out.append(
            f"- « {_truncate(ir.get('idee_recue', ''), 110)} » → {_first_sentence(ir.get('realite_empirique', ''), 115)}"
        )
    out.append("")

    # 4 Variantes
    out.append("## 2. Les 4 variantes actuelles")
    for v in manifest.get("variantes", []):
        ib = v.get("impact_budgetaire_annuel_mdeur", {})
        dep = ib.get("depenses_central")
        rec = ib.get("recettes_central")
        solde = ib.get("solde_net_central")
        tdep = ib.get("type_depense", "?")
        mecs = [_truncate(m.get("nom", "?"), 65) for m in v.get("mecanismes_concrets", [])]
        arbs = v.get("arbitrages_et_perdants", [])
        arbs_str = " ; ".join(_truncate(a, 90) for a in arbs[:3])
        out.append(f"### `{v.get('id')}` — {v.get('nom')}")
        out.append(f"- **Axe** : {_truncate(v.get('axe_strategique', ''), 100)}")
        out.append(f"- **Vision** : {_truncate(v.get('vision_directrice', ''), 175)}")
        out.append(f"- **Mécanismes** : {' ; '.join(mecs)}")
        out.append(
            f"- **Budget central (Md€/an)** : dép. `{dep}` | rec. `{rec}` | solde `{_fmt_num(solde)}` | type `{tdep}`"
        )
        out.append(f"- **Arbitrages & perdants** : {arbs_str}")
    out.append("")

    # Critique
    out.append("## 3. Extraits critique (`notes/04_critique.md`)")
    out.append(_extract_critique_financial_slice(critique_path, max_chars=600))
    out.append("")

    # Jury
    out.append("## 4. Verdict jury V1")
    if jury_path.is_file():
        jury = json.loads(jury_path.read_text(encoding="utf-8"))
        axes = jury.get("axes", {})
        notes = [a.get("note") for a in axes.values() if isinstance(a, dict) and isinstance(a.get("note"), (int, float))]
        moy = round(sum(notes) / len(notes), 2) if notes else "?"
        out.append(f"- **Moyenne** : `{moy}/5` | **Verdict** : `{jury.get('verdict', '?')}`")
        for idx, dm in enumerate(jury.get("defauts_majeurs", [])[:3], 1):
            out.append(f"- Défaut {idx} : {_truncate(dm, 130)}")
    else:
        out.append("_Fichier jury absent_")

    return "\n".join(out).strip() + "\n"


def _extract_historique_section5(hist_path: Path) -> str:
    if not hist_path.is_file():
        return "_HISTORIQUE.md absent_"
    text = hist_path.read_text(encoding="utf-8")
    m = re.search(r"(## 5\.[^\n]*\n.*?)(?=\n## 6\.|\Z)", text, re.DOTALL)
    if not m:
        return "_Section 5 introuvable_"
    return _truncate(m.group(1), 2400)


def build_synthese_packet() -> str:
    sg_path = SYNTHESE_DIR / "scenarios-globaux.json"
    resume_path = SYNTHESE_DIR / "_resume.md"
    hist_path = REPO_ROOT / "HISTORIQUE.md"

    sg = json.loads(sg_path.read_text(encoding="utf-8"))
    out: list[str] = []
    out.append("# Paquet d'audit Phase -1 · Synthèse transversale (`synthese/`)")
    out.append("")
    out.append("## 1. Les 4 méta-programmes (`scenarios-globaux.json`)")
    for idx, p in enumerate(sg.get("programmes", []), 1):
        b = p.get("budget", {})
        solde = b.get("solde_net", {}).get("central")
        dep = b.get("depenses", {}).get("central")
        rec = b.get("recettes", {}).get("central")
        choix_list = [f"{c['theme_id'].split('-')[0]}:{c['variante_id']}" for c in p.get("choix", [])]
        out.append(f"### P{idx} · `{p.get('id')}` — {p.get('nom')}")
        out.append(f"- **Vision** : {_truncate(p.get('vision', ''), 320)}")
        out.append(f"- **Talon d'Achille** : {_truncate(p.get('talon_achille', ''), 240)}")
        out.append(f"- **Solde sectoriel central (Md€/an)** : dép. `{dep}` | rec. `{rec}` | solde `{_fmt_num(solde)}`")
        out.append(f"- **18 choix** : {', '.join(choix_list)}")
    out.append("")

    out.append("## 2. Structure et extrait de `synthese/_resume.md`")
    if resume_path.is_file():
        resume_txt = resume_path.read_text(encoding="utf-8")
        headings = [l.strip() for l in resume_txt.splitlines() if l.strip().startswith("#")]
        out.append("**Titres** : " + " | ".join(headings[:15]))
        out.append("**Extrait début** : " + _truncate(resume_txt, 2200))
    else:
        out.append("_synthese/_resume.md absent_")
    out.append("")

    out.append("## 3. Constat de dérive financière (`HISTORIQUE.md` §5)")
    out.append(_extract_historique_section5(hist_path))

    return "\n".join(out).strip() + "\n"


def build_theme_prompt(theme_id: str, packet_md: str) -> str:
    return f"""Tu es un auditeur indépendant de la Phase -1 du projet **Vision France 2027** (mission de recadrage éditorial et de rééquilibrage vision / finances).

## Posture obligatoire
- **Zéro militantisme, zéro consensus mou.** Ne cherche pas un juste milieu confortable.
- **Raisonnement par principes premiers** (incitations, physique/énergie, démographie, droit, capacités administratives, choix de société).
- **Règle d'or Phase -1** : le but de Vision France n'est PAS de faire des plans de finances, mais d'**explorer des visions contrastées du futur de la France** et la façon dont elles s'articulent ou s'excluent. Les finances publiques sont **un indicateur précieux parmi d'autres** (arithmétiquement vérifiable et modulable par la fiscalité/les recettes), **jamais le filtre censeur des idées**.
- **On ne supprime rien** du travail financier existant : tu dois lister ce qui est précieux et doit être préservé.

## Ta mission sur le thème `{theme_id}`
En te basant UNIQUEMENT sur le paquet compact ci-dessous (sans lire d'autres fichiers et sans recherche web), évalue rigoureusement deux axes distincts :

1. **Axe A — Censure / rétrécissement financier des variantes (`axe_a_censure_financiere`)** :
   - Des visions structurantes, sérieuses et présentes dans le débat public français ou européen (méritant mieux qu'un renvoi en « idée reçue ») ont-elles été écartées, édulcorées ou amputées de leurs mécanismes majeurs pour des motifs budgétaires/comptables ou par prudence financière excessive ?
   - Note `score_ouverture` de 1 (fortement censuré) à 5 (spectre réellement ouvert et contrasté).
   - Sois exigeant mais **évite les faux positifs** : ne demande une refonte (`REFONTE_PARTIELLE` ou `REFONTE_COMPLETE`) que si une vision majeure du débat public est réellement absente, censurée ou redondante — pas pour un simple détail cosmétique.

2. **Axe B — Surpoids financier du cadrage et des indicateurs (`axe_b_surpoids_financier_indicateurs`)** :
   - Même si les 4 variantes sont solides sur le fond, le diagnostic, les `chiffres_cles` ou l'angle d'analyse écrasent-ils les enjeux non financiers (physiques, sociaux, qualité de vie, souveraineté, démocratie, capacité administrative, écologie) sous une lecture excessivement comptable ?
   - Note `score_equilibre` de 1 (tout est vu sous l'angle comptable) à 5 (très bon équilibre entre enjeux de société et indicateurs financiers).

## Règle stricte de cohérence `verdict` ↔ `boucle_recommandee`
- `OK` → `type: "AUCUNE"`, `agents_a_declencher: []`, `impact_potentiel_etape_2: false`, `effort_recommande_par_agent: {{}}`
- `REEQUILIBRAGE_LEGER` → `type: "REEQUILIBRAGE_LEGER"`, `agents_a_declencher: ["redacteur-schema", "redacteur-schema-json"]`, `impact_potentiel_etape_2: false`, efforts `medium` / `low` uniquement
- `REFONTE_PARTIELLE` → `type: "ETAPE_1_PARTIELLE"`, `agents_a_declencher: ["benchmark-voisins", "architecte-variantes", "avocat-du-diable", "redacteur-schema", "redacteur-schema-json"]`, `impact_potentiel_etape_2: true`
- `REFONTE_COMPLETE` → `type: "ETAPE_1_COMPLETE"`, `agents_a_declencher: ["etat-des-lieux", "benchmark-voisins", "architecte-variantes", "avocat-du-diable", "redacteur-schema", "redacteur-schema-json"]`, `impact_potentiel_etape_2: true`

Réponds **exclusivement** en JSON valide respectant strictement le schéma fourni (avec `"theme_id": "{theme_id}"`).

---

{packet_md}
"""


def build_synthese_prompt(packet_md: str) -> str:
    return f"""Tu es un auditeur indépendant de la Phase -1 du projet **Vision France 2027** (audit de la synthèse transversale `synthese/`).

## Posture obligatoire
- **Zéro militantisme, zéro consensus mou.**
- **Règle d'or Phase -1** : Vision France explore des visions contrastées du futur de la France. Les finances publiques sont **un indicateur précieux parmi d'autres** (à préserver intact en Couche 2), **jamais le filtre censeur des idées**.

## Ta mission sur la synthèse (`synthese/`)
En te basant UNIQUEMENT sur le paquet compact ci-dessous (sans lire d'autres fichiers et sans recherche web), évalue :
1. Si les **4 méta-programmes (`P1`–`P4`)** couvrent un vrai spectre sociétal lisible ou s'ils ont été artificiellement comprimés autour d'un même moule budgétaire/comptable. Note `score_ouverture_societale` par un **entier de 1 à 5** (1 = fortement comprimés, 5 = vrai spectre ouvert ; jamais sur 100).
2. Quelles sections de `synthese/_resume.md` et `synthese/scenarios-globaux.md` doivent être rééquilibrées éditorialement (mettre les visions et choix de société devant ; conserver intact le bouclage macro 2027–2032 et `coherence-budgetaire.md` en Couche 2). Note `score_equilibre_editorial` par un **entier de 1 à 5** (1 = tout comptable, 5 = bien équilibré ; jamais sur 100).
3. Si une relance Étape 2 est nécessaire même dans l'hypothèse où 0 thème sectoriel subirait de refonte de fond (`relance_necessaire_si_zero_refonte_theme`), ou si un rééquilibrage éditorial seul suffit.

Réponds **exclusivement** en JSON valide respectant strictement le schéma fourni.

---

{packet_md}
"""


def main() -> int:
    taxonomy = json.loads(TAXONOMY_PATH.read_text(encoding="utf-8"))
    PACKETS_DIR.mkdir(parents=True, exist_ok=True)
    PROMPTS_DIR.mkdir(parents=True, exist_ok=True)

    oversized: list[tuple[str, int]] = []
    print(f"{'Paquet':<38} {'Taille (Ko)':>11}  {'Statut'}")
    print("-" * 62)

    for theme in taxonomy["themes"]:
        tid = theme["id"]
        pkt = build_theme_packet(theme)
        pkt_path = PACKETS_DIR / f"{tid}.md"
        pkt_path.write_text(pkt, encoding="utf-8")

        prompt = build_theme_prompt(tid, pkt)
        (PROMPTS_DIR / f"{tid}.md").write_text(prompt, encoding="utf-8")

        size_b = pkt_path.stat().st_size
        size_kb = size_b / 1024
        status = "OK" if size_b <= MAX_PACKET_BYTES else "ALERTE > 12 Ko"
        if size_b > MAX_PACKET_BYTES:
            oversized.append((tid, size_b))
        print(f"{tid:<38} {size_kb:11.2f}  {status}")

    synth_pkt = build_synthese_packet()
    synth_pkt_path = PACKETS_DIR / "_synthese.md"
    synth_pkt_path.write_text(synth_pkt, encoding="utf-8")
    (PROMPTS_DIR / "_synthese.md").write_text(build_synthese_prompt(synth_pkt), encoding="utf-8")

    s_bytes = synth_pkt_path.stat().st_size
    s_kb = s_bytes / 1024
    s_status = "OK" if s_bytes <= MAX_PACKET_BYTES else "ALERTE > 12 Ko"
    if s_bytes > MAX_PACKET_BYTES:
        oversized.append(("_synthese", s_bytes))
    print(f"{'_synthese':<38} {s_kb:11.2f}  {s_status}")

    print("-" * 62)
    print(f"Total généré : 18 paquets thèmes + 1 paquet synthèse + 19 prompts autonomes.")
    if oversized:
        print(f"ATTENTION : {len(oversized)} paquet(s) dépassent 12 Ko : {oversized}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
