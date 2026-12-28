"""Fictions autonomes, sans lecture de lots ni de réponses."""
from copy import deepcopy

import pytest

from scripts.v30_trace04 import verifier_trace


def chemin(voies=None, **effets):
    return dict(voies=voies or {}, autorite="inconnu", ordre="inconnu", delai="inconnu",
                refus="inconnu", effets=effets)


def fiction():
    source = dict(id="M", source="S", intitule="Acheter les lampes de la ville.",
                  precision="La taxe reste due même sans achat. Par loi ordinaire ou décret du maire en juin.")
    variantes = [dict(id="V", vision_directrice="Éclairer les rues.",
                      mecanismes_concrets=[dict(nom="Commande", description="La ville achète ses lampes.")]),
                 dict(id="W", vision_directrice="La ville loue ses lampes.")]
    paquet = dict(version="V3-0.4", theme_id="t", themes=[dict(id="t"), dict(id="u")],
                  variantes=variantes, fiches=[dict(id="P", mesures=[source])])
    preuve = dict(numero=1, ancrage="Acheter les lampes", retrait={"ensemble": "Achat municipal"},
                  chemins=[chemin()], domaine="Éclairage urbain",
                  appuis={"V": dict(citation="achète ses lampes", sacrifice="La ville paie les lampes.")})
    mesure = dict(id="M", instrument="investissement_public", finalite="Éclairer les rues",
                  cible_ou_assiette="Lampes", regle_decision="Achat", echelle="Locale",
                  contraintes_juridiques_r5=["inconnu"], motif="[R5 inconnu] 1. Achat, quatre quarts V.",
                  etiquette="couvert", decisions=[{"V": 4}], parts={"V": 4}, preuves=[preuve])
    notes = {"P": dict(r1="indetermine", motif_r1="Flux inconnu", niveau2=False,
                       motif_n2="Achat déjà représenté", mesures=[mesure])}
    return paquet, notes, mesure, preuve


def ajouter(mesure, destination, ancrage="La taxe reste due"):
    numero = len(mesure["decisions"]) + 1
    autres = {str(i): "inconnu" for i in range(1, numero)}
    for preuve in mesure["preuves"]:
        preuve["retrait"][str(numero)] = "L'achat subsiste."
        for branche in preuve["chemins"]:
            branche["effets"][str(numero)] = "inconnu"
    mesure["decisions"].append({destination: 4})
    mesure["preuves"].append(dict(numero=numero, ancrage=ancrage, domaine="inconnu", appuis={},
                                  retrait=dict(autres, ensemble="Recette sans commande"),
                                  chemins=[chemin(**autres)]))


def test_copie_journal_et_edition():
    paquet, notes, m, _ = fiction()
    initial = deepcopy((paquet, notes))
    copie, journal = verifier_trace(paquet, notes)
    assert (paquet, notes) == initial
    assert not ({"decisions", "preuves"} & copie["P"]["mesures"][0].keys())
    assert journal["M"]["preuves"] == m["preuves"]
    assert not journal["M"]["revue_requise"]
    paquet["version"] = "V3-0.3"
    with pytest.raises(ValueError, match="Édition"):
        verifier_trace(paquet, notes)


@pytest.mark.parametrize("changement", [
    dict(numero=True), dict(numero=2), dict(ancrage="lampes de la ville.\nLa taxe"),
    dict(ancrage="autre texte"), dict(retrait={}), dict(retrait={"ensemble": ""}),
    dict(chemins=[]), dict(chemins=[chemin(), chemin()]), dict(domaine="inconnu"),
    dict(appuis={}), dict(appuis={"W": dict(citation="loue", sacrifice="Location")}),
    dict(appuis={"V": dict(citation="loue ses lampes", sacrifice="Location")}),
    dict(appuis={"V": dict(citation="Commande", sacrifice="inconnu")}), dict(plus=True),
])
def test_rattachement(changement):
    paquet, notes, _, preuve = fiction()
    preuve.update(changement)
    with pytest.raises(ValueError):
        verifier_trace(paquet, notes)


@pytest.mark.parametrize("changement", [
    dict(autorite="Le conseil"), dict(ordre="après accord"), dict(delai="demain"),
    dict(refus=" "), dict(effets={"1": "inconnu"}), dict(voies={"loi_ordinaire": "par la loi"}),
    dict(voies={"loi_locale": "juin"}), dict(voies={"inconnu": "juin"}),
])
def test_inconnues_et_citations_par_voie(changement):
    paquet, notes, m, preuve = fiction()
    preuve["chemins"][0].update(changement)
    if "voies" in changement:
        m.update(motif="[R5 acte] Achat.", contraintes_juridiques_r5=["loi_ordinaire"])
    with pytest.raises(ValueError):
        verifier_trace(paquet, notes)


