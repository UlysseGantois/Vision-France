"""Campagne V3-0.4. Import hors ligne, contrôles individuels et barrière avant R4."""
from datetime import datetime, timezone
import json

from scripts.v30_accord import rapport
from scripts.v30_campagne03 import sauvegarder
from scripts.v30_contre_audit import decoder
from scripts.v30_paquets import BASE, ROOT, octets, sceller, sha
from scripts.v30_preparation04 import REP, lire, preparer, controler
from scripts.v30_relecture import _lire, projeter
from scripts.v30_trace04 import verifier_trace
from scripts.validate_politique import budgets

CAMP = BASE / "lecture04"
OUT = ROOT / "synthese/v3/pilote/lecture04"
GEL = CAMP / "gel-formel.json"
EMPREINTE = "04a8957fed5c611d2d6363bc78a6cd04917f431dcf547303af539d341773b021"
LOTS = ("A06", "G06", "A01", "G01", "A18", "G18")
SESSIONS = "ad1dad4d5385cafdcaa9b2100b5a6b294250573ae9637e9b71a6c38a59b94f07"


def lecteurs():
    p = OUT / "sessions-codex.json"
    if sha(p.read_bytes()) != SESSIONS:
        raise ValueError("Registre Codex divergent")
    return lire(p)


def gel():
    if sha(GEL.read_bytes()) != EMPREINTE:
        raise ValueError("Gel formel divergent")
    g = lire(GEL)
    for k, p in (("preparation", REP / "gel.json"), ("mandat", OUT / "mandat.json"),
                 ("plan", OUT / "plan.json")):
        if sha(p.read_bytes()) != g[k + "_sha256"]:
            raise ValueError(f"{k} divergent")
    return g


def entree(lot):
    if lot not in LOTS:
        raise ValueError("Lot hors mandat")
    g = gel()
    docs = []
    for nom in ("aveugle/guide.md", f"aveugle/{lot[1:]}.json"):
        b = (REP / nom).read_bytes()
        if sha(b) != g["sha256"][nom]:
            raise ValueError("Entrée altérée")
        docs.append(b)
    return docs


def contexte(lot, trace):
    if lot not in LOTS:
        raise ValueError("Lot hors mandat")
    if lot.startswith("G"):
        r = trace["resultat"]
        if (type(trace["code"]) is not int or trace["code"] != 0 or r["status"] != "SUCCESS"
                or r.get("finished_reason") == "print_timeout"
                or type(r["num_turns"]) is not int or r["num_turns"] != 1
                or trace["etapes"] != ["agent_response", "user_input"]
                or r["conversation_id"] != trace["contexte"]):
            raise ValueError("Exécution agy non recevable")
    elif trace["fork_turns"] != "none":
        raise ValueError("Historique non isolé")
    elif (trace["contexte"] != lecteurs()[lot]["repertoire"]
          or trace["brut_sha256"] != lecteurs()[lot]["brut_sha256"]):
        raise ValueError("Dépôt différent du registre Codex")
    cle = trace["contexte"]
    if not isinstance(cle, str) or not cle.strip() or cle != cle.strip():
        raise ValueError("Contexte invalide")
    return cle


def importer(lot, dossier):
    """Jamais d'appel de modèle. Préserver le brut avant d'évaluer sa syntaxe."""
    guide, paquet = entree(lot)
    modele = gel()["modeles"][lot[0]]
    if lot.startswith("A"):
        if ([(dossier / nom).read_bytes() for nom in ("guide.md", "lot.json")] != [guide, paquet]):
            raise ValueError("Livraison divergente")
        p = dossier / "brut.json"
        brut = p.read_bytes()
        t = dict(contexte=dossier.name, fork_turns="none",
                 depot_utc=datetime.fromtimestamp(p.stat().st_mtime, timezone.utc).isoformat())
    else:
        requete = lire(dossier / "input.json")
        attendu = dict(event="user", message=dict(content=[
            dict(type="text", text=b.decode()) for b in (guide, paquet)]))
        if requete != attendu:
            raise ValueError("Message ou blocs divergents")
        evenements = (dossier / "events").read_bytes()
        session, fin, etapes = [], [], set()
        for ligne in evenements.splitlines():
            if not ligne.strip():
                continue
            e = _lire(ligne)
            if e["event"] == "init":
                session.append(e)
            elif e["event"] == "result":
                fin.append(e["result"])
            elif e["event"] == "step_update":
                etapes.add(e["step_update"]["step_type"])
            else:
                raise ValueError("Événement hors protocole")
        init, = session
        r, = fin
        if init["init"]["model"] != modele:
            raise ValueError("Modèle divergent")
        brut = r.pop("response").encode()
        t = dict(contexte=init["conversation_id"], resultat=r, etapes=sorted(etapes),
                 code=int((dossier / "exit").read_text()), evenements_sha256=sha(evenements))
    if not brut.strip():
        raise ValueError("Réponse vide")
    sauvegarder(CAMP / f"bruts/{lot}.txt", brut)
    t.update(modele=modele, lot=lot, gel_sha256=EMPREINTE, guide_sha256=sha(guide),
             paquet_sha256=sha(paquet), brut_sha256=sha(brut))
    sceller(CAMP / f"traces/{lot}.json", t)
    contexte(lot, t)


