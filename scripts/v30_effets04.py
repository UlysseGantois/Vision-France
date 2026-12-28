"""Indicateurs de progression .04, sans jamais rouvrir ni comparer les notes .03."""
from scripts import v30_lecture04 as run
from scripts.v30_paquets import BASE, sha, octets


def pieces():
    """Unité de contrôle documentaire fixée à la mesure, grappe à la fiche."""
    changements = {}
    for n in ("06", "01", "18"):
        p = run.lire(BASE / "reprise02/aveugle" / f"{n}.json")
        q = run.lire(run.REP / "aveugle" / f"{n}.json")
        if p["variantes"] != q["variantes"] or p["themes"] != q["themes"]:
            raise ValueError("Référentiels différents")
        for a, b in zip(p["fiches"], q["fiches"], strict=True):
            if dict(a, mesures=b["mesures"]) != b:
                raise ValueError("Paire non identifiable")
            marques = []
            for x, y in zip(a["mesures"], b["mesures"], strict=True):
                if dict(x, precision=y["precision"]) != y:
                    raise ValueError("Changement au-delà de la précision")
                if x != y:
                    marques.append(x["id"])
            changements[a["id"]] = dict(theme=n, mesures=len(a["mesures"]), modifiees=marques)
    return changements


def paquets_revue(dossier):
    """Extraire les seules occurrences à examiner. Aucun nom de modèle ni avis antérieur."""
    c = run.controles()
    if octets(c) != (run.OUT / "controle.json").read_bytes():
        raise ValueError("Contrôle divergent")
    cibles = run.requis(c)
    # Inclure les lignes en erreur pour en diagnostiquer la cause, jamais pour les corriger.
    cibles.update(f"{lot}/{mid}" for lot, t in c.items() for mid in t["erreurs"] if mid != "lot")
    clefs = {}
    for lot in run.LOTS:
        p, b, _ = run.relire(lot)
        if "lot" in c[lot]["erreurs"]:
            continue
        notes = run.decoder(b.decode("utf-8-sig"))
        lignes = {}
        for f in p["fiches"]:
            for m, r in zip(f["mesures"], notes[f["id"]]["mesures"], strict=True):
                cle = f"{lot}/{m['id']}"
                if cle in cibles:
                    code = sha((run.EMPREINTE + cle).encode())[:8]
                    if code in clefs:
                        raise ValueError("Collision")
                    clefs[code] = cle
                    lignes[code] = dict(piece={k:m[k] for k in ("intitule", "precision")},
                                        lecture={k:v for k,v in r.items() if k != "id"})
        for i in range(0, len(lignes), 6):
            bloc = sorted(lignes)[i:i+6]
            nom = sha(octets(bloc))[:10]
            rep = dossier / nom
            run.sauvegarder(rep / "guide.md", run.entree(lot)[0])
            run.sceller(rep / "extraits.json", dict(variantes=p["variantes"], theme_id=p["theme_id"],
                                                    themes=p["themes"], cas={k:lignes[k] for k in bloc}))
            print(nom, len(bloc))
    if set(clefs.values()) != cibles:
        raise ValueError("Examen incomplet")
    run.sceller(dossier / "index.json", clefs)


def distance(a, b):
    return sum(abs(x-y) for x,y in zip(a["masses"], b["masses"], strict=True)) / 2


def progression():
    """Uniquement pour les lectures complètes recevables. Deltas descriptifs appariés."""
    series, accord = run.comparer()
    ancien = {s:run.lire(BASE / f"reprise02/projections/{s}.json") for s in "AG"}
    meta = run.lire(BASE / "coffre/meta.json")
    historique = run.lire(run.OUT.parent / "reprise02/accord.json")
    recalcule = run.rapport(ancien["A"], ancien["G"], meta)
    if any(recalcule[k] != historique[k] for k in ("global", "par_theme", "par_strate", "sensibilite_2027")):
        raise ValueError("Échec du rejeu de la référence")
    def delta(f):
        avant, apres = (distance(v["A"][f], v["G"][f]) for v in (ancien, series))
        return dict(avant=avant, apres=apres, variation=apres-avant)
    info = pieces()
    lignes = {f:delta(f) for f in info}
    groupes = {"toutes":list(info), "inchangees":[f for f,v in info.items() if not v["modifiees"]],
               "modifiees":[f for f,v in info.items() if v["modifiees"]],
               "2027":[f for f in info if str(meta[f]["millesime_source"])=="2027"]}
    synthese = {}
    for nom, ids in groupes.items():
        def resume(v):
            r = run.rapport({f:v["A"][f] for f in ids}, {f:v["G"][f] for f in ids},
                            {f:meta[f] for f in ids})["global"]
            return dict(mae=r["mae_masses_pts"], kappa=r["etiquettes"]["kappa_cohen"],
                        accord=r["etiquettes"]["accord_brut_pct"], ecarts_r1=r["r1"]["desaccords"])
        d = [lignes[f]["variation"] for f in ids]
        retrait = [(sum(d)-x)/(len(d)-1) for x in d] if len(d)>1 else []
        synthese[nom] = dict(n=len(d), avant=resume(ancien), apres=resume(series),
                             variation_mae=sum(d)/len(d), ameliorations=sum(x<0 for x in d),
                             stables=d.count(0), degradations=sum(x>0 for x in d),
                             plage_retrait_une_fiche=[min(retrait),max(retrait)] if retrait else None)
    return dict(pieces=info, fiches=lignes, comparaison=synthese, decision=accord["decision"])
