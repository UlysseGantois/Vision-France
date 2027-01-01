"""Deux épreuves disjointes. Aucune extraction globale ni écriture dans Git."""
import argparse
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
BASE = "de332ecf0de9630db18c6d3b0dfa369f6d72a955"
START = "ac5ca414a3303603407f3841049e55f0809bfb05"
AUDIT = "synthese/v3/audit_comptes/"
CONTRACTS = ["schemas/manifest.schema.json", "schemas/alignement_politique.schema.json",
             "scripts/porte_juridique.py", "scripts/validate_politique.py"]


def blob(ref, name):
    return subprocess.check_output(["git", "show", f"{ref}:{name}"], cwd=ROOT)


def normalized(raw):
    return raw.replace(b"\r\n", b"\n")


def inputs():
    themes = json.loads(blob(BASE, "themes/taxonomy.json"))["themes"]
    yield "themes/taxonomy.json"
    for theme in themes:
        tid = theme["id"]
        yield f"themes/{tid}/manifest.json"
        yield f"themes/{tid}/dossier.md"
    yield "politique/protocole_v3.json"
    yield "synthese/v3/pilote/europe31a/pieces/comptes.json"
    for stem in ("registre-dependances", "matrice-dependances", "modele-macro",
                 "scenarios-globaux", "ventilation-programmes"):
        yield f"synthese/{stem}.json"
    for stem in ("audit_manifests", "dependency_registry", "simulate_macro_trajectories",
                 "passage_budgetaire", "arbitrages_macro", "replis_macro", "macro_tables"):
        yield f"scripts/{stem}.py"


def files():
    for name in inputs():
        yield BASE, name
    for name in ("verifier.py", "dependances.py", "rapport.md", "flux.csv",
                 "blocs.csv", "trajectoires.md", "annexe.md"):
        yield START, AUDIT + name


def historical():
    with tempfile.TemporaryDirectory(prefix="vf-f1-temoin-") as directory:
        folder = Path(directory)
        for ref, name in [*files(), *((START, x) for x in [*CONTRACTS, "AGENTS.md"])]:
            if name.endswith("/dossier.md") and not name.startswith(("themes/11-", "themes/13-")):
                continue
            target = folder / name
            target.parent.mkdir(parents=True, exist_ok=True)
            data = blob(START, name)
            if normalized(data) != normalized(blob(ref, name)):
                raise ValueError(name)
            target.write_bytes(data)
        # git show du vérificateur doit trouver de332ec, sans index ni worktree ajouté.
        gitdir = subprocess.check_output(["git", "rev-parse", "--absolute-git-dir"],
                                         cwd=ROOT, text=True).strip()
        env = dict(os.environ, GIT_DIR=gitdir, GIT_WORK_TREE=directory, GIT_OPTIONAL_LOCKS="0",
                   PYTHONUTF8="1", TEMP=directory, TMP=directory)
        result = subprocess.check_output([sys.executable, "-B", AUDIT + "verifier.py"],
                                         cwd=folder, env=env)
        expected = (HERE / "avant.txt").read_text(encoding="utf8").splitlines()[2:]
        if result.decode("utf8").splitlines() != expected:
            raise ValueError("Sortie historique différente")
        print("Témoin isolé conforme à avant.txt, y compris les deux anomalies.")


def current(suite=False):
    for ref, name in files():
        if normalized((ROOT / name).read_bytes()) != normalized(blob(ref, name)):
            raise ValueError(f"{name} diffère de {ref}")
    print("Identité intégrale hors CRLF des données, dossiers, moteur, sorties P1–P4 et pièces de contrôle.")
    # Rejeu de tests synthétiques uniquement, jamais de validation politique globale.
    tests = ["tests/test_contrats_a1_a2.py"]
    if suite:
        tests.extend(["tests/test_fil1_echeanciers.py", "tests/test_fil1_votes.py",
                      "tests/test_v30_gel03.py::test_voies_alternatives_isolees"])
        tests.extend("tests/test_v3_prerequis_r1_r5.py::test_" + name for name in (
            "r3_conservation_4_masses_f1_anti_double_comptage_et_f3",
            "r5_suspension_symetrique_et_trois_scenarios",
            "r5_rejet_niveau_non_couvert_et_flux_dupliques",
            "r5_propagation_indetermination_si_non_decomposable",
            "manifest_schema_accepts_4_to_6_and_harmonized_id",
            "r3_degradation_f2_accroit_u_sans_hausse_hs"))
        for script in ("echeanciers.py", "engagements.py", "votes.py"):
            subprocess.run([sys.executable, "-B", HERE / script], cwd=ROOT, check=True)
        subprocess.run([sys.executable, "-B", "scripts/validate_manifests.py", "--strict-all"],
                       cwd=ROOT, check=True)
    subprocess.run([sys.executable, "-B", "-m", "pytest", "-p", "no:cacheprovider",
                    "-q", *tests], cwd=ROOT, check=True,
                   env=dict(os.environ, PYTEST_DISABLE_PLUGIN_AUTOLOAD="1"))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--historique", action="store_true")
    mode.add_argument("--suite", action="store_true")
    args = parser.parse_args()
    if args.historique:
        historical()
    else:
        current(args.suite)