def relire(lot):
    guide, paquet = entree(lot)
    t = lire(CAMP / f"traces/{lot}.json")
    b = (CAMP / f"bruts/{lot}.txt").read_bytes()
    if (not b.strip() or t["modele"] != gel()["modeles"][lot[0]] or t["lot"] != lot or t["gel_sha256"] != EMPREINTE
            or t["guide_sha256"] != sha(guide) or t["paquet_sha256"] != sha(paquet)
            or t["brut_sha256"] != sha(b)):
        raise ValueError(f"{lot} · trace divergente")
    return _lire(paquet), b, contexte(lot, t)


def verifier_six():
    for nom, ext in (("bruts", ".txt"), ("traces", ".json")):
        rep = CAMP / nom
        if not rep.is_dir() or {p.name for p in rep.iterdir()} != {k + ext for k in LOTS}:
            raise ValueError(f"{nom} · inventaire des six lots incomplet ou inattendu")
    ids = [relire(lot)[2] for lot in LOTS]
    if len(set(ids)) != 6:
        raise ValueError("Contexte réutilisé")
    exclus = {lire(OUT / "incident.json")["resultat"]["conversation_id"]}
    for p in (OUT.parent / "preparation04/essais").glob("*-trace.json"):
        t = lire(p)
        exclus.add(t["resultat"]["conversation_id"] if "resultat" in t else t["contexte"])
    for p in (BASE / "campagne03/traces").glob("*.json"):
        t = lire(p)
        exclus.add(t["resultat"]["conversation_id"] if "resultat" in t else t["contexte"])
    if set(ids) & exclus:
        raise ValueError("Contexte antérieur")


def individuel(paquet, brut):
    """Examiner toutes les occurrences lisibles, sans en récupérer une partie pour R4."""
    erreurs, revues, journal = {}, [], {}
    exceptions = (KeyError, ValueError, TypeError, IndexError, AttributeError)
    try:
        notes = decoder(brut.decode("utf-8-sig"))
        if not isinstance(notes, dict) or notes.keys() != {f["id"] for f in paquet["fiches"]}:
            raise ValueError("Périmètre des fiches divergent")
        for f in paquet["fiches"]:
            if ([m["id"] for m in notes[f["id"]]["mesures"]] != [m["id"] for m in f["mesures"]]):
                raise ValueError("Ordre ou périmètre des mesures divergent")
    except exceptions as exc:
        return dict(erreurs={"lot": str(exc)}, revues=[], journal={})
    for f in paquet["fiches"]:
        fid = f["id"]
        for src, m in zip(f["mesures"], notes[fid]["mesures"], strict=True):
            mid = src["id"]
            try:
                _, j = verifier_trace(dict(paquet, fiches=[dict(f, mesures=[src])]),
                                      {fid: dict(notes[fid], mesures=[m])})
                t = j[mid]
                journal[mid] = dict(decisions=len(t["decisions"]), voie=t["voie_r5"],
                                    compression=t.get("compression", False),
                                    residu=t.get("condition_residuelle", False),
                                    inverse_modifie=t.get("parts") != t.get("inverse", {}).get("parts"),
                                    revue=t["revue_requise"])
                if t["revue_requise"]:
                    revues.append(mid)
            except exceptions as exc:
                erreurs[mid] = str(exc)
    if not erreurs:
        verifier_trace(paquet, notes)
    return dict(erreurs=erreurs, revues=revues, journal=journal)


def controles():
    verifier_six()
    resultat = {}
    for lot in LOTS:
        paquet, brut, _ = relire(lot)
        resultat[lot] = dict(brut_sha256=sha(brut),
                             trace_sha256=sha((CAMP / f"traces/{lot}.json").read_bytes()),
                             **individuel(paquet, brut))
    return resultat


def requis(controle):
    # Ajouter les cas historiques au contrôle de fond même s'ils ne déclenchent plus d'alerte.
    anciens = lire(REP / "gel.json")["examen"]
    return ({f"{lot}/{mid}" for lot, c in controle.items() for mid in c["revues"]}
            | {f"{lot}/{mid}" for lot, c in controle.items() for mid in c.get("erreurs", {}) if mid != "lot"}
            | {k for k in anciens if k.split("/")[1] in controle[k.split("/")[0]]["journal"]})


