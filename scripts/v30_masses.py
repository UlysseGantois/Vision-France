"""Projection du pilote V3-0 sur les seules pièces anonymisées, sans flux R1.

L'ordre des quatre composantes est couvert, HS établi, U (F2), T (F1).
Le paquet fixe l'ordre des mesures et des variantes pour les départages internes.
La vérification de fond des preuves F3 reste du ressort des évaluateurs R4.
"""

from __future__ import annotations

import json
import re
import unicodedata
from collections import Counter
from pathlib import Path

if __package__:
    from .partition_r4 import load_protocol
    from .porte_juridique import NIVEAUX_NORMATIFS_R5
else:
    from partition_r4 import load_protocol
    from porte_juridique import NIVEAUX_NORMATIFS_R5


_GRILLE = load_protocol()["taxonomie_qualification_separee"]
_TAXONOMIE = Path(__file__).resolve().parents[1] / "themes/taxonomy.json"
_THEMES = {t["id"] for t in json.loads(_TAXONOMIE.read_text(encoding="utf-8-sig"))["themes"]}
_MASSES = ("couvert", "HS_etabli", "F2", "F1")
_CHAMPS = {"finalite", "instrument", "cible_ou_assiette", "regle_decision", "echelle"}
_FICHE = {"r1", "motif_r1", "niveau2", "motif_n2", "mesures"}
_MESURE = _CHAMPS | {"id", "contraintes_juridiques_r5", "etiquette", "motif", "parts"}


def _normaliser(texte: str) -> str:
    ascii_ = unicodedata.normalize("NFKD", texte.casefold()).encode("ascii", "ignore").decode()
    return " ".join(re.findall(r"[a-z0-9]+", ascii_))


def _texte(obj: dict, champ: str, *, editorial: bool = False) -> str:
    valeur = obj.get(champ)
    if not isinstance(valeur, str) or not valeur.strip():
        raise ValueError(f"{champ} vide ou absent")
    if editorial:
        normalise = f" {_normaliser(valeur)} "
        for interdit in _GRILLE["lexique_subjectif_interdit"]:
            if re.search(rf" {interdit}s? ", normalise):
                raise ValueError(f"Lexique R4 interdit dans {champ}")
    return valeur


def _index(liste: list, type_objet: str) -> dict:
    if not isinstance(liste, list) or not liste:
        raise ValueError(f"Liste {type_objet} vide ou absente")
    index = {}
    for objet in liste:
        if not isinstance(objet, dict):
            raise ValueError(f"{type_objet} invalide")
        cle = _texte(objet, "id")
        if cle in index:
            raise ValueError(f"{type_objet} en double, id={cle}")
        index[cle] = objet
    return index


def _hamilton(poids: list[int], total: int) -> list[int]:
    """Plus forts restes en arithmétique entière, ordre initial à reste égal."""
    denominateur = sum(poids)
    if not denominateur:
        if total:
            raise ValueError("Aucune part à répartir")
        return [0] * len(poids)
    quotas = [divmod(p * total, denominateur) for p in poids]
    points = [q for q, _ in quotas]
    ordre = sorted(range(len(poids)), key=lambda i: -quotas[i][1])
    for i in ordre[:total - sum(points)]:
        points[i] += 1
    return points


def _exclusion(note: dict, indice: int) -> dict:
    identite = _texte(note, "identite_ou_contrainte", editorial=True)
    preuve = _texte(note, "preuve", editorial=True)
    if re.search(
        r"incertitude empirique|obstacle juridique|absence de financement|sans financement"
        r"|financement non precis|non finance|financement absent",
        _normaliser(identite),
    ):
        raise ValueError("Motif F3 interdit par R4")
    code = note["etiquette"]
    if code == "F3-L" and not re.search(r"\w.*[=≠<>≤≥].*\w", preuve, re.S):
        raise ValueError("F3-L exige un calcul reproductible")
    if code == "F3-P" and not re.search(r"https?://[^/\s]+\.[^/\s]+", preuve):
        raise ValueError("F3-P exige une référence scientifique primaire avec URL")
    return {"mesure_index": indice, "code": code, "identite_ou_contrainte": identite, "preuve": preuve}


