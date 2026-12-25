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


FEASIBILITY_STATES = (
    "compatibilite_structurelle",
    "faisabilite_sous_conditions_explicites",
    "conditions_conjointement_irrealisables",
    "impossibilite_demontree",
)


def _strict_exclusions(audit, matrix, *, allow_conditional: bool):
    """Construit la table d'exclusions binaire. Si allow_conditional=False,
    toute cible `sous_conditions` est également interdite (recherche de compatibilité structurelle pure)."""
    domains = domains_for(audit)
    veto = {v: defaultdict(list) for v in audit["variantes"]}

    def forbid(v, w, reason):
        veto[v][w].append(reason)
        veto[w][v].append(reason)

    for i, pair in enumerate(matrix.get("conflits", []), 1):
        if pair["severite"] == "bloquant":
            forbid(pair["variante_a"], pair["variante_b"], f"conflits[{i-1}]")
    rules = {row["id"]: row for row in matrix.get("dependances_bloquantes", [])}
    for dep in audit.get("dependances_bloquantes", []):
        rule = rules[dep["id"]]
        allowed = set(rule["compatibles"])
        if allow_conditional:
            allowed |= set(rule.get("sous_conditions", []))
        for w in domains[dep["theme_cible"]]:
            if w not in allowed:
                forbid(dep["variante"], w, dep["id"])
    return veto


