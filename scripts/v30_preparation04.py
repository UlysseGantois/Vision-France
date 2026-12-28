"""V3-0.4. Rejouer les pièces et les essais sans jamais projeter ou autoriser une campagne."""
import argparse

from scripts import v30_campagne03 as campagne
from scripts.v30_gel03 import controler
from scripts.v30_paquets import BASE, ROOT, octets, sceller, sha
from scripts.v30_relecture import _lire
from scripts.v30_trace04 import verifier_trace

REP = BASE / "preparation04"
OUT = ROOT / "synthese/v3/pilote/preparation04"
ETAT_03 = "0bcc6be01529bfb21223bb9163eaaa9727aed4ffabf228664d55435f8f6b509a"
REFERENCE = "6c91f1c4b2753b0d4fcfc032b00a99926d62b6b7"
DOCUMENTS = {"examen.json", "instruction.md", "jury.md", "contre-audit.md", "rapport.md", "arbitrage.md"}
ESSAIS = {"fiction.json", "guide-essai.md", "gemini.json", "gemini-trace.json", "claude.md",
          "claude-trace.json", "codex.json", "codex-trace.json", "neon.json", "neon-trace.json"}


def lire(path):
    return _lire(path.read_bytes())


def examen(analyses, revues):
    """Retrouver chaque extrait dans son lot uniquement, y compris les citations historiques."""
    if analyses.keys() != revues.keys():
        raise ValueError("Périmètre de l'examen divergent")
    index = {}
    for cle, ligne in analyses.items():
        lot, mid = cle.split("/")
        if lot not in campagne.LOTS:
            raise ValueError("Lot inconnu")
        paquet = lire(campagne.REP / f"aveugle/{lot[1:]}.json")
        brut = lire(campagne.CAMP / f"bruts/{lot}.txt")
        trace = lire(campagne.CAMP / f"controle/{lot}.json")["journal"][mid]
        origine = [(i, f["id"], j, m) for i, f in enumerate(paquet["fiches"])
                   for j, m in enumerate(f["mesures"]) if m["id"] == mid]
        (i, fid, j, source), = origine
        motif = brut[fid]["mesures"][j]
        champs = {"objet", "piece", "motif", "constat", "epreuve", "manque"}
        if (ligne.keys() != (champs | ({"historique"} if trace["compression"] else set()))
                or any(not isinstance(ligne[k], str) or not ligne[k].strip() for k in champs)
                or motif["id"] != mid or ligne["motif"] not in motif["motif"]):
            raise ValueError(f"{cle} · motif ou examen invalide")
        attribut = next((k for k in ("intitule", "precision") if ligne["piece"] in source[k]), None)
        if not attribut:
            raise ValueError(f"{cle} · extrait de la pièce absent")
        if trace["compression"]:
            h = ligne["historique"]
            pointeurs = {}
            for v, variante in enumerate(paquet["variantes"]):
                debut = f"/variantes/{v}/"
                pointeurs[debut + "vision_directrice"] = variante["vision_directrice"]
                for n, acte in enumerate(variante["mecanismes_concrets"]):
                    pointeurs[debut + f"mecanismes_concrets/{n}/description"] = acte["description"]
            if (h.keys() != {"pointeur", "extrait"} or not h["extrait"].strip()
                    or h["extrait"] not in pointeurs.get(h["pointeur"], "")):
                raise ValueError(f"{cle} · appui historique absent")
        elif trace["voie_r5"] != "mixte":
            raise ValueError(f"{cle} · revue inattendue")
        index[cle] = dict(piece=f"/fiches/{i}/mesures/{j}/{attribut}",
                          motif=f"/{fid}/mesures/{j}/motif",
                          controle="compression" if trace["compression"] else "voie_mixte",
                          cloture_03=revues[cle]["cloture_sans_modification"])
    return index


def empreinte(path):
    contenu = path.read_bytes()
    if not contenu.decode("utf-8").strip():
        raise ValueError(f"Pièce vide {path.name}")
    return sha(contenu)


def inventaire(dossier, attendus):
    if {p.name for p in dossier.iterdir()} != attendus:
        raise ValueError(f"Inventaire divergent dans {dossier.name}")


def essais(dossier, guide):
    """Contrôle d'un essai fictif et d'une critique qualitativement distincte."""
    fiction = lire(dossier / "fiction.json")
    sessions = set()
    inventaire(dossier, ESSAIS)
    if empreinte(dossier / "fiction.json") != "ee5ff67fdcacfe12136cb5e7356e6f7ee4eb1fd2dfeb10e7de59c3d4c7aca04b":
        raise ValueError("Jeu fictif divergent")
    for nom, modele in (("gemini.json", "gemini-4-neon-high"), ("claude.md", "claude-sonnet-5-5-high"),
                        ("codex.json", "gpt-6.3-astra/high"), ("neon.json", "gemini-4-neon-high")):
        trace = lire(dossier / (nom.split(".")[0] + "-trace.json"))
        version = guide if nom in ("codex.json", "neon.json") else dossier / "guide-essai.md"
        if (trace["modele"] != modele or trace["guide_sha256"] != empreinte(version)
                or trace["fiction_sha256"] != empreinte(dossier / "fiction.json")
                or trace["reponse_sha256"] != empreinte(dossier / nom)):
            raise ValueError(f"Pièces d'essai divergentes pour {nom}")
        if nom == "codex.json":
            if trace["fork_turns"] != "none" or trace["contexte"] != "epreuve":
                raise ValueError("Contexte fictif non isolé")
            continue
        r = trace["resultat"]
        if (trace["etapes"] != ["agent_response", "user_input"] or r["status"] != "SUCCESS"
                or type(r["num_turns"]) is not int or r["num_turns"] != 1
                or not isinstance(r["conversation_id"], str) or not r["conversation_id"].strip()
                or r["conversation_id"].strip() in sessions):
            raise ValueError(f"Trace fictive divergente pour {nom}")
        sessions.add(r["conversation_id"].strip())
    if (fiction["theme_id"] != "atelier-fictif" or len(fiction["fiches"]) != 1
            or fiction["fiches"][0]["id"] != "Z"
            or [m["source"] for m in fiction["fiches"][0]["mesures"]] != [f"fiction-{i}" for i in range(1, 6)]):
        raise ValueError("Exercice distinct des lots requis")
    resultats = {}
    for nom in ("gemini", "codex", "neon"):
        _, journal = verifier_trace(fiction, lire(dossier / f"{nom}.json"))
        resultats[nom] = {k: dict(decisions=len(t["decisions"]), voie=t["voie_r5"],
                                  condition_residuelle=t["condition_residuelle"],
                                  compression=t["compression"], revue_requise=t["revue_requise"])
                          for k, t in journal.items()}
    return resultats