def test_alternatives_cumul_et_intersection():
    paquet, notes, m, preuve = fiction()
    loi = {"loi_ordinaire": "loi ordinaire"}
    decret = {"reglementaire": "décret"}
    branche = chemin(loi | decret)
    branche.update(autorite="maire", delai="en juin", ordre="inconnu")
    preuve["chemins"] = [branche]
    m.update(motif="[R5 cumul] Deux niveaux.", contraintes_juridiques_r5=list(loi | decret))
    verifier_trace(paquet, notes)
    preuve["chemins"].append(chemin(loi))
    m["motif"] = "[R5 alternatives] Deux chemins."
    with pytest.raises(ValueError, match="communs"):
        verifier_trace(paquet, notes)
    m["contraintes_juridiques_r5"] = list(loi)
    verifier_trace(paquet, notes)
    preuve["chemins"][0]["voies"] = decret
    m["contraintes_juridiques_r5"] = ["inconnu"]
    verifier_trace(paquet, notes)
    preuve["chemins"][1] = chemin(decret)
    with pytest.raises(ValueError, match="double"):
        verifier_trace(paquet, notes)


def test_retraits_reciproques_refus_croises_et_revue():
    paquet, notes, m, achat = fiction()
    ajouter(m, "HS_etabli")
    m.update(parts={"V": 2, "HS_etabli": 2})
    recette = m["preuves"][1]
    recette["retrait"]["1"] = "La taxe reste due."
    assert verifier_trace(paquet, notes)[1]["M"]["revue_requise"]
    achat["chemins"][0]["voies"] = {"loi_ordinaire": "loi ordinaire"}
    with pytest.raises(ValueError, match="communs"):
        verifier_trace(paquet, notes)
    m["motif"] = "[R5 mixte] Achat par loi, recette sans voie établie."
    assert verifier_trace(paquet, notes)[1]["M"]["revue_requise"]
    for objet, cle in [(achat["retrait"], "2"), (recette["retrait"], "1"),
                       (recette["retrait"], "ensemble"), (achat["chemins"][0]["effets"], "2"),
                       (recette["chemins"][0]["effets"], "1")]:
        texte = objet.pop(cle)
        with pytest.raises(ValueError):
            verifier_trace(paquet, notes)
        objet[cle] = texte
    recette["chemins"][0]["voies"] = {"loi_ordinaire": "loi ordinaire", "reglementaire": "décret"}
    with pytest.raises(ValueError, match="communs"):
        verifier_trace(paquet, notes)
    m["contraintes_juridiques_r5"] = ["loi_ordinaire"]
    verifier_trace(paquet, notes)


def test_f2_comprime_et_appuis_avant_arrondi():
    paquet, notes, m, _ = fiction()
    ajouter(m, "F2")
    m.update(parts={"V": 4}, champ_manquant="Moyen", citation="La taxe reste due",
             motif="[R5 inconnu] Compression du moyen.")
    m["decisions"][1] = {"V": 3, "F2": 1}
    with pytest.raises(ValueError, match="Appuis"):
        verifier_trace(paquet, notes)
    m["preuves"][1].update(domaine="Éclairage urbain", appuis=deepcopy(m["preuves"][0]["appuis"]))
    copie, journal = verifier_trace(paquet, notes)
    assert journal["M"]["destinations_invisibles"] == ["F2"]
    assert journal["M"]["citation"] == "La taxe reste due"
    assert "citation" not in copie["P"]["mesures"][0]
    m["motif"] = "[R5 inconnu] Moyen indéterminé."
    with pytest.raises(ValueError, match="compression"):
        verifier_trace(paquet, notes)


def test_proprietaire_f1_et_exclusion_f3():
    paquet, notes, m, _ = fiction()
    m.update(parts={"F1": 4}, decisions=[{"F1": 4}], etiquette="F1", theme_cible="u")
    m["preuves"][0]["appuis"] = {}
    assert verifier_trace(paquet, notes)[1]["M"]["proprietaire_comptable"] == "u"
    m["theme_cible"] = "t"
    with pytest.raises(ValueError, match="propriétaire"):
        verifier_trace(paquet, notes)
    m.pop("theme_cible")
    m.update(parts={}, decisions=[], etiquette="F3-L", identite_ou_contrainte="Total fermé",
             preuve="6 > 5", motif="[R5 mixte] Deux procédures.")
    with pytest.raises(ValueError, match="F3"):
        verifier_trace(paquet, notes)
    m.pop("preuves")
    assert verifier_trace(paquet, notes)[1]["M"]["revue_requise"]
    notes["P"]["mesures"] = [dict(id="M", incident="F3_mixte", motif="Clause limitée")]
    with pytest.raises(ValueError, match="F3 mixte"):
        verifier_trace(paquet, notes)


def test_revue_f2_multiple_meme_si_la_voie_est_unique():
    paquet, notes, m, preuve = fiction()
    ajouter(m, "F2")
    m.update(parts={"F2": 4}, decisions=[{"F2": 4}, {"F2": 4}], etiquette="F2",
             champ_manquant="Modalités", citation="Acheter les lampes",
             motif="[R5 acte] Deux modalités à préciser.", contraintes_juridiques_r5=["loi_ordinaire"])
    preuve["appuis"] = {}
    for p in m["preuves"]:
        p["chemins"][0]["voies"] = {"loi_ordinaire": "loi ordinaire"}
    assert verifier_trace(paquet, notes)[1]["M"]["revue_requise"]


