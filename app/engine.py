"""Règles de consolidation indépendantes de Streamlit, en arithmétique décimale."""

import re
import unicodedata
from dataclasses import dataclass
from decimal import Decimal
from itertools import combinations
from pathlib import Path
import sys

_SCRIPTS_DIR = str(Path(__file__).resolve().parents[1] / "scripts")
if _SCRIPTS_DIR not in sys.path:
    sys.path.insert(0, _SCRIPTS_DIR)

from dependency_registry import REGISTRY_PATH, load_registry, resolve_dependencies, stable_key

LEVELS = ("min", "central", "max")
FLOWS = ("depenses", "recettes")
IMPACT = "impact_budgetaire_annuel_mdeur"
CONFLICT, TENSION, SYNERGY = "Conflits bloquants", "Tensions et dépendances", "Synergies"
KINDS = (CONFLICT, TENSION, SYNERGY)
MOTIVES = {
    "double_compte": "Double compte",
    "deja_vote": "Déjà voté",
    "perimetre_sec": "Périmètre SEC",
}
CONVENTION = (
    "Md€ constants 2026/an à 5 ans. Solde = recettes − dépenses. "
    "Bornes croisées prudentes Rmin − Dmax et Rmax − Dmin, hors corrélations. "
    "Le solde ne vaut pas certification SEC 2010 et ne mesure pas le besoin de trésorerie."
)


def choices(program: dict) -> dict[str, str]:
    return {row["theme_id"]: row["variante_id"] for row in program["choix"]}


def budget(depenses: dict, recettes: dict) -> dict:
    """Même croisement que scripts/audit_manifests.py, y compris si un flux est négatif."""
    for flow in (depenses, recettes):
        if not flow["min"] <= flow["central"] <= flow["max"]:
            raise ValueError(f"Bornes incohérentes pour {flow}")
    return {
        "depenses": depenses,
        "recettes": recettes,
        "solde_net": {
            level: recettes[level] - depenses[opposite]
            for level, opposite in zip(LEVELS, reversed(LEVELS))
        },
    }


def variant_budget(variant: dict) -> dict:
    b = variant[IMPACT]
    return budget(**{k: {l: b[f"{k}_{l}"] for l in LEVELS} for k in FLOWS})


def accounting(variant: dict) -> list[str]:
    """Indices lexicaux, sans imputer les montants de prêts au solde."""
    text = variant[IMPACT].get("hypothese_chiffrage", "")
    text = "".join(c for c in unicodedata.normalize("NFKD", text.lower())
                   if not unicodedata.combining(c))
    patterns = {
        "SEC 2010": r"\bsec(?:\s*2010)?\b|\bb\.?9\b",
        "Trésorerie": r"tresorerie|besoins? de financement|decaissement|tirages? (?:sur|de)",
        "Hors solde": r"hors[- ](?:solde|deficit)|operations? financieres?|actifs? financiers?",
        "Prêts ou garanties": r"\b(?:prets?|garanti\w*|avances? remboursables?)\b",
    }
    return [label for label, pattern in patterns.items() if re.search(pattern, text)]


@dataclass(frozen=True)
class Edge:
    left: str
    right: str
    a: str
    b: str  # Vide si le manifeste vise le thème entier.
    kind: str
    origin: str
    detail: str
    resource: str = ""

    @property
    def family(self) -> str:
        if self.origin.startswith("D") and self.origin[1:4].isdigit():
            return "Dépendance bloquante"
        return self.origin

    def active(self, selection: dict) -> bool:
        target = selection.get(self.right)
        return selection.get(self.left) == self.a and bool(target) and (not self.b or target == self.b)


@dataclass
class Result:
    raw: dict
    adjusted: dict
    corrections: list[dict]
    spending: dict
    alerts: dict
    mentions: dict

    def net_change(self, motive: str) -> Decimal:
        """Effet central signé, distinct de la déduction portée sur chaque flux."""
        return sum(
            (r["delta_recettes"]["central"] - r["delta_depenses"]["central"]
             for r in self.corrections if r["motif"] == motive),
            Decimal(0),
        )


