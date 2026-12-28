#!/usr/bin/env python3
"""Contrats des agents et vérification hors ligne des livrables de synthèse."""

from __future__ import annotations

import argparse
import html
import posixpath
import re
import subprocess
import sys
from copy import deepcopy
from pathlib import Path
from urllib.parse import unquote, urlsplit

import passage_budgetaire as bridge
import simulate_macro_trajectories as simulator
import macro_tables
import arbitrages_macro as arbitrages
import replis_macro as replis
from audit_manifests import (
    AUDIT, CONVENTION, FLOWS, LEVELS, OUT, ROOT, budget, build_audit, normalize, read_json, require,
)
from synthese_constraints import domains_for

MATRIX = "matrice-dependances.json"
REPORT = "rapport-interdependances.md"
MACRO = "modele-macro.json"
COHERENCE = "coherence-budgetaire.md"
SCENARIOS = "scenarios-globaux.json"
BOOK = "scenarios-globaux.md"
REVIEW = "critique-finale.json"
OUTPUTS = (MATRIX, REPORT, MACRO, COHERENCE, SCENARIOS, BOOK, REVIEW)
ANNEX = "## Annexe de consolidation vérifiée"


def ensure_dependencies():
    """Même environnement que le worker, sans l'importer ni le lancer."""
    try:
        import jsonschema  # noqa: F401
    except ModuleNotFoundError:
        for exe in ("Scripts/python.exe", "bin/python"):
            python = ROOT / ".venv" / exe
            if python.is_file() and Path(sys.executable).absolute() != python:
                sys.exit(subprocess.call([str(python), *sys.argv]))
        sys.exit("Dépendance manquante : jsonschema (requirements.txt)")


# Un seul contrat pour --schema-path et le contrôle indépendant après production.
def obj(**fields):
    return {"type": "object", "properties": fields, "required": list(fields),
            "additionalProperties": False}


def array(item, minimum=0, maximum=None):
    schema = {"type": "array", "items": item, "minItems": minimum}
    if maximum is not None:
        schema["maxItems"] = maximum
    return schema


def enum(*values):
    return {"type": "string", "enum": list(values)}


TEXT = {"type": "string", "pattern": r"\S"}
CLAUSE = {"type": "string"}  # Non vide si au moins une cible est conditionnelle (check_matrix).
NUM = {"type": "number"}
TRIPLE = obj(**dict.fromkeys(LEVELS, NUM))
PAIR = dict(theme_a=TEXT, variante_a=TEXT, theme_b=TEXT, variante_b=TEXT, explication=TEXT)
PROGRAM = dict(
    id=TEXT, nom=TEXT, vision=TEXT,
    choix=array(obj(theme_id=TEXT, variante_id=TEXT, ajustement=TEXT), 18, 18),
    financement=TEXT, passage_sec_tresorerie=TEXT,
    calendrier=array(obj(an={"type": "integer"}, mesures=TEXT, dette_pib_pct=NUM), 5, 5),
    talon_achille=TEXT,
)
PREREQUIS = obj(id=TEXT, variante=TEXT, variante_cible=TEXT, condition=TEXT,
                avant_execution=TEXT, si_echec=TEXT)
ISSUE = obj(id=TEXT, constat=TEXT, reference=TEXT, recommandation=TEXT)
CRITIQUE = dict(blocking_issues=array(ISSUE), warnings=array(ISSUE),
                analyses=array(obj(programme_id=TEXT, analyse=TEXT, garde_fous=array(TEXT, 2, 3)), 4, 4))
