"""Rejouer les contrôles V3-0.5 hors ligne. Cette commande ne lance aucun lecteur."""
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

from scripts.v30_gel05 import verifier, OUT, CAMP, ROOT, GEL
from scripts.v30_diagnostic05 import bilan, verifier_depots
from scripts.v30_paquets import lire, sha, octets

GEL_SHA256 = "eae8de7a7afe28b1ab4e433379a680f3955b3ea1acfad68ec42bac0750c42763"


def verifier_etat():
    verifier(GEL_SHA256)
    print("Guide, essai, mandat et trois paquets conformes")
    if not (OUT / "sessions.json").is_file():
        raise ValueError("Campagne incomplète")
    controle = verifier_depots(GEL_SHA256)
    if controle != lire(OUT / "controle.json"):
        raise ValueError("Contrôles divergents")
    print("Six dépôts conformes aux traces, collision de nom maintenue")
    etat = bilan(GEL_SHA256)
    if etat != lire(OUT / "bilan.json"):
        raise ValueError("Bilan divergent")
    if etat["comparaison_possible"] or any(
            x.exists() for x in (OUT / "accord.json", OUT / "progression.json", CAMP / "projections")):
        raise ValueError("Calcul malgré suspension")
    else:
        print("Comparaison suspendue")
    print(sha(octets(etat)))
    return etat


def rejouer():
    # Une archive documentaire antérieure au pilote a été gelée en CRLF sur Windows.
    # Git la restitue en LF. Aucun octet d'entrée des lecteurs n'est concerné.
    nom = "politique/v3/coffre/audit-f2-03.json"
    b = (ROOT / nom).read_bytes()
    attendu = lire(GEL)["sha256"][nom]
    if sha(b) == attendu:
        verifier_etat()
        return
    copie = b.replace(b"\n", b"\r\n")
    if b"\r" in b or sha(copie) != attendu or sha(GEL.read_bytes()) != GEL_SHA256:
        raise ValueError("Archive documentaire divergente")
    print("Rejeu en copie temporaire avec les fins de ligne originales du seul audit F2 .03")
    with tempfile.TemporaryDirectory() as tmp:
        racine = Path(tmp)
        for rep in ("scripts", "politique/v3", "synthese/v3/pilote"):
            shutil.copytree(ROOT / rep, racine / rep, ignore=shutil.ignore_patterns("__pycache__"))
        for f in ("politique/protocole_v3.json", "themes/taxonomy.json", "schemas/alignement_politique.schema.json"):
            (racine / f).parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(ROOT / f, racine / f)
        for f in (ROOT / "themes").glob("*/manifest.json"):
            dst = racine / f.relative_to(ROOT)
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(f, dst)
        (racine / nom).write_bytes(copie)
        subprocess.run([sys.executable, "-m", "scripts.v30_verifier05"], cwd=racine, check=True)


if __name__ == "__main__":
    rejouer()
