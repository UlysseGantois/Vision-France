"""Rejouer les projections sans modifier les réponses, ni autoriser la sortie R4."""
from __future__ import annotations

from collections import Counter
from itertools import combinations

from scripts.v30_accord import rapport
from scripts.v30_masses import projection
from scripts.v30_paquets import BASE, ROOT, construire, lire, octets, sceller, sha
from scripts.validate_politique import budgets, verify_alignment

OUT = ROOT / "synthese/v3/pilote"


def verifier_entrees():
    entrees = construire()
    for path, obj in entrees.items():
        if (BASE / path).read_bytes() != octets(obj):
            raise ValueError(f"Entrée altérée {path}")
    sources = entrees["coffre/sources.json"]
    verif = lire(BASE / "coffre/verification.json")
    assert set(verif) == {s["cle"] for s in sources.values()}
    assert sum(map(len, verif.values())) == len(sources) == 60
    limites = []
    for sid, source in sources.items():
        i = source["mesure_index"]
        row = verif[source["cle"]][i-1]
        assert row["mesure_index"] == i and row["url_primaire"] == source["url_primaire"]
        assert row["http"] == 200 and len(row["sha256"]) == 64 and row["localisateur"]
        assert row["statut"] in {"confirme", "partiel"}
        if row["statut"] == "partiel":
            assert row["limite"]
            limites.append(sid)
    return entrees, limites


def lire_serie(serie, entrees):
    resultat = {}
    trace = []
    tirage = entrees["coffre/tirage.json"]
    for num, empreinte in tirage["paquets_sha256"].items():
        paquet = entrees[f"aveugle/{num}.json"]
        tid = paquet["theme_id"]
        montants = budgets(ROOT, {tid})[tid]
        fichier = BASE / f"scelles/{serie}{num}.json"
        notes = lire(fichier)
        lot = projection(paquet, notes)
        assert not resultat.keys() & lot.keys()
        for row in lot.values():
            poids = row["ponderation_variantes"]
            c, hs, u, t = row["masses"]
            assert sum(p["poids_pct"] for p in poids) == c
            mode = {0: "hors_spectre", 1: "unique"}.get(len(poids), "hybride_pondere")
            lien = dict(row, mode=mode, hors_spectre_pct=hs, hors_spectre_etabli_pct=hs,
                        indetermine_pct=u, reoriente_inter_themes_pct=t)
            verify_alignment(lien, montants, tid, n_measures=len(row["mesures"]))
            assert row["chiffrage_interpole"] is None
            assert all(s["indetermine"] for s in row["scenarios_juridiques"].values())
        resultat.update(lot)
        trace.append(dict(agent=("tiers" if serie == "T" else "lecteur_" + serie.lower()) + num,
                          paquet_sha256=empreinte, reponse=fichier.name, sha256=sha(fichier.read_bytes()),
                          fiches=len(lot), mesures=sum(len(r["mesures"]) for r in lot.values())))
    assert sorted(resultat) == tirage["doubles"]
    return resultat, trace


def comparer(entrees, limites):
    a, ta = lire_serie("A", entrees)
    b, tb = lire_serie("B", entrees)
    meta = entrees["coffre/meta.json"]
    comparaison = rapport(a, b, meta)
    comparaison["sources_partielles"] = limites
    comparaison["series"] = {
        serie: dict(etiquettes=dict(Counter(e for f in data.values() for e in f["etiquettes"])),
                    r1=dict(Counter(f["r1"] for f in data.values())),
                    candidatures=sorted(k for k, v in data.items() if v["niveau2"]),
                    exclusions_f3=[m["mesure_id"] for f in data.values() for m in f["mesures"]
                                   if "exclusion_f3" in m])
        for serie, data in (("A", a), ("B", b))
    }
    return a, b, comparaison, ta + tb


