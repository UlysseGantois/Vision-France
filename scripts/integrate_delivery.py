"""Avancer main quand les fichiers de la livraison sont déjà présents sur disque.

Usage après « git fetch <bundle> HEAD » : python scripts/integrate_delivery.py <SHA-1 complet>.
Un clone propre peut utiliser directement « git merge --ff-only FETCH_HEAD ».
"""
from pathlib import Path
import argparse
import os
import re
import subprocess
import tempfile


ROOT = Path(__file__).resolve().parents[1]
CONFIG = ".codex/config.toml"


def git(*args, index=None):
    env = os.environ.copy()
    if index is not None:
        env["GIT_INDEX_FILE"] = str(index)
    return subprocess.run(["git", *args], cwd=ROOT, env=env, check=True, stdout=subprocess.PIPE,
                          text=True, encoding="utf-8").stdout.rstrip("\n")


def integrate(expected):
    if not re.fullmatch("[0-9a-f]{40}", expected):
        raise ValueError("Indiquer l’empreinte complète de la livraison.")
    if any(os.getenv(k) for k in ("GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE")):
        raise ValueError("Lancer hors d’un environnement Git redirigé.")
    if git("symbolic-ref", "--short", "HEAD") != "main":
        raise ValueError("La branche courante doit être main.")
    target = git("rev-parse", "--verify", "FETCH_HEAD^{commit}")
    base = git("rev-parse", "--verify", "HEAD")
    if target != expected:
        raise ValueError("FETCH_HEAD ne correspond pas à la livraison attendue.")
    if base == target:
        print("Livraison déjà intégrée.")
        return
    git("merge-base", "--is-ancestor", base, target)
    folder = Path(git("rev-parse", "--absolute-git-dir"))
    for marker in ("MERGE_HEAD", "CHERRY_PICK_HEAD", "REVERT_HEAD", "rebase-merge",
                   "rebase-apply", "sequencer", "index.lock"):
        if (folder / marker).exists():
            raise ValueError(f"Opération Git en cours ({marker}).")
    git("diff", "--cached", "--quiet", base, "--")
    git("diff", "--quiet", base, target, "--", CONFIG)
    config = ROOT / CONFIG
    before = config.read_bytes() if config.exists() else None
    if git("diff", "--no-renames", "--diff-filter=D", "--name-only", base, target, "--"):
        raise ValueError("La livraison comporte des suppressions. Utiliser une intégration manuelle.")
    with tempfile.TemporaryDirectory(prefix="vision-verif-") as directory:
        temporary = Path(directory) / "index"
        git("read-tree", target, index=temporary)
        diff = git("diff", "--no-ext-diff", "--no-textconv", "--name-only", target, "--",
                   ".", f":(exclude){CONFIG}", index=temporary)
        if diff:
            raise ValueError(f"Fichiers absents ou différents de la livraison. Index intact.\n{diff}")
    if git("rev-parse", "HEAD") != base:
        raise ValueError("La branche a changé pendant le contrôle.")
    git("diff", "--cached", "--quiet", base, "--")
    # Sans -u, read-tree ne réécrit aucun fichier de travail. L’index correspond
    # au nouvel arbre déjà présent, ce qui autorise la fusion sans écrasement.
    git("read-tree", target)
    try:
        git("merge", "--ff-only", "--no-autostash", "--no-stat", target)
    except subprocess.CalledProcessError:
        if (git("rev-parse", "HEAD") == base
                and git("write-tree") == git("rev-parse", f"{target}^{{tree}}")):
            git("read-tree", base)
        raise
    if git("rev-parse", "HEAD") != target or (config.read_bytes() if config.exists() else None) != before:
        raise ValueError("Échec du contrôle après intégration.")
    print(git("log", "--oneline", "-6"))
    print(git("status", "-sb"))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("commit", help="empreinte complète du sommet récupéré")
    try:
        integrate(parser.parse_args().commit)
    except (ValueError, OSError, subprocess.CalledProcessError) as exc:
        parser.exit(1, f"Intégration interrompue. {exc}\n")
