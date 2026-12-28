"""Accord R4 sur des paires et strates entièrement synthétiques."""

import json
from copy import deepcopy

import pytest

from scripts.v30_accord import rapport


def _jeu(n):
    a = {str(i): {"etiquettes": ["couvert"], "r1": "integral_transferable",
                  "masses": [100, 0, 0, 0], "niveau2": False} for i in range(n)}
    meta = {i: {"acteur_id": "x", "pole_navigation": "p", "millesime_source": "2027",
                "mode_v2": "unique", "theme_id": "t"} for i in a}
    return a, deepcopy(a), meta


def test_accord_deux_unites_et_sensibilite():
    a, b, meta = _jeu(2)
    meta["1"].update(millesime_source="votes_declaratif", theme_id="t2")
    a["0"].update(etiquettes=["couvert", "F2", "F2"], masses=[33, 0, 67, 0])
    b["0"].update(etiquettes=["couvert", "F2", "couvert"], masses=[67, 0, 33, 0])
    b["1"]["r1"] = "non_transferable"
    r = rapport(a, b, meta)
    g = r["global"]
    assert (g["n_fiches"], g["n_mesures"]) == (2, 4)
    assert g["etiquettes"]["accord_brut_pct"] == 75
    assert g["etiquettes"]["kappa_cohen"] == 0.5
    assert g["r1"]["accord_brut_pct"] == 50
    assert g["r1"]["kappa_cohen"] == 0
    assert g["mae_masses_pts"] == 17
    assert g["biais_a_moins_b_pts"]["couvert"] == -17
    assert g["moyennes_a_pct"]["U_indetermine"] == 33.5
    assert r["sensibilite_2027"]["mae_masses_pts"] == 34
    assert r["par_theme"]["t2"]["n_mesures"] == 1
    assert set(r["par_strate"]) == {"millesime_source", "acteur_id", "pole_navigation", "mode_v2"}
    assert r["tiers_requis"] == ["1"]
    assert r["desaccords"][0]["etiquettes"] == [{"mesure_index": 3, "a": "F2", "b": "couvert"}]
    assert r["desaccords"][1]["motifs_tiers"] == ["R1"]
    assert r["reprise_integrale_desaccords_requise"]
    assert "mae_masses" in r["seuils_non_respectes"]
    assert json.loads(json.dumps(r, allow_nan=False)) == r


def test_accord_constant_kappa_indefini_et_sous_ensemble_vide():
    a, b, meta = _jeu(1)
    meta["0"]["millesime_source"] = "2024_legislatives"
    r = rapport(a, b, meta)
    assert r["statut"] == "exploratoire_pre_arbitrage"
    assert r["global"]["etiquettes"]["kappa_cohen"] is None
    assert r["global"]["r1"]["kappa_cohen"] is None
    assert len(r["criteres_indefinis"]) == 2
    assert r["sensibilite_2027"]["n_fiches"] == 0
    assert r["sensibilite_2027"]["r1"]["accord_brut_pct"] is None
    assert r["sensibilite_2027"]["mae_masses_pts"] is None
    assert r["desaccords"] == []


@pytest.mark.parametrize("n,points,attendu", [(9, 20, None), (10, 8, True), (10, 10, False)])
def test_biais_par_masse_seuils_inclusifs(n, points, attendu):
    a, b, meta = _jeu(n)
    for code in a.values():
        code["masses"] = [100 - points, points, 0, 0]
    r = rapport(a, b, meta)
    assert r["global"]["mae_seuil_respecte"] is (points <= 10)
    assert r["par_strate"]["acteur_id"]["x"]["biais_seuil_respecte"]["couvert"] is attendu
    assert r["par_strate"]["acteur_id"]["x"]["biais_seuil_respecte"]["HS_etabli"] is attendu
    assert r["par_theme"]["t"]["biais_seuil_respecte"]["couvert"] is None
    assert ("biais.acteur_id.x.couvert" in r["seuils_non_respectes"]) is (attendu is False)
    assert len(r["desaccords"]) == n


def test_accord_brut_et_kappa_aux_bornes():
    a, b, meta = _jeu(40)
    for i in range(20):
        a[str(i)]["r1"] = b[str(i)]["r1"] = "indetermine"
    for i in range(5):
        b[str(i)]["r1"] = "integral_transferable"
    for i in range(6):
        b[str(i)].update(etiquettes=["F2"], masses=[0, 0, 100, 0])
    r = rapport(a, b, meta)["global"]
    assert r["r1"]["kappa_cohen"] == 0.75
    assert r["r1"]["kappa_seuil_atteint"]
    assert r["etiquettes"]["accord_brut_pct"] == 85
    assert r["etiquettes"]["accord_brut_seuil_atteint"]
    assert not r["etiquettes"]["kappa_seuil_atteint"]


def test_tiers_f3_sous_type_et_candidatures():
    a, b, meta = _jeu(4)
    for i in ("0", "1"):
        a[i].update(etiquettes=["F3-L"], masses=[0, 0, 0, 0])
    b["0"].update(etiquettes=["F3-P"], masses=[0, 0, 0, 0])
    b["2"]["niveau2"] = True
    a["3"]["niveau2"] = b["3"]["niveau2"] = True
    a["3"].update(etiquettes=["F1"], masses=[0, 0, 0, 100])
    r = rapport(a, b, meta)
    assert r["tiers_requis"] == ["0", "1", "2", "3"]
    assert r["n_fiches_desaccord_f3_ou_r1"] == 2
    assert "desaccord_bloquant_f3_ou_r1" in r["seuils_non_respectes"]
    assert [d["motifs_tiers"] for d in r["desaccords"]] == [["F3"], ["F3"], ["niveau2"], ["niveau2"]]
    assert r["desaccords"][2]["niveau2"] == {"a": False, "b": True}
    assert r["global"]["mae_masses_pts"] == (0 + 50 + 0 + 100) / 4


@pytest.mark.parametrize("changement", [
    {"etiquettes": ["couvert", "F1"]}, {"etiquettes": ["F3-L"]},
    {"etiquettes": ["autre"]}, {"masses": [101, -1, 0, 0]},
    {"masses": [99, True, 0, 0]}, {"r1": "autre"}, {"niveau2": 1},
])
def test_rejet_codage_invalide_ou_non_apparie(changement):
    a, b, meta = _jeu(1)
    b["0"].update(changement)
    with pytest.raises(ValueError):
        rapport(a, b, meta)


def test_aucune_intersection_silencieuse():
    a, b, meta = _jeu(2)
    del b["0"]
    with pytest.raises(ValueError, match="non appariés"):
        rapport(a, b, meta)
