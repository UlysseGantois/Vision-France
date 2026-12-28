"""Régression sur la reprise complète, sans requête aux modèles."""
from scripts.v30_gel02 import preparer
from scripts.v30_paquets import lire, octets
from scripts.v30_preuves02 import pieces
from scripts.v30_relecture import BASE, OUT, livrables


def test_gel_et_rejeu_reprise02():
    fichiers, gel = preparer()
    assert gel == lire(BASE / "gel.json")
    for nom, contenu in fichiers.items():
        assert contenu == (BASE / nom).read_bytes()
    for chemin, objet in [*livrables(), *pieces()]:
        assert chemin.read_bytes() == octets(objet), chemin


def test_porte_et_tiers_reprise02():
    accord = lire(OUT / "accord.json")
    registre = lire(OUT / "arbitrages.json")["divergences"]
    assert accord["decision"] == "FAIL"
    assert accord["global"]["etiquettes"]["accords"] == 53
    assert accord["global"]["r1"]["accords"] == 17
    assert set(accord["seuils_non_respectes"]) == {"mae_masses", "desaccord_bloquant_f3_ou_r1"}
    assert set(accord["tiers_requis"]) <= registre.keys()
    assert len(registre) == 18
    assert all(v["avis_tiers"] and v["validation_humaine"] is None for v in registre.values())
    assert all(len(lire(BASE / f"projections/{s}.json")) == 18 for s in "AGT")
