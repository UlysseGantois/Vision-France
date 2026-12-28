"""Lecture rétrospective, sans chemin de publication ni modification des contrôles."""
from collections import Counter
from fractions import Fraction
from hashlib import sha256
from itertools import islice
from statistics import mean

from scripts import v30_accord as r4, v30_relecture as reprise
from scripts.v30_contre_audit import decoder
from scripts.v30_format05 import verifier_trace as trace05
from scripts.v30_masses import _hamilton
from scripts.v30_paquets import BASE, ROOT, lire
from scripts.v30_quarts03 import calculer
from scripts.v30_trace03 import verifier_trace as trace03
from scripts.v30_trace04 import verifier_trace as trace04

P = ROOT / "synthese/v3/pilote"
D = P / "diagnostic06"
EDITIONS = {"02": "reprise02", "03": "reprise03", "04": "preparation04", "05": "preparation05"}
SEUILS = lire(r4.PROTOCOLE)["double_evaluation_a_priori"]["seuils_numeriques_reprise"]
INCIDENTS = {"P71688e9ef1-2": "G18", "Pb60e7d6c60-2": "G18",
             "Pd4405f2b56-4": "G06", "P6854b3ed6a-1": "A01"}


def scelles():
    plan = lire(D / "plan.json")
    if sha256((D / "plan-initial.json").read_bytes()).hexdigest() != plan["sha256_initial"]:
        raise ValueError("Préenregistrement altéré")
    if sha256((D / "empreintes.json").read_bytes()).hexdigest() != plan["sha256_empreintes"]:
        raise ValueError("Inventaire altéré")
    for nom, attendu in lire(D / "empreintes.json").items():
        b = (ROOT / nom).read_bytes()
        if not ("politique/v3/" in nom or "pilote/" in nom) or nom.endswith("audit-f2-03.json"):
            b = b.replace(b"\r\n", b"\n")
        if sha256(b).hexdigest() != attendu:
            raise ValueError(f"Empreinte divergente · {nom}")
    if (D / "mandat.md").read_text("utf-8") != (P.parent / "PROMPT_V3-0-6.md").read_text("utf-8"):
        raise ValueError("Mandat divergent")


def reference():
    _, _, (_, accord) = islice(reprise.livrables(), 3)
    if accord != lire(P / "reprise02/accord.json"):
        raise ValueError("Référence .02 non reproduite, interprétation suspendue")
    return accord


def incident04(m, variantes, cibles):
    # Liste close et bruts scellés. Ne réécrit ni motif ni preuve.
    mid = m["id"]
    if calculer(m["decisions"], variantes)["parts"] != m["parts"]:
        raise ValueError("Calcul divergent")
    if mid == "P6854b3ed6a-1" and len(m["preuves"]) != len(m["decisions"]):
        return "A01/P6854b3ed6a-1 · quatre preuves, trois décisions"
    if mid == "Pd4405f2b56-4" and m["motif"].count("[R5 mixte]") == 2:
        return None
    if (mid in ("P71688e9ef1-2", "Pb60e7d6c60-2") and m.get("theme_cible") in cibles
            and any(s in m["motif"] for s in ("sans conflit F1", "pas de conflit F1"))
            and m["parts"] == {"F1": 4}):
        return None
    raise ValueError("Incident non reconnu")


def lots(e, num, s, p):
    lot = s + num
    if e == "02":
        notes = reprise._lire((BASE / f"reprise02/scelles/{lot}.json").read_bytes())
    else:
        rep = "campagne03" if e == "03" else f"lecture{e}"
        notes = decoder((BASE / rep / f"bruts/{lot}.txt").read_text("utf-8-sig"))
    if set(notes) != {f["id"] for f in p["fiches"]}:
        raise ValueError("Lots incomplets")
    erreurs, journal = {}, {}
    if e in ("03", "05"):
        notes, journal = (trace03 if e == "03" else trace05)(p, notes)
    variantes = [v["id"] for v in p["variantes"]]
    for f in p["fiches"]:
        fid = f["id"]
        n = notes[fid]
        if [m["id"] for m in n["mesures"]] != [m["id"] for m in f["mesures"]]:
            raise ValueError("Unités absentes, répétées ou déplacées")
        if e == "04":
            for src, m in zip(f["mesures"], n["mesures"], strict=True):
                mid = m["id"]
                if INCIDENTS.get(mid) == lot:
                    cibles = {t["id"] for t in p["themes"]} - {p["theme_id"]}
                    erreurs[mid] = incident04(m, variantes, cibles)
                    journal[mid] = calculer(m["decisions"], variantes)
                else:
                    _, j = trace04(dict(p, fiches=[dict(f, mesures=[src])]),
                                   {fid: dict(n, mesures=[m])})
                    journal.update(j)
        yield fid, extraire(n, variantes, journal, erreurs)


