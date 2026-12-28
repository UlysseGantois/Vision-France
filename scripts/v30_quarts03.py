"""V3-0.3, guide §3. Arrondir une mesure dont les décisions sont déjà qualifiées."""

import json
from fractions import Fraction
from math import floor
from pathlib import Path

MASSES = ("couvert", "HS_etabli", "F2", "F1")
RAPPORT = Path(__file__).resolve().parents[1] / "synthese/v3/pilote/reprise03/compression.json"


def _repartir(droits, total, inverse):
    """Les clés suivent l'ordre de priorité du guide, inversé seulement pour l'essai."""
    parts = {cle: floor(q) for cle, q in droits.items()}
    ordre = list(droits)
    if inverse:
        ordre.reverse()
    ordre.sort(key=lambda cle: droits[cle] - parts[cle], reverse=True)
    for cle in ordre[:total - sum(parts.values())]:
        parts[cle] += 1
    return parts


def calculer(decisions, variantes, *, inverse=False):
    """Une entrée par décision, par exemple [{"W": 4}, {"V": 3, "F2": 1}]."""
    if not isinstance(decisions, (list, tuple)) or not decisions:
        raise ValueError("Liste de décisions vide ou invalide")
    if (not isinstance(variantes, (list, tuple, set, frozenset))
            or any(not isinstance(v, str) or not v.strip() or v != v.strip()
                   or v in (*MASSES, "F3-L", "F3-P") for v in variantes)
            or len(set(variantes)) != len(variantes)):
        raise ValueError("Identifiants de variantes invalides")
    variantes = sorted(variantes)
    k = len(decisions)
    droits = dict.fromkeys([*variantes, *MASSES[1:]], Fraction())
    for i, decision in enumerate(decisions, 1):
        if (not isinstance(decision, dict) or not decision.keys() <= droits.keys()
                or any(type(q) is not int for q in decision.values())
                or sorted(decision.values()) not in ([4], [1, 3])
                or (3 in decision.values() and not any(decision.get(v) == 3 for v in variantes))
                or (len(decision) == 2 and "F1" in decision)):
            raise ValueError(f"Décision {i} invalide, attendu 4 ou 3 + 1 selon le guide")
        for cle, q in decision.items():
            droits[cle] += Fraction(q, k)

    couverts = {v: droits[v] for v in variantes if droits[v]}
    masses = {"couvert": sum(couverts.values(), Fraction())}
    masses.update({m: droits[m] for m in MASSES[1:]})
    arrondi = _repartir(masses, 4, inverse)
    # Les droits initiaux des variantes gardent leur dénominateur k.
    destinations = _repartir(couverts, arrondi["couvert"], inverse)
    destinations.update({m: arrondi[m] for m in MASSES[1:] if droits[m]})
    parts = {cle: q for cle, q in destinations.items() if q}
    return {
        "parts": parts,
        "compression": any(droits[cle] != q for cle, q in destinations.items()),
        "destinations_avant": {cle: str(droits[cle]) for cle in destinations},
        "destinations_apres": destinations,
        "masses_avant": {m: str(q) for m, q in masses.items()},
        "masses_apres": arrondi,
        "pertes_par_masse": {m: str(max(q - arrondi[m], 0)) for m, q in masses.items()},
        "destinations_invisibles": [cle for cle, q in destinations.items() if not q],
        "decisions_invisibles": [i for i, d in enumerate(decisions, 1) if parts.keys().isdisjoint(d)],
    }


def rapport():
    v, w = {"V": 4}, {"W": 4}
    cas = {
        "11": [v, w, {"HS_etabli": 4}],
        "12": [w, {"V": 3, "HS_etabli": 1}],
        "12_F2": [w, {"V": 3, "F2": 1}],
        "F1_minoritaire": [v] * 4 + [{"F1": 4}],
        "F1_egalite": [v] * 7 + [{"F1": 4}],
        "trois_variantes": [v, w, {"X": 4}],
        "planchers_initiaux": [v, w, {"W": 3, "F2": 1}],
    }
    essais = {}
    for nom, decisions in cas.items():
        guide = calculer(decisions, list("VWXY"))
        inverse = calculer(decisions, list("VWXY"), inverse=True)
        essais[nom] = {
            "decisions": decisions,
            "guide": guide,
            "departage_inverse": inverse,
            "quarts_deplaces": sum(abs(q - inverse["destinations_apres"][cle])
                                   for cle, q in guide["destinations_apres"].items()) // 2,
            "quarts_deplaces_entre_masses": sum(abs(guide["masses_apres"][m]
                                                    - inverse["masses_apres"][m])
                                               for m in MASSES) // 2,
        }
    return {
        "statut": "V3-0.3 · essais fictifs exploratoires",
        "regle": "politique/v3/reprise03/aveugle/guide.md §3",
        "sensibilite": "À reste égal seulement, inversion des priorités des masses et des variantes.",
        "unite": "Quarts. Les pertes sont les écarts positifs avant moins après par masse.",
        "invisibilite": "Décision numérotée à partir de 1 dont toutes les destinations tombent à zéro.",
        "cas": essais,
    }


if __name__ == "__main__":
    donnees = rapport()
    temporaire = RAPPORT.with_suffix(".json.tmp")
    temporaire.write_bytes((json.dumps(donnees, ensure_ascii=False, indent=2) + "\n").encode())
    if json.loads(temporaire.read_bytes()) != donnees:
        raise ValueError("Rapport de compression divergent")
    temporaire.replace(RAPPORT)
