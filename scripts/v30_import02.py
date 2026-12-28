"""Importer un résultat local agy sans lancer le CLI ni modifier une lecture scellée."""
from pathlib import Path
import argparse

from scripts.v30_contre_audit import decoder
from scripts.v30_paquets import ROOT, lire, sceller, sha
from scripts.v30_relecture import BASE, verifier_entrees, projeter
from scripts.validate_politique import budgets


def importer(dossier):
    paquets, _, gel = verifier_entrees()
    trace = lire(dossier / "trace.json")
    num = trace["theme"]
    paquet = paquets[num]
    contenu = (dossier / "out.json").read_bytes()
    reponse = lire(dossier / "out.json")
    if (trace["modele"] != "gemini-4-neon-high" or trace["code"] != 0
            or reponse["status"] != "SUCCESS" or reponse["num_turns"] != 1
            or trace["guide_sha256"] != gel["sha256"]["aveugle/guide.md"]
            or trace["paquet_sha256"] != gel["sha256"][f"aveugle/{num}.json"]
            or sha(contenu) != trace["reponse_brute_sha256"]):
        raise ValueError("Réponse ou empreintes non conformes")
    notes = decoder(reponse["response"])
    tid = paquet["theme_id"]
    projeter(paquet, notes, budgets(ROOT, {tid})[tid])
    archive = {k: reponse[k] for k in ("response", "usage", "num_turns", "duration_seconds", "status")}
    archive["trace"] = trace
    sceller(BASE / f"traces/G{num}.json", archive)
    sceller(BASE / f"scelles/G{num}.json", notes)
    print(num, len(notes), reponse["usage"])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("dossier", type=Path)
    importer(parser.parse_args().dossier)
