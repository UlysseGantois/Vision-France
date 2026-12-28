"""Barrières de la campagne unique. Aucun lancement réseau."""
from copy import deepcopy
import json

import pytest

from scripts import v30_campagne03 as campagne


def test_gel_unique_et_message_aveugle():
    assert campagne.GEL.read_bytes() == campagne.octets(campagne.gel_formel())
    for n in campagne.NUMEROS:
        pieces = campagne.entree(n)
        event = json.loads(campagne.message(*pieces))
        assert event["event"] == "user"
        assert [x["text"].encode() for x in event["message"]["content"]] == list(pieces)
    with pytest.raises(ValueError):
        campagne.entree("12")


def test_six_lots_avant_toute_comparaison(monkeypatch, tmp_path):
    monkeypatch.setattr(campagne, "CAMP", tmp_path)
    for lot in campagne.LOTS:
        for folder, suffix in (("bruts", ".txt"), ("traces", ".json"), ("controle", ".json")):
            if lot == "G06" and folder == "traces":
                continue
            campagne.sauvegarder(tmp_path / folder / (lot + suffix), b"opaque")
    with pytest.raises(ValueError, match="G06 .*incomplète"):
        campagne.prealable()


def test_suspension_avant_calcul(monkeypatch, tmp_path):
    etat = dict(comparaison_possible=False, revues_non_resolues=["X/M"])
    monkeypatch.setattr(campagne, "OUT", tmp_path)
    monkeypatch.setattr(campagne, "etat", lambda: etat)
    monkeypatch.setattr(campagne, "rapport", lambda *args: pytest.fail("Comparaison prématurée"))
    (tmp_path / "etat.json").write_bytes(campagne.octets(etat))
    with pytest.raises(ValueError, match="suspendue"):
        campagne.comparer()


def test_inventaire_et_suspension_reproductibles():
    etat = campagne.etat()
    assert len(etat["lectures"]) == 6 and not etat["erreurs"]
    assert campagne.octets(etat) == (campagne.OUT / "etat.json").read_bytes()
    assert not etat["comparaison_possible"]
    assert "G18/P71688e9ef1-2" in etat["revues_non_resolues"]
    assert not (campagne.OUT / "accord.json").exists()
    assert not (campagne.CAMP / "projections").exists()


def test_trace_valide_mais_brut_modifie(monkeypatch, tmp_path):
    trace = (campagne.CAMP / "traces/A18.json").read_bytes()
    campagne.sauvegarder(tmp_path / "traces/A18.json", trace)
    campagne.sauvegarder(tmp_path / "bruts/A18.txt", b"{}")
    monkeypatch.setattr(campagne, "CAMP", tmp_path)
    with pytest.raises(ValueError, match="trace ou pièces"):
        campagne.verifier_brut("A18")


def test_brut_non_ecrasable(tmp_path):
    cible = tmp_path / "source.txt"
    campagne.sauvegarder(cible, b"brut")
    with pytest.raises(ValueError):
        campagne.sauvegarder(cible, b"autre")
    assert cible.read_bytes() == b"brut"


def test_tiers_hors_import_ordinaire(tmp_path):
    with pytest.raises(ValueError, match="hors campagne"):
        campagne.importer("T18", tmp_path)
    with pytest.raises(ValueError, match="hors campagne"):
        campagne.verifier_brut("T18")


@pytest.mark.parametrize("texte", [
    '{"G18/M": {}, "G18/M": {}}',
    '{"G18/M":{"cloture_sans_modification":false,"cloture_sans_modification":true}}',
])
def test_double_validation_interdite(tmp_path, monkeypatch, texte):
    monkeypatch.setattr(campagne, "OUT", tmp_path)
    (tmp_path / "revues.json").write_text(texte, encoding="utf-8")
    with pytest.raises(ValueError, match="répétée"):
        campagne.lire_revues()


def test_revue_doctrine_et_compression():
    p = dict(version="V3-0.3", theme_id="t", themes=[dict(id="t")], variantes=[dict(id="V")],
             fiches=[dict(id="P", mesures=[dict(id="M", intitule="un droit", precision="non précisé")])])
    m = dict(id="M", etiquette="couvert", contraintes_juridiques_r5=["inconnu"],
             motif="[R5 mixte] Deux voies. Compression.", decisions=[{"V": 4}, {"V": 3, "F2": 1}],
             parts={"V": 4}, champ_manquant="instrument", citation="non précisé")
    notes = {"P": dict(mesures=[m])}
    avant = deepcopy(notes)
    c = campagne.verifier_lot(p, notes)
    assert notes == avant
    assert c["revues"] == ["M"]
    assert c["journal"]["M"]["destinations_invisibles"] == ["F2"]
    assert c["journal"]["M"]["inverse"]["parts"] == {"V": 3, "F2": 1}
    lectures = {"a": (p, notes, c)}
    empreintes = {"a": {"controle": "abc"}}
    ok = {"a/M": dict(cloture_sans_modification=True, motif="Revue effectuée", controle_sha256="abc")}
    for r in ({}, {"a/M": dict(ok["a/M"], controle_sha256="autre")},
              {"a/M": dict(ok["a/M"], cloture_sans_modification=False)}):
        with pytest.raises(ValueError):
            campagne.autoriser_projection(lectures, empreintes, r)
    campagne.autoriser_projection(lectures, empreintes, ok)
    m["parts"] = {"V": 3, "F2": 1}
    c = campagne.verifier_lot(p, notes)
    assert "M" in c["erreurs"]
    with pytest.raises(ValueError, match="Erreur de lecture"):
        campagne.autoriser_projection({"a": (p, notes, c)}, empreintes, ok)
