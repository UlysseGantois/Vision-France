"""Contrat B1 v2. Pur, sans chemin de fichier ni liste de cas pilotes."""
from hashlib import sha256
import json
import re

from jsonschema import Draft202012Validator, FormatChecker


def exiger(condition, message):
    if not condition:
        raise ValueError(message)


def lignes(d):
    for mesure in d["mesures"].values():
        for lecture in mesure["lectures"]:
            yield lecture["id"], mesure, lecture


def sources(lecture):
    return [lecture["passage"], *lecture["appuis"]]


def piece(d, p):
    return d["pieces"][d["passages"][p]["piece"]]


def h(objet):
    return sha256(json.dumps(objet, sort_keys=True, ensure_ascii=False).encode()).hexdigest()


def empreinte(d, k):
    p = d["passages"][k]
    identite = {a: v for a, v in piece(d, k).items() if a != "acces"}
    return h(["A", k, identite, p["piece"], p["repere"], p.get("page"),
              p["extrait"], p.get("original")])


def empreintes(d):
    """Les rôles comptent. Aucun lien frère ni avis ne participe au calcul."""
    resultats = {"A-" + k: empreinte(d, k) for k in d["passages"]}
    for cle, m, l in lignes(d):
        preuves = {k: [resultats["A-" + k], d["passages"][k]["contexte"],
                       d["passages"][k]["fond"]] for k in sources(l)}
        cadre = {a: v for a, v in m.items() if a != "lectures"}
        texte = {a: v for a, v in l.items() if a != "liens"}
        interpretation = h(["I", cadre, d["cas"][m["cas"]][:2],
                            d["situations"][m["cas"]], texte, preuves])
        resultats["I-" + cle] = interpretation
        for vision, lien in l["liens"].items():
            resultats[f"L-{cle}-{vision}"] = h(["L", interpretation, vision, lien])
    return resultats


def etats(d):
    """Le dernier avis reste lisible même périmé. Aucun visa par transitivité."""
    etats = {}
    for cible, digest in empreintes(d).items():
        historique = d["avis"].get(cible)
        if not historique:
            etats[cible] = "hors séance"
            continue
        avis = historique[-1]
        etats[cible] = (avis["decision"] if avis["empreinte"] == digest
                        else "à réexaminer (ancien avis · " + avis["decision"] + ")")
    return etats


def valider_format(schema, d, ouverts, visions, questions):
    """Référentiels fournis par l'appelant, aucune ouverture pilotée par les données."""
    Draft202012Validator.check_schema(schema)
    Draft202012Validator(schema, format_checker=FormatChecker()).validate(d)
    exiger(not re.search(r"\w\?\w|\ufffd", json.dumps(d, ensure_ascii=False)), "Encodage")
    ps, ms = d["passages"], d["mesures"]
    exiger(set(d["pieces"]) == {p["piece"] for p in ps.values()}, "Pièce orpheline")
    exiger(set(ps) == {s for _, _, l in lignes(d) for s in sources(l)}, "Passage orphelin")
    exiger(set(d["cas"]) == {m["cas"] for m in ms.values()}, "Cas orphelin")
    exiger(d["situations"].keys() == d["cas"].keys(), "Faits du cas manquants")
    exiger(len({(p["piece"], p["repere"]) for p in ps.values()}) == len(ps), "Doublon de passage")
    ids = set()
    for k, p in ps.items():
        exiger(p["recherche"] in p["extrait"], "Repère de recherche absent")
        if p["fond"] == "ambigu":
            exiger(any(len({l["effet"] for l in m["lectures"] if l["passage"] == k}) > 1
                       for m in ms.values()), "Ambiguïté écrasée")
    for code, m in ms.items():
        t = d["cas"][m["cas"]][0]
        exiger(t in visions and t in questions and t[:2] in ouverts and code[:2] == t[:2], code)
        for l in m["lectures"]:
            cle = l["id"]
            exiger(cle.startswith(code + "-") and cle not in ids, cle)
            ids.add(cle)
            exiger(l["passage"] not in l["appuis"], "Auto-appui")
            for k in sources(l):
                exiger(piece(d, k)["acteur"] in ouverts[t[:2]], "Hors périmètre")
            exiger(set(l["liens"]) <= set(visions[t]), "Vision étrangère au cas")
            exiger(set(l["questions"]) <= questions[t], "Question étrangère au thème")
            motifs = {(v["raison"], v["limite"]) for v in l["liens"].values()}
            exiger(len(motifs) == len(l["liens"]), "Motif unique recopié")
    etat = etats(d)
    exiger(d["avis"].keys() <= etat.keys(), "Avis sans objet")
    for cible, historique in d["avis"].items():
        dates = [a["date"] for a in historique]
        exiger(dates == sorted(dates), "Chronologie des avis")
        if cible.startswith("A-") and etat[cible] == "confirmée":
            exiger(piece(d, cible[2:])["lecture"] in {"texte intégral", "copie de la question"},
                   "Contexte à compléter")
    for cle, m, l in lignes(d):
        confirme = all(etat["A-" + k] == "confirmée" for k in sources(l))
        lecture = etat["I-" + cle]
        exiger(lecture != "conserver" or confirme, "Lecture sans attribution")
        for vision, lien in l["liens"].items():
            decision = etat[f"L-{cle}-{vision}"]
            exiger(decision != "conserver" or lecture == "conserver", "Lien sans lecture")
            if decision == "accord de principe":
                exiger(lien["type"] == "divergence_contre_exemple", "Condition non remplie")
