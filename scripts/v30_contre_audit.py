"""Rejouer les réponses agy scellées sans aucun appel de modèle."""
from __future__ import annotations

import json
import re
from pathlib import Path

from scripts.v30_accord import rapport
from scripts.v30_masses import projection
from scripts.v30_paquets import BASE, lire, octets, sceller, sha
from scripts.v30_pilote import OUT, comparables, lire_serie, preuves_f2, verifier_entrees

DOSSIER = BASE / "contre-audit"
MODELES = {"sonnet": "claude-sonnet-5-5-low", "neon": "gemini-4-neon-high"}


def sans_doublons(paires):
    resultat = {}
    for cle, valeur in paires:
        if cle in resultat:
            raise ValueError(f"Clé en double {cle}")
        resultat[cle] = valeur
    return resultat


def decoder(texte, serie=None, num=None):
    texte = texte.strip()
    if texte.startswith("```json") and texte.endswith("```"):
        texte = texte[7:-3].strip()
    if (serie, num) == ("sonnet", "01"):
        # Après la première fiche, Sonnet a placé l'id de fiche à l'intérieur de l'objet.
        # Réparer uniquement ces cinq clés de structure, sans toucher aux mesures.
        texte, n = re.subn(r'^\{"id":"(P[0-9a-f]{10})","r1":', r'"\1":{"r1":', texte, flags=re.M)
        if n != 5:
            raise ValueError("Format Sonnet 01 inattendu")
    return json.loads(texte, object_pairs_hook=sans_doublons)


def controler(serie, num, obj):
    tirage = lire(BASE / "coffre/tirage.json")
    trace = obj["trace"]
    paquet = BASE / f"aveugle/{num}.json"
    guide = BASE / "aveugle/guide.md"
    if (trace["modele"] != MODELES[serie] or trace["theme"] != num
            or trace["code"] != 0 or obj["status"] != "SUCCESS"
            or not trace["paquet_sha256"] == sha(paquet.read_bytes()) == tirage["paquets_sha256"][num]
            or not trace["guide_sha256"] == sha(guide.read_bytes()) == tirage["guide_sha256"]
            or trace["texte_sha256"] != sha(obj["response"].encode())):
        raise ValueError(f"Scellé non conforme {serie}/{num}")
    return projection(lire(paquet), decoder(obj["response"], serie, num))


def importer(repertoire):
    """Conserver le texte intégral et les métadonnées utiles. Ne jamais écraser une lecture."""
    repertoire = Path(repertoire)
    trace = lire(repertoire / "trace.json")
    brut = (repertoire / "out.json").read_bytes()
    if sha(brut) != trace["reponse_brute_sha256"]:
        raise ValueError("Empreinte agy divergente")
    donnees = json.loads(brut, object_pairs_hook=sans_doublons)
    serie = next(k for k, v in MODELES.items() if v == trace["modele"])
    num = trace["theme"]
    obj = {k: donnees[k] for k in ("response", "status", "usage", "num_turns", "duration_seconds")}
    obj["trace"] = dict(trace, texte_sha256=sha(obj["response"].encode()))
    resultat = controler(serie, num, obj)
    sceller(DOSSIER / serie / f"{num}.json", obj)
    print(serie, num, len(resultat), obj["usage"])


def calculer(serie):
    entrees, _ = verifier_entrees()
    index = entrees["coffre/tirage.json"]
    a, _ = lire_serie("A", entrees)
    notes, empreintes = {}, {}
    for num in index["paquets_sha256"]:
        chemin = DOSSIER / serie / f"{num}.json"
        obj = lire(chemin)
        lot = controler(serie, num, obj)
        if notes.keys() & lot.keys():
            raise ValueError("Fiches en double")
        notes.update(lot)
        empreintes[num] = sha(octets(obj))
    if sorted(notes) != index["doubles"]:
        raise ValueError("Série incomplète")
    bilan = rapport(a, notes, entrees["coffre/meta.json"])
    bilan.update(lecture_a="Codex gpt-6.3-astra high", lecture_b=MODELES[serie], scelles_sha256=empreintes)
    if serie == "neon":
        bilan["statut"] = "formel_pre_arbitrage"
    return notes, bilan


