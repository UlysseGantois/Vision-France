"""Outils déterministes d'assemblage de prompts et de contrôle JSON compact
pour le pipeline hybride agy (orchestration) + codex_worker (production).

Sous-commandes CLI :
  b <slug>
  c <slug>
  d1 <slug>
  d1_fix <slug> <qg_json_path> [extra_notes_path]
  qg1 <slug>
  qg2 <slug> <qg1_path> <summary_or_@file_or_auto>
  d2 <slug> [titre] [canonical_block]
  check_dossier <slug>   (alias: check)
"""
from __future__ import annotations

import difflib
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
AGENTS = ROOT / ".agents" / "agents"
PROMPTS_DIR = ROOT / "logs" / "codex" / "prompts"
RUBRIC_PATH = PROMPTS_DIR / "quality_gate_rubric.md"


def _load_taxonomy() -> tuple[dict[str, str], list[str]]:
    data = json.loads((ROOT / "themes" / "taxonomy.json").read_text(encoding="utf-8"))
    items = data["themes"] if isinstance(data, dict) and "themes" in data else data
    id_to_title = {t["id"]: t["titre"] for t in items}
    return id_to_title, list(id_to_title.keys())


def _read_optional(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8") if path.exists() else ""


def _ensure_prompts_dir() -> None:
    PROMPTS_DIR.mkdir(parents=True, exist_ok=True)


def _charter() -> str:
    return (ROOT / "AGENTS.md").read_text(encoding="utf-8")


def _schema() -> str:
    return (ROOT / "schemas" / "manifest.schema.json").read_text(encoding="utf-8")


def _rubric() -> str:
    return RUBRIC_PATH.read_text(encoding="utf-8")


def _extract_section(text: str, start_pat: str, end_pat: str | None = None) -> str:
    m = re.search(start_pat, text, flags=re.MULTILINE)
    if not m:
        return ""
    rest = text[m.start():]
    if end_pat:
        e = re.search(end_pat, rest[len(m.group(0)):], flags=re.MULTILINE)
        if e:
            return rest[:len(m.group(0)) + e.start()]
    return rest


def _parse_num(raw: str) -> float | None:
    s = raw.replace("\u202f", "").replace("\xa0", "").replace(" ", "")
    s = s.replace("−", "-").replace("–", "-").replace("—", "-")
    s = s.replace("*", "").replace("`", "").strip()
    m = re.search(r"[+-]?\d+(?:[.,]\d+)?", s)
    if not m:
        return None
    val = m.group(0).replace(",", ".")
    try:
        return float(val)
    except ValueError:
        return None


def _parse_central_triple_or_single(cells: list[str]) -> float | None:
    """Extract Central value from a table row (either 3 numeric columns Min/Central/Max or a slash triple)."""
    cleaned = [c.strip() for c in cells if c.strip()]
    # Look for a single cell containing 'min / central / max'
    for c in reversed(cleaned):
        if c.count("/") >= 2:
            parts = c.split("/")
            v = _parse_num(parts[1])
            if v is not None:
                return v
    # Otherwise inspect numeric cells (stop at non-numeric trailing columns like 'Confiance' / 'Convention du §5.1')
    nums: list[float] = []
    for c in cleaned[1:]:
        if re.match(r"^\s*\*\*?\s*[+-]?\d+(?:[.,]\d+)?\s*(?:Md€|M€|%)?\s*\*\*?\s*$", c.replace("\u202f", "").replace("\xa0", "").replace(" ", "").replace("−", "-").replace("–", "-")):
            v = _parse_num(c)
            if v is not None:
                nums.append(v)
    if len(nums) >= 3:
        return nums[1]
    if len(nums) == 1:
        return nums[0]
    if len(nums) == 2:
        return nums[1]
    return None


def _extract_variant_ids(dossier_text: str) -> list[str]:
    vids: list[str] = []
    for m in re.finditer(r"^###\s+5\.[2-5]\.?[^\n]*`([a-z0-9][a-z0-9-]*)`", dossier_text, flags=re.MULTILINE):
        vid = m.group(1)
        if vid not in vids:
            vids.append(vid)
    if len(vids) < 4:
        # Fallback: look inside 5.2-5.5 headings or 6.1 header
        sec61 = _extract_section(dossier_text, r"^###\s+6\.1\.?", r"^###\s+6\.2\.?|^##\s+7\.")
        for m in re.finditer(r"`([a-z][a-z0-9]*(?:-[a-z0-9]+)+)`", sec61):
            vid = m.group(1)
            if vid not in vids and not re.match(r"^\d{2}-", vid):
                vids.append(vid)
            if len(vids) == 4:
                break
    return vids


def _check_variant_budgets(dossier_text: str) -> list[dict]:
    results: list[dict] = []
    sec5_matches = list(re.finditer(r"^###\s+(5\.[2-5])\.?\s+([^\n]+)$", dossier_text, flags=re.MULTILINE))
    for i, m in enumerate(sec5_matches):
        label = m.group(1)
        title = m.group(2)
        start = m.start()
        end = sec5_matches[i + 1].start() if i + 1 < len(sec5_matches) else None
        chunk = dossier_text[start:end] if end else _extract_section(dossier_text[start:], r"^###\s+5\.5", r"^##\s+6\.")
        vm = re.search(r"`([a-z0-9][a-z0-9-]*)`", title)
        vname = vm.group(1) if vm else label

        dep = rec = sol = None
        for line in chunk.splitlines():
            if not line.strip().startswith("|"):
                continue
            low = line.lower()
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(cells) < 2:
                continue
            head = cells[0].lower()
            nature = cells[1].lower() if len(cells) >= 3 else ""
            if re.search(r"total\s+d[ée]penses|d[ée]penses\s+(?:sec|totales?)", head) and "sous-total" not in head and "hors" not in head:
                val = _parse_central_triple_or_single(cells)
                if val is not None:
                    dep = val
            elif (("recettes" in head or "économies" in head or "economies" in head or nature == "recettes")
                  and "moindres" not in head and "avant" not in head and "brute" not in head):
                if "nettes" in head or rec is None:
                    val = _parse_central_triple_or_single(cells)
                    if val is not None:
                        rec = val
            elif "solde" in head and "hors solde" not in head and "hors-solde" not in head and "sous-total" not in head:
                val = _parse_central_triple_or_single(cells)
                if val is not None:
                    sol = val

        entry: dict = {"variant": vname, "depenses": dep, "recettes": rec, "solde": sol, "diff_solde": None, "ok": None}
        if dep is not None and rec is not None and sol is not None:
            diff = round(abs(sol - (rec - dep)), 4)
            entry["diff_solde"] = diff
            entry["ok"] = diff <= 0.025
        elif dep is not None and sol is not None and rec is None:
            # Handle cases where 0 revenue row is labeled differently
            entry["diff_solde"] = None
            entry["ok"] = None
        results.append(entry)
    return results


def build_b(slug: str) -> pathlib.Path:
    _ensure_prompts_dir()
    nn = slug[:2]
    _, all_ids = _load_taxonomy()
    spec = (AGENTS / "architecte-variantes.md").read_text(encoding="utf-8")
    brief = (ROOT / "themes" / slug / "brief.md").read_text(encoding="utf-8")
    n1 = (ROOT / "themes" / slug / "notes" / "01_etat_des_lieux.md").read_text(encoding="utf-8")
    n2 = (ROOT / "themes" / slug / "notes" / "02_benchmarks.md").read_text(encoding="utf-8")
    ids_line = ", ".join(f"`{i}`" for i in all_ids if i != slug)
    p = f"""INSTRUCTION D'EXÉCUTION (PRIORITAIRE) :
Sandbox read-only sans recherche web : ne tente d'écrire aucun fichier et ne lance aucune recherche.
Retourne UNIQUEMENT le contenu Markdown brut des 4 variantes (`notes/03_variantes_v1.md`).
Règles impératives :
- 4 variantes radicalement distinctes structurées en matrice 2×2 hors axe droite/gauche.
- Chacune avec 5 mécanismes concrets typés (`fiscalite`, `reglementation`, `investissement_public`, `organisation_etat`, `diplomatie_ue`), gains/pertes, dépendances (IDs officiels `taxonomy.json` uniquement, != `{slug}` : {ids_line}).
- Tableaux budgétaires Md€ constants 2026/an (horizon 2032, `min / central / max`, distinction fonctionnement / investissement / transferts, séparation stricte SEC 2010 vs opérations financières / prêts / trésorerie / garanties, zéro double compte, `[Estimation ordre de grandeur]` avec formule explicite).
- URLs primaires directes reprises des notes 01–02 uniquement (zéro `vertexaisearch`, zéro URL racine générique).

---
## Rôle
{spec}
---
## Charte
{_charter()}
---
## Brief `{slug}`
{brief}
---
## Note 01 — État des lieux
{n1}
---
## Note 02 — Benchmarks internationaux
{n2}
"""
    out = PROMPTS_DIR / f"{nn}_03_variantes.txt"
    out.write_text(p, encoding="utf-8")
    print(json.dumps({"built": str(out.relative_to(ROOT)), "bytes": len(p.encode("utf-8"))}, ensure_ascii=False))
    return out


def build_c(slug: str) -> pathlib.Path:
    _ensure_prompts_dir()
    nn = slug[:2]
    spec = (AGENTS / "avocat-du-diable.md").read_text(encoding="utf-8")
    brief = (ROOT / "themes" / slug / "brief.md").read_text(encoding="utf-8")
    n1 = (ROOT / "themes" / slug / "notes" / "01_etat_des_lieux.md").read_text(encoding="utf-8")
    n2 = (ROOT / "themes" / slug / "notes" / "02_benchmarks.md").read_text(encoding="utf-8")
    n3 = (ROOT / "themes" / slug / "notes" / "03_variantes_v1.md").read_text(encoding="utf-8")
    p = f"""INSTRUCTION D'EXÉCUTION (PRIORITAIRE) :
Sandbox read-only avec `web_search` actif : ne tente d'écrire aucun fichier.
Retourne UNIQUEMENT le contenu Markdown brut de l'audit contradictoire (`notes/04_critique.md`).
Vérifie rigoureusement via `web_search` : droits UE/TFUE/Constitution/jurisprudence, données 2025–2026 actualisées, assiettes fiscales/sociales réelles, phasage/cumul/horizon, SEC 2010 vs besoin de financement, doubles comptes éventuels.
Cible : ~3 500–5 500 mots, dense et structuré, maximum 15–20 recherches web ciblées sur les assiettes et textes juridiques clés.
Zéro URL proxy `vertexaisearch`, zéro URL racine générique. Propose des ordres de grandeur et pivots chiffrés de rechange crédibles quand un levier échoue.

---
## Rôle
{spec}
---
## Charte
{_charter()}
---
## Brief `{slug}`
{brief}
---
## Note 01 — État des lieux
{n1}
---
## Note 02 — Benchmarks
{n2}
---
## Note 03 — Variantes v1
{n3}
"""
    out = PROMPTS_DIR / f"{nn}_04_critique.txt"
    out.write_text(p, encoding="utf-8")
    print(json.dumps({"built": str(out.relative_to(ROOT)), "bytes": len(p.encode("utf-8"))}, ensure_ascii=False))
    return out


def build_d1(slug: str) -> pathlib.Path:
    _ensure_prompts_dir()
    nn = slug[:2]
    id_to_title, all_ids = _load_taxonomy()
    titre = id_to_title.get(slug, slug)
    ids_line = ", ".join(f"`{i}`" for i in all_ids if i != slug)
    brief = (ROOT / "themes" / slug / "brief.md").read_text(encoding="utf-8")
    n1 = (ROOT / "themes" / slug / "notes" / "01_etat_des_lieux.md").read_text(encoding="utf-8")
    n2 = (ROOT / "themes" / slug / "notes" / "02_benchmarks.md").read_text(encoding="utf-8")
    n3 = (ROOT / "themes" / slug / "notes" / "03_variantes_v1.md").read_text(encoding="utf-8")
    n4 = (ROOT / "themes" / slug / "notes" / "04_critique.md").read_text(encoding="utf-8")
    n5 = _read_optional(ROOT / "themes" / slug / "notes" / "05_complement_v2.md")
    extra_block = f"\n---\n## Note 05 — Complément ciblé\n{n5}\n" if n5 else ""

    p = f"""INSTRUCTION D'EXÉCUTION (PRIORITAIRE) :
Environnement read-only sans recherche web : ne tente d'écrire aucun fichier et ne lance aucune recherche.
Retourne UNIQUEMENT le contenu Markdown brut complet du livrable final `themes/{slug}/dossier.md` (sans méta-commentaire avant ou après).

### CONTRAT QUALITÉ `D1` (ANTI-COMPRESSION & ANTI-SURCORRECTION — OBLIGATOIRE)
- **Longueur cible :** **7 500 à 10 500 mots** (ne JAMAIS compresser les notes `01`–`04` en essai court ; zéro remplissage, densité analytique maximale).
- **Plan et titres Markdown EXACTS obligatoires :**
  - `# {nn} — {titre}` suivi immédiatement d'un **bandeau épistémologique** (périmètre inclus/exclu, date d'arrêté décembre 2026, hiérarchie faits / incertitudes / choix normatifs, conventions Md€ constants 2026 horizon 2032, alternatives exclusives non cumulables).
  - `## 1. Synthèse exécutive` (arbitrages majeurs, chiffres clés, leçons structurantes de l'audit).
  - `## 2. Diagnostic et état des lieux français` avec :
    - `### 2.1. Architecture institutionnelle, financière et incitations`
    - `### 2.2. Tableau de bord des indicateurs fondamentaux` (**≥12 indicateurs chiffrés et sourcés** en tableau numéroté)
    - `### 2.3. Les verrous structurels` (4–6 verrous analysés par principes premiers)
    - `### 2.4. Atouts existants et leviers mobilisables`
  - `## 3. Littérature scientifique et benchmarks internationaux` avec :
    - `### 3.1. Synthèse de la littérature causale` (méta-analyses, revues systématiques, quasi-expérimentations)
    - `### 3.2. Six études de cas étrangers` (**exactement 6 cas** en tableau ou sous-sections : réforme, résultats mesurés, effets secondaires/limites, conditions de transposabilité à la France)
    - `### 3.3. Échecs et contre-exemples documentés` (**3 à 4 échecs instructifs** avec mécanisme d'échec)
  - `## 4. Déconstruction des idées reçues` (**6 à 7 idées reçues** en tableau ou sous-sections : verdict, constat empirique sourcé, nuance méthodologique)
  - `## 5. Quatre variantes programmatiques (horizon 2027–2037)` avec :
    - `### 5.1. Matrice structurante 2×2 et conventions budgétaires communes` (2 axes hors droite/gauche, SEC 2010 vs trésorerie/opérations financières, phasage 2027–2032 sur 6 exercices et 2033–2037, avertissement microdonnées non publiques)
    - `### 5.2. Variante 1 (`<slug-variante-1>`) — <Titre>`
    - `### 5.3. Variante 2 (`<slug-variante-2>`) — <Titre>`
    - `### 5.4. Variante 3 (`<slug-variante-3>`) — <Titre>`
    - `### 5.5. Variante 4 (`<slug-variante-4>`) — <Titre>`
    - **Chaque variante `5.2`–`5.5` DOIT inclure :**
      - un identifiant canonique en kebab-case entre backticks dans le titre `### 5.x` ;
      - vision, arbitrage/sacrifice assumé, ancrage empirique et cadre juridique UE/TFUE/Constitution exact ;
      - **5 mécanismes concrets typés** étiquetés explicitement avec les valeurs d'enum du schéma (`fiscalite`, `reglementation`, `investissement_public`, `organisation_etat`, `diplomatie_ue`) ;
      - un tableau budgétaire `Min / Central / Max` (Md€ constants 2026/an en 2032, **nature** fonctionnement / investissement / transferts, **niveau de confiance**, ligne `Total Dépenses SEC 2010`, ligne `Recettes SEC 2010` ou `Recettes nettes SEC 2010`, ligne `Solde SEC 2010`, ligne `Hors solde` si pertinent) avec `[Estimation ordre de grandeur]` et formules arithmétiques **strictement exactes** (`Solde = Recettes - Dépenses`, aucune incohérence d'arrondi ni de cumul pluriannuel) ;
      - gagnants, perdants, risques d'exécution, garde-fous, réponses explicites aux objections de `04_critique.md` (pivots chiffrés) et dépendances (`taxonomy.json` uniquement, `!= {slug}`).
  - `## 6. Comparaison multicritères, liens intersectoriels et bilan épistémologique` avec :
    - `### 6.1. Matrice comparative multicritères` (**≥7 critères** cohérents au centième près avec §5)
    - `### 6.2. Interdépendances intersectorielles` (tableau utilisant **exclusivement** ces IDs officiels `!= {slug}` : {ids_line})
    - `### 6.3. Bilan épistémologique en trois niveaux` (`(a) Faits établis`, `(b) Incertitudes scientifiques, économiques et de données`, `(c) Arbitrages normatifs irréductibles`)
  - `## 7. Bibliographie des sources primaires vérifiées` avec :
    - `### 7.1. Institutions statistiques, ministères et juridictions (France)`
    - `### 7.2. Organismes internationaux, benchmarks et littérature scientifique`
    - `### 7.3. Bases juridiques françaises et européennes`
- **Anti-surcorrection impérative :** intègre intégralement la rigueur causale et juridique de `04_critique.md` (suppression des doubles comptes, distinction SEC 2010 vs trésorerie/actifs financiers, *standstill* art. 108 §3 TFUE ou exemption RGEC/SIEG si applicable, plafonds légaux vérifiés, phasage/cumul par cohorte), **mais** lorsqu'un levier est invalidé, propose un instrument de rechange conforme et chiffré (ou justifie explicitement pourquoi aucune alternative crédible n'existe) au lieu de mettre systématiquement les recettes à `0`.
- **Assiettes prospectives (`AGENTS.md` §2) :** tout pivot prospectif sans barème public exhaustif est explicitement balisé `[Estimation ordre de grandeur]`, décomposé avec sa formule transparente et assorti de la mention explicite qu'une microsimulation sur microdonnées administratives non publiques (`DSN`, comptages origine-destination, extraction fiscale/interrégimes) est requise avant le vote. Ne qualifie JAMAIS une reconstruction indicative de « réelle ».
- **URLs strictes :** utilise **uniquement** des URLs primaires directes figurant dans les notes `01`–`04` (et `05` si présente). **ZÉRO** URL `vertexaisearch`, **ZÉRO** URL racine générique (`https://domaine.tld/`), zéro invention ou modification d'identifiant Légifrance/EUR-Lex/DOI.

---
## Charte
{_charter()}
---
## Brief `{slug}`
{brief}
---
## Note 01 — État des lieux
{n1}
---
## Note 02 — Benchmarks internationaux
{n2}
---
## Note 03 — Variantes v1
{n3}
---
## Note 04 — Audit contradictoire
{n4}{extra_block}
"""
    out = PROMPTS_DIR / f"{nn}_05_dossier.txt"
    out.write_text(p, encoding="utf-8")
    print(json.dumps({"built": str(out.relative_to(ROOT)), "bytes": len(p.encode("utf-8"))}, ensure_ascii=False))
    return out


def build_d1_fix(slug: str, qg_json_path: str, extra_notes_path: str | None = None) -> pathlib.Path:
    _ensure_prompts_dir()
    nn = slug[:2]
    dossier = (ROOT / "themes" / slug / "dossier.md").read_text(encoding="utf-8")
    n4 = (ROOT / "themes" / slug / "notes" / "04_critique.md").read_text(encoding="utf-8")
    qg_raw = pathlib.Path(qg_json_path).read_text(encoding="utf-8")
    extra = ""
    if extra_notes_path:
        ep = pathlib.Path(extra_notes_path)
        if ep.exists():
            extra = f"\n---\n## SOURCES / CONSIGNES COMPLÉMENTAIRES VÉRIFIÉES\n{ep.read_text(encoding='utf-8')}\n"
    p = f"""INSTRUCTION D'EXÉCUTION (PRIORITAIRE — CORRECTION CHIRURGICALE `D1_fix`) :
Environnement read-only sans recherche web : ne tente d'écrire aucun fichier et ne lance aucune recherche.
Retourne UNIQUEMENT le **Markdown complet corrigé** de `themes/{slug}/dossier.md` (sans méta-commentaire, sans bloc markdown englobant).

Règles impératives :
1. Corrige **chaque** point listé dans `blocking_issues` (et les `warnings` arithmétiques/factuels faciles à corriger) du JSON ci-dessous, en propageant les corrections dans **toutes** les sections concernées (synthèse §1, tableaux §5, matrice §6.1, bilan §6.3, bibliographie §7).
2. **INTERDICTION ABSOLUE** de supprimer, résumer, tronquer ou compresser les sections, tableaux, indicateurs, études de cas étrangers, échecs, idées reçues ou URLs non concernés par les corrections.
3. Vérifie mentalement toutes les additions, multiplications, soldes (`Recettes - Dépenses`), cumuls pluriannuels et cohérences §5/§6.1.
4. Utilise exclusivement des URLs primaires directes issues du dossier, de `notes/04_critique.md` ou des sources complémentaires ci-dessous (`0` `vertexaisearch`, `0` URL racine générique).
5. Tout pivot prospectif nécessitant une microdonnée administrative non publique (`DSN`, comptages O-D, extraction interrégimes) doit être balisé `[Estimation ordre de grandeur]` avec formule explicite et réserve claire (ne jamais qualifier une approximation d'« assiette réelle »).

---
## ISSUES À CORRIGER (`{qg_json_path}`)
{qg_raw}
{extra}
---
## RÉFÉRENCE CRITIQUE (`themes/{slug}/notes/04_critique.md`)
{n4}

---
## DOSSIER ACTUEL À CORRIGER INTÉGRALEMENT (`themes/{slug}/dossier.md`)
{dossier}
"""
    out = PROMPTS_DIR / f"{nn}_05_dossier_fix.txt"
    out.write_text(p, encoding="utf-8")
    print(json.dumps({"built": str(out.relative_to(ROOT)), "bytes": len(p.encode("utf-8"))}, ensure_ascii=False))
    return out


def _auto_diff_summary(slug: str, qg1_path: str) -> str:
    nn = slug[:2]
    bak = ROOT / "logs" / "codex" / f"{nn}_dossier.bak"
    cur_path = ROOT / "themes" / slug / "dossier.md"
    qg1_data = json.loads(pathlib.Path(qg1_path).read_text(encoding="utf-8"))
    issues = qg1_data.get("blocking_issues", [])
    header = "Correctifs ciblés appliqués par `D1_fix` pour lever les `blocking_issues` de Passe 1 :\n" + "\n".join(f"- {it}" for it in issues)
    if bak.exists():
        old_lines = bak.read_text(encoding="utf-8").splitlines()
        new_lines = cur_path.read_text(encoding="utf-8").splitlines()
        diff = list(difflib.unified_diff(old_lines, new_lines, fromfile="avant", tofile="apres", n=1, lineterm=""))
        if diff:
            snippet = "\n".join(diff[:220])
            if len(diff) > 220:
                snippet += f"\n... ({len(diff) - 220} lignes de diff supplémentaires omises)"
            return f"{header}\n\nDiff synthétique :\n```diff\n{snippet}\n```"
    return header


def build_qg1(slug: str) -> pathlib.Path:
    _ensure_prompts_dir()
    nn = slug[:2]
    d = (ROOT / "themes" / slug / "dossier.md").read_text(encoding="utf-8")
    c = (ROOT / "themes" / slug / "notes" / "04_critique.md").read_text(encoding="utf-8")
    p = f"""INSTRUCTION D'EXÉCUTION (PRIORITAIRE) :
Environnement read-only sans recherche web. Ne tente d'écrire aucun fichier et ne lance aucune recherche.
Retourne UNIQUEMENT un objet JSON strict valide, sans bloc markdown, de la forme :
{{"verdict": "PASS" | "FAIL", "blocking_issues": ["..."], "comparison_summary": "..."}}

{_rubric()}

---
## CRITIQUE SOURCE (`themes/{slug}/notes/04_critique.md`)
{c}

---
## DOSSIER CIBLE (`themes/{slug}/dossier.md`)
{d}
"""
    out = PROMPTS_DIR / f"{nn}_quality_gate.txt"
    out.write_text(p, encoding="utf-8")
    print(json.dumps({"built": str(out.relative_to(ROOT)), "bytes": len(p.encode("utf-8"))}, ensure_ascii=False))
    return out


def build_qg2(slug: str, qg1_path: str, corrections_summary: str) -> pathlib.Path:
    _ensure_prompts_dir()
    nn = slug[:2]
    d = (ROOT / "themes" / slug / "dossier.md").read_text(encoding="utf-8")
    qg1 = pathlib.Path(qg1_path).read_text(encoding="utf-8")
    if corrections_summary == "auto":
        summary = _auto_diff_summary(slug, qg1_path)
    elif corrections_summary.startswith("@"):
        summary = pathlib.Path(corrections_summary[1:]).read_text(encoding="utf-8")
    else:
        summary = corrections_summary
    p = f"""INSTRUCTION D'EXÉCUTION (PRIORITAIRE — MODE DIFFÉRENTIEL STRICT PASSE 2) :
Environnement read-only sans recherche web. Ne tente d'écrire aucun fichier et ne lance aucune recherche.
Tu es en **Passe 2 différentielle stricte** : vérifie UNIQUEMENT (a) la résolution effective de chaque `blocking_issue` de Passe 1 ci-dessous et (b) l'absence de nouvelle régression arithmétique ou juridique introduite par le correctif.
INTERDICTION ABSOLUE d'ouvrir de nouveaux points secondaires non présents en Passe 1 (les remarques mineures ou stylistiques vont dans `"warnings": [...]`).
Retourne UNIQUEMENT un objet JSON strict valide, sans bloc markdown :
{{"verdict": "PASS" | "FAIL", "blocking_issues": ["..."], "warnings": ["..."], "comparison_summary": "..."}}

{_rubric()}

---
## VERDICT PASSE 1 À CONTRÔLER
{qg1}

---
## RÉSUMÉ DES CORRECTIFS APPLIQUÉS
{summary}

---
## DOSSIER CORRIGÉ (`themes/{slug}/dossier.md`)
{d}
"""
    out = PROMPTS_DIR / f"{nn}_quality_gate_v2.txt"
    out.write_text(p, encoding="utf-8")
    print(json.dumps({"built": str(out.relative_to(ROOT)), "bytes": len(p.encode("utf-8"))}, ensure_ascii=False))
    return out


def build_d2(slug: str, titre: str | None = None, canonical_block: str | None = None) -> pathlib.Path:
    _ensure_prompts_dir()
    nn = slug[:2]
    id_to_title, _ = _load_taxonomy()
    if not titre:
        titre = id_to_title.get(slug, slug)
    d = (ROOT / "themes" / slug / "dossier.md").read_text(encoding="utf-8")
    if not canonical_block:
        vids = _extract_variant_ids(d)
        canonical_block = (
            "Identifiants canoniques des 4 variantes extraits du dossier : "
            + ", ".join(f"`{v}`" for v in vids)
            + "."
        )
    p = f"""INSTRUCTION D'EXÉCUTION (PRIORITAIRE) :
Environnement read-only sans recherche web. Ne tente d'écrire aucun fichier et ne lance aucune recherche.
Produis EXCLUSIVEMENT un objet JSON strictement conforme à `schemas/manifest.schema.json` pour `{slug}` (`date_generation`: `2026-12-21`, `titre`: `{titre}`).

{canonical_block}

Règles strictes :
- URLs primaires directes obligatoires issues du dossier ci-dessous sur CHAQUE entrée `chiffres_cles` et `benchmarks_references` (zéro `vertexaisearch`, zéro URL racine générique).
- Zéro auto-référence (`theme_cible != {slug}` et `theme_affecte != {slug}`).
- Respect strict du schéma Draft-07 (`additionalProperties: false`, `minItems`, `minLength`, `enum`, `pattern`).
- Cohérence numérique stricte : `depenses_min <= depenses_central <= depenses_max`, `recettes_min <= recettes_central <= recettes_max`, `abs(solde_net_central - (recettes_central - depenses_central)) <= 0.15`.

=== SCHÉMA ===
{_schema()}

=== DOSSIER SOURCE (`themes/{slug}/dossier.md`) ===
{d}
"""
    out = PROMPTS_DIR / f"{nn}_manifest.txt"
    out.write_text(p, encoding="utf-8")
    print(json.dumps({"built": str(out.relative_to(ROOT)), "bytes": len(p.encode("utf-8"))}, ensure_ascii=False))
    return out


def check_dossier(slug: str) -> dict:
    d_path = ROOT / "themes" / slug / "dossier.md"
    if not d_path.exists():
        res = {"slug": slug, "exists": False, "hard_ok": False, "error": "dossier.md manquant"}
        print(json.dumps(res, ensure_ascii=False))
        sys.exit(1)

    d = d_path.read_text(encoding="utf-8")
    urls = sorted(set(re.findall(r"https?://[^\s\)\]>\"'`]+", d)))
    # Strip trailing punctuation occasionally attached to URLs
    cleaned_urls = sorted({u.rstrip(".,;:") for u in urls})
    vertex = [u for u in cleaned_urls if "vertexaisearch" in u.lower()]
    roots = [u for u in cleaned_urls if re.match(r"^https?://[^/]+/?$", u)]

    # Accept headings with or without trailing dot after section number
    required_nums = [
        ("1", r"^##\s+1\.?\s+"),
        ("2", r"^##\s+2\.?\s+"),
        ("2.1", r"^###\s+2\.1\.?\s+"),
        ("2.2", r"^###\s+2\.2\.?\s+"),
        ("2.3", r"^###\s+2\.3\.?\s+"),
        ("2.4", r"^###\s+2\.4\.?\s+"),
        ("3", r"^##\s+3\.?\s+"),
        ("3.1", r"^###\s+3\.1\.?\s+"),
        ("3.2", r"^###\s+3\.2\.?\s+"),
        ("3.3", r"^###\s+3\.3\.?\s+"),
        ("4", r"^##\s+4\.?\s+"),
        ("5", r"^##\s+5\.?\s+"),
        ("6", r"^##\s+6\.?\s+"),
        ("6.1", r"^###\s+6\.1\.?\s+"),
        ("6.2", r"^###\s+6\.2\.?\s+"),
        ("6.3", r"^###\s+6\.3\.?\s+"),
        ("7", r"^##\s+7\.?\s+"),
        ("7.1", r"^###\s+7\.1\.?\s+"),
        ("7.2", r"^###\s+7\.2\.?\s+"),
        ("7.3", r"^###\s+7\.3\.?\s+"),
    ]
    missing = [num for num, pat in required_nums if not re.search(pat, d, flags=re.MULTILINE)]

    # Count structured elements
    sec22 = _extract_section(d, r"^###\s+2\.2\.?\s+", r"^###\s+2\.3\.?\s+|^##\s+3\.")
    nb_ind = len(re.findall(r"^\|\s*\d+\s*\|", sec22, flags=re.MULTILINE))
    if nb_ind == 0:
        data_rows = [ln for ln in sec22.splitlines() if ln.strip().startswith("|") and not re.match(r"^\|\s*[-: ]+\|", ln.strip())]
        nb_ind = max(0, len(data_rows) - 1)

    sec32 = _extract_section(d, r"^###\s+3\.2\.?\s+", r"^###\s+3\.3\.?\s+|^##\s+4\.")
    sub32 = len(re.findall(r"^####\s+", sec32, flags=re.MULTILINE))
    if sub32 >= 4:
        nb_cas = sub32
    else:
        rows32 = [ln for ln in sec32.splitlines() if ln.strip().startswith("|") and not re.match(r"^\|\s*[-: ]+\|", ln.strip())]
        nb_cas = max(0, len(rows32) - 1)

    sec33 = _extract_section(d, r"^###\s+3\.3\.?\s+", r"^##\s+4\.")
    nb_echecs = len(re.findall(r"^(?:####\s+|\d+\.\s+\*\*)", sec33, flags=re.MULTILINE))
    if nb_echecs == 0:
        rows33 = [ln for ln in sec33.splitlines() if ln.strip().startswith("|") and not re.match(r"^\|\s*[-: ]+\|", ln.strip())]
        nb_echecs = max(0, len(rows33) - 1)

    sec4 = _extract_section(d, r"^##\s+4\.?\s+", r"^##\s+5\.")
    rows4 = [ln for ln in sec4.splitlines() if ln.strip().startswith("|") and not re.match(r"^\|\s*[-: ]+\|", ln.strip())]
    nb_idees = max(0, len(rows4) - 1) if len(rows4) >= 3 else len(re.findall(r"^(?:###\s+|\d+\.\s+\*\*)", sec4, flags=re.MULTILINE))

    sec62 = _extract_section(d, r"^###\s+6\.2\.?\s+", r"^###\s+6\.3\.?\s+|^##\s+7\.")
    self_ref = bool(re.search(rf"`{re.escape(slug)}`", sec62))

    vids = _extract_variant_ids(d)
    nb_var = len(re.findall(r"^###\s+5\.[2-5]\.?\s+", d, flags=re.MULTILINE))
    budgets = _check_variant_budgets(d)
    budget_errors = [b for b in budgets if b["ok"] is False]
    words = len(d.split())

    hard_ok = (
        words >= 2500
        and len(vertex) == 0
        and len(roots) == 0
        and len(missing) == 0
        and not self_ref
        and len(budget_errors) == 0
    )

    res = {
        "slug": slug,
        "word_count": words,
        "unique_urls": len(cleaned_urls),
        "vertexaisearch_count": len(vertex),
        "root_url_count": len(roots),
        "root_urls": roots,
        "missing_sections": missing,
        "nb_indicateurs": nb_ind,
        "nb_cas_etrangers": nb_cas,
        "nb_echecs": nb_echecs,
        "nb_idees_recues": nb_idees,
        "nb_variantes": nb_var,
        "variant_ids": vids,
        "self_ref_in_6_2": self_ref,
        "budget_checks": budgets,
        "hard_ok": hard_ok,
    }
    print(json.dumps(res, ensure_ascii=False))
    if not hard_ok:
        sys.exit(1)
    return res


def main() -> None:
    if len(sys.argv) < 3:
        raise SystemExit("Usage: python scripts/pipeline_tools.py <cmd> <slug> [args...]")
    cmd, slug = sys.argv[1], sys.argv[2]
    if cmd == "b":
        build_b(slug)
    elif cmd == "c":
        build_c(slug)
    elif cmd == "d1":
        build_d1(slug)
    elif cmd == "d1_fix":
        extra = sys.argv[4] if len(sys.argv) > 4 else None
        build_d1_fix(slug, sys.argv[3], extra)
    elif cmd == "qg1":
        build_qg1(slug)
    elif cmd == "qg2":
        build_qg2(slug, sys.argv[3], sys.argv[4])
    elif cmd == "d2":
        titre = sys.argv[3] if len(sys.argv) > 3 else None
        canonical = sys.argv[4] if len(sys.argv) > 4 else None
        build_d2(slug, titre, canonical)
    elif cmd in ("check_dossier", "check"):
        check_dossier(slug)
    else:
        raise SystemExit(f"Unknown cmd: {cmd}")


if __name__ == "__main__":
    main()
