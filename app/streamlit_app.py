"""Point d'entrée de l'explorateur Visions France."""

import sys
from collections import Counter
from pathlib import Path

import streamlit as st

# Le lanceur Streamlit ajoute app/ au chemin d'import, y compris hors de la racine.
ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from app import charts
from app.data_loader import load_data
from app.documents import correction_rows, exports, label, markdown, number
from app.engine import (
    CONFLICT, CONVENTION, FLOWS, IMPACT, KINDS, LEVELS, SYNERGY, TENSION,
    Engine, choices,
)
from app.readers import document, explorer

TABS = ("Explorateur par thème", "Programme à la carte", "Comparateur", "Carte des interdépendances")
MACRO = {
    "croissance_pib": "Croissance du PIB", "inflation": "Inflation", "emploi": "Emploi",
    "emissions_ges": "Émissions de GES", "inegalites": "Inégalités",
}
TRENDS = {
    "fortement_positif": "Très positif", "positif": "Positif", "neutre": "Neutre",
    "negatif": "Négatif", "fortement_negatif": "Très négatif", "incertain": "Incertain",
}


def plot(fig, alt):
    st.plotly_chart(fig, alt=alt, config={"displaylogo": False, "responsive": True})


def switch_to_explorer():
    st.session_state.workspace = TABS[0]


def load_preset(programs, theme_ids):
    pid = st.session_state.preset
    selected = choices(programs[pid]) if pid else {}
    for tid in theme_ids:
        st.session_state[f"choice_{tid}"] = selected.get(tid)


def manual_edit():
    st.session_state.preset = None


def reset(theme_ids):
    manual_edit()
    load_preset({}, theme_ids)


def current_selection(theme_ids):
    return {t: st.session_state[f"choice_{t}"] for t in theme_ids if st.session_state.get(f"choice_{t}")}


def show_budget(result, engine, has_model):
    with st.grid(2, min_column_width=240):
        for title, amounts in (("Solde net annuel brut", result.raw), ("Solde net ajusté", result.adjusted)):
            net = amounts["solde_net"]
            st.metric(title + " · Md€", number(net["central"], True), border=True,
                      help=f"Min {number(net['min'])} · Max {number(net['max'])} · Hors corrélations")
    st.caption(CONVENTION)
    with st.grid(2, min_column_width=410) as grid:
        with grid.cell():
            plot(charts.gauge(result), "Solde ajusté par rapport à zéro, en milliards d’euros par an.")
        with grid.cell():
            plot(charts.budget_table(result, st.context.theme.type == "dark"),
                 "Dépenses, recettes et soldes avant et après consolidation, des bornes au central.")
    counts = Counter(c["motif"] for c in result.corrections)
    st.markdown("**Corrections actives** · Doubles comptes "
                f"**{counts['double_compte']}** · Déjà voté **{counts['deja_vote']}** · "
                f"Périmètre SEC **{counts['perimetre_sec']}**")
    if not has_model:
        st.warning("Modèle absent. Aucune correction ne peut être vérifiée.")
    if result.corrections:
        if counts["double_compte"]:
            intermediate = result.raw["solde_net"]["central"] + result.net_change("double_compte")
            st.caption(f"Solde central après les seuls doubles comptes · {number(intermediate, True)} Md€/an")
        st.table(correction_rows(result), hide_index=True,
                 alt="Effet central de chaque correction sur les deux flux et sur le solde.")
        with st.expander("Justifications et variations min / central / max"):
            for c in result.corrections:
                names = [engine.variants[v]["nom"] for v in c["variantes_requises"]]
                st.markdown(f"**{c['id']}** · {' + '.join(names)}")
                for key, name in zip(FLOWS, ("Dépenses", "Recettes")):
                    values = " / ".join(number(c["delta_" + key][l], True) for l in LEVELS)
                    st.caption(f"Δ {name} · {values}")
                st.markdown(markdown(c["justification"]))
    flagged = [engine.owner[v][:2] for v, tags in result.mentions.items() if set(tags) - {"SEC 2010"}]
    if flagged:
        st.warning("Mentions de trésorerie, prêts, garanties ou opérations hors solde dans les thèmes "
                   + ", ".join(sorted(flagged)) + ". Vérifier les hypothèses avant de conclure sur le déficit.")
    with st.expander("Ventilation des dépenses et mentions comptables"):
        st.caption("Dépenses centrales brutes par type. Les corrections sans ventilation restent séparées.")
        plot(charts.spending(result.spending), "Répartition des dépenses centrales brutes par type de dépense.")
        if result.mentions:
            st.table([{"Thème": engine.owner[v][:2], "Variante": engine.variants[v]["nom"],
                       "Repères dans les hypothèses": " · ".join(tags) or "Non renseigné"}
                      for v, tags in sorted(result.mentions.items(), key=lambda item: engine.owner[item[0]])],
                     hide_index=True, alt="Mentions comptables repérées dans les variantes retenues.")


