"""Phase 0. Contrôler les agents natifs, puis exiger une réponse CLI réelle par profil."""

import argparse
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
import tomllib


ROOT = Path(__file__).resolve().parents[1]
PROJECT = ROOT / ".codex"
STAGING = ROOT / "config" / "codex"
ROLES = ("jury-editorial", "architecte-ux", "dev-frontend", "qa-visuelle", "journal-phase")
FILES = [Path("config.toml"), *(Path("agents", f"{name}.toml") for name in ROLES)]
MESSAGE = "chore(codex): configure project agent profiles and reasoning effort"


def install_project():
    """Installer seulement les fichiers du projet, sans écraser un réglage existant."""
    for path in FILES:
        target = PROJECT / path
        if target.exists() and target.read_bytes() != (STAGING / path).read_bytes():
            raise ValueError(f"Configuration existante différente — {target}")
    for path in FILES:
        target = PROJECT / path
        if not target.exists():
            target.parent.mkdir(parents=True, exist_ok=True)
            with target.open("xb") as output:
                output.write((STAGING / path).read_bytes())


def cli_run(cli, *args, env=None, prompt="", timeout=30):
    return subprocess.run(
        [cli, *args], input=prompt, cwd=ROOT, env=env, timeout=timeout,
        capture_output=True, encoding="utf-8", errors="replace",
    )


def validate(cli, source, home):
    """Vérifier le catalogue et la résolution des rôles sans toucher au profil personnel."""
    for path in FILES:
        (home / path).parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source / path, home / path)
    env = {**os.environ, "CODEX_HOME": str(home)}
    catalog = cli_run(cli, "debug", "models", "--bundled", env=env)
    catalog.check_returncode()
    models = {m["slug"]: m for m in json.loads(catalog.stdout)["models"]}
    profiles = {}
    for name in ROLES:
        agent = tomllib.loads((home / "agents" / f"{name}.toml").read_text(encoding="utf-8"))
        model = agent["model"]
        effort = agent["model_reasoning_effort"]
        if agent["name"] != name or not agent["developer_instructions"].strip() or not agent["description"]:
            raise ValueError(f"Rôle incomplet — {name}")
        if model not in models or effort not in {r["effort"] for r in models[model]["supported_reasoning_levels"]}:
            raise ValueError(f"Couple absent du catalogue — {model} / {effort}")
        if name == "journal-phase":
            routing = json.loads((ROOT / "config/codex_routing.json").read_text(encoding="utf-8"))
            role = routing["agent_to_role"][name]
            entry = routing["roles"][role]
            if role != "micro_triage" or (entry["model"], entry["effort"]) != (model, effort):
                raise ValueError("Routage journal-phase incompatible avec le profil natif")
        if name == "qa-visuelle" and "image" not in models[model]["input_modalities"]:
            raise ValueError(f"Entrée image absente pour {model}")
        # Le CLI 0.179 lit les profils sous CODEX_HOME, distincts des agents du dépôt.
        (home / f"{name}.config.toml").write_text(
            f'model = "{model}"\nmodel_reasoning_effort = "{effort}"\n', encoding="utf-8"
        )
        resolved = cli_run(cli, "--profile", name, "debug", "prompt-input", "OK", env=env)
        resolved.check_returncode()
        block = resolved.stdout.partition(name + ": {")[2].partition("}")[0]
        if f"`{model}`" not in block or f"`{effort}`" not in block:
            raise ValueError(f"Modèle ou effort non confirmé par le CLI pour {name}")
        profiles[name] = (model, effort)
        print(f"Configuration confirmée · {name} · {model} · {effort}", flush=True)
    return profiles


def smoke(cli, profiles, directory):
    """Conserver l'authentification normale. Les options explicites priment sur les valeurs globales."""
    passed = True
    for name, (model, effort) in profiles.items():
        output = directory / f"{name}.txt"
        try:
            result = cli_run(
                cli, "exec", "--ephemeral", "--strict-config", "--no-subagents",
                "--sandbox", "read-only", "--color", "never", "--model", model,
                "-c", f"model_reasoning_effort={effort}", "-o", str(output), "-",
                prompt="Réponds uniquement OK. N'utilise aucun outil.", timeout=150,
            )
        except subprocess.TimeoutExpired:
            print(f"{name} · délai dépassé", file=sys.stderr)
            passed = False
            continue
        if result.returncode == 42:
            return 42
        message = output.read_text(encoding="utf-8-sig").strip() if output.is_file() else ""
        ok = result.returncode == 0 and message == "OK"
        print(f"{name} · {model} · {effort} · exit={result.returncode} · {'OK' if ok else 'ÉCHEC'}", flush=True)
        if not ok:
            passed = False
            errors = result.stderr.strip().splitlines()
            print(errors[-1][:300] if errors else "Réponse absente ou différente de OK.", file=sys.stderr)
    return 0 if passed else 1


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--install-project", action="store_true", help="Copier les rôles préparés dans .codex/")
    parser.add_argument("--commit", action="store_true", help="Commit ciblé après succès de tous les profils")
    parser.add_argument("--config-only", action="store_true",
                        help="Contrôler le catalogue et le routage localement sans appel aux modèles.")
    args = parser.parse_args()
    if args.config_only and (args.commit or args.install_project):
        parser.error("--config-only ne peut ni installer ni valider un commit")
    cli = shutil.which("codex")
    if not cli:
        raise FileNotFoundError("Codex CLI absent du PATH.")
    if args.install_project and STAGING.is_dir():
        install_project()
    source = PROJECT if all((PROJECT / f).is_file() for f in FILES) else STAGING
    if args.commit and source != PROJECT:
        raise ValueError("Installer les rôles avec --install-project avant le commit.")
    with TemporaryDirectory(prefix="vision-codex-") as directory:
        profiles = validate(cli, source, Path(directory))
        if args.config_only:
            return 0
        code = smoke(cli, profiles, Path(directory))
    if code:
        print("Phase 0 bloquée. Aucun commit ni chantier lancé.", file=sys.stderr)
        return code
    if args.commit:
        paths = [(PROJECT / f).relative_to(ROOT).as_posix() for f in FILES]
        paths.append("scripts/check_codex_profiles.py")
        subprocess.run(["git", "add", "--", *paths], cwd=ROOT, check=True)
        subprocess.run(["git", "diff", "--cached", "--check", "--", *paths], cwd=ROOT, check=True)
        subprocess.run(["git", "commit", "--only", "-m", MESSAGE, "--", *paths], cwd=ROOT, check=True)
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError, KeyError, subprocess.SubprocessError) as error:
        sys.exit(f"Phase 0 bloquée — {error}")
