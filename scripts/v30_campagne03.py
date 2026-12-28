"""Campagne unique sur les pièces .03. Aucun appel de modèle dans le rejeu."""
from datetime import datetime, timezone
import json

from scripts.v30_accord import rapport
from scripts.v30_contre_audit import decoder
from scripts.v30_gel03 import REP, controler, preparer
from scripts.v30_masses import _FICHE, _qualifier, _texte
from scripts.v30_paquets import BASE, ROOT, lire, octets, sceller, sha
from scripts.v30_quarts03 import calculer
from scripts.v30_relecture import _lire, projeter
from scripts.v30_revue import REGISTRE, revue
from scripts.v30_trace03 import verifier_trace
from scripts.validate_politique import budgets

CAMP = BASE / "campagne03"
OUT = ROOT / "synthese/v3/pilote/campagne03"
GEL = CAMP / "gel-formel.json"
NUMEROS = ("18", "01", "06")
LOTS = tuple(s + n for s in "AG" for n in NUMEROS)
MODELES = {"A": "gpt-6.3-astra/high", "G": "gemini-4-neon-high"}
EMPREINTES = {
    "preparation": "b87605b39a39782a61f3a8f8c17adf3bb9d5e77631f5eceb84d0e5cf3380e5b3",
    "registre": "344ed43f1a9e03b04d4d18607928ea97605f72f9f959d443d38480ef98bfe08a",
    "validation": "a9387554eeed77aa3909462c72873737b14923fe4068c6c9f4f9d1dc8e700589",
}


def gel_formel():
    fichiers, gel = preparer()
    controler(REP, fichiers, gel)
    chemins = [REP / "gel.json", REGISTRE, OUT / "validation.json"]
    if [sha(p.read_bytes()) for p in chemins] != list(EMPREINTES.values()):
        raise ValueError("Empreintes des préalables divergentes")
    v = lire(chemins[2])
    if not v["revue_close"] or not v["campagne_unique_autorisee"] or v["go_v3_1"]:
        raise ValueError("Autorisation absente")
    return dict(phase="V3-0", date=v["date"], statut="formel_unique", prealables=EMPREINTES,
                lots=list(LOTS), modeles=MODELES, validation_externe_ouverte=False, go_v3_1=False,
                arret_au_premier_refus_quota=True, remplacement=False,
                **{k: gel[k] for k in ("sha256", "doubles", "mesures", "meta_sha256",
                                       "partition_sha256", "tirage_sha256")})


def figer():
    if octets(revue()) != REGISTRE.read_bytes():
        raise ValueError("Revue historique divergente")
    sceller(GEL, gel_formel())


def entree(num):
    if num not in NUMEROS or GEL.read_bytes() != octets(gel_formel()):
        raise ValueError("Lot hors gel")
    d = REP / "aveugle"
    return (d / "guide.md").read_bytes(), (d / f"{num}.json").read_bytes()


def sauvegarder(chemin, b):
    """Conserver les octets reçus, même si la lecture est irrecevable."""
    chemin.parent.mkdir(parents=True, exist_ok=True)
    if chemin.exists():
        if chemin.read_bytes() != b:
            raise ValueError(f"Brut divergent sur {chemin}")
        return
    tmp = chemin.with_suffix(".tmp")
    with tmp.open("xb") as fichier:
        fichier.write(b)
    if tmp.read_bytes() != b:
        raise ValueError(chemin)
    tmp.rename(chemin)


def message(guide, paquet):
    contenu = [dict(type="text", text=b.decode()) for b in (guide, paquet)]
    return json.dumps(dict(event="user", message=dict(content=contenu)),
                      ensure_ascii=False).encode() + b"\n"


def importer(lot, dossier):
    """Une seule entrée locale. Aucune consultation des autres lecteurs."""
    if lot not in LOTS:
        raise ValueError("Lot hors campagne")
    serie, n = lot[0], lot[1:]
    guide, paquet = entree(n)
    if serie == "A":
        if ((dossier / "guide.md").read_bytes(), (dossier / "lot.json").read_bytes()) != (guide, paquet):
            raise ValueError("Livraison aveugle divergente")
        fichier = dossier / "brut.json"
        brut = fichier.read_bytes()
        trace = dict(contexte=dossier.name, fork_turns="none",
                     depot_utc=datetime.fromtimestamp(fichier.stat().st_mtime, timezone.utc).isoformat())
    elif serie == "G":
        trace = _lire((dossier / "session.json").read_bytes())
        lignes = (dossier / "events").read_bytes().splitlines()
        evenements = [_lire(ligne) for ligne in lignes if ligne.strip()]
        resultats = [e["result"] for e in evenements if e["event"] == "result"]
        if len(resultats) != 1:
            raise ValueError("Nombre de réponses différent de un")
        resultat = resultats[0]
        brut = resultat["response"].encode()
        trace["resultat"] = {k: v for k, v in resultat.items() if k != "response"}
        trace["etapes"] = sorted({e["step_update"]["step_type"] for e in evenements
                                  if e["event"] == "step_update"})
    else:
        raise ValueError(lot)
    sauvegarder(CAMP / f"bruts/{lot}.txt", brut)
    commun = dict(theme=n, modele=MODELES[serie], gel_sha256=sha(GEL.read_bytes()),
                  guide_sha256=sha(guide), paquet_sha256=sha(paquet), brut_sha256=sha(brut))
    if any(trace[k] != commun[k] for k in commun.keys() & trace.keys()):
        raise ValueError("Trace source divergente")
    sceller(CAMP / f"traces/{lot}.json", trace | commun)


