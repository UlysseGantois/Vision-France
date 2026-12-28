"""Rejeu local, conservation du registre et refus des archives divergentes."""

from pathlib import Path

import pytest

from scripts import v30_diagnostic03 as diagnostic
from scripts.v30_paquets import lire, octets


def test_reproduction_et_perimetre():
    bilan = diagnostic.diagnostic()
    assert diagnostic.SORTIE.read_bytes() == octets(bilan)
    accord = lire(diagnostic.OUT / "accord.json")
    assert all(bilan[k] == valeur for k, valeur in accord.items())
    assert bilan["decision"] == "FAIL" and bilan["validation_humaine"] is None
    assert len(bilan["rejeu_sha256"]) == 8
    assert bilan["biais_absolu_max_strates_eligibles_pts"] == 90 / 14
    assert all((diagnostic.DOSSIER / lien).is_file() for lien in bilan["analyses"])
    compte = bilan["compteurs"]
    assert (compte["fiches"], compte["mesures"], compte["fiches_formelles"]) == (18, 60, 14)
    assert compte["mesures_avec_ecart"] == 57
    assert compte["champs_fiche"] == {"masses": 13, "ponderation_variantes": 10, "niveau2": 2, "r1": 1}
    assert compte["champs_mesure"] == {
        "contraintes_juridiques_r5": 48, "parts": 24, "instrument": 17,
        "champ_manquant": 17, "citation": 12, "etiquette": 7, "theme_cible": 1,
    }
    assert compte["quarts_deplaces_bruts"] == 46
    assert compte["quarts_deplaces_fusionnes"] == 42
    assert compte["mesures_ecart_fusionne"] == 23
    assert compte["avis_tiers_sur_parts_differentes"] == {"A": 17, "G": 2, "autre": 5}
    assert compte["repartition_ecarts_quarts"] == {"1": 14, "2": 3, "3": 2, "4": 5}
    assert all(sum(valeurs.values()) == 240 for valeurs in compte["quarts_par_lecteur"].values())


def test_renvois_et_ensembles_r5():
    fiches = lire(diagnostic.SORTIE)["registre"]
    archives = lire(diagnostic.OUT / "arbitrages.json")["divergences"]
    anciens = lire(diagnostic.OUT.parent / "arbitrages-agy.json")["fiches"]
    assert fiches.keys() == archives.keys()
    assert {fid for fid, f in fiches.items() if f["arbitrage_01"]} == anciens.keys()
    for fid, fiche in fiches.items():
        assert fiche["mesures_01"] == anciens[fid]["differends"]["neon"]["mesures"]
        assert fiche["champs_01"] == anciens[fid]["differends"]["neon"]["champs"]
        assert fiche["validation_humaine"] is None
        assert fiche["arbitrage_02"] == f"../reprise02/arbitrages.json#/divergences/{fid}"
        assert fiche["champs"] == archives[fid]["champs"]
        differences = {m["id"]: m["champs"] for m in fiche["mesures"] if m["champs"]}
        assert differences == {m["id"]: m["champs"] for m in archives[fid]["mesures"]}
        for mesure in archives[fid]["mesures"]:
            r5 = "contraintes_juridiques_r5"
            assert (r5 in mesure["champs"]) == (set(mesure["A"][r5]) != set(mesure["G"][r5]))
    liens = [m["audit_f2"] for f in fiches.values() for m in f["mesures"] if "audit_f2" in m]
    assert len(liens) == len(set(liens)) == 18
    for lien in liens:
        chemin, source = lien.split("#/")
        assert (diagnostic.DOSSIER / chemin).resolve() == diagnostic.AUDIT.resolve()
        assert source in lire(diagnostic.AUDIT)


@pytest.mark.parametrize("nom", ["accord.json", "executions.json", "T.json"])
def test_rejet_archive_modifiee(monkeypatch, nom):
    original = Path.read_bytes

    def lecture(chemin):
        contenu = original(chemin)
        return contenu + b" " if chemin.name == nom else contenu

    monkeypatch.setattr(Path, "read_bytes", lecture)
    with pytest.raises(ValueError, match="Rejeu divergent"):
        diagnostic.rejouer()


def test_refus_avis_manquant_et_fausse_validation():
    lectures, accord, journal, _ = diagnostic.rejouer()
    precedent = lire(diagnostic.OUT.parent / "arbitrages-agy.json")["fiches"]
    audit = lire(diagnostic.AUDIT)
    meta = lire(diagnostic.V3 / "coffre/meta.json")
    fid = next(iter(journal))
    entree = journal.pop(fid)
    with pytest.raises(ValueError, match="incomplet"):
        diagnostic.registre(lectures, accord, journal, precedent, audit, meta)
    journal[fid] = dict(entree, validation_humaine=True)
    with pytest.raises(ValueError, match="Validation humaine"):
        diagnostic.registre(lectures, accord, journal, precedent, audit, meta)
    journal[fid] = entree
    audit.pop(next(iter(audit)))
    with pytest.raises(ValueError, match="Audit F2"):
        diagnostic.registre(lectures, accord, journal, precedent, audit, meta)


def test_publication_sans_ecrasement(monkeypatch):
    contenu = diagnostic.SORTIE.read_bytes()
    monkeypatch.setattr(diagnostic, "diagnostic", lambda: {"lecture": "archive"})
    with pytest.raises(ValueError, match="déjà présent"):
        diagnostic.publier()
    assert diagnostic.SORTIE.read_bytes() == contenu
