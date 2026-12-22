"""Contrôles du corpus local, des conventions de consolidation et des interactions."""

import asyncio
import json
import os
import socket
import sys
from decimal import Decimal
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace

import pytest
from streamlit.testing.v1 import AppTest, local_script_runner

from app import charts
from app.data_loader import DOCUMENTS, ROOT, load_data, read
from app.documents import exports, markdown, number, sections
from app.engine import (
    CONFLICT, FLOWS, IMPACT, KINDS, LEVELS, TENSION, Engine, budget, choices,
)


@pytest.fixture(scope="module")
def data():
    return load_data()


@pytest.fixture(scope="module")
def engine(data):
    return Engine(data.manifests, data.matrix, data.model)


def test_corpus(data, engine):
    assert [t[:2] for t in data.themes] == [f"{i:02}" for i in range(1, 19)]
    assert len(data.manifests) == 18 and len(engine.variants) == 72
    for tid, manifest in data.manifests.items():
        assert tid == manifest["theme_id"]
        assert len(manifest["variantes"]) == 4
        assert len(sections(data.dossier(tid))) > 1
    assert data.matrix and data.model
    assert len(data.programs) == 4
    for name in DOCUMENTS[:2]:
        assert data.document(name).strip()
    assert isinstance(data.document(DOCUMENTS[2]), str)
    assert isinstance(data.review, dict)
    assert {row["id"] for row in data.matrix["dependances_bloquantes"]} == {
        f"D{i + 1:03}" for i in range(len(engine.required))
    }


@pytest.fixture
def scratch():
    with TemporaryDirectory() as folder:
        yield Path(folder)


def test_cache_mtime_and_optional_files(scratch):
    path = scratch / "themes"
    path.mkdir()
    taxonomy = path / "taxonomy.json"
    taxonomy.write_text('{"themes": []}', encoding="utf-8")
    catalog = load_data(scratch)
    assert catalog.review == {} and catalog.document(DOCUMENTS[2]) == ""
    before = taxonomy.stat().st_mtime_ns
    taxonomy.write_text('{"themes": {}}', encoding="utf-8")
    os.utime(taxonomy, ns=(before, before + 2_000_000_000))
    assert read(taxonomy)["themes"] == {}


def test_published_takes_priority_over_draft(scratch):
    (scratch / "themes").mkdir()
    (scratch / "themes/taxonomy.json").write_text('{"themes":[]}', encoding="utf-8")
    published = scratch / "synthese"
    published.mkdir()
    run = "logs/.steps/synthese/run-test"
    draft = scratch / run / "final"
    draft.mkdir(parents=True)
    (published / "_resume.md").write_text(f"Actif `{run}`", encoding="utf-8")
    for name in ("matrice-dependances.json", "modele-macro.json", "scenarios-globaux.json"):
        (draft / name).write_text('{"source":"test"}', encoding="utf-8")
    assert load_data(scratch).draft
    (published / "modele-macro.json").write_text('{"source":"publié"}', encoding="utf-8")
    live = load_data(scratch)
    assert not live.draft and live.model["source"] == "publié" and not live.matrix


def test_cross_bounds_with_negative_receipts():
    d = dict(min=1, central=3, max=6)
    r = dict(min=-4, central=-2, max=2)
    assert budget(d, r)["solde_net"] == {"min": -10, "central": -5, "max": 1}
    with pytest.raises(ValueError):
        budget(d, dict(min=4, central=3, max=5))


