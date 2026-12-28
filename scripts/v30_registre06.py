"""Historique interne par occurrence. Les avis portent sur une seule réponse à la fois."""
from collections import Counter

from scripts.v30_bilan05 import AXES, PASSES, valider
from scripts.v30_contre_audit import decoder
from scripts.v30_gel05 import BASE, DOC, LOTS, OUT, PREP, lire, sha
from scripts.v30_lecture04 import CAMP as CAMP04
from scripts.v30_relecture import _lire
from scripts.v30_verifier05 import GEL_SHA256

DOS03 = OUT.parent / "campagne03"
DOS04 = OUT.parent / "lecture04"

# Questions de relecture .06, ciblées sur des propositions précises dans les avis.
# Chaque question peut être infirmée par les pièces ou par la réponse d'origine.
QUESTIONS = {
    "A06/Pacd2a02c40-1": ("decoupage", "L’aide demeure-t-elle prescrite sans la hausse, et sur quels critères de besoin ?"),
    "G01/P05a0fa53dc-2": ("lecture", "Retrouver le passage qui ferait du retour au droit commun un refus du projet."),
    "G01/P6854b3ed6a-1": ("perimetre", "Comparer les mêmes usages et horizons avant de traiter une compétence territoriale comme un veto."),
    "G01/P6854b3ed6a-2": ("flux", "Quel texte affecte la majoration sur le gaz aux sorties contractuelles des EPR2 ?"),
    "G01/P7a510b2295-3": ("perimetre", "Distinguer autorisation et avantages. Vérifier quels soutiens subsistent outre-mer."),
    "G01/P84ddd13a29-1": ("contradiction", "Où sont établis le plafond de six et le lancement immédiat indépendamment de la demande ?"),
    "G01/P8f1945a6f8-3": ("flux", "Identifier le versement comparé en R1 et la règle qui remplacerait les aides supprimées."),
    "G01/Peda1e0a9cb-1": ("lecture", "La suppression de l’accise tranche-t-elle le sort de la compensation ?"),
    "G01/Peda1e0a9cb-2": ("flux", "Les deux variations fiscales portent-elles effectivement sur la même taxe ?"),
    "G01/Peda1e0a9cb-3": ("perimetre", "Une part de production renouvelable renseigne-t-elle le volume des aides aux intermittentes ?"),
    "G06/P5ba579578a-2": ("lecture", "Quelle pièce désigne le payeur de la dotation et exclut une exonération ?"),
    "G06/P71c70af977-1": ("contradiction", "Confronter le versement immédiat du cas limite au calendrier laissé ouvert dans le motif."),
    "G06/Pacd2a02c40-4": ("contradiction", "Confronter la couverture intégrale aux droits décrits par génération pour l’âge et la durée."),
    "G06/Pd4405f2b56-1": ("lecture", "Quel âge de remplacement est écrit pour la période entre les deux étapes ?"),
    "G06/Pd4405f2b56-4": ("voie", "En cas de refus, quelle clause fixerait le régime applicable aux autres métiers ?"),
    "G06/Pe4b4ce0410-3": ("lecture", "Le libre choix exclut-il expressément le crédit, le plafond de frais ou une gestion par défaut ?"),
    "G18/P71688e9ef1-3": ("perimetre", "Identifier l’acte conditionné par le mandat puis vérifier son thème propriétaire avant le niveau 2."),
    "G18/Pb60e7d6c60-1": ("voie", "Quelle pièce impose un acte de retrait ou la conclusion du traité avant le vote ?"),
    "G18/Pb60e7d6c60-2": ("decoupage", "Retirer dès l’origine le projet de sortie puis les contrôles et identifier chaque obligation restante."),
    "G18/Pb60e7d6c60-3": ("decoupage", "Le texte prescrit-il encore une consultation sur l’appartenance sans la règle de primauté, et réciproquement ?"),
    "G18/Pb60e7d6c60-4": ("flux", "Quels versements et retours bruts cesseraient nécessairement à solde net nul ?"),
}

TESTS = {
    "voie": ("Procédure et effet d’un refus", "Vérifier l’acte, la condition et le repli dans chaque branche. Garder la procédure inconnue si la pièce se tait."),
    "retrait": ("Nombre de décisions et poids", "Retirer chaque prescription dès l’origine dans les deux sens, puis en groupe. Distinguer maintien de la règle et exécution."),
    "domaine": ("Périmètre et destination", "Comparer les bénéficiaires, dates, conditions et sacrifices. Chercher un cas qui sépare les deux interprétations."),
    "coherence": ("Cohérence de la mesure et de la fiche", "Confronter le motif à la déclaration et aux citations, puis vérifier les conséquences R1, F3 et niveau 2 dans la fiche entière."),
    "forme": ("Recevabilité de la trace", "Rejouer le contrôle sur la réponse scellée et distinguer un défaut du détecteur d’une donnée absente."),
}


