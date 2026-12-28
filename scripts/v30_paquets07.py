"""Reconstitue la sélection .07 et les pièces communes aux deux méthodes."""
from collections import Counter

from scripts.v30_paquets import BASE, ROOT, lire, sceller

PILOTE = ROOT / "synthese/v3/pilote"
ENTREES = PILOTE / "experience07/entrees"
THEMES = ("01", "06", "18")
ECARTS = {"P71688e9ef1-3", "P7a510b2295-1", "P6043c6b555-3"}
PISTES = {"P7a510b2295-2", "Pd4405f2b56-3", "P71688e9ef1-1", "P6043c6b555-1"}
TEMOINS = {"P84ddd13a29-2", "Peda1e0a9cb-3", "P71c70af977-2",
           "Pe4b4ce0410-1", "P71688e9ef1-2", "Pb60e7d6c60-1"}


def contributions(fiches):
    """Retenir les trois fiches de tête, puis isoler leur unique divergence."""
    ordre = sorted(fiches, key=lambda f: fiches[f]["contribution_mae"], reverse=True)
    if sum(f["distance"] for f in fiches.values()) != 213:
        raise ValueError("Somme des distances .05 divergente")
    ecarts = set()
    for fid, points in zip(ordre[:3], (34, 33, 33), strict=True):
        f = fiches[fid]
        if f["distance"] != points or f["contribution_mae"] != points / len(fiches):
            raise ValueError(f"Contribution .05 divergente pour {fid}")
        divergences = {k: m["distance_quarts"] for k, m in f["mesures"].items()
                       if m["distance_quarts"] != 0}
        if len(divergences) != 1 or 4 not in divergences.values():
            raise ValueError(f"Écart .05 non isolé pour {fid}")
        ecarts.update(divergences)
    if ecarts != ECARTS or fiches[ordre[3]]["distance"] >= 33:
        raise ValueError("Classement des contributions .05 divergent")
    return ecarts


def groupes(d, anciennes, actuelles):
    champs = d["evolution"]["02-05"]["champs"]
    if len(champs) != 60 or champs.keys() != anciennes.keys() or champs.keys() != actuelles.keys():
        raise ValueError("Périmètre des 60 mesures divergent")
    couvert, identique = set(), set()
    for mid, changements in champs.items():
        if changements != [k for k in ("intitule", "precision") if anciennes[mid][k] != actuelles[mid][k]]:
            raise ValueError(f"Comparaison textuelle divergente pour {mid}")
        fid = mid.split("-")[0]
        labels = [d["lectures"][e][fid][r]["mesures"][mid]["etiquette"]
                  for e in ("02", "05") for r in "AG"]
        if labels[:2] == ["couvert", "couvert"]:
            couvert.add(mid)
            if not changements:
                identique.add(mid)
        if mid in TEMOINS and len(set(labels)) != 1:
            raise ValueError(f"Témoin instable entre .02 et .05 pour {mid}")
    ecarts = contributions(d["fiches"]["05"])
    prioritaires = couvert | ecarts | PISTES
    if (len(couvert) != 16 or len(identique) != 5 or len(prioritaires) != 21
            or prioritaires & TEMOINS or len(prioritaires | TEMOINS) != 27
            or not (prioritaires | TEMOINS) <= champs.keys()):
        raise ValueError("Recoupements divergents par rapport au mandat .07")
    return dict(couvert=couvert, identique=identique, ecart=ecarts, piste=PISTES, temoin=TEMOINS)


def produire():
    """Retourne l'index privé et les trois paquets publics aux lecteurs, sans écriture."""
    d = lire(PILOTE / "diagnostic06/statistiques.json")["donnees"]
    paquets = {t: lire(BASE / f"preparation05/aveugle/{t}.json") for t in THEMES}
    anciennes = {m["id"]: m for t in THEMES for f in lire(BASE / f"reprise02/aveugle/{t}.json")["fiches"]
                 for m in f["mesures"]}
    actuelles = {m["id"]: m for p in paquets.values() for f in p["fiches"] for m in f["mesures"]}
    selection = groupes(d, anciennes, actuelles)
    index, sources = {}, {}
    numero = 0
    for theme, paquet in paquets.items():
        del paquet["version"]
        paquet["cibles"] = []
        for fiche in paquet["fiches"]:
            numero += 1
            fid = fiche["id"]
            if (d["meta"][fid]["theme_id"] != paquet["theme_id"]
                    or [m["id"] for m in fiche["mesures"]] != list(d["fiches"]["05"][fid]["mesures"])):
                raise ValueError(f"Composition de fiche divergente pour {fid}")
            fiche["id"] = f"F{numero:02}"
            for mesure in fiche["mesures"]:
                ancien = mesure["id"]
                mid = f"M{len(index) + 1:02}"
                codes = [k for k, ids in selection.items() if ancien in ids]
                index[mid] = dict(ancien=ancien, fiche=fiche["id"], theme=theme,
                                  groupes=codes, cible=bool(codes))
                mesure["id"] = mid
                mesure["source"] = sources.setdefault(mesure["source"], f"S{len(sources) + 1:02}")
                if codes:
                    paquet["cibles"].append(mid)
    temoins = Counter(v["theme"] for v in index.values() if "temoin" in v["groupes"])
    if numero != 18 or len(index) != 60 or temoins != {t: 2 for t in THEMES}:
        raise ValueError("Nombre de fiches, mesures ou témoins divergent")
    return {"index": index, **paquets}


if __name__ == "__main__":
    for nom, contenu in produire().items():
        sceller(ENTREES / f"{nom}.json", contenu)
