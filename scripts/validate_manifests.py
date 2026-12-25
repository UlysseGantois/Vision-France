#!/usr/bin/env python3
"""Validateur des livrables de thèmes (dossier.md + manifest.json).

Vérifie pour un ou plusieurs thèmes (ou tous les thèmes présents) :
  - Présence de dossier.md (>= 2 500 mots par défaut) et manifest.json.
  - Validation stricte de manifest.json contre schemas/manifest.schema.json.
  - Cohérence theme_id entre le manifest et le nom du dossier de thème.
  - Unicité des identifiants de variantes.
  - Cohérence numérique de chaque variante :
      depenses_min <= depenses_central <= depenses_max
      recettes_min <= recettes_central <= recettes_max
      abs(solde_net_central - (recettes_central - depenses_central)) <= tolerance
  - Absence d'auto-référencement dans dependances_entrantes (theme_cible)
    et effets_de_bord_sortants (theme_affecte).

Code de sortie :
  0 : toutes les validations ont réussi (ou aucun thème présent sans --strict-all)
  1 : au moins une erreur de validation
  2 : erreur de configuration / fichier requis introuvable
"""

from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
from decimal import Decimal
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT / "scripts") not in sys.path:
    sys.path.insert(0, str(REPO_ROOT / "scripts"))

from porte_juridique import verifier_scenarios_juridiques


def _maybe_reexec_in_venv() -> None:
    """Délègue automatiquement vers le .venv local si jsonschema manque."""
    try:
        import jsonschema  # noqa: F401
        return
    except ModuleNotFoundError:
        pass

    if os.environ.get("_VALIDATE_MANIFESTS_REEXEC") == "1":
        return

    candidates = [
        REPO_ROOT / ".venv" / "Scripts" / "python.exe",
        REPO_ROOT / ".venv" / "bin" / "python",
    ]
    for venv_python in candidates:
        if venv_python.is_file():
            env = os.environ.copy()
            env["_VALIDATE_MANIFESTS_REEXEC"] = "1"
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


DEFAULT_SCHEMA = REPO_ROOT / "schemas" / "manifest.schema.json"
DEFAULT_TAXONOMY = REPO_ROOT / "themes" / "taxonomy.json"
DEFAULT_THEMES_DIR = REPO_ROOT / "themes"


def format_json_path(path: Any) -> str:
    """Formate un chemin d'erreur jsonschema de façon lisible."""
    parts = list(path)
    if not parts:
        return "<racine>"
    rendered = []
    for part in parts:
        if isinstance(part, int):
            rendered.append(f"[{part}]")
        else:
            if rendered:
                rendered.append(f".{part}")
            else:
                rendered.append(str(part))
    return "".join(rendered)


def resolve_theme_dir(target: str, themes_dir: Path) -> Path:
    """Résout un argument CLI (dossier, ID de thème ou manifest.json) en dossier de thème."""
    raw = Path(target)
    if raw.is_file() and raw.name == "manifest.json":
        return raw.resolve().parent
    if raw.is_dir():
        return raw.resolve()
    candidate = themes_dir / target
    if candidate.is_dir():
        return candidate.resolve()
    return raw.resolve()