def arbitrer(lectures, bilans):
    """Joindre les avis motivés, sans substituer un vote aux décisions humaines."""
    registre = {}
    for fid, a in sorted(lectures["A"].items()):
        avis = {nom: lot[fid] for nom, lot in lectures.items()}
        differends = {}
        for nom, bilan in bilans.items():
            b = avis[nom]
            d = next((p for p in bilan["desaccords"] if p["id"] == fid), None)
            champs = [k for k in ("r1", "niveau2", "masses", "ponderation_variantes") if a[k] != b[k]]
            mesures = {}
            for ma, mb in zip(a["mesures"], b["mesures"], strict=True):
                if ma["mesure_id"] != mb["mesure_id"]:
                    raise ValueError("Mesures non appariées")
                delta = [k for k in ("etiquette", "parts", "instrument", "theme_cible", "champ_manquant")
                         if ma.get(k) != mb.get(k)]
                if set(ma["contraintes_juridiques_r5"]) != set(mb["contraintes_juridiques_r5"]):
                    delta.append("contraintes_juridiques_r5")
                if delta:
                    mesures[ma["mesure_id"]] = delta
            if d or champs or mesures:
                differends[nom] = dict(champs=champs, mesures=mesures, ecart_r4=d is not None)
        if differends:
            registre[fid] = dict(
                differends=differends, decision_humaine=None,
                avis={nom: {k: fiche[k] for k in ("r1", "niveau2", "masses", "motif_n2")} |
                      {"motif_r1": fiche["transfert_budgetaire"]["justification"]}
                      for nom, fiche in avis.items()},
                avis_tiers_mesures=avis["tiers"]["mesures"])
    return registre


def reprise():
    entrees, _ = verifier_entrees()
    a, _ = lire_serie("A", entrees)
    lectures, bilans = {"A": a}, {}
    for serie in MODELES:
        notes, bilan = calculer(serie)
        if bilan != lire(OUT / f"accord-{serie}.json"):
            raise ValueError("Le rapport avant arbitrage a divergé")
        lectures[serie], bilans[serie] = notes, bilan
    traces, tiers = [], {}
    for num, empreinte in entrees["coffre/tirage.json"]["paquets_sha256"].items():
        chemin = DOSSIER / f"tiers{num}.json"
        paquet = entrees[f"aveugle/{num}.json"]
        tiers.update(projection(paquet, lire(chemin)))
        traces.append(dict(agent=f"arbitre{num}", modele="gpt-6.3-astra", effort="high", fork_turns="none",
                           paquet_sha256=empreinte, reponse_sha256=sha(chemin.read_bytes())))
    if tiers.keys() != a.keys():
        raise ValueError("Avis du tiers incomplets")
    lectures["tiers"] = tiers
    points = arbitrer(lectures, bilans)
    for bilan in bilans.values():
        if not {d["id"] for d in bilan["desaccords"]} <= points.keys():
            raise ValueError("Arbitrage absent")
    yield OUT / "arbitrages-agy.json", dict(traces=traces, fiches=points)
    yield BASE / "coffre/justificatifs-f2-agy.json", preuves_f2(lectures, entrees)
    yield OUT / "comparables-agy.json", {
        nom: {filtre or "ensemble": comparables(lectures[nom], entrees["coffre/meta.json"], filtre)
              for filtre in (None, "2027")} for nom in MODELES}


if __name__ == "__main__":
    for serie in MODELES:
        manquants = [n for n in ("18", "01", "06") if not (DOSSIER / serie / f"{n}.json").exists()]
        if manquants:
            print(serie, "série incomplète", manquants)
            continue
        notes, bilan = calculer(serie)
        sceller(DOSSIER / serie / "projections.json", notes)
        sceller(OUT / f"accord-{serie}.json", bilan)
        print(serie, bilan["global"]["etiquettes"], bilan["seuils_non_respectes"])
    if all((OUT / f"accord-{s}.json").exists() for s in MODELES):
        for chemin, obj in reprise():
            sceller(chemin, obj)
