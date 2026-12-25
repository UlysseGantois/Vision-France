"""Compile les seuls champs publics nécessaires. Les textes longs sont chargés à la demande."""

import sys
from dataclasses import asdict
from pathlib import Path

WEB = Path(__file__).resolve().parents[1]
ROOT = WEB.parent
sys.path[:0] = [str(ROOT), str(ROOT / "scripts")]

from app.engine import Engine, IMPACT, KINDS, choices
import aggregate_audit
from audit_deterministe import SYNTHESIS_FILES, THEME_FILES, fingerprints, resource, synthesis
from audit_manifests import atomic_write, build_audit, encode_json, read_json
import passage_budgetaire as bridge
import simulate_macro_trajectories as simulator
from macro_tables import REGISTER
from check_synthese import MATRIX, MACRO, SCENARIOS, check_book
from political_data import political_data

# Pôles de navigation demandés pour cette édition, sans changer taxonomy.json.
POLES = {
    "Économie & Travail": (2, 6, 12, 14),
    "Écologie & Territoires": (1, 4, 5, 13, 15),
    "Régalien & Institutions": (3, 9, 10, 16, 17, 18),
    "Social & Savoir": (7, 8, 11),
}
POLE = {n: title for title, numbers in POLES.items() for n in numbers}
KINDS_UI = dict(zip(KINDS, ("conflit", "tension", "synergie")))
PUBLIC = WEB / "public" / "data"
GENERATED = WEB / "src" / "generated"

# Références fixes de l’édition, DESIGN_SPEC § 4. Aucun accès réseau à la compilation.
REFERENCES = {
    "households": {
        "value": 31_274_741, "unit": "ménages", "year": 2023,
        "scope": "France entière, recensement 2023, géographie 2026",
        "source": "Insee, FAM T1, Ensemble",
        "url": "https://www.insee.fr/fr/statistiques/2011101?geo=FE-1",
        "limit": "Répartition théorique à parts égales. La charge réelle dépend des mesures et des ménages.",
    },
    "budget": {
        "value": 458.859, "unit": "Md€", "year": 2026,
        "scope": "Charges nettes du budget général voté",
        "source": "Direction du Budget, loi de finances initiale 2026, 27 février 2026",
        "url": "https://www.budget.gouv.fr/reperes/loi_de_finances/articles/chiffres-cles-budget-etat-2026",
        "limit": "Le périmètre des réformes peut être plus large que celui du budget général.",
    },
    "gdp": {
        "value": 3_051, "unit": "Md€", "year": 2026,
        "scope": "Prévision de PIB nominal 2026",
        "source": ("Gouvernement, Rapport économique, social et financier annexé au PLF 2027, "
                   "publié en 2026, tableaux prévisionnels détaillés 1, tableau 1, p. 189"),
        "url": "https://www.budget.gouv.fr/documentation/file-download/34372#page=189",
        "limit": "La prévision peut être révisée. Ce rapport mesure la taille des mesures dans l’économie.",
    },
}


def emit(path, value):
    data = encode_json(value)
    if not path.exists() or path.read_bytes() != data:
        atomic_write(path, data)


def edge(row):
    return {**asdict(row), "kind": KINDS_UI[row.kind]}


def allocations(source, model, scenarios):
    """Réutiliser les ventilations vérifiées, sans embarquer les textes dans le moteur."""
    path = source / bridge.BRIDGE
    if not path.is_file():
        return {}
    values = read_json(path)
    if "simulation" in model:
        simulator.verify(build_audit(), model, scenarios, values)
    else:
        bridge.compute(build_audit(), model, scenarios, values)

    def convert(rows):
        return {key: {"fonctionnement": row["fonctionnement"],
                      "investissement_productif": row["investissement"],
                      "transfert": row["transferts"]} for key, row in rows.items()}

    return {"allocations": {"variants": convert(values["ventilation"]),
                            "corrections": convert(values["reclassements"])}}


