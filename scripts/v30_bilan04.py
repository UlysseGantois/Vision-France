"""Rejouer les constats documentaires sans projeter de notes ni apparier les lecteurs R4."""
from collections import Counter

from scripts.v30_lecture04 import CAMP, EMPREINTE, LOTS, OUT, REP, entree, etat, lire, octets, sha
from scripts.v30_effets04 import pieces


def dossier_aveugle(choix, index):
    """Chaque contexte externe ne voit qu'un extrait par mesure, sans modèle ni avis antérieur."""
    from scripts.v30_lecture04 import decoder, relire
    cas, variantes, vus = {}, {}, set()
    for code in sorted(choix):
        lot, mid = index[code].split("/")
        if mid in vus:
            raise ValueError("Mesure répétée dans le même contrôle")
        vus.add(mid)
        p, b, _ = relire(lot)
        variantes[p["theme_id"]] = p["variantes"]
        notes = decoder(b.decode("utf-8-sig"))
        (f, i, src), = [(f,i,m) for f in p["fiches"] for i,m in enumerate(f["mesures"]) if m["id"] == mid]
        m = notes[f["id"]]["mesures"][i]
        cas[code] = dict(axe=axe(index[code]), piece={k:src[k] for k in ("intitule", "precision")},
                         lecture={k:v for k,v in m.items() if k != "id"}, theme=p["theme_id"])
    # Ordre des thèmes conservé par le relevé d'envoi.
    return cas, variantes


def axe(cle):
    if cle == "G01/P05a0fa53dc-2":
        return "retrait"
    if cle.endswith("P6854b3ed6a-1"):
        return "domaine"
    return "voie_mixte"


def audit():
    from scripts.v30_contre_audit import decoder
    anciens = lire(REP / "gel.json")["examen"]
    index = {sha((EMPREINTE + cle).encode())[:8]:cle for cle in anciens}
    avis = {}
    sessions = {lire(CAMP / f"traces/{k}.json")["contexte"] for k in LOTS}
    for i in range(2):
        t = lire(OUT / f"tiers/trace{i}.json")
        r = t["resultat"]
        b = (OUT / f"tiers/avis{i}.txt").read_bytes()
        if (t["modele"] != "claude-sonnet-5-5-high" or r["status"] != "SUCCESS"
                or type(r["num_turns"]) is not int or r["num_turns"] != 1
                or t["etapes"] != ["agent_response", "user_input"]
                or not r["conversation_id"] or r["conversation_id"] in sessions
                or t["reponse_sha256"] != sha(b) or t["guide_sha256"] != sha(entree("A06")[0])):
            raise ValueError("Contre-audit non reproductible")
        sessions.add(r["conversation_id"])
        lignes = decoder(b.decode())
        if len(lignes) != 6 or lignes.keys() & avis.keys() or not lignes.keys() <= index.keys():
            raise ValueError("Échantillon documentaire non conforme")
        cas, variantes = dossier_aveugle(lignes, index)
        doc = dict(variantes={k:variantes[k] for k in t["themes"]}, cas=cas)
        if set(doc["variantes"]) != set(variantes) or sha(octets(doc)) != t["pieces_sha256"]:
            raise ValueError("Extraits divergents")
        for r in lignes.values():
            if type(r["recevable"]) is not bool or not r["motif"].strip():
                raise ValueError("Avis incomplet")
        avis.update(lignes)
    if avis.keys() != index.keys():
        raise ValueError("Couverture documentaire incomplète")
    revues = lire(OUT / "revues.json")
    resultat = {}
    for code, cle in index.items():
        champ = axe(cle)
        premier = revues[cle]["voie" if champ == "voie_mixte" else champ]
        second = avis[code]["recevable"]
        resultat[cle] = dict(code=code, axe=champ, cloture_03=anciens[cle]["cloture_03"],
                             revue= premier, contre_audit=second,
                             deux_avis_favorables=second and premier == "recevable",
                             cloture_documentaire_04=revues[cle]["close"])
    return resultat


def bilan():
    e = etat()
    if octets(e) != (OUT / "etat.json").read_bytes():
        raise ValueError("État divergent")
    c = lire(OUT / "controle.json")
    revues = lire(OUT / "revues.json")
    lignes = [j for t in c.values() for j in t["journal"].values()]
    constats = audit()
    ouverts = [x for x in constats.values() if not x["cloture_03"]]
    incidents = {f"{lot}/{mid}" for lot,v in c.items() for mid in v["erreurs"]}
    return dict(pieces_vs_02=pieces(), occurrences_controlees=len(lignes)+len(incidents),
                formes_recevables=len(lignes), revues_declenchees=sum(x["revue"] for x in lignes),
                compressions=sum(x["compression"] for x in lignes),
                repartition_voies=dict(sorted(Counter(x["voie"] for x in lignes).items())),
                examens=len(revues), avis_favorables=sum(x["close"] for x in revues.values()),
                reserves_par_axe={k:sum(v[k]=="reserve" for v in revues.values())
                                  for k in ("voie","retrait","domaine")},
                cas_documentaires=constats,
                suivi_11=dict(favorables=sum(x["deux_avis_favorables"] for x in ouverts),
                              reserves=sum(x["revue"]=="reserve" and not x["contre_audit"] for x in ouverts),
                              avis_distincts=sum((x["revue"]=="recevable") != x["contre_audit"] for x in ouverts)),
                cumul_incident_et_reserve=sorted(incidents & set(e["revues_non_resolues"])),
                cas_bloquants_distincts=len(incidents | set(e["revues_non_resolues"])),
                comparaison_possible=e["comparaison_possible"])


if __name__ == "__main__":
    if octets(bilan()) != (OUT / "bilan.json").read_bytes():
        raise SystemExit("Bilan divergent")
    print("Bilan documentaire reproduit, sans mesure d’accord")
