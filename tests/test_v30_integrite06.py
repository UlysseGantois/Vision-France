"""V3-0.6 · Distinguer une alerte nominale et une réutilisation documentée."""
import json

import pytest

from scripts.v30_integrite06 import EDITIONS, _identites, _perimetre, integrite
from scripts.v30_paquets import BASE, sha


def test_alias_distinct_des_identifiants():
    lectures = {
        "04/A01": dict(agent="/root/tilleul", repertoire="un", fork_turns="none"),
        "05/A01": dict(agent="/root/tilleul", repertoire="deux", fork_turns="none"),
    }
    assert _identites(lectures, set()) == {"/root/tilleul": ["04/A01", "05/A01"]}
    with pytest.raises(ValueError, match="réutilisé"):
        _identites(lectures, {"deux"})
    lectures["05/A01"].update(agent="/root/renomme", repertoire="un")
    with pytest.raises(ValueError, match="réutilisé"):
        _identites(lectures, set())


def test_conversation_absente_ou_reutilisee():
    with pytest.raises(ValueError, match="absent"):
        _identites({"04/G01": dict(repertoire="local")}, set())
    with pytest.raises(ValueError, match="réutilisé"):
        _identites({"04/G01": dict(conversation_id="xyz"), "05/G18": dict(conversation_id="xyz")}, set())


@pytest.mark.parametrize("ids", [[], ["x"], ["x", "x"], ["y", "x"], ["x", "z"]])
def test_unites_manquantes_ou_deplacees(ids):
    p = dict(fiches=[dict(id="f", mesures=[dict(id="x"), dict(id="y")])])
    with pytest.raises(ValueError, match="mesure"):
        _perimetre(p, {"f": dict(mesures=[dict(id=m) for m in ids])})
    with pytest.raises(ValueError, match="Fiches"):
        _perimetre(p, {})


def _inventaire():
    return {f: sha(f.read_bytes()) for d, p in EDITIONS.values() for dossier in {d, p}
            for f in (BASE / dossier).rglob("*") if f.is_file()}


def test_rejeu_sans_alterer_les_scelles():
    avant = _inventaire()
    resultat = integrite()
    assert _inventaire() == avant
    assert json.loads(json.dumps(resultat)) == resultat
    assert resultat["publication_autorisee"] is False
    for ed, etat in resultat["editions"].items():
        assert (etat["fiches"], etat["mesures"], etat["sources"]) == (18, 60, 60)
        assert len(etat["lots"]) == 6
        for lecteur in "AG":
            lots = [t for lot, t in etat["lots"].items() if lot.startswith(lecteur)]
            assert sum(t["mesures"] for t in lots) == 60
            assert sum(t["fiches"] for t in lots) == 18
            if ed == "02":
                assert all("conversation_id" not in t and "repertoire" not in t for t in lots)
    incidents = resultat["incidents"]
    assert len(incidents["forme04"]) == 4
    transmission = incidents["transmission04"]
    assert transmission["conversation_ecartee"] != transmission["conversation_retenue"]
    homonymie = incidents["homonymie05"]
    assert homonymie["agent"] == "/root/tilleul"
    assert len(homonymie["revues04"]) == 7
    assert {cle.split("/")[0] for cle in homonymie["revues04"]} == {"A18"}
    assert homonymie["lot"] == "A01"
