#!/usr/bin/env python3
"""Inventaire déterministe de l'Étape 2. Aucune lecture des dossiers ou notes."""

from __future__ import annotations

import hashlib
import json
import os
import re
import sys
import tempfile
import unicodedata
from collections import defaultdict
from decimal import Decimal
from pathlib import Path

if __package__:
    from .dependency_registry import load_registry, resolve_dependencies
else:
    from dependency_registry import load_registry, resolve_dependencies

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "synthese"
AUDIT = "_input_audit.json"
LEVELS = ("min", "central", "max")
FLOWS = ("depenses", "recettes")
CONVENTION = (
    "Md€ constants 2026/an à 5 ans. Solde central = recettes − dépenses. "
    "Bornes croisées calculées = Rmin − Dmax et Rmax − Dmin, hors corrélations. "
    "Les mentions comptables ne valent pas certification du périmètre SEC 2010."
)

GOVERNANCE_FILES = (
    "AGENTS.md",
    "ROADMAP.md",
    "politique/protocole_v3.json",
    "schemas/manifest.schema.json",
    "schemas/alignement_politique.schema.json",
)

EXECUTION_FILES = (
    "uv.lock",
    "config/codex_routing.json",
    "scripts/codex_worker.py",
    "scripts/audit_manifests.py",
    "scripts/check_synthese.py",
    "scripts/validate_manifests.py",
    "scripts/validate_politique.py",
    "scripts/migrate_politique_v3_r2.py",
    "scripts/partition_r4.py",
    "scripts/synthese_constraints.py",
    "scripts/dependency_registry.py",
    "scripts/porte_juridique.py",
    "scripts/run_synthese.py",
    "scripts/passage_budgetaire.py",
    "scripts/simulate_macro_trajectories.py",
    "scripts/arbitrages_macro.py",
    "scripts/replis_macro.py",
    "scripts/macro_tables.py",
    "scripts/publish_macro.py",
    "scripts/aggregate_audit.py",
    "scripts/audit_deterministe.py",
    "scripts/update_ventilation_bridge.py",
    "web/scripts/build_data.py",
    "web/scripts/political_data.py",
    "web/scripts/verify_build_env.py",
    "web/scripts/build-cloudflare.sh",
    ".agents/agents/auditeur-interdependances.md",
    ".agents/agents/economiste-macro.md",
    ".agents/agents/assembleur-programmes.md",
    ".agents/agents/avocat-du-diable.md",
    ".agents/agents/architecte-variantes.md",
    ".agents/agents/redacteur-schema.md",
    ".agents/agents/analyste-alignement.md",
    ".agents/agents/collecteur-programme.md",
)

PUBLICATION_FILES = (
    "synthese/matrice-dependances.json",
    "synthese/rapport-interdependances.md",
    "synthese/modele-macro.json",
    "synthese/coherence-budgetaire.md",
    "synthese/scenarios-globaux.json",
    "synthese/scenarios-globaux.md",
    "synthese/critique-finale.json",
    "synthese/ventilation-programmes.json",
    "synthese/registre-financement.md",
)


def _hash_normalized_file(path: Path) -> str:
    data = path.read_bytes().replace(b"\r\n", b"\n")
    return hashlib.sha256(data).hexdigest()


