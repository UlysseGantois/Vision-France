"""Une seule campagne. Dépôt sans correction, vérification hors ligne et revue aveugle."""
import gzip
import base64
from collections import Counter

from scripts.v30_gel05 import BASE, OUT, CAMP, LOTS, MODELES, entree, verifier
from scripts.v30_paquets import lire, sha, sceller, octets
from scripts.v30_campagne03 import sauvegarder
from scripts.v30_relecture import _lire
from scripts.v30_format05 import individuel


def requete(guide, paquet):
    return dict(event="user", message=dict(content=[
        dict(type="text", text=b.decode()) for b in (guide, paquet)]))


def flux(data):
    debut, fin, etapes = [], [], set()
    for ligne in data.splitlines():
        if not ligne.strip():
            continue
        ev = _lire(ligne)
        if fin or (not debut and ev["event"] != "init"):
            raise ValueError("Événements désordonnés")
        if ev["event"] == "init":
            if debut:
                raise ValueError("Reprise interdite")
            debut.append(ev)
        elif ev["event"] == "step_update":
            etapes.add(ev["step_update"]["step_type"])
        elif ev["event"] == "result":
            fin.append(ev["result"])
        else:
            raise ValueError("Événement imprévu")
        for objet in (ev, ev.get("step_update", {}), ev.get("result", {}), ev.get("init", {})):
            if objet.get("conversation_id", debut[0]["conversation_id"]) != debut[0]["conversation_id"]:
                raise ValueError("Mélange de contextes")
    init, = debut
    resultat, = fin
    return resultat.pop("response").encode(), dict(
        contexte=init["conversation_id"], modele=init["init"]["model"],
        resultat=resultat, etapes=sorted(etapes), evenements_sha256=sha(data))


def recevable(trace):
    ident = trace["contexte"]
    if not isinstance(ident, str) or not ident.strip() or ident.strip() != ident:
        raise ValueError("Contexte invalide")
    if trace["modele"] != MODELES[trace["lot"][0]]:
        raise ValueError("Modèle divergent")
    if trace["lot"].startswith("G"):
        fin = trace["resultat"]
        if (type(trace["code"]) is not int or trace["code"] != 0
                or fin["conversation_id"] != ident or fin["status"] != "SUCCESS"
                or type(fin["num_turns"]) is not int or fin["num_turns"] != 1
                or fin.get("finished_reason") == "print_timeout"
                or trace["etapes"] != ["agent_response", "user_input"]):
            raise ValueError("Trace agy non recevable")
    elif trace["fork_turns"] != "none" or not trace["agent"].startswith("/root/"):
        raise ValueError("Lecture non isolée")
    return ident


def uniques(traces, interdits):
    if set(traces) != set(LOTS):
        raise ValueError("Six traces requises")
    vus = set(interdits)
    for k, t in traces.items():
        ids = [recevable(t)]
        if k.startswith("A"):
            ids.append(t["agent"])
        if t["lot"] != k or any(i in vus for i in ids) or len(set(ids)) != len(ids):
            raise ValueError("Contexte réutilisé ou déplacé")
        vus.update(ids)


def exclus():
    ids = set()
    for dossier in [BASE / "campagne03/traces", BASE / "lecture04/traces",
                    OUT.parent / "preparation04/essais"]:
        for p in dossier.glob("*-trace.json" if dossier.name == "essais" else "*.json"):
            t = lire(p)
            ids.add(t.get("contexte") or t["resultat"]["conversation_id"])
    ids.add(lire(OUT.parent / "lecture04/incident.json")["resultat"]["conversation_id"])
    ids.update(t["agent"] for t in lire(OUT.parent / "lecture04/sessions-codex.json").values())
    ids.update(lire(OUT / (x+".json"))["contexte"] for x in ("essai", "audit", "jury"))
    ids.add(lire(OUT / "essai.json")["repertoire"])
    for p in (OUT / "essais").glob("rejet*.json"):
        ids.update((lire(p)["contexte"], lire(p)["repertoire"]))
    ids.update({"/root/format", "/root/sources", "/root/verification"})
    ids.update(t["contexte"] for t in lire(OUT.parent / "lecture04/revues.json").values())
    for p in (CAMP / "incidents").glob("*.json"):
        ids.add(lire(p)["contexte"])
    return ids


