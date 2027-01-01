"""Relecture locale B1 v2, une carte et une décision explicite à la fois."""
import argparse
from copy import deepcopy
from datetime import date
import json
from pathlib import Path
from tempfile import TemporaryDirectory

from jsonschema import ValidationError

if __package__:
    from . import verifier as b
else:
    import verifier as b


def controler(jeu):
    b.valider(*jeu)
    d = jeu[-1]
    visions = b.verifier_visions(d)
    pages = b.rendre(d)
    b.verifier_liens(pages)
    return pages, visions


def verifier_version(dossier, lu, pages):
    b.exiger(b.lot.lire(dossier / "exemples.json") == lu and
             all((dossier / nom).read_text("utf8") == texte for nom, texte in pages.items()),
             "Version modifiée ou page périmée. Contrôler les fichiers puis relire la carte.")


def enregistrer(dossier, jeu, pages, cible, avis):
    ouverts, schema, lu = jeu
    b.exiger(avis["empreinte"] == b.empreintes(lu)[cible], "Avis périmé, relire la carte.")
    nouveau = deepcopy(lu)
    nouveau["avis"].setdefault(cible, []).append(avis)
    sorties, _ = controler((ouverts, schema, nouveau))
    # Même volume. La source est remplacée en dernier, après les deux vues.
    verrou = dossier / ".saisie-b1.tmp"
    with TemporaryDirectory(dir=dossier) as travail:
        tmp = Path(travail)
        fichiers = {**sorties, "exemples.json": json.dumps(nouveau, ensure_ascii=False, indent=2) + "\n"}
        for nom, texte in fichiers.items():
            (tmp / nom).write_text(texte, encoding="utf8", newline="\n")
        verifier_version(tmp, nouveau, sorties)
        verrou.touch(exist_ok=False)
        try:
            verifier_version(dossier, lu, pages)
            remplaces = []
            try:
                for nom in fichiers:
                    (tmp / (nom + ".avant")).write_bytes((dossier / nom).read_bytes())
                    (tmp / nom).replace(dossier / nom)
                    remplaces.append(nom)
                verifier_version(dossier, nouveau, sorties)
            except (OSError, ValueError, KeyboardInterrupt):
                for nom in reversed(remplaces):
                    (tmp / (nom + ".avant")).replace(dossier / nom)
                raise
        finally:
            verrou.unlink()
    return nouveau, sorties


def objets(d, codes):
    lectures = [l for cle, _, l in b.lignes(d) if cle.rsplit("-", 1)[0] in codes]
    cibles = dict.fromkeys("A-" + k for l in lectures for k in b.sources(l))
    for l in lectures:
        cibles["I-" + l["id"]] = None
        for v, lien in l["liens"].items():
            cibles[f'L-{l["id"]}-{v}'] = (v, lien["type"])
    return cibles


def dependants(d, etat, cible):
    for cle, _, lecture in b.lignes(d):
        if cible in ["A-" + k for k in b.sources(lecture)] and etat["I-" + cle] == "conserver":
            yield "I-" + cle
        if cible == "I-" + cle:
            for v in lecture["liens"]:
                if etat[f"L-{cle}-{v}"] == "conserver":
                    yield f"L-{cle}-{v}"


def choisir(invite, choix):
    for i, libelle in enumerate(choix, 1):
        print(f"{i}. {libelle}")
    while True:
        s = input(invite + " (numéro, Entrée pour arrêter) > ").strip()
        if not s:
            return None
        if s in map(str, range(1, len(choix) + 1)):
            return int(s) - 1


def texte(invite):
    while not (s := input(invite + " > ").strip()):
        print("Réponse nécessaire. Ctrl+C pour quitter.")
    return s


def seance(dossier, jeu, codes):
    ouverts, schema, d = jeu
    pages, visions = controler(jeu)
    verifier_version(dossier, d, pages)
    cibles = objets(d, codes)
    carte = pages["relecture.md"].split(b.ancre("carte-" + codes[0]))[1].split("</details>")[0]
    avant, apres = carte.split("<details>")
    print(avant)
    note = input("Première lecture ou référence des notes (facultatif, Entrée pour déplier) > ").strip()
    print(apres.split("</summary>")[1])
    par = texte("Votre nom")
    while True:
        etat = b.etats(d)
        index = choisir("Objet de l’avis", [f"{c} · {etat[c]}" for c in cibles])
        if index is None:
            return
        cible = list(cibles)[index]
        preuve = b.empreintes(d)[cible]
        options = list(schema["$defs"]["avis" + cible[0]]["properties"]["decision"]["enum"])
        if cible.startswith("A-") and b.piece(d, cible[2:])["lecture"] not in {"texte intégral", "copie de la question"}:
            print("Pièce incomplète. Confirmation impossible avec cette version.")
            options.remove("confirmée")
        if cible.startswith("I-"):
            lecture = next(l for cle, _, l in b.lignes(d) if "I-" + cle == cible)
            if not all(etat["A-" + k] == "confirmée" for k in b.sources(lecture)):
                print("Conservation indisponible tant qu’un passage reste à confirmer.")
                options.remove("conserver")
        if cibles[cible]:
            vision, nature = cibles[cible]
            print("Vision interne, sans attribution à l’acteur ·", b.TITRES[vision][0], visions[vision])
            if etat["I-" + cible[2:].removesuffix("-" + vision)] != "conserver":
                print("Conservation indisponible tant que la lecture reste à valider.")
                options.remove("conserver")
            if nature != "divergence_contre_exemple":
                options.remove("accord de principe")
        choix = choisir(cible, options)
        if choix is None:
            return
        decision = options[choix]
        if decision not in {"confirmée", "conserver"}:
            actifs = list(dependants(d, etat, cible))
            if actifs:
                print("Réviser d’abord les avis dépendants ·", ", ".join(actifs))
                continue
        if decision == "confirmée" and b.piece(d, cible[2:])["lecture"] == "copie de la question":
            if input("Copie de la question effectivement vérifiée ? Taper oui > ").strip() != "oui":
                print("Confirmation annulée. Vous pouvez choisir en attente.")
                continue
        motif = texte("Motif et, si utile, temps actif, reprises ou problème d’accès")
        avis = dict(par=par, date=date.today().isoformat(), origine=f"B1 v2 · carte {codes[0]}" +
                    (f" · {note}" if note else ""), decision=decision, motif=motif, empreinte=preuve)
        if decision == "accord de principe":
            avis["condition"] = texte("Condition de maintien du contre-exemple")
        print(f"\nAperçu · {cible} · {etat[cible]} → {decision}\n{par} · {avis['date']} · {avis['origine']}\n{motif}")
        if "condition" in avis:
            print("Condition ·", avis["condition"])
        if input("Version ci-dessus examinée ? Taper oui pour enregistrer ce seul avis > ").strip() != "oui":
            print("Avis annulé.")
            continue
        d, pages = enregistrer(dossier, (ouverts, schema, d), pages, cible, avis)
        print("Avis enregistré. Les deux parcours ont été contrôlés.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    cartes = {codes[0]: codes for _, codes in b.CARTES}
    parser.add_argument("carte", choices=cartes, help="Premier code de la carte, par exemple 06-09")
    args = parser.parse_args()
    try:
        seance(b.ICI, b.charger(), cartes[args.carte])
    except (EOFError, KeyboardInterrupt):
        print("\nFin de la saisie. Les avis déjà enregistrés sont conservés.")
    except (OSError, ValueError, ValidationError) as erreur:
        parser.exit(1, f"Saisie interrompue · {str(erreur).splitlines()[0]}\n")