@pytest.mark.parametrize("index", range(4))
def test_reference_program(data, engine, index):
    program = data.programs[index]
    selection = choices(program)
    assert selection.keys() == data.themes.keys()
    result = engine.calculate(selection)
    assert not result.alerts[CONFLICT]
    assert [r["id"] for r in result.corrections] == program["corrections_appliquees"]
    assert result.adjusted == program["budget"]
    expected = [r for r in data.model["corrections"] if r["id"] in program["corrections_appliquees"]]
    # Le JSON consolidé donne les montants ajustés et les ID, pas les flux bruts.
    for flow in FLOWS:
        for level in LEVELS:
            delta = sum(r["delta_" + flow][level] for r in expected)
            assert result.raw[flow][level] == program["budget"][flow][level] - delta
            for motive in ("perimetre_sec", "deja_vote", "double_compte"):
                assert sum(r["delta_" + flow][level] for r in result.corrections if r["motif"] == motive) == sum(
                    r["delta_" + flow][level] for r in expected if r["motif"] == motive
                )
    for level, other in zip(LEVELS, reversed(LEVELS)):
        receipts = sum(engine.variants[v][IMPACT]["recettes_" + level] for v in selection.values())
        costs = sum(engine.variants[v][IMPACT]["depenses_" + other] for v in selection.values())
        assert result.raw["solde_net"][level] == receipts - costs
    assert sum(result.spending.values()) == result.raw["depenses"]["central"]
    assert set(result.spending) == {v[IMPACT]["type_depense"] for v in engine.variants.values()}
    assert "mixte" in result.spending
    assert {m["origine"].split()[0] for a in result.alerts[TENSION] for m in a["motifs"]
            if "sous conditions" in m["origine"]} == {c["id"] for c in program["conditions_suspensives"]}
    as_json, as_md = exports(selection, engine.variants, result, data.source)
    obj = json.loads(as_json.decode("utf-8"), parse_float=Decimal)
    assert obj["budget_ajuste"] == program["budget"] and choices(obj) == selection
    assert "Dépenses" in as_md.decode("utf-8")
    assert all(v in as_md.decode("utf-8") for v in selection.values())
    for fig in (charts.gauge(result), charts.budget_table(result, True), charts.spending(result.spending)):
        assert json.loads(fig.to_json())["data"]


def test_hard_pair_and_deduplication(data):
    # La matrice de travail n'a que des conflits souples. Durcir une copie, jamais la source.
    row = {**data.matrix["conflits"][0], "severite": "bloquant"}
    selection = {row["theme_" + key]: row["variante_" + key] for key in ("a", "b")}
    matrix = {**data.matrix, "conflits": [row, row]}
    engine = Engine(data.manifests, matrix, {})
    red = engine.alerts(selection)[CONFLICT]
    matches = [a for a in red if a["themes"] == sorted(selection)]
    assert len(matches) == 1
    assert len([r for r in matches[0]["motifs"] if "Matrice" in r["origine"]]) == 1
    assert not any(e.active({row["theme_a"]: row["variante_a"]}) for e in engine.edges if e.kind == CONFLICT)


def test_blocking_dependency(data, engine):
    selection = choices(data.programs[0])
    dep = next(e for e in engine.required if e.active(selection))
    classification = dict(id=dep.origin[:4], compatibles=[], sous_conditions=[],
                          incompatibles=engine.options[dep.right], justification="Test explicite")
    changed = Engine(data.manifests, {"dependances_bloquantes": [classification]}, {})
    assert any("incompatible" in m["origine"] for alert in changed.alerts(selection)[CONFLICT]
               for m in alert["motifs"])
    del selection[dep.right]
    assert any(m["origine"] == dep.origin for a in engine.alerts(selection)[CONFLICT] for m in a["motifs"])


def test_double_count_requires_all_variants(data):
    selected = choices(data.programs[0])
    pair = list(selected.values())[:2]
    correction = dict(id="TEST", motif="double_compte", variantes_requises=pair, justification="Test",
                      delta_depenses=dict.fromkeys(LEVELS, Decimal("-0.4")),
                      delta_recettes=dict.fromkeys(LEVELS, Decimal("-0.1")))
    engine = Engine(data.manifests, {}, {"corrections": [correction]})
    r = engine.calculate(selected)
    assert r.corrections == [correction]
    assert r.net_change("double_compte") == Decimal("0.3")
    for level in LEVELS:
        assert r.adjusted["solde_net"][level] == r.raw["solde_net"][level] + Decimal("0.3")
    del selected[engine.owner[pair[1]]]
    assert not engine.calculate(selected).corrections


def test_all_selections_and_resources(data, engine):
    for index in range(4):
        selected = {t: ids[index] for t, ids in engine.options.items()}
        result = engine.calculate(selected)
        resources = [a["ressource"] for a in result.alerts[TENSION] if a["ressource"]]
        expected = {g["ressource"] for g in data.matrix["goulots_ressources"]
                    if len(set(selected.values()).intersection(g["variantes_concernees"])) >= 2}
        assert set(resources) == expected and len(resources) == len(expected)
        assert set(result.alerts) == set(KINDS)
    with pytest.raises(ValueError):
        engine.calculate({"theme-hors-corpus": "inconnue"})


def test_markdown_preserves_tables_and_formulas():
    text = "# Titre\n\n## Diagnostic\n| Prix |\n|---|\n| 12 $ |\n### Détail\n~~~\n## code\n~~~\n## Suite\nFin"
    parts = sections(text)
    assert [p[0] for p in parts] == ["Préambule", "Diagnostic", "Suite"]
    assert "| 12 \\$ |" in markdown(parts[1][1])
    assert markdown(r"5 $ et $10, \$, $x+y$ et $$E=mc^2$$") == r"5 \$ et \$10, \$, $x+y$ et $$E=mc^2$$"