def retransmission(incident, guide, paquet):
    """Décision de transmission, sans lancer de modèle ni interpréter une note."""
    return (incident.get("type") == "rupture_reseau"
            and incident.get("refus_quota") is False
            and incident.get("reponse") == "" and incident.get("texte_partiel") is False
            and isinstance(incident.get("preuve"), str) and bool(incident["preuve"].strip())
            and incident.get("guide_sha256") == sha(guide)
            and incident.get("paquet_sha256") == sha(paquet)
            and type(incident.get("tentative")) is int and incident["tentative"] == 1)


def invocation(lot, empreinte):
    p = OUT / f"appels/{lot}.json"
    t = _lire(p.read_bytes())
    guide, paquet = entree(lot, empreinte)
    if (t["lot"] != lot or t["modele"] != MODELES[lot[0]] or t["gel_sha256"] != empreinte
            or t["guide_sha256"] != sha(guide) or t["paquet_sha256"] != sha(paquet)
            or not t["repertoire"] or not t["quota"] or not t["capacite"]
            or (lot.startswith("A") and (t["fork_turns"] != "none" or not t["agent"].startswith("/root/")))
            or (lot.startswith("G") and t["reprise"] is not False)):
        raise ValueError("Invocation divergente")
    return t, sha(p.read_bytes())


def importer(lot, dossier, empreinte):
    guide, paquet = entree(lot, empreinte)
    appel, digest = invocation(lot, empreinte)
    if dossier.name != appel["repertoire"]:
        raise ValueError("Répertoire divergent")
    if lot.startswith("A"):
        if [ (dossier / f).read_bytes() for f in ("guide.md", "lot.json")] != [guide, paquet]:
            raise ValueError("Livraison divergente")
        brut = (dossier / "brut.json").read_bytes()
        trace = dict(contexte=dossier.name, **{k:appel[k] for k in ("agent", "modele", "fork_turns")})
    else:
        if _lire((dossier / "input.json").read_bytes()) != requete(guide, paquet):
            raise ValueError("Blocs divergents")
        data = (dossier / "events").read_bytes()
        sceller(CAMP / f"flux/{lot}.json", {"gzip_base64":base64.b64encode(
            gzip.compress(data, mtime=0)).decode("ascii")})
        brut, trace = flux(data)
        trace.update(code=int((dossier / "exit").read_text()))
    sauvegarder(CAMP / f"bruts/{lot}.txt", brut)
    trace.update(lot=lot, appel_sha256=digest, gel_sha256=empreinte, guide_sha256=sha(guide),
                 paquet_sha256=sha(paquet), brut_sha256=sha(brut))
    sceller(CAMP / f"traces/{lot}.json", trace)
    recevable(trace)


def lire_six(empreinte):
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
    uniques(traces, exclus())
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


def lisibles(p, brut):
    """Diagnostic seul. Aucun réordonnancement du brut ni sortie projetable."""
    try:
        notes = _lire(brut)
    except (ValueError, RecursionError):
        return {}
    if not isinstance(notes, dict):
        return {}
    candidats = {}
    comptes = Counter()
    for f in p["fiches"]:
        note = notes.get(f["id"])
        if not isinstance(note, dict) or not isinstance(note.get("mesures"), list):
            continue
        attendus = {m["id"] for m in f["mesures"]}
        for r in note["mesures"]:
            if isinstance(r, dict) and isinstance(r.get("id"), str):
                comptes[r["id"]] += 1
                if r["id"] in attendus:
                    candidats[r["id"]] = r
    return {k:v for k,v in candidats.items() if comptes[k] == 1}


def verifier_depots(empreinte):
    traces, lots = lire_six(empreinte)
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
    _, lots = lire_six(empreinte)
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
