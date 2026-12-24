"""Vérification hors réseau du contrôle des sources et de l'agrégation éditoriale."""

import errno
import io
import json
import socket
from tempfile import TemporaryDirectory
from pathlib import Path
from types import SimpleNamespace
from urllib.error import HTTPError, URLError
from unittest.mock import Mock

import pytest


@pytest.fixture(scope="module")
def modules():
    # Les scripts utilisent les imports directs de leur répertoire lors de leur exécution CLI.
    with pytest.MonkeyPatch.context() as patch:
        patch.syspath_prepend(str(Path(__file__).resolve().parents[1] / "scripts"))
        import audit_deterministe
        import aggregate_audit

        yield audit_deterministe, aggregate_audit


@pytest.fixture
def audit(modules, monkeypatch):
    audit, _ = modules

    def forbidden(*args, **kwargs):
        pytest.fail("Aucune requête DNS ou HTTP réelle n'est autorisée")

    monkeypatch.setattr(audit.socket, "getaddrinfo", forbidden)
    monkeypatch.setattr(audit, "build_opener", forbidden)
    return audit


@pytest.fixture
def opener(audit, monkeypatch):
    monkeypatch.setattr(
        audit.socket, "getaddrinfo",
        lambda *args, **kwargs: [
            (socket.AF_INET, socket.SOCK_STREAM, 6, "", ("8.8.8.8", 443)),
        ],
    )
    opener = Mock()
    monkeypatch.setattr(audit, "build_opener", lambda *args: opener)
    return opener


def response(code):
    if code >= 300:
        return HTTPError("https://example.org/report", code, "HTTP", {}, io.BytesIO())
    context = Mock()
    context.__enter__ = Mock(return_value=Mock(status=code))
    context.__exit__ = Mock(return_value=False)
    return context


@pytest.mark.parametrize(
    ("codes", "statut", "method"),
    [
        ([200], "2xx", "HEAD"),
        ([204], "2xx", "HEAD"),
        ([301], "3xx", "HEAD"),
        ([403, 403], "acces_bloque", "GET"),
        ([404, 404], "introuvable", "GET"),
        ([405, 206], "2xx", "GET"),
        ([501, 200], "2xx", "GET"),
        ([403, 200], "2xx", "GET"),
        ([429], "acces_bloque", "HEAD"),
        ([410], "introuvable", "HEAD"),
        ([503], "erreur_http", "HEAD"),
    ],
)
def test_http_responses(audit, opener, codes, statut, method):
    opener.open.side_effect = [response(code) for code in codes]
    assert audit.probe("https://example.org/report", 2) == {
        "statut": statut, "http": codes[-1], "methode": method,
    }
    requests = [call.args[0] for call in opener.open.call_args_list]
    assert [request.get_method() for request in requests] == (
        ["HEAD", "GET"] if len(codes) == 2 else ["HEAD"]
    )
    assert all(call.kwargs["timeout"] == 2 for call in opener.open.call_args_list)
    if method == "GET":
        assert requests[-1].get_header("Range") == "bytes=0-1023"


@pytest.mark.parametrize(
    ("error", "statut"),
    [
        (socket.gaierror(socket.EAI_NONAME, "DNS"), "dns"),
        (TimeoutError("timeout"), "timeout"),
        (PermissionError(errno.EACCES, "accès refusé"), "reseau_interdit"),
        (PermissionError(errno.EPERM, "accès refusé"), "reseau_interdit"),
    ],
)
def test_dns_errors(audit, monkeypatch, error, statut):
    monkeypatch.setattr(audit.socket, "getaddrinfo", Mock(side_effect=error))
    assert audit.probe("https://example.org/report", 2)["statut"] == statut


@pytest.mark.parametrize(
    ("error", "statut"),
    [
        (TimeoutError("timeout"), "timeout"),
        (PermissionError(errno.EACCES, "refus"), "reseau_interdit"),
    ],
)
def test_wrapped_http_errors(audit, opener, error, statut):
    opener.open.side_effect = URLError(error)
    assert audit.probe("https://example.org/report", 2)["statut"] == statut