def _qualifier(note: dict, source: dict, variantes: dict, cibles: set[str], indice: int) -> dict:
    for champ in (*sorted(_CHAMPS), "motif", "etiquette"):
        _texte(note, champ, editorial=True)
    if note["instrument"] not in _GRILLE["instruments"]:
        raise ValueError("Instrument hors taxonomie R4")
    niveaux = note.get("contraintes_juridiques_r5")
    if (not isinstance(niveaux, list) or not niveaux
            or any(n not in (*NIVEAUX_NORMATIFS_R5, "inconnu") for n in niveaux)
            or len(set(niveaux)) != len(niveaux) or ("inconnu" in niveaux and len(niveaux) > 1)):
        raise ValueError("Niveaux R5 invalides")
    titre = _texte(source, "intitule")
    resultat = {
        "mesure_id": source["id"], "mesure_index": indice, "source": _texte(source, "source"),
        "unite_analyse": titre, "contraintes_juridiques_r5": niveaux.copy(),
        **{k: note[k] for k in sorted(_CHAMPS | {"etiquette", "motif"})},
    }
    parts = note.get("parts")
    if not isinstance(parts, dict):
        raise ValueError("Dictionnaire de parts requis")
    resultat["parts"] = parts.copy()
    attendus = _MESURE.copy()
    if note["etiquette"] in ("F3-L", "F3-P"):
        if parts:
            raise ValueError("Une exclusion F3 exige des parts vides")
        attendus.update(("identite_ou_contrainte", "preuve"))
        resultat["exclusion_f3"] = _exclusion(note, indice)
    else:
        if (parts.keys() - variantes.keys() - set(_MASSES[1:])
                or any(type(q) is not int or not 1 <= q <= 4 for q in parts.values())
                or sum(parts.values()) != 4):
            raise ValueError("Parts invalides, quatre quarts entiers par mesure requis")
        quarts = [sum(parts.get(v, 0) for v in variantes), *(parts.get(k, 0) for k in _MASSES[1:])]
        dominante = _MASSES[quarts.index(max(quarts))]
        if note["etiquette"] != dominante:
            raise ValueError(f"Étiquette incohérente, dominante attendue {dominante}")
        if "F1" in parts:
            attendus.add("theme_cible")
            cible = _texte(note, "theme_cible")
            if cible not in cibles:
                raise ValueError("F1 exige un autre thème officiel du paquet")
            resultat["theme_cible"] = resultat["proprietaire_comptable"] = cible
        if "F2" in parts:
            attendus.update(("champ_manquant", "citation"))
            resultat["champ_manquant"] = _texte(note, "champ_manquant", editorial=True)
            citation = _texte(note, "citation")
            if citation not in titre:
                raise ValueError("F2 exige une citation exacte de l’intitulé")
            resultat["citation"] = citation
    if note.keys() != attendus:
        raise ValueError(f"Champs de mesure incohérents {sorted(note.keys() ^ attendus)}")
    return resultat


