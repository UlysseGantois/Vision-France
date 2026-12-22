"""Tests hors ligne de la synthèse. Tous les appels au worker sont simulés."""

from __future__ import annotations

import copy
import io
import itertools
import json
import random
import subprocess
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from decimal import Decimal
from pathlib import Path
from unittest.mock import patch

from jsonschema import Draft7Validator

import run_synthese as r
from audit_manifests import encode_json, read_json
from synthese_constraints import Infeasible, compatible_selections, domains_for

EXPLORED = "https://example.org/archive/version-1/document.pdf#page=1"
DECLARED = "https://example.org/archive/version-2/document.pdf"


def diagnose_last_run():
    """Relire la dernière matrice sans la convertir en autorisation ou en cache valide."""
    if not r.SUMMARY.is_file():
        return
    summary = read_json(r.SUMMARY)
    directory = r.OUT if summary.get("status") == "ok" else r.WORK / summary.get("workdir", "")
    if directory != r.OUT and directory.resolve().parent != r.WORK.resolve():
        return
    if not (directory / r.MATRIX).is_file():
        return
    matrix, audit = read_json(directory / r.MATRIX), read_json(directory / r.AUDIT)
    if any("A" in row for row in matrix["dependances_bloquantes"]):
        r.expand_matrix(matrix, audit)
    deps = {d["id"]: d for d in audit["dependances_bloquantes"]}
    empty = [d for d in matrix["dependances_bloquantes"] if not d["compatibles"]
             and not d.get("sous_conditions")]
    excluded = {deps[d["id"]]["variante"] for d in empty}
    print(f"Dernière matrice réelle : {len(empty)} dépendances sans cible, "
          f"{len(excluded)} variantes directement exclues.")
    failures = [t for t, values in domains_for(audit).items() if set(values) <= excluded]
    if failures:
        print("Thèmes directement privés de tout choix :", ", ".join(failures))
    try:
        compatible_selections(audit, matrix, count=4)
        print("Au moins quatre sélections compatibles dans cette matrice.")
    except Infeasible as exc:
        print(f"Résultat historique : {exc.details['selections']} sélection(s). "
              "Ce résultat ne porte pas sur une nouvelle génération.")


def fixture_matrix(audit):
    """Cas d'école explicite, indépendant des décisions du dernier lancement."""
    domains = list(domains_for(audit).items())
    (ta, va), (tb, vb) = domains[:2]
    return dict(
        conflits=[dict(theme_a=ta, variante_a=va[0], theme_b=tb, variante_b=vb[0],
                       severite="bloquant", explication="Test de veto", piste_arbitrage="Changer de choix")],
        synergies=[],
        goulots_ressources=[dict(ressource="Test", variante_reference=va[0], theme_concurrent=tb,
                                 autres_themes=[], autres_variantes=[vb[1]], analyse="Cas simulé")],
        dependances_bloquantes=[
            dict(id=d["id"], A="conditionnel", B="couvert", C="conditionnel",
                 D="incompatible" if i % 4 == 0 else "conditionnel", justification="Cas simulé",
                 avant_execution="Contrôle simulé avant le vote.", si_echec="Suspendre la mesure.")
            for i, d in enumerate(audit["dependances_bloquantes"])])


def fixture_macro(audit, matrix):
    fields = r.SCHEMAS[r.MACRO]["properties"]
    model = {k: "simulation" for k in fields}
    selected = compatible_selections(audit, matrix)[0]
    model.update(
        requetes=[EXPLORED, *[f"simulation {i}" for i in range(16)]],
        sources=[dict(institution="Simulation", annee="2026", url=DECLARED)],
        base_2026_2027={k: "simulation" for k in fields["base_2026_2027"]["properties"]},
        stress_tests=["A", "B", "C"],
        corrections=[dict(id="C1", motif="double_compte", variantes_requises=selected[:2],
                          justification="Test de déduction sur deux variantes",
                          delta_depenses=dict(min=0, central=0, max=0),
                          delta_recettes=dict(min=-0.125, central=-0.125, max=-0.125))])
    return model