def extraire(n, variantes, journal, erreurs):
    mesures, totaux, avant = {}, [0] * 4, [Fraction()] * 4
    motifs = []
    for m in n["mesures"]:
        mid, parts, label = m["id"], m.get("parts"), m.get("etiquette")
        if mid in mesures or label not in r4.ETIQUETTES:
            raise ValueError("Unité ou étiquette invalide")
        exclusion = label in r4.F3
        if (not isinstance(parts, dict) or set(parts) - set(variantes) - {"HS_etabli", "F2", "F1"}
                or any(type(q) is not int or q < 1 for q in parts.values())
                or sum(parts.values()) != (0 if exclusion else 4)):
            raise ValueError("Parts manquantes ou invalides")
        q = [sum(parts.get(v, 0) for v in variantes), *(parts.get(k, 0) for k in ("HS_etabli", "F2", "F1"))]
        j = journal.get(mid, {})
        exact = [Fraction(x) for x in j["masses_avant"].values()] if "masses_avant" in j else q
        if erreurs.get(mid):
            motifs.append(erreurs[mid])
        mesures[mid] = dict(etiquette=label, parts=parts, quarts=q if not erreurs.get(mid) else None,
                            avant_compression=[str(x) for x in exact] if not erreurs.get(mid) and j else None)
        for k in range(4):
            totaux[k] += q[k]
            avant[k] += exact[k]
    if not mesures or n["r1"] not in r4.R1 or type(n["niveau2"]) is not bool:
        raise ValueError("Fiche invalide")
    total = sum(totaux)
    def pct(q):
        return [float(100 * x / total) if total else 0 for x in q] if not motifs else None
    return dict(mesures=mesures, r1=n["r1"], niveau2=n["niveau2"], motif_n2=n["motif_n2"],
                motif_r1=n["motif_r1"], exclusion_masses=motifs,
                masses=None if motifs else _hamilton(totaux, 100 if total else 0),
                avant_hamilton=pct(totaux), avant_compression=pct(avant) if journal else None)


def entrees():
    meta = lire(BASE / "coffre/meta.json")
    series, pieces = {}, {}
    for e, rep in EDITIONS.items():
        series[e], pieces[e] = {}, {}
        for num in ("01", "06", "18"):
            p = lire(BASE / rep / f"aveugle/{num}.json")
            for f in p["fiches"]:
                if f["id"] in series[e] or meta[f["id"]]["theme_id"] != p["theme_id"]:
                    raise ValueError("Fiche en double ou déplacée")
                series[e][f["id"]] = {}
                for m in f["mesures"]:
                    if m["id"] in pieces[e]:
                        raise ValueError("Doublon")
                    pieces[e][m["id"]] = m
            for s in "AG":
                for fid, n in lots(e, num, s, p):
                    series[e][fid][s] = n
        if (series[e].keys() != meta.keys() or len(meta) != 18 or len(pieces[e]) != 60
                or pieces[e].keys() != pieces["02"].keys()):
            raise ValueError("Périmètre divergent")
    return series, pieces, meta


def distance(a, b):
    return sum(abs(x - y) for x, y in zip(a, b, strict=True)) / 2


def accord(paires, classes):
    c = Counter(paires)
    return dict(**r4._accord(paires, SEUILS),
                matrice={x: {y: c[x, y] for y in sorted(classes)} for x in sorted(classes)})


def resume(jeu, ids, commun=None, strate=False):
    ids = sorted(ids)
    labels, statuts, n2, f3, exclus, ecarts = [], [], [], [], {}, []
    for fid in ids:
        a, g = (jeu[fid][s] for s in "AG")
        if a["mesures"].keys() != g["mesures"].keys():
            raise ValueError("Mesures non appariées")
        for mid, m in a["mesures"].items():
            x, y = m["etiquette"], g["mesures"][mid]["etiquette"]
            labels.append((x, y))
            if x in r4.F3 or y in r4.F3:
                f3.append(dict(id=mid, a=x, g=y))
        statuts.append((a["r1"], g["r1"]))
        n2.append((a["niveau2"], g["niveau2"]))
        if a["masses"] is None or g["masses"] is None:
            exclus[fid] = a["exclusion_masses"] + g["exclusion_masses"]
        elif commun is not None and fid not in commun:
            exclus[fid] = ["Hors intersection, masse .04 ambiguë"]
        else:
            ecarts.append([u - v for u, v in zip(a["masses"], g["masses"], strict=True)])
    n = len(ecarts)
    biais = {k: mean(row[i] for row in ecarts) if n else None for i, k in enumerate(r4.MASSES)}
    # Sur les archives vérifiées les champs discrets sont tous complets. La seule
    # exclusion locale porte sur une masse. Toute nouvelle absence invalide le gel.
    paires = {k: dict(attendues=n_p, incluses=n_p, exclues={})
              for k, n_p in (("etiquettes", len(labels)), ("f3", len(labels)),
                             ("r1", len(statuts)), ("niveau2_binaire", len(n2)))}
    return dict(fiches=len(ids), mesures=len(labels), paires=paires, etiquettes=accord(labels, r4.ETIQUETTES),
                r1=accord(statuts, r4.R1), f3=f3, desaccords_f3=sum(x["a"] != x["g"] for x in f3),
                niveau2=dict(a=sum(x for x, y in n2), g=sum(y for x, y in n2),
                             deux_oui=sum(x and y for x, y in n2), divergences=sum(x != y for x, y in n2)),
                masses=dict(attendues=len(ids), incluses=n, exclues=exclus, partiel=bool(exclus),
                            mae=mean(sum(map(abs, row))/2 for row in ecarts) if n else None,
                            biais=biais, seuil_biais_applicable=strate and n >= SEUILS["effectif_min_strate_biais"]))


