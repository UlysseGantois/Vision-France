"""Mutations synthétiques, sans consultation de fiches ni modification sur disque."""
from decimal import Decimal as D
import re

import pytest
from jsonschema import ValidationError

from synthese.v3.b1 import verifier as b


@pytest.fixture
def jeu():
    return b.charger()


def avis(d, k):
    d["passages"][k].update(attribution="confirmée", visa={
        "par": "Fiction de test", "date": "2026-12-31", "motif": "Simulation en mémoire",
        "empreinte": b.empreinte(d, k)})


@pytest.mark.parametrize("erreur", [
    "accès vaut gain", "question vaut programme", "silence vaut opposition",
    "ressemblance finance", "réception vaut attribution", "extrait confirmé",
    "hors périmètre", "vision étrangère", "version supprimée", "ambiguïté supprimée",
    "effet confondu avec texte", "sans objection", "refus sans motif", "même motif",
    "confusion règle et incidence", "appui manquant", "montant du socle inventé",
])
def test_rejet(jeu, erreur):
    _, _, d = jeu
    m, p = d["mesures"], d["passages"]
    socle = m["06-03"]["lectures"][0]
    match erreur:
        case "accès vaut gain":
            socle["gain_garanti"] = True
        case "question vaut programme":
            m["06-06"]["portee"] = "programme"
        case "silence vaut opposition":
            socle["opposition"] = True
        case "ressemblance finance":
            m["01-02"]["transfert_budgetaire"] = True
        case "réception vaut attribution":
            p["vie"]["attribution"] = "confirmée"
        case "extrait confirmé":
            avis(d, "minimum")
        case "hors périmètre":
            d["pieces"]["budget"]["acteur"] = "acteur-fictif"
        case "vision étrangère":
            m["06-08"]["lectures"][0]["liens"]["europe-des-nations"] = ["x", "y"]
        case "version supprimée":
            m["18-03"]["lectures"].pop()
        case "ambiguïté supprimée":
            m["06-05"]["lectures"].pop()
        case "effet confondu avec texte":
            p["prix"]["fond"] = "ambigu"
        case "sans objection":
            socle["objection"] = " "
        case "refus sans motif":
            del socle["refus"]
        case "même motif":
            liens = m["01-02"]["lectures"][0]["liens"]
            liens["chaleur-collective-et-eau"] = liens["contrats-flexibilite"]
        case "confusion règle et incidence":
            del m["12-01"]["incidence"]["mecanisme"]
        case "appui manquant":
            m["12-01"]["lectures"][0]["appuis"].append("absent")
        case "montant du socle inventé":
            m["06-03"]["cout"] = "financé par P1"
    with pytest.raises((ValueError, ValidationError)):
        b.valider(*jeu)


def test_integralite_et_ambiguite(jeu):
    d = jeu[-1]
    avis(d, "vie")
    b.valider(*jeu)
    assert b.statut(d, "vie") == "confirmée"
    assert d["passages"]["vie"]["fond"] == "ambigu"
    assert b.statut(d, "age") == "en attente"
    assert b.statut(d, "couple") == "en attente"
    d["pieces"]["discours"]["acces"] = "403"
    assert b.statut(d, "vie") == "confirmée"
    assert len(d["mesures"]["06-05"]["lectures"]) == 2


def test_correction_source_et_dependances(jeu):
    d = jeu[-1]
    for k in ("vie", "age", "vallee"):
        avis(d, k)
    ancien = d["pieces"]["campagne"]["url"]
    nouveau = "https://example.org/correction"
    d["pieces"]["campagne"]["url"] = nouveau
    b.valider(*jeu)
    assert [b.statut(d, k) for k in ("vie", "age", "vallee")] == [
        "à revalider", "à revalider", "confirmée"]
    sorties = b.rendre(d)
    depart, retour = sorties["lectures.md"].split(b.ancre("visions"))
    for texte in (depart, retour, sorties["relecture.md"]):
        assert ancien not in texte and nouveau in texte and "à revalider" in texte
    assert nouveau in depart.split(b.ancre("noe"))[0]
    assert nouveau in depart.split(b.ancre("noe"))[1]


def test_coherence_des_parcours(jeu):
    d = jeu[-1]
    b.valider(*jeu)
    sorties = b.rendre(d)
    b.verifier_liens(sorties)
    guide, retour = sorties["lectures.md"].split(b.ancre("visions"))
    file = sorties["relecture.md"]
    for k in d["passages"]:
        assert file.count(b.ancre(k)) == 1
    for cle, m, l in b.lignes(d):
        bloc = guide.split(b.ancre(cle))[1].split("<a id=")[0]
        assert f'](#{m["cas"]})' in bloc
        for k in b.sources(l):
            assert f"U-{k}-{cle}**" in file
        for v, (raison, limite) in l["liens"].items():
            inverse = retour.split(b.ancre(v))[1].split("<a id=")[0]
            assert f"](#{v})" in bloc and f"](#{cle})" in inverse
            assert all(x in bloc and x in inverse for x in (raison, limite, l["objection"]))
        if not l["liens"]:
            assert l["refus"] in bloc and f"](#{cle})" not in retour
    assert file.count("### minimum ·") == 1
    assert ".pdf#page=20)" in file.split(b.ancre("retrait"))[1]
    assert ".pdf#page=20)" in retour
    assert len(re.findall(r"U-minimum-06-0[12]-1", file)) == 2


def test_temoin_editorial_et_limite_du_schema(jeu):
    d = jeu[-1]
    page = b.rendre(d)["lectures.md"]
    for fragment in ("À remplacement égal, le gain est nul", "aucun engagement collectif",
                     "Aucun ordre de conserver", "Aucun financement transféré",
                     "La décision négative demeure", "le même plein devient plus cher"):
        assert fragment in page
    # Une assertion mensongère en prose peut être structurellement valide.
    d["mesures"]["06-03"]["lectures"][0]["effet"] = "L’accès garantit un gain."
    b.valider(*jeu)
    assert "À remplacement égal, le gain est nul" not in b.rendre(d)["lectures.md"]


def test_prix_et_recettes():
    ttc = D("1.80") * 40
    base = ttc / D("1.20")
    gain = base * (D(".20") - D(".055"))
    assert gain == D("8.70")
    prix = [ttc - part * gain for part in (1, D(".5"), 0)]
    assert prix == [D("63.30"), D("67.65"), D("72")]
    assert [round(x / D("1.055"), 2) for x in prix] == [60, D("64.12"), D("68.25")]
    texte = (b.ICI / "12.md").read_text("utf8")
    assert all(x in texte for x in ("8,70 €", "4,35 €", "68,25 €", "64,12 €", "63,30 €"))
