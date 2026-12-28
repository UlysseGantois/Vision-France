"""V3-0.5. Exercices fictifs, sans accès aux fiches ou aux lectures réelles."""
from copy import deepcopy
import json
from pathlib import Path

import pytest

from scripts.v30_format05 import individuel, verifier_trace
from scripts.v30_quarts03 import calculer

GUIDE = Path(__file__).resolve().parents[1] / "politique/v3/preparation05/aveugle/guide.md"


def fiction():
    texte = GUIDE.read_text(encoding="utf-8")
    notes = json.loads(texte.split("```json\n")[1].split("\n```")[0])
    m = notes["Z"]["mesures"][0]
    source = dict(id="M", source="S", intitule="La ville achète les lampes et paie les surcoûts",
                  precision="La taxe reste due même sans achat. Par loi ordinaire ou décret du maire en juin.")
    variantes = [dict(id="V", vision_directrice="achat municipal de lampes, surcoûts à la charge de la ville"),
                 dict(id="W", vision_directrice="La ville loue ses lampes.")]
    paquet = dict(version="V3-0.5", theme_id="t", themes=[dict(id=k) for k in ("t", "u", "v")],
                  variantes=variantes, fiches=[dict(id="Z", mesures=[source])])
    return paquet, notes, m, m["decisions"][0]


def coder(d, destination):
    d["destination"] = destination
    if "V" not in destination:
        d["appuis"] = {}
    if "F1" in destination:
        d["theme_cible"] = "u"
    if "F2" in destination:
        d["lacune"] = dict(champ="Bénéficiaire", citation="La taxe reste due",
                            hypotheses=[dict(si="Aide à la ville", vers="V"),
                                        dict(si="Aide au bailleur", vers="HS_etabli")])


def ajouter(m, destination):
    lignes = m["decisions"]
    numero = len(lignes) + 1
    d = deepcopy(lignes[0])
    d.update(numero=numero, ancrage="La taxe reste due", retrait={})
    for autre in lignes:
        autre["retrait"][str(numero)] = dict(prescrit="L'achat subsiste.", execution="inconnu")
        for branche in autre["chemins"]:
            branche["effets"][str(numero)] = "inconnu"
    for cle in ["ensemble", *(str(i) for i in range(1, numero))]:
        d["retrait"][cle] = dict(prescrit="La taxe reste due même sans achat.", execution="inconnu")
    for branche in d["chemins"]:
        branche["effets"] = {str(i): "inconnu" for i in range(1, numero)}
    coder(d, destination)
    lignes.append(d)
    return d


def brut(notes):
    return json.dumps(notes, ensure_ascii=False, separators=(",", ":")).encode()


def test_guide_et_gros_lot_sans_mutation():
    paquet, notes, m, _ = fiction()
    initial = deepcopy((paquet, notes))
    copie, journal = verifier_trace(paquet, notes)
    assert initial == (paquet, notes)
    assert copie["Z"]["mesures"][0]["parts"] == {"V": 4}
    assert not journal["M"]["revue_requise"]
    assert journal["M"]["preuves"] == m["decisions"]
    modele, note = paquet["fiches"].pop(), notes.pop("Z")
    for i, quantite in enumerate([4, 4, 4, 3, 3, 3, 3, 3]):
        fiche, reponse = deepcopy(modele), deepcopy(note)
        fiche["id"] = f"P{i}"
        fiche["mesures"] = [dict(modele["mesures"][0], id=f"M{i}-{j}") for j in range(quantite)]
        reponse["mesures"] = [dict(deepcopy(m), id=s["id"]) for s in fiche["mesures"]]
        paquet["fiches"].append(fiche)
        notes[fiche["id"]] = reponse
    sortie = brut(notes)
    controle = individuel(paquet, sortie)
    assert not controle["erreurs"] and len(controle["journal"]) == 27 and len(notes) == 8
    assert verifier_trace(paquet, notes)[1] == controle["journal"]
    for tronque in (sortie[:-1], brut(dict(list(notes.items())[:-1])), b"```json\n" + sortie + b"\n```",
                    sortie.replace(b'"numero":1', b'"numero":1,"numero":1', 1), b""):
        assert individuel(paquet, tronque)["erreurs"].keys() == {"lot"}
    notes["P0"]["mesures"].reverse()
    assert individuel(paquet, brut(notes))["erreurs"].keys() == {"lot"}


