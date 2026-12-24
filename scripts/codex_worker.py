#!/usr/bin/env python3
"""Wrapper CLI et importable pour déléguer les tâches lourdes vers `codex exec`.

Fonctionnalités clés :
  - Résolution automatique du binaire Codex (PATH, CODEX_CLI_PATH ou WindowsApps).
  - Routage `(model, effort, write_access, search)` depuis `config/codex_routing.json`.
  - Escalade dynamique d'un cran dans `effort_ladder` après N échecs de validation.
  - Envoi du prompt par `stdin` en UTF-8 strict sans BOM.
  - Options globales Codex placées avant `exec` (`-a never`, `--search`).
  - Idempotence : skip immédiat si `output_path` existe déjà et passe la validation (sauf `--force`).
  - Écriture atomique : sortie vers `<output_path>.tmp`, validation, puis `os.replace`.
  - Capture `stderr` / `stdout` dans `logs/codex/`, détection des erreurs quota/rate-limit
    avec statut `rate_limited` dans `logs/codex/state.json` et code retour distinct `42`.
  - Normalisation optionnelle du schéma Draft-07 pour la compatibilité OpenAI `--output-schema`,
    tout en validant toujours la sortie contre le schéma original complet via `jsonschema`.

Codes de sortie :
  0  : succès (ou skip idempotent)
  1  : erreur d'exécution Codex CLI
  2  : erreur de configuration / arguments / binaire introuvable
  3  : échec de validation de la sortie
  42 : rate-limit ou quota atteint (`rate_limited`)
"""

from __future__ import annotations

import argparse
import concurrent.futures
import copy
import datetime as dt
import glob
import json
import os
import re
import shutil
import subprocess
import sys
import threading
import time
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent


def _maybe_reexec_in_venv() -> None:
    """Délègue automatiquement vers le .venv local si jsonschema manque."""
    try:
        import jsonschema  # noqa: F401
        return
    except ModuleNotFoundError:
        pass

    if os.environ.get("_CODEX_WORKER_REEXEC") == "1":
        return

    candidates = [
        REPO_ROOT / ".venv" / "Scripts" / "python.exe",
        REPO_ROOT / ".venv" / "bin" / "python",
    ]
    for venv_python in candidates:
        if venv_python.is_file():
            env = os.environ.copy()
            env["_CODEX_WORKER_REEXEC"] = "1"
            result = subprocess.run(
                [str(venv_python), str(Path(__file__).resolve()), *sys.argv[1:]],
                env=env,
            )
            raise SystemExit(result.returncode)


_maybe_reexec_in_venv()

try:
    from jsonschema import Draft7Validator
except ModuleNotFoundError:
    print(
        "Erreur : le module 'jsonschema' est introuvable. "
        "Installez-le avec : uv pip install --python .venv/Scripts/python.exe jsonschema",
        file=sys.stderr,
    )
    raise SystemExit(2)


DEFAULT_ROUTING = REPO_ROOT / "config" / "codex_routing.json"
DEFAULT_LOGS_DIR = REPO_ROOT / "logs" / "codex"
DEFAULT_STATE_FILE = DEFAULT_LOGS_DIR / "state.json"
VALIDATOR_SCRIPT = REPO_ROOT / "scripts" / "validate_manifests.py"

EXIT_OK = 0
EXIT_CLI_ERROR = 1
EXIT_CONFIG_ERROR = 2
EXIT_VALIDATION_ERROR = 3
EXIT_RATE_LIMITED = 42

RATE_LIMIT_PATTERNS = [
    re.compile(r"\b429\b"),
    re.compile(r"rate[_\s-]*limit", re.IGNORECASE),
    re.compile(r"quota\s*(exceeded|reached|exhausted)?", re.IGNORECASE),
    re.compile(r"usage[_\s-]*limit", re.IGNORECASE),
    re.compile(r"too many requests", re.IGNORECASE),
    re.compile(r"resource[_\s-]*exhausted", re.IGNORECASE),
    re.compile(r"try again in\b", re.IGNORECASE),
    re.compile(r"resets in\b", re.IGNORECASE),
    re.compile(r"exceeded your current quota", re.IGNORECASE),
]

_STATE_LOCK = threading.Lock()


@dataclass
class CodexWorkerResult:
    status: str  # "ok", "skipped", "rate_limited", "validation_failed", "cli_error", "config_error"
    exit_code: int
    role: str
    output_path: str
    model: str | None = None
    effort: str | None = None
    escalated: bool = False
    duration_sec: float = 0.0
    stderr_log: str | None = None
    stdout_log: str | None = None
    usage: dict[str, Any] | None = None
    message: str = ""


def load_routing_config(config_path: Path = DEFAULT_ROUTING) -> dict[str, Any]:
    if not config_path.is_file():
        raise FileNotFoundError(f"Configuration de routage introuvable : {config_path}")
    return json.loads(config_path.read_text(encoding="utf-8"))


