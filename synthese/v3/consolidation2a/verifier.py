"""Rejouer les contrôles éditoriaux hors ligne, sans recalcul ni génération de carte."""
from collections import Counter
import json
from pathlib import Path
import re
import subprocess
import sys

ICI = Path(__file__).resolve().parent
SOURCE = ICI.parent / "situations"
CARTE = r"\(\.\./situations/cartographie\.md#([a-z0-9-]+)\)"


def lire(fichier):
    return json.loads(fichier.read_bytes())


def verifier():
    sys.dont_write_bytecode = True
    sys.path.insert(0, str(SOURCE))
    from livraison import cible, exiger

    subprocess.run([sys.executable, "-B", str(SOURCE / "verifier.py")],
                   cwd=ICI.parents[2], check=True)
    cas = {}
    statuts = Counter()
    for fichier in sorted(SOURCE.glob("*/releve.json")):
        for situation in lire(fichier)["situations"]:
            nom = situation["id"]
            exiger(nom not in cas, nom)
            cas[nom] = []
            for q in situation["questions"]:
                cas[nom].append(q["id"].replace(".", "-"))
                exiger(q["question"] and q["reponses"], q["id"])
                for avis in q["liens_visions"].values():
                    exiger(avis["motif"] and avis["ligne"], q["id"])
                    statuts[avis["statut"]] += 1
    exiger(statuts == {"Choix ouvert": 325, "Prévu explicitement": 52,
                       "Déduit de la philosophie": 15}, "Statuts de la remise")
    pages = {p.name: p.read_text(encoding="utf8") for p in ICI.glob("*.md")}
    selection = pages["selection.md"]
    lignes = re.findall(r"^\| \[([\w.]+)\](.*)$", pages["releve.md"], re.M)
    exiger(len(lignes) == len(cas) == 36 and set(dict(lignes)) == set(cas), "Cas")
    for nom, ligne in lignes:
        liens = re.findall(CARTE, ligne)
        ancre = nom.replace(".", "-")
        exiger(Counter(liens) == Counter(cas[nom]), nom)
        exiger(ligne.startswith(f"(selection.md#{ancre})"), nom)
        bloc = selection.split(f'<a id="{ancre}"></a>')
        exiger(len(bloc) == 2, nom)
        texte = bloc[1].split('<a id="', 1)[0]
        exiger(re.findall(CARTE, texte) == liens[:1], nom)
    exiger(len(re.findall(CARTE, selection)) == 36, "Questions en entrée")
    registre = lire(ICI / "arbitrages.json")
    original = lire(SOURCE / "arbitrages.json")
    for avant, apres in zip(original["decisions"], registre["decisions"], strict=True):
        cle = avant["id"]
        exiger(avant["objet"] == apres["objet"] and cle == apres["id"], cle)
        if cle == "06.pension":
            exiger("Accord de principe" in apres["choix"] and apres["limite"], cle)
            cible(ICI / "arbitrages.json", apres["source"])
        else:
            exiger(apres["choix"] is None and apres["motif"] is None
                   and apres["recommandation"], cle)
    for lien in registre["documents"]:
        cible(ICI / "arbitrages.json", lien)
    for nom, contenu in pages.items():
        for lien in set(re.findall(r"\]\(([^)\s]+)\)", contenu)):
            if not lien.startswith("https://"):
                cible(ICI / nom, lien)
    print("V3-2a · 36 entrées, 98 questions, 392 lectures, renvois locaux et registre conformes.")


if __name__ == "__main__":
    verifier()
