"""Accès en lecture seule aux sources publiées ou à la consolidation en cours."""

import json
import re
from dataclasses import dataclass
from decimal import Decimal
from pathlib import Path

import streamlit as st

ROOT = Path(__file__).resolve().parents[1]
SCENARIOS = "scenarios-globaux.json"
MATRIX = "matrice-dependances.json"
MODEL = "modele-macro.json"
REVIEW = "critique-finale.json"
REGISTRY = "registre-dependances.json"
DOCUMENTS = ("coherence-budgetaire.md", "scenarios-globaux.md", "rapport-interdependances.md")


@st.cache_data(show_spinner=False, max_entries=96)
def _read(path: Path, mtime_ns: int, size: int) -> str | dict:
    """La date et la taille font partie de la clé, y compris après un remplacement."""
    text = path.read_text(encoding="utf-8-sig")
    if path.suffix == ".json":
        return json.loads(text, parse_float=Decimal)
    return text


def read(path: Path):
    stat = path.stat()
    return _read(path, stat.st_mtime_ns, stat.st_size)


def _synthesis(root: Path) -> Path:
    """Ne pas mélanger deux versions ni choisir arbitrairement un ancien run."""
    published = root / "synthese"
    resume = published / "_resume.md"
    if any((published / f).exists() for f in (SCENARIOS, MATRIX, MODEL)):
        return published
    active = re.search(r"`(logs/\.steps/synthese/run-[\w-]+)`", read(resume)) if resume.is_file() else None
    if active:
        folder = root / active[1] / "final"
        if all((folder / f).is_file() for f in (SCENARIOS, MATRIX, MODEL)):
            return folder
    snapshot = published / "instantane-audit"
    if all((snapshot / f).is_file() for f in (SCENARIOS, MATRIX, MODEL, *DOCUMENTS[:2])):
        return snapshot
    return published


@dataclass
class Catalog:
    root: Path
    directory: Path
    themes: dict[str, dict]
    manifests: dict[str, dict]
    matrix: dict
    model: dict
    programs: list[dict]
    review: dict
    registry: dict | None = None

    @property
    def draft(self) -> bool:
        stamp = self.directory / "empreintes-audit.json"
        return self.directory != self.root / "synthese" or (stamp.is_file() and read(stamp)["provisoire"])

    @property
    def source(self) -> str:
        return self.directory.relative_to(self.root).as_posix()

    @property
    def labels(self) -> dict[str, str]:
        return {tid: f"{tid[:2]} · {t['titre']}" for tid, t in self.themes.items()}

    def dossier(self, tid: str) -> str:
        return read(self.root / "themes" / tid / "dossier.md")

    def document(self, name: str) -> str:
        path = self.directory / name
        return read(path) if path.is_file() else ""


def load_data(root: Path = ROOT) -> Catalog:
    themes = read(root / "themes/taxonomy.json")["themes"]
    manifests = {}
    # Les identifiants Dxxx proviennent du registre persistant R6 (indépendant de l'ordre).
    for theme in themes:
        tid = theme["id"]
        manifest = read(root / "themes" / tid / "manifest.json")
        if manifest["theme_id"] != tid:
            raise ValueError(f"Manifeste hors thème pour {tid}")
        manifests[tid] = manifest

    directory = _synthesis(root)

    def optional(name: str) -> dict:
        path = directory / name
        if name == REVIEW and directory.name == "final" and not path.exists():
            path = directory.parent / name
        return read(path) if path.is_file() else {}

    reg_path = root / "synthese" / REGISTRY
    registry = read(reg_path) if reg_path.is_file() else None

    return Catalog(
        root, directory, {t["id"]: t for t in sorted(themes, key=lambda t: t["id"])},
        manifests, optional(MATRIX), optional(MODEL),
        optional(SCENARIOS).get("programmes", []), optional(REVIEW), registry,
    )
