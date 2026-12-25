#!/usr/bin/env python3
"""Moteur déterministe de la Porte juridique multi-niveaux (R5).

Implémente :
- Les 12 niveaux normatifs exacts cumulables (art. 54, 55, 88-1, 89 projet vs proposition
  de la Constitution, loi organique, loi ordinaire, réglementaire, art. 288 TFUE,
  art. 48 TUE, art. 50 TUE, traité international).
- Couverture obligatoire de tout niveau non réglementaire par au moins une condition juridique
  et unicité stricte des identifiants de conditions et de flux.
- Suspension symétrique de TOUS les flux conditionnels (dépenses, économies, recettes,
  coûts de transition), quel que soit leur signe, lorsqu'une condition juridique requise
  n'est pas réalisée.
- Conservation intégrale des coûts préparatoires inconditionnels.
- Calcul en arithmétique Decimal exacte des 3 scénarios : (1) a_droit_constant,
  (2) apres_realisation, (3) refus_repli, avec propagation explicite de l'indétermination
  si la décomposition des flux ou d'un repli est impossible.
"""

from __future__ import annotations

from decimal import Decimal
from typing import Any

NIVEAUX_NORMATIFS_R5 = (
    "reglementaire",
    "loi_ordinaire",
    "loi_organique",
    "constitution_art_54",
    "constitution_art_55",
    "constitution_art_88_1",
    "constitution_art_89_projet",
    "constitution_art_89_proposition",
    "acte_ue_art_288_tfue",
    "revision_traite_art_48_tue",
    "retrait_ue_art_50_tue",
    "traite_international",
)

NIVEAUX_REQUERANT_CONDITION = frozenset(NIVEAUX_NORMATIFS_R5) - {"reglementaire"}
TYPES_FLUX_R5 = ("depense", "economie", "recette", "cout_transition")


def _dec(val: Any) -> Decimal:
    return Decimal(str(val))


def _apply_flow(flux: dict[str, Any], amount: Decimal) -> tuple[Decimal, Decimal]:
    """Retourne (delta_depenses, delta_recettes) en convention manifeste (solde = recettes - depenses)."""
    ftype = flux["type_flux"]
    if ftype in ("depense", "cout_transition"):
        return amount, Decimal(0)
    if ftype == "economie":
        return -amount, Decimal(0)
    if ftype == "recette":
        return Decimal(0), amount
    raise ValueError(f"Type de flux R5 inconnu : {ftype}")