class Engine:
    def __init__(
        self,
        manifests: dict,
        matrix: dict,
        model: dict,
        registry: dict | None = None,
        *,
        allow_ephemeral_registry: bool = False,
    ):
        self.manifests = manifests
        self.variants = {}
        self.owner = {}
        self.options = {}
        for tid, manifest in manifests.items():
            self.options[tid] = [v["id"] for v in manifest["variantes"]]
            for v in manifest["variantes"]:
                vid = v["id"]
                if vid in self.owner:
                    raise ValueError(f"Variante en double — {vid}")
                self.variants[vid] = v
                self.owner[vid] = tid
        self.types = sorted({v[IMPACT]["type_depense"] for v in self.variants.values()})
        self.corrections = model.get("corrections", [])
        self.allow_ephemeral_registry = allow_ephemeral_registry
        self.registry = registry if registry is not None else (
            load_registry(REGISTRY_PATH.parents[1]) if REGISTRY_PATH.is_file() else None
        )
        self.required = []
        self.edges = list(dict.fromkeys(self._edges(matrix)))

    def _dependency_code_map(self) -> dict[str, str]:
        """Résout chaque dépendance bloquante strictement via le registre persistant R6.

        Toute dépendance inconnue ou absence de registre lève une erreur en exploitation
        (zéro dérive silencieuse). Le mode éphémère exige `allow_ephemeral_registry=True`.
        """
        has_blocking = any(
            dep.get("criticite") == "bloquante"
            for v in self.variants.values()
            for dep in v.get("dependances_entrantes", [])
        )
        if not has_blocking:
            return {}
        if self.registry is None:
            if not self.allow_ephemeral_registry:
                raise FileNotFoundError(
                    "Registre persistant R6 (synthese/registre-dependances.json) requis en exploitation."
                )
            resolved, _ = resolve_dependencies(
                self.manifests, {"next_id": 1, "dependances": []}, allow_append=True, vague="ephemeral-test"
            )
            return {row["cle_metier"]: row["id"] for row in resolved}
        resolved, _ = resolve_dependencies(
            self.manifests,
            self.registry,
            allow_append=self.allow_ephemeral_registry,
            vague="ephemeral-test",
        )
        return {row["cle_metier"]: row["id"] for row in resolved}

    def _edges(self, matrix: dict):
        for key in ("conflits", "synergies"):
            for row in matrix.get(key, []):
                level = row.get("severite", "")
                kind = SYNERGY if key == "synergies" else TENSION
                if level == "bloquant":
                    kind = CONFLICT
                detail = row["explication"]
                if row.get("piste_arbitrage"):
                    detail += " Arbitrage — " + row["piste_arbitrage"]
                yield Edge(row["theme_a"], row["theme_b"], row["variante_a"], row["variante_b"],
                           kind, f"Matrice · {level or 'synergie'}", detail)

        # Projection par paire pour la carte. Un seul avertissement par ressource dans le bilan.
        for item in matrix.get("goulots_ressources", []):
            for a, b in combinations(item["variantes_concernees"], 2):
                left, right = self.owner[a], self.owner[b]
                if left != right:
                    yield Edge(left, right, a, b, TENSION, "Goulot", item["analyse"], item["ressource"])

        rules = {d["id"]: d for d in matrix.get("dependances_bloquantes", [])}
        dep_codes = self._dependency_code_map()
        for vid, v in self.variants.items():
            tid = self.owner[vid]
            for dep in v.get("dependances_entrantes", []):
                target = dep["theme_cible"]
                condition = dep["condition_requise"]
                if dep["criticite"] != "bloquante":
                    yield Edge(tid, target, vid, "", TENSION, "Dépendance " + dep["criticite"], condition)
                    continue
                ref = dep_codes[stable_key(vid, target, condition, dep.get("dep_id"))]
                self.required.append(Edge(tid, target, vid, "", CONFLICT, ref + " · choix manquant", condition))
                rule = rules.get(ref)
                if not rule:
                    yield Edge(tid, target, vid, "", TENSION, ref + " · non classée", condition)
                    continue
                for other in self.options[target]:
                    if other in rule["incompatibles"] or other not in rule["compatibles"] + rule["sous_conditions"]:
                        yield Edge(tid, target, vid, other, CONFLICT, ref + " · incompatible",
                                   condition + " " + rule["justification"])
                    elif other in rule["sous_conditions"]:
                        detail = (f"{condition} Avant exécution — {rule['avant_execution']} "
                                  f"En cas d’échec — {rule['si_echec']}")
                        yield Edge(tid, target, vid, other, TENSION, ref + " · sous conditions", detail)
            for effect in v.get("effets_de_bord_sortants", []):
                kind = SYNERGY if effect["nature"] == "synergie" else TENSION
                yield Edge(tid, effect["theme_affecte"], vid, "", kind,
                           "Effet · " + effect["nature"].replace("_", " "), effect["description"])

    def alerts(self, selection: dict) -> dict:
        """Une alerte par paire et sévérité, avec le détail des motifs et leur origine."""
        grouped = {kind: {} for kind in KINDS}
        active = [e for e in self.edges if e.active(selection)]
        active.extend(e for e in self.required if selection.get(e.left) == e.a and not selection.get(e.right))
        for edge in active:
            pair = tuple(sorted((edge.left, edge.right)))
            key = edge.resource or pair
            alert = grouped[edge.kind].setdefault(key, {
                "themes": [], "ressource": edge.resource, "motifs": [],
            })
            alert["themes"] = sorted(set(alert["themes"]).union(pair))
            reason = {"origine": edge.origin, "detail": edge.detail}
            if not edge.resource:
                reason["theme_source"] = edge.left
            if reason not in alert["motifs"]:
                alert["motifs"].append(reason)
        return {kind: list(rows.values()) for kind, rows in grouped.items()}

    def calculate(self, selection: dict[str, str]) -> Result:
        for tid, vid in selection.items():
            if self.owner.get(vid) != tid:
                raise ValueError(f"Choix invalide pour {tid} — {vid}")
        selected = set(selection.values())
        variants = [self.variants[v] for v in sorted(selected)]
        active = [r for r in self.corrections if set(r["variantes_requises"]) <= selected]
        raw, adjusted = {}, {}
        for flow in FLOWS:
            raw[flow] = {}
            adjusted[flow] = {}
            for level in LEVELS:
                amount = sum((v[IMPACT][f"{flow}_{level}"] for v in variants), Decimal(0))
                raw[flow][level] = amount
                adjusted[flow][level] = amount + sum(c[f"delta_{flow}"][level] for c in active)

        spending = dict.fromkeys(self.types, Decimal(0))
        for v in variants:
            b = v[IMPACT]
            spending[b["type_depense"]] += b["depenses_central"]
        return Result(budget(**raw), budget(**adjusted), active, spending,
                      self.alerts(selection), {v["id"]: accounting(v) for v in variants})