def verifier_brut(lot):
    if lot not in LOTS:
        raise ValueError("Lot hors campagne")
    serie, n = lot[0], lot[1:]
    guide, paquet = entree(n)
    b = (CAMP / f"bruts/{lot}.txt").read_bytes()
    t = _lire((CAMP / f"traces/{lot}.json").read_bytes())
    if (t["theme"] != n or t["modele"] != MODELES[serie]
            or t["gel_sha256"] != sha(GEL.read_bytes()) or t["guide_sha256"] != sha(guide)
            or t["paquet_sha256"] != sha(paquet) or t["brut_sha256"] != sha(b)):
        raise ValueError(f"{lot} · trace ou pièces divergentes")
    if serie == "G":
        r = t["resultat"]
        if (t["code"] or r["status"] != "SUCCESS" or r["num_turns"] != 1
                or t["etapes"] != ["agent_response", "user_input"]
                or t["stdin_sha256"] != sha(message(guide, paquet))):
            raise ValueError(f"{lot} · intervention extérieure ou appel invalide")
    elif t["fork_turns"] != "none":
        raise ValueError(f"{lot} · historique non isolé")
    return _lire(paquet), decoder(b.decode("utf-8-sig")), t


def verifier_lot(paquet, notes):
    """Poursuivre les contrôles par mesure même si une autre bloque le lot."""
    attendus = {f["id"] for f in paquet["fiches"]}
    if not isinstance(notes, dict) or set(notes) != attendus:
        raise ValueError("Périmètre des fiches divergent")
    erreurs, journal = {}, {}
    variantes = [v["id"] for v in paquet["variantes"]]
    for f in paquet["fiches"]:
        fid = f["id"]
        lignes = notes[fid]["mesures"]
        if [m["id"] for m in lignes] != [m["id"] for m in f["mesures"]]:
            raise ValueError(f"{fid} · ordre ou périmètre divergent")
        for src, m in zip(f["mesures"], lignes, strict=True):
            cle = src["id"]
            un = dict(paquet, fiches=[dict(f, mesures=[src])])
            try:
                _, details = verifier_trace(un, {fid: dict(notes[fid], mesures=[m])})
                j = details[cle]
                if j["decisions"]:
                    j["inverse"] = calculer(j["decisions"], variantes, inverse=True)
                journal[cle] = j
            except (ValueError, KeyError, TypeError) as exc:
                erreurs[cle] = str(exc)
    if not erreurs:
        verifier_trace(paquet, notes)
    return dict(erreurs=erreurs, journal=journal,
                revues=[k for k, j in journal.items() if j["revue_requise"]])


def verifier_format(paquet, notes):
    """Vérifier aussi les dominantes et la taxonomie, sans calculer d'accord ni de masses."""
    copie, _ = verifier_trace(paquet, notes)
    variantes = {v["id"]: v for v in paquet["variantes"]}
    cibles = {t["id"] for t in paquet["themes"]} - {paquet["theme_id"]}
    for fiche in paquet["fiches"]:
        reponse = copie[fiche["id"]]
        if (set(reponse) != _FICHE or type(reponse["niveau2"]) is not bool
                or reponse["r1"] not in ("indetermine", "non_transferable")):
            raise ValueError(f"{fiche['id']} · format de fiche non conforme")
        for cle in ("motif_r1", "motif_n2"):
            _texte(reponse, cle, editorial=True)
        paires = zip(fiche["mesures"], reponse["mesures"], strict=True)
        for i, (src, m) in enumerate(paires, 1):
            source = dict(src, intitule=src["intitule"] + "\n" + src["precision"])
            _qualifier(m, source, variantes, cibles, i)


def prealable():
    """Barrière avant tout rapprochement. Rejouer aussi les calculs des lecteurs."""
    for lot in LOTS:
        for folder, suffix in (("bruts", ".txt"), ("traces", ".json"), ("controle", ".json")):
            if not (CAMP / folder / (lot + suffix)).is_file():
                raise ValueError(f"{lot} · livraison incomplète")
    sessions = set()
    lectures, empreintes = {}, {}
    for lot in LOTS:
        p, a, t = verifier_brut(lot)
        identifiant = t["resultat"]["conversation_id"] if lot.startswith("G") else t["contexte"]
        if not identifiant or identifiant in sessions:
            raise ValueError("Contexte réutilisé")
        sessions.add(identifiant)
        controle = verifier_lot(p, a)
        if not controle["erreurs"]:
            verifier_format(p, a)
        if octets(controle) != (CAMP / f"controle/{lot}.json").read_bytes():
            raise ValueError(f"{lot} · contrôle divergent")
        lectures[lot] = p, a, controle
        empreintes[lot] = dict(brut=t["brut_sha256"], trace=sha(octets(t)), controle=sha(octets(controle)))
    return lectures, empreintes