def classify_feasibility(
    audit,
    matrix,
    *,
    resource_caps: dict[str, int] | None = None,
    deadline_conflicts: list[tuple[str, str, str]] | None = None,
    node_budget: int | None = None,
):
    """Classifie exactement la faisabilité d'un espace de sélection en 4 états (R6).

    Méthode sound et indépendante de l'ordre d'énumération (3 recherches exactes avec
    élagage en cours de backtracking sur ressources et échéances) :
    1. Recherche exacte SANS `sous_conditions` + AVEC contraintes conjointes (ressources/échéances)
       -> si un témoin existe : `compatibilite_structurelle`.
    2. Recherche exacte AVEC `sous_conditions` + AVEC contraintes conjointes
       -> si un témoin existe : `faisabilite_sous_conditions_explicites`.
    3. Recherche exacte AVEC `sous_conditions` + SANS contraintes conjointes
       -> si un témoin existe : `conditions_conjointement_irrealisables` ;
       -> sinon : `impossibilite_demontree`.
    Si `node_budget` est explicitement borné et épuisé avant preuve d'insatisfaisabilité,
    retourne `indetermine_budget_recherche` sans jamais déclarer faussement l'impossibilité.
    """
    rules = {row["id"]: row for row in matrix.get("dependances_bloquantes", [])}
    deps_by_var = defaultdict(list)
    for dep in audit.get("dependances_bloquantes", []):
        deps_by_var[dep["variante"]].append(dep)

    bottlenecks = matrix.get("goulots_ressources", [])
    caps = resource_caps or {}
    deadlines = deadline_conflicts or []

    # Pré-indexer les contraintes conjointes pour un élagage incrémental O(1) en backtracking
    cap_groups = [
        (g["ressource"], frozenset(g["variantes_concernees"]), caps[g["ressource"]])
        for g in bottlenecks
        if g["ressource"] in caps
    ]
    deadline_pairs = defaultdict(list)
    for va, vb, reason in deadlines:
        deadline_pairs[va].append((vb, reason))
        deadline_pairs[vb].append((va, reason))

    def active_conditions(selection_list):
        by_theme = {audit["variantes"][v]["theme_id"]: v for v in selection_list}
        conds = []
        for v in selection_list:
            for dep in deps_by_var.get(v, []):
                rule = rules.get(dep["id"])
                if rule and by_theme.get(dep["theme_cible"]) in rule.get("sous_conditions", []):
                    conds.append(dep["id"])
        return sorted(set(conds))

    def find_witness(*, allow_conditional: bool, enforce_joint: bool):
        initial = domains_for(audit)
        veto = _strict_exclusions(audit, matrix, allow_conditional=allow_conditional)
        if enforce_joint:
            # Les conflits d'échéance par paire agissent comme exclusions symétriques exactes
            for va, pairs in deadline_pairs.items():
                if va in veto:
                    for vb, reason in pairs:
                        if vb in veto:
                            veto[va][vb].append(f"echeance:{reason}")
        causes = {}
        domains = propagate(initial, veto, causes)
        if not all(domains.values()):
            return None, False, causes

        visited = [0]
        exhausted = [False]

        def joint_ok(chosen_vals, candidate):
            if not enforce_joint:
                return True
            for _, group, cap in cap_groups:
                if candidate in group:
                    used = 1 + sum(1 for x in chosen_vals if x in group)
                    if used > cap:
                        return False
            return True

        def search(remaining, chosen):
            if node_budget is not None and visited[0] >= node_budget:
                exhausted[0] = True
                return None
            visited[0] += 1
            if not remaining:
                return [chosen[t] for t in domains]
            tid = min(remaining, key=lambda t: (
                len(remaining[t]), -sum(len(veto[v]) for v in remaining[t]), t))
            chosen_vals = chosen.values()
            for v in remaining[tid]:
                if not joint_ok(chosen_vals, v):
                    continue
                rest = {t: [w for w in opts if w not in veto[v]]
                        for t, opts in remaining.items() if t != tid}
                if all(rest.values()):
                    rest = propagate(rest, veto)
                    if all(rest.values()):
                        sol = search(rest, {**chosen, tid: v})
                        if sol is not None:
                            return sol
                        if exhausted[0]:
                            return None
            return None

        witness = search(domains, {})
        return witness, exhausted[0], causes

    # 1. Compatibilité structurelle pure (sans sous_conditions, ressources & échéances respectées)
    w_struct, exh1, _ = find_witness(allow_conditional=False, enforce_joint=True)
    if w_struct is not None:
        return {
            "etat": "compatibilite_structurelle",
            "temoin": w_struct,
            "conditions_actives": [],
            "motifs": {},
        }

    # 2. Faisabilité sous conditions explicites (ressources & échéances respectées)
    w_cond, exh2, _ = find_witness(allow_conditional=True, enforce_joint=True)
    if w_cond is not None:
        conds = active_conditions(w_cond)
        if not conds:
            # Un témoin sans aucune condition active établit la compatibilité structurelle pure
            # même si la recherche 1 avait atteint son budget de nœuds (B6).
            return {
                "etat": "compatibilite_structurelle",
                "temoin": w_cond,
                "conditions_actives": [],
                "motifs": {},
            }
        if exh1:
            # L'absence de solution structurelle pure n'ayant pas été démontrée (exh1=True),
            # on refuse d'affirmer un verdict purement conditionnel (B6).
            return {
                "etat": "indetermine_budget_recherche",
                "temoin": w_cond,
                "conditions_actives": conds,
                "motifs": {
                    "budget_noeuds_epuise": node_budget,
                    "phase": "recherche_structurelle_incomplete",
                },
            }
        return {
            "etat": "faisabilite_sous_conditions_explicites",
            "temoin": w_cond,
            "conditions_actives": conds,
            "motifs": {},
        }

    if exh1 or exh2:
        return {
            "etat": "indetermine_budget_recherche",
            "temoin": None,
            "conditions_actives": [],
            "motifs": {"budget_noeuds_epuise": node_budget},
        }

    # 3. Distinction exacte entre irréalisabilité conjointe et impossibilité structurelle démontrée
    w_unconstrained, exh3, causes3 = find_witness(allow_conditional=True, enforce_joint=False)
    if w_unconstrained is not None:
        return {
            "etat": "conditions_conjointement_irrealisables",
            "temoin": w_unconstrained,
            "conditions_actives": active_conditions(w_unconstrained),
            "motifs": {
                "resource_caps": dict(caps),
                "deadline_conflicts_count": len(deadlines),
            },
        }

    if exh3:
        return {
            "etat": "indetermine_budget_recherche",
            "temoin": None,
            "conditions_actives": [],
            "motifs": {"budget_noeuds_epuise": node_budget},
        }

    return {
        "etat": "impossibilite_demontree",
        "temoin": None,
        "conditions_actives": [],
        "motifs": {"eliminations": causes3},
    }