def find_codex_binary(explicit: str | None = None) -> str | None:
    """Trouve un exécutable `codex.exe` natif utilisable sans dépendre de `node`."""
    candidates: list[str] = []
    if explicit:
        candidates.append(explicit)
    env_path = os.environ.get("CODEX_CLI_PATH")
    if env_path:
        candidates.append(env_path)

    # Sous Windows, C:\Program Files\WindowsApps n'est pas listable par glob,
    # mais Get-AppxPackage et config.toml donnent le chemin exact de codex.exe.
    if os.name == "nt":
        try:
            proc = subprocess.run(
                [
                    "powershell",
                    "-NoProfile",
                    "-Command",
                    "(Get-AppxPackage -Name 'OpenAI.Codex' -ErrorAction SilentlyContinue | Select-Object -First 1).InstallLocation",
                ],
                capture_output=True,
                text=True,
                encoding="utf-8",
                errors="replace",
                timeout=10,
            )
            loc = (proc.stdout or "").strip()
            if loc:
                candidates.append(str(Path(loc) / "app" / "resources" / "codex.exe"))
        except Exception:
            pass

        user_cfg = Path(os.environ.get("USERPROFILE", "")) / ".codex" / "config.toml"
        if user_cfg.is_file():
            try:
                cfg_text = user_cfg.read_text(encoding="utf-8", errors="replace")
                m = re.search(r"CODEX_CLI_PATH\s*=\s*['\"]([^'\"]+)['\"]", cfg_text)
                if m:
                    candidates.append(m.group(1))
            except Exception:
                pass

    # Fallback glob (utile si WindowsApps est listable ou sur une installation standard)
    winapps_matches = sorted(
        glob.glob(r"C:\Program Files\WindowsApps\OpenAI.Codex_*\app\resources\codex.exe"),
        reverse=True,
    )
    candidates.extend(winapps_matches)

    for name in ("codex.exe", "codex"):
        found = shutil.which(name)
        if found:
            candidates.append(found)

    for path in candidates:
        p = Path(path)
        if p.is_file():
            # Éviter les shims npm .cmd si node n'est pas dans PATH
            if p.suffix.lower() in {".cmd", ".bat"} and shutil.which("node") is None:
                continue
            return str(p)
    return None


def _utc_now_iso() -> str:
    return dt.datetime.now(dt.timezone.utc).replace(microsecond=0).isoformat()


def _safe_slug(text: str) -> str:
    slug = re.sub(r"[^a-zA-Z0-9_-]+", "_", text).strip("_")
    return slug[:60] or "task"


def _load_state(state_file: Path) -> dict[str, Any]:
    if not state_file.is_file():
        return {"version": "1.0", "tasks": {}}
    try:
        data = json.loads(state_file.read_text(encoding="utf-8"))
        if isinstance(data, dict) and isinstance(data.get("tasks"), dict):
            return data
    except Exception:
        pass
    return {"version": "1.0", "tasks": {}}


