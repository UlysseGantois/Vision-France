"""V3-0.5. Contrôle strict du brut et dérivation des quarts, hors comparaison."""
from copy import deepcopy

from scripts.v30_masses import _CHAMPS, _FICHE, _index, _normaliser, _qualifier, _texte
from scripts.v30_quarts03 import MASSES, calculer
from scripts.v30_relecture import _lire
from scripts.v30_trace04 import _citation, _objet, _verifier_preuves

_COMMUN = _CHAMPS | {"id", "motif", "voie_r5", "revue_branche", "conflit_f1", "decisions"}
_DECISION = {"numero", "destination", "ancrage", "retrait", "chemins", "domaine", "appuis"}
_MODES = ("acte", "cumul", "inconnu", "alternatives", "mixte")
_INVALIDES = (KeyError, ValueError, TypeError, IndexError, AttributeError, RecursionError)


def _perimetre(paquet, notes):
    if paquet.get("version") != "V3-0.5":
        raise ValueError("Édition inattendue")
    fiches = _index(paquet["fiches"], "fiches")
    _objet(notes, fiches.keys(), "Périmètre du lot")
    vus = set()
    for fid, fiche in fiches.items():
        sources = _index(fiche["mesures"], "sources")
        if vus.intersection(sources):
            raise ValueError("Identifiant de mesure en double dans le lot")
        vus.update(sources)
        note = notes[fid]
        _objet(note, _FICHE, "Note de fiche")
        if type(note["niveau2"]) is not bool or note["r1"] not in ("indetermine", "non_transferable"):
            raise ValueError("Niveau 2 ou R1 invalide")
        for champ in ("motif_r1", "motif_n2"):
            _texte(note, champ, editorial=True)
        if list(_index(note["mesures"], "mesures")) != list(sources):
            raise ValueError("Ordre ou périmètre des mesures divergent")
    return fiches


def _lacune(lacune, piece, variantes):
    _objet(lacune, {"champ", "citation", "hypotheses"}, "Lacune F2")
    _citation(lacune, "citation", piece)
    if _normaliser(_texte(lacune, "champ", editorial=True)) in ("", "inconnu", "inconnue"):
        raise ValueError("Champ F2 à identifier")
    hypotheses = lacune["hypotheses"]
    if not isinstance(hypotheses, list) or len(hypotheses) != 2:
        raise ValueError("Deux hypothèses discriminantes exigées pour F2")
    lectures, issues = set(), set()
    for h in hypotheses:
        _objet(h, {"si", "vers"}, "Hypothèse F2")
        lecture = _normaliser(_texte(h, "si", editorial=True))
        cible = _texte(h, "vers")
        if lecture in ("", "inconnu", "inconnue") or cible not in (*variantes, "HS_etabli", "F1"):
            raise ValueError("Hypothèse ou destination F2 invalide")
        lectures.add(lecture)
        issues.add(cible)
    if len(lectures) != 2 or len(issues) != 2:
        raise ValueError("F2 exige deux lectures qui changent la destination")


def _retrait(retrait, multiple):
    """Le retrait porte sur la prescription initiale. Le refus reste dans les chemins."""
    if not isinstance(retrait, dict):
        raise ValueError("Retrait absent")
    prescrit = {}
    for numero, effet in retrait.items():
        _objet(effet, {"prescrit", "execution"}, "Retrait")
        prescrit[numero] = _texte(effet, "prescrit", editorial=True)
        _texte(effet, "execution", editorial=True)
        if multiple and _normaliser(prescrit[numero]) in ("", "inconnu", "inconnue"):
            raise ValueError("Retrait sans prescription autonome étayée")
    return prescrit


def _ordinaires(m, source, variantes, cibles):
    _objet(m, _COMMUN, "Mesure ordinaire")
    lignes = m["decisions"]
    if not isinstance(lignes, list) or not lignes:
        raise ValueError("Liste de décisions vide ou absente")
    piece = (source["intitule"], source["precision"])
    quarts, preuves, lacunes, proprietaires = [], [], [], set()
    for i, d in enumerate(lignes, 1):
        if not isinstance(d, dict) or not isinstance(d.get("destination"), dict):
            raise ValueError(f"Destination de la décision {i} absente")
        destination = d["destination"]
        champs = _DECISION.copy()
        if "F1" in destination:
            champs.add("theme_cible")
            proprietaire = _texte(d, "theme_cible")
            if proprietaire not in cibles:
                raise ValueError("Propriétaire F1 invalide")
            proprietaires.add(proprietaire)
        if "F2" in destination:
            champs.add("lacune")
            _lacune(d["lacune"], piece, variantes)
            lacunes.append(dict(numero=i, **d["lacune"]))
        _objet(d, champs, f"Décision {i}")
        quarts.append(destination)
        preuve = {k: d[k] for k in _DECISION - {"destination"}}
        preuve["retrait"] = _retrait(d["retrait"], len(lignes) > 1)
        preuves.append(preuve)
    if len(proprietaires) > 1:
        raise ValueError("Propriétaires F1 contradictoires")

    trace = calculer(quarts, list(variantes))
    trace.update(decisions=quarts, voie_r5=m["voie_r5"], revue_requise=False,
                 inverse=calculer(quarts, list(variantes), inverse=True))
    # L'intersection est calculée sur toutes les branches, même invisibles après arrondi.
    voies = [set(c["voies"]) for d in lignes for c in d["chemins"]]
    communs = sorted(set.intersection(*voies)) if voies else []
    niveaux = communs or ["inconnu"]
    _verifier_preuves(preuves, trace, source, niveaux, variantes)
    trace["preuves"] = lignes
    masses = trace["masses_apres"]
    resultat = dict(parts=trace["parts"], etiquette=max(MASSES, key=masses.get),
                    contraintes_juridiques_r5=niveaux)
    if proprietaires:
        cible = next(iter(proprietaires))
        trace.update(theme_cible=cible, proprietaire_comptable=cible)
        if "F1" in resultat["parts"]:
            resultat["theme_cible"] = cible
    if lacunes:
        trace.update(lacunes=lacunes, citation=lacunes[0]["citation"], champ_manquant=lacunes[0]["champ"])
        if "F2" in resultat["parts"]:
            resultat.update(citation=trace["citation"], champ_manquant=trace["champ_manquant"])
    return resultat, trace


