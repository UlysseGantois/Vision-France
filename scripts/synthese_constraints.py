"""Sélection discrète des variantes. Aucune inférence politique à partir du texte."""

from __future__ import annotations

from collections import Counter, defaultdict


def domains_for(audit):
    domains = {tid: [] for tid in audit["themes"]}
    for vid, row in audit["variantes"].items():
        domains[row["theme_id"]].append(vid)
    return domains


def exclusions(audit, matrix):
    """Traduire X => Y dans S en paires interdites, dans les deux sens.

    Les anciennes matrices peuvent être diagnostiquées telles quelles. Aucune
    cible manquante n'est jamais promue en option conditionnelle par défaut.
    """
    domains = domains_for(audit)
    veto = {v: defaultdict(list) for v in audit["variantes"]}

    def forbid(v, w, reason):
        veto[v][w].append(reason)
        veto[w][v].append(reason)

    for i, pair in enumerate(matrix["conflits"], 1):
        if pair["severite"] == "bloquant":
            forbid(pair["variante_a"], pair["variante_b"], f"conflits[{i-1}]")
    rules = {row["id"]: row for row in matrix["dependances_bloquantes"]}
    for dep in audit["dependances_bloquantes"]:
        rule = rules[dep["id"]]
        allowed = set(rule["compatibles"]) | set(rule.get("sous_conditions", []))
        for w in domains[dep["theme_cible"]]:
            if w not in allowed:
                forbid(dep["variante"], w, dep["id"])
    return veto


def propagate(domains, veto, causes=None):
    """Éliminer jusqu'au point fixe les valeurs sans support dans un thème voisin."""
    domains = domains.copy()
    while True:
        removed = {}
        for tid, options in domains.items():
            for v in options:
                if not veto[v]:
                    continue
                for other, values in domains.items():
                    if other != tid and values and all(w in veto[v] for w in values):
                        removed[v] = other
                        break
        if not removed:
            return domains
        if causes is not None:
            for v, other in removed.items():
                causes[v] = {"theme_cible": other,
                             "veto": {w: veto[v][w] for w in domains[other]}}
        domains = {t: [v for v in values if v not in removed] for t, values in domains.items()}
        if not all(domains.values()):
            return domains


class Infeasible(ValueError):
    def __init__(self, number, initial, domains, causes):
        empty = [t for t, options in domains.items() if not options]
        self.details = {"selections": number, "themes_sans_option": empty, "eliminations": causes}
        reasons = []
        for t in empty:
            ids = {str(code) for v, row in causes.items() if v in initial[t]
                   for codes in row["veto"].values() for code in codes}
            reasons.append(f"{t} ({', '.join(sorted(ids))})")
        detail = " / ".join(reasons) or "contraintes croisées, recherche exhaustive"
        super().__init__(f"Matrice incompatible avec quatre programmes : {number} sélection(s). {detail}")


def feasible_domains(audit, matrix):
    """Retirer les options dont l'impossibilité est prouvée avant de solliciter l'assembleur."""
    initial = domains_for(audit)
    veto = exclusions(audit, matrix)
    causes = {}
    domains = propagate(initial, veto, causes)
    if not all(domains.values()):
        raise Infeasible(0, initial, domains, causes)
    return domains, veto, causes


def compatible_selections(audit, matrix, count=8):
    """Retour arrière exhaustif si nécessaire, arrêté dès que count témoins existent."""
    domains, veto, causes = feasible_domains(audit, matrix)
    found, usage = [], Counter()

    def search(remaining, chosen):
        if not remaining:
            ordered = [chosen[t] for t in domains]
            return ordered if ordered not in found else None
        tid = min(remaining, key=lambda t: (
            len(remaining[t]), -sum(len(veto[v]) for v in remaining[t])))
        for v in sorted(remaining[tid], key=usage.__getitem__):
            rest = {t: [w for w in options if w not in veto[v]]
                    for t, options in remaining.items() if t != tid}
            if all(rest.values()):
                rest = propagate(rest, veto)
                if all(rest.values()):
                    solution = search(rest, {**chosen, tid: v})
                    if solution:
                        return solution
        return None

    for _ in range(max(count, 4)):
        selection = search(domains, {})
        if not selection:
            break
        found.append(selection)
        usage.update(selection)
    if len(found) < 4:
        raise Infeasible(len(found), domains_for(audit), domains, causes)
    return found
