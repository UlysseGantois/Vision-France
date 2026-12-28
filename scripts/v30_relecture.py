"""Reprise R4 V3-0.2. Sceller l'accord A/G avant toute prise en compte du tiers."""

import json
from copy import deepcopy

from scripts.v30_accord import rapport
from scripts.v30_masses import projection
from scripts.v30_paquets import BASE as V3, ROOT, octets, sceller, sha
from scripts.validate_politique import budgets, verify_alignment

BASE = V3 / "reprise02"
OUT = ROOT / "synthese/v3/pilote/reprise02"
NUMEROS = ("01", "06", "18")


def _sans_doublons(paires):
    obj = dict(paires)
    if len(obj) != len(paires):
        raise ValueError("Clé JSON répétée dans un scellé")
    return obj


def _lire(octets_json):
    return json.loads(octets_json.decode("utf-8-sig"), object_pairs_hook=_sans_doublons)


def verifier_entrees():
    gel = _lire((BASE / "gel.json").read_bytes())
    chemins = ["aveugle/guide.md", *(f"aveugle/{num}.json" for num in NUMEROS)]
    if set(chemins) != gel["sha256"].keys():
        raise ValueError("Périmètre du gel incomplet ou inattendu")
    fichiers = {nom: (BASE / nom).read_bytes() for nom in chemins}
    for nom, contenu in fichiers.items():
        if sha(contenu) != gel["sha256"][nom]:
            raise ValueError(f"Empreinte invalide pour {nom}")
    contenu = (BASE.parent / "coffre/meta.json").read_bytes()
    if sha(contenu) != gel["meta_sha256"]:
        raise ValueError("Empreinte invalide pour les métadonnées")
    meta = _lire(contenu)
    paquets = {num: _lire(fichiers[f"aveugle/{num}.json"]) for num in NUMEROS}
    for num, paquet in paquets.items():
        tid = paquet["theme_id"]
        if tid[:2] != num or any(meta.get(f["id"], {}).get("theme_id") != tid for f in paquet["fiches"]):
            raise ValueError(f"Thème incohérent pour le paquet {num}")
    return paquets, meta, gel


def projeter(paquet, notes, montants):
    """Conserver les deux champs sources et interdire une citation à cheval sur eux."""
    copie = deepcopy(paquet)
    for fiche in copie["fiches"]:
        for mesure in fiche["mesures"]:
            for cle in ("intitule", "precision"):
                if not isinstance(mesure.get(cle), str) or not mesure[cle].strip():
                    raise ValueError(f"{mesure['id']} · {cle} vide ou absent")
            mesure["intitule"] += "\n" + mesure["precision"]
    lot = projection(copie, notes)
    for fiche in paquet["fiches"]:
        ligne = lot[fiche["id"]]
        for m, source in zip(ligne["mesures"], fiche["mesures"], strict=True):
            titre, precision = source["intitule"], source["precision"]
            if "citation" in m and m["citation"] not in titre and m["citation"] not in precision:
                raise ValueError(f"{m['mesure_id']} · F2 exige une citation d'un seul champ")
            m.update(unite_analyse=titre, intitule=titre, precision=precision)
        poids = ligne["ponderation_variantes"]
        c, hs, u, t = ligne["masses"]
        if sum(v["poids_pct"] for v in poids) != c:
            raise ValueError("Masse couverte incohérente")
        mode = {0: "hors_spectre", 1: "unique"}.get(len(poids), "hybride_pondere")
        lien = dict(ligne, mode=mode, hors_spectre_pct=hs, hors_spectre_etabli_pct=hs,
                    indetermine_pct=u, reoriente_inter_themes_pct=t)
        verify_alignment(lien, montants, paquet["theme_id"], n_measures=len(ligne["mesures"]))
        if not all(s["indetermine"] for s in ligne["scenarios_juridiques"].values()):
            raise ValueError("Scénario chiffré sans transfert R1")
    return lot