SCHEMAS = {
    MATRIX: obj(
        conflits=array(obj(**PAIR, severite=enum("bloquant", "fort", "modere"), piste_arbitrage=TEXT)),
        synergies=array(obj(**PAIR)),
        goulots_ressources=array(obj(ressource=TEXT, themes_en_competition=array(TEXT, 2),
                                     variantes_concernees=array(TEXT, 1), analyse=TEXT)),
        dependances_bloquantes=array(obj(
            id=TEXT, compatibles=array(TEXT), sous_conditions=array(TEXT), incompatibles=array(TEXT),
            justification=TEXT, avant_execution=CLAUSE, si_echec=CLAUSE)),
    ),
    MACRO: obj(
        requetes=array(TEXT, 15, 20),
        sources=array(obj(institution=TEXT, annee=TEXT, url=TEXT), 1),
        base_2026_2027=obj(pib_nominal=TEXT, depenses=TEXT, prelevements=TEXT, deficit=TEXT,
                           dette_pib=TEXT, charge_interets=TEXT, oat_10_ans=TEXT),
        multiplicateurs=TEXT, importations=TEXT, epargne=TEXT, offre_inflation=TEXT,
        charge_oat_et_spread=TEXT, regles_ue=TEXT, sec_2010=TEXT, besoin_financement=TEXT,
        audit_doubles_comptes=TEXT, lignes_deja_votees=TEXT, stress_tests=array(TEXT, 3, 4),
        corrections=array(obj(id=TEXT, motif=enum("double_compte", "deja_vote", "perimetre_sec"),
                              variantes_requises=array(TEXT, 1), justification=TEXT,
                              delta_depenses=TRIPLE, delta_recettes=TRIPLE)),
    ),
    SCENARIOS: obj(programmes=array(obj(**PROGRAM), 4, 4)),
    REVIEW: obj(**CRITIQUE),
}
PUBLISHED = {
    **SCHEMAS,
    SCENARIOS: obj(programmes=array(obj(**PROGRAM, conditions_suspensives=array(PREREQUIS),
                                       corrections_appliquees=array(TEXT),
                                       budget=obj(depenses=TRIPLE, recettes=TRIPLE, solde_net=TRIPLE)), 4, 4)),
    REVIEW: obj(**CRITIQUE, resolutions=array(obj(issue_id=TEXT, correction=TEXT))),
}

# Les archives sans projection conservent le contrat initial. La publication
# enrichie doit ensuite reproduire exactement chaque sortie du simulateur.
PUBLISHED[MACRO] = deepcopy(SCHEMAS[MACRO])
PUBLISHED[MACRO]["properties"]["simulation"] = {
    "type": "object",
    "required": ["base", "oat", "europe", "reponses", "csg", "tva", "retraites",
                 "baremes", "priorites", "depenses_civiles", "assiettes"],
}
PUBLISHED[SCENARIOS] = deepcopy(PUBLISHED[SCENARIOS])
_P = PUBLISHED[SCENARIOS]["properties"]["programmes"]["items"]["properties"]
_P["simulation"] = {"type": "object", "required": ["code", "chemins", "ressources", "arbitrage"]}
_P["calendrier"]["items"]["properties"]["dette_cible_h_pct"] = NUM
_P["conditions_suspensives"]["items"]["properties"].update(
    criticite=enum("critique_an1", "structurelle_an2_3", "accompagnement"),
    intitule=TEXT, motif_priorite=TEXT)


def validate(schema, data, name):
    from jsonschema import Draft7Validator
    error = next(Draft7Validator(schema).iter_errors(data), None)
    if error:
        raise ValueError(f"{name} {error.json_path} : {error.message[:400]}")


def direct_url(url):
    parts = urlsplit(url)
    path = posixpath.normpath(unquote(parts.path)).strip("/.").lower()
    require(parts.scheme in ("https", "http") and parts.hostname and "." in parts.hostname
            and not parts.username and not re.search(r"[\s\\]", url)
            and path not in ("", "index.html", "index.php", "home", "accueil", "fr", "en")
            and not re.fullmatch(r"(?:[a-z]{2}(?:-[a-z]{2})?/?)(?:index\.html?|accueil|home)?", path)
            and parts.hostname not in ("bit.ly", "t.co", "tinyurl.com", "www.google.com", "www.bing.com"),
            f"URL racine, indirecte ou invalide : {url}")