def verifier_revues(c, revues, sources, exclus):
    if revues.keys() != requis(c):
        raise ValueError("Inventaire des revues divergent")
    if sources.keys() & exclus:
        raise ValueError("Auto-revue interdite")
    vus = set()
    for cle, r in revues.items():
        ident = r["contexte"]
        code = sha((EMPREINTE + cle).encode())[:8]
        source = sources.get(ident, {}).get(code)
        dimensions = [r[k] for k in ("voie", "retrait", "domaine")]
        if (not set(dimensions) <= {"recevable", "reserve", "sans_objet"}
                or ("reserve" in dimensions and r["close"] is not False)
                or type(r["close"]) is not bool or not r["motif"].strip() or not r["contexte"].strip()
                or source != {k:v for k,v in r.items() if k not in ("contexte", "brut_sha256")}
                or r["brut_sha256"] != c[cle.split("/")[0]]["brut_sha256"]):
            raise ValueError(f"Revue invalide {cle}")
        vus.add((ident, code))
    if vus != {(ident, k) for ident, avis in sources.items() for k in avis}:
        raise ValueError("Avis étranger")
    ouverts = sorted(k for k, r in revues.items() if not r["close"])
    erreurs = {lot: v["erreurs"] for lot, v in c.items() if v["erreurs"]}
    return erreurs, ouverts


def etat():
    controler(REP, *preparer())
    c = controles()
    if octets(c) != (OUT / "controle.json").read_bytes():
        raise ValueError("Contrôle divergent")
    revues = lire(OUT / "revues.json")
    sources = {"/root/"+p.stem:lire(p) for p in sorted((OUT / "avis").glob("*.json"))}
    exclus = {v["agent"] for v in lecteurs().values()} | {relire(lot)[2] for lot in LOTS}
    erreurs, ouverts = verifier_revues(c, revues, sources, exclus)
    return dict(gel_sha256=EMPREINTE, controle_sha256=sha(octets(c)),
                registre_codex_sha256=SESSIONS, avis_sha256=sha(octets(sources)),
                revues_sha256=sha((OUT / "revues.json").read_bytes()),
                erreurs=erreurs, revues_non_resolues=ouverts,
                comparaison_possible=not erreurs and not ouverts,
                go_v3_1=False, validation_externe_ouverte=False)


def comparer():
    instantane = etat()
    if not instantane["comparaison_possible"] or octets(instantane) != (OUT / "etat.json").read_bytes():
        raise ValueError("Comparaison suspendue")
    series = {"A": {}, "G": {}}
    montants = budgets(ROOT, {_lire(entree(k)[1])["theme_id"] for k in LOTS})
    for lot in LOTS:
        p, b, _ = relire(lot)
        notes, _ = verifier_trace(p, decoder(b.decode("utf-8-sig")))
        series[lot[0]].update(projeter(p, notes, montants[p["theme_id"]]))
    meta = BASE / "coffre/meta.json"
    if sha(meta.read_bytes()) != gel()["meta_sha256"]:
        raise ValueError("Métadonnées divergentes")
    accord = rapport(series["A"], series["G"], lire(meta))
    if (accord["global"]["n_fiches"], accord["global"]["n_mesures"]) != (18, 60):
        raise ValueError("Périmètre divergent")
    decision = ("FAIL" if accord["seuils_non_respectes"] else
                "INDETERMINE" if accord["criteres_indefinis"] else
                "ARBITRAGE_REQUIS" if accord["tiers_requis"] else "SEUILS_ATTEINTS")
    accord.update(decision=decision, statut="formel_pre_arbitrage", validation_humaine=None,
                  gel_sha256=EMPREINTE, go_v3_1=False)
    return series, accord


if __name__ == "__main__":
    bilan = etat()
    if octets(bilan) != (OUT / "etat.json").read_bytes():
        raise SystemExit("État divergent")
    if bilan["comparaison_possible"]:
        series, accord = comparer()
        if octets(accord) != (OUT / "accord.json").read_bytes():
            raise SystemExit("Accord divergent")
        for s, valeurs in series.items():
            if octets(valeurs) != (CAMP / f"projections/{s}.json").read_bytes():
                raise SystemExit("Projection divergente")
        print(accord["decision"])
    else:
        if any(p.exists() for p in (OUT / "accord.json", OUT / "progression.json", CAMP / "projections")):
            raise SystemExit("Résultat malgré suspension")
        print("Comparaison suspendue", len(bilan["erreurs"]), "lots avec incidents et",
              len(bilan["revues_non_resolues"]), "revues ouvertes")