def test_f1_invisible_reste_rattache():
    paquet, notes, m, _ = fiction()
    m["preuves"][0]["chemins"][0]["voies"] = {"loi_ordinaire": "loi ordinaire"}
    for _ in range(7):
        ajouter(m, "HS_etabli")
    ajouter(m, "F1")
    m.update(theme_cible="u", motif="[R5 mixte] Compression des décisions.",
             parts={"HS_etabli": 3, "V": 1}, etiquette="HS_etabli")
    copie, journal = verifier_trace(paquet, notes)
    assert "theme_cible" not in copie["P"]["mesures"][0]
    assert journal["M"]["proprietaire_comptable"] == "u"
    assert len(journal["M"]["preuves"]) == 9
    m["preuves"].pop()
    with pytest.raises(ValueError, match="par décision"):
        verifier_trace(paquet, notes)


def test_condition_non_classable_isolee_puis_avec_loi():
    paquet, notes, m, preuve = fiction()
    branche = preuve["chemins"][0]
    branche["condition_residuelle"] = "La taxe reste due"
    trace = verifier_trace(paquet, notes)[1]["M"]
    assert trace["condition_residuelle"] and trace["revue_requise"]
    branche["voies"] = {"loi_ordinaire": "loi ordinaire"}
    m.update(motif="[R5 acte] Loi et condition à examiner.", contraintes_juridiques_r5=["loi_ordinaire"])
    assert verifier_trace(paquet, notes)[1]["M"]["revue_requise"]
    branche["condition_residuelle"] = "Autorisation inventée"
    with pytest.raises(ValueError, match="citation"):
        verifier_trace(paquet, notes)


def test_multiplicite_des_options_et_permutation():
    paquet, notes, m, preuve = fiction()
    ajouter(m, "HS_etabli")
    m.update(parts={"V": 2, "HS_etabli": 2}, motif="[R5 mixte] Deux familles distinctes.")
    loi = {"loi_ordinaire": "loi ordinaire"}
    decret = {"reglementaire": "décret"}
    for i, actes in enumerate(((loi, loi, decret), (loi, decret, decret))):
        branches = []
        for acte, extrait in zip(actes, ("lampes", "taxe", "juin"), strict=True):
            branche = chemin(acte, **{str(2-i): "inconnu"})
            branches.append(dict(branche, condition_residuelle=extrait))
        m["preuves"][i]["chemins"] = branches
    assert verifier_trace(paquet, notes)[1]["M"]["voie_r5"] == "mixte"
    m["preuves"][1]["chemins"][1]["voies"] = loi
    m["preuves"][1]["chemins"].reverse()
    with pytest.raises(ValueError, match="Marqueur"):
        verifier_trace(paquet, notes)
    m["motif"] = "[R5 alternatives] Options communes."
    assert verifier_trace(paquet, notes)[1]["M"]["revue_requise"]


def test_condition_documentee_sans_niveau_dans_une_alternative():
    paquet, notes, m, preuve = fiction()
    preuve["chemins"].append(chemin({"reglementaire": "décret"}))
    m["motif"] = "[R5 alternatives] Deux autorisations possibles."
    with pytest.raises(ValueError, match="Chemin inconnu"):
        verifier_trace(paquet, notes)
    preuve["chemins"][0]["condition_residuelle"] = "La taxe reste due"
    trace = verifier_trace(paquet, notes)[1]["M"]
    assert trace["revue_requise"] and trace["condition_residuelle"]


def test_revue_de_branche_explicite():
    paquet, notes, m, _ = fiction()
    m["motif"] += " Revue de branche."
    assert verifier_trace(paquet, notes)[1]["M"]["revue_requise"]


@pytest.mark.parametrize("champ", ["domaine", "sacrifice"])
def test_inconnu_ponctue_ne_justifie_pas_un_appui(champ):
    paquet, notes, _, preuve = fiction()
    if champ == "domaine":
        preuve[champ] = "Inconnu."
    else:
        preuve["appuis"]["V"][champ] = "« inconnu »"
    with pytest.raises(ValueError, match="inconnu"):
        verifier_trace(paquet, notes)


def test_residu_duplique_par_espace():
    paquet, notes, m, preuve = fiction()
    m["motif"] = "[R5 alternatives] Deux autorisations."
    preuve["chemins"] = [dict(chemin(), condition_residuelle=c) for c in ("maire", " maire")]
    with pytest.raises(ValueError, match="double"):
        verifier_trace(paquet, notes)


def test_exclusion_avec_faux_cumul():
    paquet, notes, m, _ = fiction()
    m.pop("preuves")
    m.update(parts={}, decisions=[], etiquette="F3-L", identite_ou_contrainte="Total fermé",
             preuve="6 > 5", motif="[R5 cumul] Deux procédures.", contraintes_juridiques_r5=["loi_ordinaire"])
    with pytest.raises(ValueError, match="cumul"):
        verifier_trace(paquet, notes)
