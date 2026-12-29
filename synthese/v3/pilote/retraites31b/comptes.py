"""Rejouer les tableaux du 06 depuis la racine du dépôt. --ecrire actualise les tableaux."""
import argparse
import json
import sys
from decimal import Decimal as D
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT))
from scripts.porte_juridique import evaluer_porte_juridique

THEME = ROOT / "themes/06-travail-retraites"
DOC = Path(__file__).with_suffix(".md")


def lire(path):
    return json.loads(path.read_text(encoding="utf-8"), parse_float=D)


def verifier(test, detail):
    if not test:
        raise ValueError(detail)


def triplet(valeurs):
    return " / ".join(format(x.normalize(), "f").replace(".", ",") for x in valeurs)


def table(titre, lignes):
    return "\n".join(["| " + " | ".join(row) + " |" for row in
                      [titre, ["---"] * len(titre), *lignes]])


def porte(lignes, preparation):
    # Exercice de projection local. Les groupes sont indépendamment refusables.
    conditions = sorted({bloc for bloc, _, _ in lignes})
    flux = [{"id": "preparation", "conditionnel": False, "type_flux": "cout_transition",
             "montant_mdeur_central": preparation}]
    for i, (bloc, nature, montant) in enumerate(lignes):
        flux.append({"id": str(i), "conditionnel": True, "conditions_requises": [bloc],
                     "type_flux": "recette" if nature == "R" else "depense",
                     "montant_mdeur_central": montant})
    etats = evaluer_porte_juridique({
        "niveaux_normatifs_r5": ["loi_ordinaire"],
        "conditions_juridiques": [{"id": b, "niveau_normatif": "loi_ordinaire"} for b in conditions],
        "flux_juridiques": flux,
    })
    for mode in ("a_droit_constant", "refus_repli"):
        verifier(etats[mode]["flux_actifs"] == ["preparation"] and
                 etats[mode]["solde_net_central"] == -preparation, mode)
    verifier(len(etats["apres_realisation"]["flux_actifs"]) == len(flux), "réalisation")
    return etats["apres_realisation"]["solde_net_central"]


def historiques():
    dossier = (THEME / "dossier.md").read_text(encoding="utf-8").splitlines()
    manifeste = lire(THEME / "manifest.json")
    registre = lire(ROOT / "synthese/registre-dependances.json")["dependances"]
    # Bloc, nature, ligne de la première cellule de montant (index depuis 0), contrôle.
    lots = [
        (205, 209, "HF HF HI AT DR PR", [
            "Relève nette par garde", "Contrôleurs distincts des relèves", "Projet public livré une fois",
            "Un établissement une fois", "Consolider les distributions", "Paie à quotité constante"]),
        (238, 243, "OT OT ST GF GI CR XR OR", [
            "Avant date de référence", "Seul écart après référence", "Dernier effet résiduel par trimestre",
            "Recours inclus", "Lot de caisse unique", "Paie restante", "Seul excédent après correctif",
            "Perte de référence une fois"]),
        (276, 281, "KT AT AI GF DT DR", [
            "Crédit payable après plafonds", "Facture privée unique", "Actif public distinct",
            "Supervision incluse", "Premier palier ultérieur", "Cotisations privées exclues"]),
        (316, 320, "FF GF GI TT BR BR MR MR PR", [
            "Place additionnelle hors 07", "Conseiller distinct", "Lot livré une fois",
            "Mois net des autres droits", "Tranches restaurées", "Autres tranches",
            "Écart au barème initial", "Autres employeurs", "Paie déjà sollicitée en V1"]),
    ]

    def montants(numero):
        cellules = dossier[numero - 1].strip().strip("|").replace("*", "").split("|")
        return [D(x.strip().replace(",", ".").replace("−", "-")) for x in cellules[-3:]]

    tableaux = []
    for i, (v, (debut, total, codes, controles)) in enumerate(zip(manifeste["variantes"], lots, strict=True), 1):
        budget = v["impact_budgetaire_annuel_mdeur"]
        details, flux = [], []
        numeros = [*range(debut, total), *range(total + 1, total + 1 + codes.count("R"))]
        for n, (bloc, nature), controle in zip(numeros, codes.split(), controles, strict=True):
            nom, formule = dossier[n - 1].strip("|").split("|")[:2]
            valeurs = montants(n)
            flux.append((bloc, nature, valeurs))
            details.append([f"L{n} · {bloc}/{nature}", nom.strip(), formule.strip(),
                            triplet(valeurs), controle, "null"])
        def somme(types):
            return [sum((m[j] for _, t, m in flux if t in types), D(0)) for j in range(3)]

        depenses, recettes = somme("FIT"), somme("R")
        soldes = [r - d for r, d in zip(recettes, depenses)]
        for cle, valeurs in (("depenses", depenses), ("recettes", recettes)):
            verifier(sorted(valeurs) == [budget[cle + "_" + b] for b in ("min", "central", "max")], cle)
        verifier(soldes[1] == budget["solde_net_central"], v["id"])
        total_recettes = 282 if i == 3 else numeros[-1] + 1
        for n, valeurs in zip((total, total_recettes, total_recettes + 1), (depenses, recettes, soldes)):
            verifier(montants(n) == valeurs, (n, montants(n), valeurs))
        premiere_annee = dossier[166 + i].split("|")[2].strip()
        prep = -D(premiere_annee.replace("−", "-").replace(",", "."))
        for j in range(3):
            lignes = [(b, t, m[j]) for b, t, m in flux]
            verifier(porte(lignes, 0) == soldes[j], v["id"])
            verifier(porte(lignes, prep) == soldes[j] - prep, "préparation")
        for bloc in sorted({b for b, _, _ in flux}):
            groupe = [(b, t, m[1]) for b, t, m in flux if b == bloc]
            autres = [(b, t, m[1]) for b, t, m in flux if b != bloc]
            verifier(porte(groupe, 0) + porte(autres, 0) == soldes[1], bloc)
        for nature in ("F", "I", "T", "FIT", "R"):
            details.append([nature, "Total", "", triplet(somme(nature)), "", "null"])
        details.append(["R − FIT", "Solde direct", "", triplet(soldes), "", "null"])
        tableaux += [f"### V{i} · {v['nom']}", table(
            ["Bloc/type", "Poste", "Base et formule", "Déf. / central / fav.", "Contrôle", "R1"], details),
            f"Préparation 2027, charge conservée si engagée, {triplet([prep])} Md€. "
            f"Financement résiduel signé (positif si besoin) {triplet([-s for s in soldes])}."]
        liens = []
        for besoin in v["dependances_entrantes"]:
            ids = [r["id"] for r in registre if r["variante"] == v["id"] and
                   r["theme_cible"] == besoin["theme_cible"] and r["condition"] == besoin["condition_requise"]
                   and r["statut"] == "active"]
            verifier(len(ids) == int(besoin["criticite"] == "bloquante"), besoin)
            liens.append([besoin["theme_cible"][:2] + " → 06", ", ".join(ids) or besoin["criticite"],
                          besoin["condition_requise"]])
        for effet in v["effets_de_bord_sortants"]:
            liens.append(["06 → " + effet["theme_affecte"][:2], effet["nature"], effet["description"]])
        tableaux.append(table(["Flux de capacité", "Registre ou effet", "Condition ou conséquence"], liens))
    inverses = [[r["id"], r["variante"], r["condition"]] for r in registre
                if r["theme_cible"] == manifeste["theme_id"] and r["statut"] == "active"]
    tableaux += ["### Autres variantes qui sollicitent le 06",
                 table(["Lien", "Demandeur", "Capacité à réserver"], inverses)]
    return "\n\n".join(tableaux)