def _mesure(m, source, variantes, cibles, indice):
    if m.get("incident") == "F3_mixte":
        raise ValueError("F3 mixte · suspendre pour arbitrage indépendant puis humain")
    if type(m.get("conflit_f1")) is not bool or type(m.get("revue_branche")) is not bool:
        raise ValueError("Déclarations conflit_f1 et revue_branche booléennes requises")
    if m["conflit_f1"]:
        raise ValueError("Conflit F1 déclaré · import suspendu")
    mode = m.get("voie_r5")
    if mode not in _MODES:
        raise ValueError("Marqueur R5 absent ou invalide")
    if "etiquette" in m:
        champs = {"etiquette", "identite_ou_contrainte", "preuve", "contraintes_juridiques_r5"}
        _objet(m, _COMMUN | champs, "Exclusion F3")
        niveaux = m["contraintes_juridiques_r5"]
        if (m["etiquette"] not in ("F3-L", "F3-P") or m["decisions"] != []
                or (mode == "inconnu" and niveaux != ["inconnu"])
                or (mode == "acte" and (len(niveaux) != 1 or "inconnu" in niveaux))
                or (mode == "cumul" and len(niveaux) < 2)):
            raise ValueError("Exclusion F3 ou prérequis R5 incohérents")
        resultat = dict(parts={}, **{k: m[k] for k in champs})
        trace = dict(exclusion=m["etiquette"], decisions=[], voie_r5=mode)
    else:
        resultat, trace = _ordinaires(m, source, variantes, cibles)
    resultat.update({k: m[k] for k in _CHAMPS | {"id", "motif"}})
    # Le format projetable reprend le contrat de masses et ses contrôles R1/R4.
    piece = dict(source, intitule=source["intitule"] + "\n" + source["precision"])
    _qualifier(resultat, piece, variantes, cibles, indice)
    alertes = {
        "exclusion": "exclusion" in trace,
        "compression": trace.get("compression", False),
        "plusieurs_F2": len(trace.get("lacunes", [])) > 1,
        "condition_residuelle": trace.get("condition_residuelle", False),
        "revue_branche": m["revue_branche"] or "revue de branche" in _normaliser(m["motif"]),
        "inconnu_multiple": mode == "inconnu" and len(trace["decisions"]) > 1,
        "mixte": mode == "mixte",
        "cumul": mode == "cumul",
        "alternatives": mode == "alternatives",
    }
    trace["motifs_revue"] = [nom for nom, actif in alertes.items() if actif]
    trace["revue_requise"] = bool(trace["motifs_revue"])
    return resultat, trace


def _examiner(paquet, notes):
    fiches = _perimetre(paquet, notes)
    variantes = _index(paquet["variantes"], "variantes")
    cibles = {t["id"] for t in paquet["themes"]} - {paquet["theme_id"]}
    copie, journal, erreurs = deepcopy(notes), {}, {}
    for fid, fiche in fiches.items():
        lignes = copie[fid]["mesures"]
        for indice, source in enumerate(fiche["mesures"]):
            mid = source["id"]
            try:
                lignes[indice], journal[mid] = _mesure(lignes[indice], source, variantes, cibles, indice + 1)
            except _INVALIDES as exc:
                erreurs[mid] = str(exc)
    return (None if erreurs else copie), journal, erreurs


def verifier_trace(paquet: dict, notes: dict) -> tuple[dict, dict]:
    """Exiger le lot intégral avant de rendre une structure utilisable par R4."""
    try:
        copie, journal, erreurs = _examiner(paquet, notes)
    except _INVALIDES as exc:
        raise ValueError(f"Lot invalide · {exc}") from exc
    if erreurs:
        raise ValueError(str(erreurs))
    return copie, journal


def individuel(paquet: dict, brut: bytes) -> dict:
    """Diagnostiquer toutes les lignes lisibles, sans rendre de projection partielle."""
    try:
        _, journal, erreurs = _examiner(paquet, _lire(brut))
    except _INVALIDES as exc:
        return dict(erreurs={"lot": str(exc)}, revues=[], journal={})
    return dict(erreurs=erreurs, revues=[k for k, t in journal.items() if t["revue_requise"]],
                journal=journal)