def fixture_programs(audit, matrix):
    result = {}
    for i, (key, vids) in enumerate(zip(r.PROGRAM_SLOTS, compatible_selections(audit, matrix))):
        result[key] = dict(
            id=f"P{i}", nom=f"Simulation {i}", vision=f"vision-test-{i}",
            choix={t: dict(variante_id=v, ajustement="Test") for t, v in zip(audit["themes"], vids)},
            calendrier={f"an_{y}": dict(mesures="Test", dette_pib_pct=100) for y in range(1, 6)},
            financement="Test", passage_sec_tresorerie="Test", talon_achille="Test")
    return result


class SolverTests(unittest.TestCase):
    def test_comparaison_par_enumeration_exhaustive(self):
        # Oracle indépendant : évaluer directement chaque implication sur le produit cartésien.
        rng = random.Random(2027)
        for _ in range(60):
            ts = ["a", "b", "c", "d"]
            options = {t: [t + str(i) for i in range(3)] for t in ts}
            vs = {v: {"theme_id": t} for t in ts for v in options[t]}
            deps, rows, pairs = [], [], []
            for i in range(rng.randrange(21)):
                a, b = rng.sample(ts, 2)
                deps.append(dict(id=i, variante=rng.choice(options[a]), theme_cible=b))
                rows.append(dict(id=i, compatibles=rng.sample(options[b], rng.randrange(4))))
            for _ in range(6):
                a, b = rng.sample(ts, 2)
                pairs.append(dict(variante_a=rng.choice(options[a]), variante_b=rng.choice(options[b]),
                                  severite=rng.choice(["bloquant", "fort"])))
            audit = dict(themes=ts, variantes=vs, dependances_bloquantes=deps)
            matrix = dict(conflits=pairs, dependances_bloquantes=rows)
            expected = set()
            for selected in itertools.product(*options.values()):
                if any(c["severite"] == "bloquant" and c["variante_a"] in selected
                       and c["variante_b"] in selected for c in pairs):
                    continue
                if all(d["variante"] not in selected or set(selected).intersection(row["compatibles"])
                       for d, row in zip(deps, rows)):
                    expected.add(selected)
            if len(expected) < 4:
                with self.assertRaises(Infeasible) as error:
                    compatible_selections(audit, matrix)
                self.assertEqual(error.exception.details["selections"], len(expected))
            else:
                actual = compatible_selections(audit, matrix, count=100)
                self.assertEqual(set(map(tuple, actual)), expected)


class PipelineTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        out = Path(tmp.name) / "synthese"
        out.mkdir()
        self.enterContext(patch.multiple(r, OUT=out, WORK=Path(tmp.name) / "work",
                                         SUMMARY=out / "_run_summary.json"))
        self.enterContext(patch.object(r.subprocess, "run", side_effect=self.fake_cli))
        self.audit = r.build_audit()
        self.calls = []
        self.quota = None
        self.blocking = True
        self.unresolved = False
        self.unsat = False

    def fake_cli(self, command, **kwargs):
        """Aucun processus démarré, même si le scénario de test est invalide."""
        self.assertEqual(command[1], str(r.WORKER))
        self.assertNotIn("--write-access", command)
        path = Path(command[command.index("--output-path") + 1])
        name = path.name
        self.calls.append(name)
        self.assertEqual("--search" in command, name == r.MACRO)
        self.assertEqual("--no-search" in command, name != r.MACRO)
        prompt = Path(command[command.index("--prompt-file") + 1]).read_text(encoding="utf-8")
        self.assertTrue(all(v in prompt for v in self.audit["variantes"]))
        if self.quota == name:
            return subprocess.CompletedProcess(command, 42, stdout="", stderr="")
        if name == r.MATRIX:
            data = fixture_matrix(self.audit)
            if self.unsat:
                for row in data["dependances_bloquantes"]:
                    row.update(dict.fromkeys("ABCD", "incompatible"))
        elif name == r.MACRO:
            data = fixture_macro(self.audit, read_json(path.parent / r.MATRIX))
        elif name == r.SCENARIOS:
            self.assertIn("variantes_ordre_taxonomie", prompt)
            data = fixture_programs(self.audit, read_json(path.parent / r.MATRIX))
        elif name == r.REVIEW:
            issue = dict(id="B1", constat="Test", reference="P0", recommandation="Test")
            data = dict(blocking_issues=[issue] if self.blocking else [], warnings=[],
                        analyses=[dict(programme_id=f"P{i}", analyse="Test", garde_fous=["A", "B"])
                                  for i in range(4)])
        elif name == r.FIX:
            data = dict(non_resolus=["B1"] if self.unresolved else [], modifications=[dict(issue_id="B1", correction="Test",
                        fichier=r.SCENARIOS, avant="vision-test-0", apres="vision-corrigee")])
        else:
            data = "# Simulation hors ligne\n\nContenu réservé aux tests.\n"
        if name.endswith(".json"):
            schema = read_json(Path(command[command.index("--schema-path") + 1]))
            Draft7Validator.check_schema(schema)
            r.checks.validate(schema, data, name)
            r.atomic_write(path, encode_json(data))
        else:
            r.atomic_write(path, data.encode())
        response = dict(status="ok", exit_code=0, duration_sec=1, usage=dict(input_tokens=7))
        return subprocess.CompletedProcess(command, 0, stdout=json.dumps(response), stderr="")

    def execute(self, expected=0, force=False):
        with redirect_stdout(io.StringIO()), redirect_stderr(io.StringIO()) as errors:
            code = r.Run(force).run()
        self.assertEqual(code, expected, errors.getvalue())
        return read_json(r.SUMMARY)

    def test_impasse_avant_recherche(self):
        self.unsat = True
        summary = self.execute(1)
        self.assertTrue(summary["steps"][-1]["diagnostic"]["themes_sans_option"])
        self.assertEqual(self.calls, [r.MATRIX])
        self.assertFalse((r.OUT / r.MATRIX).exists())

    def test_veto_et_conditions_explicites(self):
        matrix = fixture_matrix(self.audit)
        invalid = copy.deepcopy(matrix)
        invalid["goulots_ressources"][0] = dict(ressource="Test", themes_en_competition=[],
                                                 variantes_concernees=[], analyse="Test")
        with self.assertRaises(ValueError):
            r.expand_matrix(invalid, self.audit)
        r.expand_matrix(matrix, self.audit)
        audit = self.audit
        r.checks.check_matrix(matrix, audit)
        bad = copy.deepcopy(matrix)
        bad["dependances_bloquantes"][0]["sous_conditions"].pop()
        with self.assertRaisesRegex(ValueError, "classement incomplet"):
            r.checks.check_matrix(bad, audit)
        bad = copy.deepcopy(matrix)
        bad["dependances_bloquantes"][0]["avant_execution"] = "Sans objet"
        with self.assertRaisesRegex(ValueError, "clause manquante"):
            r.checks.check_matrix(bad, audit)
        result = fixture_programs(audit, matrix)
        schema = r.program_schema(audit, matrix)
        validator = Draft7Validator(schema)
        # Aucun de ces refus ne doit dépendre de minItems.
        self.assertFalse(validator.is_valid({"programmes": []}))
        for field in ("choix", "calendrier"):
            damaged = copy.deepcopy(result)
            damaged["programme_1"][field].popitem()
            self.assertFalse(validator.is_valid(damaged))
        p = r.expand_programs(result, audit, matrix)["programmes"][0]
        conflict = matrix["conflits"][0]
        for row in p["choix"]:
            for side in ("a", "b"):
                if row["theme_id"] == conflict["theme_" + side]:
                    row["variante_id"] = conflict["variante_" + side]
        with self.assertRaisesRegex(ValueError, "conflit bloquant"):
            r.checks.consolidate(p, audit, matrix, {"corrections": []})
        # Un veto de dépendance à lui seul doit aussi arrêter la consolidation.
        matrix["conflits"] = []
        dep = audit["dependances_bloquantes"][0]
        rule = matrix["dependances_bloquantes"][0]
        for row in p["choix"]:
            if row["theme_id"] == audit["variantes"][dep["variante"]]["theme_id"]:
                row["variante_id"] = dep["variante"]
            if row["theme_id"] == dep["theme_cible"]:
                row["variante_id"] = rule["incompatibles"][0]
        with self.assertRaisesRegex(ValueError, dep["id"]):
            r.checks.consolidate(p, audit, matrix, {"corrections": []})

    def test_reprise_apres_changement_de_consigne(self):
        self.quota = r.SCENARIOS
        self.execute(42)
        self.calls.clear()
        with patch.dict(r.TASKS, {r.COHERENCE: r.TASKS[r.COHERENCE] + " Test."}):
            self.execute(42)
        self.assertEqual(self.calls, [r.COHERENCE, r.SCENARIOS])

    def test_journal_ne_vaut_pas_bibliographie(self):
        macro = dict(requetes=[EXPLORED], sources=[dict(url=DECLARED)], texte=DECLARED + "#page=2")
        allowed = set()
        r.checks.check_document_urls(r.MACRO, macro, allowed)
        self.assertEqual(allowed, {DECLARED})
        with self.assertRaisesRegex(ValueError, "absente"):
            r.checks.check_document_urls(r.MACRO, dict(macro, texte=EXPLORED), allowed)
        with self.assertRaisesRegex(ValueError, "absente"):
            r.checks.check_document_urls(r.COHERENCE, EXPLORED, allowed)
        for invalid in ("https://example.org/", "https://vertexaisearch.example.org/doc"):
            with self.assertRaises(ValueError):
                r.checks.check_document_urls(r.MACRO, dict(macro, requetes=[invalid]), allowed)

    def test_recuperation_modele_refuse_par_ancien_controle(self):
        def previous_check(name, data, allowed):
            if name == r.MACRO:
                allowed.update(r.checks.source_links(s["url"] for s in data["sources"]))
            r.checks.check_urls(data, allowed)

        with patch.object(r.checks, "check_document_urls", previous_check):
            summary = self.execute(1)
        old = summary["steps"][-1]
        self.assertIn(EXPLORED, old["error"])
        folder = r.WORK / summary["workdir"]
        model = folder / r.MACRO
        sha = old.pop("worker_sha256")  # Résumé antérieur à la sauvegarde de cette empreinte.
        self.assertEqual(r.digest(model), sha)
        r.atomic_write(r.SUMMARY, encode_json(summary))
        self.assertNotIn(EXPLORED, r.prompt(r.COHERENCE, folder))
        self.calls.clear()
        self.quota = r.COHERENCE
        resumed = self.execute(42)
        self.assertEqual(resumed["steps"][3]["status"], "recovered")
        self.assertEqual(self.calls, [r.COHERENCE])
        self.assertEqual(r.digest(model), sha)

    def test_bloquant_non_resolu_sans_seconde_correction(self):
        self.unresolved = True
        (r.OUT / r.BOOK).write_bytes(b"ancien")
        summary = self.execute(1)
        self.assertIn("Non résolus", summary["error"])
        self.assertEqual(self.calls.count(r.FIX), 1)
        self.assertEqual((r.OUT / r.BOOK).read_bytes(), b"ancien")
        self.assertFalse((r.OUT / r.SCENARIOS).exists())
        self.calls.clear()
        self.execute(1)
        self.assertEqual(self.calls, [])

    def test_quota_reprise_correction_et_idempotence(self):
        self.quota = r.SCENARIOS
        (r.OUT / r.BOOK).write_bytes(b"ancien")
        self.assertEqual(self.execute(42)["status"], "rate_limited")
        self.assertEqual((r.OUT / r.BOOK).read_bytes(), b"ancien")
        self.assertEqual(self.calls, list(r.OUTPUTS[:5]))
        self.quota = None
        self.calls.clear()
        summary = self.execute()
        self.assertEqual(self.calls, [r.SCENARIOS, r.BOOK, r.REVIEW, r.FIX])
        self.assertEqual(summary["usage"]["input_tokens"], 28)
        self.assertEqual(summary["previous_usage"]["input_tokens"], 28)
        programs = read_json(r.OUT / r.SCENARIOS)["programmes"]
        self.assertEqual(programs[0]["vision"], "vision-corrigee")
        self.assertEqual(len(programs), 4)
        for p in programs:
            self.assertEqual(len(p["choix"]), 18)
            self.assertEqual(len(p["calendrier"]), 5)
        choices = [self.audit["variantes"][c["variante_id"]]["budget"] for c in programs[0]["choix"]]
        for level, other in zip(("min", "central", "max"), ("max", "central", "min")):
            net = sum(c["recettes"][level] - c["depenses"][other] for c in choices) - Decimal("0.125")
            self.assertEqual(programs[0]["budget"]["solde_net"][level], net)
        self.calls.clear()
        self.execute()
        self.assertEqual(self.calls, [])
        self.blocking = False
        self.execute(force=True)
        self.assertEqual(self.calls, list(r.OUTPUTS))

    def test_alterations_et_publication_atomique(self):
        self.blocking = False
        self.execute()
        snapshot = {name: (r.OUT / name).read_bytes() for name in r.OUTPUTS}
        data = read_json(r.OUT / r.SCENARIOS)
        for field in ("budget", "choix", "conditions_suspensives", "corrections_appliquees"):
            changed = copy.deepcopy(data)
            program = changed["programmes"][0]
            if field == "budget":
                program[field]["recettes"]["central"] += 1
            elif field == "choix":
                program[field][0] = program[field][1]
            else:
                program[field].pop()
            r.atomic_write(r.OUT / r.SCENARIOS, encode_json(changed))
            with self.assertRaises(ValueError):
                r.checks.check(r.OUT)
        r.atomic_write(r.OUT / r.SCENARIOS, snapshot[r.SCENARIOS])
        target = r.WORK / "test-publication"
        for name in (r.AUDIT, *r.OUTPUTS):
            r.atomic_write(target / name, (r.OUT / name).read_bytes())
        r.atomic_write(target / r.REPORT, b"modification")
        r.atomic_write(target / r.BOOK, b"annexe absente")
        with self.assertRaises(ValueError):
            r.publish(target)
        self.assertEqual(snapshot, {name: (r.OUT / name).read_bytes() for name in r.OUTPUTS})

    def test_sources_et_blocages(self):
        for url in ("https://exemple.fr/", "https://exemple.fr/?q=1",
                    "https://vertexaisearch.example.org/page"):
            with self.assertRaises(ValueError):
                r.checks.check_urls(url)
        for msg in ("Audit bloqué à la lecture des sources.", "STATUT BLOQUANT POUR L'ASSEMBLAGE"):
            with self.assertRaises(ValueError):
                r.checks.check_delivery(r.MACRO, {"audit_doubles_comptes": msg})
        with self.assertRaisesRegex(ValueError, "absente"):
            r.checks.check_urls("[Source](https://exemple.fr/inconnu)", set())


def run_diagnostics():
    try:
        diagnose_last_run()
    except (OSError, ValueError, KeyError, TypeError) as exc:
        print(f"Ancienne matrice non exploitable : {exc}")
    print("Simulation isolée sur les manifestes actuels, réponses des agents simulées.", flush=True)
    suite = unittest.TestSuite(unittest.defaultTestLoader.loadTestsFromTestCase(cls)
                               for cls in (SolverTests, PipelineTests))
    ok = unittest.TextTestRunner(verbosity=2).run(suite).wasSuccessful()
    if ok:
        print("Simulation réussie. Aucun appel Codex, aucune publication ni modification du résumé réel.")
    return int(not ok)


if __name__ == "__main__":
    raise SystemExit(run_diagnostics())
