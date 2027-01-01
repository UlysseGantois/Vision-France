"""Vérification en lecture seule du relevé des premiers engagements (comptes internes)."""

import csv
import json
from collections import Counter
from decimal import Decimal
from pathlib import Path


ICI = Path(__file__).resolve().parent
RACINE = ICI.parents[2]
POSTES = ("fonctionnement", "investissement", "transferts")
COMPATIBLES = {"D026", "D051", "D080", "D089"}
DECISIONS_PRECISEES = {"D008", "D009", "D025", "D069", "D071", "D072", "D075", "D076", "D098"}


def charger(nom):
    return json.loads((RACINE / "synthese" / nom).read_text(encoding="utf-8-sig"), parse_float=Decimal)


def exiger(condition, message):
    if not condition:
        raise ValueError(message)


def controler_releve(programmes, matrice):
    registre = charger("registre-dependances.json")["dependances"]
    regles = {r["id"]: r for r in matrice["dependances_bloquantes"]}
    with (ICI / "engagements.csv").open(encoding="utf-8-sig", newline="") as fichier:
        lignes = list(csv.DictReader(fichier))
    releve = {l["dependance"]: l for l in lignes}
    exiger(len(lignes) == len(releve) == len(registre) == 113, "Nombre de couples ou doublon")
    exiger(releve.keys() == regles.keys() == {r["id"] for r in registre}, "Périmètre du relevé")
    for code, p in programmes.items():
        choix = {c["theme_id"]: c["variante_id"] for c in p["choix"]}
        conditions = {c["id"]: c for c in p["conditions_suspensives"]}
        lus = set()
        for r in registre:
            i = r["id"]
            if choix[r["theme_source"]] != r["variante"]:
                continue
            cle = f"{code}-{r['theme_source'][:2]}"
            ligne, regle, cible = releve[i], regles[i], choix[r["theme_cible"]]
            exiger((ligne["cle"], ligne["variante"], ligne["theme_cible"], ligne["variante_cible"])
                   == (cle, r["variante"], r["theme_cible"], cible), f"{i} couple retenu")
            exiger(ligne["preuve_attendue"] == regle["avant_execution"], f"{i} pièce")
            exiger(all(ligne[k].strip() for k in (
                "responsable_propose", "avant_premier_acte", "decision_si_echec", "maintien_propose"
            )), f"{i} engagement incomplet")
            if i not in DECISIONS_PRECISEES:
                exiger(ligne["decision_si_echec"] == regle["si_echec"], f"{i} conduite en cas d’échec")
            if cible in regle["compatibles"]:
                exiger(i in COMPATIBLES and ligne["classe"] == "compatible" and i not in conditions, i)
            else:
                exiger(cible in regle["sous_conditions"] and i in conditions, i)
                c = conditions[i]
                exiger(c["criticite"] == ligne["classe"] and c["avant_execution"] == ligne["preuve_attendue"]
                       and c["si_echec"] == regle["si_echec"], f"{i} clause de référence")
                lus.add(i)
        exiger(lus == conditions.keys(), f"{code} conditions sélectionnées")
        critiques = {l["cle"] for l in lignes if l["classe"] == "critique_an1"}
        civiles = {f"{code}-{theme[:2]}" for theme in choix}
        premiers_flux = {r["cle"] for r in p["simulation"]["ressources"]
                         if r["cle"] in civiles - critiques and r["net"][0] != 0}
        exiger(len(premiers_flux) == {"P1": 7, "P2": 4, "P3": 9, "P4": 8}[code],
               f"{code} ressources dès 2028 hors des sept priorités")
    rangs = Counter(l["classe"] for l in lignes)
    exiger(rangs == {"compatible": 4, "critique_an1": 28, "structurelle_an2_3": 49, "accompagnement": 32},
           "Classement des couples")
    exiger(len({l["cle"] for l in lignes if l["classe"] == "critique_an1"}) == 24, "Choix critiques")
    return {l["cle"] for l in lignes}


def montants(texte):
    return [Decimal(x) for x in texte.split()]


