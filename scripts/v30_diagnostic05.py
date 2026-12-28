"""Diagnostic seulement après collision de nom. Aucune projection ni levée du rejet."""
import base64
import gzip

from scripts.v30_gel05 import CAMP, LOTS, OUT, verifier, entree, historiques
from scripts.v30_lecture05 import (exclus, flux, invocation, lisibles, uniques, lire_six,
                                   retransmission)
from scripts.v30_paquets import sha, octets, lire
from scripts.v30_relecture import _lire
from scripts.v30_format05 import individuel
from scripts.v30_bilan05 import PASSES, AXES, valider, synthese, compter


def blocage(empreinte):
    try:
        lire_six(empreinte)
    except ValueError as exc:
        if str(exc) != "Contexte réutilisé ou déplacé":
            raise
    else:
        raise ValueError("Diagnostic réservé à la campagne suspendue")
    traces = lire(OUT / "sessions.json")
    anciens = exclus()
    collision = {k:t["agent"] for k,t in traces.items() if t.get("agent") in anciens}
    if collision != {"A01":"/root/tilleul"} or any(t["contexte"] in anciens for t in traces.values()):
        raise ValueError("Autre incident de contexte")
    uniques(traces, set())
    return collision


def diagnostic_depots(empreinte):
    verifier(empreinte)
    for rep, ext in (("bruts", ".txt"), ("traces", ".json")):
        if {p.name for p in (CAMP / rep).iterdir()} != {k+ext for k in LOTS}:
            raise ValueError("Inventaire non conforme")
    traces = {k: lire(CAMP / f"traces/{k}.json") for k in LOTS}
    for chemin in (CAMP / "incidents").glob("*.json"):
        incident = lire(chemin)
        if (chemin.stem != incident["lot"] or not incident["contexte"]
                or not retransmission(incident, *entree(chemin.stem, empreinte))):
            raise ValueError("Retransmission interdite")
    blocage(empreinte)
    if traces != lire(OUT / "sessions.json"):
        raise ValueError("Traces divergentes du registre")
    sorties = {}
    for k, t in traces.items():
        appel, digest = invocation(k, empreinte)
        if t["appel_sha256"] != digest or (k.startswith("A") and
                (t["agent"], t["contexte"]) != (appel["agent"], appel["repertoire"])):
            raise ValueError("Contexte divergent de l'appel")
        guide, paquet = entree(k, empreinte)
        brut = (CAMP / f"bruts/{k}.txt").read_bytes()
        if k.startswith("G"):
            archive = lire(CAMP / f"flux/{k}.json")["gzip_base64"]
            reponse, extrait = flux(gzip.decompress(base64.b64decode(archive, validate=True)))
            if brut != reponse or any(t[cle] != v for cle, v in extrait.items()):
                raise ValueError("Flux agy divergent")
        if (t["gel_sha256"], t["guide_sha256"], t["paquet_sha256"], t["brut_sha256"]) != (
                empreinte, sha(guide), sha(paquet), sha(brut)):
            raise ValueError("Scellé divergent")
        sorties[k] = (_lire(paquet), brut)
    return traces, sorties


def verifier_depots(empreinte):
    traces, lots = diagnostic_depots(empreinte)
    controles = {}
    for k, (p, b) in lots.items():
        v = individuel(p, b)
        ids = {m["id"] for f in p["fiches"] for m in f["mesures"]}
        absents = sorted(ids - lisibles(p, b).keys())
        controles[k] = dict(brut_sha256=sha(b), trace_sha256=sha(octets(traces[k])),
                            erreurs=v["erreurs"], revues=v["revues"], formes=len(v["journal"]),
                            non_appariables=absents)
    return controles


