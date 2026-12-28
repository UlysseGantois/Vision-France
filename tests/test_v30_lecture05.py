import json
import pytest

from scripts import v30_lecture05 as run
from scripts.v30_gel05 import historiques, LOTS, MODELES


def traces():
    result = {}
    for k in LOTS:
        t = result[k] = dict(contexte=k, lot=k, modele=MODELES[k[0]])
        if k.startswith("G"):
            t.update(code=0, resultat=dict(conversation_id=k, num_turns=1, status="SUCCESS"),
                     etapes=["agent_response", "user_input"])
        else:
            t.update(agent="/root/"+k, fork_turns="none")
    return result


def test_inventaire():
    h = historiques()
    assert len(set(h["axes"]) | set(h["incidents"])) == 17
    assert len(h["historiques"]) == 12


def test_retransmission():
    g, p = b"guide", b"paquet"
    incident = dict(type="rupture_reseau", refus_quota=False, reponse="", texte_partiel=False,
                    preuve="connexion perdue", guide_sha256=run.sha(g),
                    paquet_sha256=run.sha(p), tentative=1)
    assert run.retransmission(incident, g, p)
    for modification in (dict(type="autre"), dict(tentative=2), dict(texte_partiel=True),
                         dict(refus_quota=True), dict(reponse="["), dict(preuve="")):
        assert not run.retransmission(dict(incident, **modification), g, p)
    assert not run.retransmission(incident, p, g)


def test_rejet_essai_reproductible():
    d = run.OUT / "essais"
    trace = run.lire(d / "rejet.json")
    b = (d / "brut-initial.json").read_bytes()
    assert run.sha(b) == trace["reponse_sha256"]
    assert run.sha((d / "guide-initial.md").read_bytes()) == trace["guide_sha256"]
    assert run.individuel(run.lire(d / "fiction.json"), b)["erreurs"] == trace["erreurs"]


@pytest.mark.parametrize("lot,modif", [
    ("A01", {"agent":"/root/A06"}), ("A06", {"fork_turns":"all"}),
    ("G18", {"contexte":"autre"}), ("G18", {"etapes":["user_input", "tool", "agent_response"]}),
    ("G06", {"modele":"autre"}), ("G06", {"code":False}),
])
def test_traces(lot, modif):
    t = traces()
    run.uniques(t, set())
    t[lot].update(modif)
    with pytest.raises(ValueError):
        run.uniques(t, set())


def test_anciens_et_renommage():
    t = traces()
    with pytest.raises(ValueError):
        run.uniques(t, {"G06"})
    t["G01"]["contexte"] = t["G01"]["resultat"]["conversation_id"] = "G18"
    with pytest.raises(ValueError):
        run.uniques(t, set())
    del t["G01"]
    with pytest.raises(ValueError):
        run.uniques(t, set())


def test_flux_tronque_ou_repris():
    ev = [dict(event="init", conversation_id="G06", init=dict(model=MODELES["G"])),
          *(dict(event="step_update", step_update=dict(step_type=x))
            for x in ["user_input", "agent_response"]),
          dict(event="result", result=dict(conversation_id="G06", num_turns=1,
                                           status="SUCCESS", response="  {\n"))]

    def flux(lignes):
        return run.flux(b"\n".join(json.dumps(x).encode() for x in lignes))

    b, t = flux(ev)
    assert b == b"  {\n"
    assert run.individuel({}, b)["erreurs"].keys() == {"lot"}
    for incomplet in [ev[:-1], ev[1:], ev+ev, ev+[dict(event="tool")], ev[::-1],
                      [ev[0],dict(ev[1],conversation_id="autre"),*ev[2:]]]:
        with pytest.raises(ValueError):
            flux(incomplet)
    t.update(code=0, lot="G06")
    for modif in (dict(finished_reason="print_timeout"), dict(num_turns=2), dict(status="ERROR")):
        with pytest.raises(ValueError):
            run.recevable(dict(t, resultat=dict(t["resultat"], **modif)))


def test_diagnostic_seul():
    p = run.lire(run.OUT / "essais/fiction.json")
    b = run.lire(run.OUT / "essais/brut-initial.json")
    mesures = b["Z0"]["mesures"]
    mesures.reverse()
    b["Z0"]["motif_r1"] = ""
    original = run.octets(b)
    assert "lot" in run.individuel(p, original)["erreurs"]
    assert len(run.lisibles(p, original)) == 27
    mesures[1] = mesures[0]
    assert len(run.lisibles(p, run.octets(b))) == 25
    assert not run.lisibles(p, b"{")


def test_porte_double_controle(monkeypatch):
    from scripts import v30_bilan05 as bilan
    h = historiques()
    ids = set(h["axes"]) | set(h["incidents"]) | set(h["historiques"])
    ids.update(f"G06/fictif{i}" for i in range(120-len(ids)))
    c = {k:dict(formes=20, erreurs={}, revues=[]) for k in LOTS}
    avis = {p:{i:dict.fromkeys(bilan.AXES, "recevable") for i in ids} for p in bilan.PASSES}
    for p in avis.values():
        for r in p.values():
            r.update(inconnue=False, motif="Cas fictif vérifié")
        bilan.valider(p, ids)
    assert bilan.synthese(c, avis, h)["comparaison_possible"]
    avis["lecture"]["G06/fictif0"].update(domaine="erreur", inconnue=True)
    r = bilan.synthese(c, avis, h)
    assert r["erreurs_confirmees"]["occurrences"] == 0
    assert r["nouvelles"]["occurrences"] == r["inconnues"]["mesures"] == 1
    assert not r["comparaison_possible"]
    monkeypatch.setattr(bilan, "bilan", lambda _:r)
    with pytest.raises(ValueError, match="suspendue"):
        bilan.comparer("fiction")
    del avis["lecture"]["G06/fictif0"]
    with pytest.raises(ValueError):
        bilan.synthese(c, avis, h)


def test_identites():
    from scripts.v30_bilan05 import identites
    notes = {k:{"f":dict(niveau2=True, motif_n2=k, mesures=[
        dict(id="m", etiquette="F3-L", identite_ou_contrainte=k, preuve="1 > 0")])}
        for k in "AG"}
    assert identites(notes) == {"f":["niveau2", "m"]}
    assert not identites(dict(notes, G=notes["A"]))