def discover_theme_dirs(
    themes_dir: Path,
    taxonomy_path: Path,
    strict_all: bool,
) -> tuple[list[Path], list[str]]:
    """Retourne les dossiers de thèmes à valider et les éventuelles erreurs de découverte."""
    errors: list[str] = []
    if strict_all:
        if not taxonomy_path.is_file():
            return [], [f"Taxonomie introuvable : {taxonomy_path}"]
        try:
            taxonomy = json.loads(taxonomy_path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            return [], [f"Impossible de lire la taxonomie {taxonomy_path} : {exc}"]
        theme_ids = [item["id"] for item in taxonomy.get("themes", [])]
        return [themes_dir / tid for tid in theme_ids], errors

    if not themes_dir.is_dir():
        return [], [f"Répertoire des thèmes introuvable : {themes_dir}"]

    found: list[Path] = []
    for entry in sorted(themes_dir.iterdir()):
        if not entry.is_dir():
            continue
        if (entry / "manifest.json").exists() or (entry / "dossier.md").exists():
            found.append(entry)
    return found, errors


def validate_theme_dir(
    theme_dir: Path,
    validator: Draft7Validator,
    min_words: int,
    tolerance: float,
    strict_urls: bool = False,
) -> tuple[list[str], list[str], dict[str, Any]]:
    """Valide un dossier de thème et retourne (liste_erreurs, liste_warnings, metadonnees)."""
    errors: list[str] = []
    warnings: list[str] = []
    info: dict[str, Any] = {
        "theme": theme_dir.name,
        "words": None,
        "variantes": None,
    }

    if not theme_dir.is_dir():
        errors.append(f"Dossier de thème introuvable : {theme_dir}")
        return errors, warnings, info

    # 1. Vérification de dossier.md et du nombre de mots
    dossier_path = theme_dir / "dossier.md"
    if not dossier_path.is_file():
        errors.append("Fichier manquant : dossier.md")
    else:
        try:
            text = dossier_path.read_text(encoding="utf-8")
            word_count = len(text.split())
            info["words"] = word_count
            if word_count < min_words:
                errors.append(
                    f"dossier.md trop court : {word_count} mots (minimum requis : {min_words})"
                )
        except OSError as exc:
            errors.append(f"Impossible de lire dossier.md : {exc}")

    # 2. Vérification et parsing de manifest.json
    manifest_path = theme_dir / "manifest.json"
    if not manifest_path.is_file():
        errors.append("Fichier manquant : manifest.json")
        return errors, warnings, info

    try:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"), parse_float=Decimal)
    except json.JSONDecodeError as exc:
        errors.append(
            f"manifest.json invalide (erreur JSON ligne {exc.lineno}, colonne {exc.colno}) : {exc.msg}"
        )
        return errors, warnings, info
    except OSError as exc:
        errors.append(f"Impossible de lire manifest.json : {exc}")
        return errors, warnings, info

    # 3. Validation stricte contre le schéma JSON (Draft 07)
    manifest_for_schema = json.loads(manifest_path.read_text(encoding="utf-8"))
    schema_errors = sorted(
        validator.iter_errors(manifest_for_schema),
        key=lambda e: (list(e.absolute_path), e.message),
    )
    for err in schema_errors:
        errors.append(f"Schéma [{format_json_path(err.absolute_path)}] : {err.message}")

    if not isinstance(manifest, dict):
        return errors, warnings, info

    # 4. Cohérence theme_id vs nom du dossier
    theme_id = manifest.get("theme_id")
    if isinstance(theme_id, str) and theme_id != theme_dir.name:
        errors.append(
            f"Incohérence theme_id : '{theme_id}' != nom du dossier '{theme_dir.name}'"
        )

    # 4b. Traçabilité des URLs dans diagnostic_france.chiffres_cles
    diag = manifest.get("diagnostic_france")
    if isinstance(diag, dict):
        for c_idx, ch in enumerate(diag.get("chiffres_cles") or []):
            if not isinstance(ch, dict):
                continue
            url = (ch.get("url") or "").strip() if isinstance(ch.get("url"), str) else ""
            if url and not url.startswith(("http://", "https://")):
                errors.append(
                    f"diagnostic_france.chiffres_cles[{c_idx}].url invalide : '{url}' (doit commencer par http:// ou https://)"
                )
            elif not url:
                msg = f"diagnostic_france.chiffres_cles[{c_idx}] ({ch.get('indicateur', '?')}) : url manquante"
                if strict_urls:
                    errors.append(msg)
                else:
                    warnings.append(msg)

    # 5. Contrôles métiers par variante
    variantes = manifest.get("variantes")
    if not isinstance(variantes, list):
        return errors, warnings, info

    info["variantes"] = len(variantes)
    seen_ids: set[str] = set()

    for idx, var in enumerate(variantes):
        if not isinstance(var, dict):
            continue
        var_id = var.get("id", f"<index {idx}>")
        label = f"variante '{var_id}'"

        # Unicité de l'identifiant
        if isinstance(var_id, str):
            if var_id in seen_ids:
                errors.append(f"Identifiant de variante dupliqué : '{var_id}'")
            seen_ids.add(var_id)

        # Cohérence budgétaire (unifiée en Decimal exact avec audit_manifests.py)
        budget = var.get("impact_budgetaire_annuel_mdeur")
        if isinstance(budget, dict):
            d_min = budget.get("depenses_min")
            d_cen = budget.get("depenses_central")
            d_max = budget.get("depenses_max")
            if all(isinstance(v, (int, float, Decimal)) and not isinstance(v, bool) for v in (d_min, d_cen, d_max)):
                if not (Decimal(str(d_min)) <= Decimal(str(d_cen)) <= Decimal(str(d_max))):
                    errors.append(
                        f"{label} : incohérence dépenses ({d_min} <= {d_cen} <= {d_max} non vérifié)"
                    )

            r_min = budget.get("recettes_min")
            r_cen = budget.get("recettes_central")
            r_max = budget.get("recettes_max")
            if all(isinstance(v, (int, float, Decimal)) and not isinstance(v, bool) for v in (r_min, r_cen, r_max)):
                if not (Decimal(str(r_min)) <= Decimal(str(r_cen)) <= Decimal(str(r_max))):
                    errors.append(
                        f"{label} : incohérence recettes ({r_min} <= {r_cen} <= {r_max} non vérifié)"
                    )

            solde = budget.get("solde_net_central")
            if all(isinstance(v, (int, float, Decimal)) and not isinstance(v, bool) for v in (r_cen, d_cen, solde)):
                attendu = Decimal(str(r_cen)) - Decimal(str(d_cen))
                ecart = abs(Decimal(str(solde)) - attendu)
                tol = Decimal(str(tolerance))
                if ecart > tol:
                    errors.append(
                        f"{label} : incohérence solde_net_central "
                        f"({solde} vs recettes_central - depenses_central = {attendu}, "
                        f"écart = {ecart} > tolérance {tol})"
                    )

        # Porte juridique multi-niveaux R5 (si renseignée)
        cj = var.get("contraintes_juridiques")
        if isinstance(cj, dict):
            for err_r5 in verifier_scenarios_juridiques(cj):
                errors.append(f"{label} [R5] : {err_r5}")

        # Absence d'auto-référencement (theme_cible & theme_affecte)
        if isinstance(theme_id, str):
            deps = var.get("dependances_entrantes")
            if isinstance(deps, list):
                for d_idx, dep in enumerate(deps):
                    if isinstance(dep, dict) and dep.get("theme_cible") == theme_id:
                        errors.append(
                            f"{label} : auto-référencement interdit dans "
                            f"dependances_entrantes[{d_idx}].theme_cible ('{theme_id}')"
                        )

            effets = var.get("effets_de_bord_sortants")
            if isinstance(effets, list):
                for e_idx, effet in enumerate(effets):
                    if isinstance(effet, dict) and effet.get("theme_affecte") == theme_id:
                        errors.append(
                            f"{label} : auto-référencement interdit dans "
                            f"effets_de_bord_sortants[{e_idx}].theme_affecte ('{theme_id}')"
                        )

        # Traçabilité des URLs dans benchmarks_references
        bms = var.get("benchmarks_references")
        if isinstance(bms, list):
            for b_idx, bm in enumerate(bms):
                if not isinstance(bm, dict):
                    continue
                url = (bm.get("url") or "").strip() if isinstance(bm.get("url"), str) else ""
                if url and not url.startswith(("http://", "https://")):
                    errors.append(
                        f"{label} : benchmarks_references[{b_idx}].url invalide : '{url}' (doit commencer par http:// ou https://)"
                    )
                elif not url:
                    msg = f"{label} : benchmarks_references[{b_idx}] ({bm.get('pays', '?')}) : url manquante"
                    if strict_urls:
                        errors.append(msg)
                    else:
                        warnings.append(msg)

    return errors, warnings, info


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description=(
            "Valide les livrables de thèmes (dossier.md et manifest.json) "
            "du projet « Programme Présidentiel 2027 »."
        ),
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
    )
    parser.add_argument(
        "targets",
        nargs="*",
        help=(
            "Chemin(s) de dossier de thème (ex. themes/01-energie-climat), "
            "identifiant(s) de thème, ou chemin(s) vers un manifest.json. "
            "Si omis, valide tous les thèmes présents contenant dossier.md ou manifest.json."
        ),
    )
    parser.add_argument(
        "--schema",
        type=Path,
        default=DEFAULT_SCHEMA,
        help="Chemin vers le schéma JSON Draft-07 de validation.",
    )
    parser.add_argument(
        "--min-words",
        type=int,
        default=2500,
        help="Nombre minimal de mots requis dans dossier.md.",
    )
    parser.add_argument(
        "--tolerance",
        type=float,
        default=0.0,
        help="Tolérance numérique maximale sur |solde_net_central - (recettes_central - depenses_central)| (0.0 exact Decimal, aligné sur audit_manifests.py).",
    )
    parser.add_argument(
        "--strict-all",
        action="store_true",
        help="Exige la présence et la validation des 18 thèmes listés dans themes/taxonomy.json.",
    )
    parser.add_argument(
        "--strict-urls",
        action="store_true",
        help="Traite l'absence de champ url dans chiffres_cles et benchmarks_references comme une erreur bloquante.",
    )
    parser.add_argument(
        "-v",
        "--verbose",
        action="store_true",
        help="Affiche les détails de chaque thème validé avec succès.",
    )
    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()

    schema_path: Path = args.schema
    if not schema_path.is_file():
        print(f"Erreur : schéma introuvable : {schema_path}", file=sys.stderr)
        return 2

    try:
        schema = json.loads(schema_path.read_text(encoding="utf-8"))
        Draft7Validator.check_schema(schema)
    except Exception as exc:
        print(f"Erreur : schéma JSON invalide ({schema_path}) : {exc}", file=sys.stderr)
        return 2

    validator = Draft7Validator(schema)

    if args.targets:
        theme_dirs = [resolve_theme_dir(t, DEFAULT_THEMES_DIR) for t in args.targets]
    else:
        theme_dirs, disc_errors = discover_theme_dirs(
            DEFAULT_THEMES_DIR,
            DEFAULT_TAXONOMY,
            args.strict_all,
        )
        if disc_errors:
            for msg in disc_errors:
                print(f"Erreur : {msg}", file=sys.stderr)
            return 2

    if not theme_dirs:
        print("Aucun thème avec dossier.md ou manifest.json trouvé dans themes/. Rien à valider.")
        return 0

    total = len(theme_dirs)
    passed = 0
    failed = 0

    for theme_dir in theme_dirs:
        errors, warnings, info = validate_theme_dir(
            theme_dir,
            validator=validator,
            min_words=args.min_words,
            tolerance=args.tolerance,
            strict_urls=args.strict_urls,
        )
        if errors:
            failed += 1
            print(f"[ECHEC] {info['theme']} ({len(errors)} erreur(s))")
            for err in errors:
                print(f"  - {err}")
            for w in warnings:
                print(f"  [WARN] {w}")
        else:
            passed += 1
            if args.verbose or args.targets or warnings:
                print(
                    f"[OK] {info['theme']} "
                    f"(dossier: {info['words']} mots, variantes: {info['variantes']}"
                    f"{f', {len(warnings)} warning(s) url' if warnings else ''})"
                )
            for w in warnings:
                print(f"  [WARN] {w}")

    print(f"\nRésumé : {passed}/{total} thème(s) valide(s), {failed} en échec.")
    return 1 if failed > 0 else 0


if __name__ == "__main__":
    raise SystemExit(main())
