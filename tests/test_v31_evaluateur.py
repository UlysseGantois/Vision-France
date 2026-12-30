"""Vérification locale du routage, sans consultation de modèle."""

import json
from pathlib import Path
import tomllib

import pytest

from scripts.codex_worker import resolve_routing


ROOT = Path(__file__).resolve().parents[1]


@pytest.mark.parametrize("name", ["evaluateur-aveugle", "relecteur-citoyen"])
def test_evaluateur_sans_ecriture_ni_recherche(name):
    config = json.loads((ROOT / "config/codex_routing.json").read_text(encoding="utf-8"))
    profile = tomllib.loads((ROOT / f".codex/agents/{name}.toml").read_text(encoding="utf-8"))
    assert profile["name"] == name
    assert profile["sandbox_mode"] == "read-only"
    assert config["agent_to_role"][name] in config["hybrid_ownership"]["codex_roles"]
    assert resolve_routing(name, config) == (
        profile["model"], profile["model_reasoning_effort"], False, False, False
    )
    role = (ROOT / f".agents/agents/{name}.md").read_text(encoding="utf-8")
    assert role.split("---", 2)[2].strip() == profile["developer_instructions"].strip()