def _avis05(cles):
    """Retrouver les codes aveugles par passe, sans relancer le circuit de notation."""
    controles = lire(OUT / "controleurs.json")
    avis = {k: {} for k in cles}
    for passe in PASSES:
        index = {sha((passe + GEL_SHA256 + k).encode())[:12]: k for k in cles}
        if len(index) != len(cles):
            raise ValueError("Collision de codes de revue")
        for fichier, trace in sorted(controles[passe].items()):
            chemin = OUT / passe / (fichier + ".json")
            brut = chemin.read_bytes()
            if sha(brut) != trace["brut"]:
                raise ValueError("Empreinte de revue divergente")
            lignes = _lire(brut)
            valider(lignes, lignes.keys())
            for code, ligne in lignes.items():
                if code not in index:
                    raise ValueError("Revue inconnue ou en double")
                cle = index.pop(code)
                avis[cle][passe] = dict(**ligne, source=f"lecture05/{passe}/{chemin.name}#{code}")
        if index:
            raise ValueError("Avis manquant en .05")
    return avis


def _qualification(avis):
    axes = [x for x in AXES if any(a[x] != "recevable" for a in avis.values())]
    communs = [x for x in axes if all(a[x] != "recevable" for a in avis.values())]
    erreurs = [x for x in axes if all(a[x] == "erreur" for a in avis.values())]
    return dict(axes=axes, axes_reserve_conjoints=communs, axes_erreur_conjoints=erreurs,
                erreur_corroboree=bool(erreurs), avis=avis)


def _forme04(lot, fiche, mid):
    """Conserver les indices bruts qui permettent de contester une alerte de forme."""
    document = _lire((CAMP04 / f"bruts/{lot}.txt").read_bytes())
    mesure, = [m for m in document[fiche]["mesures"] if m["id"] == mid]
    motif = mesure["motif"]
    negations = [s for s in ("sans conflit F1", "pas de conflit F1") if s in motif]
    if negations and mesure.get("theme_cible"):
        diagnostic = "Faux positif lexical documenté en .04"
    elif len(mesure["decisions"]) != len(mesure["preuves"]):
        diagnostic = "Cardinalités divergentes avant arrondi"
    elif motif.count("[R5 mixte]") > 1:
        diagnostic = "Marqueur R5 mixte répété"
    else:
        diagnostic = "Incident à instruire"
    return dict(diagnostic=diagnostic, negations=negations, theme_cible=mesure.get("theme_cible"),
                decisions=len(mesure["decisions"]), preuves=len(mesure["preuves"]),
                marqueurs_mixtes=motif.count("[R5 mixte]"),
                source=f"politique/v3/lecture04/bruts/{lot}.txt#{fiche}/mesures/{mid}",
                analyse="lecture04/rapport.md")


def _historiques():
    revues03 = lire(DOS03 / "revues.json")
    revues04 = lire(DOS04 / "revues.json")
    etat04 = lire(DOS04 / "etat.json")
    incidents = {lot + "/" + mid: erreur for lot, lignes in etat04["erreurs"].items()
                 for mid, erreur in lignes.items()}
    cas = lire(DOS04 / "bilan.json")["cas_documentaires"]
    tiers = {}
    for i in range(2):
        fichier = DOS04 / f"tiers/avis{i}.txt"
        brut = fichier.read_bytes()
        if sha(brut) != lire(DOS04 / f"tiers/trace{i}.json")["reponse_sha256"]:
            raise ValueError("Contre-audit divergent")
        for code, avis in decoder(brut.decode()).items():
            if code in tiers:
                raise ValueError("Avis du tiers répété")
            tiers[code] = dict(**avis, source=f"lecture04/tiers/{fichier.name}#{code}")
    if set(cas) != set(revues03) or set(tiers) != {v["code"] for v in cas.values()}:
        raise ValueError("Suivi historique incomplet")
    ouverts = {k for k, v in revues04.items() if not v["close"]}
    if ouverts != set(etat04["revues_non_resolues"]):
        raise ValueError("Réserves .04 divergentes")
    return revues03, revues04, incidents, cas, tiers, ouverts


def _perimetre():
    index = {}
    for numero in sorted({lot[1:] for lot in LOTS}):
        paquet = lire(PREP / f"aveugle/{numero}.json")
        for f in paquet["fiches"]:
            for m in f["mesures"]:
                for lot in LOTS:
                    if lot[1:] != numero:
                        continue
                    cle = lot + "/" + m["id"]
                    if cle in index or not m["id"].startswith(f["id"] + "-"):
                        raise ValueError("Occurrence répétée ou fiche incohérente")
                    index[cle] = dict(lot=lot, theme=numero, fiche=f["id"], mesure=m["id"])
    return index


