"""V3-0C. Vérification hors ligne contre la préparation e8c09ff, sans calcul macro."""

import argparse
import hashlib
import json
import subprocess
from pathlib import Path

ICI = Path(__file__).resolve().parent
RACINE = ICI.parents[2]
REFERENCE = ICI / "reference.json"
COMMIT = "e8c09ff7188e8788e292eebe4b2490058d344baf"
PILOTE = "synthese/v3/pilote"
SCELLES = [
    f"{PILOTE}/{lot}/scelles.json"
    for lot in ("experience07", "diagnostic08", "europe31a", "retraites31b", "energie31b", "essai31c")
] + [f"{PILOTE}/experience07/scelles-controles.json"]


def exiger(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def lire(chemin: str) -> dict:
    return json.loads((RACINE / chemin).read_text(encoding="utf-8"))


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def inventaire() -> dict:
    themes = {}
    for ligne in lire("themes/taxonomy.json")["themes"]:
        theme = ligne["id"]
        exiger(theme.startswith(f"{ligne['numero']:02d}-") and theme not in themes, theme)
        manifeste = lire(f"themes/{theme}/manifest.json")
        variantes = [v["id"] for v in manifeste["variantes"]]
        exiger(manifeste["theme_id"] == theme and len(variantes) == 4, theme)
        themes[theme] = variantes
    exiger(sorted(t[:2] for t in themes) == [f"{i:02d}" for i in range(1, 19)], "Taxonomie")
    identifiants = {v for variantes in themes.values() for v in variantes}
    exiger(len(identifiants) == 72 and all(identifiants), "Identifiants des variantes")

    programmes = {}
    retenues = set()
    ventilation = lire("synthese/ventilation-programmes.json")
    exiger(set(ventilation["ventilation"]) == identifiants, "Ventilation des variantes")
    for numero, programme in enumerate(lire("synthese/scenarios-globaux.json")["programmes"], 1):
        code = f"P{numero}"
        choix = {}
        for ligne in programme["choix"]:
            theme, variante = ligne["theme_id"], ligne["variante_id"]
            exiger(theme not in choix and variante in themes.get(theme, []), f"{code} {theme} {variante}")
            ajustement = ligne["ajustement"]
            exiger(ajustement.strip(), f"Ajustement vide {code} {theme}")
            choix[theme] = {"variante_id": variante, "ajustement_sha256": sha(ajustement.encode())}
            retenues.add(variante)
        exiger(choix.keys() == themes.keys(), f"Couverture de {code}")
        corrections = programme["corrections_appliquees"]
        exiger(set(corrections) <= ventilation["reclassements"].keys(), f"Corrections de {code}")
        programmes[code] = {"id": programme["id"], "choix": choix, "corrections_appliquees": corrections}
    exiger(len(programmes) == 4 and retenues == identifiants, "Couverture P1–P4")
    exiger({p["id"] for p in programmes.values()} == ventilation["programmes"].keys(), "Programmes")
    return {"themes": themes, "programmes": programmes}


def empreintes(chemins: set[str]) -> dict[str, str]:
    """Comparer les octets au blob Git, en acceptant aussi les sorties texte CRLF."""
    sortie = subprocess.check_output(
        ["git", "ls-tree", "-r", "-z", COMMIT, "--", *sorted(chemins)], cwd=RACINE
    )
    resultat = {}
    for entree in sortie.split(b"\0"):
        if not entree:
            continue
        meta, nom = entree.split(b"\t", 1)
        chemin = nom.decode()
        attendu = meta.split()[2].decode()
        data = (RACINE / chemin).read_bytes()
        if not chemin.endswith(".gz"):
            data = data.replace(b"\r\n", b"\n")
        blob = b"blob %d\0" % len(data) + data
        exiger(hashlib.sha1(blob).hexdigest() == attendu, f"Écart avec {COMMIT[:7]} : {chemin}")
        resultat[chemin] = sha(data)
    dossiers = {parent.as_posix() for nom in resultat for parent in Path(nom).parents}
    absents = chemins - resultat.keys() - dossiers
    exiger(not absents, f"Absents de Git : {absents}")
    return resultat


def controle() -> dict:
    # Vérifier les index avant de suivre les chemins de pièces qu'ils contiennent.
    index = empreintes(set(SCELLES))
    proteges = {
        "AGENTS.md", "themes/taxonomy.json", "synthese/v3/baseline_ref.json",
        "synthese/v3/ARBITRAGES_V3-1a.md", "synthese/v3/METHODE_PHILOSOPHIES.md",
        "synthese/v3/GRILLE_PHILOSOPHIES.md", "synthese/v3/GRILLE_SITUATIONS.md",
        "synthese/v3/PROMPT_V3-0C.md", "synthese/v3/CLOTURE_V3-0.md",
        "synthese/scenarios-globaux.json", "synthese/modele-macro.json",
        "synthese/registre-dependances.json", "synthese/matrice-dependances.json",
        "synthese/ventilation-programmes.json", "web/src", "schemas",
    }
    for ligne in lire("themes/taxonomy.json")["themes"]:
        for fichier in ("manifest.json", "dossier.md"):
            proteges.add(f"themes/{ligne['id']}/{fichier}")

    pieces = {}
    for chemin in SCELLES:
        document = lire(chemin)
        table = document.get("sha256_lf", document.get("sha256", document))
        for nom, digest in table.items():
            if "sha256" in document or "sha256_lf" in document:
                nom = (Path(chemin).parent / ("gel.json" if nom == "gel" else nom)).as_posix()
            exiger(nom.startswith((".codex/", "AGENTS.md", "scripts/", "synthese/", "themes/", "tests/", "web/"))
                   and ".." not in Path(nom).parts, f"Chemin de scellé inattendu : {nom}")
            exiger(pieces.setdefault(nom, digest) == digest, f"Scellés divergents : {nom}")
    fichiers = empreintes(proteges | pieces.keys())
    for nom, digest in pieces.items():
        exiger(fichiers[nom] == digest, f"Scellé divergent : {nom}")
    return {
        "commit": COMMIT,
        **inventaire(),
        "scelles": index,
        "pieces_distinctes": len(pieces),
        "sha256_lf_sauf_gz": fichiers,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--initialiser", action="store_true", help="Créer une seule fois la référence absente.")
    args = parser.parse_args()
    resultat = controle()
    if args.initialiser:
        exiger(not REFERENCE.exists(), "Référence déjà créée")
        temporaire = REFERENCE.with_suffix(".json.tmp")
        with temporaire.open("x", encoding="utf-8", newline="\n") as flux:
            json.dump(resultat, flux, ensure_ascii=False, indent=2)
            flux.write("\n")
        exiger(json.loads(temporaire.read_bytes()) == resultat, "Écriture incomplète")
        temporaire.rename(REFERENCE)
    exiger(json.loads(REFERENCE.read_bytes()) == resultat, "Référence locale divergente")
    print(f"OK {COMMIT[:7]} | 18 thèmes, 72 variantes, 72 ajustements P1–P4 | "
          f"{len(SCELLES)} scellés, {resultat['pieces_distinctes']} pièces distinctes | "
          f"{len(resultat['sha256_lf_sauf_gz'])} fichiers + {len(SCELLES)} index")


if __name__ == "__main__":
    main()