@pytest.mark.parametrize("motif", ["pas de conflit F1", "sans conflit F1"])
def test_deux_negations_f1_et_marqueur_r5_repete(motif):
    p, n, m, d = fiction()
    coder(d, {"F1": 4})
    m["motif"] = f"{motif}. [R5 inconnu] Procédure [R5 inconnu]."
    assert verifier_trace(p, n)[1]["M"]["proprietaire_comptable"] == "u"
    m["conflit_f1"] = True
    with pytest.raises(ValueError, match="F1"):
        verifier_trace(p, n)
    m["conflit_f1"] = False
    autre = ajouter(m, {"F1": 4})
    autre["theme_cible"] = "v"
    with pytest.raises(ValueError, match="F1"):
        verifier_trace(p, n)
    for cible in ("t", None, "intrus"):
        d["theme_cible"] = cible
        with pytest.raises(ValueError):
            verifier_trace(p, n)
    del d["theme_cible"]
    with pytest.raises(ValueError):
        verifier_trace(p, n)


def test_quatre_decisions_une_seule_liste_et_aucune_reparation():
    p, n, m, d = fiction()
    for _ in range(3):
        ajouter(m, {"HS_etabli": 4})
    assert len(verifier_trace(p, n)[1]["M"]["decisions"]) == 4
    for champ, valeur in (("parts", {"V": 1, "HS_etabli": 3}), ("preuves", m["decisions"][:3])):
        m[champ] = valeur
        with pytest.raises(ValueError):
            verifier_trace(p, n)
        del m[champ]
    m["decisions"].pop()
    origine = deepcopy(n)
    with pytest.raises(ValueError):
        verifier_trace(p, n)
    assert n == origine


@pytest.mark.parametrize("champ", ["ancrage", "destination", "chemins", "appuis", "retrait", "domaine"])
def test_preuve_unitaire_et_numero_strict(champ):
    p, n, m, d = fiction()
    d.pop(champ)
    with pytest.raises(ValueError):
        verifier_trace(p, n)


def test_retrait_reciproque_groupage_et_refus_distinct():
    p, n, m, achat = fiction()
    taxe = ajouter(m, {"HS_etabli": 4})
    trace = verifier_trace(p, n)[1]["M"]
    assert trace["motifs_revue"] == ["inconnu_multiple"]
    for objet, cle in ((achat["retrait"], "2"), (taxe["retrait"], "1"),
                       (achat["retrait"], "ensemble"), (taxe["retrait"]["1"], "execution"),
                       (taxe["chemins"][0], "refus"), (achat["chemins"][0]["effets"], "2"),
                       (taxe["chemins"][0]["effets"], "1")):
        valeur = objet.pop(cle)
        with pytest.raises(ValueError):
            verifier_trace(p, n)
        objet[cle] = valeur
    taxe["retrait"]["1"]["prescrit"] = "inconnu"
    with pytest.raises(ValueError, match="autonome"):
        verifier_trace(p, n)


def test_r5_cumul_alternatives_residu_et_conditions_communes():
    p, n, m, d = fiction()
    chemin = d["chemins"][0]
    loi = {"loi_ordinaire": "loi ordinaire"}
    decret = {"reglementaire": "décret"}
    chemin.update(voies=loi | decret, autorite="maire", delai="en juin",
                  refus="Refus de l'un des actes, achat suspendu.")
    with pytest.raises(ValueError, match="R5"):
        verifier_trace(p, n)
    m["voie_r5"] = "cumul"
    assert verifier_trace(p, n)[1]["M"]["motifs_revue"] == ["cumul"]
    d["chemins"].append(dict(chemin, voies=loi, condition_residuelle="La taxe reste due"))
    m["voie_r5"] = "alternatives"
    copie, journal = verifier_trace(p, n)
    assert copie["Z"]["mesures"][0]["contraintes_juridiques_r5"] == ["loi_ordinaire"]
    assert set(journal["M"]["motifs_revue"]) == {"condition_residuelle", "alternatives"}
    autre = ajouter(m, {"HS_etabli": 4})
    autre["chemins"] = [dict(autre["chemins"][0], voies=decret)]
    m["voie_r5"] = "mixte"
    assert verifier_trace(p, n)[0]["Z"]["mesures"][0]["contraintes_juridiques_r5"] == ["inconnu"]
    chemin["ordre"] = "avant le vote"
    with pytest.raises(ValueError, match="citation"):
        verifier_trace(p, n)