def urls(text):
    for token in re.findall(r"""https?://[^\s<>"'\]\x60|]+""", html.unescape(text), re.I):
        url = token.rstrip(".,;:!")
        while url.endswith(")") and url.count(")") > url.count("("):
            url = url[:-1]
        yield url


def source_links(sources):
    return {url.split("#")[0] for source in sources for url in urls(source)}


def check_urls(value, allowed=None):
    if isinstance(value, dict):
        for key, child in value.items():
            check_urls(key, allowed)
            check_urls(child, allowed)
    elif isinstance(value, list):
        for child in value:
            check_urls(child, allowed)
    elif isinstance(value, str):
        require("vertexaisearch" not in unquote(value).lower(), "Proxy de recherche interdit")
        for url in urls(value):
            direct_url(url)
            if allowed is not None:
                require(url.split("#")[0] in allowed, f"URL absente des sources autorisées : {url}")


def check_document_urls(name, data, allowed):
    """Seule la bibliographie ajoute des références au corpus des étapes suivantes."""
    if name != MACRO:
        check_urls(data, allowed)
        return
    # Une requête ou une ouverture peut viser une autre version du document cité.
    # Garder le journal exact et les contrôles de forme, sans le rendre citable.
    check_urls(data["requetes"])
    declared = source_links(source["url"] for source in data["sources"])
    check_urls({k: v for k, v in data.items() if k != "requetes"}, allowed | declared)
    allowed.update(declared)


def unique(values, label):
    items = list(values)
    require(len(items) == len(set(items)), f"{label} : doublon")
    return set(items)


def check_delivery(name, data):
    """Un message d'échec peut lui-même satisfaire le schéma de sortie."""
    if isinstance(data, dict):
        for value in data.values():
            check_delivery(name, value)
    elif isinstance(data, list):
        for value in data:
            check_delivery(name, value)
    elif isinstance(data, str):
        failure = re.search(
            r"statut bloquant pour l.assemblage|rapport non valide.{0,80}suspendu|"
            r"(?:lecture (?:locale|des sources|des manifestes)|commandes? de lecture|"
            r"acces (?:aux fichiers|au depot|aux manifestes|aux entrees)).{0,110}"
            r"(?:bloqu|refus|rejet|impossible|interdit)|"
            r"(?:refus|rejet|bloqu|impossible).{0,60}(?:commandes? de lecture|lecture des sources|"
            r"lire (?:les (?:manifestes|fichiers|entrees)|le depot))|"
            r"(?:manifestes|entrees du repertoire|_input_audit\.json|matrice-dependances\.json)"
            r".{0,130}inaccessibles?",
            normalize(" ".join(data.split())),
        )
        if failure:
            raise ValueError(f"{name} : livrable non produit, accès aux entrées en échec ({failure[0]})")


def check_matrix(matrix, audit):
    variants = audit["variantes"]
    for key in ("conflits", "synergies"):
        for pair in matrix[key]:
            for side in ("a", "b"):
                vid = pair["variante_" + side]
                require(vid in variants and variants[vid]["theme_id"] == pair["theme_" + side],
                        f"{key} : variante incompatible avec son thème {vid}")
            require(pair["theme_a"] != pair["theme_b"], f"{key} intra-thème")
    for row in matrix["goulots_ressources"]:
        themes = unique(row["themes_en_competition"], "Goulot")
        require(themes <= set(audit["themes"]) and all(
            v in variants and variants[v]["theme_id"] in themes for v in row["variantes_concernees"]
        ), f"Goulot invalide : {row['ressource']}")
    expected = {d["id"]: d for d in audit["dependances_bloquantes"]}
    domains = domains_for(audit)
    got = unique((d["id"] for d in matrix["dependances_bloquantes"]), "Dépendances")
    require(got == set(expected), f"Dépendances manquantes ou inconnues : {sorted(got ^ set(expected))}")
    for dep in matrix["dependances_bloquantes"]:
        target = expected[dep["id"]]["theme_cible"]
        classified = unique(dep["compatibles"] + dep["sous_conditions"] + dep["incompatibles"], dep["id"])
        require(classified == set(domains[target]),
                f"{dep['id']} : classement incomplet ou hors cible pour {target}")
        if dep["sous_conditions"]:
            for key in ("avant_execution", "si_echec"):
                require(normalize(dep[key].strip()) not in ("", "-", "aucun", "sans objet", "neant", "n/a"),
                        f"{dep['id']} : clause manquante ({key})")