def ventilations(jeu, meta, commun=None):
    groupes = {k: {v: resume(jeu, [i for i in meta if meta[i][k] == v], commun, k in r4.AXES)
                   for v in sorted({m[k] for m in meta.values()})} for k in (*r4.AXES, "theme_id")}
    return dict(ensemble=resume(jeu, meta, commun), strates=groupes,
                sensibilite_2027=groupes["millesime_source"]["2027"])


def fiche(f, jeu):
    a, g = (jeu[f][s] for s in "AG")
    def d(k):
        return distance(a[k], g[k]) if a[k] is not None and g[k] is not None else None
    details = {}
    for mid, x in a["mesures"].items():
        y = g["mesures"][mid]
        q = distance(x["quarts"], y["quarts"]) if x["quarts"] and y["quarts"] else None
        keys = sorted(x["parts"].keys() | y["parts"].keys())
        diff = distance(*[[z["parts"].get(k, 0) for k in keys] for z in (x, y)]) if q is not None else None
        meme = x["etiquette"] == y["etiquette"]
        details[mid] = dict(accord=meme, distance_quarts=q, distance_destinations=diff,
                            grand_ecart_cache=meme and q is not None and q >= 2)
    retrait = resume(jeu, set(jeu) - {f})
    return dict(distance=d("masses"), avant_hamilton=d("avant_hamilton"),
                avant_compression=d("avant_compression"), mesures=details,
                retrait=retrait["masses"]["mae"],
                retrait_kappa={k: retrait[k]["kappa_cohen"] for k in ("etiquettes", "r1")})


def evolution(series, pieces, meta, commun, details):
    sorties = {}
    for x, y in (("02", "03"), ("03", "04"), ("04", "05"), ("02", "05")):
        champs = {i: [k for k in ("intitule", "precision") if m[k] != pieces[y][i][k]]
                  for i, m in pieces[x].items()}
        fiches, groupes = {}, {}
        for fid in sorted(meta):
            changes = [i for i in details[x][fid]["mesures"] if champs[i]]
            a, b = [details[e][fid]["distance"] for e in (x, y)]
            fiches[fid] = dict(modifiees=changes, delta=b-a if None not in (a, b) else None)
        for mod in (False, True):
            ids = [f for f in fiches if bool(fiches[f]["modifiees"]) == mod]
            mids = [i for i in champs if bool(champs[i]) == mod]
            groupes["modifies" if mod else "constants"] = {
                e: dict(fiches=resume(series[e], ids, commun),
                        mesures=accord([(series[e][i.split("-")[0]]["A"]["mesures"][i]["etiquette"],
                                         series[e][i.split("-")[0]]["G"]["mesures"][i]["etiquette"])
                                        for i in mids], r4.ETIQUETTES)) for e in (x, y)}
        sorties[x + "-" + y] = dict(champs=champs, fiches=fiches, groupes=groupes)
    return sorties


def statistiques():
    scelles()
    ref = reference()
    series, pieces, meta = entrees()
    commun = {f for f in meta if all(jeu[f][s]["masses"] is not None for jeu in series.values() for s in "AG")}
    details = {e: {f: fiche(f, jeu) for f in sorted(meta)} for e, jeu in series.items()}
    calculable = {e: ventilations(jeu, meta) for e, jeu in series.items()}
    for e, lignes in details.items():
        n = calculable[e]["ensemble"]["masses"]["incluses"]
        for ligne in lignes.values():
            ligne["contribution_mae"] = ligne["distance"] / n if ligne["distance"] is not None else None
    base = calculable["02"]["ensemble"]
    for cle in ("etiquettes", "r1"):
        if any(base[cle][k] != v for k, v in ref["global"][cle].items()):
            raise ValueError("Divergence avec la référence .02")
    if base["masses"]["mae"] != ref["global"]["mae_masses_pts"]:
        raise ValueError("MAE .02 divergente")
    hors01 = [f for f in meta if not meta[f]["theme_id"].startswith("01-")]
    return dict(seuils=SEUILS, ordre=list(r4.MASSES), calculable=calculable,
                reference_02_identique=True, verdicts_historiques={"02": ref["decision"],
                    **{e: "suspendue" for e in ("03", "04", "05")}},
                commun={e: ventilations(jeu, meta, commun) for e, jeu in series.items()},
                sans_lot_01={e: resume(jeu, hors01) for e, jeu in series.items()},
                fiches=details, evolution=evolution(series, pieces, meta, commun, details),
                lectures=series, meta=meta)
