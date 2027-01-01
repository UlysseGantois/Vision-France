"""Comparaison des seules séries civiles internes et des résultats publiés."""
from collections import Counter
from decimal import Decimal as D

import pytest

from synthese.v3.consolidation_comptes import echeanciers as e


@pytest.fixture(scope="module")
def tables():
    return e.ledger()


def test_exercices_et_perimetres(tables):
    choices, rows, _ = tables
    assert Counter(x["nombre"] for x in choices) == {5: 60, 4: 5, 1: 7}
    assert Counter(x["sens_cumul"] for x in choices) == {
        "moindre": 41, "supérieur": 6, "nul": 16, "arrondi": 2, "indéterminé": 7}
    assert {x["cle"] for x in choices if x["nombre"] == 1} == set(e.LIMITS)
    assert {x["cle"] for x in choices if x["sens_cumul"] == "supérieur"} == {
        "P3-01", "P2-05", "P3-14", "P1-16", "P2-16", "P3-16"}
    assert {x["cle"] for x in choices if x["sens_cumul"] == "arrondi"} == {"P1-04", "P2-04"}
    for x in choices:
        dates = [r for r in rows if r["cle"] == x["cle"]]
        assert len(dates) == 5
        assert sum(r["ecart"] is not None for r in dates) == x["nombre"]
        assert x["ecart_commun"] == x["besoin_civil"] - x["besoin_dossier"]
        if x["nombre"] < 5:
            assert all((r["ecart"] is None) == (r["besoin_dossier"] is None) for r in dates)
    assert all(x["ecart"] == 0 for x in rows if x["cle"][3:] in ("06", "12"))
    assert [x["ecart"] for x in rows if x["cle"] == "P2-02"] == [0]*5
    assert [x["ecart"] for x in rows if x["cle"] == "P2-05"] == [
        D(".163"), D(".320"), D(".4252"), D(".0912"), None]


def test_fenetres_11_et_ligne_corrigee_13(tables):
    choices, rows, bridges = tables
    witness = e.json.loads((e.HERE / "avant.txt").read_text(encoding="utf8").splitlines()[-1], parse_float=D)
    for x in choices:
        key = x["cle"]
        if key[3:] not in ("11", "13"):
            continue
        old = witness["echeanciers_" + key[3:]][key[:2]]
        overlap = [z for z in bridges if z["cle"] == key and z["actuel_moins_dossier"] is not None]
        assert sum(z["ancien_moins_dossier"] + z["actuel_moins_ancien"] for z in overlap) == x["ecart_commun"]
        if key.endswith("11"):
            assert [r["ecart"] for r in rows if r["cle"] == key] == old["ecarts_2028_2031"] + [None]
            assert x["ecart_commun"] + x["civil_2032_hors_fenetre"] - x["dossier_2027_hors_fenetre"] == old["ecart_besoin"]
        else:
            assert x["ecart_commun"] == old["ecart_besoin"]
            assert x["besoin_dossier"] == old["depenses_dossier"] - old["recettes_dossier"]
    assert sum(r["R_et_economies_dossier"] for r in rows if r["cle"] == "P3-13") == D(".066")


def test_causes_concurrentes(tables):
    choices, rows, _ = tables
    by_key = {x["cle"]: x for x in choices}
    for key, fund, expected in (("P3-11", "1.8", "-1.486"), ("P4-11", ".9", "-.702")):
        total = sum(r["T"] for r in rows if r["cle"] == key and r["annee"] <= 2031)
        assert total - D(fund) == D(expected)
    # Les effets de profil ne disparaissent pas hors des deux thèmes initiaux.
    outside = [x for x in choices if x["cle"][3:] not in ("11", "13")]
    assert Counter(x["sens_cumul"] for x in outside) == {
        "moindre": 33, "supérieur": 6, "nul": 16, "arrondi": 2, "indéterminé": 7}
    assert by_key["P1-08"]["ecart_commun"] == D("-4.277")
    assert by_key["P4-03"]["ecart_commun"] == D("-.6486")
    assert by_key["P1-18"]["besoin_dossier"] == D("10.541088")
    assert [r["ecart"] for r in rows if r["cle"] == "P3-11" and r["annee"] == 2031] == [D(".0605")]
    assert all(x["correction_incluse"] == e.SEC.get(x["cle"], "aucune") for x in choices)
    for key, f, inv, fund, rounding in (
        ("P3-11", "1.096", ".150", "1.800", ".0002"),
        ("P4-11", ".450", ".060", ".900", "0"),
    ):
        common = [r for r in rows if r["cle"] == key and r["annee"] <= 2031]
        assert sum(r["D_dossier"] for r in common) == (
            (D(f)+D(inv))*D("2.8") + D(fund) + D(rounding))
        assert all(r["delta_D"] - r["delta_ressources"] == r["ecart"] for r in common)
    for code, expected in enumerate([".05", ".05", ".10", ".15"], 1):
        assert by_key[f"P{code}-06"]["dossier_2027_hors_fenetre"] == D(expected)
    # Les profils nuls ne sont pas une preuve d'étalement.
    resources = e.read("synthese/modele-macro.json")["simulation"]["assiettes"]
    active = [r for r in resources if r["manifeste"] and r["cle"] not in e.LIMITS]
    assert len(active) == 47
    assert sum(r["profil"] == [D(k)/5 for k in range(1, 6)] for r in active) == 36