def extension(cout, recette, charges, accord):
    if not accord:
        return "suspendue"
    if charges is None:
        return "suspendue" if cout > recette else "à instruire"
    return "ouverte" if cout + charges <= recette else "suspendue"


def essais():
    sorties = []
    for ecart, paie, mois in zip((50, 100, 150), (720, 760, 780), (3, 6, 12)):
        transfert = D(100000 * 12 * ecart) / 10**9
        recette = D(paie) / 1000
        depart = D(1000 * mois * 1600) / 10**9
        perte = D(1000 * mois * 300) / 10**9
        for cout in (transfert, transfert * 10):
            verifier(extension(cout, recette, None, False) == "suspendue", "refus de recette")
            verifier(extension(cout, recette, None, True) ==
                     ("à instruire" if cout <= recette else "suspendue"), "charges manquantes")
            if extension(cout, recette, 0, True) == "ouverte":
                verifier(extension(cout, recette, recette - cout + D("0.001"), True) == "suspendue",
                         "dépassement du plafond")
                verifier(porte([("garantie", "T", cout), ("garantie", "R", recette)], 0) == recette - cout,
                         "priorité")
        verifier(porte([("départ", "T", depart), ("départ", "R", -perte)], 0) == -depart - perte, "départ")
        sorties.append((transfert, recette, recette - transfert, transfert * 10, recette - transfert * 10,
                        depart, -perte, -depart - perte))
    return table(["Flux isolé", "Bas / milieu / haut", "R1"],
                 [[nom, triplet(colonne), "null"] for nom, colonne in zip(
                     ["T différentiel", "R dédiée potentielle", "Marge avant F et I",
                      "T si volume × 10", "Marge avant F et I si volume × 10",
                      "T départ", "R perdue si emploi de référence à 50 %", "Solde départ avant F et I"],
                     zip(*sorties), strict=True)])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ecrire", action="store_true")
    args = parser.parse_args()
    source = DOC.read_text(encoding="utf-8")
    resultat = source
    for identifiant, contenu in (("comptes", historiques()), ("essais", essais())):
        debut, fin = f"<!-- {identifiant} -->", f"<!-- fin {identifiant} -->"
        avant, suite = resultat.split(debut)
        _, apres = suite.split(fin)
        resultat = avant + debut + "\n\n" + contenu + "\n\n" + fin + apres
    if args.ecrire and resultat != source:
        temp = DOC.with_suffix(".md.tmp")
        temp.write_text(resultat, encoding="utf-8", newline="\n")
        temp.replace(DOC)
    else:
        verifier(resultat == source, "Tableaux périmés, rejouer avec --ecrire")
    print("06 · 4 comptes, 29 lignes, 3 états R5 et essais isolés vérifiés.")