def _projeter_fiche(fiche: dict, note: dict, variantes: dict, cibles: set[str]) -> dict:
    if not isinstance(note, dict) or note.keys() != _FICHE:
        raise ValueError("Champs de la note de fiche invalides")
    if note["r1"] not in ("non_transferable", "indetermine"):
        raise ValueError("Transfert R1 actif ou statut invalide en l’absence de justificatifs")
    if type(note["niveau2"]) is not bool:
        raise ValueError("niveau2 exige un booléen")
    motif_r1 = _texte(note, "motif_r1", editorial=True)
    motif_n2 = _texte(note, "motif_n2", editorial=True)
    sources = _index(fiche.get("mesures"), "mesures du paquet")
    if len(sources) > 4:
        raise ValueError("Plus de quatre mesures dans la fiche")
    annotations = _index(note["mesures"], "mesures notées")
    if sources.keys() != annotations.keys():
        raise ValueError("Correspondance des mesures incomplète")
    mesures = []
    for i, (cle, source) in enumerate(sources.items(), 1):
        try:
            mesures.append(_qualifier(annotations[cle], source, variantes, cibles, i))
        except ValueError as exc:
            raise ValueError(f"Mesure {cle} · {exc}") from exc

    exclusions = [m["exclusion_f3"] for m in mesures if "exclusion_f3" in m]
    n = len(mesures) - len(exclusions)
    parts = Counter()
    for m in mesures:
        parts.update(m["parts"])
    couverts = [parts[v] for v in variantes]
    quarts = [sum(couverts), *(parts[k] for k in _MASSES[1:])]
    masses = _hamilton(quarts, 100 if n else 0)
    poids = _hamilton(couverts, masses[0])
    f1 = [m for m in mesures if "F1" in m["parts"]]
    transferts = _hamilton([m["parts"]["F1"] for m in f1], masses[3])
    return {
        "etiquettes": [m["etiquette"] for m in mesures],
        "r1": note["r1"], "niveau2": note["niveau2"], "motif_n2": motif_n2,
        "masses": masses, "quarts": quarts, "n_evaluable": n,
        "mesures": mesures, "exclusions_f3": exclusions,
        "ponderation_variantes": [
            {"variante_id": v, "poids_pct": p} for v, p in zip(variantes, poids) if p
        ],
        "reorientations_f1": [
            {**{k: m[k] for k in ("mesure_index", "theme_cible", "proprietaire_comptable", "motif")},
             "poids_pct": p} for m, p in zip(f1, transferts)
        ],
        "transfert_budgetaire": {
            "statut": note["r1"], "justification": motif_r1, "mecanismes_couverts": [],
            "perimetre_identique": None, "financements_documentes": None,
            "calibrage_comparable": None, "table_externe_reconciliee": None,
        },
        "chiffrage_interpole": None,
        "scenarios_juridiques": {
            scenario: {
                "depenses_central": None, "recettes_central": None, "solde_net_central": None,
                "indetermine": True, "detail": "Aucun flux identifié et réconcilié au titre de R1.",
            }
            for scenario in ("a_droit_constant", "apres_realisation", "refus_repli")
        },
    }


def projection(paquet: dict, notes: dict) -> dict:
    """Valide la bijection paquet/notes et projette chaque fiche dans l'ordre du paquet."""
    if not isinstance(paquet, dict) or not isinstance(notes, dict):
        raise ValueError("Paquet et notes attendus sous forme de dictionnaires")
    theme = _texte(paquet, "theme_id")
    themes = _index(paquet.get("themes"), "thèmes").keys()
    if theme not in themes or not themes <= _THEMES:
        raise ValueError("Thèmes du paquet incohérents avec la taxonomie")
    variantes = _index(paquet.get("variantes"), "variantes")
    if variantes.keys() & {*_MASSES, "F3-L", "F3-P"}:
        raise ValueError("Collision entre variante et étiquette R4")
    fiches = _index(paquet.get("fiches"), "fiches")
    if fiches.keys() != notes.keys():
        raise ValueError("Correspondance des fiches incomplète")
    resultat = {}
    # Dans les paquets V3-0, chaque source opaque désigne une occurrence de mesure.
    mesures_vues, sources_vues = set(), set()
    for cle, fiche in fiches.items():
        try:
            resultat[cle] = _projeter_fiche(fiche, notes[cle], variantes, themes - {theme})
            for m in resultat[cle]["mesures"]:
                if m["mesure_id"] in mesures_vues or m["source"] in sources_vues:
                    raise ValueError("Identifiant de mesure ou de source déjà attribué dans le paquet")
                mesures_vues.add(m["mesure_id"])
                sources_vues.add(m["source"])
        except ValueError as exc:
            raise ValueError(f"Fiche {cle} · {exc}") from exc
    return resultat
