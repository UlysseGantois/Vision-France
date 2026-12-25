"""Compiler les fiches validées et les repères ACP, sans appel réseau."""

from contextlib import redirect_stdout
from io import StringIO

import numpy as np

import validate_politique
from audit_manifests import read_json


def frame(themes, positions, programs, only_2027):
    """Un bloc de quatre poids par thème. Un bloc absent contribue zéro après centrage."""
    rows = {actor: {} for actor in positions}
    for actor, cards in positions.items():
        for tid, card in cards.items():
            if only_2027 and card["millesime_source"] != "2027":
                continue
            parts = card["rattachement_vision_france"]["ponderation_variantes"]
            if parts:
                rows[actor][tid] = {part["variante_id"]: part["poids_pct"] for part in parts}
    for i, program in enumerate(programs, 1):
        rows[f"P{i}"] = {tid: {variant: 100} for tid, variant in program["selection"].items()}

    # L'ordre de la taxonomie et celui des variantes fixent l'ordre des sommes.
    blocks, means = [], []
    counts = dict.fromkeys(rows, 0)
    for tid, variants in themes.items():
        block = np.zeros((len(rows), len(variants)))
        present = []
        for i, (key, row) in enumerate(rows.items()):
            if tid in row:
                block[i] = [row[tid].get(variant, 0) for variant in variants]
                counts[key] += 1
                present.append(i)
        if not present:
            return None
        mean = block[present].mean(axis=0)
        block[present] -= mean
        means.append(mean)
        blocks.append(block)
    matrix = np.hstack(blocks)
    _, singular, axes = np.linalg.svd(matrix, full_matrices=False)
    if len(singular) < 2 or singular[1] < 1e-10:
        return None

    # Fixer le signe de chaque axe puis calculer ses extrêmes sur le simplexe des
    # choix possibles (0 à 100 % au total par thème), sélection personnelle incluse.
    axes = axes[:2].copy()
    for axis in axes:
        if axis[np.argmax(np.abs(axis))] < 0:
            axis *= -1
    coefficients = axes.T.reshape(len(themes), 4, 2)
    lower = np.minimum(coefficients.min(axis=1), 0).sum(axis=0) * 100
    upper = np.maximum(coefficients.max(axis=1), 0).sum(axis=0) * 100
    # Échelle commune pour préserver les rapports de distance entre axes.
    scale = 96 / (upper - lower).max()
    centers = (np.asarray(means)[:, :, None] * coefficients).sum(axis=1)
    origin = 50 + (centers.sum(axis=0) - (lower + upper) / 2) * scale
    coords = matrix @ axes.T * scale + origin
    return {
        "points": {key: {"x": float(x), "y": float(y), "count": counts[key]}
                   for key, (x, y) in zip(rows, coords) if counts[key]},
        "axes": {tid: dict(zip(variants, (block * scale).tolist()))
                 for (tid, variants), block in zip(themes.items(), coefficients)},
        "centers": dict(zip(themes, (centers * scale).tolist())),
        "origin": origin.tolist(),
    }


def political_data(root, cards, programs):
    # Le validateur applique le schéma avec formats, contrôle les 18 identifiants
    # par acteur et recalcule les bornes croisées à partir des manifestes.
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
    frames = {}
    for pole in ["", *dict.fromkeys(card["pole"] for card in cards)]:
        themes = {card["id"]: variants[card["id"]]
                  for card in cards if not pole or card["pole"] == pole}
        frames[pole] = {key: frame(themes, positions, programs, key == "2027")
                        for key in ("all", "2027")}
    return {"actors": actors, "positions": positions, "variants": variants, "frames": frames}