def evaluer_porte_juridique(contraintes: dict[str, Any]) -> dict[str, dict[str, Any]]:
    """Calcule les 3 scénarios R5 en Decimal exact à partir de `contraintes_juridiques`."""
    niveaux = contraintes.get("niveaux_normatifs_r5") or []
    if not niveaux:
        raise ValueError("niveaux_normatifs_r5 requis pour évaluer la porte juridique R5")
    for n in niveaux:
        if n not in NIVEAUX_NORMATIFS_R5:
            raise ValueError(f"Niveau normatif R5 invalide : {n}")

    declared_levels = set(niveaux)
    conditions = contraintes.get("conditions_juridiques") or []
    cond_ids: set[str] = set()
    cond_by_id: dict[str, dict[str, Any]] = {}
    covered_levels: set[str] = set()
    for c in conditions:
        cid = c["id"]
        if cid in cond_ids:
            raise ValueError(f"Condition juridique R5 dupliquée : {cid}")
        if c["niveau_normatif"] not in NIVEAUX_NORMATIFS_R5:
            raise ValueError(f"Condition {cid} : niveau normatif invalide '{c['niveau_normatif']}'")
        if c["niveau_normatif"] not in declared_levels:
            raise ValueError(
                f"Condition {cid} : niveau normatif '{c['niveau_normatif']}' absent de niveaux_normatifs_r5"
            )
        cond_ids.add(cid)
        cond_by_id[cid] = c
        covered_levels.add(c["niveau_normatif"])

    # Tout niveau normatif non réglementaire déclaré dans niveaux_normatifs_r5 doit être
    # couvert par au moins une condition juridique explicite (B4/B5).
    required_levels = {n for n in niveaux if n in NIVEAUX_REQUERANT_CONDITION}
    uncovered = required_levels - covered_levels
    if uncovered:
        raise ValueError(
            f"Niveau(x) normatif(s) exigeant une condition juridique non couverts : {sorted(uncovered)}"
        )

    flux_list = contraintes.get("flux_juridiques") or []
    if not flux_list:
        raise ValueError("flux_juridiques requis pour évaluer la porte juridique R5")

    flux_ids: set[str] = set()
    referenced_conds: set[str] = set()
    for f in flux_list:
        fid = f["id"]
        if fid in flux_ids:
            raise ValueError(f"Identifiant de flux juridique R5 dupliqué : {fid}")
        flux_ids.add(fid)
        if f["type_flux"] not in TYPES_FLUX_R5:
            raise ValueError(f"Flux {fid} : type_flux invalide '{f['type_flux']}'")
        reqs = f.get("conditions_requises") or []
        if f["conditionnel"]:
            if not reqs:
                raise ValueError(f"Flux conditionnel {fid} sans condition juridique requise")
            unknown = set(reqs) - cond_ids
            if unknown:
                raise ValueError(f"Flux {fid} : condition(s) inconnue(s) {sorted(unknown)}")
            referenced_conds.update(reqs)
        elif reqs:
            raise ValueError(f"Flux inconditionnel {fid} ne doit pas lister de conditions_requises")

    # Chaque condition non réglementaire doit être rattachée à au moins un flux conditionnel
    # OU justifier explicitement son absence d'incidence budgétaire (B5).
    for cid, c in cond_by_id.items():
        if c["niveau_normatif"] in NIVEAUX_REQUERANT_CONDITION and cid not in referenced_conds:
            justif = c.get("sans_incidence_budgetaire_justifiee")
            if not (isinstance(justif, str) and len(justif.strip()) >= 10):
                raise ValueError(
                    f"Condition juridique orpheline '{cid}' ({c['niveau_normatif']}) : "
                    "aucun flux conditionnel rattaché et aucune justification "
                    "'sans_incidence_budgetaire_justifiee'"
                )

    def _compute(mode: str) -> dict[str, Any]:
        dep = Decimal(0)
        rec = Decimal(0)
        suspended_ids: list[str] = []
        active_ids: list[str] = []
        repli_ids: list[str] = []
        for f in flux_list:
            if not f.get("decomposable", True):
                return {
                    "depenses_central": None,
                    "recettes_central": None,
                    "solde_net_central": None,
                    "indetermine": True,
                    "flux_actifs": active_ids,
                    "flux_suspendus": suspended_ids,
                    "flux_repli": repli_ids,
                    "detail": f"Indétermination propagée : flux '{f['id']}' non décomposable.",
                }
            is_cond = bool(f["conditionnel"])
            val = f.get("montant_mdeur_central")
            if not is_cond:
                if val is None:
                    return {
                        "depenses_central": None,
                        "recettes_central": None,
                        "solde_net_central": None,
                        "indetermine": True,
                        "flux_actifs": active_ids,
                        "flux_suspendus": suspended_ids,
                        "flux_repli": repli_ids,
                        "detail": f"Indétermination propagée : flux inconditionnel '{f['id']}' sans montant.",
                    }
                dd, dr = _apply_flow(f, _dec(val))
                dep += dd
                rec += dr
                active_ids.append(f["id"])
                continue

            if mode == "apres_realisation":
                if val is None:
                    return {
                        "depenses_central": None,
                        "recettes_central": None,
                        "solde_net_central": None,
                        "indetermine": True,
                        "flux_actifs": active_ids,
                        "flux_suspendus": suspended_ids,
                        "flux_repli": repli_ids,
                        "detail": f"Indétermination propagée : flux conditionnel '{f['id']}' sans montant.",
                    }
                dd, dr = _apply_flow(f, _dec(val))
                dep += dd
                rec += dr
                active_ids.append(f["id"])
            elif mode == "a_droit_constant":
                suspended_ids.append(f["id"])
            elif mode == "refus_repli":
                suspended_ids.append(f["id"])
                if f.get("repli_indetermine", False):
                    return {
                        "depenses_central": None,
                        "recettes_central": None,
                        "solde_net_central": None,
                        "indetermine": True,
                        "flux_actifs": active_ids,
                        "flux_suspendus": suspended_ids,
                        "flux_repli": repli_ids,
                        "detail": f"Indétermination propagée : repli non chiffrable pour '{f['id']}'.",
                    }
                repli = f.get("montant_repli_central")
                if repli is not None:
                    dd, dr = _apply_flow(f, _dec(repli))
                    dep += dd
                    rec += dr
                    repli_ids.append(f["id"])
            else:
                raise ValueError(f"Scénario R5 inconnu : {mode}")

        solde = rec - dep
        return {
            "depenses_central": dep,
            "recettes_central": rec,
            "solde_net_central": solde,
            "indetermine": False,
            "flux_actifs": active_ids,
            "flux_suspendus": suspended_ids,
            "flux_repli": repli_ids,
            "detail": (
                f"Scénario {mode} : {len(active_ids)} flux actif(s), "
                f"{len(suspended_ids)} flux conditionnel(s) suspendu(s), {len(repli_ids)} repli(s)."
            ),
        }

    return {
        "a_droit_constant": _compute("a_droit_constant"),
        "apres_realisation": _compute("apres_realisation"),
        "refus_repli": _compute("refus_repli"),
    }