def show_alerts(alerts, labels):
    st.subheader("Compatibilité des choix", anchor=False)
    st.caption("Un signal par paire de thèmes et catégorie, ou par ressource partagée. "
               "Une condition suspensive exige une vérification avant engagement.")
    for kind, render, title in (
        (CONFLICT, st.error, CONFLICT),
        (TENSION, st.warning, "Tensions / dépendances à surveiller"),
        (SYNERGY, st.success, "Synergies activées"),
    ):
        rows = alerts[kind]
        if rows:
            render(f"{title} · **{len(rows)}**")
        else:
            st.badge(f"{title} · 0", color={CONFLICT: "red", TENSION: "orange", SYNERGY: "green"}[kind])
            continue
        with st.expander("Détail · " + title, expanded=kind == CONFLICT,
                         key=f"detail_{kind}", on_change="rerun") as panel:
            if not panel.open:
                continue
            query = st.text_input("Filtrer par thème, référence ou mot-clé", key=f"filter_{kind}").casefold()
            with st.container(height=380, border=False):
                for row in rows:
                    heading = " ↔ ".join(labels[t] for t in row["themes"])
                    if row["ressource"]:
                        heading = row["ressource"] + " · " + heading
                    if query not in (heading + str(row["motifs"])).casefold():
                        continue
                    st.markdown(f"**{heading}**")
                    for reason in row["motifs"]:
                        origin = reason["origine"]
                        if "theme_source" in reason:
                            origin = reason["theme_source"][:2] + " · " + origin
                        st.markdown(markdown(f"- **{origin}** — {reason['detail']}"))
                    st.divider()


def configurator(data, engine, programs):
    st.header(TABS[1], anchor=False)
    labels = data.labels
    left, right = st.columns([3, 1], vertical_alignment="bottom")
    left.selectbox(
        "Charger un méta-programme", list(programs), index=None, key="preset",
        format_func=lambda pid: programs[pid]["nom"], placeholder="Sélection personnalisée",
        on_change=load_preset, args=(programs, list(labels)), persist_state="session",
        disabled=not programs,
    )
    right.button("Réinitialiser", icon=":material/restart_alt:", key="reset", width="stretch",
                 on_click=reset, args=(list(labels),))
    selection = current_selection(labels)
    result = engine.calculate(selection)
    with st.grid(4, min_column_width=185):
        st.metric("Thèmes retenus", f"{len(selection)} / {len(labels)}", border=True)
        for kind in KINDS:
            st.metric(kind, len(result.alerts[kind]), border=True)
    if len(selection) < len(labels):
        st.caption("Budget partiel · Seuls les choix renseignés sont additionnés. "
                   "Un prérequis bloquant sans thème cible choisi est signalé en rouge.")
    if result.alerts[CONFLICT]:
        st.error("Programme incompatible en l’état. Consultez les conflits bloquants sous les choix.")
    if selection:
        show_budget(result, engine, bool(data.model))
    else:
        st.info("Chargez un programme ou choisissez une première variante pour calculer son impact.")
    st.subheader("Choix par thème", anchor=False)
    with st.grid(3, min_column_width=275, border=True) as grid:
        for tid, title in labels.items():
            with grid.cell():
                vid = st.selectbox(title, engine.options[tid], index=None, key=f"choice_{tid}",
                                   format_func=lambda v: engine.variants[v]["nom"],
                                   placeholder="Choisir une variante", on_change=manual_edit,
                                   persist_state="session")
                if vid:
                    v = engine.variants[vid]
                    b = v[IMPACT]
                    st.caption(f"{number(b['solde_net_central'], True)} Md€/an · {label(b['type_depense'])}",
                               help=v["nom"])
    if selection:
        status = "Version de travail non publiée" if data.draft else "Synthèse"
        if not data.model or not data.matrix:
            status = "Synthèse incomplète"
        if len(selection) < len(labels):
            status += f" · Programme partiel ({len(selection)}/{len(labels)})"
        json_bytes, md_bytes = exports(selection, engine.variants, result, f"{status} · {data.source}")
        with st.container(horizontal=True):
            for file, payload, mime in (("json", json_bytes, "application/json"), ("md", md_bytes, "text/markdown")):
                st.download_button("Exporter en " + ("JSON" if file == "json" else "Markdown"),
                                   payload, f"programme.{file}", mime, icon=":material/download:",
                                   on_click="ignore")
    show_alerts(result.alerts, labels)


