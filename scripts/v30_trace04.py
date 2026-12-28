"""V3-0.4 préparatoire. Contrôles de structure et de citations sur les seules pièces fournies."""
from copy import deepcopy

from scripts.porte_juridique import NIVEAUX_NORMATIFS_R5
from scripts.v30_masses import _FICHE, _index, _normaliser, _qualifier, _texte
from scripts.v30_quarts03 import calculer
from scripts.v30_trace03 import verifier_trace as _verifier_03


def _objet(objet, cles, nom):
    if not isinstance(objet, dict) or objet.keys() != cles:
        raise ValueError(f"{nom} · champs ou rattachements invalides")


def _citation(objet, champ, extraits):
    texte = _texte(objet, champ)
    if not any(isinstance(extrait, str) and texte in extrait for extrait in extraits):
        raise ValueError(f"{champ} · citation littérale absente de la pièce")


def _effets(objet, numeros, nom):
    _objet(objet, numeros, nom)
    for numero in numeros:
        _texte(objet, numero, editorial=True)


def _chemins(chemins, autres, piece):
    if not isinstance(chemins, list) or not chemins:
        raise ValueError("Chemins R5 absents")
    profils, branches = [], set()
    for chemin in chemins:
        champs = {"voies", "autorite", "ordre", "delai", "refus", "effets"}
        if isinstance(chemin, dict) and "condition_residuelle" in chemin:
            champs.add("condition_residuelle")
            _citation(chemin, "condition_residuelle", piece)
        _objet(chemin, champs, "Chemin R5")
        voies = chemin["voies"]
        if not isinstance(voies, dict) or not voies.keys() <= set(NIVEAUX_NORMATIFS_R5):
            raise ValueError("Voies R5 hors nomenclature")
        reste = chemin.get("condition_residuelle", "").strip() or None
        if not voies and not reste and len(chemins) > 1:
            raise ValueError("Chemin inconnu parmi des alternatives documentées")
        for niveau in voies:
            _citation(voies, niveau, piece)
        for champ in ("autorite", "ordre", "delai"):
            if chemin[champ] != "inconnu":
                _citation(chemin, champ, piece)
        _texte(chemin, "refus", editorial=True)
        _effets(chemin["effets"], autres, "Effets du refus")
        niveaux = frozenset(voies)
        # Des conditions non classables distinctes peuvent avoir les mêmes niveaux connus.
        if (niveaux, reste) in branches:
            raise ValueError("Chemin R5 en double")
        branches.add((niveaux, reste))
        profils.append((tuple(sorted(niveaux)), reste is not None))
    # L'ordre de présentation ne compte pas, la multiplicité de chaque profil oui.
    return tuple(sorted(profils))


def _appuis(preuve, decision, variantes):
    couverts = decision.keys() & variantes.keys()
    _objet(preuve["appuis"], couverts, "Appuis historiques")
    domaine = _texte(preuve, "domaine", editorial=True)
    if couverts and _normaliser(domaine) in ("", "inconnu", "inconnue"):
        raise ValueError("Domaine commun inconnu pour une décision couverte")
    for cle, appui in preuve["appuis"].items():
        _objet(appui, {"citation", "sacrifice"}, "Appui historique")
        variante = variantes[cle]
        extraits = [variante.get("vision_directrice")]
        for mecanisme in variante.get("mecanismes_concrets", []):
            extraits.extend((mecanisme.get("nom"), mecanisme.get("description")))
        _citation(appui, "citation", extraits)
        if _normaliser(_texte(appui, "sacrifice", editorial=True)) in ("", "inconnu", "inconnue"):
            raise ValueError("Sacrifice inconnu pour une décision couverte")