def test_private_address_and_invalid_url(audit, monkeypatch):
    monkeypatch.setattr(
        audit.socket, "getaddrinfo",
        lambda *args, **kwargs: [
            (socket.AF_INET, socket.SOCK_STREAM, 6, "", ("127.0.0.1", 443)),
        ],
    )
    assert audit.probe("https://example.org/report", 2)["statut"] == "non_controle"
    assert audit.probe("https://user@example.org/report", 2)["statut"] == "url_invalide"
    assert audit.probe("file:///etc/passwd", 2)["statut"] == "url_invalide"


def test_markdown_extraction(audit):
    assert list(audit.extract("**https://example.org/doc.**")) == ["https://example.org/doc"]
    text = (
        "[rapport](https://example.org/rapport_(2026)#chapitre) "
        "<https://example.org/document> "
        "https://example.org/annexe?a=1&amp;b=2. "
        "**https://example.org/autre#section** "
        "« https://example.org/statistiques »"
    )
    assert list(audit.extract(text)) == [
        "https://example.org/rapport_(2026)#chapitre",
        "https://example.org/document",
        "https://example.org/annexe?a=1&b=2",
        "https://example.org/autre#section",
        "https://example.org/statistiques",
    ]


def test_invalid_ipv6_reference_does_not_stop_the_batch(audit):
    bad = "https://[example.invalid/resource"
    assert audit.check_urls([bad])[bad]["statut"] == "url_invalide"


def test_fragment_deduplication(audit, monkeypatch):
    good = "https://example.org/report"
    redirected = "https://example.org/redirect"
    forbidden = "https://example.net/private"
    missing = "https://example.net/missing"
    links = [good + "#a", good + "#b", redirected, forbidden, missing, missing]
    statuses = {good: "2xx", redirected: "3xx", forbidden: "acces_bloque", missing: "introuvable"}
    probe = Mock(side_effect=lambda url, timeout: {"statut": statuses[url]})
    monkeypatch.setattr(audit, "probe", probe)
    results = audit.check_urls(links, workers=2, timeout=1)
    assert sorted(call.args[0] for call in probe.call_args_list) == sorted(statuses)
    assert audit.summary(links, results) == {
        "total": 4, "controles": 4, "accessibles": 2, "taux": 0.5,
        "statuts": {statut: 1 for statut in statuses.values()},
    }


@pytest.mark.parametrize("statut", ["non_controle", "reseau_interdit"])
def test_partial_or_missing_measurement(audit, modules, statut):
    _, aggregate = modules
    urls = ["https://example.org/ok", "https://example.org/unknown"]
    summary = audit.summary(urls, {urls[0]: {"statut": "2xx"}, urls[1]: {"statut": statut}})
    assert summary["controles"] == 1
    assert summary["accessibles"] == 1
    assert summary["taux"] is None
    assert aggregate.rate(summary) == "n.m."
    assert audit.summary([], {})["taux"] is None


def test_run_validation_failure_prevents_writing(audit, monkeypatch):
    validator = Mock(return_value=SimpleNamespace(returncode=1, stdout="Échec strict", stderr=""))
    build = Mock()
    write = Mock()
    monkeypatch.setattr(audit.subprocess, "run", validator)
    monkeypatch.setattr(audit, "build_audit", build)
    monkeypatch.setattr(audit, "atomic_write", write)
    with pytest.raises(ValueError, match="Échec strict"):
        audit.run(workers=1, timeout=1)
    assert "--strict-all" in validator.call_args.args[0]
    build.assert_not_called()
    write.assert_not_called()


def test_run_writes_unmeasured_results(audit, monkeypatch):
    links = ["https://example.org/report#a", "https://example.org/report#b"]
    monkeypatch.setattr(
        audit.subprocess, "run",
        Mock(return_value=SimpleNamespace(returncode=0, stdout="OK", stderr="")),
    )
    monkeypatch.setattr(audit, "build_audit", lambda: {
        "themes": ["01-test"], "references_sans_url": [],
    })
    monkeypatch.setattr(audit, "check_scenarios", lambda *args: {"programmes": []})
    monkeypatch.setattr(audit, "inspect_theme", lambda tid: {"theme_id": tid, "urls": links})
    monkeypatch.setattr(audit, "probe", lambda *args: {"statut": "reseau_interdit"})
    write = Mock()
    monkeypatch.setattr(audit, "atomic_write", write)
    facts = audit.run(workers=1, timeout=1)
    write.assert_called_once()
    path, content = write.call_args.args
    assert path == audit.DETERMINISTIC
    assert facts == json.loads(content)
    assert facts["validation"]["strict_all"] is True
    assert facts["http"]["total"] == 1
    assert facts["http"]["controles"] == 0
    assert facts["http"]["taux"] is None
    assert facts["themes"][0]["http"] == facts["http"]


