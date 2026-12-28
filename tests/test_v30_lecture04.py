"""Barrières de la lecture indépendante .04, sur des données fictives."""
from copy import deepcopy
import json

import pytest

from scripts import v30_lecture04 as run


def exercice():
    rep = run.OUT.parent / "preparation04/essais"
    return run.lire(rep / "fiction.json"), run.lire(rep / "codex.json")


def test_gel_et_lots():
    assert run.gel()["lots"] == list(run.LOTS)
    for num in ("01", "06", "18"):
        assert run.entree("A" + num) == run.entree("G" + num)
    with pytest.raises(ValueError):
        run.entree("T06")


@pytest.mark.parametrize("changement", ["tronque", "doublon", "perimetre", "manquante", "ordre"])
def test_syntaxe_et_exhaustivite(changement):
    paquet, notes = exercice()
    if changement == "perimetre":
        notes["autre"] = {}
    if changement == "manquante":
        notes["Z"]["mesures"].pop()
    if changement == "ordre":
        notes["Z"]["mesures"].reverse()
    brut = run.octets(notes)
    if changement == "tronque":
        brut = brut[:-15]
    if changement == "doublon":
        brut = b'{"Z":{},' + brut[1:]
    resultat = run.individuel(paquet, brut)
    assert "lot" in resultat["erreurs"] and not resultat["journal"]


def test_incident_isole_bloque_sans_modifier():
    paquet, notes = exercice()
    notes["Z"]["mesures"][2]["preuves"][0]["ancrage"] = "citation absente"
    source = deepcopy(notes)
    resultat = run.individuel(paquet, run.octets(notes))
    assert set(resultat["erreurs"]) == {"Z-3"}
    assert len(resultat["journal"]) == 4 and notes == source


@pytest.mark.parametrize("champ", ["code", "contexte", "etapes", "status", "num_turns", "finished_reason"])
def test_trace_sans_intervention(champ):
    t = dict(contexte="abc", code=0, etapes=["agent_response", "user_input"],
             resultat=dict(conversation_id="abc", num_turns=1, status="SUCCESS"))
    assert run.contexte("G18", t) == "abc"
    if champ in t:
        t[champ] = {"code": 1, "contexte": "ancien", "etapes": ["tool_call"]}[champ]
    else:
        t["resultat"][champ] = {"status": "FAILED", "num_turns": True,
                                "finished_reason": "print_timeout"}[champ]
    with pytest.raises(ValueError):
        run.contexte("G18", t)


def test_livraison_incomplete_et_reemploi(tmp_path, monkeypatch):
    monkeypatch.setattr(run, "CAMP", tmp_path)
    for dossier, suffixe in (("traces", ".json"), ("bruts", ".txt")):
        (tmp_path / dossier).mkdir()
        for lot in run.LOTS:
            if dossier == "bruts" and lot == "G01":
                continue
            (tmp_path / dossier / (lot+suffixe)).write_bytes(b"test")
    with pytest.raises(ValueError, match="inventaire"):
        run.verifier_six()
    (tmp_path / "bruts/G01.txt").write_bytes(b"test")
    monkeypatch.setattr(run, "relire", lambda _: (None, None, "reutilise"))
    with pytest.raises(ValueError, match="réutilisé"):
        run.verifier_six()


def test_refus_comparaison_sans_cloture(monkeypatch):
    monkeypatch.setattr(run, "etat", lambda: dict(comparaison_possible=False))
    monkeypatch.setattr(run, "projeter", lambda *args: pytest.fail("Projection interdite"))
    with pytest.raises(ValueError, match="suspendue"):
        run.comparer()


def test_import_interdit_message_enrichi(tmp_path):
    p = tmp_path / "input.json"
    guide, paquet = run.entree("G18")
    blocs = [dict(type="text", text=b.decode()) for b in (guide, paquet, b"indice")]
    p.write_text(json.dumps(dict(event="user", message=dict(content=blocs))))
    with pytest.raises(ValueError, match="blocs"):
        run.importer("G18", tmp_path)


def test_historique_codex_refuse():
    with pytest.raises(ValueError, match="Historique"):
        run.contexte("A01", {"fork_turns": "all"})


def test_sensibilite_aux_pieces():
    from scripts.v30_effets04 import pieces
    c = pieces()
    assert len(c) == 18 and sum(v["mesures"] for v in c.values()) == 60
    assert sum(not v["modifiees"] for v in c.values()) == 10
    assert sum(len(v["modifiees"]) for v in c.values()) == 10


def test_progression_bloquee_sans_accord(monkeypatch):
    from scripts.v30_effets04 import progression
    monkeypatch.setattr(run, "etat", lambda: dict(comparaison_possible=False))
    with pytest.raises(ValueError, match="suspendue"):
        progression()


def test_controle_ancien_cas_sans_signalement(monkeypatch):
    c = {lot: dict(journal={}, revues=[]) for lot in run.LOTS}
    c["A01"]["journal"]["P6854b3ed6a-1"] = {"revue": False}
    c["G06"]["revues"].append("autre")
    assert run.requis(c) == {"A01/P6854b3ed6a-1", "G06/autre"}


