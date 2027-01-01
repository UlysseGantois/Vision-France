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
CHAMPS_REPLI = {"sans_repli", "montant_repli_central", "repli_indetermine"}
TRACES_R5 = (
    "flux_actifs", "flux_suspendus", "flux_repli", "flux_sans_repli",
    "flux_repli_indetermine", "flux_indetermines",
)


def _verifier_repli(flux: dict[str, Any]) -> None:
    """Un choix explicite par flux conditionnel, y compris pour un repli chiffré à zéro."""
    champs = CHAMPS_REPLI.intersection(flux)
    if not isinstance(flux.get("conditionnel"), bool):
        raise ValueError(f"Flux {flux['id']} : conditionnel doit être booléen")
    if not flux["conditionnel"]:
        if champs:
            raise ValueError(f"Flux inconditionnel {flux['id']} : repli interdit")
        return
    if len(champs) != 1:
        raise ValueError(
            f"Flux {flux['id']} : un seul choix de repli requis parmi {sorted(CHAMPS_REPLI)}"
        )
    champ = champs.pop()
    valeur = flux[champ]
    if champ == "montant_repli_central":
        if (isinstance(valeur, bool) or not isinstance(valeur, (int, float, Decimal))
                or not _dec(valeur).is_finite()):
            raise ValueError(f"Flux {flux['id']} : montant_repli_central numérique fini requis")
    elif valeur is not True:
        raise ValueError(f"Flux {flux['id']} : {champ} doit valoir true")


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
        _verifier_repli(f)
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

    flux_tries = sorted(flux_list, key=lambda flux: flux["id"])

    def _compute(mode: str) -> dict[str, Any]:
        dep = Decimal(0)
        rec = Decimal(0)
        traces: dict[str, list[str]] = {field: [] for field in TRACES_R5}
        for f in flux_tries:
            fid = f["id"]
            decomposable = f.get("decomposable", True)
            if not decomposable:
                # La part des préparatifs déjà engagés est inconnue dans les trois scénarios.
                traces["flux_indetermines"].append(fid)

            if f["conditionnel"] and mode != "apres_realisation":
                traces["flux_suspendus"].append(fid)
                if mode == "a_droit_constant":
                    continue
                if f.get("sans_repli"):
                    traces["flux_sans_repli"].append(fid)
                    continue
                if f.get("repli_indetermine"):
                    traces["flux_repli_indetermine"].append(fid)
                    if decomposable:
                        traces["flux_indetermines"].append(fid)
                    continue
                traces["flux_repli"].append(fid)
                montant = f["montant_repli_central"]
            else:
                traces["flux_actifs"].append(fid)
                montant = f.get("montant_mdeur_central")
                if montant is None and decomposable:
                    traces["flux_indetermines"].append(fid)

            if decomposable and montant is not None:
                dd, dr = _apply_flow(f, _dec(montant))
                dep += dd
                rec += dr

        inconnus = traces["flux_indetermines"]
        detail = (
            f"Scénario {mode} : {len(traces['flux_actifs'])} flux actif(s), "
            f"{len(traces['flux_suspendus'])} flux conditionnel(s) suspendu(s)."
        )
        if mode == "refus_repli":
            detail += (
                f" Sans repli : {len(traces['flux_sans_repli'])}, "
                f"replis chiffrés : {len(traces['flux_repli'])}, "
                f"replis indéterminés : {len(traces['flux_repli_indetermine'])}."
            )
        if inconnus:
            detail += f" Total indéterminé pour les flux suivants : {', '.join(inconnus)}."
        return {
            "depenses_central": None if inconnus else dep,
            "recettes_central": None if inconnus else rec,
            "solde_net_central": None if inconnus else rec - dep,
            "indetermine": bool(inconnus),
            **traces,
            "detail": detail,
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
            **{field: list(row[field]) for field in TRACES_R5},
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
        for field in TRACES_R5:
            if pub.get(field) != exp[field]:
                errors.append(f"{key}.{field}={pub.get(field)} != attendu {exp[field]}")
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
