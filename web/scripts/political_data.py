"""Compiler les fiches validées et les repères ACP (R7 : cardinalités 4–6, diagnostics & acteurs seuls)."""

from contextlib import redirect_stdout
from io import StringIO

import numpy as np

import validate_politique
from audit_manifests import read_json

PROJECTION_TOLERANCE = {"atol": 1e-9, "rtol": 1e-9}


def frame(themes, positions, programs, only_2027, *, actors_only=False):
    """Un bloc de N_t poids (4 à 6) par thème. Un bloc absent contribue zéro après centrage.

    Spécification R7 :
    - Découpage par offsets cumulés (`np.split`) au lieu de `reshape(len(themes), 4, 2)`.
    - Calcul des centres bloc par bloc (compatible cardinalités mixtes {4, 5, 6}).
    - Gestion propre d'un thème vide ou d'un rang effectif < 2 (retourne None si rang < 2).
    - Aucune affirmation fausse sur un recentrage des hybrides.
    - Diagnostics publiés : variance expliquée, inertie P1-P4 vs acteurs, sigma2/sigma3,
      inertie par thème et tolérance numérique documentée Python/TS.
    - Si `actors_only=True`, l'ACP est ajustée sur les seuls acteurs politiques et les
      scénarios P1-P4 sont projetés en individus supplémentaires.
    """
    if not themes:
        return None
    actor_keys = list(positions.keys())
    program_keys = [f"P{i}" for i in range(1, len(programs) + 1)]

    actor_rows = {actor: {} for actor in actor_keys}
    for actor, cards in positions.items():
        for tid, card in cards.items():
            if only_2027 and card["millesime_source"] != "2027":
                continue
            parts = card["rattachement_vision_france"]["ponderation_variantes"]
            if parts:
                actor_rows[actor][tid] = {part["variante_id"]: part["poids_pct"] for part in parts}

    program_rows = {
        f"P{i}": {tid: {variant: 100} for tid, variant in program["selection"].items()}
        for i, program in enumerate(programs, 1)
    }

    fit_rows = actor_rows if actors_only else {**actor_rows, **program_rows}
    all_rows = {**actor_rows, **program_rows}
    if not fit_rows:
        return None

    fit_keys = list(fit_rows.keys())
    blocks_fit = []
    blocks_all = []
    means = []
    counts = dict.fromkeys(all_rows, 0)
    theme_ids = list(themes.keys())
    sizes = [len(themes[tid]) for tid in theme_ids]
    offsets = np.cumsum(sizes[:-1]).tolist() if len(sizes) > 1 else []
    inertia_by_theme = {}

    for tid, variants in themes.items():
        n_var = len(variants)
        b_fit = np.zeros((len(fit_keys), n_var), dtype=float)
        present_fit = []
        for i, key in enumerate(fit_keys):
            row = fit_rows[key]
            if tid in row:
                b_fit[i] = [row[tid].get(variant, 0) for variant in variants]
                present_fit.append(i)
        if present_fit:
            mean = b_fit[present_fit].mean(axis=0)
            b_fit[present_fit] -= mean
        else:
            mean = np.zeros(n_var, dtype=float)

        b_all = np.zeros((len(all_rows), n_var), dtype=float)
        for i, (key, row) in enumerate(all_rows.items()):
            if tid in row:
                b_all[i] = np.array([row[tid].get(variant, 0) for variant in variants], dtype=float) - mean
                counts[key] += 1

        means.append(mean)
        blocks_fit.append(b_fit)
        blocks_all.append(b_all)
        inertia_by_theme[tid] = round(float((b_fit ** 2).sum()), 4)

    matrix_fit = np.hstack(blocks_fit)
    matrix_all = np.hstack(blocks_all)
    total_inertia = float((matrix_fit ** 2).sum())
    if total_inertia <= 1e-12:
        return None

    _, singular, axes = np.linalg.svd(matrix_fit, full_matrices=False)
    effective_rank = int(np.sum(singular > 1e-10))
    if effective_rank < 2 or len(singular) < 2 or singular[1] < 1e-10:
        return None

    # Orientation déterministe de chaque axe
    axes = axes[:2].copy()
    for axis in axes:
        if axis[np.argmax(np.abs(axis))] < 0:
            axis *= -1

    # Découpage par offsets cumulés (supporte cardinalités mixtes 4, 5, 6)
    coeff_blocks = np.split(axes.T, offsets) if offsets else [axes.T]
    lower = sum(np.minimum(block.min(axis=0), 0.0) for block in coeff_blocks) * 100.0
    upper = sum(np.maximum(block.max(axis=0), 0.0) for block in coeff_blocks) * 100.0
    span = float((upper - lower).max())
    if span <= 1e-12:
        return None

    # Échelle commune pour préserver les rapports de distance entre axes
    scale = 96.0 / span
    centers_list = [mean @ block for mean, block in zip(means, coeff_blocks)]
    centers_sum = sum(centers_list, np.zeros(2, dtype=float))
    origin = 50.0 + (centers_sum - (lower + upper) / 2.0) * scale
    coords = matrix_all @ axes.T * scale + origin

    # Diagnostics R7
    row_inertias_fit = (matrix_fit ** 2).sum(axis=1)
    inertia_programs = float(sum(
        row_inertias_fit[i] for i, k in enumerate(fit_keys) if k in program_keys
    ))
    inertia_actors = float(sum(
        row_inertias_fit[i] for i, k in enumerate(fit_keys) if k not in program_keys
    ))
    s2_s3 = float(singular[1] / singular[2]) if len(singular) >= 3 and singular[2] > 1e-12 else None

    return {
        "points": {
            key: {"x": float(x), "y": float(y), "count": counts[key]}
            for key, (x, y) in zip(all_rows, coords) if counts[key]
        },
        "axes": {
            tid: dict(zip(variants, (block * scale).tolist()))
            for (tid, variants), block in zip(themes.items(), coeff_blocks)
        },
        "centers": {
            tid: (center * scale).tolist()
            for tid, center in zip(theme_ids, centers_list)
        },
        "origin": origin.tolist(),
        "diagnostics": {
            "mode": "acteurs_seuls_p_supp" if actors_only else "conjoint_p_et_acteurs",
            "rang_effectif": effective_rank,
            "n_themes": len(themes),
            "n_colonnes": int(matrix_fit.shape[1]),
            "variance_expliquee_pc1_pct": round(float((singular[0] ** 2) / total_inertia * 100.0), 4),
            "variance_expliquee_pc2_pct": round(float((singular[1] ** 2) / total_inertia * 100.0), 4),
            "variance_expliquee_2d_pct": round(float(((singular[0] ** 2) + (singular[1] ** 2)) / total_inertia * 100.0), 4),
            "ratio_sigma2_sigma3": round(s2_s3, 6) if s2_s3 is not None else None,
            "inertie_totale": round(total_inertia, 4),
            "inertie_p1_p4": round(inertia_programs, 4),
            "inertie_acteurs": round(inertia_actors, 4),
            "part_inertie_p1_p4_pct": round(inertia_programs / total_inertia * 100.0, 4),
            "part_inertie_acteurs_pct": round(inertia_actors / total_inertia * 100.0, 4),
            "inertie_par_theme": inertia_by_theme,
            "tolerance_python_ts": PROJECTION_TOLERANCE,
        },
    }