def _traitements(axes):
    return [dict(axe=x, impact_possible=TESTS[x][0], traitement=TESTS[x][1]) for x in axes]


def registre():
    """Une clé lot/mesure, des examens distincts par édition, sans correction de note."""
    anciens, examens, incidents, cas, tiers, ouverts = _historiques()
    blocages = ouverts | incidents.keys()
    index = _perimetre()
    revues = _avis05(index)
    suivi = {k: _qualification(v) for k, v in revues.items()}
    reserves = {k for k, v in suivi.items() if v["axes"]}
    doubles = {k for k, v in suivi.items() if v["erreur_corroboree"]}
    bilan = lire(OUT / "bilan.json")
    if (set(bilan["revues"]["ids"]) != index.keys() or set(bilan["reserves"]["ids"]) != reserves
            or doubles != set(bilan["erreurs_confirmees"]["ids"]) or doubles != QUESTIONS.keys()):
        raise ValueError("Inventaire .05 divergent")
    registre04 = lire(OUT / "registre.json")
    controle = lire(DOC / "controle.json")
    recherche = lire(DOC / "perimetre.json")["mesures"]
    occurrences = {}
    for cle in sorted(anciens.keys() | blocages | reserves):
        item = occurrences[cle] = index[cle]
        mid = item["mesure"]
        editions = item["editions"] = {}
        if cle in anciens:
            revue = anciens[cle]
            axe = cas[cle]["axe"].split("_")[0]
            editions["03"] = dict(axes=[axe], close=revue["cloture_sans_modification"],
                                   avis=revue, source=f"campagne03/revues.json#{cle}",
                                   traitements=_traitements([axe]))
        if cle in examens:
            avis = examens[cle]
            axes = [x for x in ("voie", "retrait", "domaine") if avis[x] == "reserve"]
            if cle in incidents:
                axes.append("forme")
            ligne = editions["04"] = dict(axes=axes, blocage=cle in blocages,
                                          incident=incidents.get(cle), avis=avis,
                                          source=f"lecture04/revues.json#{cle}",
                                          traitements=_traitements(axes))
            if cle in cas:
                ligne["suivi_03"] = cas[cle]
                ligne["tiers"] = tiers[cas[cle]["code"]]
            if cle in incidents:
                ligne["forme"] = _forme04(item["lot"], item["fiche"], mid)
            if cle in blocages:
                doc = registre04["mesures"][mid]
                ligne["instruction"] = dict(question=doc["question"], issues=doc["issues"],
                                             hypotheses=doc["causes"], constat=doc["occurrences"][cle],
                                             recherche=recherche[mid], controle_sources=controle.get(mid))
        actuel = editions["05"] = suivi[cle]
        actuel["traitements"] = _traitements(actuel["axes"])
        actuel["piece"] = f"politique/v3/preparation05/aveugle/{item['theme']}.json#{item['fiche']}/mesures/{mid}"
        actuel["source_reponse"] = f"politique/v3/lecture05/bruts/{item['lot']}.txt#{item['fiche']}/mesures/{mid}"
        if cle in doubles:
            famille, question = QUESTIONS[cle]
            actuel["hypothese_a_verifier"] = dict(famille=famille, question=question)

    ensembles = {"03": set(anciens), "04": blocages, "05": reserves}
    croisements = Counter("+".join(e for e, ids in ensembles.items() if k in ids) for k in occurrences)
    return dict(
        perimetre="Diagnostic interne. Une occurrence désigne la réponse d’un lot à une mesure. "
                  "Les axes sont des catégories de contrôle. Les motifs de chaque passe font foi "
                  "pour examiner si les objections visent le même fait. Les impacts sont possibles.",
        sources="Chemins des avis relatifs à synthese/v3/pilote. Les motifs historiques sont conservés à l’identique.",
        legende_04=registre04["legende"],
        portee_04=registre04["portee"],
        axes_05=lire(OUT / "consigne-revue.json")["axes"],
        effectifs=dict(cas_03=len(anciens), ouverts_03=sum(not v["cloture_sans_modification"] for v in anciens.values()),
                       examens_04=len(examens), reserves_04=len(ouverts), incidents_04=len(incidents),
                       blocages_04=len(blocages), examens_05=len(index) * len(PASSES),
                       reserves_05=len(reserves), mesures_en_reserve_05=len({index[k]["mesure"] for k in reserves}),
                       reserves_conjointes_05=sum(bool(v["axes_reserve_conjoints"]) for v in suivi.values()),
                       erreurs_corroborees_05=len(doubles), occurrences_distinctes=len(occurrences),
                       mesures_distinctes=len({v["mesure"] for v in occurrences.values()}),
                       recoupements=dict(sorted(croisements.items()))),
        occurrences=occurrences,
    )