def macro_profile(engine, program, key):
    impacts = [engine.variants[v].get("impacts_macro", {}).get(key, {}) for v in choices(program).values()]
    counts = Counter(impact.get("tendance") for impact in impacts)
    return " · ".join(f"{counts[k]} {name.lower()}" for k, name in TRENDS.items() if counts[k]) or "Non renseigné"


def compare_budget(programs, results):
    rows = []
    for name, result in results.items():
        for state, amounts in (("Brut", result.raw), ("Ajusté", result.adjusted)):
            rows.append({
                "Programme": name, "Périmètre": state,
                **{title: " / ".join(number(amounts[k][l]) for l in LEVELS)
                   for k, title in zip((*FLOWS, "solde_net"), ("Dépenses", "Recettes", "Solde net"))},
            })
        p = programs[name]
        if "budget" in p and (result.adjusted != p["budget"] or
                              [c["id"] for c in result.corrections] != p.get("corrections_appliquees", [])):
            st.error(f"{name} · Les montants recalculés ou les corrections divergent de la synthèse.")
    st.caption("Min / central / max · " + CONVENTION)
    st.table(rows, hide_index=True, alt="Comparaison des flux bruts et ajustés des méta-programmes.")
    st.markdown("**Du solde brut au solde ajusté** · Effets centraux signés en Md€/an")
    bridge = []
    for name, result in results.items():
        raw = result.raw["solde_net"]["central"]
        bridge.append({
            "Programme": name, "Brut": number(raw),
            "Δ doubles comptes": number(result.net_change("double_compte"), True),
            "Net des doubles comptes": number(raw + result.net_change("double_compte")),
            "Δ déjà voté": number(result.net_change("deja_vote"), True),
            "Δ périmètre SEC": number(result.net_change("perimetre_sec"), True),
            "Ajusté": number(result.adjusted["solde_net"]["central"]),
        })
    st.table(bridge, hide_index=True, alt="Effet distinct des doubles comptes et des autres corrections.")
    corrections = [{"Programme": name, **row}
                   for name, result in results.items() for row in correction_rows(result)]
    if corrections:
        with st.expander("Détail des corrections par programme"):
            st.table(corrections, hide_index=True, alt="Décomposition du passage du brut à l’ajusté.")


def review_panel(review):
    with st.expander("Critique finale · synthèse et réserves", key="review", on_change="rerun") as panel:
        if not panel.open:
            return
        issues = review.get("blocking_issues", [])
        warnings = review.get("warnings", [])
        resolutions = {r["issue_id"]: r["correction"] for r in review.get("resolutions", [])}
        st.markdown(f"**{len(issues)} points bloquants relevés** · {len(resolutions)} réponses documentées "
                    f"· {len(warnings)} avertissements")
        for analysis in review.get("analyses", []):
            st.markdown("**" + analysis["programme_id"] + "**")
            st.markdown(markdown(analysis["analyse"]))
            for guard in analysis.get("garde_fous", []):
                st.markdown("- " + markdown(guard))
        for item in issues + warnings:
            st.markdown(markdown(f"**{item['id']}** — {item['constat']}"))
            st.caption(item.get("recommandation", ""))
            if item["id"] in resolutions:
                st.markdown(markdown("**Réponse** — " + resolutions[item["id"]]))