def actes_a_revoir(lectures):
    return {f"{lot}/{k}" for lot, (_, _, c) in lectures.items()
            for k, ligne in c["journal"].items() if ligne.get("compression") or ligne["revue_requise"]}


def autoriser_projection(lectures, empreintes, revue_documentaire):
    if any(c["erreurs"] for _, _, c in lectures.values()):
        raise ValueError("Erreur de lecture non régularisable dans les scellés")
    requis = actes_a_revoir(lectures)
    if revue_documentaire.keys() != requis:
        raise ValueError("Périmètre des revues incomplet ou inattendu")
    for cle in requis:
        lot = cle.split("/")[0]
        r = revue_documentaire[cle]
        if (r.get("cloture_sans_modification") is not True or not r.get("motif", "").strip()
                or r.get("controle_sha256") != empreintes[lot]["controle"]):
            raise ValueError(f"{cle} · revue non résolue")


def lire_revues():
    return _lire((OUT / "revues.json").read_bytes())


def etat():
    """Inventaire individuel uniquement. Ne calcule aucun score interlecteurs."""
    if octets(revue()) != REGISTRE.read_bytes():
        raise ValueError("Revue préalable divergente")
    lectures, empreintes = prealable()
    revues = lire_revues()
    requis = actes_a_revoir(lectures)
    if revues.keys() != requis:
        raise ValueError("Périmètre des revues divergent")
    for cle, ligne in revues.items():
        lot = cle.split("/")[0]
        if (ligne["controle_sha256"] != empreintes[lot]["controle"]
                or not ligne["motif"].strip() or type(ligne["cloture_sans_modification"]) is not bool):
            raise ValueError(f"{cle} · pièce de revue divergente")
    incidents = {f"{lot}/{k}": msg for lot, (_, _, c) in lectures.items()
                 for k, msg in c["erreurs"].items()}
    suspens = sorted(k for k in requis if not revues[k]["cloture_sans_modification"])
    return dict(gel_sha256=sha(GEL.read_bytes()), lectures=empreintes,
                revues_sha256=sha((OUT / "revues.json").read_bytes()),
                erreurs=incidents, revues_non_resolues=suspens,
                comparaison_possible=not incidents and not suspens)


def comparer():
    """Aucune correction de note, aucun avis tiers dans la mesure de l'accord."""
    instantane = etat()
    if octets(instantane) != (OUT / "etat.json").read_bytes() or not instantane["comparaison_possible"]:
        raise ValueError("Comparaison suspendue")
    lectures, empreintes = prealable()
    revues = lire_revues()
    autoriser_projection(lectures, empreintes, revues)
    montants = budgets(ROOT, {p["theme_id"] for p, _, _ in lectures.values()})
    series = {"A": {}, "G": {}}
    for lot, (paquet, notes, _) in lectures.items():
        sans_trace, _ = verifier_trace(paquet, notes)
        projection = projeter(paquet, sans_trace, montants[paquet["theme_id"]])
        series[lot[0]].update(projection)
    meta = BASE / "coffre/meta.json"
    if sha(meta.read_bytes()) != lire(GEL)["meta_sha256"]:
        raise ValueError("Métadonnées divergentes")
    accord = rapport(series["A"], series["G"], lire(meta))
    if (accord["global"]["n_fiches"], accord["global"]["n_mesures"]) != (18, 60):
        raise ValueError("Périmètre R4 divergent")
    decision = ("FAIL" if accord["seuils_non_respectes"] else
                "INDETERMINE" if accord["criteres_indefinis"] else
                "ARBITRAGE_REQUIS" if accord["tiers_requis"] else "SEUILS_ATTEINTS")
    accord.update(statut="formel_pre_arbitrage", decision=decision, validation_humaine=None,
                  gel_sha256=sha(GEL.read_bytes()), lectures=empreintes,
                  revue_sha256=sha((OUT / "revues.json").read_bytes()), go_v3_1=False)
    return series, accord


if __name__ == "__main__":
    controle = etat()
    if octets(controle) != (OUT / "etat.json").read_bytes():
        raise SystemExit("Inventaire divergent")
    if controle["comparaison_possible"]:
        projections, bilan = comparer()
        if octets(bilan) != (OUT / "accord.json").read_bytes():
            raise SystemExit("Accord divergent")
        for serie, valeurs in projections.items():
            if octets(valeurs) != (CAMP / f"projections/{serie}.json").read_bytes():
                raise SystemExit("Projection divergente")
        print(bilan["decision"])
    else:
        if (OUT / "accord.json").exists() or (CAMP / "projections").exists():
            raise SystemExit("Résultat présent malgré suspension")
        print("Rejeu conforme · comparaison suspendue", controle["revues_non_resolues"],
              list(controle["erreurs"]))