@pytest.fixture
def app(monkeypatch):
    # Sous Windows, le socketpair d'asyncio attend indéfiniment si le bac à sable
    # refuse même le bouclage local. AppTest synchrone ne fait aucune E/S réseau.
    if sys.platform == "win32":
        with socket.socket() as probe:
            probe.settimeout(0.25)
            if probe.connect_ex(("127.0.0.1", 8501)) == 10013:
                monkeypatch.setattr(local_script_runner, "asyncio",
                                    SimpleNamespace(new_event_loop=asyncio.BaseEventLoop))
    at = AppTest.from_file(str(ROOT / "app/streamlit_app.py"), default_timeout=30).run()
    assert not at.exception and not at.error
    return at


def go_to(at, tab):
    at.session_state["workspace"] = at.tabs[tab].label
    at.run()
    assert not at.exception and not at.error


def test_explorer_and_reader(app, data):
    assert len(app.tabs) == 4
    for tid in data.themes:
        app.selectbox(key="theme").select(tid).run()
        assert not app.exception and not app.error
        assert app.header[0].value == data.labels[tid]
        assert app.metric and app.selectbox(key=f"toc_{tid}").options
    app.selectbox(key=f"toc_{tid}").select(1).run()
    assert not app.exception and not app.error
    assert any(part.label == sections(data.dossier(tid))[1][0] for part in app.expander)


def test_configurator_interactions(app, data):
    go_to(app, 1)
    assert len([w for w in app.selectbox if w.key.startswith("choice_")]) == 18
    for i, p in enumerate(data.programs):
        app.selectbox(key="preset").select_index(i).run()
        assert not app.exception and not app.error
        assert all(app.selectbox(key=f"choice_{t}").value == v for t, v in choices(p).items())
        assert app.metric[1].value == "0"
        assert app.metric[5].value == number(p["budget"]["solde_net"]["central"], True)
        assert len(app.get("plotly_chart")) >= 2
    tid = next(iter(data.themes))
    key = f"choice_{tid}"
    prior = app.selectbox(key=key).value
    changed = next(v["id"] for v in data.manifests[tid]["variantes"] if v["id"] != prior)
    app.selectbox(key=key).select(changed).run()
    assert not app.exception and not app.error and app.selectbox(key="preset").value is None
    go_to(app, 0)
    go_to(app, 1)
    assert app.selectbox(key=key).value == changed
    app.button(key="reset").click().run()
    assert not app.exception and not app.error
    assert all(app.selectbox(key=f"choice_{t}").value is None for t in data.themes)
    assert app.metric[0].value == "0 / 18"


def test_comparison_and_network(app):
    go_to(app, 2)
    assert len(app.get("plotly_chart")) == 2
    app.session_state["calendar"] = True
    app.session_state["compare_passage_sec_tresorerie"] = True
    app.session_state["scenarios-globaux.md"] = True
    app.session_state["coherence-budgetaire.md"] = True
    app.run()
    assert not app.exception and not app.error
    assert len(app.table) >= 5
    assert all(app.selectbox(key=f"toc_{doc[:-3]}").options for doc in DOCUMENTS[:2])
    go_to(app, 3)
    total = len(app.dataframe[0].value)
    app.selectbox(key="highlight").select_index(0).run()
    app.selectbox(key="focus").select_index(0).run()
    app.toggle(key="active_only").set_value(True).run()
    assert not app.exception and not app.error
    assert 0 < len(app.dataframe[0].value) < total
    assert set(app.dataframe[0].value["Actif"]) == {"Oui"}


def test_extra_spending_categories(data):
    # Le catalogue peut évoluer sans rendre le graphique dépendant d'un enum figé.
    custom = {}
    selected = {}
    for tid, kind in zip(data.manifests, ("neutre", "transfert", "nouvelle_categorie")):
        variant = data.manifests[tid]["variantes"][0]
        changed = {**variant, IMPACT: {**variant[IMPACT], "type_depense": kind},
                   "dependances_entrantes": [], "effets_de_bord_sortants": []}
        custom[tid] = {"variantes": [changed]}
        selected[tid] = variant["id"]
    result = Engine(custom, {}, {}).calculate(selected)
    assert set(result.spending) == {"neutre", "transfert", "nouvelle_categorie"}
    assert len(charts.spending(result.spending).data[0].x) == 3