def compile_data():
    base = ROOT / "themes"
    taxonomy = read_json(base / "taxonomy.json")["themes"]
    manifests = {t["id"]: read_json(base / t["id"] / "manifest.json") for t in taxonomy}
    audit = aggregate_audit.read(ROOT / "synthese" / "audit-qualite.json")
    grades = {t["theme_id"]: t for t in audit["themes"]}
    if len(grades) != 18 or grades.keys() != manifests.keys():
        raise ValueError("Le référentiel et l’audit des 18 thèmes divergent.")
    source = synthesis()
    ready = all((source / name).is_file() for name in SYNTHESIS_FILES)
    if ready and fingerprints(source, SYNTHESIS_FILES) != audit["synthese"]["pieces_sha256"]:
        raise ValueError("La synthèse a changé depuis le dernier audit. Actualiser la revue globale.")
    if ready and (source / "empreintes-audit.json").is_file():
        if audit != aggregate_audit.assemble():
            raise ValueError("Évaluations ou mesures réseau périmées, régénérer l’audit de qualité.")
    matrix, scenarios, model = ([read_json(source / f) for f in (MATRIX, SCENARIOS, MACRO)]
                                if ready else ({}, {}, {}))
    detail = allocations(source, model, scenarios) if ready else {}
    engine = Engine(manifests, matrix, model)
    cards = []
    variant_ids = set()
    for theme in taxonomy:
        tid = theme["id"]
        grade = grades[tid]
        folder = base / tid
        if fingerprints(folder, THEME_FILES) != grade["pieces_sha256"]:
            raise ValueError(f"{tid} a changé depuis la notation.")
        manifest = manifests[tid]
        options = []
        for v in manifest["variantes"]:
            if not v["id"] or v["id"] in variant_ids:
                raise ValueError(f"Identifiant de variante absent ou répété dans {tid}.")
            variant_ids.add(v["id"])
            amounts = v[IMPACT]
            options.append({
                "id": v["id"], "name": v["nom"], "axis": v["axe_strategique"],
                "mechanisms": [m["nom"] for m in v.get("mecanismes_concrets", [])],
                "allocation": detail.get("allocations", {}).get("variants", {}).get(v["id"]),
                "budget": {k: val for k, val in amounts.items() if k != "hypothese_chiffrage"},
                "macro": {k: val["tendance"] for k, val in v["impacts_macro"].items()},
                "macroReasons": {k: val["explication"] for k, val in v["impacts_macro"].items()},
            })
        if not (4 <= len(options) <= 6):
            raise ValueError(f"Quatre à six variantes attendues dans {tid} (trouvé {len(options)}).")
        cards.append({
            "id": tid, "title": theme["titre"], "pole": POLE[int(tid[:2])],
            "options": options, "audit": {k: grade[k] for k in (
                "moyenne", "verdict", "mots", "http", "sources_uniques", "notes", "confiance")},
        })
        references = {url: audit["liens"][resource(url)] for url in grade["urls"]}
        emit(PUBLIC / f"{tid}.json", {
            "diagnostic": manifest["diagnostic_france"], "variants": manifest["variantes"],
            "dossier": (folder / "dossier.md").read_text(encoding="utf-8-sig"),
            "critique": (folder / "notes/04_critique.md").read_text(encoding="utf-8-sig"),
            "axes": grade["axes"], "defects": grade["defauts_majeurs"], "sources": references,
        })
    programs = []
    for program in scenarios.get("programmes", []):
        selection = choices(program)
        result = engine.calculate(selection)
        if (len(selection) != 18 or result.alerts[KINDS[0]] or result.adjusted != program["budget"]
                or [r["id"] for r in result.corrections] != program["corrections_appliquees"]):
            raise ValueError(f"Programme divergent — {program['id']}")
        programs.append({
            "id": program["id"], "name": program["nom"], "selection": selection,
            "gates": len(program["conditions_suspensives"]), "budget": program["budget"],
            "expectedAlerts": {KINDS_UI[k]: len(v) for k, v in result.alerts.items()},
        })
    # Contrat R2 / Cloudflare fail-fast : aucun repli silencieux {"unavailable": true} en production.
    political = political_data(ROOT, cards, programs)
    emit(PUBLIC / "political.json", political)
    verified_date = str(audit["date_utc"])[:10]
    emit(GENERATED / "catalog.json", {
        "themes": cards, "poles": list(POLES), "programs": programs,
        "references": {k: {**v, "verified": verified_date} for k, v in REFERENCES.items()},
        "draft": source != ROOT / "synthese" or audit["synthese"]["provisoire"],
        "date": audit["date_utc"], "http": audit["http"], "ready": ready,
        "httpGlobal": audit.get("http_global"),
    })
    emit(PUBLIC / "relations.json", {
        "edges": [edge(e) for e in engine.edges], "required": [edge(e) for e in engine.required],
        "corrections": model.get("corrections", []),
        **detail,
    })
    book = source / "scenarios-globaux.md"
    has_book = ready and book.is_file()
    if has_book:
        markdown = book.read_text(encoding="utf-8-sig")
        check_book(markdown, scenarios)
        emit(PUBLIC / "book.json", {"markdown": markdown})
    register = source / REGISTER
    has_register = ready and register.is_file()
    if has_register:
        emit(PUBLIC / "register.json", {"markdown": register.read_text(encoding="utf-8-sig")})
    emit(PUBLIC / "comparison.json", {
        "hasRegister": has_register,
        "hasBook": has_book,
        "programs": scenarios.get("programmes", []),
        "review": audit["revue_globale"]["constats"],
        "reviewVerdict": audit["revue_globale"].get("verdict"),
        "httpGlobal": audit.get("http_global"),
        "httpSynthesis": audit.get("http_synthese"),
        "schedules": model.get("simulation", {}).get("baremes", {}),
        "bases": model.get("simulation", {}).get("assiettes", []),
        "sources": model.get("sources", []),
        "oat": model.get("charge_oat_et_spread", ""),
        "coherence": (source / "coherence-budgetaire.md").read_text(encoding="utf-8-sig")
        if ready else "",
    })
    print(f"{len(cards)} thèmes · {len(programs)} scénarios · {len(engine.edges)} relations")
    if not ready:
        print("Synthèse absente. Comparaison et consolidation partiellement indisponibles.")


if __name__ == "__main__":
    compile_data()