def lire_serie(serie, paquets, montants):
    donnees, empreintes = {}, {}
    for num, paquet in paquets.items():
        nom = f"{serie}{num}.json"
        contenu = (BASE / "scelles" / nom).read_bytes()
        empreintes[nom] = sha(contenu)
        lot = projeter(paquet, _lire(contenu), montants[paquet["theme_id"]])
        if donnees.keys() & lot.keys():
            raise ValueError("Fiche présente dans plusieurs paquets")
        donnees.update(lot)
    return donnees, empreintes


def registre(a, g, tiers, accord):
    """Documenter aussi les écarts de fractions ou d'instrument à masses égales."""
    def avis(fiche):
        return {k: fiche[k] for k in ("r1", "transfert_budgetaire", "niveau2", "motif_n2",
                                      "masses", "ponderation_variantes")}

    motifs = {d["id"]: d["motifs_tiers"] for d in accord["desaccords"]}
    points = {}
    for fid in sorted(a):
        x, y, z = a[fid], g[fid], tiers[fid]
        champs = [k for k in ("r1", "niveau2", "masses", "ponderation_variantes") if x[k] != y[k]]
        mesures = []
        for ma, mg, mt in zip(x["mesures"], y["mesures"], z["mesures"], strict=True):
            differences = [k for k in ("etiquette", "parts", "instrument", "theme_cible",
                                        "champ_manquant", "citation", "exclusion_f3")
                           if ma.get(k) != mg.get(k)]
            if set(ma["contraintes_juridiques_r5"]) != set(mg["contraintes_juridiques_r5"]):
                differences.append("contraintes_juridiques_r5")
            if differences:
                mesures.append(dict(id=ma["mesure_id"], champs=differences,
                                    A=ma, G=mg, avis_tiers=mt))
        if champs or mesures:
            points[fid] = dict(
                champs=champs, mesures=mesures, motifs_tiers=motifs.get(fid, []),
                A=avis(x), G=avis(y), avis_tiers=avis(z),
                validation_humaine=None,
            )
    if not motifs.keys() <= points.keys():
        raise ValueError("Registre incomplet")
    return points


def livrables():
    manquants = [f"{s}{n}.json" for s in "AG" for n in NUMEROS
                 if not (BASE / f"scelles/{s}{n}.json").is_file()]
    if manquants:
        raise ValueError(f"Double lecture incomplète · {', '.join(manquants)}")
    paquets, meta, gel = verifier_entrees()
    montants = budgets(ROOT, {p["theme_id"] for p in paquets.values()})
    a, ea = lire_serie("A", paquets, montants)
    g, eg = lire_serie("G", paquets, montants)
    accord = rapport(a, g, meta)
    if accord["seuils_non_respectes"]:
        decision = "FAIL"
    elif accord["criteres_indefinis"]:
        decision = "INDETERMINE"
    elif accord["tiers_requis"]:
        decision = "ARBITRAGE_REQUIS"
    else:
        decision = "SEUILS_ATTEINTS"
    accord.update(
        statut="formel_pre_arbitrage", decision=decision, validation_humaine=None,
        lecteurs={"a": "A · Codex", "b": "G · Gemini Neon"},
        entrees_sha256=gel["sha256"], meta_sha256=gel["meta_sha256"], notes_sha256=ea | eg,
    )
    yield BASE / "projections/A.json", a
    yield BASE / "projections/G.json", g
    yield OUT / "accord.json", accord
    if all((BASE / f"scelles/T{n}.json").is_file() for n in NUMEROS):
        tiers, et = lire_serie("T", paquets, montants)
        points = registre(a, g, tiers, accord)
        yield BASE / "projections/T.json", tiers
        yield OUT / "arbitrages.json", dict(
            tiers="T · lecture aveugle exclue du calcul d’accord", notes_sha256=et,
            accord_sha256=sha(octets(accord)), divergences=points, validation_humaine=None,
        )


def main():
    for chemin, obj in livrables():
        sceller(chemin, obj)
        print(chemin.name, sha(octets(obj)))


if __name__ == "__main__":
    main()