def _save_state(state_file: Path, state: dict[str, Any]) -> None:
    state_file.parent.mkdir(parents=True, exist_ok=True)
    tmp = state_file.with_name(f"{state_file.stem}.{os.getpid()}.json.tmp")
    tmp.write_text(json.dumps(state, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    for attempt in range(8):
        try:
            os.replace(tmp, state_file)
            return
        except PermissionError:
            if attempt == 7:
                try:
                    tmp.unlink(missing_ok=True)
                except OSError:
                    pass
                raise
            time.sleep(0.05 * (attempt + 1))


def _task_key(output_path: Path) -> str:
    try:
        return output_path.resolve().relative_to(REPO_ROOT.resolve()).as_posix()
    except ValueError:
        return output_path.resolve().as_posix()


def get_task_state(output_path: Path, state_file: Path = DEFAULT_STATE_FILE) -> dict[str, Any]:
    with _STATE_LOCK:
        state = _load_state(state_file)
        return dict(state["tasks"].get(_task_key(output_path), {}))


def update_task_state(
    output_path: Path,
    updates: dict[str, Any],
    state_file: Path = DEFAULT_STATE_FILE,
    increment_validation_failures: bool = False,
) -> dict[str, Any]:
    key = _task_key(output_path)
    with _STATE_LOCK:
        state = _load_state(state_file)
        entry = dict(state["tasks"].get(key, {}))
        entry.update(updates)
        if increment_validation_failures:
            entry["validation_failures"] = int(entry.get("validation_failures", 0)) + 1
        elif updates.get("status") in {"ok", "skipped"}:
            entry["validation_failures"] = int(entry.get("validation_failures", 0))
        entry["updated_at"] = _utc_now_iso()
        state["tasks"][key] = entry
        _save_state(state_file, state)
        return entry


def resolve_routing(
    role: str,
    config: dict[str, Any],
    model: str | None = None,
    effort: str | None = None,
    write_access: bool | None = None,
    search: bool | None = None,
    validation_failures: int = 0,
) -> tuple[str, str, bool, bool, bool]:
    """Résout `(model, effort, write_access, search, escalated)` et vérifie le catalogue."""
    roles = config.get("roles", {})
    alias_map = config.get("agent_to_role", {})
    resolved_role = role if role in roles else alias_map.get(role, role)
    role_cfg = roles.get(resolved_role, {})
    if not role_cfg and (not model or not effort):
        known = ", ".join(sorted(roles.keys()))
        raise ValueError(f"Rôle inconnu '{role}'. Rôles valides : {known}")

    chosen_model = model or role_cfg["model"]
    chosen_effort = (effort or role_cfg["effort"]).lower()
    chosen_write = bool(role_cfg.get("write_access", False)) if write_access is None else bool(write_access)
    chosen_search = bool(role_cfg.get("search", False)) if search is None else bool(search)

    catalog = config.get("model_catalog", {})
    if chosen_model not in catalog:
        known_m = ", ".join(sorted(catalog.keys()))
        raise ValueError(f"Modèle inconnu '{chosen_model}'. Modèles autorisés : {known_m}")

    allowed_efforts = [e.lower() for e in catalog[chosen_model].get("allowed_efforts", [])]
    if chosen_effort not in allowed_efforts:
        raise ValueError(
            f"Effort '{chosen_effort}' invalide pour '{chosen_model}'. "
            f"Valeurs autorisées : {', '.join(allowed_efforts)}"
        )

    escalated = False
    esc_cfg = config.get("retry_escalation", {})
    threshold = int(esc_cfg.get("escalate_after_validation_failures", 2))
    ladder = [e.lower() for e in esc_cfg.get("effort_ladder", ["low", "medium", "high", "xhigh", "max", "ultra"])]

    # Escalade automatique d'un cran si effort non forcé explicitement et échecs >= threshold
    if effort is None and validation_failures >= threshold and chosen_effort in ladder:
        idx = ladder.index(chosen_effort)
        if idx + 1 < len(ladder) and ladder[idx + 1] in allowed_efforts:
            chosen_effort = ladder[idx + 1]
            escalated = True

    return chosen_model, chosen_effort, chosen_write, chosen_search, escalated


def _resolve_ref(ref: str, root_schema: dict[str, Any]) -> dict[str, Any]:
    if not ref.startswith("#/"):
        raise ValueError(f"$ref non local non supporté : {ref}")
    node: Any = root_schema
    for part in ref[2:].split("/"):
        node = node[part]
    return copy.deepcopy(node)


def _normalize_schema_node(
    node: Any,
    root_schema: dict[str, Any],
    strict: bool,
) -> Any:
    """Convertit un schéma JSON Draft-07 en variante compatible OpenAI Structured Outputs."""
    if not isinstance(node, dict):
        return node

    if "$ref" in node:
        resolved = _resolve_ref(node["$ref"], root_schema)
        return _normalize_schema_node(resolved, root_schema, strict=strict)

    out: dict[str, Any] = {}
    unsupported_strict = {
        "$schema",
        "title",
        "definitions",
        "$defs",
        "minLength",
        "maxLength",
        "minItems",
        "maxItems",
        "pattern",
        "minimum",
        "maximum",
        "exclusiveMinimum",
        "exclusiveMaximum",
    }

    for key, val in node.items():
        if strict and key in unsupported_strict:
            continue
        if key == "properties" and isinstance(val, dict):
            out["properties"] = {
                pk: _normalize_schema_node(pv, root_schema, strict=strict)
                for pk, pv in val.items()
            }
        elif key == "items":
            out["items"] = _normalize_schema_node(val, root_schema, strict=strict)
        elif key in ("anyOf", "oneOf", "allOf") and isinstance(val, list):
            out[key] = [_normalize_schema_node(v, root_schema, strict=strict) for v in val]
        elif key == "definitions" and isinstance(val, dict) and not strict:
            out[key] = {
                dk: _normalize_schema_node(dv, root_schema, strict=strict)
                for dk, dv in val.items()
            }
        else:
            out[key] = copy.deepcopy(val)

    if strict and out.get("type") == "object" and isinstance(out.get("properties"), dict):
        out["additionalProperties"] = False
        orig_required = set(out.get("required", []))
        props = out["properties"]
        for pk, pv in list(props.items()):
            if pk not in orig_required and isinstance(pv, dict):
                # Rendre nullable les champs optionnels pour satisfaire required==properties.keys()
                ptype = pv.get("type")
                if isinstance(ptype, str) and ptype != "null":
                    pv["type"] = [ptype, "null"]
                elif isinstance(ptype, list) and "null" not in ptype:
                    pv["type"] = [*ptype, "null"]
        out["required"] = list(props.keys())

    return out


def prepare_openai_schema(schema_path: Path, logs_dir: Path) -> Path:
    """Écrit un schéma inliné strict-compatible dans `logs/codex/schemas/`."""
    raw = json.loads(schema_path.read_text(encoding="utf-8"))
    normalized = _normalize_schema_node(raw, raw, strict=True)
    out_dir = logs_dir / "schemas"
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / f"{schema_path.stem}.openai-strict.json"
    out_path.write_text(json.dumps(normalized, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return out_path


def _strip_null_optionals(data: Any, schema_node: Any, root_schema: dict[str, Any]) -> Any:
    """Supprime les propriétés optionnelles renvoyées à `null` par Structured Outputs strict."""
    if not isinstance(schema_node, dict):
        return data
    if "$ref" in schema_node:
        return _strip_null_optionals(data, _resolve_ref(schema_node["$ref"], root_schema), root_schema)

    if isinstance(data, dict) and isinstance(schema_node.get("properties"), dict):
        required = set(schema_node.get("required", []))
        props = schema_node["properties"]
        cleaned: dict[str, Any] = {}
        for k, v in data.items():
            if v is None and k not in required:
                continue
            if k in props:
                cleaned[k] = _strip_null_optionals(v, props[k], root_schema)
            else:
                cleaned[k] = v
        return cleaned

    if isinstance(data, list) and "items" in schema_node:
        return [_strip_null_optionals(item, schema_node["items"], root_schema) for item in data]

    return data


def _extract_json_text(raw: str) -> str:
    """Nettoie d'éventuels blocs Markdown ```json ... ``` autour d'une réponse JSON."""
    text = raw.lstrip("\ufeff").strip()
    if text.startswith("```"):
        lines = text.splitlines()
        if lines and lines[0].startswith("```"):
            lines = lines[1:]
        if lines and lines[-1].strip() == "```":
            lines = lines[:-1]
        text = "\n".join(lines).strip()
    return text


def _validate_manifest_business_rules(manifest: dict[str, Any], tolerance: float = 0.15) -> list[str]:
    errors: list[str] = []
    theme_id = manifest.get("theme_id")
    variantes = manifest.get("variantes")
    if not isinstance(variantes, list):
        return errors

    seen_ids: set[str] = set()
    for idx, var in enumerate(variantes):
        if not isinstance(var, dict):
            continue
        vid = var.get("id", f"index_{idx}")
        if isinstance(vid, str):
            if vid in seen_ids:
                errors.append(f"Identifiant de variante dupliqué : '{vid}'")
            seen_ids.add(vid)

        budget = var.get("impact_budgetaire_annuel_mdeur")
        if isinstance(budget, dict):
            d_min, d_cen, d_max = budget.get("depenses_min"), budget.get("depenses_central"), budget.get("depenses_max")
            if all(isinstance(v, (int, float)) and not isinstance(v, bool) for v in (d_min, d_cen, d_max)):
                if not (d_min <= d_cen <= d_max):
                    errors.append(f"variante '{vid}' : incohérence dépenses ({d_min} <= {d_cen} <= {d_max})")
            r_min, r_cen, r_max = budget.get("recettes_min"), budget.get("recettes_central"), budget.get("recettes_max")
            if all(isinstance(v, (int, float)) and not isinstance(v, bool) for v in (r_min, r_cen, r_max)):
                if not (r_min <= r_cen <= r_max):
                    errors.append(f"variante '{vid}' : incohérence recettes ({r_min} <= {r_cen} <= {r_max})")
            solde = budget.get("solde_net_central")
            if all(isinstance(v, (int, float)) and not isinstance(v, bool) for v in (r_cen, d_cen, solde)):
                attendu = r_cen - d_cen
                if abs(solde - attendu) > tolerance:
                    errors.append(
                        f"variante '{vid}' : solde_net_central={solde} != recettes-depenses={attendu:.4f} "
                        f"(tolérance {tolerance})"
                    )

        if isinstance(theme_id, str):
            for d_idx, dep in enumerate(var.get("dependances_entrantes") or []):
                if isinstance(dep, dict) and dep.get("theme_cible") == theme_id:
                    errors.append(f"variante '{vid}' : auto-référence dependances_entrantes[{d_idx}].theme_cible")
            for e_idx, eff in enumerate(var.get("effets_de_bord_sortants") or []):
                if isinstance(eff, dict) and eff.get("theme_affecte") == theme_id:
                    errors.append(f"variante '{vid}' : auto-référence effets_de_bord_sortants[{e_idx}].theme_affecte")
    return errors


def validate_output_file(
    candidate_path: Path,
    schema_path: Path | None = None,
    min_words: int | None = None,
    validate_theme: Path | None = None,
    normalize_in_place: bool = False,
) -> tuple[bool, list[str]]:
    """Valide un fichier candidat (JSON/schéma ou Markdown) et optionnellement un dossier thème."""
    errors: list[str] = []
    if not candidate_path.is_file():
        return False, [f"Fichier absent : {candidate_path}"]

    raw = candidate_path.read_text(encoding="utf-8", errors="replace").lstrip("\ufeff")
    if not raw.strip():
        return False, ["Sortie vide"]

    if schema_path is not None:
        try:
            schema = json.loads(schema_path.read_text(encoding="utf-8"))
        except Exception as exc:
            return False, [f"Schéma illisible ({schema_path}) : {exc}"]

        json_text = _extract_json_text(raw)
        try:
            data = json.loads(json_text)
        except json.JSONDecodeError as exc:
            return False, [f"JSON invalide ligne {exc.lineno}, col {exc.colno} : {exc.msg}"]

        data = _strip_null_optionals(data, schema, schema)
        validator = Draft7Validator(schema)
        schema_errs = sorted(validator.iter_errors(data), key=lambda e: (list(e.absolute_path), e.message))
        for err in schema_errs:
            path_str = ".".join(str(p) for p in err.absolute_path) or "<racine>"
            errors.append(f"Schéma [{path_str}] : {err.message}")

        if isinstance(data, dict) and schema.get("title") == "ThemeManifest":
            errors.extend(_validate_manifest_business_rules(data))

        if not errors and normalize_in_place:
            candidate_path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    else:
        if min_words is not None:
            wc = len(raw.split())
            if wc < min_words:
                errors.append(f"Contenu trop court : {wc} mots (minimum {min_words})")
        if normalize_in_place:
            candidate_path.write_text(raw.rstrip() + "\n", encoding="utf-8")

    if not errors and validate_theme is not None and VALIDATOR_SCRIPT.is_file():
        # Si le candidat est un .tmp hors de son nom final, ne valider le thème que si déjà promu
        if not candidate_path.name.endswith(".tmp"):
            proc = subprocess.run(
                [sys.executable, str(VALIDATOR_SCRIPT), str(validate_theme)],
                cwd=str(REPO_ROOT),
                capture_output=True,
                text=True,
                encoding="utf-8",
                errors="replace",
            )
            if proc.returncode != 0:
                msg = ((proc.stdout or "") + (proc.stderr or "")).strip()
                errors.append(f"validate_manifests.py en échec :\n{msg}")

    return len(errors) == 0, errors


def detect_rate_limit(text: str) -> bool:
    return any(pat.search(text) for pat in RATE_LIMIT_PATTERNS)


def parse_codex_jsonl_usage(stdout_text: str) -> dict[str, Any] | None:
    """Agrège les compteurs `usage` vérifiés dans les événements `turn.completed` de `codex exec --json`."""
    totals: dict[str, int] = {}
    found = False
    for line in stdout_text.splitlines():
        line = line.strip()
        if not line.startswith("{"):
            continue
        try:
            evt = json.loads(line)
        except json.JSONDecodeError:
            continue
        if isinstance(evt, dict) and evt.get("type") == "turn.completed" and isinstance(evt.get("usage"), dict):
            found = True
            for k, v in evt["usage"].items():
                if isinstance(v, (int, float)) and not isinstance(v, bool):
                    totals[k] = totals.get(k, 0) + int(v)
    return totals if found else None


def run_codex_worker(
    *,
    role: str,
    output_path: str | Path,
    prompt_file: str | Path | None = None,
    prompt_text: str | None = None,
    schema_path: str | Path | None = None,
    model: str | None = None,
    effort: str | None = None,
    write_access: bool | None = None,
    search: bool | None = None,
    force: bool = False,
    validate_theme: str | Path | None = None,
    min_words: int | None = None,
    timeout: int | None = None,
    ignore_user_config: bool | None = None,
    profile: str | None = None,
    use_strict_schema: bool = True,
    routing_config_path: str | Path = DEFAULT_ROUTING,
    logs_dir: str | Path = DEFAULT_LOGS_DIR,
    state_file: str | Path = DEFAULT_STATE_FILE,
    codex_bin: str | None = None,
) -> CodexWorkerResult:
    """Exécute une tâche unique via `codex exec` avec idempotence, logs et promotion atomique."""
    out_path = Path(output_path)
    if not out_path.is_absolute():
        out_path = (REPO_ROOT / out_path).resolve()

    schema_p = Path(schema_path) if schema_path else None
    if schema_p is not None and not schema_p.is_absolute():
        schema_p = (REPO_ROOT / schema_p).resolve()

    theme_p = Path(validate_theme) if validate_theme else None
    if theme_p is not None and not theme_p.is_absolute():
        theme_p = (REPO_ROOT / theme_p).resolve()

    logs_p = Path(logs_dir)
    if not logs_p.is_absolute():
        logs_p = (REPO_ROOT / logs_p).resolve()
    logs_p.mkdir(parents=True, exist_ok=True)

    state_p = Path(state_file)
    if not state_p.is_absolute():
        state_p = (REPO_ROOT / state_p).resolve()

    try:
        config = load_routing_config(Path(routing_config_path))
    except Exception as exc:
        return CodexWorkerResult(
            status="config_error",
            exit_code=EXIT_CONFIG_ERROR,
            role=role,
            output_path=str(out_path),
            message=str(exc),
        )

    # Lecture du prompt (UTF-8 strict sans BOM)
    if prompt_file is not None and prompt_text is not None:
        return CodexWorkerResult(
            status="config_error",
            exit_code=EXIT_CONFIG_ERROR,
            role=role,
            output_path=str(out_path),
            message="Spécifier soit prompt_file soit prompt_text, pas les deux.",
        )
    if prompt_file is not None:
        pf = Path(prompt_file)
        if not pf.is_file():
            return CodexWorkerResult(
                status="config_error",
                exit_code=EXIT_CONFIG_ERROR,
                role=role,
                output_path=str(out_path),
                message=f"Fichier prompt introuvable : {pf}",
            )
        prompt = pf.read_text(encoding="utf-8-sig")
    elif prompt_text is not None:
        prompt = prompt_text.lstrip("\ufeff")
    else:
        return CodexWorkerResult(
            status="config_error",
            exit_code=EXIT_CONFIG_ERROR,
            role=role,
            output_path=str(out_path),
            message="Un prompt_file ou prompt_text est requis.",
        )

    # 1. Idempotence avant appel Codex
    if not force and out_path.is_file():
        ok, _ = validate_output_file(
            out_path,
            schema_path=schema_p,
            min_words=min_words,
            validate_theme=theme_p,
            normalize_in_place=False,
        )
        if ok:
            update_task_state(
                out_path,
                {"status": "skipped", "role": role},
                state_file=state_p,
            )
            return CodexWorkerResult(
                status="skipped",
                exit_code=EXIT_OK,
                role=role,
                output_path=str(out_path),
                message="Sortie déjà présente et valide (skip idempotent).",
            )

    # 2. Résolution routage + escalade éventuelle
    prev_state = get_task_state(out_path, state_file=state_p)
    val_failures = int(prev_state.get("validation_failures", 0))
    try:
        chosen_model, chosen_effort, chosen_write, chosen_search, escalated = resolve_routing(
            role=role,
            config=config,
            model=model,
            effort=effort,
            write_access=write_access,
            search=search,
            validation_failures=val_failures,
        )
    except ValueError as exc:
        return CodexWorkerResult(
            status="config_error",
            exit_code=EXIT_CONFIG_ERROR,
            role=role,
            output_path=str(out_path),
            message=str(exc),
        )

    binary = find_codex_binary(codex_bin)
    if not binary:
        return CodexWorkerResult(
            status="config_error",
            exit_code=EXIT_CONFIG_ERROR,
            role=role,
            output_path=str(out_path),
            message="Binaire `codex.exe` introuvable.",
        )

    if schema_p is not None and not schema_p.is_file():
        return CodexWorkerResult(
            status="config_error",
            exit_code=EXIT_CONFIG_ERROR,
            role=role,
            output_path=str(out_path),
            message=f"Schéma introuvable : {schema_p}",
        )

    eff_ignore_user = bool(config.get("ignore_user_config", True)) if ignore_user_config is None else bool(ignore_user_config)
    effort_timeouts = config.get("effort_timeouts_sec", {})
    if timeout is not None:
        eff_timeout = int(timeout)
    elif chosen_effort in effort_timeouts:
        eff_timeout = int(effort_timeouts[chosen_effort])
    else:
        eff_timeout = int(config.get("default_timeout_sec", 1200))

    out_path.parent.mkdir(parents=True, exist_ok=True)
    tmp_path = out_path.with_name(out_path.name + ".tmp")
    if tmp_path.exists():
        tmp_path.unlink()

    effective_schema_path: Path | None = None
    if schema_p is not None:
        effective_schema_path = prepare_openai_schema(schema_p, logs_p) if use_strict_schema else schema_p

    ts = dt.datetime.now().strftime("%Y%m%d_%H%M%S")
    log_prefix = f"{ts}_{_safe_slug(role)}_{_safe_slug(out_path.stem)}"
    stderr_log = logs_p / f"{log_prefix}.stderr.log"
    stdout_log = logs_p / f"{log_prefix}.stdout.log"

    # 3. Construction exacte de la commande (options globales AVANT `exec`)
    cmd: list[str] = [binary, "-c", 'approval_policy="never"']
    if chosen_search:
        cmd.append("--search")
    cmd.extend([
        "exec",
        "--ephemeral",
        "--json",
        "--color", "never",
        "-C", str(REPO_ROOT),
        "-s", "workspace-write" if chosen_write else "read-only",
        "-m", chosen_model,
        "-c", f'model_reasoning_effort="{chosen_effort}"',
    ])
    if eff_ignore_user:
        cmd.append("--ignore-user-config")
    if profile:
        cmd.extend(["-p", profile])
    if effective_schema_path is not None:
        cmd.extend(["--output-schema", str(effective_schema_path)])
    cmd.extend(["-o", str(tmp_path), "-"])

    env = os.environ.copy()
    env["PYTHONUTF8"] = "1"
    env["PYTHONIOENCODING"] = "utf-8"

    start = time.monotonic()
    try:
        proc = subprocess.run(
            cmd,
            input=prompt.encode("utf-8"),
            cwd=str(REPO_ROOT),
            env=env,
            capture_output=True,
            timeout=eff_timeout,
        )
        raw_stdout = (proc.stdout or b"").decode("utf-8", errors="replace")
        raw_stderr = (proc.stderr or b"").decode("utf-8", errors="replace")
        cli_rc = proc.returncode
    except subprocess.TimeoutExpired as exc:
        duration = round(time.monotonic() - start, 2)
        raw_stdout = (exc.stdout or b"").decode("utf-8", errors="replace") if isinstance(exc.stdout, bytes) else (exc.stdout or "")
        raw_stderr = (exc.stderr or b"").decode("utf-8", errors="replace") if isinstance(exc.stderr, bytes) else (exc.stderr or "")
        raw_stderr += f"\n[codex_worker] Timeout après {eff_timeout}s.\n"
        stdout_log.write_text(raw_stdout, encoding="utf-8")
        stderr_log.write_text(raw_stderr, encoding="utf-8")
        if tmp_path.exists():
            tmp_path.unlink()
        update_task_state(
            out_path,
            {
                "status": "timeout",
                "role": role,
                "model": chosen_model,
                "effort": chosen_effort,
                "escalated": escalated,
                "stderr_log": str(stderr_log),
            },
            state_file=state_p,
        )
        return CodexWorkerResult(
            status="cli_error",
            exit_code=EXIT_CLI_ERROR,
            role=role,
            output_path=str(out_path),
            model=chosen_model,
            effort=chosen_effort,
            escalated=escalated,
            duration_sec=duration,
            stderr_log=str(stderr_log),
            stdout_log=str(stdout_log),
            message=f"Timeout après {eff_timeout}s.",
        )

    duration = round(time.monotonic() - start, 2)
    stdout_log.write_text(raw_stdout, encoding="utf-8")
    stderr_log.write_text(raw_stderr, encoding="utf-8")
    usage = parse_codex_jsonl_usage(raw_stdout)

    # 4. Détection rate-limit / quota (sans corrompre aucun fichier)
    combined_diag = raw_stderr + "\n" + raw_stdout
    if cli_rc != 0 and detect_rate_limit(combined_diag):
        if tmp_path.exists():
            tmp_path.unlink()
        update_task_state(
            out_path,
            {
                "status": "rate_limited",
                "role": role,
                "model": chosen_model,
                "effort": chosen_effort,
                "escalated": escalated,
                "stderr_log": str(stderr_log),
            },
            state_file=state_p,
        )
        return CodexWorkerResult(
            status="rate_limited",
            exit_code=EXIT_RATE_LIMITED,
            role=role,
            output_path=str(out_path),
            model=chosen_model,
            effort=chosen_effort,
            escalated=escalated,
            duration_sec=duration,
            stderr_log=str(stderr_log),
            stdout_log=str(stdout_log),
            message="Rate-limit ou quota atteint (état enregistré : rate_limited).",
        )

    if cli_rc != 0:
        if tmp_path.exists():
            tmp_path.unlink()
        update_task_state(
            out_path,
            {
                "status": "cli_error",
                "role": role,
                "model": chosen_model,
                "effort": chosen_effort,
                "escalated": escalated,
                "cli_rc": cli_rc,
                "stderr_log": str(stderr_log),
            },
            state_file=state_p,
        )
        return CodexWorkerResult(
            status="cli_error",
            exit_code=EXIT_CLI_ERROR,
            role=role,
            output_path=str(out_path),
            model=chosen_model,
            effort=chosen_effort,
            escalated=escalated,
            duration_sec=duration,
            stderr_log=str(stderr_log),
            stdout_log=str(stdout_log),
            message=f"codex exec a échoué (code {cli_rc}). Voir {stderr_log.name}.",
        )

    # 5. Validation de <output_path>.tmp AVANT promotion atomique
    ok, val_errors = validate_output_file(
        tmp_path,
        schema_path=schema_p,
        min_words=min_words,
        validate_theme=None,
        normalize_in_place=True,
    )
    if not ok:
        update_task_state(
            out_path,
            {
                "status": "validation_failed",
                "role": role,
                "model": chosen_model,
                "effort": chosen_effort,
                "escalated": escalated,
                "last_errors": val_errors[:20],
                "tmp_path": str(tmp_path),
                "stderr_log": str(stderr_log),
            },
            state_file=state_p,
            increment_validation_failures=True,
        )
        return CodexWorkerResult(
            status="validation_failed",
            exit_code=EXIT_VALIDATION_ERROR,
            role=role,
            output_path=str(out_path),
            model=chosen_model,
            effort=chosen_effort,
            escalated=escalated,
            duration_sec=duration,
            stderr_log=str(stderr_log),
            stdout_log=str(stdout_log),
            message="; ".join(val_errors[:5]),
        )

    # 6. Promotion atomique uniquement après validation réussie
    os.replace(tmp_path, out_path)

    # Validation thème complet optionnelle (post-promotion)
    if theme_p is not None and VALIDATOR_SCRIPT.is_file():
        proc = subprocess.run(
            [sys.executable, str(VALIDATOR_SCRIPT), str(theme_p)],
            cwd=str(REPO_ROOT),
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
        )
        if proc.returncode != 0:
            msg = ((proc.stdout or "") + (proc.stderr or "")).strip()
            update_task_state(
                out_path,
                {
                    "status": "validation_failed",
                    "role": role,
                    "model": chosen_model,
                    "effort": chosen_effort,
                    "escalated": escalated,
                    "last_errors": [msg[:1000]],
                    "stderr_log": str(stderr_log),
                },
                state_file=state_p,
                increment_validation_failures=True,
            )
            return CodexWorkerResult(
                status="validation_failed",
                exit_code=EXIT_VALIDATION_ERROR,
                role=role,
                output_path=str(out_path),
                model=chosen_model,
                effort=chosen_effort,
                escalated=escalated,
                duration_sec=duration,
                stderr_log=str(stderr_log),
                stdout_log=str(stdout_log),
                message=f"Validation thème en échec : {msg[:400]}",
            )

    update_task_state(
        out_path,
        {
            "status": "ok",
            "role": role,
            "model": chosen_model,
            "effort": chosen_effort,
            "escalated": escalated,
            "duration_sec": duration,
            "usage": usage,
            "stderr_log": str(stderr_log),
        },
        state_file=state_p,
    )
    return CodexWorkerResult(
        status="ok",
        exit_code=EXIT_OK,
        role=role,
        output_path=str(out_path),
        model=chosen_model,
        effort=chosen_effort,
        escalated=escalated,
        duration_sec=duration,
        stderr_log=str(stderr_log),
        stdout_log=str(stdout_log),
        usage=usage,
        message="Succès et validation OK.",
    )


def run_codex_batch(
    tasks: list[dict[str, Any]],
    routing_config_path: str | Path = DEFAULT_ROUTING,
    max_concurrency: int | None = None,
) -> list[CodexWorkerResult]:
    """Exécute un lot de tâches avec concurrence bornée (`max_concurrency` = 2 par défaut).

    Arrête proprement la soumission de nouvelles tâches dès qu'un `rate_limited` (42) survient.
    """
    config = load_routing_config(Path(routing_config_path))
    workers = int(max_concurrency or config.get("max_concurrency", 2))
    results: list[CodexWorkerResult] = []
    stop_flag = threading.Event()

    def _run_one(kwargs: dict[str, Any]) -> CodexWorkerResult:
        if stop_flag.is_set():
            return CodexWorkerResult(
                status="rate_limited",
                exit_code=EXIT_RATE_LIMITED,
                role=str(kwargs.get("role", "")),
                output_path=str(kwargs.get("output_path", "")),
                message="Non lancé : rate-limit détecté sur une tâche précédente.",
            )
        res = run_codex_worker(routing_config_path=routing_config_path, **kwargs)
        if res.exit_code == EXIT_RATE_LIMITED:
            stop_flag.set()
        return res

    with concurrent.futures.ThreadPoolExecutor(max_workers=max(1, workers)) as executor:
        futures = [executor.submit(_run_one, dict(t)) for t in tasks]
        for fut in futures:
            results.append(fut.result())
    return results


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Wrapper d'exécution `codex exec` avec routage, idempotence, validation et gestion de quota.",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
    )
    parser.add_argument("--role", required=True, help="Rôle défini dans config/codex_routing.json (ou nom d'agent).")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--prompt-file", type=Path, help="Fichier texte/Markdown contenant le prompt UTF-8.")
    group.add_argument("--prompt", dest="prompt_text", help="Texte du prompt passé directement.")
    parser.add_argument("--output-path", type=Path, required=True, help="Chemin du livrable final.")
    parser.add_argument("--schema-path", type=Path, default=None, help="Schéma JSON Draft-07 pour validation et --output-schema.")
    parser.add_argument("--model", default=None, help="Surcharge du modèle (vérifié contre model_catalog).")
    parser.add_argument("--effort", default=None, help="Surcharge de model_reasoning_effort (vérifié contre allowed_efforts).")
    parser.add_argument("--write-access", action="store_true", help="Active `-s workspace-write` (sinon `read-only`).")
    parser.add_argument("--search", dest="search", action="store_true", default=None, help="Force l'activation de `--search`.")
    parser.add_argument("--no-search", dest="search", action="store_false", help="Force la désactivation de `--search`.")
    parser.add_argument("--force", action="store_true", help="Ignore l'idempotence et régénère même si output_path est valide.")
    parser.add_argument("--validate-theme", type=Path, default=None, help="Valide aussi ce dossier thème avec scripts/validate_manifests.py.")
    parser.add_argument("--min-words", type=int, default=None, help="Nombre minimal de mots pour une sortie Markdown.")
    parser.add_argument("--timeout", type=int, default=None, help="Timeout en secondes.")
    parser.add_argument("--use-user-config", action="store_true", help="Ne passe pas --ignore-user-config.")
    parser.add_argument("--profile", default=None, help="Profil nommé Codex (`-p`).")
    parser.add_argument("--raw-schema", action="store_true", help="Envoie le schéma brut à --output-schema sans normalisation strict OpenAI.")
    parser.add_argument("--routing-config", type=Path, default=DEFAULT_ROUTING, help="Chemin de codex_routing.json.")
    parser.add_argument("--codex-bin", default=None, help="Chemin explicite vers codex.exe.")
    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    result = run_codex_worker(
        role=args.role,
        output_path=args.output_path,
        prompt_file=args.prompt_file,
        prompt_text=args.prompt_text,
        schema_path=args.schema_path,
        model=args.model,
        effort=args.effort,
        write_access=True if args.write_access else None,
        search=args.search,
        force=args.force,
        validate_theme=args.validate_theme,
        min_words=args.min_words,
        timeout=args.timeout,
        ignore_user_config=False if args.use_user_config else None,
        profile=args.profile,
        use_strict_schema=not args.raw_schema,
        routing_config_path=args.routing_config,
        codex_bin=args.codex_bin,
    )
    print(json.dumps(asdict(result), ensure_ascii=False, indent=2))
    return result.exit_code


if __name__ == "__main__":
    raise SystemExit(main())