def check_macro(macro, audit):
    unique((q.strip().casefold() for q in macro["requetes"]), "Requêtes déclarées")
    for source in macro["sources"]:
        direct_url(source["url"])
    unique((row["id"] for row in macro["corrections"]), "Corrections macro")
    seen = set()
    for row in macro["corrections"]:
        ids = row["variantes_requises"]
        require(set(ids) <= audit["variantes"].keys(), f"{row['id']} : variante inconnue")
        unique((audit["variantes"][i]["theme_id"] for i in ids), row["id"])
        require(row["motif"] != "double_compte" or len(ids) >= 2,
                f"{row['id']} : double compte sans paire")
        deltas = tuple(row["delta_" + k][l] for k in FLOWS for l in LEVELS)
        signature = (frozenset(ids), row["motif"], deltas)
        require(any(deltas) and signature not in seen, f"{row['id']} : correction nulle ou répétée")
        seen.add(signature)


def consolidate(program, audit, matrix, macro):
    """Recalcul exclusivement depuis les manifests et les règles cumulatives applicables."""
    pid = program["id"]
    choices = program["choix"]
    themes = unique((c["theme_id"] for c in choices), pid)
    require(themes == set(audit["themes"]), f"{pid} : 18 thèmes officiels requis")
    selected = set()
    for row in choices:
        vid = row["variante_id"]
        require(audit["variantes"].get(vid, {}).get("theme_id") == row["theme_id"],
                f"{pid} : {vid} hors du thème {row['theme_id']}")
        selected.add(vid)
    for conflict in matrix["conflits"]:
        pair = {conflict["variante_a"], conflict["variante_b"]}
        require(conflict["severite"] != "bloquant" or not pair <= selected,
                f"{pid} : conflit bloquant {sorted(pair)}")
    # Vérification directe, indépendante du solveur qui fournit les sélections témoins.
    by_theme = {row["theme_id"]: row["variante_id"] for row in choices}
    rules = {r["id"]: r for r in matrix["dependances_bloquantes"]}
    prerequisites = []
    for dep in audit["dependances_bloquantes"]:
        if dep["variante"] in selected:
            rule = rules[dep["id"]]
            target = by_theme[dep["theme_cible"]]
            require(target not in rule["incompatibles"] and
                    (target in rule["compatibles"] or target in rule["sous_conditions"]),
                    f"{pid} : {dep['id']} incompatible ({dep['variante']} vers {target})")
            if target in rule["sous_conditions"]:
                item = dict(id=dep["id"], variante=dep["variante"], variante_cible=target,
                            condition=dep["condition"], avant_execution=rule["avant_execution"],
                            si_echec=rule["si_echec"])
                if "simulation" in macro:
                    rank = macro["simulation"]["priorites"][dep["id"]]
                    critical = rank["criticite"] == "critique_an1"
                    fields = {"criticite", "intitule", "motif_priorite"} if critical else {"criticite"}
                    require(set(rank) == fields, f"{dep['id']} : classement ou justification incorrecte")
                    item.update(rank)
                prerequisites.append(item)
    active = [r for r in macro["corrections"] if set(r["variantes_requises"]) <= selected]
    flows = {}
    for k in FLOWS:
        flows[k] = {
            l: sum(audit["variantes"][v]["budget"][k][l] for v in sorted(selected))
            + sum(row["delta_" + k][l] for row in active) for l in LEVELS
        }
    return {"corrections_appliquees": [r["id"] for r in active], "budget": budget(flows),
            "conditions_suspensives": prerequisites}