def controler_arbitrages(programmes, matrice):
    depenses = charger("modele-macro.json")["simulation"]["depenses_civiles"]

    def ressource(cle, nature):
        serie, = (r["net"] for r in programmes[cle[:2]]["simulation"]["ressources"]
                  if r["cle"] == cle and r["nature"] == nature)
        return serie

    def premier(cle):
        return [depenses[cle][poste][0] for poste in POSTES]

    exiger(premier("P1-12") == montants("1.25 25 0"), "P1-12 tranche")
    exiger("D075 et D076" in programmes["P1"]["calendrier"][0]["mesures"], "P1 premier vote")
    exiger("premiers crédits de robotisation" in programmes["P2"]["calendrier"][1]["mesures"],
           "P2 calendrier annoncé")
    robots = depenses["P2-02"]["transferts"]
    perte = ressource("P2-02", "perte")
    cir = ressource("P2-02", "economie")
    c3s = montants("1.35 2.70 4.05 5.40 5.40")
    exiger(robots == montants("1.70 1.70 1.70 1.70 0") and cir == [Decimal("0.97")] * 5, "P2 robots et CIR")
    exiger(perte == [Decimal("1.20") - Decimal("0.60") - x for x in c3s], "P2 C3S, PEA et cotisations")
    soldes = [r + c - t - f - inv for r, c, t, f, inv in zip(
        perte, cir, robots, depenses["P2-02"]["fonctionnement"], depenses["P2-02"]["investissement"],
        strict=True)]
    exiger(soldes == montants("-1.58 -2.93 -4.28 -5.63 -3.93") and sum(soldes) == Decimal("-18.35"),
           "P2 soldes annuels et cumul en droits")
    exiger("premiers contrats de mobilité" in programmes["P3"]["calendrier"][1]["mesures"],
           "P3 calendrier annoncé")
    mobilite = premier("P3-04")
    exiger(mobilite == montants("0.219 0.024 0.032") and sum(mobilite) == Decimal("0.275"),
           "P3 enveloppe mobilité")
    exiger(sum(montants("0.040 0.081 0.096 0.002")) == mobilite[0], "P3 fonctionnement mobilité")
    r3 = ressource("P3-11", "recette")
    exiger(sum(montants("1.411 0.102 0.120 -0.054 -0.030")) == r3[-1] and r3[0] == Decimal("0.3098"),
           "P3 recettes du 11")
    exiger(premier("P3-11") == montants("0.1096 0.012 0.010"), "P3 première année de soins")
    r4 = ressource("P4-11", "recette")
    exiger(sum(montants("0.728 0.052 0.060 -0.024 0")) == r4[-1] and r4[0] == Decimal("0.1632"),
           "P4 fiscalité du 11")
    cout = sum(depenses["P4-11"][poste][-1] for poste in POSTES)
    evitable = sum(montants("0.080 0.020 0.060"))
    exiger(cout == Decimal("0.610") and r4[-1] - (cout - evitable) == Decimal("0.366"), "P4 clubs")
    goulot, = (g for g in matrice["goulots_ressources"] if g["ressource"] == "Puissance électrique locale disponible en pointe")
    utilisateurs = set(goulot["variantes_concernees"])
    exiger("01-energie-climat" in goulot["themes_en_competition"] and len(utilisateurs) == 5,
           "Pointe électrique")
    nombres = []
    for p in programmes.values():
        choix = {c["theme_id"]: c["variante_id"] for c in p["choix"]}
        exiger(choix["01-energie-climat"] not in utilisateurs, "Variante 01 déjà listée")
        nombres.append(len(set(choix.values()) & utilisateurs))
    exiger(nombres == [2, 0, 1, 2], "Utilisateurs de la pointe par programme")
    return set(depenses)


if __name__ == "__main__":
    programmes = {p["simulation"]["code"]: p for p in charger("scenarios-globaux.json")["programmes"]}
    exiger(list(programmes) == ["P1", "P2", "P3", "P4"], "Ordre des programmes")
    matrice = charger("matrice-dependances.json")
    avec_couple = controler_releve(programmes, matrice)
    choix = controler_arbitrages(programmes, matrice)
    exiger(len(choix) == 72 and choix - avec_couple == {"P2-12", "P4-09", "P4-10"}, "Choix sans couple")
    print("113 couples vérifiés (109 suspensifs, 4 compatibles), 69 choix avec couple, 3 sans couple.")
    print("A3, A4, mobilité, D069, A6 et sélection de la pointe électrique vérifiés sur les comptes directs.")
