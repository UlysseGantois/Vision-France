"""Rejouer la revue humaine du 26 décembre, sans écrire dans les éditions sources."""

from collections import Counter

from scripts.v30_contre_audit import reprise
from scripts.v30_diagnostic03 import diagnostic
from scripts.v30_gel03 import AUDIT, BASE, RAPPORT, REP, controler, preparer
from scripts.v30_paquets import lire, octets, sha
from scripts.v30_quarts03 import rapport

DOSSIER = RAPPORT.parent / "revue-humaine"
REGISTRE = DOSSIER / "registre.json"
DIRECTS = {
    ("01", "P71688e9ef1", "r1"): 4,
    ("01", "P7a510b2295", "niveau2"): 2,
    ("01", "Peda1e0a9cb", "niveau2"): 5,
    ("02", "P8f1945a6f8", "r1"): 1,
    ("02", "P7a510b2295", "niveau2"): 2,
    ("02", "Pd4405f2b56", "niveau2"): 3,
}


def preuves(audit, justifs):
    if audit.keys() != justifs.keys() or len(audit) != 18:
        raise ValueError("Périmètre F2")
    for cle, preuve in audit.items():
        avis = justifs[cle].values()
        if (preuve["source_id"] != cle
                or {j["champ"] for j in avis} != set(preuve["champs_signales"])
                or not avis or not preuve["point_a_verifier"].strip()
                or not all(preuve["point_a_verifier"] in j["citation_paquet_02"] for j in avis)
                or any(j["mesure_id"] != preuve["mesure_id"]
                       or j["passage_primaire"] != preuve["piece"]["passage"] for j in avis)):
            raise ValueError(f"Preuve F2 incohérente {cle}")
    return dict(identifiants=len(audit), justificatifs=sum(map(len, justifs.values())),
                complements=sum(bool(p["complement"]) for p in audit.values()),
                requetes_mentionnees=sum(len(p["requetes"]) for p in audit.values()))


def indexer(registre, points):
    """Un champ divergent, une entrée. Le point 8 ne couvre aucun arbitrage direct."""
    sources = lire(BASE / "coffre/sources.json")
    vus = set()
    index = {}
    for edition in ("01", "02"):
        compte = Counter()
        fiches = {}
        for fid, f in registre.items():
            champs = f["champs_" + edition] if edition == "01" else f["champs"]
            mesures = {}
            for m in f["mesures"]:
                mid = m["id"]
                if sources[m["source"]]["mesure_id"] != mid:
                    raise ValueError(mid)
                delta = f["mesures_01"].get(mid, []) if edition == "01" else m["champs"]
                if delta:
                    mesures[mid] = delta
                    compte.update(delta)
            traitement = {}
            for champ in champs:
                if champ in ("r1", "niveau2"):
                    cle = (edition, fid, champ)
                    numero = DIRECTS[cle]
                    vus.add(cle)
                    if points[numero]["id"] != fid or points[numero]["objet"].lower() != champ:
                        raise ValueError(f"Décision mal attribuée {fid}")
                else:
                    numero = 8
                traitement[champ] = numero
            compte.update(champs)
            fiches[fid] = dict(avis=f["arbitrage_" + edition], fiche_par_point=traitement,
                               mesures_point_8=mesures)
        index[edition] = dict(champs=dict(compte), total=compte.total(),
                              mesures_avec_ecart=sum(len(f["mesures_point_8"]) for f in fiches.values()),
                              fiches=fiches)
    if vus != DIRECTS.keys() or [e["total"] for e in index.values()] != [110, 152]:
        raise ValueError("Recensement des deux éditions incomplet")
    return index


def verifier_points(doc):
    """Les numéros désignent des mesures précises, parfois deux sur une fiche."""
    attendus = {
        1: ("P8f1945a6f8", "R1", [1]),
        2: ("P7a510b2295", "niveau2", [2]),
        3: ("Pd4405f2b56", "niveau2", [3, 4]),
        4: ("P71688e9ef1", "R1", [1]),
        5: ("Peda1e0a9cb", "niveau2", [4]),
        6: ("Pb60e7d6c60", "reserve_R1", [4]),
        7: ("P0e7fc95b2c", "reserve_niveau2", [3]),
        8: ("ensemble", "traitement_commun", ["../reprise03/diagnostic.json"]),
        9: ("quarts", "convention", ["../reprise03/compression.json"]),
    }
    points = {p["numero"]: p for p in doc["points"]}
    if (doc["date"] != "2026-12-26" or doc["phase"] != "V3-0"
            or len(doc["points"]) != 9 or points.keys() != attendus.keys()):
        raise ValueError("Périmètre humain du 26 décembre modifié")
    sources = lire(BASE / "coffre/sources.json")
    for n, (fid, objet, references) in attendus.items():
        p = points[n]
        if n <= 7:
            attendu = [f"{fid}-{i}" for i in references]
            obtenu = [sources.get(k, {}).get("mesure_id") for k in p["pieces"]]
        else:
            attendu, obtenu = references, p["pieces"]
        if (p["id"] != fid or p["objet"] != objet or obtenu != attendu
                or not p["objection"].strip()
                or p["validation_humaine"] != ("indetermine" if n in (1, 4) else None)):
            raise ValueError(f"Arbitrage ou pièce mal attribué au point {n}")
    return points


def revue():
    controler(REP, *preparer())
    decision = lire(RAPPORT / "decision.json")
    for nom, digest in decision["pieces_sha256"].items():
        if sha((RAPPORT / nom).read_bytes()) != digest:
            raise ValueError(nom)
    for chemin, objet in reprise():
        if lire(chemin) != objet:
            raise ValueError(chemin)
    d = diagnostic()
    if octets(d) != (RAPPORT / "diagnostic.json").read_bytes() or d["decision"] != "FAIL":
        raise ValueError("Diagnostic divergent")
    essais = rapport()
    if essais != lire(RAPPORT / "compression.json"):
        raise ValueError("Compression divergente")
    doc = lire(DOSSIER / "arbitrages.json")
    points = verifier_points(doc)
    return dict(
        date=doc["date"], phase="V3-0", derniere_campagne="V3-0.2", r4=d["decision"],
        gel_preparatoire_sha256=sha((REP / "gel.json").read_bytes()),
        pieces_sha256={f: sha((DOSSIER / f).read_bytes()) for f in
                       ("reponses.md", "arbitrages.json", "europe.md", "traitements.md")},
        editions=indexer(d["registre"], points),
        f2=preuves(lire(AUDIT), lire(BASE / "coffre/justificatifs-f2-reprise02.json")),
        pertes={k: dict(pertes_par_masse=v["guide"]["pertes_par_masse"],
                        invisibles=v["guide"]["destinations_invisibles"],
                        decisions_invisibles=v["guide"]["decisions_invisibles"],
                        sensibilite_masses=v["quarts_deplaces_entre_masses"])
                for k, v in essais["cas"].items()},
        points_valides_provisoirement=[1, 4], points_non_tranches=[2, 3, 5, 6, 7, 8, 9],
        revue_close=False, campagne_autorisee=False, gel_formel=None,
        validation_externe_ouverte=False, ajouts_autorises=0, go_v3_1=False,
    )


if __name__ == "__main__":
    if octets(revue()) != REGISTRE.read_bytes():
        raise ValueError("Registre divergent")
    print("V3-0 · 110 + 152 écarts recensés · deux décisions R1 provisoires · revue ouverte")
