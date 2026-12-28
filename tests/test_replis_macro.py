"""Bouclage des choix supplémentaires par différence avec leurs témoins."""
from copy import deepcopy
from decimal import Decimal as D
from pathlib import Path

import pytest


@pytest.fixture(scope="module")
def calcul():
    with pytest.MonkeyPatch.context() as patch:
        patch.syspath_prepend(str(Path(__file__).resolve().parents[1] / "scripts"))
        import replis_macro as replis
        from audit_manifests import encode_json, loads

        modele = replis.sim.read_json(replis.sim.OUT / replis.sim.M)
        params = modele["simulation"]
        arbitrages = params["arbitrages_complementaires"]
        avant = deepcopy(modele)
        resultat = replis.calculer(arbitrages, modele)
        assert avant == modele
        copie = loads(encode_json(resultat).decode())
        assert copie == resultat
        assert replis.rendre(copie) == replis.rendre(resultat)
        assert "[Estimation ordre de grandeur]" in replis.rendre(resultat)
        yield params, arbitrages["programmes"], resultat["programmes"]


def proche(x, y):
    assert abs(x - y) < D(".0000001"), (x, y)


def test_cas_types(calcul):
    _, _, resultats = calcul
    assert resultats.keys() == {"P1", "P2", "P3", "P4"}
    for code, p in resultats.items():
        assert [x["annee"] for x in p["cas"]] == [2029, 2030]
        for x in p["cas"]:
            assert 0 < x["baisse_assiette_pct"] < 100
            assert (x["baisse_volume_pct"] == 0) == (code == "P4")
            for m in x["menages"].values():
                proche(m["prelevement"], m["csg"] + m["tva"] + m["pension"] - m["compensation"])
                assert m["prelevement"] <= m["statique"]
            petite = x["menages"]["Petite pension garantie"]
            assert petite["compensation"] == petite["pension"]
            assert (petite["compensation"] > 0) == (code == "P2")
            assert x["menages"]["Retraité hors garantie"]["compensation"] == 0
            for e in x["entreprises"].values():
                proche(e["total"], e["reprise"] + e["marge_perdue"] + e["remise"])
            assert (x["entreprises"]["Fabricant imposé"]["reprise"] > 0) == (code in ("P2", "P3"))


def test_bouclage_dette_primaire_et_reports(calcul):
    params, temoins, resultats = calcul
    for code, p in resultats.items():
        assert p["stress"]["gain_direct"] * 2 == p["base_report"]
        assert p["stress"]["ecart_3_pct_initial"] > p["stress"]["ecart_3_pct"] > 0
        assert p["rattrapage"]["gain_direct"] == -p["stress"]["gain_direct"]
        assert p["rattrapage"]["ecart_3_pct_initial"] < p["rattrapage"]["ecart_3_pct"]
        if code == "P1":
            assert all(x["effet_pib"] == x["retour_po"] == 0 for x in p["suite"])
        assert [x["annee"] for x in p["suite"]] == list(range(2033, 2038))
        assert p["suite"][-1]["gain_direct"] == p["plafond"]
        if code == "P3":
            assert p["plafond"] + temoins[code]["leviers"][-1]["reprise"] == 11
        for nom, debut, lignes in (("stress", 1, [p["stress"], p["rattrapage"]]), ("vote", 5, p["suite"])):
            chemin = temoins[code]["chemins"][nom]
            precedent = chemin[debut - 1]
            taux = params["oat"]["taux_marginal"] + (D(".01") if nom == "stress" else 0)
            for j, x in enumerate(lignes, debut):
                initial = chemin[j]
                proche(x["gain_primaire"], (x["gain_direct"] + x["retour_po"]) * initial["indice_prix"])
                proche(x["solde_primaire"], initial["solde_primaire"] + x["gain_primaire"])
                proche(x["dette"], precedent["dette"] + x["interets"] - x["solde_primaire"]
                       + initial["ajustement_stock_flux"])
                proche(x["interets"] - initial["interets"], taux / 2 * (
                    precedent["dette"] - chemin[j - 1]["dette"] + x["dette"] - initial["dette"]))
                proche(x["ecart_stabilisation"], x["primaire_stabilisant"] - x["solde_primaire"])
                proche(x["ecart_stabilisation"], x["dette"] - precedent["dette"] * x["pib_nominal"]
                       / precedent["pib_nominal"])
                proche(x["ecart_3_pct"], x["interets"] - x["solde_primaire"] - D(".03") * x["pib_nominal"])
                precedent = x
    debut = resultats["P2"]["suite"][0]
    assert debut["gain_primaire"] > 0 and debut["ecart_stabilisation"] > debut["ecart_initial"]