def test_sensibilite_sur_reference_seule(monkeypatch):
    from scripts.v30_effets04 import progression
    # Aucun accès à la campagne active. Contrôle du zéro sur référence contre elle-même.
    def temoin():
        return ({s: run.lire(run.BASE / f"reprise02/projections/{s}.json") for s in "AG"},
                {"decision": "fiction"})
    monkeypatch.setattr(run, "comparer", temoin)
    diagnostic = progression()
    for valeur in diagnostic["comparaison"].values():
        assert valeur["avant"] == valeur["apres"]
        assert valeur["variation_mae"] == 0
        assert valeur["plage_retrait_une_fiche"] == [0, 0]
    assert diagnostic["comparaison"]["toutes"]["avant"]["mae"] == pytest.approx(273/18)


def test_repertoire_codex_renomme():
    with pytest.raises(ValueError, match="registre"):
        run.contexte("A06", dict(fork_turns="none", contexte="copie"))


@pytest.mark.parametrize("texte", ["pas de conflit F1", "sans conflit F1"])
def test_faux_positif_du_detecteur_fige_sur_une_negation(texte):
    p, notes = exercice()
    m = notes["Z"]["mesures"][0]
    m["motif"] += " " + texte
    c = run.individuel(p, run.octets(notes))
    assert "conflit F1" in c["erreurs"]["Z-1"]


def test_repetition_du_marqueur_fige_et_cardinalite():
    p, notes = exercice()
    notes["Z"]["mesures"][0]["motif"] += " Conclusion identique [R5 mixte]."
    notes["Z"]["mesures"][1]["decisions"].pop()
    c = run.individuel(p, run.octets(notes))
    assert "marqueur" in c["erreurs"]["Z-1"]
    assert "preuve par décision" in c["erreurs"]["Z-2"]


@pytest.mark.parametrize("incident", ["absente", "ouverte", "erreur", "auteur", "avis", "perime"])
def test_barriere_complete(incident, monkeypatch, tmp_path):
    mid = "P999-1"
    cle = "A01/" + mid
    c = {k:dict(journal={}, erreurs={}, revues=[], brut_sha256="hash") for k in run.LOTS}
    c["A01"]["revues"].append(mid)
    if incident == "erreur":
        c["G01"]["erreurs"]["lot"] = "tronqué"
    nom = "azur" if incident == "auteur" else "externe"
    revue = dict(close=incident!="ouverte", motif="contrôle sur pièces", voie="recevable",
                 retrait="sans_objet", domaine="recevable")
    code = run.sha((run.EMPREINTE + cle).encode())[:8]
    run.sceller(tmp_path / "avis" / (nom + ".json"), {code:revue})
    r = dict(revue, contexte="/root/"+nom, brut_sha256="hash")
    if incident == "avis":
        r["motif"] = "autre motif"
    run.sceller(tmp_path / "revues.json", {} if incident == "absente" else {cle:r})
    run.sceller(tmp_path / "controle.json", c)
    run.sceller(tmp_path / "etat.json", {"comparaison_possible": True})
    lecteurs = run.lecteurs()
    monkeypatch.setattr(run, "lecteurs", lambda: lecteurs)
    monkeypatch.setattr(run, "OUT", tmp_path)
    monkeypatch.setattr(run, "controler", lambda *args: None)
    monkeypatch.setattr(run, "preparer", lambda: ())
    monkeypatch.setattr(run, "relire", lambda lot: (None, None, lot))
    monkeypatch.setattr(run, "controles", lambda: c)
    for fonction in ("rapport", "projeter", "budgets"):
        monkeypatch.setattr(run, fonction, lambda *args: pytest.fail("comparaison prématurée"))
    with pytest.raises(ValueError):
        run.comparer()


def test_six_lots_et_bilan_documentaire_reel(monkeypatch):
    from scripts.v30_bilan04 import bilan
    for fonction in ("rapport", "projeter", "budgets", "comparer"):
        monkeypatch.setattr(run, fonction, lambda *args: pytest.fail("Comparaison interdite"))
    b = bilan()
    assert run.octets(b) == (run.OUT / "bilan.json").read_bytes()
    assert not b["comparaison_possible"]
    assert (b["occurrences_controlees"], b["formes_recevables"]) == (120, 116)
    assert (b["examens"], b["avis_favorables"]) == (55, 39)
    assert len(b["cumul_incident_et_reserve"]) == 3 and b["cas_bloquants_distincts"] == 17
    assert b["suivi_11"] == dict(favorables=8, reserves=2, avis_distincts=1)
    assert len(b["cas_documentaires"]) == 12


def test_interdit_deux_lectures_meme_mesure_dans_un_contre_audit():
    from scripts.v30_bilan04 import dossier_aveugle
    index = dict(a="A01/P6854b3ed6a-1", b="G01/P6854b3ed6a-1")
    with pytest.raises(ValueError, match="répétée"):
        dossier_aveugle(index.keys(), index)
