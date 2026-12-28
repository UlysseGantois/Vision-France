"""Contrôle local d'une lecture V3-0.3. Aucune écriture ni commande de notation."""
from copy import deepcopy
import re

from scripts.v30_masses import _normaliser, _texte
from scripts.v30_quarts03 import calculer
from scripts.v30_relecture import projeter


def verifier_trace(paquet, notes):
    """Séparer les preuves antérieures à la compression de la projection R4."""
    if paquet.get("version") != "V3-0.3":
        raise ValueError("Édition inattendue")
    variantes = {v["id"] for v in paquet["variantes"]}
    cibles = {t["id"] for t in paquet["themes"]} - {paquet["theme_id"]}
    copie, journal = deepcopy(notes), {}
    for fiche in paquet["fiches"]:
        lignes = copie.get(fiche["id"], {}).get("mesures", [])
        if [m["id"] for m in lignes] != [m["id"] for m in fiche["mesures"]]:
            raise ValueError("Ordre ou périmètre des mesures")
        for source, m in zip(fiche["mesures"], lignes, strict=True):
            cle = m["id"]
            if m.get("incident") == "F3_mixte":
                raise ValueError(f"{cle} · F3 mixte, conserver le brut et suspendre pour arbitrage")
            decisions = m.pop("decisions", None)
            motif = _normaliser(_texte(m, "motif", editorial=True))
            if "conflit f1" in motif or ("theme_cible" in m and m["theme_cible"] is None):
                raise ValueError(f"{cle} · conflit F1 à instruire")
            voie = re.match(r"^\[R5 (acte|cumul|alternatives|inconnu|mixte)\]\s+\S", m["motif"])
            niveaux = m.get("contraintes_juridiques_r5")
            if (not voie or len(re.findall(r"\[\s*R5\b", m["motif"], re.I)) != 1
                    or not isinstance(niveaux, list) or not niveaux):
                raise ValueError(f"{cle} · marqueur ou voies R5 manquants")
            mode = voie.group(1)
            if ((mode == "inconnu" and niveaux != ["inconnu"])
                    or (mode in ("acte", "cumul") and "inconnu" in niveaux)
                    or (mode == "acte" and len(niveaux) != 1)):
                raise ValueError(f"{cle} · qualification R5 incohérente")
            if m["etiquette"] in ("F3-L", "F3-P"):
                if decisions != [] or m["parts"] != {}:
                    raise ValueError(f"{cle} · trace F3 invalide")
                journal[cle] = {"decisions": [], "exclusion": m["etiquette"], "voie_r5": mode,
                                "revue_requise": mode == "mixte"}
                continue
            if not isinstance(decisions, list) or not decisions:
                raise ValueError(f"{cle} · décisions absentes")
            resultat = calculer(decisions, variantes)
            if resultat["parts"] != m["parts"]:
                raise ValueError(f"{cle} · parts différentes de la trace")
            if resultat["compression"] and "compression" not in motif.split():
                raise ValueError(f"{cle} · compression à signaler")
            trace = journal[cle] = dict(resultat, decisions=decisions, voie_r5=mode)
            trace["revue_requise"] = mode == "mixte" or sum("F2" in d for d in decisions) > 1
            if any("F1" in d for d in decisions):
                if _texte(m, "theme_cible") not in cibles:
                    raise ValueError(f"{cle} · propriétaire F1 invalide")
                trace["theme_cible"] = m["theme_cible"]
                trace["proprietaire_comptable"] = m["theme_cible"]
                if "F1" not in m["parts"]:
                    m.pop("theme_cible")
            if any("F2" in d for d in decisions):
                trace["champ_manquant"] = _texte(m, "champ_manquant", editorial=True)
                citation = trace["citation"] = _texte(m, "citation")
                if not any(citation in source[k] for k in ("intitule", "precision")):
                    raise ValueError(f"{cle} · citation F2 absente")
                if "F2" not in m["parts"]:
                    m.pop("champ_manquant")
                    m.pop("citation")
    return copie, journal


def projeter_03(paquet, notes, montants):
    sans_trace, journal = verifier_trace(paquet, notes)
    mixtes = [k for k, ligne in journal.items() if ligne.get("revue_requise")]
    if mixtes:
        raise ValueError(f"Revue documentaire requise avant projection : {mixtes}")
    return projeter(paquet, sans_trace, montants), journal
