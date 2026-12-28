"""Paquets communs V3-0.5. Aucune sortie de lecteur ne sert au gel."""
from copy import deepcopy
import json

from scripts.v30_paquets import BASE, ROOT, sha, lire, sceller
from scripts.v30_campagne03 import sauvegarder
from scripts.v30_format05 import verifier_trace
from scripts.v30_relecture import _lire

PREP = BASE / "preparation05"
DOC = BASE / "coffre05"
OUT = ROOT / "synthese/v3/pilote/lecture05"
CAMP = BASE / "lecture05"
LOTS = ("A06", "G06", "A01", "G01", "A18", "G18")
MODELES = dict(A="gpt-6.3-astra/high", G="gemini-4-neon-high")
GEL = CAMP / "gel-formel.json"


def historiques():
    dossier = OUT.parent / "lecture04"
    etat = lire(dossier / "etat.json")
    incidents = sorted(f"{k}/{m}" for k, lignes in etat["erreurs"].items() for m in lignes)
    reserves = lire(dossier / "revues.json")
    axes = {k: [axe for axe in ("voie", "retrait", "domaine") if v[axe] == "reserve"]
            for k, v in reserves.items() if not v["close"]}
    anciens = {k: v["axe"].split("_")[0] for k, v in
               lire(dossier / "bilan.json")["cas_documentaires"].items()}
    population = set(axes).union(incidents)
    registre = lire(OUT / "registre.json")["mesures"]
    if ((len(axes), len(incidents), len(population), len(anciens)) != (16, 4, 17, 12)
            or population != {k for r in registre.values() for k in r["occurrences"]}):
        raise ValueError("Inventaire historique divergent")
    return dict(incidents=incidents, axes=axes, historiques=anciens)


def construire():
    delta = lire(PREP / "delta.json")
    controle = lire(DOC / "controle.json")
    if delta != {k: v["retenu"] for k, v in controle.items() if v["retenu"]}:
        raise ValueError("Delta non vérifié")
    paquets, ecarts, vus = {}, {}, set()
    for n in ("06", "01", "18"):
        initial = lire(BASE / f"preparation04/aveugle/{n}.json")
        precedent = lire(BASE / f"reprise02/aveugle/{n}.json")
        nouveau = deepcopy(initial)
        nouveau["version"] = "V3-0.5"
        if initial["variantes"] != precedent["variantes"] or initial["themes"] != precedent["themes"]:
            raise ValueError("Référentiels divergents")
        for a, b in zip(precedent["fiches"], nouveau["fiches"], strict=True):
            if a["id"] != b["id"] or a["id"] in ecarts:
                raise ValueError("Fiches divergentes")
            d = ecarts[a["id"]] = dict(theme=n, vs02=[], vs04=[])
            for m, z in zip(a["mesures"], b["mesures"], strict=True):
                mid = z["id"]
                if dict(m, precision=z["precision"]) != z or mid in vus:
                    raise ValueError("Mesures divergentes")
                vus.add(mid)
                if mid in delta:
                    z["precision"] += " " + delta[mid]
                    d["vs04"].append(mid)
                if z != m:
                    d["vs02"].append(mid)
        paquets[n] = (json.dumps(nouveau, ensure_ascii=False, separators=(",", ":")) + "\n").encode()
    if not delta.keys() <= vus or len(vus) != 60 or len(ecarts) != 18:
        raise ValueError("Périmètre divergent")
    return paquets, ecarts


def preparer():
    lots, suivi = construire()
    for n, b in lots.items():
        sauvegarder(PREP / "aveugle" / (n+".json"), b)
    sceller(OUT / "ecarts.json", suivi)


def essai_complet():
    d = OUT / "essais"
    t = lire(OUT / "essai.json")
    f = d / "fiction.json"
    b = (d / "brut.json").read_bytes()
    guide = (PREP / "aveugle/guide.md").read_bytes()
    if (t["guide_sha256"] != sha(guide) or t["reponse_sha256"] != sha(b)
            or t["fiction_sha256"] != sha(f.read_bytes()) or t["modele"] != MODELES["A"]
            or t["fork_turns"] != "none" or t["conforme"] is not True):
        raise ValueError("Essai divergent")
    fictif = lire(f)
    _, journal = verifier_trace(fictif, _lire(b))
    if (len(journal), len(fictif["fiches"]), fictif["theme_id"]) != (27, 8, "atelier-fictif"):
        raise ValueError("Taille ou périmètre de l’essai divergent")
    return t


def contrat():
    lots, suivi = construire()
    if suivi != lire(OUT / "ecarts.json") or any(
            b != (PREP / f"aveugle/{n}.json").read_bytes() for n, b in lots.items()):
        raise ValueError("Pièces altérées")
    protocole = ROOT / "politique/protocole_v3.json"
    fichiers = [protocole, BASE / "coffre/meta.json", BASE / "coffre/tirage.json",
                BASE / "coffre/sources.json", BASE / "coffre/audit-f2-03.json",
                PREP / "delta.json", PREP / "aveugle/guide.md",
                *(PREP / f"aveugle/{n}.json" for n in lots),
                *sorted(DOC.glob("*.json")),
                *(OUT / (k+".json") for k in ("mandat", "registre", "plan", "ecarts", "essai",
                                               "audit", "jury", "consigne-revue"))]
    for nom in ("audit", "jury"):
        if lire(OUT / (nom+".json"))["campagne"] is not True:
            raise ValueError("Avis défavorable")
    if lire(OUT / "audit.json")["contexte"] == lire(OUT / "jury.json")["contexte"]:
        raise ValueError("Jury non indépendant")
    essai = essai_complet()
    if (essai["mesures"], essai["fiches"], essai["conforme"]) != (27, 8, True):
        raise ValueError("Essai insuffisant")
    fichiers.extend(ROOT / "scripts" / (nom+".py") for nom in
                    ("v30_format05","v30_gel05","v30_lecture05","v30_bilan05","v30_quarts03",
                     "v30_masses","v30_accord","v30_trace04"))
    empreintes = {f.relative_to(ROOT).as_posix(): sha(f.read_bytes().replace(b"\r\n", b"\n")
                  if f.suffix == ".py" or f == protocole else f.read_bytes()) for f in fichiers}
    return dict(edition="V3-0.5", date="2026-12-28", base="f788ced", lots=list(LOTS),
                modeles=MODELES, r4=lire(protocole)["double_evaluation_a_priori"],
                revue=historiques(), sha256=empreintes, go_v3_1=False, externe=False)


def verifier(empreinte):
    if not empreinte or sha(GEL.read_bytes()) != empreinte or lire(GEL) != contrat():
        raise ValueError("Gel non conforme")
    return lire(GEL)


def entree(lot, empreinte):
    if lot not in LOTS:
        raise ValueError("Lot hors mandat")
    verifier(empreinte)
    return [(PREP / "aveugle" / f).read_bytes() for f in ("guide.md", lot[1:]+".json")]