def _verifier_preuves(preuves, trace, source, niveaux, variantes):
    decisions = trace["decisions"]
    if not isinstance(preuves, list) or len(preuves) != len(decisions):
        raise ValueError("Une preuve par décision est requise avant arrondi")
    numeros = {str(i) for i in range(1, len(decisions) + 1)}
    piece = (source["intitule"], source["precision"])
    familles = set()
    for i, (decision, preuve) in enumerate(zip(decisions, preuves, strict=True), 1):
        _objet(preuve, {"numero", "ancrage", "retrait", "chemins", "domaine", "appuis"}, "Preuve")
        if type(preuve["numero"]) is not int or preuve["numero"] != i:
            raise ValueError(f"Numéro de décision attendu : {i}")
        _citation(preuve, "ancrage", piece)
        autres = numeros - {str(i)}
        _effets(preuve["retrait"], autres | {"ensemble"}, "Retrait")
        familles.add(_chemins(preuve["chemins"], autres, piece))
        _appuis(preuve, decision, variantes)

    # Une voie n'est commune que si chaque chemin de chaque décision l'exige.
    communs = set.intersection(*(set(niveaux_acte) for famille in familles
                                 for niveaux_acte, _ in famille))
    if len(familles) > 1:
        mode = "mixte"
    elif len(next(iter(familles))) > 1:
        mode = "alternatives"
    elif not communs:
        mode = "inconnu"
    else:
        mode = "acte" if len(communs) == 1 else "cumul"
    if mode != trace["voie_r5"] or set(niveaux) != (communs or {"inconnu"}):
        raise ValueError("Marqueur ou prérequis communs R5 incohérents avec les chemins")
    trace["condition_residuelle"] = any(reste for famille in familles for _, reste in famille)
    if trace["condition_residuelle"]:
        trace["revue_requise"] = True
    trace["preuves"] = preuves


def verifier_trace(paquet, notes):
    """Rendre une copie sans trace et son journal, sans projection ni notation."""
    if paquet.get("version") != "V3-0.4":
        raise ValueError("Édition inattendue")
    variantes = _index(paquet.get("variantes"), "variantes")
    cibles = {t["id"] for t in paquet["themes"]} - {paquet["theme_id"]}
    fiches = _index(paquet.get("fiches"), "fiches")
    if not isinstance(notes, dict) or notes.keys() != fiches.keys():
        raise ValueError("Correspondance des fiches incomplète")
    copie = deepcopy(notes)
    preuves = {}
    for note in copie.values():
        _objet(note, _FICHE, "Note de fiche")
        if type(note["niveau2"]) is not bool or note["r1"] not in ("indetermine", "non_transferable"):
            raise ValueError("Niveau 2 ou R1 invalide")
        for champ in ("motif_r1", "motif_n2"):
            _texte(note, champ, editorial=True)
        for cle, mesure in _index(note["mesures"], "mesures").items():
            if cle in preuves:
                raise ValueError(f"Mesure en double : {cle}")
            if "etiquette" not in mesure and mesure.get("incident") != "F3_mixte":
                raise ValueError(f"{cle} · étiquette absente")
            if mesure.get("etiquette") in ("F3-L", "F3-P") and "preuves" in mesure:
                raise ValueError(f"{cle} · preuves de décision interdites sur une exclusion F3")
            preuves[cle] = mesure.pop("preuves", None)

    # Adaptation en mémoire, pour déléguer tout le contrat arithmétique historique.
    sans_trace, journal = _verifier_03(dict(paquet, version="V3-0.3"), copie)
    for cle, fiche in fiches.items():
        lignes = sans_trace[cle]["mesures"]
        for i, (source, mesure) in enumerate(zip(fiche["mesures"], lignes, strict=True), 1):
            piece = dict(source, intitule=source["intitule"] + "\n" + source["precision"])
            _qualifier(mesure, piece, variantes, cibles, i)
            trace = journal[source["id"]]
            if "exclusion" in trace:
                if trace["voie_r5"] == "cumul" and len(mesure["contraintes_juridiques_r5"]) < 2:
                    raise ValueError("Un cumul R5 exige plusieurs niveaux")
                trace["revue_requise"] = True
            else:
                _verifier_preuves(preuves[source["id"]], trace, source,
                                   mesure["contraintes_juridiques_r5"], variantes)
                trace["inverse"] = calculer(trace["decisions"], list(variantes), inverse=True)
                if (trace["compression"] or "revue de branche" in _normaliser(mesure["motif"])
                        or trace["voie_r5"] in ("cumul", "alternatives")
                        or (trace["voie_r5"] == "inconnu" and len(trace["decisions"]) > 1)):
                    trace["revue_requise"] = True
    return sans_trace, journal