def test_f2_chaque_lacune_change_la_destination_avant_arrondi():
    p, n, m, d = fiction()
    aide = ajouter(m, {"V": 3, "F2": 1})
    copie, journal = verifier_trace(p, n)
    assert journal["M"]["destinations_invisibles"] == ["F2"]
    assert "citation" not in copie["Z"]["mesures"][0]
    assert journal["M"]["citation"] == "La taxe reste due"
    for lacune in (None, dict(aide["lacune"], citation="texte absent"),
                   dict(aide["lacune"], hypotheses=[dict(si="A", vers="V"), dict(si="B", vers="V")]),
                   dict(aide["lacune"], hypotheses=[dict(si="A", vers="V"), dict(si="A", vers="F1")])):
        origine = aide["lacune"]
        aide["lacune"] = lacune
        with pytest.raises(ValueError):
            verifier_trace(p, n)
        aide["lacune"] = origine
    coder(d, {"F2": 4})
    assert "plusieurs_F2" in verifier_trace(p, n)[1]["M"]["motifs_revue"]


@pytest.mark.parametrize("quarts", [
    [{"V": 4}], [{"V": 3, "HS_etabli": 1}], [{"V": 4}, {"HS_etabli": 4}, {"F2": 4}],
    [{"V": 4}, {"F1": 4}, {"F2": 4}, {"HS_etabli": 4}],
    [{"V": 4}, *[{"HS_etabli": 4}] * 7, {"F1": 4}],
])
def test_compression_departage_et_proprietaire_avant_arrondi(quarts):
    p, n, m, d = fiction()
    coder(d, quarts[0])
    for q in quarts[1:]:
        ajouter(m, q)
    copie, journal = verifier_trace(p, n)
    trace = journal["M"]
    reference = calculer(quarts, ["V", "W"])
    assert all(trace[k] == v for k, v in reference.items())
    assert trace["inverse"] == calculer(quarts, ["V", "W"], inverse=True)
    assert ("compression" in trace["motifs_revue"]) == reference["compression"]
    assert copie["Z"]["mesures"][0]["parts"] == reference["parts"]
    if "F1" in reference["destinations_invisibles"]:
        assert "theme_cible" not in copie["Z"]["mesures"][0]
        assert trace["proprietaire_comptable"] == "u"


@pytest.mark.parametrize("modification", [
    dict(numero=True), dict(numero=2), dict(destination={"V": 3, "F1": 1}, theme_cible="u"),
    dict(destination={"V": 3, "HS_etabli": True}), dict(destination={"V": 2, "HS_etabli": 2}),
    dict(ancrage="promesse absente"), dict(domaine="inconnu"), dict(theme_cible="u"),
    dict(appuis={"V": dict(citation="La ville loue", sacrifice="La ville paie.")}),
])
def test_incoherences_et_ancrages(modification):
    p, n, m, d = fiction()
    d.update(modification)
    with pytest.raises(ValueError):
        verifier_trace(p, n)


def test_r1_niveau_2_et_exclusions():
    p, n, m, _ = fiction()
    for champ, valeur in (("r1", "integral_transferable"), ("r1", "partiel_identifie"),
                          ("niveau2", 1), ("motif_r1", " "), ("motif_n2", None)):
        base = n["Z"][champ]
        n["Z"][champ] = valeur
        with pytest.raises(ValueError):
            verifier_trace(p, n)
        n["Z"][champ] = base
    n["Z"]["r1"] = "non_transferable"
    m.update(etiquette="F3-L", identite_ou_contrainte="Total fermé", preuve="6 > 5",
             contraintes_juridiques_r5=["inconnu"])
    with pytest.raises(ValueError):
        verifier_trace(p, n)
    m["decisions"] = []
    assert verifier_trace(p, n)[1]["M"]["motifs_revue"] == ["exclusion"]
    m.update(etiquette="F3-P", preuve="Référence absente")
    with pytest.raises(ValueError):
        verifier_trace(p, n)
    m["preuve"] = "https://science.example.org/fiction"
    verifier_trace(p, n)
    m["identite_ou_contrainte"] = "Absence de financement"
    with pytest.raises(ValueError):
        verifier_trace(p, n)
    n["Z"]["mesures"] = [dict(id="M", incident="F3_mixte", motif="Clause limitée")]
    with pytest.raises(ValueError, match="F3 mixte"):
        verifier_trace(p, n)