def jury(aggregate, grades, verdict, tid="01-test"):
    return {
        "theme_id": tid, "modele": "gpt-6.3-astra", "effort": "xhigh",
        "axes": {
            axe: {"note": grade, "justification": "Argument contextualisé, étayé par le dossier et discuté dans la critique."}
            for axe, grade in zip(aggregate.AXES, grades)
        },
        "defauts_majeurs": ["Premier défaut", "Deuxième défaut", "Troisième défaut"],
        "verdict": verdict,
    }


@pytest.mark.parametrize(
    ("grades", "verdict", "average"),
    [
        ([4, 4, 4, 4, 4], "SOLID", 4),
        ([5, 5, 4, 3, 3], "SOLID", 4),
        ([5, 5, 5, 5, 2], "A_RENFORCER", 4.4),
        ([3, 3, 3, 3, 2], "A_RENFORCER", 2.8),
        ([2, 2, 2, 3, 3], "A_REFAIRE", 2.4),
        ([5, 5, 5, 5, 1], "A_REFAIRE", 4.2),
        ([0, 0, 0, 0, 0], "A_REFAIRE", 0),
        ([5, 5, 5, 5, 5], "SOLID", 5),
    ],
)
def test_verdict_boundaries(modules, grades, verdict, average):
    _, aggregate = modules
    row = jury(aggregate, grades, verdict)
    assert aggregate.review(row, row["theme_id"])["moyenne"] == average
    row["verdict"] = next(other for other in aggregate.VERDICTS if other != verdict)
    with pytest.raises(ValueError):
        aggregate.review(row, row["theme_id"])


@pytest.mark.parametrize("grade", [-1, 6, 3.5, True])
def test_invalid_grade(modules, grade):
    _, aggregate = modules
    row = jury(aggregate, [grade, 4, 4, 4, 4], "SOLID")
    with pytest.raises(ValueError):
        aggregate.review(row, row["theme_id"])


def test_existing_audit_results(modules):
    audit, aggregate = modules
    taxonomy = aggregate.read(audit.ROOT / "themes/taxonomy.json")["themes"]
    theme_ids = [t["id"] for t in taxonomy]
    assert audit.DETERMINISTIC.exists() and all(
        (audit.OUT / "jury" / f"{tid}.json").exists() for tid in theme_ids
    )
    facts = aggregate.assemble()
    assert len(facts["themes"]) == len(facts["classement"]) == 18
    assert [t["theme_id"] for t in facts["themes"]] == theme_ids
    assert set(facts["classement"]) == set(theme_ids)
    assert facts["validation"]["strict_all"] is True
    assert all(t["variantes"] == 4 for t in facts["themes"])
    assert all(0 <= t["moyenne"] <= 5 for t in facts["themes"])
    means = {t["theme_id"]: t["moyenne"] for t in facts["themes"]}
    assert facts["classement"] == sorted(theme_ids, key=lambda tid: (means[tid], tid))
    all_urls = [url for t in facts["themes"] for url in t["urls"]]
    assert audit.summary(all_urls, facts["liens"]) == facts["http"]
    for theme in facts["themes"]:
        assert audit.summary(theme["urls"], facts["liens"]) == theme["http"]
        assert len(theme["pieces_sha256"]) == 3
    programs = facts["synthese"]["programmes"]
    assert len(programs) == 4
    assert all(p["themes"] == 18 and p["conflits_bloquants"] == 0 for p in programs)
    report = aggregate.report(facts)
    assert report == (audit.OUT / "rapport-audit.md").read_text(encoding="utf-8")
    assert facts == aggregate.read(audit.OUT / "audit-qualite.json")
    for tid in theme_ids:
        assert f"jury/{tid}.json" in report
    for program in programs:
        assert program["nom"] in report


def test_scenario_revalidation(modules):
    audit, _ = modules
    directory = audit.synthesis()
    assert all((directory / f).is_file() for f in audit.SYNTHESIS_FILES)
    result = audit.check_scenarios(audit.build_audit(), directory)
    assert len(result["programmes"]) == 4
    assert all(p["themes"] == 18 and p["conflits_bloquants"] == 0 for p in result["programmes"])


