"""Lecteurs Markdown et fiches de comparaison par thème."""

import re
from urllib.parse import quote

import streamlit as st

from app.documents import LABELS, budget_rows, label, markdown, number, sections
from app.engine import IMPACT, LEVELS, accounting, variant_budget


def reader(text: str, filename: str, key: str):
    parts = sections(text)
    toc, download = st.columns([3, 1], vertical_alignment="bottom")
    selected = toc.selectbox(
        "Table des matières", range(len(parts)), index=None, key=f"toc_{key}",
        placeholder="Toutes les sections", format_func=lambda i: parts[i][0],
    )
    download.download_button("Télécharger le .md", text.encode("utf-8"), filename, "text/markdown",
                             key=f"download_{key}", icon=":material/download:", on_click="ignore")
    for idx, (title, body) in enumerate(parts):
        if selected is not None and selected != idx:
            continue
        with st.expander(title, expanded=selected == idx, on_change="rerun",
                         key=f"part_{key}_{selected}_{idx}") as panel:
            if panel.open:
                st.markdown(markdown(body))


def document(data, filename, title):
    path = data.directory / filename
    if path.is_file():
        with st.expander(title, icon=":material/article:", on_change="rerun", key=filename) as panel:
            if panel.open:
                reader(data.document(filename), filename, path.stem)


def source(row):
    name = row.get("source", "Source non indiquée")
    url = row.get("url", "")
    if url.startswith(("https://", "http://")):
        href = quote(url, safe=":/?&=+#%,-._~")
        name = f"[{name}]({href})"
    st.caption(markdown(name))


def indicators(rows):
    with st.grid(3, min_column_width=265, border=True, gap="small") as grid:
        for row in rows:
            with grid.cell():
                with st.container(gap="xsmall"):
                    value = row["valeur"]
                    # Les indicateurs composites restent lisibles même dans une carte étroite.
                    short = re.split(r"[,;] | \(| dont | et | en | sur | pour | à ", value, maxsplit=1)[0]
                    if len(short) > 16:
                        short = short[:15].rsplit(" ", 1)[0] + "…"
                    st.markdown(f"**{markdown(row['indicateur'])}**")
                    st.metric(f"France · {row['annee']}", short, help=value)
                    if short != value:
                        st.markdown(markdown(value))
                    source(row)


def ideas(rows):
    with st.container(border=True):
        st.subheader("Idées reçues passées au crible", anchor=False)
        for idea in rows:
            with st.expander(markdown(idea["idee_recue"])):
                verdict, *rest = re.split(r"(?<=[.!?])\s+(?=[A-ZÀ-Ü])", idea["realite_empirique"], maxsplit=1)
                st.markdown("**Verdict** — " + markdown(verdict))
                if rest:
                    st.markdown("**Nuance** — " + markdown(rest[0]))
                source(idea)


INSTRUMENTS = {
    "fiscalite": "Fiscalité", "investissement_public": "Investissement public",
    "reglementation": "Réglementation",
    "diplomatie_ue": "Diplomatie et UE", "organisation_etat": "Organisation de l’État",
    "incitation_marche": "Incitation de marché",
}
CONFIDENCE = {
    "eleve_source_officielle": "Élevée · source officielle",
    "moyen_extrapolation": "Moyenne · extrapolation",
    "faible_ordre_grandeur": "Faible · ordre de grandeur",
}
HORIZONS = {
    "court_terme_1_2ans": "1 à 2 ans",
    "moyen_terme_3_5ans": "3 à 5 ans",
    "long_terme_5plus": "5 ans et plus",
}


def variant_card(v, letter):
    b = v[IMPACT]
    amounts = variant_budget(v)
    st.badge(f"Variante {letter} · {label(b['type_depense'])}")
    st.markdown(f"**{v['nom']}**")
    st.caption(v["axe_strategique"])
    st.metric("Solde central · Md€/an", number(amounts["solde_net"]["central"], True))
    st.caption("Confiance · " + CONFIDENCE.get(b.get("niveau_confiance"), "Non précisée"))
    st.caption("Effets · " + HORIZONS.get(b.get("horizon_effet"), "Non précisé"))
    with st.expander("Vision et mécanismes"):
        st.markdown(markdown(v["vision_directrice"]))
        for item in v.get("mecanismes_concrets", []):
            instrument = item["instrument"]
            st.badge(INSTRUMENTS.get(instrument, label(instrument)), color="gray")
            st.markdown(markdown(f"**{item['nom']}** — {item['description']}"))
    with st.expander("Chiffrage et SEC 2010"):
        st.table(budget_rows(amounts), hide_index=True, alt=f"Flux et bornes croisées de {v['nom']}")
        st.caption(" · ".join(accounting(v)) or "Périmètre comptable non précisé")
        st.markdown(markdown(b.get("hypothese_chiffrage", "")))
    with st.expander("Arbitrages et perdants"):
        for item in v.get("arbitrages_et_perdants", []):
            st.markdown(markdown("- " + item))
    with st.expander("Comparaisons internationales"):
        for item in v.get("benchmarks_references", []):
            st.markdown(markdown(f"**{item['pays']} · {item['politique']}**"))
            st.markdown(markdown(item["resultat_observe"]))
            st.markdown("**Transposition en France** — " + markdown(item["condition_transposition_france"]))
            source(item)


def explorer(data, tid):
    manifest = data.manifests[tid]
    diagnostic = manifest["diagnostic_france"]
    st.header(data.labels[tid], anchor=False)
    st.markdown(markdown(diagnostic["constat_synthetique"]))
    st.subheader("La France en chiffres", anchor=False)
    rows = diagnostic["chiffres_cles"]
    indicators(rows[:3])
    if len(rows) > 3:
        with st.expander(f"Voir les {len(rows) - 3} autres indicateurs", key=f"facts_{tid}",
                         on_change="rerun") as panel:
            if panel.open:
                indicators(rows[3:])
    ideas(diagnostic["idees_recues_debunkees"])
    st.subheader("Comparer les variantes", anchor=False)
    st.caption("Md€ constants 2026/an à 5 ans · Solde positif = amélioration · Bornes croisées hors corrélations")
    n_variants = len(manifest["variantes"])
    cols = min(max(n_variants, 2), 6) if n_variants <= 4 else 3
    with st.grid(cols, min_column_width=245, border=True) as grid:
        for i, v in enumerate(manifest["variantes"]):
            with grid.cell():
                variant_card(v, chr(65 + i))
    st.caption("Détail des flux · Min / central / max")
    budgets = {f"Variante {chr(65 + i)}": variant_budget(v) for i, v in enumerate(manifest["variantes"])}
    comparison = [
        {"Flux": title, **{name: " / ".join(number(b[key][level]) for level in LEVELS)
                           for name, b in budgets.items()}}
        for key, title in LABELS.items()
    ]
    st.table(comparison, hide_index=True, alt="Dépenses, recettes et soldes des variantes à cinq ans.")
    st.subheader("Dossier intégral", anchor=False)
    reader(data.dossier(tid), f"{tid}.md", tid)