def pieces(empreinte, passe):
    """Tout contrôler, y compris les alertes, sans indiquer leur provenance."""
    if passe not in ("lecture", "verification"):
        raise ValueError("Passe inconnue")
    _, lots = diagnostic_depots(empreinte)
    index, dossiers = {}, {}
    for k, (p, brut) in lots.items():
        selection = lisibles(p, brut)
        if not selection:
            continue
        notes = _lire(brut)
        bloc = {}
        for f in p["fiches"]:
            note = notes.get(f["id"])
            rows = {}
            for m in f["mesures"]:
                if m["id"] not in selection:
                    continue
                r = selection[m["id"]]
                cle = k+"/"+m["id"]
                code = sha((passe+empreinte+cle).encode())[:12]
                if code in index:
                    raise ValueError("Collision")
                index[code] = cle
                rows[code] = dict(piece={x:m[x] for x in ("intitule", "precision")},
                                  lecture={x:y for x,y in r.items() if x != "id"})
            if not rows:
                continue
            bloc[sha(octets(list(rows)))[:10]] = dict(
                fiche={x:y for x,y in note.items() if x != "mesures"}, mesures=rows)
        ident = sha(octets(sorted(bloc)))[:12]
        dossiers[ident] = dict(theme=p["theme_id"], variantes=p["variantes"],
                               themes=p["themes"], fiches=dict(sorted(bloc.items())))
    return index, dossiers


def revues(empreinte):
    traces, _ = diagnostic_depots(empreinte)
    vus = exclus() | {t["contexte"] for t in traces.values()} | {
        t["agent"] for t in traces.values() if "agent" in t}
    repertoires = {t["repertoire"] for t in (lire(OUT / f"appels/{k}.json") for k in LOTS)}
    avis = {}
    registre = lire(OUT / "controleurs.json")
    if set(registre) != set(PASSES):
        raise ValueError("Passes manquantes")
    for passe in PASSES:
        index, paquets = pieces(empreinte, passe)
        candidats = registre[passe]
        if set(candidats) != set(paquets):
            raise ValueError("Registre incomplet")
        avis[passe] = {}
        for cle, dossier in paquets.items():
            t = candidats[cle]
            b = (OUT / passe / (cle+".json")).read_bytes()
            if (t != lire(OUT / "attestations" / passe / (cle+".json"))
                    or not t["repertoire"] or t["repertoire"] in repertoires
                    or t["contexte"] in vus or not t["contexte"].startswith("/root/")
                    or t["fork_turns"] != "none" or t["brut"] != sha(b)
                    or t["entree"] != sha(octets(dossier))):
                raise ValueError("Revue non indépendante ou divergente")
            vus.add(t["contexte"])
            repertoires.add(t["repertoire"])
            codes = [k for f in dossier["fiches"].values() for k in f["mesures"]]
            retour = _lire(b)
            valider(retour, codes)
            avis[passe].update({index[k]: v for k, v in retour.items()})
        if set(avis[passe]) != set(index.values()):
            raise ValueError("Avis absents")
    return avis



def bilan(empreinte):
    controles = verifier_depots(empreinte)
    avis = revues(empreinte)
    h = historiques()
    etat = synthese(controles, avis, h)
    vus = lire(OUT.parent / "lecture04/revues.json")
    a,b = [avis[p] for p in PASSES]
    anciens = set(h["axes"]) | set(h["incidents"])
    nouveaux = etat["axes_nouveaux"]
    etat["nouvelles_sur_examen_precedent"] = compter(set(nouveaux) & vus.keys())
    etat["nouvelles_sur_premier_examen"] = compter(set(nouveaux) - vus.keys())
    etat["nouvelles_corroborees"] = compter(
        k for k,xs in nouveaux.items() if any(a[k][x] != "recevable" and b[k][x] != "recevable" for x in xs))
    etat["sans_objection_sur_17"] = compter(anciens.intersection(a) - set(etat["reserves"]["ids"])
                                            - set(etat["incidents"]["ids"]))
    etat["accord_sur_un_defaut"] = compter(
        k for k in a if any(a[k][x] != "recevable" and b[k][x] != "recevable" for x in AXES))
    etat["objections_par_axe"] = {
        x:compter(k for k in a if a[k][x] != "recevable" or b[k][x] != "recevable") for x in AXES}
    etat["inconnues_sans_reserve"] = compter(set(etat["inconnues"]["ids"]) - set(etat["reserves"]["ids"]))
    etat["axes_historiques"] = {
        k:dict(axe=x, avis=[a[k][x],b[k][x]]) for k,x in h["historiques"].items() if k in a}
    etat.update(comparaison_possible=False, collision_nom=blocage(empreinte))
    return etat