def test_snapshot_is_complete_without_local_files(modules):
    audit, aggregate = modules
    snapshot = audit.OUT / audit.SNAPSHOT
    assert audit.fingerprints(snapshot, audit.SYNTHESIS_FILES) == aggregate.read(snapshot / "empreintes.json")["synthese"]
    with TemporaryDirectory() as tmp:
        public = Path(tmp) / "synthese"
        fallback = public / audit.SNAPSHOT
        fallback.mkdir(parents=True)
        (public / "_resume.md").write_text("`logs/.steps/synthese/run-missing`")
        for file in audit.SYNTHESIS_FILES:
            (fallback / file).touch()
        (public / audit.MATRIX).touch()
        assert audit.synthesis(Path(tmp)) == fallback
        for file in audit.SYNTHESIS_FILES:
            (public / file).touch()
        assert audit.synthesis(Path(tmp)) == public


def test_new_files_require_editorial_review(modules):
    audit, aggregate = modules
    facts = aggregate.read(audit.DETERMINISTIC)
    facts["themes"][0]["pieces_sha256"]["manifest.json"] = "0" * 64
    with pytest.raises(ValueError, match="modifiées"):
        aggregate.verify_inputs(facts)
    facts["synthese"]["pieces_sha256"][audit.MATRIX] = "0" * 64
    with pytest.raises(ValueError, match="Synthèse modifiée"):
        aggregate.verify_inputs(facts)


def test_editorial_fields_cannot_override_observations(modules):
    _, aggregate = modules
    row = jury(aggregate, [4, 4, 4, 4, 4], "SOLID")
    row["http"] = {"taux": 1}
    with pytest.raises(ValueError, match="champs"):
        aggregate.review(row, row["theme_id"])
    with pytest.raises(ValueError, match="incomplet"):
        aggregate.global_review({"modele": row["modele"], "effort": row["effort"], "constats": [{"titre": "X"}]})


def test_dns_outage_does_not_count_as_http(modules):
    audit, _ = modules
    responses = {"https://example.test/a": {"statut": "dns"}, "https://example.test/b": {"statut": "timeout"}}
    totals = audit.summary(responses, responses)
    assert totals["controles"] == 0
    assert totals["taux"] is None


def test_link_breakdown_separates_blocked_and_unconfirmed_failures(modules):
    audit, aggregate = modules
    results = {f"https://example.org/{code}": {"http": code, "statut": audit.status(code)}
               for code in (200, 302, 401, 403, 429, 404, 410, 503)}
    for key in ("dns", "timeout", "tls", "connexion"):
        results[f"https://example.org/{key}"] = {"statut": key}
    urls = [*results, "https://example.org/404#page=1", "https://example.org/404#page=2"]
    review = aggregate.link_review(urls, results, audit.summary(urls, results))
    assert review["codes_http"]["403"] == 1
    assert sum(review["codes_http"].values()) == 8
    assert review["repartition"] == {
        "ok": {"nombre": 2, "taux": 2 / 12}, "acces_bloque": {"nombre": 3, "taux": 3 / 12},
        "morts": {"nombre": 3, "taux": 3 / 12}, "autres": {"nombre": 4, "taux": 4 / 12},
    }
    assert review["urls_mortes"] == [
        {"url": "https://example.org/404", "motif": "404"},
        {"url": "https://example.org/410", "motif": "410"},
        {"url": "https://example.org/dns", "motif": "DNS"},
    ]
    results["https://example.org/404"] = {"statut": "reseau_interdit"}
    review = aggregate.link_review(urls, results, audit.summary(urls, results))
    assert all(v["taux"] is None for v in review["repartition"].values())


def test_hard_conflict_is_counted_and_rejected(modules):
    audit, _ = modules
    directory = audit.synthesis()
    matrix, scenarios = [audit.read_json(directory / f) for f in (audit.MATRIX, audit.SCENARIOS)]
    program = scenarios["programmes"][0]
    a, b = program["choix"][:2]
    matrix["conflits"].append({"variante_a": a["variante_id"], "variante_b": b["variante_id"], "severite": "bloquant"})
    assert audit.active_conflicts(program, matrix) == 1
    with pytest.raises(ValueError, match="conflit bloquant"):
        audit.check_programs(scenarios, audit.build_audit(), matrix, audit.read_json(directory / audit.MACRO))