def _group_sha256(root: Path, rel_paths: list[str] | tuple[str, ...]) -> tuple[str, dict[str, str]]:
    per_file = {}
    for rel in rel_paths:
        p = root / rel
        if p.is_file():
            per_file[rel] = _hash_normalized_file(p)
        else:
            per_file[rel] = "ABSENT"
    digest = hashlib.sha256(
        json.dumps(per_file, sort_keys=True, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
    ).hexdigest()
    return digest, per_file


def compute_fingerprints(root: Path = ROOT, theme_ids: list[str] | None = None) -> dict:
    """Calcule les 4 empreintes disjointes (corpus, governance, execution, publication) et leurs listes exhaustives."""
    if theme_ids is None:
        tax = loads((root / "themes/taxonomy.json").read_text(encoding="utf-8-sig"))
        theme_ids = [t["id"] for t in tax["themes"]]
    corpus_files = [
        "themes/taxonomy.json",
        *(f"themes/{tid}/manifest.json" for tid in theme_ids),
        "synthese/registre-dependances.json",
    ]
    corpus_sha, _ = _group_sha256(root, corpus_files)
    gov_sha, _ = _group_sha256(root, GOVERNANCE_FILES)
    exec_sha, _ = _group_sha256(root, EXECUTION_FILES)
    pub_sha, _ = _group_sha256(root, PUBLICATION_FILES)
    return {
        "corpus_sha256": corpus_sha,
        "governance_sha256": gov_sha,
        "execution_sha256": exec_sha,
        "publication_sha256": pub_sha,
        "fichiers": {
            "corpus": corpus_files,
            "governance": list(GOVERNANCE_FILES),
            "execution": list(EXECUTION_FILES),
            "publication": list(PUBLICATION_FILES),
        },
    }


def require(condition, message):
    if not condition:
        raise ValueError(message)


def unique_keys(pairs):
    obj = {}
    for key, value in pairs:
        require(key not in obj, f"Clé JSON dupliquée : {key}")
        obj[key] = value
    return obj


def invalid_number(value):
    raise ValueError(f"Nombre JSON invalide : {value}")


def loads(raw):
    return json.loads(raw, parse_float=Decimal, parse_constant=invalid_number,
                      object_pairs_hook=unique_keys)


def read_json(path):
    try:
        return loads(path.read_text(encoding="utf-8-sig"))
    except ValueError as exc:
        raise ValueError(f"{path.name} : {exc}") from exc


def decimal_number(value):
    # Refus de toute perte de précision lors de la sérialisation en nombre JSON.
    if not isinstance(value, Decimal):
        raise TypeError(type(value).__name__)
    number = float(value)
    require(Decimal(str(number)) == value, f"Précision JSON insuffisante : {value}")
    return number


def encode_json(data):
    return (json.dumps(data, indent=2, ensure_ascii=False, allow_nan=False,
                       default=decimal_number) + "\n").encode("utf-8")


def atomic_write(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    f = tempfile.NamedTemporaryFile(dir=path.parent, suffix=".tmp", delete=False)
    tmp = Path(f.name)
    try:
        with f:
            f.write(data)
        os.replace(tmp, path)
    finally:
        tmp.unlink(missing_ok=True)


def budget(flows):
    d, r = (flows[k] for k in FLOWS)
    for k, row in flows.items():
        values = [row[level] for level in LEVELS]
        require(all(type(v) in (int, Decimal) for v in values), f"{k} non numérique")
        require(values == sorted(values), f"Bornes incohérentes : {k} {values}")
    return {**flows, "solde_net": {
        level: r[level] - d[other] for level, other in zip(LEVELS, reversed(LEVELS))
    }}


# Repères lexicaux larges. Un rapprochement peut aussi concerner une assiette
# explicitement exclue, une recette négative ou un gage seulement conditionnel.
BASES = {
    "IR et hauts revenus": r"\bir(pp)?\b|impot sur (?:le )?revenu|hauts revenus|revenu fiscal",
    "salaires et cotisations": r"masse salariale|(?:contribution|cotisation)s? patronales?|heures supplementaires|salaires bruts",
    "TVA": r"\btva\b|valeur ajoutee",
    "foncier et mutations": r"foncier|terrains nus|\bdmto\b|plus.values immobilieres",
    "hébergement touristique": r"nuitees?|taxe de sejour|hebergement touristique|meubles de tourisme",
    "rénovation énergétique": r"maprimerenov|\bmpr\b|\bcee\b|renovation (?:energetique|thermique)",
    "recherche et industrie": r"\bcir\b|\bc3iv\b|credit d.impot recherche",
    "eau": r"redevance.{0,65}(?:eau|hydri|pollution)|prelevements? d.eau",
    "carbone et énergie": r"accise.{0,60}(?:gaz|electric|carbone)|\bets.?2\b|taxe carbone|\bticpe\b",
    "transport routier": r"gazole|poids lourds|malus|carburants?",
    "achats et productivité": r"economies? d.achat|gains? (?:d.achat|de productivite)|commande publique",
    "crédits existants": r"redeploiement|extinction de.{0,40}conventions|annulation de credits",
    "financements UE": r"fonds europeen|credits europeens|budget europeen|cofinancement europeen|\bfeder\b|\bpac\b",
}


def normalize(text):
    return "".join(c for c in unicodedata.normalize("NFKD", text.lower())
                   if not unicodedata.combining(c))


def accounting(hypothesis):
    text = normalize(hypothesis)
    markers = {
        "SEC 2010": r"\bsec(?:\s*2010)?\b|\bb\.?9\b",
        "trésorerie / besoin de financement": r"tresorerie|besoin[s]? de financement|decaissement|tirages? (?:sur|de)",
        "opérations financières / hors solde": r"hors (?:solde|deficit)|operations? financieres?|actifs? financiers?",
    }
    return [label for label, pattern in markers.items() if re.search(pattern, text)]


def build_audit(root=ROOT, *, source_urls=None):
    digests = {}
    missing = []

    def references(tid, path, rows):
        for i, row in enumerate(rows):
            url = row.get("url")
            if not url:
                missing.append({"theme_id": tid, "champ": f"{path}[{i}]",
                                "source": row.get("source")})
            elif source_urls is not None:
                source_urls.add(url)

    def source(name):
        data = (root / name).read_bytes().replace(b"\r\n", b"\n")
        digests[name] = hashlib.sha256(data).hexdigest()
        return data.decode("utf-8-sig")

    require((root / "AGENTS.md").read_text(encoding="utf-8-sig").strip(), "AGENTS.md vide")
    themes = loads(source("themes/taxonomy.json"))["themes"]
    ids = [t["id"] for t in themes]
    require(len(ids) == len(set(ids)) == 18, "18 thèmes distincts requis")
    found = {p.parent.name for p in (root / "themes").glob("*/manifest.json")}
    require(found == set(ids), f"Manifests manquants ou inattendus : {sorted(found ^ set(ids))}")
    manifests = {}
    variants, matches = {}, defaultdict(list)
    for theme in themes:
        tid = theme["id"]
        require(set(theme["liens_prioritaires"]) <= set(ids) - {tid}, f"{tid} : liens invalides")
        manifest = loads(source(f"themes/{tid}/manifest.json"))
        require(manifest["theme_id"] == tid, f"{tid} : theme_id incohérent")
        require(4 <= len(manifest["variantes"]) <= 6, f"{tid} : 4 à 6 variantes requises")
        manifests[tid] = manifest
        references(tid, "diagnostic_france.chiffres_cles", manifest["diagnostic_france"]["chiffres_cles"])
        for v in manifest["variantes"]:
            vid = v["id"]
            require(isinstance(vid, str) and vid.strip() and vid not in variants,
                    f"{tid} : ID de variante vide ou dupliqué {vid}")
            references(tid, f"{vid}.benchmarks_references", v["benchmarks_references"])
            for key, field in (("dependances_entrantes", "theme_cible"),
                               ("effets_de_bord_sortants", "theme_affecte")):
                for link in v[key]:
                    target = link[field]
                    require(target in ids and target != tid, f"{vid} : {field} invalide {target}")
            b = v["impact_budgetaire_annuel_mdeur"]
            amounts = budget({k: {l: b[f"{k}_{l}"] for l in LEVELS} for k in FLOWS})
            require(type(b["solde_net_central"]) in (int, Decimal)
                    and b["solde_net_central"] == amounts["solde_net"]["central"],
                    f"{vid} : solde central incohérent")
            hypothesis = b["hypothese_chiffrage"]
            mechanisms = v["mecanismes_concrets"]
            variants[vid] = {
                "theme_id": tid, "nom": v["nom"], "axe": v["axe_strategique"],
                "budget": amounts, "type_depense": b["type_depense"],
                "horizon_effet": b["horizon_effet"], "niveau_confiance": b["niveau_confiance"],
                "mentions_comptables": accounting(hypothesis) or ["non renseigné"],
                "hypothese_chiffrage": hypothesis,
                "mecanismes": [m["nom"] for m in mechanisms],
            }
            fields = {"hypothese_chiffrage": hypothesis}
            fields.update({f"mecanismes_concrets[{i}]": m["nom"] + " " + m["description"]
                           for i, m in enumerate(mechanisms)})
            for field, text in fields.items():
                normalized = normalize(text)
                for base, pattern in BASES.items():
                    if match := re.search(pattern, normalized):
                        matches[base].append({"theme_id": tid, "variante": vid,
                                              "champ": field, "indice": match.group()})

    # Contrôle global des plafonds de parcimonie V3 (AGENTS.md § 4)
    counts_by_theme = [len(m["variantes"]) for m in manifests.values()]
    require(72 <= len(variants) <= 81, f"Plafond V3 violé : {len(variants)} variantes (bornes 72..81)")
    require(sum(c > 4 for c in counts_by_theme) <= 7, "Plafond V3 violé : au plus 7 thèmes au-delà de 4 variantes")
    require(sum(c == 6 for c in counts_by_theme) <= 2, "Plafond V3 violé : au plus 2 thèmes à 6 variantes")

    # Résolution déterministe R6 via le registre persistant (jamais de numérotation séquentielle locale).
    source("synthese/registre-dependances.json")
    registry = load_registry(root)
    resolved_deps, _ = resolve_dependencies(manifests, registry, allow_append=False)
    deps = [
        {"id": d["id"], "cle_metier": d["cle_metier"], "variante": d["variante"],
         "theme_cible": d["theme_cible"], "condition": d["condition"]}
        for d in resolved_deps
    ]
    shared = [{"assiette_ou_gage": base, "occurrences": hits}
              for base, hits in sorted(matches.items()) if len({h["theme_id"] for h in hits}) > 1]
    empreintes = compute_fingerprints(root, ids)
    return {
        "sources_sha256": digests,
        "empreintes": empreintes,
        "convention": CONVENTION, "themes": ids,
        "nb_themes": len(ids), "nb_variantes": len(variants), "variantes": variants,
        "dependances_bloquantes": deps,
        "references_sans_url": missing,
        "pre_detection": "Indices lexicaux interthèmes à instruire, aucune déduction automatique.",
        "assiettes_partagees": shared,
    }


def main():
    try:
        audit = build_audit()
        atomic_write(OUT / AUDIT, encode_json(audit))
        print(f"synthese/{AUDIT} : {audit['nb_themes']} thèmes, {audit['nb_variantes']} variantes, "
              f"{len(audit['dependances_bloquantes'])} dépendances bloquantes, "
              f"{len(audit['assiettes_partagees'])} familles à vérifier, "
              f"{len(audit['references_sans_url'])} références sans URL.")
        return 0
    except (OSError, ValueError, TypeError, KeyError, ArithmeticError) as exc:
        print(f"Échec de l'audit : {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
