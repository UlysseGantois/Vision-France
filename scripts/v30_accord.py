"""Accord exploratoire V3-0 avant arbitrage, sur deux codages déjà appariés.

Le calcul ne certifie ni l'indépendance des évaluateurs, ni la couverture de
l'échantillon. Les identifiants opaques et l'ordre des mesures sont communs.
"""

import json
from collections import Counter, defaultdict
from pathlib import Path


PROTOCOLE = Path(__file__).resolve().parents[1] / "politique" / "protocole_v3.json"
AXES = ("millesime_source", "acteur_id", "pole_navigation", "mode_v2")
MASSES = ("couvert", "HS_etabli", "U_indetermine", "T_reoriente")
F3 = {"F3-L", "F3-P"}
ETIQUETTES = {"couvert", "HS_etabli", "F1", "F2"} | F3
R1 = {"integral_transferable", "partiel_identifie", "non_transferable", "indetermine"}


def _verifier(code, cle):
    labels = code.get("etiquettes")
    if not isinstance(labels, list) or not labels or any(x not in ETIQUETTES for x in labels):
        raise ValueError(f"{cle} — étiquettes absentes ou invalides")
    if code.get("r1") not in R1 or type(code.get("niveau2")) is not bool:
        raise ValueError(f"{cle} — R1 ou niveau2 invalide")
    masses = code.get("masses")
    total = 0 if all(x in F3 for x in labels) else 100
    if (not isinstance(masses, list) or len(masses) != 4
            or any(type(x) is not int or x < 0 for x in masses) or sum(masses) != total):
        raise ValueError(f"{cle} — quatre masses entières positives ou nulles de somme {total} attendues")


def _accord(paires, seuils):
    n = len(paires)
    accords = sum(x == y for x, y in paires)
    a = Counter(x for x, _ in paires)
    b = Counter(y for _, y in paires)
    # Numérateur de l'accord attendu, sur n². Évite l'arrondi au seuil.
    attendu = sum(effectif * b[x] for x, effectif in a.items())
    brut = 100 * accords / n if n else None
    kappa = (n * accords - attendu) / (n * n - attendu) if attendu != n * n else None
    return {
        "n": n, "accords": accords, "desaccords": n - accords,
        "accord_brut_pct": brut, "kappa_cohen": kappa,
        "accord_brut_seuil_atteint": None if brut is None else brut >= seuils["accord_brut_min_pct"],
        "kappa_seuil_atteint": None if kappa is None else kappa >= seuils["kappa_cohen_min"],
    }


def _resume(ids, a, b, seuils, *, strate=False):
    n = len(ids)
    etiquettes = [paire for i in ids for paire in zip(a[i]["etiquettes"], b[i]["etiquettes"], strict=True)]
    r1 = [(a[i]["r1"], b[i]["r1"]) for i in ids]
    vecteurs = [(a[i]["masses"], b[i]["masses"]) for i in ids]
    ecarts = [[u - v for u, v in zip(x, y, strict=True)] for x, y in vecteurs]

    def moyennes(lignes):
        return {nom: sum(ligne[j] for ligne in lignes) / n if n else None
                for j, nom in enumerate(MASSES)}

    biais = moyennes(ecarts)
    mae = sum(abs(d) for ligne in ecarts for d in ligne) / (2 * n) if n else None
    applicable = strate and n >= seuils["effectif_min_strate_biais"]
    return {
        "n_fiches": n, "n_mesures": len(etiquettes),
        "etiquettes": _accord(etiquettes, seuils), "r1": _accord(r1, seuils),
        "moyennes_a_pct": moyennes([x for x, _ in vecteurs]),
        "moyennes_b_pct": moyennes([y for _, y in vecteurs]),
        "mae_masses_pts": mae,
        "mae_seuil_respecte": None if mae is None else mae <= seuils["ecart_mae_masses_max_pts"],
        "biais_a_moins_b_pts": biais,
        "biais_seuil_respecte": {
            nom: abs(valeur) <= seuils["ecart_biais_moyen_strate_max_pts"] if applicable else None
            for nom, valeur in biais.items()
        },
    }