def check_programs(data, audit, matrix, macro, *, enrich=False):
    programs = data["programmes"]
    unique((p["id"] for p in programs), "Identifiants des programmes")
    unique((p["nom"] for p in programs), "Noms des programmes")
    unique((frozenset(c["variante_id"] for c in p["choix"]) for p in programs), "Sélections")
    for program in programs:
        pid = program["id"]
        require([a["an"] for a in program["calendrier"]] == [1, 2, 3, 4, 5],
                f"{pid} : calendrier An 1 à An 5 requis")
        expected = consolidate(program, audit, matrix, macro)
        if enrich:
            program.update(expected)
        for key, value in expected.items():
            require(program[key] == value, f"{pid} : {key} incohérent, attendu {str(value)[:500]}")
        if "simulation" in macro:
            count = sum(x["criticite"] == "critique_an1" for x in expected["conditions_suspensives"])
            require(5 <= count <= 8 and "simulation" in program
                    and all("dette_cible_h_pct" in y for y in program["calendrier"]),
                    f"{pid} : priorités ou trajectoire manquantes")
        else:
            require("simulation" not in program, f"{pid} : simulation sans hypothèses")
    if "simulation" in macro:
        ids = unique((g["id"] for p in programs for g in p["conditions_suspensives"]), "Conditions")
        require(ids == set(macro["simulation"]["priorites"]), "Conditions sans sélection")


def annex(scenarios):
    lines = [ANNEX, "", CONVENTION]
    gates = {}
    for p in scenarios["programmes"]:
        lines += ["", f"### {p['nom']} ({p['id']})", "",
                  "| Thème | Variante | Ajustement |", "|---|---|---|"]
        for choice in p["choix"]:
            note = " ".join(choice["ajustement"].splitlines()).replace("|", "&#124;")
            lines.append(f"| {choice['theme_id']} | {choice['variante_id']} | {note} |")
        lines += ["", "Corrections appliquées — " + (", ".join(p["corrections_appliquees"]) or "aucune"),
                  "", "| Md€ 2026/an | Min | Central | Max |", "|---|---:|---:|---:|"]
        for k, label in zip((*FLOWS, "solde_net"), ("Dépenses", "Recettes", "Solde net")):
            values = [format(p["budget"][k][l], "f").replace(".", ",") for l in LEVELS]
            lines.append(f"| {label} | " + " | ".join(values) + " |")
        for gate in p["conditions_suspensives"]:
            gates[gate["id"]] = gate
        if p["conditions_suspensives"]:
            lines += ["", "Ces montants supposent la levée des conditions suivantes avant engagement.",
                      "", ", ".join(g["id"] for g in p["conditions_suspensives"])]
    if gates:
        lines += ["", "### Conditions à lever avant exécution", "",
                  "Chaque programme reste soumis aux conditions citées sous son tableau. "
                  "Les recettes associées restent conditionnelles jusqu’à vérification."]
        for key, gate in sorted(gates.items()):
            level = " · " + gate["criticite"] if "criticite" in gate else ""
            lines += ["", f"#### {key} · {gate['variante']}{level}", "", gate["condition"],
                      "", gate["avant_execution"], "", "**En cas d’échec** — " + gate["si_echec"]]
    return "\n".join(lines).rstrip()


def check_review(review, scenarios, final):
    ids = {p["id"] for p in scenarios["programmes"]}
    require(unique((a["programme_id"] for a in review["analyses"]), REVIEW) == ids,
            "Programmes non couverts par la critique")
    unique((i["id"] for i in review["blocking_issues"] + review["warnings"]), "Critique")
    if final:
        resolved = unique((r["issue_id"] for r in review["resolutions"]), "Résolutions")
        require(resolved == {i["id"] for i in review["blocking_issues"]},
                "Bloquants non corrigés ou résolutions sans objet")


