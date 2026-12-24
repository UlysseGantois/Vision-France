"""Contrôles hors réseau des modifications éditoriales et des passages budgétaires."""

from copy import deepcopy
from decimal import Decimal
from hashlib import sha256
from pathlib import Path

import pytest


@pytest.fixture(scope="module")
def edition():
    with pytest.MonkeyPatch.context() as patch:
        patch.syspath_prepend(str(Path(__file__).resolve().parents[1] / "scripts"))
        import aggregate_audit as aggregate
        import audit_deterministe as audit
        import passage_budgetaire as bridge

        yield aggregate, audit, bridge


def test_comparison_uses_stable_theme_ids(edition):
    aggregate, audit, _ = edition
    facts = aggregate.read(audit.OUT / "audit-qualite.json")
    before = deepcopy(facts["comparatif"]["avant"])
    current = facts["comparatif"]["apres"]
    assert before["http"]["total"] == 1291
    assert before["http"]["accessibles"] == 910
    assert before["codes_http"]["403"] == 262
    assert before["codes_http"]["404"] == 27
    assert before["http"]["statuts"]["dns"] == 2
    assert current["http"] == facts["http"]
    assert current["codes_http"] == facts["bilan_liens"]["codes_http"]
    assert len(current["themes"]) == len(before["themes"]) == 18
    assert sum(t["verdict"] == "A_RENFORCER" for t in before["themes"]) == 9
    table = aggregate.comparison_report(facts)
    assert sum(line.startswith("| ") and " · " in line for line in table) == 18
    assert f'| **Total** | **1291** | **{current["http"]["total"]}** |' in table
    assert any(line.startswith("| Autres incidents | 90 (7,0 %) |") for line in table)
    before["themes"].reverse()
    assert aggregate.compare(facts, before)["apres"] == current
    old = next(t for t in before["themes"] if t["verdict"] == "SOLID"
               and t["theme_id"] not in facts["jury"]["themes_reexamines"])
    old["notes"][aggregate.AXES[0]] = 0
    with pytest.raises(ValueError, match="notation initiale"):
        aggregate.compare(facts, before)


def test_limited_repairs_preserve_original_content(edition):
    aggregate, audit, _ = edition
    archive = aggregate.read(audit.OUT / audit.SNAPSHOT / "empreintes.json")
    before = aggregate.read(audit.OUT / audit.SNAPSHOT / "bilan-v1.json")
    reviewed = aggregate.read(audit.OUT / audit.REVIEWED)
    repairs = reviewed["rectifications_liens"]
    revised = set(reviewed["themes_reexamines"])
    adjusted = set(reviewed["themes_reequilibres_sans_nouvel_avis"])
    assert len(revised) == 9 and len(adjusted) == 6 and revised.isdisjoint(adjusted)
    for row in before["themes"]:
        tid = row["theme_id"]
        current = audit.fingerprints(audit.ROOT / "themes" / tid, audit.THEME_FILES)
        assert current == reviewed["themes"][tid]
        if tid in revised:
            assert reviewed["annexes_et_avis"][f"jury/{tid}.json"] != row["jury_sha256"]
            continue
        if row["verdict"] == "SOLID":
            assert reviewed["annexes_et_avis"][f"jury/{tid}.json"] == row["jury_sha256"]
        if tid in adjusted:
            continue
        initial = archive["themes"][tid]
        assert initial["notes/04_critique.md"] == reviewed["themes"][tid]["notes/04_critique.md"]
        if row["verdict"] != "SOLID":
            assert tid not in repairs
            continue
        assert reviewed["annexes_et_avis"][f"jury/{tid}.json"] == row["jury_sha256"]
        replacement = repairs.get(tid)
        assert bool(replacement) == bool(row["urls_mortes"])
        seen = 0
        for file in ("dossier.md", "manifest.json"):
            body = (audit.ROOT / "themes" / tid / file).read_bytes().replace(b"\r\n", b"\n")
            if replacement:
                assert replacement["avant"] in {u["url"] for u in row["urls_mortes"]}
                source, target = (replacement[k].encode() for k in ("avant", "apres"))
                assert source not in body
                seen += body.count(target)
                body = body.replace(target, source)
            assert sha256(body).hexdigest() == initial[file], f"{tid}/{file}"
        assert seen == (replacement["occurrences"] if replacement else 0)