def comparator(data, engine):
    st.header("Comparateur des méta-programmes", anchor=False)
    programs = {f"P{i}": p for i, p in enumerate(data.programs, 1)}
    if programs:
        results = {name: engine.calculate(choices(p)) for name, p in programs.items()}
        with st.grid(2, min_column_width=290):
            for name, p in programs.items():
                st.markdown(f"**{name}** · {p['nom']}")
        with st.grid(2, min_column_width=395) as grid:
            with grid.cell():
                st.markdown("**Budgets annuels à cinq ans**")
                plot(charts.comparison(results), "Flux centraux bruts hachurés et flux ajustés par programme.")
            if any(row.get("dette_pib_pct") is not None
                   for p in programs.values() for row in p.get("calendrier", [])):
                with grid.cell():
                    st.markdown("**Trajectoire de dette**")
                    plot(charts.debt(programs), "Dette en pourcentage du PIB, de l’an 1 à l’an 5.")
        compare_budget(programs, results)
        st.subheader("Profil macroéconomique", anchor=False)
        st.caption("Nombre d’appréciations par tendance dans les variantes sélectionnées. "
                   "Ces appréciations qualitatives ne déterminent pas un effet macroéconomique agrégé.")
        rows = [{"Indicateur": title, **{name: macro_profile(engine, p, k) for name, p in programs.items()}}
                for k, title in MACRO.items()]
        st.table(rows, hide_index=True, alt="Répartition des appréciations qualitatives par indicateur.")
        with st.expander("Dette, taux OAT et risque de refinancement"):
            st.caption("Hypothèses communes du modèle macro")
            st.markdown(markdown(data.model.get("charge_oat_et_spread", "Non renseigné")))
        for key, title in (("vision", "Vision"), ("financement", "Financement complémentaire"),
                           ("passage_sec_tresorerie", "SEC 2010 et besoin de trésorerie"),
                           ("talon_achille", "Talon d’Achille")):
            with st.expander(title, key=f"compare_{key}", on_change="rerun") as panel:
                if panel.open:
                    st.table([{name: p.get(key, "Non renseigné") for name, p in programs.items()}],
                             hide_index=True, alt=title + " de chacun des programmes.")
        with st.expander("Calendrier et dette · An 1 à An 5", key="calendar", on_change="rerun") as panel:
            if panel.open:
                years = {name: {r["an"]: r for r in p.get("calendrier", [])} for name, p in programs.items()}
                timeline = []
                for year in range(1, 6):
                    row = {"Année": f"An {year}"}
                    for name, calendar in years.items():
                        item = calendar.get(year, {})
                        debt = item.get("dette_pib_pct")
                        prefix = f"**Dette / PIB · {number(debt)} %** — " if debt is not None else ""
                        row[name] = prefix + item.get("mesures", "Non renseigné")
                    timeline.append(row)
                st.table(timeline, hide_index=True, alt="Calendrier des mesures et dette annuelle de chaque programme.")
        with st.expander("Les choix et leurs ajustements", key="adjustments", on_change="rerun") as panel:
            if panel.open:
                theme = st.selectbox("Comparer sur un thème", list(data.themes),
                                     format_func=data.labels.__getitem__, key="compare_theme")
                for name, p in programs.items():
                    choice = next(c for c in p["choix"] if c["theme_id"] == theme)
                    st.markdown(f"**{name} · {engine.variants[choice['variante_id']]['nom']}**")
                    st.markdown(markdown(choice.get("ajustement", "")))
    else:
        st.info("Aucun scénario consolidé disponible.")
    st.subheader("Documents de synthèse", anchor=False)
    document(data, "coherence-budgetaire.md", "Cohérence budgétaire")
    document(data, "scenarios-globaux.md", "Scénarios globaux")
    if data.review:
        review_panel(data.review)