def _desaccord(i, x, y):
    labels = [
        {"mesure_index": j, "a": u, "b": v}
        for j, (u, v) in enumerate(zip(x["etiquettes"], y["etiquettes"], strict=True), 1)
        if u != v
    ]
    differences = {k: {"a": x[k], "b": y[k]} for k in ("r1", "niveau2", "masses") if x[k] != y[k]}
    motifs = []
    if any(d["a"] in F3 or d["b"] in F3 for d in labels):
        motifs.append("F3")
    if "r1" in differences:
        motifs.append("R1")
    if x["niveau2"] or y["niveau2"]:
        motifs.append("niveau2")
    return {
        "id": i, "etiquettes": labels, **differences,
        "motifs_tiers": motifs, "tiers_requis": bool(motifs),
    }


def rapport(a, b, meta):
    """Compare deux codages sans éliminer de fiche ni de mesure non appariée.

    Les indices de mesure commencent à un. Les seuils d'accord et de MAE
    portent sur le total, le biais sur chaque modalité des quatre axes R4.
    Les ventilations par thème et la sensibilité 2027 restent descriptives.
    """
    protocole = json.loads(PROTOCOLE.read_text(encoding="utf-8"))
    seuils = protocole["double_evaluation_a_priori"]["seuils_numeriques_reprise"]
    if not a or a.keys() != b.keys() or a.keys() != meta.keys():
        raise ValueError("Jeux vides ou identifiants non appariés")
    ids = sorted(a)
    groupes = {axe: defaultdict(list) for axe in (*AXES, "theme_id")}
    desaccords = []
    for i in ids:
        x, y = a[i], b[i]
        _verifier(x, i)
        _verifier(y, i)
        if len(x["etiquettes"]) != len(y["etiquettes"]):
            raise ValueError(f"{i} — nombres de mesures différents")
        if any(x[k] != y[k] for k in ("etiquettes", "r1", "niveau2", "masses")):
            desaccords.append(_desaccord(i, x, y))
        for axe in groupes:
            valeur = meta[i].get(axe)
            if valeur is None or not str(valeur).strip():
                raise ValueError(f"{i} — métadonnée manquante pour {axe}")
            groupes[axe][str(valeur)].append(i)

    ensemble = _resume(ids, a, b, seuils)
    ventilations = {
        axe: {nom: _resume(classe, a, b, seuils, strate=axe in AXES)
              for nom, classe in sorted(modalites.items())}
        for axe, modalites in groupes.items()
    }
    criteres = {
        f"{variable}.{critere}": ensemble[variable][critere]
        for variable in ("etiquettes", "r1")
        for critere in ("accord_brut_seuil_atteint", "kappa_seuil_atteint")
    }
    criteres["mae_masses"] = ensemble["mae_seuil_respecte"]
    for axe in AXES:
        for nom, resume in ventilations[axe].items():
            for masse, ok in resume["biais_seuil_respecte"].items():
                if ok is not None:
                    criteres[f"biais.{axe}.{nom}.{masse}"] = ok
    tiers = [d["id"] for d in desaccords if d["tiers_requis"]]
    critiques = sum(bool({"F3", "R1"}.intersection(d["motifs_tiers"])) for d in desaccords)
    criteres["desaccord_bloquant_f3_ou_r1"] = critiques <= seuils["desaccord_bloquant_f3_ou_r1"]
    echecs = [k for k, ok in criteres.items() if ok is False]
    return {
        "statut": "exploratoire_pre_arbitrage",
        "protocole": protocole["schema_version"], "seuils": seuils,
        "ordre_masses": list(MASSES), "global": ensemble,
        "par_theme": ventilations.pop("theme_id"), "par_strate": ventilations,
        "sensibilite_2027": _resume(groupes["millesime_source"].get("2027", []), a, b, seuils),
        "seuils_non_respectes": echecs,
        "criteres_indefinis": [k for k, ok in criteres.items() if ok is None],
        "n_fiches_desaccord_f3_ou_r1": critiques,
        "desaccords": desaccords, "tiers_requis": tiers,
        "reprise_integrale_desaccords_requise": bool(echecs or tiers),
    }
