"""Rejeu local des objections, sans import de projections ou modification des scellés."""
import json

import pytest

from scripts import v30_registre06 as historique


@pytest.fixture(scope="module")
def registre():
    return historique.registre()


def test_union_et_effectifs(registre):
    lignes = registre["occurrences"]
    e = registre["effectifs"]
    assert (e["cas_03"], e["ouverts_03"]) == (12, 11)
    assert (e["examens_04"], e["reserves_04"], e["incidents_04"], e["blocages_04"]) == (55, 16, 4, 17)
    assert (e["examens_05"], e["reserves_05"], e["mesures_en_reserve_05"]) == (240, 69, 52)
    assert (e["reserves_conjointes_05"], e["erreurs_corroborees_05"]) == (50, 21)
    assert sum(e["recoupements"].values()) == len(lignes) == 73
    assert len({v["mesure"] for v in lignes.values()}) == 53
    assert len({v["fiche"] for v in lignes.values()}) <= 18
    assert json.loads(json.dumps(registre, allow_nan=False)) == registre
    for k, item in lignes.items():
        assert k == item["lot"] + "/" + item["mesure"]
        assert item["fiche"] == item["mesure"].split("-")[0]
        actuel = item["editions"]["05"]
        assert set(actuel["avis"]) == set(historique.PASSES)
        assert all(a["source"] and a["motif"] for a in actuel["avis"].values())
        assert actuel["erreur_corroboree"] == ("hypothese_a_verifier" in actuel)


def test_incident_formel_et_avis_limite_ne_se_substituent_pas(registre):
    historique04 = [v["editions"]["04"] for v in registre["occurrences"].values() if "04" in v["editions"]]
    incidents = [v for v in historique04 if v["incident"]]
    assert len(incidents) == 4
    assert sum(not v["avis"]["close"] for v in incidents) == 3
    f1 = [v for v in incidents if v["forme"]["negations"]]
    assert len(f1) == 2
    assert all(v["forme"]["theme_cible"] and "Faux positif" in v["forme"]["diagnostic"] for v in f1)
    assert sum(v["avis"]["close"] for v in f1) == 1
    assert any(v["avis"]["close"] and not v["tiers"]["recevable"]
               for v in historique04 if "tiers" in v)
    assert any(v["forme"]["decisions"] == 3 and v["forme"]["preuves"] == 4 for v in incidents)
    assert any(v["forme"]["marqueurs_mixtes"] == 2 for v in incidents)


def test_deux_erreurs_sur_axes_differents_et_inconnue():
    def avis(**axes):
        return {**dict.fromkeys(historique.AXES, "recevable"), "inconnue": True, **axes}

    distincts = historique._qualification(dict(lecture=avis(voie="erreur"), verification=avis(retrait="erreur")))
    assert not distincts["erreur_corroboree"]
    assert not distincts["axes_reserve_conjoints"]
    commun = historique._qualification(dict(lecture=avis(voie="erreur"), verification=avis(voie="reserve")))
    assert commun["axes_reserve_conjoints"] == ["voie"]
    assert not commun["erreur_corroboree"]
    assert not historique._qualification(dict(lecture=avis(), verification=avis()))["axes"]


def test_revue_absente_signalee(monkeypatch):
    original = historique.lire

    def incomplet(chemin):
        obj = original(chemin)
        if chemin.name == "controleurs.json":
            obj["lecture"].pop(next(iter(obj["lecture"])))
        return obj

    monkeypatch.setattr(historique, "lire", incomplet)
    with pytest.raises(ValueError, match="Avis manquant"):
        historique.registre()
