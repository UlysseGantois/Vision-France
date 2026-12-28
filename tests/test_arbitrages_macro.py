"""Votes complémentaires. Les trajectoires centrales sont des témoins immuables."""
from copy import deepcopy
from decimal import Decimal as D
from pathlib import Path

import pytest


@pytest.fixture(scope="module")
def calcul():
    with pytest.MonkeyPatch.context() as patch:
        patch.syspath_prepend(str(Path(__file__).resolve().parents[1] / "scripts"))
        import arbitrages_macro as arb
        from audit_manifests import encode_json, loads

        sim = arb.sim
        modele = sim.read_json(sim.OUT / sim.M)
        programmes = sim.read_json(sim.OUT / sim.S)["programmes"]
        avant = deepcopy((programmes, modele))
        resultat = arb.calculer(programmes, modele)
        assert avant == (programmes, modele)
        assert loads(encode_json(resultat).decode()) == resultat
        assert arb.rendre(resultat) == arb.rendre(arb.calculer(programmes, modele))
        yield arb, {p["simulation"]["code"]: p["simulation"] for p in programmes}, resultat


def proche(x, y, tolerance="0.00000005"):
    assert abs(x - y) < D(tolerance), (x, y)


def test_comptes_et_trajectoires(calcul):
    _, simulations, resultat = calcul
    assert set(resultat["programmes"]) == {"P1", "P2", "P3", "P4"}
    for code, programme in resultat["programmes"].items():
        initial = simulations[code]["chemins"]["central"]
        chemins = programme["chemins"]
        for original, temoin in zip(initial[1:], chemins["sans_vote"][:5], strict=True):
            for cle in ("dette", "interets", "solde", "pib_nominal", "ecart_3_pct"):
                proche(original[cle], temoin[cle], ".00001")
        for chemin in chemins.values():
            assert [x["annee"] for x in chemin] == list(range(2028, 2038))
            dette = initial[0]["dette"]
            for x in chemin:
                proche(x["solde"], x["solde_primaire"] - x["interets"])
                proche(x["dette"], dette - x["solde"] + x["ajustement_stock_flux"])
                proche(x["dette_pib_pct"], 100 * x["dette"] / x["pib_nominal"])
                proche(x["deficit_pib_pct"], -100 * x["solde"] / x["pib_nominal"])
                proche(x["ecart_3_pct"], -x["solde"] - D(".03") * x["pib_nominal"])
                assert (x["ecart_ue_cumule"] is None) == (x["annee"] > 2029)
                dette = x["dette"]


def test_rendement_report_et_stress(calcul):
    _, _, resultat = calcul
    for programme in resultat["programmes"].values():
        chemins = programme["chemins"]
        temoin, vote, report, stress = (chemins[k] for k in ("sans_vote", "vote", "report", "stress"))
        assert report[:2] == temoin[:2]
        assert vote[1]["ecart_3_pct"] < 0 < stress[1]["ecart_3_pct"]
        assert vote[-1]["ecart_3_pct"] > 0
        assert vote[-1]["dette"] < report[-1]["dette"] < temoin[-1]["dette"]
        assert stress[-1]["interets"] > vote[-1]["interets"]
        for x, y, z in zip(programme["leviers"], vote[:5], stress[:5], strict=True):
            bas, centre, haut = x["bornes"]
            assert bas <= centre <= haut
            proche(centre, x["reprise"] + x["csg"] + x["tva_nette"] + x["retraites_nettes"])
            proche(centre, y["gain_direct"])
            proche(bas, z["gain_direct"])
        for x, y in zip(temoin, vote, strict=True):
            gain = y["gain_direct"] + y["retour_po"] - x["retour_po"]
            proche(y["solde_primaire"] - x["solde_primaire"], gain * y["indice_prix"], ".00001")


def test_charges_durables_et_cohortes(calcul):
    arb, simulations, resultat = calcul
    texte = arb.rendre(resultat)
    assert texte.startswith(arb.TITLE) and "[Estimation ordre de grandeur]" in texte
    for code, programme in resultat["programmes"].items():
        assert programme["hypothese"] in texte and programme["incidence"] in texte
        charges = programme["charges"]
        assert [x["annee"] for x in charges] == list(range(2033, 2038))
        assert len({x["besoin"] for x in charges}) == 5
        for x in charges:
            proche(x["besoin"], sum(x[k] for k in arb.sim.KINDS) - x["recettes"])
        base = simulations[code]["comptes_sectoriels"][-1]
        if code == "P1":
            for x, echeance in zip(charges, map(D, [".40", ".25", ".05", ".05", "0"]), strict=True):
                proche(base["investissement"] - x["investissement"], 25 + D(".9") * (D(".50") - echeance))
                proche(base["fonctionnement"] - x["fonctionnement"], D(".1") * (D(".50") - echeance))
        elif code == "P2":
            proche(base["investissement"] - charges[0]["investissement"], D(".225"))
            assert programme["chemins"]["vote"][5]["gain_direct"] < programme["chemins"]["vote"][4]["gain_direct"]
        elif code == "P3":
            proche(charges[0]["fonctionnement"] - base["fonctionnement"], D(".076"))
            proche(base["investissement"] - charges[0]["investissement"], D("4.7875"))
        else:
            assert [x["jours_rappel"] for x in charges] == [690000, 990000, 1290000, 1440000, 1500000]
            assert charges[-1]["recettes"] < charges[0]["recettes"]
            proche(base["investissement"] - charges[0]["investissement"], D(".96"))
