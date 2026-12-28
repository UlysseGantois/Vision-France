"""Diagnostic interne de V3-0.2. Aucun appel de lecteur, aucune correction de note."""

from collections import Counter

from scripts.v30_masses import _MASSES
from scripts.v30_paquets import ROOT, lire, octets, sha
from scripts.v30_preuves02 import pieces
from scripts.v30_relecture import BASE, OUT, V3, livrables


DOSSIER = OUT.parent / "reprise03"
SORTIE = DOSSIER / "diagnostic.json"
AUDIT = V3 / "coffre/audit-f2-03.json"


def rejouer():
    """Les deux générateurs sont lus seulement. Les huit sorties restent à leur place."""
    objets = {}
    empreintes = {}
    for chemin, objet in [*livrables(), *pieces()]:
        contenu = octets(objet)
        if chemin.read_bytes() != contenu:
            raise ValueError(f"Rejeu divergent pour {chemin}")
        objets[chemin] = objet
        empreintes[chemin.relative_to(ROOT).as_posix()] = sha(contenu)
    if len(objets) != 8:
        raise ValueError("Huit pièces de V3-0.2 attendues")
    accord = objets[OUT / "accord.json"]
    avis = objets[OUT / "arbitrages.json"]
    decision = lire(OUT / "decision.json")["r4"]
    if (sha(octets(accord)) != decision["sha256"]
            or avis["accord_sha256"] != decision["sha256"]
            or accord["decision"] != decision["statut"]
            or any(obj["validation_humaine"] is not None for obj in (accord, avis, decision))):
        raise ValueError("Décision, accord et avis de V3-0.2 incohérents")
    lectures = {s: objets[BASE / f"projections/{s}.json"] for s in "AGT"}
    return lectures, accord, avis["divergences"], empreintes


def distance(x, y):
    """Nombre de quarts changés de destination, à dénominateur commun."""
    if sum(x.values()) != sum(y.values()):
        raise ValueError("Totaux de quarts différents")
    return sum(abs(x.get(k, 0) - y.get(k, 0)) for k in x.keys() | y.keys()) // 2


def fusion(parts):
    return {**{k: parts.get(k, 0) for k in _MASSES[1:]},
            _MASSES[0]: sum(q for k, q in parts.items() if k not in _MASSES[1:])}