def political_data(root, cards, programs):
    # Le validateur applique le schéma avec formats, contrôle les 18 identifiants
    # par acteur, les 4 masses (R3) et transfert_budgetaire (R1).
    with redirect_stdout(StringIO()):
        validate_politique.validate(root)
    folder = root / "politique"
    actors = [{key: row[key] for key in ("id", "nom", "repere_texte", "couleurs")}
              for row in read_json(folder / "acteurs.json")["acteurs"]]
    actors.sort(key=lambda actor: actor["nom"].casefold())
    positions = {}
    for actor in actors:
        aid = actor["id"]
        positions[aid] = {card["theme_id"]: card for card in read_json(folder / "alignements" / f"{aid}.json")}
    variants = {card["id"]: [option["id"] for option in card["options"]] for card in cards}
    mechanisms = {
        card["id"]: {option["id"]: list(option.get("mechanisms") or []) for option in card["options"]}
        for card in cards
    }
    frames = {}
    frames_actors_only = {}
    for pole in ["", *dict.fromkeys(card["pole"] for card in cards)]:
        themes = {card["id"]: variants[card["id"]]
                  for card in cards if not pole or card["pole"] == pole}
        frames[pole] = {
            key: frame(themes, positions, programs, key == "2027", actors_only=False)
            for key in ("all", "2027")
        }
        frames_actors_only[pole] = {
            key: frame(themes, positions, programs, key == "2027", actors_only=True)
            for key in ("all", "2027")
        }
    return {
        "actors": actors,
        "positions": positions,
        "variants": variants,
        "mechanisms": mechanisms,
        "frames": frames,
        "framesActorsOnly": frames_actors_only,
    }
