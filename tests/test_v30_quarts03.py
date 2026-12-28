"""V3-0.3, essais fictifs du guide §3, sans entrée de fiche."""

import json
from fractions import Fraction
from itertools import permutations

import pytest

from scripts.v30_quarts03 import MASSES, RAPPORT, calculer, rapport

VW = ["V", "W"]


def test_11_ordre_et_deux_etages():
    for decisions in permutations([{"V": 4}, {"W": 4}, {"HS_etabli": 4}]):
        r = calculer(decisions, VW)
        assert r["destinations_avant"] == {"V": "4/3", "W": "4/3", "HS_etabli": "4/3"}
        assert r["masses_avant"]["couvert"] == "8/3"
        assert r["parts"] == {"V": 2, "W": 1, "HS_etabli": 1}
        assert r["pertes_par_masse"]["HS_etabli"] == "1/3"
        assert r["compression"] and not r["decisions_invisibles"]
        assert calculer(decisions, VW, inverse=True)["parts"] == {"V": 1, "W": 2, "HS_etabli": 1}


@pytest.mark.parametrize("m", ["HS_etabli", "F2"])
def test_12_et_moyen_inconnu(m):
    decisions = [{"W": 4}, {"V": 3, m: 1}]
    r = calculer(decisions, VW)
    assert r == calculer(decisions[::-1], VW[::-1])
    assert r["destinations_avant"] == {"V": "3/2", "W": "2", m: "1/2"}
    assert r["parts"] == {"W": 2, "V": 2}
    assert r["pertes_par_masse"][m] == "1/2"
    assert r["destinations_invisibles"] == [m]
    assert r["compression"] and not r["decisions_invisibles"]
    assert calculer(decisions, VW, inverse=True)["parts"] == {"V": 1, "W": 2, m: 1}


def test_f1_minoritaire_reste_et_egalite():
    visible = [{"V": 4}] * 4 + [{"F1": 4}]
    for inverse in (False, True):
        assert calculer(visible, VW, inverse=inverse)["parts"] == {"V": 3, "F1": 1}
    egalite = [{"V": 4}] * 7 + [{"F1": 4}]
    r = calculer(egalite, VW)
    assert r["parts"] == {"V": 4}
    assert r["decisions_invisibles"] == [8]
    assert r["pertes_par_masse"]["F1"] == "1/2"
    assert calculer(egalite, VW, inverse=True)["parts"] == {"V": 3, "F1": 1}


def test_permutation_identifiants_avec_et_sans_egalite():
    for a, b in permutations(VW):
        r = calculer([{a: 4}, {b: 4}, {"HS_etabli": 4}], [b, a])
        assert r["parts"] == {"V": 2, "W": 1, "HS_etabli": 1}
        exact = calculer([{a: 3, b: 1}], [b, a])
        assert exact["parts"] == {a: 3, b: 1}
        assert not exact["compression"]


def test_planchers_initiaux_et_compression_interne():
    r = calculer([{"V": 4}, {"W": 4}, {"W": 3, "F2": 1}], VW)
    assert r["destinations_avant"] == {"V": "4/3", "W": "7/3", "F2": "1/3"}
    assert r["parts"] == {"V": 2, "W": 2}
    interne = calculer([{"W": 4}, {"V": 4}, {"X": 4}], list("VWX"))
    assert interne["compression"]
    assert interne["pertes_par_masse"] == dict.fromkeys(MASSES, "0")


@pytest.mark.parametrize("decisions", [
    [], None, [None], [{}], [{"V": 4.0}], [{"V": 3, "W": True}], [{"V": 2, "W": 2}],
    [{"V": 1, "W": 2, "F2": 1}], [{"V": 5, "W": -1}], [{"V": 3}], [{"couvert": 4}],
    [{"X": 4}], [{"F3-L": 4}], [{"F2": 3, "V": 1}], [{"V": 3, "F1": 1}],
])
def test_decisions_invalides(decisions):
    with pytest.raises(ValueError):
        calculer(decisions, VW)


@pytest.mark.parametrize("variantes", [["F1"], ["couvert"], ["V", "V"], [""], [1], "VW"])
def test_variantes_invalides(variantes):
    with pytest.raises(ValueError):
        calculer([{"HS_etabli": 4}], variantes)


def test_rapport_reproductible_et_conservation():
    donnees = rapport()
    assert json.loads(RAPPORT.read_bytes()) == donnees
    cas = donnees["cas"]
    assert cas["11"]["quarts_deplaces"] == 1
    assert cas["11"]["quarts_deplaces_entre_masses"] == 0
    assert cas["12_F2"]["quarts_deplaces_entre_masses"] == 1
    assert cas["F1_minoritaire"]["quarts_deplaces"] == 0
    for essai in cas.values():
        for mode in ("guide", "departage_inverse"):
            r = essai[mode]
            assert sum(map(Fraction, r["destinations_avant"].values())) == 4
            assert sum(map(Fraction, r["masses_avant"].values())) == 4
            assert sum(r["masses_apres"].values()) == sum(r["parts"].values()) == 4
            assert all(type(q) is int and q > 0 for q in r["parts"].values())