def registre(lectures, accord, journal, precedent, audit, meta):
    a, g, t = (lectures[s] for s in "AGT")
    if not (a.keys() == g.keys() == t.keys() == journal.keys() == meta.keys()
            and precedent.keys() == a.keys()):
        raise ValueError("Périmètre du registre incomplet")
    formels = {d["id"] for d in accord["desaccords"]}
    fiches = {}
    champs_fiche, champs_mesure = Counter(), Counter()
    distributions = {s: Counter() for s in "AG"}
    par_theme = Counter()
    distances = Counter()
    tiers_parts = Counter()
    sources_f2 = set()
    tiers_initial = {m["id"]: m["motif"] for num in ("01", "06", "18")
                     for f in lire(V3 / f"contre-audit/tiers{num}.json").values()
                     for m in f["mesures"]}
    for fid, dossier in sorted(journal.items()):
        if dossier["validation_humaine"] is not None:
            raise ValueError(f"Validation humaine inattendue sur {fid}")
        theme = meta[fid]["theme_id"]
        champs_fiche.update(dossier["champs"])
        ecarts = {m["id"]: m["champs"] for m in dossier["mesures"]}
        mesures = []
        for ma, mg, mt in zip(a[fid]["mesures"], g[fid]["mesures"], t[fid]["mesures"], strict=True):
            mid = ma["mesure_id"]
            source = ma["source"]
            if any(m["mesure_id"] != mid or m["source"] != source for m in (mg, mt)):
                raise ValueError(f"Mesure ou source non appariée sur {mid}")
            champs = ecarts.pop(mid, [])
            champs_mesure.update(champs)
            pa, pg, pt = (m["parts"] for m in (ma, mg, mt))
            brut = distance(pa, pg)
            fusionne = distance(fusion(pa), fusion(pg))
            if brut:
                par_theme[theme] += 1
                distances[brut] += 1
                tiers_parts["A" if pt == pa else "G" if pt == pg else "autre"] += 1
            for s, parts in (("A", pa), ("G", pg)):
                distributions[s].update(fusion(parts))
            ligne = dict(id=mid, source=source, champs=champs,
                         quarts_deplaces_bruts=brut, quarts_deplaces_fusionnes=fusionne)
            if any("F2" in parts for parts in (pa, pg, pt)):
                preuve = audit.get(source)
                if not preuve or preuve["source_id"] != source or preuve["mesure_id"] != mid:
                    raise ValueError(f"Audit F2 absent ou mal apparié sur {mid}")
                sources_f2.add(source)
                if preuve["motif_tiers_transcrit"] != tiers_initial[mid]:
                    raise ValueError(f"Provenance du tiers initial incorrecte sur {mid}")
                ligne["motif_tiers_transcrit_du_coffre"] = "V3-0.1"
                ligne["motif_tiers_02"] = mt["motif"]
                ligne["audit_f2"] = f"../../../../politique/v3/coffre/audit-f2-03.json#/{source}"
            mesures.append(ligne)
        if ecarts:
            raise ValueError(f"Écart sans mesure sur {fid}")
        ancien = precedent[fid]["differends"]["neon"]
        fiches[fid] = dict(
            theme_id=theme, desaccord_formel=fid in formels, champs=dossier["champs"],
            motifs_tiers=dossier["motifs_tiers"], tiers_requis=fid in accord["tiers_requis"],
            arbitrage_01=f"../arbitrages-agy.json#/fiches/{fid}/differends/neon",
            arbitrage_02=f"../reprise02/arbitrages.json#/divergences/{fid}",
            champs_01=ancien["champs"], mesures_01=ancien["mesures"],
            mesures=mesures, validation_humaine=None,
        )
    if sources_f2 != audit.keys():
        raise ValueError("Périmètre de l’audit F2 incohérent")
    lignes = [m for f in fiches.values() for m in f["mesures"]]
    compteurs = dict(
        fiches=len(fiches), mesures=len(lignes), fiches_formelles=len(formels),
        fiches_avec_ecart=len(journal), mesures_avec_ecart=sum(bool(m["champs"]) for m in lignes),
        champs_fiche=dict(champs_fiche), champs_mesure=dict(champs_mesure),
        parts_par_theme=dict(par_theme), quarts_par_lecteur={s: dict(v) for s, v in distributions.items()},
        repartition_ecarts_quarts={str(k): v for k, v in sorted(distances.items())},
        quarts_deplaces_bruts=sum(m["quarts_deplaces_bruts"] for m in lignes),
        quarts_deplaces_fusionnes=sum(m["quarts_deplaces_fusionnes"] for m in lignes),
        mesures_ecart_fusionne=sum(bool(m["quarts_deplaces_fusionnes"]) for m in lignes),
        avis_tiers_sur_parts_differentes=dict(tiers_parts), sources_f2=len(sources_f2),
    )
    return fiches, compteurs


def diagnostic():
    lectures, accord, journal, empreintes = rejouer()
    precedent = OUT.parent / "arbitrages-agy.json"
    fiches, compteurs = registre(lectures, accord, journal, lire(precedent)["fiches"],
                                lire(AUDIT), lire(V3 / "coffre/meta.json"))
    maximum = max(abs(v) for classes in accord["par_strate"].values()
                  for classe in classes.values()
                  if classe["n_fiches"] >= accord["seuils"]["effectif_min_strate_biais"]
                  for v in classe["biais_a_moins_b_pts"].values())
    if (compteurs["fiches"], compteurs["mesures"], compteurs["fiches_formelles"],
            len(accord["tiers_requis"]), compteurs["sources_f2"]) != (18, 60, 14, 11, 18):
        raise ValueError("Effectifs de V3-0.2 incohérents")
    if maximum != lire(OUT / "decision.json")["r4"]["biais_absolu_max_strates_eligibles_pts"]:
        raise ValueError("Biais maximal divergent")
    return {
        **accord, "version_source": "V3-0.2", "version_diagnostic": "V3-0.3",
        "accord_source": "../reprise02/accord.json", "rejeu_sha256": empreintes,
        "biais_absolu_max_strates_eligibles_pts": maximum,
        "analyses": ["causes.md", "droit.md", "irreductibilite.md"],
        "comparaison": "A et G avant arbitrage. R5 par ensembles. T consultatif hors calcul.",
        "ordre_quarts": list(_MASSES), "compteurs": compteurs, "registre": fiches,
    }


def publier(chemin=SORTIE):
    contenu = octets(diagnostic())
    if chemin.exists():
        if chemin.read_bytes() != contenu:
            raise ValueError(f"Diagnostic divergent déjà présent sur {chemin}")
        return
    temporaire = chemin.with_suffix(".json.tmp")
    with temporaire.open("xb") as fichier:
        fichier.write(contenu)
    try:
        if octets(lire(temporaire)) != contenu:
            raise ValueError("Diagnostic illisible")
        temporaire.rename(chemin)
    finally:
        temporaire.unlink(missing_ok=True)


if __name__ == "__main__":
    publier()
