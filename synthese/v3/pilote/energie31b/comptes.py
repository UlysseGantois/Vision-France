"""Rejouer les lignes du 01 et les essais isolés. --ecrire actualise les tables."""
import argparse
import json
import sys
from decimal import Decimal as D
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT))
from scripts.porte_juridique import evaluer_porte_juridique

THEME = ROOT / "themes/01-energie-climat"
DOC = Path(__file__).with_suffix(".md")


def lire(path):
    return json.loads(path.read_text(encoding="utf-8"), parse_float=D)


def verifier(condition, message):
    if not condition:
        raise ValueError(message)


def nombre(x):
    return "ND" if x is None else format(D(x).normalize(), "f").replace(".", ",")


def table(entete, lignes):
    return "\n".join("| " + " | ".join(row) + " |" for row in
                     [entete, ["---"] * len(entete), *lignes])


def porte(lignes):
    # Chaque appel porte sur un seul bloc. Les conditions restent cumulatives.
    niveaux = {"L": "loi_ordinaire", "U": "acte_ue_art_288_tfue", "P": "reglementaire"}
    conditions = sorted({c for _, _, requis, _ in lignes for c in requis})
    flux = []
    for ident, nature, requis, montant in lignes:
        flux.append({"id": ident, "conditionnel": bool(requis),
                     "conditions_requises": list(requis),
                     "type_flux": "recette" if nature == "R" else "depense",
                     "montant_mdeur_central": montant})
    etats = evaluer_porte_juridique({
        "niveaux_normatifs_r5": [niveaux[c] for c in conditions] or ["reglementaire"],
        "conditions_juridiques": [{"id": c, "niveau_normatif": niveaux[c]} for c in conditions],
        "flux_juridiques": flux,
    })
    for mode, etat in etats.items():
        actifs = [x for x in flux if mode == "apres_realisation" or not x["conditionnel"]]
        valeurs = [x["montant_mdeur_central"] for x in actifs]
        verifier(etat["indetermine"] == (None in valeurs), mode)
        if None not in valeurs:
            verifier(etat["flux_actifs"] == [x["id"] for x in actifs], mode)
            attendu = sum(x["montant_mdeur_central"] * (1 if x["type_flux"] == "recette" else -1)
                          for x in actifs)
            verifier(etat["solde_net_central"] == attendu, mode)
    return [nombre(etats[k]["solde_net_central"]) for k in
            ("a_droit_constant", "apres_realisation", "refus_repli")]


# Ligne du dossier, nature, conditions, contrôle d'unicité.
LOTS = {
    "A": [(224, "F", "", "Revues seules, inclure A3 et A5"),
          (225, "I", "P", "Un lot public par centre"),
          (226, "T", "LU", "Encours additionnel seul, déduire concours acquis"),
          (227, "F", "", "Inclus dans les expertises"),
          (229, "R", "L", "Gaz, rapprocher C4 au même compteur")],
    "B": [(258, "F", "LU", "Opérations, distinctes des droits"),
          (259, "T", "LU", "Brut moins remboursements, régulariser les avances"),
          (260, "I", "P", "Un seul compteur par site"),
          (261, "F", "P", "Disponibilité nette des contrats existants"),
          (262, "F", "LU", "Inclus dans la gestion"),
          (264, "R", "LU", "Écarter les tonnes déjà couvertes"),
          (265, "R", "LU", "Une déduction par tonne liquidée"),
          (266, "R", "L", "Usages électriques après exclusions")],
    "C": [(298, "T", "P", "Séparer contrats passés et sortie nouvelle"),
          (299, "F", "", "Coordination territoriale, C5 inclus"),
          (300, "F", "PU", "Déduire les MW déjà rémunérés"),
          (301, "I", "P", "Stockages publics hors réseau aidé"),
          (302, "T", "PU", "Retirer la subvention de la base tarifaire"),
          (303, "F", "", "Hors garantie nouvelle"),
          (305, "R", "L", "Même assiette gaz que A4")],
    "D": [(337, "F", "", "Un suivi par convention"),
          (338, "F", "", "Inclus dans la convention"),
          (339, "I", "P", "Une dépense par ouvrage public"),
          (340, "T", "PU", "Déduire les aides aux mêmes factures"),
          (342, "R", "LP", "Eau nette saisonnière après restitution")],
}