def test_reintroduced_v1_links_are_reported(edition):
    aggregate, audit, _ = edition
    facts = aggregate.read(audit.OUT / "audit-qualite.json")
    dead = {url["url"] for old in facts["comparatif"]["avant"]["themes"] for url in old["urls_mortes"]}
    recurring = facts["comparatif"]["apres"]["liens_v1_reintroduits"]
    assert {item["url"] for item in recurring} == dead.intersection(facts["liens"])
    # Trois réintroductions documentées en Phase -1. Toute autre régression reste bloquante.
    known = {
        "https://program-evaluation.ccomptes.fr/sites/default/files/2026-06/202606_RA2025_WEB.pdf",
        "https://www.sem.admin.ch/dam/sem/de/data/publiservice/berichte/monitoring-asyl/"
        "monitoring-asylsystem-2024.pdf.download.pdf/monitoring-asylsystem-2024-d.pdf",
        "https://www.umweltbundesamt.de/sites/default/files/medien/11850/publikationen/55_2025_cc.pdf",
    }
    assert dead.intersection(facts["liens"]) <= known
    report = aggregate.report(facts)
    assert all(item["url"] in report and item["statut"] == facts["liens"][item["url"]]["statut"]
               for item in recurring)
    assert not any("vertexaisearch" in link for link in facts["liens"])


@pytest.fixture()
def portfolios(edition):
    _, audit, bridge = edition

    def read(name):
        return audit.read_json(audit.OUT / name)

    return audit.build_audit(), read(audit.MACRO), read(audit.SCENARIOS), read(bridge.BRIDGE)


def test_annual_balances_and_borrowing(edition, portfolios):
    _, audit, bridge = edition
    contents = (audit.OUT / "coherence-budgetaire.md").read_text(encoding="utf-8-sig")
    bridge.check(audit.OUT, *portfolios[:3], contents)
    results = bridge.compute(*portfolios)
    assert len(results) == 4
    for result in results.values():
        budget = result["programme"]["budget"]
        assert sum(result["nature"].values()) == budget["depenses"]["central"]
        assert budget["solde_net"]["central"] == -result["besoin"]
        assert result["tension"] >= 0
        assert result["tresorerie"] == result["besoin"] + result["trajectoire"][-1]["hors_solde"]
        assert [row["annee"] for row in result["trajectoire"]] == list(range(2028, 2033))
    # La publication ne suppose plus de différé. Exercer le mécanisme sur un cas explicite.
    inputs = portfolios[3]
    assert all(not row["variation_creances"] for r in results.values() for row in r["trajectoire"])
    policy = dict(next(iter(inputs["programmes"].values())), droits_differes_regime=Decimal("0.04375"))
    claims = bridge.profile(inputs["hypotheses"], policy)
    assert [v["variation_creances"] for v in claims] == [
        Decimal(s) for s in ("0.00875", "0.01575", "0.021", "0.0245", "0.02625")
    ]


def test_erroneous_double_count_or_interest_is_detected(edition, portfolios):
    _, _, bridge = edition
    _, model, scenarios, inputs = portfolios
    first = scenarios["programmes"][0]
    first["calendrier"][0]["dette_pib_pct"] += 1
    with pytest.raises(ValueError, match="dette"):
        bridge.compute(*portfolios)
    first["calendrier"][0]["dette_pib_pct"] -= 1
    vid = first["choix"][0]["variante_id"]
    inputs["ventilation"][vid]["transferts"] += 1
    with pytest.raises(ValueError, match="transferts"):
        bridge.compute(*portfolios)
    inputs["ventilation"][vid]["transferts"] -= 1
    rule = model["corrections"][0]
    active = next(p for p in scenarios["programmes"] if rule["id"] in p["corrections_appliquees"])
    active["corrections_appliquees"].append(rule["id"])
    with pytest.raises(ValueError, match="omise ou répétée"):
        bridge.compute(*portfolios)