def projeter_scenarios_publies(resultats: dict[str, dict[str, Any]]) -> dict[str, dict[str, Any]]:
    """Projette les résultats du moteur au format exact `scenarioJuridiqueR5` de manifest.schema.json."""
    out: dict[str, dict[str, Any]] = {}
    for key in ("a_droit_constant", "apres_realisation", "refus_repli"):
        row = resultats[key]
        out[key] = {
            "depenses_central": float(row["depenses_central"]) if row["depenses_central"] is not None else None,
            "recettes_central": float(row["recettes_central"]) if row["recettes_central"] is not None else None,
            "solde_net_central": float(row["solde_net_central"]) if row["solde_net_central"] is not None else None,
            "indetermine": bool(row["indetermine"]),
            "detail": row["detail"],
        }
    return out


def verifier_scenarios_juridiques(contraintes: dict[str, Any]) -> list[str]:
    """Vérifie la cohérence des scénarios publiés dès qu'un champ R5 est présent (les 72 variantes
    historiques sans champ R5 restent compatibles)."""
    r5_keys = ("niveaux_normatifs_r5", "conditions_juridiques", "flux_juridiques", "scenarios_juridiques")
    if not any(k in contraintes for k in r5_keys):
        return []
    errors: list[str] = []
    try:
        computed = evaluer_porte_juridique(contraintes)
    except ValueError as exc:
        return [str(exc)]
    published = contraintes.get("scenarios_juridiques")
    if published is None:
        return ["Contrat R5 activé : le champ scenarios_juridiques (3 scénarios) est obligatoire."]
    for key in ("a_droit_constant", "apres_realisation", "refus_repli"):
        if key not in published:
            errors.append(f"Scénario juridique manquant : {key}")
            continue
        pub = published[key]
        exp = computed[key]
        if pub["indetermine"] != exp["indetermine"]:
            errors.append(f"{key} : indetermine={pub['indetermine']} != attendu {exp['indetermine']}")
            continue
        if exp["indetermine"]:
            for field in ("depenses_central", "recettes_central", "solde_net_central"):
                if pub.get(field) is not None:
                    errors.append(f"{key}.{field} doit être null lorsque indetermine=true")
        else:
            for field in ("depenses_central", "recettes_central", "solde_net_central"):
                if pub.get(field) is None or _dec(pub[field]) != exp[field]:
                    errors.append(f"{key}.{field}={pub.get(field)} != attendu {exp[field]}")
    return errors