def map_view(data, engine, programs):
    st.header(TABS[3], anchor=False)
    labels = data.labels
    left, right = st.columns(2)
    focus = left.selectbox("Voisinage d’un thème", list(labels), format_func=labels.__getitem__,
                           index=None, placeholder="Vue globale", key="focus")
    selected = right.selectbox("Surligner un méta-programme", list(programs),
                               format_func=lambda pid: programs[pid]["nom"], index=None,
                               placeholder="Aucun surlignage", key="highlight")
    highlight = choices(programs[selected]) if selected else {}
    kinds = st.pills("Types de liens", KINDS, default=list(KINDS), selection_mode="multi", key="kinds")
    origins = sorted({e.family for e in engine.edges if e.kind in kinds})
    chosen_origins = st.multiselect("Origine des liens", origins, key="origins",
                                    placeholder="Toutes les origines, y compris les goulots")
    active_only = selected and st.toggle("Liens actifs uniquement", key="active_only")
    edges = [e for e in engine.edges if e.kind in kinds and (not focus or focus in (e.left, e.right))
             and (not chosen_origins or e.family in chosen_origins)
             and (not active_only or e.active(highlight))]
    if edges:
        st.caption("Les numéros renvoient aux thèmes. La taille et la couleur des nœuds suivent le nombre "
                   "de voisins. Survolez le centre d’un lien pour en lire un exemple. "
                   "Un trait épais indique un lien actif dans le programme surligné.")
        plot(charts.network(labels, engine.edges, edges, highlight, focus),
             f"{len(edges)} relations regroupées par paire et type. Le détail figure sous la carte.")
        st.subheader("Relations retenues", anchor=False)
        query = st.text_input("Filtrer le tableau par variante, ressource ou mot-clé", key="search").casefold()
        rows = []
        for e in edges:
            row = {
                "Type": e.kind, "De": labels[e.left], "Vers": labels[e.right],
                "Variante A": engine.variants[e.a]["nom"],
                "Variante B": engine.variants[e.b]["nom"] if e.b else "Toutes",
                "Origine": e.origin, "Ressource": e.resource, "Explication": e.detail,
            }
            if highlight:
                row = {"Actif": "Oui" if e.active(highlight) else "Non", **row}
            if query in " ".join(row.values()).casefold():
                rows.append(row)
        st.caption(f"{len(rows)} relations sur {len(edges)} · Les goulots sont détaillés par paire de variantes.")
        if rows:
            st.dataframe(rows, hide_index=True, height=440,
                         column_config={"Explication": st.column_config.TextColumn(width="large")},
                         alt="Variantes, ressources en compétition, motifs et arbitrages des liens filtrés.")
    else:
        st.info("Aucun lien pour ces filtres.")
    document(data, "rapport-interdependances.md", "Rapport sur les interdépendances")


st.set_page_config(page_title="Visions France · Programme 2027–2037", page_icon=":material/hub:", layout="wide")
st.html("""
<style>
.st-key-identity {border-inline-start: .25rem solid #427ace; padding-inline-start: .85rem;}
.st-key-workspace h2 {letter-spacing: -.025em;}
.st-key-workspace table {font-variant-numeric: tabular-nums;}
.st-key-workspace a {text-underline-offset: .15em; overflow-wrap: anywhere;}
</style>
""")
try:
    data = load_data()
    engine = Engine(data.manifests, data.matrix, data.model)
    programs = {p["id"]: p for p in data.programs}
    with st.sidebar:
        with st.container(key="identity", gap="xsmall"):
            st.title("Visions France", anchor=False)
            st.caption("Programme présidentiel · 2027–2037")
        theme = st.selectbox("Explorer un thème", list(data.themes), format_func=data.labels.__getitem__,
                             key="theme", on_change=switch_to_explorer, required=True)
        st.caption(f"{len(data.themes)} thèmes · {len(engine.variants)} variantes · {len(programs)} scénarios")
        st.divider()
        if data.draft:
            st.warning("Synthèse de travail non publiée. Les scénarios restent soumis à la revue finale.")
        if not data.matrix or not data.model or not programs:
            st.warning("Synthèse incomplète. Les contrôles et les comparaisons sont limités aux données disponibles.")
        with st.expander("Sources et méthode"):
            st.caption("Taxonomie et manifestes sectoriels · themes/")
            st.caption("Dossier de consolidation")
            st.code(data.source, language=None)
            st.markdown(CONVENTION)
    if data.draft:
        st.badge("Scénarios de travail · publication en attente", color="orange", icon=":material/schedule:")
    tabs = st.tabs(TABS, key="workspace", on_change="rerun")
    if tabs[0].open:
        with tabs[0]:
            explorer(data, theme)
    if tabs[1].open:
        with tabs[1]:
            configurator(data, engine, programs)
    if tabs[2].open:
        with tabs[2]:
            comparator(data, engine)
    if tabs[3].open:
        with tabs[3]:
            map_view(data, engine, programs)
except (OSError, ValueError, KeyError) as error:
    st.error(f"Vérifiez les fichiers du projet. {error}", title="Lecture ou consolidation impossible")