def test_crossed_balances_and_category_totals(edition, portfolios):
    _, _, bridge = edition
    audit, model, scenarios, inputs = portfolios
    results = bridge.compute(*portfolios)
    # Les quatre portefeuilles de cette édition emploient chacun une option différente par thème.
    choices = [vid for p in results.values() for vid in p["choix"]]
    assert len(choices) == len(set(choices)) == len(audit["variantes"]) == 72
    for p in results.values():
        reference = p["programme"]["budget"]["solde_net"]
        for level in ("min", "central", "max"):
            assert reference[level] == sum(audit["variantes"][key]["budget"]["solde_net"][level]
                                           for key in p["choix"])
    # Une modification d'une seule borne d'un reclassement doit être rejetée.
    rule = model["corrections"][0]
    rule["delta_recettes"]["min"] += 1
    with pytest.raises(ValueError, match="solde croisé"):
        bridge.compute(*portfolios)
    rule["delta_recettes"]["min"] -= 1
    scenarios["programmes"][0]["choix"][0] = scenarios["programmes"][0]["choix"][1]
    with pytest.raises(ValueError, match="thème répété"):
        bridge.compute(*portfolios)


def test_publication_status_and_jury_seals(edition, monkeypatch):
    aggregate, audit, _ = edition
    facts = aggregate.read(audit.DETERMINISTIC)
    verdict = aggregate.global_review(aggregate.read(audit.OUT / "jury/synthese.json"))["verdict"]
    assert facts["synthese"]["provisoire"] == (verdict != "SOLID")
    assert audit.synthesis() == audit.OUT
    aggregate.verify_inputs(facts)
    # Simuler un avis modifié tout en conservant les dossiers évalués.
    original = aggregate.fingerprints

    def changed(folder, names):
        digests = original(folder, names)
        if "jury/synthese.json" in digests:
            digests["jury/synthese.json"] = "0" * 64
        return digests

    monkeypatch.setattr(aggregate, "fingerprints", changed)
    with pytest.raises(ValueError, match="avis modifiés"):
        aggregate.verify_inputs(facts)


def test_recoverable_advances_and_debt_interests(edition, portfolios):
    _, _, bridge = edition
    _, _, _, doc = portfolios
    params = doc["hypotheses"]
    assert all(not any(p["encours_avance"]) for p in doc["programmes"].values())
    policy = deepcopy(next(iter(doc["programmes"].values())))
    policy["encours_avance"] = [Decimal(x) for x in ("0.10", "0.20", "0.35", "0.505", "0.505")]
    policy["interets_deja_comptes"] = [x * Decimal("0.03") for x in policy["encours_avance"]]
    policy["deficit_cible"] = [Decimal(4)] * 5
    path = bridge.profile(params, policy)
    assert sum(t["hors_solde"] for t in path) == policy["encours_avance"][-1]
    assert path[-1]["hors_solde"] == 0
    assert policy["encours_avance"][-1] == Decimal("0.505")
    for stock, step in zip(policy["encours_avance"], path, strict=True):
        assert step["interets_sectoriels"] == stock * Decimal("0.03")
    assert path[-1]["interets_sectoriels"] == Decimal("0.01515")
    assert path[-1]["sans_effort"] > path[-1]["dette"]
    policy["interets_deja_comptes"][-1] = 0
    excluded = bridge.profile(params, policy)
    assert abs(excluded[-1]["effort"] - path[-1]["effort"] - Decimal("0.01515")) < Decimal("1e-18")
    assert excluded[-1]["dette"] == path[-1]["dette"]
    assert excluded[-1]["sans_effort"] > path[-1]["sans_effort"]