def check_book(body, scenarios):
    head, marker, tail = body.strip().partition(ANNEX)
    require(head.strip() and marker and marker + tail == annex(scenarios),
            "Corps des scénarios absent ou annexe Markdown divergente")


def _corpus_audit_view(doc):
    """Compare uniquement les empreintes et données du corpus (indépendant de governance/execution)."""
    return {
        "sources_sha256": doc["sources_sha256"],
        "corpus_sha256": (doc.get("empreintes") or {}).get("corpus_sha256"),
        "themes": doc["themes"],
        "nb_themes": doc["nb_themes"],
        "nb_variantes": doc["nb_variantes"],
        "variantes": doc["variantes"],
        "dependances_bloquantes": doc["dependances_bloquantes"],
        "references_sans_url": doc["references_sans_url"],
        "assiettes_partagees": doc["assiettes_partagees"],
    }


def check(directory=OUT, *, final=True):
    sources = set()
    audit = build_audit(source_urls=sources)
    allowed = source_links(sources)
    stored = read_json(directory / AUDIT)
    require(_corpus_audit_view(stored) == _corpus_audit_view(audit), "Audit périmé ou altéré (corpus modifié)")
    data = {}
    for name in OUTPUTS if final else OUTPUTS[:-1]:
        path = directory / name
        if name in PUBLISHED:
            data[name] = read_json(path)
            validate(PUBLISHED[name], data[name], name)
        else:
            data[name] = path.read_text(encoding="utf-8-sig").strip()
            require(data[name], f"{name} vide")
        check_delivery(name, data[name])
        check_document_urls(name, data[name], allowed)
    check_urls(audit)
    check_matrix(data[MATRIX], audit)
    check_macro(data[MACRO], audit)
    check_programs(data[SCENARIOS], audit, data[MATRIX], data[MACRO])
    check_book(data[BOOK], data[SCENARIOS])
    if (directory / bridge.BRIDGE).is_file():
        bridge.check(directory, audit, data[MACRO], data[SCENARIOS], data[COHERENCE])
    if "simulation" in data[MACRO]:
        inputs = read_json(directory / bridge.BRIDGE)
        simulator.verify(audit, data[MACRO], data[SCENARIOS], inputs)
        programmes = data[SCENARIOS]["programmes"]
        resultat = arbitrages.calculer(programmes, data[MACRO])
        require(data[MACRO]["simulation"].get("arbitrages_complementaires") == resultat,
                "Arbitrages complémentaires périmés")
        require(data[BOOK].count(arbitrages.TITLE) == 1 and arbitrages.rendre(resultat) in data[BOOK],
                "Arbitrages complémentaires absents ou divergents")
        decisions = replis.calculer(resultat, data[MACRO])
        require(data[MACRO]["simulation"].get("replis_complementaires") == decisions
                and data[BOOK].count(replis.rendre(decisions)) == 1,
                "Incidences et replis absents ou divergents")
        macro_tables.verify(directory, audit, data[MACRO], data[SCENARIOS],
                            data[COHERENCE], data[BOOK])
        check_document_urls(macro_tables.REGISTER,
                            (directory / macro_tables.REGISTER).read_text(encoding="utf-8-sig"), allowed)
    if final:
        check_review(data[REVIEW], data[SCENARIOS], True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--avant-critique", action="store_true", help="Contrôle de fin d'étape 3")
    args = parser.parse_args()
    ensure_dependencies()
    try:
        check(final=not args.avant_critique)
    except (OSError, ValueError, TypeError, KeyError, ArithmeticError) as exc:
        print(f"Échec du contrôle : {exc}", file=sys.stderr)
        return 1
    print("OK : 4 programmes de 18 thèmes, compatibilité, budgets et URL contrôlés.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
