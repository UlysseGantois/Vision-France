"""Rejeu de bout en bout, sans production de notes ni modification du corpus."""
from scripts.v30_paquets import BASE, ROOT, lire, octets, sha
from scripts.v30_pilote import OUT, livrables


def test_rejeu_sans_derive():
    for path, obj in livrables():
        assert path.read_bytes() == octets(obj), path


def test_exhaustivite_et_separation():
    gel = lire(BASE / "partition_gelee_v3.json")
    meta = lire(BASE / "coffre/meta.json")
    plan = lire(BASE / "coffre/tirage.json")
    clefs = {m["theme_id"] + "::" + m["acteur_id"] for m in meta.values()}
    assert clefs == {k for k, lot in gel["assignments"].items()
                     if lot == "decouverte" and k[:2] in {"01", "06", "18"}}
    assert set(lire(BASE / "coffre/verification.json")) == clefs
    temoins = lire(BASE / "coffre/etalonnage.json")["controles_r1"]
    assert set(temoins) == {k for k, lot in gel["assignments"].items() if lot == "cas_temoins"}
    assert all(t["budget_transferable"] is None for t in temoins.values())
    assert sorted(meta) == plan["doubles"]
    for strate in plan["strates"].values():
        n = len(strate["ordre"])
        assert len(strate["aleatoire"]) * 5 >= n
        assert strate["retenus"] == strate["ordre"]
    assert set(p.name for p in (BASE / "aveugle").iterdir()) == {"guide.md", "01.json", "06.json", "18.json"}
    for paquet in (BASE / "aveugle").glob("*.json"):
        for fiche in lire(paquet)["fiches"]:
            assert set(fiche) == {"id", "mesures"}
            assert all(set(m) == {"id", "intitule", "source"} for m in fiche["mesures"])


def test_reserves_et_porte_bloquee_avant_reprise():
    decision = lire(OUT / "decision-initiale.json")
    plan = lire(ROOT / decision["plan"])
    assert decision["r4"]["statut"] == "BLOQUEE"
    assert decision["r4"]["paires_conformes"] == 0
    assert all(decision["r4"][k] is None for k in (
        "accord_brut_pct", "kappa_cohen", "mae_masses_pts", "biais_par_strate", "desaccords_bloquants"))
    assert not any((plan["approuve"], plan["autorise_v3_1"], plan["ajouts_autorises"],
                    decision["go_v3_1"], decision["validation_externe_ouverte"]))
    protocole = lire(ROOT / "politique/protocole_v3.json")
    assert [t["theme_id"] for t in plan["themes"]] == plan["perimetre"] == (
        protocole["separation_plans_v3"]["plan_pilote_v3_1"]["perimetre"])
    controle = lire(ROOT / decision["prerequis"]["preuve_consolidation"])
    for path, empreinte in controle["pieces_sha256"].items():
        assert sha((ROOT / "synthese" / path).read_bytes().replace(b"\r\n", b"\n")) == empreinte


def test_accord_exploratoire_et_tiers():
    avis = lire(OUT / "arbitrages.json")
    rapport = lire(OUT / "accord-exploratoire.json")
    assert rapport["global"]["etiquettes"]["accords"] == 57
    assert rapport["global"]["r1"]["accords"] == 18
    assert rapport["sensibilite_2027"]["n_mesures"] == 52
    assert len(rapport["desaccords"]) == 6
    assert set(rapport["tiers_requis"]) <= avis.keys()
    assert all(p["validation_humaine"] is None for p in avis.values())
    assert sum("niveau2" in p["divergence_supplementaire_tiers"] for p in avis.values()) == 2
    assert len(lire(OUT / "executions.json")["executions"]) == 9


def test_controle_documentaire_distinct_des_notes():
    f2 = lire(BASE / "coffre/justificatifs-f2.json")
    controles = lire(BASE / "coffre/controle-f2.json")
    sources = lire(BASE / "coffre/sources.json")
    assert f2.keys() == controles.keys()
    for sid, revue in controles.items():
        assert revue["mesure_id"] == sources[sid]["mesure_id"]
        assert revue["url"] == sources[sid]["url_primaire"]
        assert revue["statut_documentaire"] in {"comblee", "partiellement_comblee", "non_comblee"}
        assert all(p["champ"] == revue["champ"] for p in f2[sid].values())
