"""Deux passes sur les mêmes pièces, sans rapprochement des notes en cas de réserve."""
from scripts.v30_lecture05 import verifier_depots, pieces, lire_six, exclus
from scripts.v30_gel05 import BASE, OUT, ROOT, historiques
from scripts.v30_paquets import sha, octets, lire
from scripts.v30_relecture import _lire, projeter
from scripts.v30_format05 import verifier_trace
from scripts.v30_accord import rapport
from scripts.v30_effets04 import distance
from scripts.validate_politique import budgets

AXES = ("voie", "domaine", "retrait", "coherence")
PASSES = ("lecture", "verification")


def valider(avis, attendus):
    if not isinstance(avis, dict) or set(avis) != set(attendus):
        raise ValueError("Revue incomplète")
    for a in avis.values():
        if (set(a) != {*AXES, "motif", "inconnue"}
                or type(a["inconnue"]) is not bool
                or not isinstance(a["motif"], str) or not a["motif"].strip()
                or any(a[x] not in ("recevable", "reserve", "erreur") for x in AXES)):
            raise ValueError("Revue invalide")


def revues(empreinte):
    traces, _ = lire_six(empreinte)
    vus = exclus() | {t["contexte"] for t in traces.values()} | {
        t["agent"] for t in traces.values() if "agent" in t}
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
            if (t["contexte"] in vus or not t["contexte"].startswith("/root/")
                    or t["fork_turns"] != "none" or t["brut"] != sha(b)
                    or t["entree"] != sha(octets(dossier))):
                raise ValueError("Revue non indépendante ou divergente")
            vus.add(t["contexte"])
            codes = [k for f in dossier["fiches"].values() for k in f["mesures"]]
            retour = _lire(b)
            valider(retour, codes)
            avis[passe].update({index[k]: v for k, v in retour.items()})
        if set(avis[passe]) != set(index.values()):
            raise ValueError("Avis absents")
    return avis


def compter(cles):
    ids = sorted(set(cles))
    return dict(occurrences=len(ids), mesures=len({k.split("/")[1] for k in ids}), ids=ids)


def synthese(controles, avis, h):
    a, b = [avis[p] for p in PASSES]
    if set(a) != set(b):
        raise ValueError("Deux examens requis")
    erreurs = {lot+"/"+mid for lot, t in controles.items() for mid in t["erreurs"] if mid != "lot"}
    lots = [lot for lot, t in controles.items() if "lot" in t["erreurs"]]
    absences = {lot+"/"+mid for lot,t in controles.items() for mid in t.get("non_appariables", [])}
    ouverts = {k: [x for x in AXES if any(v[k][x] != "recevable" for v in (a, b))] for k in a}
    nouveaux = {k: [x for x in xs if x not in h["axes"].get(k, [])] for k,xs in ouverts.items()}
    requis = {lot+"/"+mid for lot,t in controles.items() for mid in t["revues"]}
    requis.update(set(h["axes"]) | set(h["incidents"]) | set(h["historiques"]) | erreurs)
    absents = requis - a.keys()
    return dict(
        lots_rejetes=lots, non_appariables=compter(absences), incidents=compter(erreurs),
        formes_recevables=sum(t["formes"] for t in controles.values()),
        incidents_initiaux_leves=compter(k for k in h["incidents"] if k in a and k not in erreurs
                                        and k.split("/")[0] not in lots),
        objections_levees=compter(k for k, xs in h["axes"].items()
                                 if k in a and not set(xs).intersection(ouverts[k])),
        axes_leves={k:[x for x in xs if k in a and x not in ouverts[k]] for k,xs in h["axes"].items()},
        historiques_leves=compter(k for k,x in h["historiques"].items() if k in a and x not in ouverts[k]),
        revues=compter(a), revues_absentes=compter(absents),
        reserves=compter(k for k in a if ouverts[k]),
        nouvelles=compter(k for k in a if nouveaux[k]),
        axes_nouveaux={k:xs for k,xs in nouveaux.items() if xs},
        inconnues=compter(k for k in a if a[k]["inconnue"] or b[k]["inconnue"]),
        inconnues_confirmees=compter(k for k in a if a[k]["inconnue"] and b[k]["inconnue"]),
        erreurs_signalees=compter(k for k in a if any(v[k][x]=="erreur" for x in AXES for v in (a,b))),
        erreurs_confirmees=compter(k for k in a if any(a[k][x]==b[k][x]=="erreur" for x in AXES)),
        comparaison_possible=(not lots and not erreurs and not absents and len(a)==120
                              and not any(ouverts.values()) and len(controles)==6
                              and sum(t["formes"] for t in controles.values())==120),
        go_v3_1=False, validation_externe_ouverte=False)


def bilan(empreinte):
    return synthese(verifier_depots(empreinte), revues(empreinte), historiques())


def identites(notes):
    """Un même booléen ne prouve pas l'identité de la règle candidate."""
    resultat = {}
    for fid, a in notes["A"].items():
        b = notes["G"][fid]
        motifs = []
        if a["niveau2"] and b["niveau2"] and a["motif_n2"] != b["motif_n2"]:
            motifs.append("niveau2")
        for x,y in zip(a["mesures"], b["mesures"], strict=True):
            if (x["etiquette"] in ("F3-L", "F3-P") and x["etiquette"] == y["etiquette"]
                    and any(x[k] != y[k] for k in ("identite_ou_contrainte", "preuve"))):
                motifs.append(x["id"])
        if motifs:
            resultat[fid] = motifs
    return resultat


def comparer(empreinte):
    etat = bilan(empreinte)
    if not etat["comparaison_possible"] or etat != lire(OUT / "bilan.json"):
        raise ValueError("Comparaison suspendue")
    _, lots = lire_six(empreinte)
    montants = budgets(ROOT, {p["theme_id"] for p,_ in lots.values()})
    series = dict(A={}, G={})
    decisions = dict(A={}, G={})
    for k, (p, brut) in lots.items():
        notes, _ = verifier_trace(p, _lire(brut))
        decisions[k[0]].update(notes)
        series[k[0]].update(projeter(p, notes, montants[p["theme_id"]]))
    meta = lire(BASE / "coffre/meta.json")
    r = rapport(series["A"], series["G"], meta)
    if (r["global"]["n_fiches"], r["global"]["n_mesures"]) != (18, 60):
        raise ValueError("Périmètre divergent")
    controles = identites(decisions)
    r.update(statut="avant_arbitrage", validation_humaine=None, go_v3_1=False,
             identites_a_verifier_par_tiers=controles,
             arret_critique=bool(r["tiers_requis"] or controles), gel_sha256=empreinte)
    ancien = {x:lire(BASE / f"reprise02/projections/{x}.json") for x in "AG"}
    changements = lire(OUT / "ecarts.json")
    lignes = {}
    for fid, statut in changements.items():
        avant, apres = (distance(v["A"][fid], v["G"][fid]) for v in (ancien, series))
        lignes[fid] = dict(**statut, avant=avant, apres=apres, variation=apres-avant)
    return r, lignes
