#!/usr/bin/env python3
"""Vérifie la cohérence transitive exacte de l'environnement Python de build avec uv.lock (B8)."""

from __future__ import annotations

import importlib.metadata
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
LOCK_PATH = ROOT / "uv.lock"
BUILD_ROOT_PACKAGES = ("numpy", "jsonschema")


def locked_closure(lock_path: Path = LOCK_PATH, roots: tuple[str, ...] = BUILD_ROOT_PACKAGES) -> dict[str, str]:
    """Extrait depuis uv.lock la fermeture transitive exacte (nom -> version) des paquets de build."""
    if not lock_path.is_file():
        raise FileNotFoundError(f"Fichier de verrouillage introuvable : {lock_path}")
    data = tomllib.loads(lock_path.read_text(encoding="utf-8"))
    by_name: dict[str, dict] = {}
    for pkg in data.get("package", []):
        by_name[pkg["name"].lower()] = pkg

    closure: dict[str, str] = {}
    queue = [r.lower() for r in roots]
    while queue:
        name = queue.pop(0)
        if name in closure:
            continue
        pkg = by_name.get(name)
        if pkg is None:
            raise ValueError(f"Paquet '{name}' absent de {lock_path.name}")
        closure[name] = pkg["version"]
        for dep in pkg.get("dependencies", []):
            dep_name = dep["name"].lower()
            if dep_name not in closure:
                queue.append(dep_name)
    return closure


def verify_installed_environment(
    lock_path: Path = LOCK_PATH,
    installed_versions: dict[str, str] | None = None,
) -> dict[str, str]:
    """Vérifie que chaque paquet de la fermeture transitive de build correspond exactement à uv.lock."""
    expected = locked_closure(lock_path)
    mismatches: list[str] = []
    for pkg_name, exp_ver in sorted(expected.items()):
        if installed_versions is not None:
            actual = installed_versions.get(pkg_name)
        else:
            try:
                actual = importlib.metadata.version(pkg_name)
            except importlib.metadata.PackageNotFoundError:
                actual = None
        if actual != exp_ver:
            mismatches.append(f"{pkg_name}: installé={actual!r} != uv.lock={exp_ver!r}")
    if mismatches:
        raise ValueError(
            "Divergence d'environnement détectée par rapport à uv.lock (build fail-fast) : "
            + "; ".join(mismatches)
        )
    return expected


def main() -> int:
    if "--print-pins" in sys.argv:
        closure = locked_closure(LOCK_PATH)
        for name, ver in sorted(closure.items()):
            print(f"{name}=={ver}")
        return 0
    expected = verify_installed_environment(LOCK_PATH)
    summary = ", ".join(f"{k}=={v}" for k, v in sorted(expected.items()))
    print(f"OK : environnement Python cohérent avec uv.lock ({summary})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