def historiques():
    dossier = (THEME / "dossier.md").read_text(encoding="utf-8").splitlines()
    manifeste = lire(THEME / "manifest.json")
    registre = lire(ROOT / "synthese/registre-dependances.json")["dependances"]
    theme = manifeste["theme_id"]
    detail, bilan, liens, juridique = [], [], [], []
    for code, variante in zip(LOTS, manifeste["variantes"], strict=True):
        comptes = {k: [D(0)] * 3 for k in "FITR"}
        blocs = {}
        for n, nature, requis, controle in LOTS[code]:
            cells = dossier[n - 1].replace("**", "").replace("−", "-").split("|")
            libelle = cells[1].strip()
            verifier(code in libelle, f"Contrôler la ligne {n}")
            valeurs = [None if x.strip() == "ND" else D(x.strip().replace(",", "."))
                       for x in cells[2:5]]
            if None not in valeurs:
                verifier(valeurs == [valeurs[1] * k for k in (D(".8"), 1, D("1.2"))], n)
                comptes[nature] = [a + b for a, b in zip(comptes[nature], valeurs)]
            bloc = str(n) if n in (260, 261, 298, 300, 301, 302) else requis
            blocs.setdefault(bloc, []).append((str(n), nature, requis, valeurs[1]))
            detail.append([str(n), libelle, nature, requis or "Acquis", *map(nombre, valeurs), controle])
        budget = variante["impact_budgetaire_annuel_mdeur"]
        for i, borne in enumerate(("min", "central", "max")):
            dep = sum(comptes[k][i] for k in "FIT")
            rec = comptes["R"][i]
            verifier(dep == budget["depenses_" + borne] and rec == budget["recettes_" + borne], code)
            if i == 1:
                verifier(rec - dep == budget["solde_net_central"], code)
            bilan.append([code, borne, *[nombre(comptes[k][i]) for k in "FITR"], nombre(rec - dep)])
        for flux in blocs.values():
            detail_ids = ", ".join(x[0] for x in flux)
            juridique.append([code + " · " + detail_ids, flux[0][2] or "Acquis", *porte(flux)])
        for dep in variante["dependances_entrantes"]:
            ids = [x["id"] for x in registre if x["statut"] == "active"
                   and x["theme_source"] == theme and x["variante"] == variante["id"]
                   and x["theme_cible"] == dep["theme_cible"] and x["condition"] == dep["condition_requise"]]
            verifier(len(ids) == int(dep["criticite"] == "bloquante"), dep)
            liens.append([code, ids[0] if ids else "Manifeste", dep["theme_cible"],
                          dep["criticite"], dep["condition_requise"]])
        for effet in variante["effets_de_bord_sortants"]:
            liens.append([code, "Effet", effet["theme_affecte"], effet["nature"], effet["description"]])
    for x in registre:
        if x["theme_cible"] == theme and x["statut"] == "active":
            liens.append([x["variante"], x["id"], x["theme_source"], "demande à 01", x["condition"]])
    return [
        table(["Ligne", "Calcul", "Poste", "Porte", "80 %", "100 %", "120 %", "Contrôle"], detail),
        table(["Choix", "Déploiement", "F", "I", "T", "R nettes", "Solde partiel"], bilan),
        table(["Lignes", "Porte", "Constant", "Réalisé", "Refus"], juridique),
        table(["Choix demandeur ou émetteur", "Lien", "Thème lié", "Portée", "Condition ou effet"], liens),
    ]


def essais():
    eau, carburant = [], []
    verifier(porte([("titre", "R", "LU", None)]) == ["0", "ND", "0"], "Titre inconnu")
    verifier(porte([("contrat", "T", "", None)]) == ["ND"] * 3, "Engagement antérieur")
    verifier(porte([("enchère", "R", "P", None)]) == ["0", "ND", "0"], "Enchère")
    for enveloppe in (D(".08"), D(".10"), D(".12")):
        remise = porte([("litre", "R", "LU", -enveloppe)])
        forfait = porte([("forfait", "T", "L", enveloppe)])
        verifier(remise == forfait == ["0", nombre(-enveloppe), "0"], "Coût à enveloppe identique")
    for heures in (500, 1000, 1500):
        volume = heures * 1000
        droits = D(".4") * volume
        verifier(droits == 400 * heures, "Droits commerciaux")
        eau.append([str(heures), nombre(droits), nombre(droits * 10 / 10**9),
                    nombre(D(volume) / 10**9), nombre(D(volume * 70) / 10**9)])
    for a, b in [(20, 80), (50, 50), (0, 100), (0, 80)]:
        taux = D(100) / (a + b)
        verifier(taux * a + taux * b == 2 * 50, "Répartition à budget égal")
        carburant.append([f"{a} / {b}", nombre(taux), f"{nombre(taux*a)} / {nombre(taux*b)}",
                          "50 / 50", nombre(100 - (a+b))])
    return [table(["Heures", "MWh virtuels", "Marge brute", "Titre par an", "Titre sur 70 ans"], eau),
            table(["Litres", "€/l recalculé", "Avec remise", "Avec forfait", "Crédit libre à 1 €/l"], carburant)]


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--ecrire", action="store_true")
    args = parser.parse_args()
    contenu = original = DOC.read_text(encoding="utf-8")
    for nom, tableau in zip(("lignes", "bilan", "portes", "liens", "eau", "litres"),
                            historiques() + essais(), strict=True):
        debut, fin = f"<!-- {nom} -->", f"<!-- /{nom} -->"
        prefixe, reste = contenu.split(debut)
        _, suffixe = reste.split(fin)
        contenu = prefixe + debut + "\n" + tableau + "\n" + fin + suffixe
    if args.ecrire:
        sortie = DOC.with_suffix(".md.tmp")
        sortie.write_text(contenu, encoding="utf-8", newline="\n")
        sortie.replace(DOC)
    else:
        verifier(contenu == original, "Écart entre extraction et comptes.md")
    print("01 • Quatre comptes, blocs R5, dépendances et essais isolés vérifiés.")
