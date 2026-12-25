#!/usr/bin/env python3
"""Migration structurelle atomique R2 des 180 fiches politiques vers le contrat V3.

Opérations effectuées sans aucune requalification sémantique :
1. Archive les estimations interpolées V2 supprimées dans
   `politique/archives/v2_estimations_historiques.json`.
2. Migre atomiquement (via `.tmp` puis `os.replace`) les 10 fichiers de
   `politique/alignements/*.json` (180 fiches) :
   - Ajoute `statut_qualification = "indeterminee"`.
   - Initialise les 4 masses (R3) sans inventer d'information :
     `hors_spectre_etabli_pct = hors_spectre_pct`, `indetermine_pct = 0`,
     `reoriente_inter_themes_pct = 0` (ou `null` si `non_documente`).
   - Ajoute `transfert_budgetaire` avec `statut = "indetermine"` et
     `table_externe_reconciliee = null`.
   - Force `chiffrage_interpole = null` (abolition R1).
"""

from __future__ import annotations

import json
import os
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
ALIGN_DIR = ROOT / "politique" / "alignements"
ARCHIVE_PATH = ROOT / "politique" / "archives" / "v2_estimations_historiques.json"

R2_JUSTIFICATION = (
    "Migration structurelle atomique V3--1 (R2) : transférabilité budgétaire en attente "
    "de qualification V3 ; toute interpolation linéaire par poids_pct est abolie (R1)."
)


def _atomic_write_json(path: Path, payload: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(f"{path.name}.tmp")
    tmp.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    os.replace(tmp, path)


def migrate() -> dict[str, Any]:
    files = sorted(ALIGN_DIR.glob("*.json"))
    if len(files) != 10:
        raise ValueError(f"10 fichiers d'acteurs attendus, trouvé {len(files)}")

    suppressed_estimations: list[dict[str, Any]] = []
    migrated_buffers: list[tuple[Path, list[dict[str, Any]]]] = []
    total_cards = 0

    for path in files:
        cards = json.loads(path.read_text(encoding="utf-8-sig"))
        if not isinstance(cards, list) or len(cards) != 18:
            raise ValueError(f"{path.name} : 18 fiches attendues")
        new_cards: list[dict[str, Any]] = []
        for card in cards:
            total_cards += 1
            link = dict(card["rattachement_vision_france"])
            old_interp = link.get("chiffrage_interpole")
            if old_interp is not None:
                suppressed_estimations.append({
                    "acteur_id": card["acteur_id"],
                    "theme_id": card["theme_id"],
                    "mode": link["mode"],
                    "ponderation_variantes": link["ponderation_variantes"],
                    "hors_spectre_pct_v2": link["hors_spectre_pct"],
                    "chiffrage_interpole_v2_supprime": old_interp,
                    "motif_suppression": (
                        "Correction méthodologique R1/R2 : abolition de l'interpolation "
                        "financière linéaire par poids_pct ; l'accès au budget exige une "
                        "qualification transfert_budgetaire réconciliée."
                    ),
                })

            if link["mode"] == "non_documente":
                hs_val = None
                u_val = None
                t_val = None
            else:
                hs_val = link.get("hors_spectre_etabli_pct", link["hors_spectre_pct"])
                u_val = link.get("indetermine_pct", 0)
                t_val = link.get("reoriente_inter_themes_pct", 0)

            new_link = {
                "mode": link["mode"],
                "ponderation_variantes": link["ponderation_variantes"],
                "hors_spectre_pct": hs_val,
                "hors_spectre_etabli_pct": hs_val,
                "indetermine_pct": u_val,
                "reoriente_inter_themes_pct": t_val,
                "degre_proximite": link["degre_proximite"],
                "transfert_budgetaire": {
                    "statut": "indetermine",
                    "mecanismes_couverts": [],
                    "perimetre_identique": None,
                    "financements_documentes": None,
                    "calibrage_comparable": None,
                    "table_externe_reconciliee": None,
                    "justification": R2_JUSTIFICATION,
                },
                "chiffrage_interpole": None,
                "convergences": link["convergences"],
                "divergences_et_hors_spectre": link["divergences_et_hors_spectre"],
                "angles_morts": link["angles_morts"],
            }
            if "reorientations_f1" in link:
                new_link["reorientations_f1"] = link["reorientations_f1"]
            if "exclusions_f3" in link:
                new_link["exclusions_f3"] = link["exclusions_f3"]

            new_card: dict[str, Any] = {
                "acteur_id": card["acteur_id"],
                "theme_id": card["theme_id"],
                "date_consultation": card["date_consultation"],
                "millesime_source": card["millesime_source"],
                "statut_qualification": "indeterminee",
            }
            if "mention_fallback" in card:
                new_card["mention_fallback"] = card["mention_fallback"]
            new_card["mesures_phares"] = card["mesures_phares"]
            new_card["rattachement_vision_france"] = new_link
            new_cards.append(new_card)

        migrated_buffers.append((path, new_cards))

    # 1. Archiver l'instantané V2 des estimations supprimées avant d'écrire les fichiers migrés
    #    (ne jamais écraser une archive déjà peuplée si le script est relancé de manière idempotente).
    if suppressed_estimations or not ARCHIVE_PATH.is_file():
        archive_payload = {
            "schema_version": "v2-archive-estimations-1.0",
            "date_archivage": "2026-12-25",
            "motif": (
                "Archive historique V2 des estimations budgétaires interpolées supprimées lors de "
                "la migration atomique R2 (Phase V3--1). La suppression résulte de la correction "
                "méthodologique R1 abolissant toute multiplication linéaire d'agrégats par poids_pct."
            ),
            "total_fiches_migrees": total_cards,
            "nb_estimations_v2_supprimees": len(suppressed_estimations),
            "estimations_supprimees": suppressed_estimations,
        }
        _atomic_write_json(ARCHIVE_PATH, archive_payload)

    # 2. Promotion atomique fichier par fichier
    for path, cards in migrated_buffers:
        _atomic_write_json(path, cards)

    return {
        "files_migrated": len(migrated_buffers),
        "cards_migrated": total_cards,
        "v2_estimations_archived": len(suppressed_estimations),
    }


def main() -> int:
    summary = migrate()
    print(
        f"OK : {summary['cards_migrated']} fiches ({summary['files_migrated']} acteurs) migrées "
        f"atomiquement vers le contrat V3 ; {summary['v2_estimations_archived']} estimation(s) V2 archivée(s)."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
