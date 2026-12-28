"""Vérification locale du contre-audit, sans nouvelle consommation de quota."""
import pytest

from scripts.v30_contre_audit import (
    DOSSIER, MODELES, OUT, calculer, controler, decoder, lire, reprise,
)


@pytest.mark.parametrize("serie", MODELES)
def test_serie_scellee(serie):
    notes, bilan = calculer(serie)
    assert notes == lire(DOSSIER / serie / "projections.json")
    assert bilan == lire(OUT / f"accord-{serie}.json")
    assert len(notes) == 18
    assert sum(len(n["mesures"]) for n in notes.values()) == 60
    assert all(n["chiffrage_interpole"] is None for n in notes.values())
    assert all(sum(n["masses"]) == (100 if n["n_evaluable"] else 0) for n in notes.values())
    assert bilan["statut"] == ("formel_pre_arbitrage" if serie == "neon" else "exploratoire_pre_arbitrage")


def test_pas_de_substitution_ni_de_retouche():
    for num in ("01", "06", "18"):
        sonnet = lire(DOSSIER / "sonnet" / f"{num}.json")
        neon = lire(DOSSIER / "neon" / f"{num}.json")
        assert sonnet["trace"]["prompt_sha256"] == neon["trace"]["prompt_sha256"]
        with pytest.raises(ValueError):
            controler("neon", num, sonnet)
        with pytest.raises(ValueError):
            controler("neon", num, dict(neon, response=neon["response"] + " "))
    with pytest.raises(ValueError, match="double"):
        decoder('{"a":1,"a":2}')


def test_reprise_aveugle():
    for path, obj in reprise():
        assert lire(path) == obj
    registre = lire(OUT / "arbitrages-agy.json")["fiches"]
    for nom in MODELES:
        rapport = lire(OUT / f"accord-{nom}.json")
        for ecart in rapport["desaccords"]:
            avis = registre[ecart["id"]]
            assert avis["decision_humaine"] is None
            assert avis["differends"][nom]["ecart_r4"]
            assert avis["avis_tiers_mesures"]


def test_decision_officielle_avant_arbitrage():
    decision = lire(OUT / "decision.json")
    porte = decision["r4"]
    bilan = lire(OUT / porte["rapport_formel"])
    assert bilan["lecture_b"] == "gemini-4-neon-high"
    assert bilan["seuils_non_respectes"] and porte["statut"] == "FAIL"
    assert porte["paires_conformes"] == bilan["global"]["n_fiches"] == 18
    for k in ("accord_brut_pct", "kappa_cohen"):
        assert porte[k] == bilan["global"]["etiquettes"][k]
        assert porte["r1"][k] == bilan["global"]["r1"][k]
    assert porte["mae_masses_pts"] == bilan["global"]["mae_masses_pts"]
    for cle in ("r1", "niveau2"):
        assert porte["desaccords_bloquants"]["R1" if cle == "r1" else cle] == [
            d["id"] for d in bilan["desaccords"] if cle in d]
    assert not any((decision["go_v3_1"], decision["validation_externe_ouverte"],
                    decision["plan_approuve"], porte["reevaluation_lancee"]))