def verifier_suspension():
    inventaire(OUT, DOCUMENTS | {"essais"})
    inventaire(OUT / "essais", ESSAIS)
    source = campagne.OUT / "etat.json"
    if sha(source.read_bytes()) != ETAT_03 or octets(campagne.etat()) != source.read_bytes():
        raise ValueError("État de campagne .03 divergent")
    if (lire(source)["comparaison_possible"] or (campagne.CAMP / "projections").exists()
            or (campagne.OUT / "accord.json").exists()):
        raise ValueError("Suspension .03 non respectée")
    if {p.name for p in REP.iterdir()} - {"aveugle", "gel.json"}:
        raise ValueError("Seule la préparation est admise")
    if (BASE / "campagne04").exists() or (OUT.parent / "campagne04").exists():
        raise ValueError("Campagne .04 hors mandat")


def preparer():
    verifier_suspension()
    index = examen(lire(OUT / "examen.json"), campagne.lire_revues())
    etat = lire(campagne.OUT / "etat.json")
    if sorted(k for k, v in index.items() if not v["cloture_03"]) != etat["revues_non_resolues"]:
        raise ValueError("Modification de clôture")
    precedent = lire(campagne.GEL)
    fichiers = {"aveugle/guide.md": (REP / "aveugle/guide.md").read_bytes()}
    for n in campagne.NUMEROS:
        nom = f"aveugle/{n}.json"
        data = (campagne.REP / nom).read_bytes()
        if sha(data) != precedent["sha256"][nom] or data.count(b"V3-0.3") != 1:
            raise ValueError(f"Paquet initial divergent {n}")
        fichiers[nom] = data.replace(b"V3-0.3", b"V3-0.4")
    pieces = [OUT / n for n in sorted(DOCUMENTS)]
    pieces += [OUT / "essais" / n for n in sorted(ESSAIS)]
    pieces += [campagne.OUT / "validation.json", campagne.OUT / "revues.json", campagne.GEL,
               ROOT / "politique/protocole_v3.json", ROOT / "synthese/v3/plan-pilote-v3-1.json",
               ROOT / "scripts/v30_trace04.py", ROOT / "scripts/v30_preparation04.py",
               OUT.parent / "reprise02/accord.json", OUT.parent / "reprise02/decision.json"]
    for p in pieces:
        empreinte(p)
    r4 = lire(OUT.parent / "reprise02/decision.json")["r4"]
    if r4["statut"] != "FAIL" or r4["sha256"] != empreinte(OUT.parent / "reprise02/accord.json"):
        raise ValueError("Référence R4 divergente")
    gel = dict(version="V3-0.4", phase="V3-0", date="2026-12-26", reference=REFERENCE,
               statut="preparatoire_non_diffusable", etat_03_sha256=ETAT_03,
               dernier_accord="V3-0.2", r4="FAIL", comparaison_03=False, examen=index,
               essais_fictifs=essais(OUT / "essais", REP / "aveugle/guide.md"), validation_humaine=None,
               campagne_autorisee=False, plan_approuve=False, go_v3_1=False,
               validation_externe_ouverte=False, ajouts_autorises=0,
               entrees_lf={p.relative_to(ROOT).as_posix(): sha(p.read_bytes().replace(b"\r\n", b"\n"))
                           for p in pieces},
               sha256={k: sha(v) for k, v in fichiers.items()},
               **{k: precedent[k] for k in ("partition_sha256", "doubles", "tirage_sha256",
                                             "meta_sha256", "mesures")})
    return fichiers, gel


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sceller", action="store_true", help="Créer le gel préparatoire absent uniquement")
    args = parser.parse_args()
    fichiers, gel = preparer()
    if args.sceller:
        if ({p.name for p in (REP / "aveugle").iterdir()} != {k.split("/")[1] for k in fichiers}
                or any((REP / k).read_bytes() != v for k, v in fichiers.items())):
            raise ValueError("Pièces divergentes avant le gel")
        sceller(REP / "gel.json", gel)
    controler(REP, fichiers, gel)
    print("V3-0.4 préparatoire · 12 examens, 11 réserves maintenues · 5 fictions · aucune autorisation")


if __name__ == "__main__":
    main()