def registre(a, b, tiers, comparaison):
    # Repérer aussi les différences de fractions, même si les étiquettes coïncident.
    points = {}
    for fid in sorted(a):
        x, y, z = a[fid], b[fid], tiers[fid]
        champs = [k for k in ("r1", "niveau2", "masses", "ponderation_variantes") if x[k] != y[k]]
        mesures = []
        for ma, mb, mt in zip(x["mesures"], y["mesures"], z["mesures"], strict=True):
            differences = [k for k in ("etiquette", "parts", "theme_cible", "instrument", "champ_manquant")
                           if ma.get(k) != mb.get(k)]
            if set(ma["contraintes_juridiques_r5"]) != set(mb["contraintes_juridiques_r5"]):
                differences.append("contraintes_juridiques_r5")
            if differences:
                mesures.append(dict(id=ma["mesure_id"], champs=differences,
                                    avis_tiers={k: mt.get(k) for k in differences + ["motif"]}))
        alertes = [k for k in ("niveau2", "r1") if z[k] not in (x[k], y[k])]
        if champs or mesures or alertes:
            points[fid] = dict(champs=champs, mesures=mesures, validation_humaine=None,
                               divergence_supplementaire_tiers=alertes,
                               tiers_requis=fid in comparaison["tiers_requis"],
                               avis_tiers={k: z[k] for k in ("r1", "transfert_budgetaire", "niveau2", "motif_n2", "masses")})
    assert {d["id"] for d in comparaison["desaccords"]} <= points.keys()
    return points


def comparables(data, meta, filtre):
    """Diagnostics restreints aux positions avec une masse couverte positive."""
    resultat = {}
    for tid in sorted({m["theme_id"] for m in meta.values()}):
        ids = [i for i in data if meta[i]["theme_id"] == tid and data[i]["masses"][0]
               and (not filtre or meta[i]["millesime_source"] == filtre)]
        poids = {i: {p["variante_id"]: p["poids_pct"] for p in data[i]["ponderation_variantes"]} for i in ids}
        scores = [sum(min(w, poids[j].get(v, 0)) for v, w in poids[i].items())
                  for i, j in combinations(ids, 2)]
        moy = [sum(data[i]["masses"][k] for i in ids) / len(ids) for k in range(4)] if scores else None
        raisons = []
        if len(scores) < 10:
            raisons.append(f"{len(scores)} paires comparables < 10")
        if moy and moy[2] > 30:
            raisons.append(f"U moyen {moy[2]:.2f} % > 30 %")
        resultat[tid] = dict(paires=len(scores), masses_moyennes=moy, motifs_fragilite=raisons,
                             recouvrement_brut_moyen=sum(scores) / len(scores) if scores else None)
    return resultat


def preuves_f2(lectures, entrees):
    pieces = lire(BASE / "coffre/verification.json")
    preuves = {}
    for serie, data in lectures.items():
        for fiche in data.values():
            for m in fiche["mesures"]:
                if "F2" not in m["parts"]:
                    continue
                s = entrees["coffre/sources.json"][m["source"]]
                piece = pieces[s["cle"]][s["mesure_index"]-1]
                assert piece["extrait"] and piece["localisateur"]
                preuves.setdefault(m["source"], {})[serie] = dict(
                    mesure_id=m["mesure_id"], quarts=m["parts"]["F2"], champ=m["champ_manquant"],
                    citation_r2=m["citation"], passage_primaire=piece["extrait"],
                    reference_verification=[s["cle"], s["mesure_index"]],
                    portee="La lacune caractérise le paquet lu. Vérifier la pièce intégrale avant toute qualification définitive.")
    return preuves


def livrables():
    entrees, limites = verifier_entrees()
    a, b, comparaison, traces = comparer(entrees, limites)
    yield OUT / "accord-exploratoire.json", comparaison
    tiers, trace_tiers = lire_serie("T", entrees)
    lectures = {"A": a, "B": b, "T": tiers}
    for serie, data in lectures.items():
        yield BASE / f"projections/{serie}.json", data
    yield BASE / "coffre/justificatifs-f2.json", preuves_f2(lectures, entrees)
    yield OUT / "comparables.json", {
        serie: {filtre or "ensemble": comparables(data, entrees["coffre/meta.json"], filtre)
                for filtre in (None, "2027")} for serie, data in (("A", a), ("B", b))}
    yield OUT / "arbitrages.json", registre(a, b, tiers, comparaison)
    yield OUT / "executions.json", dict(
        date="2026-12-25", gel="616642102b1cad9601fc5d1de192980636a6063c",
        preenregistrement="f3fab639dab8b35b3f2505cf07bcbabec270e40f",
        modele="gpt-6.3-astra", reasoning_effort="high", fork_turns="none",
        preuve="Appels Codex de cette session et empreintes des fichiers remis. Aucune attestation fournisseur indépendante.",
        tokens_par_mission=None,
        guide_sha256=entrees["coffre/tirage.json"]["guide_sha256"],
        series=dict(A="Première lecture Codex", B="Lecture à blanc GPT isolée", T="Tiers aveugle sur tous les cas, hors accord"),
        executions=traces + trace_tiers)


if __name__ == "__main__":
    for path, obj in livrables():
        sceller(path, obj)
        print(path.name, sha(octets(obj)))
