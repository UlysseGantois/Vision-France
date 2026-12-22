"""Mise en forme, lecture par sections et export du programme sans état d'interface."""

import json
import re
from decimal import Decimal

from app.engine import CONVENTION, FLOWS, LEVELS, MOTIVES, Result

LABELS = {"depenses": "Dépenses", "recettes": "Recettes", "solde_net": "Solde net"}
TYPES = {
    "investissement_productif": "Investissement productif",
    "mixte": "Mixte",
    "fonctionnement": "Fonctionnement",
    "transfert": "Transfert",
    "neutre": "Neutre",
}


def label(key: str) -> str:
    return TYPES.get(key, key.replace("_", " ").capitalize())


def number(value, signed=False) -> str:
    """Deux décimales au minimum, sans arrondir les petits écarts de consolidation."""
    integer, _, decimals = format(value, "f").partition(".")
    sign = "+" if signed and value > 0 else ""
    return f"{sign}{integer},{decimals.rstrip('0').ljust(2, '0')}"


def sections(text: str) -> list[tuple[str, str]]:
    """Découper aux titres de niveau 2, en conservant préambule, tableaux et blocs de code."""
    result = []
    title, lines, fence = "Préambule", [], ""
    for line in text.splitlines():
        stripped = line.lstrip()
        if fence:
            if stripped.startswith(fence):
                fence = ""
        elif stripped.startswith(("~~~", "```")):
            fence = stripped[:3]
        elif match := re.match(r"^##\s+(.+)", line):
            if lines or title != "Préambule":
                result.append((title, "\n".join(lines).strip()))
            title, lines = match[1].strip(), []
            continue
        lines.append(line)
    result.append((title, "\n".join(lines).strip()))
    return result


def markdown(text: str) -> str:
    """Échapper les dollars monétaires, préserver les formules et les blocs délimités."""
    return re.sub(
        r"(```[\s\S]*?```|~~~[\s\S]*?~~~|`[^`\n]*`|\$\$[\s\S]*?\$\$|"
        r"(?<!\\)\$(?=[^\s\d$])[^$\n]*?[^\s$]?\$)|(?<![\\$])\$(?!\$)",
        lambda m: m[1] or r"\$", text,
    )


def budget_rows(amounts: dict) -> list[dict]:
    return [{"Flux": name, **{l.capitalize(): number(amounts[key][l]) for l in LEVELS}}
            for key, name in LABELS.items()]


def correction_rows(result: Result) -> list[dict]:
    rows = []
    for c in result.corrections:
        d, r = (c["delta_" + k] for k in FLOWS)
        rows.append({
            "Réf.": c["id"], "Motif": MOTIVES.get(c["motif"], c["motif"]),
            "Δ dépenses": number(d["central"], True), "Δ recettes": number(r["central"], True),
            "Δ solde": number(r["central"] - d["central"], True),
        })
    return rows


def _json_number(value):
    if not isinstance(value, Decimal) or Decimal(str(float(value))) != value:
        raise ValueError(f"Conversion JSON sans perte impossible pour {value}")
    return float(value)


def _table(rows: list[dict]) -> str:
    def line(cells):
        return "| " + " | ".join(str(c).replace("|", r"\|").replace("\n", " ") for c in cells) + " |"

    return "\n".join([line(rows[0]), line(["---"] * len(rows[0])), *(line(r.values()) for r in rows)])


def exports(selection: dict, variants: dict, result: Result, source: str) -> tuple[bytes, bytes]:
    chosen = [{"theme_id": tid, "variante_id": vid, "nom": variants[vid]["nom"]}
              for tid, vid in selection.items()]
    payload = {
        "source": source, "convention": CONVENTION, "choix": chosen,
        "budget_brut": result.raw, "budget_ajuste": result.adjusted,
        "variation_solde_central_par_motif": {k: result.net_change(k) for k in MOTIVES},
        "corrections": result.corrections, "depenses_brutes_par_type": result.spending,
        "mentions_comptables": result.mentions, "alertes": result.alerts,
    }
    encoded = json.dumps(payload, indent=2, ensure_ascii=False, allow_nan=False, default=_json_number)
    lines = ["# Programme à la carte", source, CONVENTION, f"## Choix ({len(chosen)})"]
    if chosen:
        lines.append(_table(chosen))
    lines.extend(["## Budget brut", _table(budget_rows(result.raw)), "## Corrections"])
    if result.corrections:
        lines.append(_table(correction_rows(result)))
        for row in result.corrections:
            lines.append(f"**{row['id']}** · {', '.join(row['variantes_requises'])} — {row['justification']}")
    else:
        lines.append("Aucune correction appliquée.")
    lines.extend(["## Budget ajusté", _table(budget_rows(result.adjusted)), "## Dépenses brutes centrales"])
    lines.extend(f"- {label(k)} · {number(v)}" for k, v in result.spending.items())
    lines.append("## Mentions comptables")
    lines.extend(f"- {vid} · {', '.join(tags) or 'Non renseigné'}" for vid, tags in result.mentions.items())
    for kind, alerts in result.alerts.items():
        lines.append(f"## {kind} ({len(alerts)})")
        for alert in alerts:
            lines.append("### " + (alert["ressource"] or " ↔ ".join(alert["themes"])))
            lines.extend(f"- {r['origine']} · {r['detail']}" for r in alert["motifs"])
    return encoded.encode("utf-8"), ("\n\n".join(lines) + "\n").encode("utf-8")