def test_extract_synthesis_from_markdown_and_structured_data(modules, tmp_path):
    audit, _ = modules
    for name in audit.SOURCE_FILES:
        path = tmp_path / name
        path.parent.mkdir(exist_ok=True, parents=True)
        path.write_text("{}" if name.endswith(".json") else "RAS", encoding="utf-8")
    (tmp_path / audit.MACRO).write_text(json.dumps({
        "liens": ["https://example.test/a#table", "https://example.test/b?a=2"]}), encoding="utf-8")
    (tmp_path / "registre-financement.md").write_text(
        "[Étude](https://example.test/a#p2) et [annexe](https://example.test/a#p3).", encoding="utf-8")
    (tmp_path / "rapport-audit.md").write_text("https://example.test/archive", encoding="utf-8")
    assert audit.synthesis_sources(tmp_path) == {
        "https://example.test/a": [audit.MACRO, "registre-financement.md"],
        "https://example.test/b?a=2": [audit.MACRO],
    }


def test_union_is_deduplicated_and_checked(modules):
    audit, aggregate = modules
    facts = aggregate.read(audit.DETERMINISTIC)
    extra = facts["liens_synthese"]
    assert extra.keys() == audit.synthesis_sources(audit.OUT).keys()
    assert extra.keys() - facts["liens"].keys()
    shared = extra.keys() & facts["liens"].keys()
    assert shared
    union = facts["liens"] | extra
    assert facts["http_global"] == audit.summary(union, union)
    assert facts["http_global"]["total"] == facts["http"]["total"] + len(extra) - len(shared)
    facts["http_global"]["total"] += 1
    with pytest.raises(ValueError, match="union"):
        aggregate.verify_inputs(facts)
    facts["http_global"]["total"] -= 1
    extra[next(iter(shared))] = {"statut": "erreur-simulée"}
    with pytest.raises(ValueError, match="même ressource"):
        aggregate.verify_inputs(facts)


def test_financing_verdict_comparison(modules):
    audit, aggregate = modules
    published = aggregate.read(audit.OUT / "audit-qualite.json")
    comparison = aggregate.macro_comparison(published)
    assert comparison == published["comparatif_financement"]
    assert comparison["avant"]["verdict"] == "A_RENFORCER"
    assert comparison["avant"]["http_global"] is None
    assert comparison["apres"]["verdict"] == published["revue_globale"]["verdict"]
    assert len(comparison["apres"]["programmes"]) == 4
    counts = {p["id"]: p["conditions_suspensives"] for p in published["synthese"]["programmes"]}
    assert comparison["cibles_h"].keys() == counts.keys()
    assert {p["id"]: sum(p["conditions"].values()) for p in comparison["apres"]["programmes"]} == counts
    assert published["revue_globale"]["pieces_sha256"] == published["synthese"]["pieces_sha256"]
    stale = dict(published["revue_globale"], pieces_sha256={})
    with pytest.raises(ValueError, match="Empreintes"):
        aggregate.global_review(stale)
    published["synthese"]["provisoire"] = not published["synthese"]["provisoire"]
    with pytest.raises(ValueError, match="divergent"):
        aggregate.macro_comparison(published)


def test_reindex_preserves_http_measurements_and_rejects_new_urls(audit, monkeypatch):
    prior = audit.read_json(audit.DETERMINISTIC)
    monkeypatch.setattr(audit, "atomic_write", Mock())
    monkeypatch.setattr(audit, "check_urls", lambda *args: pytest.fail("Nouvelle mesure inattendue"))
    indexed = audit.run(1, 1, reuse_http=True)
    assert indexed["date_utc"] == prior["date_utc"]
    assert audit.encode_json(indexed["http_global"]) == audit.encode_json(prior["http_global"])
    assert indexed["liens_synthese"] == prior["liens_synthese"]
    assert indexed["mesure_http_initiale"] == prior.get("mesure_http_initiale", prior["http_global"])
    monkeypatch.setattr(audit, "synthesis_sources", lambda folder: {"https://example.test/new": []})
    with pytest.raises(ValueError, match="URL sans mesure"):
        audit.run(1, 1, reuse_http=True)
