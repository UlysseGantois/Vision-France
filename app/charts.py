"""Figures Plotly. Les montants ne passent en flottants qu'au rendu."""

from collections import defaultdict
from functools import lru_cache
from html import escape
from math import ceil
from textwrap import wrap

import networkx as nx
import plotly.graph_objects as go

from app.documents import LABELS, label, number
from app.engine import CONFLICT, KINDS, LEVELS, SYNERGY, TENSION, Edge, Result

BLUE, TEAL, ORANGE, PURPLE = "#427ACE", "#13967F", "#CD7923", "#9170CB"
PALETTE = (BLUE, TEAL, ORANGE, PURPLE)
LINKS = {CONFLICT: ("#D54F59", "solid"), TENSION: (ORANGE, "dot"), SYNERGY: (TEAL, "dash")}


def _style(fig: go.Figure, height=340) -> go.Figure:
    return fig.update_layout(
        height=height, margin=dict(t=16, r=16, b=24, l=12),
        paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
        legend=dict(orientation="h", y=-0.16, x=0),
        separators=", ", hoverlabel=dict(align="left"), font=dict(size=13),
    )


def gauge(result: Result) -> go.Figure:
    net = result.adjusted["solde_net"]
    value = float(net["central"])
    limit = max(1, ceil(max(abs(float(v)) for v in net.values())))
    fig = go.Figure(go.Indicator(
        mode="gauge+number", value=value,
        number=dict(suffix=" Md€", valueformat="+.2f", font=dict(size=25)),
        gauge=dict(
            axis=dict(range=[-limit, limit], tickvals=[-limit, 0, limit], tickwidth=0),
            bar=dict(color=TEAL if value >= 0 else BLUE),
            bgcolor="rgba(125,135,150,0.12)", borderwidth=0,
            threshold=dict(line=dict(color=ORANGE, width=3), thickness=1, value=0),
        ),
        domain=dict(x=[0.1, 0.9], y=[0, 0.87]),
    ))
    return _style(fig, 215)


def budget_table(result: Result, dark: bool) -> go.Figure:
    rows = [(f"{name} · {state}", amounts[key]) for state, amounts in
            (("brut", result.raw), ("ajusté", result.adjusted)) for key, name in LABELS.items()]
    colors = ["rgba(125,135,150,.08)", "rgba(125,135,150,.08)", "rgba(66,122,206,.16)"] * 2
    fig = go.Figure(go.Table(
        columnwidth=[1.65, 1, 1, 1],
        header=dict(values=["Flux · Md€", "Min", "Central", "Max"], fill_color="#27466F",
                    font=dict(color="white", size=13), align=["left", "right"], height=29),
        cells=dict(
            values=[[name for name, _ in rows]] + [[number(b[l]) for _, b in rows] for l in LEVELS],
            align=["left", "right"], height=28, fill_color=[colors],
            font=dict(color="#F0F3F8" if dark else "#1F3553", size=13),
            line_color="rgba(125,135,150,.2)",
        ),
    ))
    return _style(fig, 215).update_layout(margin=dict(l=0, r=0, t=0, b=0))


def spending(amounts: dict) -> go.Figure:
    fig = go.Figure(go.Bar(
        x=[float(v) for v in amounts.values()], y=[label(k) for k in amounts],
        orientation="h", marker_color=BLUE, text=[number(v) for v in amounts.values()],
        hovertemplate="%{y} · %{text} Md€<extra></extra>",
    ))
    fig.update_xaxes(title="Md€ constants 2026/an")
    return _style(fig, 120 + 42 * len(amounts))


def comparison(results: dict[str, Result]) -> go.Figure:
    fig = go.Figure()
    for i, (flow, name) in enumerate(LABELS.items()):
        for attr, state, pattern in (("raw", "brut", "/"), ("adjusted", "ajusté", "")):
            values = [getattr(r, attr)[flow] for r in results.values()]
            fig.add_bar(
                x=list(results), y=[float(v["central"]) for v in values],
                marker_color=PALETTE[i], marker_pattern_shape=pattern, name=f"{name} · {state}",
                customdata=[[number(v[l]) for l in LEVELS] for v in values],
                hovertemplate=("%{x} · %{fullData.name}<br>Min %{customdata[0]} · Central "
                               "%{customdata[1]} · Max %{customdata[2]}<extra></extra>"),
            )
    fig.update_yaxes(title="Md€ constants 2026/an")
    return _style(fig, 400).update_layout(barmode="group")


def debt(programs: dict) -> go.Figure:
    fig = go.Figure()
    for i, (name, p) in enumerate(programs.items()):
        years = p.get("calendrier", [])
        fig.add_scatter(
            x=[f"An {r['an']}" for r in years],
            y=[float(r["dette_pib_pct"]) if r.get("dette_pib_pct") is not None else None for r in years],
            mode="lines+markers", name=name, line_color=PALETTE[i % len(PALETTE)],
            marker=dict(symbol=i, size=9), hovertemplate="%{x} · %{y} % du PIB<extra>%{fullData.name}</extra>",
        )
    fig.update_yaxes(title="Dette / PIB (%)")
    return _style(fig, 400)


@lru_cache(maxsize=8)
def _layout(nodes: tuple, pairs: tuple) -> dict:
    graph = nx.Graph()
    graph.add_nodes_from(nodes)
    graph.add_edges_from(pairs)
    return nx.spring_layout(graph, seed=2027, iterations=120, k=0.65)


def _wrapped(text: str) -> str:
    return "<br>".join(escape(s) for s in wrap(text, 72))


def network(labels: dict, all_edges: list[Edge], edges: list[Edge], highlight: dict,
            focus: str | None) -> go.Figure:
    """Disposition stable entre filtres. Les familles parallèles ont des courbures distinctes."""
    pairs = tuple(sorted({tuple(sorted((e.left, e.right))) for e in all_edges}))
    pos = _layout(tuple(labels), pairs)
    graph = nx.Graph()
    if not focus:
        graph.add_nodes_from(labels)
    grouped = defaultdict(list)
    for edge in edges:
        a, b = sorted((edge.left, edge.right))
        graph.add_edge(a, b)
        grouped[edge.kind, a, b].append(edge)

    fig = go.Figure()
    for kind in KINDS:
        color, dash = LINKS[kind]
        traces = defaultdict(lambda: ([], []))
        mx, my, hints = [], [], []
        for (family, a, b), group in grouped.items():
            if family != kind:
                continue
            active = [e for e in group if e.active(highlight)]
            x, y = pos[a]
            dx, dy = pos[b] - pos[a]
            offset = {CONFLICT: -0.07, TENSION: 0, SYNERGY: 0.07}[kind]
            cx, cy = x + dx / 2 - offset * dy, y + dy / 2 + offset * dx
            xs, ys = traces[bool(active)]
            xs.extend([x, cx, x + dx, None])
            ys.extend([y, cy, y + dy, None])
            mx.append(cx)
            my.append(cy)
            sample = (active or group)[0]
            text = f"<b>{escape(labels[a])} ↔ {escape(labels[b])}</b><br>{kind} · {len(group)} liens"
            if highlight:
                text += f" · {len(active)} actifs"
            text += "<br>" + _wrapped(f"{sample.a} → {sample.b or sample.right}")
            text += "<br>" + _wrapped(f"{sample.origin} · {sample.resource or sample.detail}")
            hints.append(text)
        for i, (active, (xs, ys)) in enumerate(traces.items()):
            fig.add_scatter(
                x=xs, y=ys, mode="lines", name=kind, legendgroup=kind, showlegend=i == 0,
                line=dict(color=color, width=2.8 if active else 1.4, dash=dash, shape="spline"),
                opacity=0.88 if active else (0.13 if highlight else 0.52), hoverinfo="skip",
            )
        if hints:
            fig.add_scatter(x=mx, y=my, mode="markers", marker=dict(size=13, opacity=0),
                            text=hints, hovertemplate="%{text}<extra></extra>", legendgroup=kind,
                            showlegend=False)
    nodes = sorted(graph.nodes)
    degrees = [graph.degree(n) for n in nodes]
    fig.add_scatter(
        x=[pos[n][0] for n in nodes], y=[pos[n][1] for n in nodes],
        mode="markers+text", text=[n[:2] for n in nodes], textfont=dict(color="white", size=13),
        marker=dict(size=[30 + d * 1.45 for d in degrees], color=degrees,
                    colorscale=[[0, "#445B91"], [1, "#00625F"]], showscale=False,
                    line=dict(color=[ORANGE if n == focus else "#DDE5ED" for n in nodes], width=2)),
        hovertext=[f"<b>{escape(labels[n])}</b><br>{graph.degree(n)} thèmes voisins" for n in nodes],
        hovertemplate="%{hovertext}<extra></extra>", showlegend=False,
    )
    fig.update_xaxes(visible=False, range=[-1.17, 1.17])
    fig.update_yaxes(visible=False, range=[-1.17, 1.17])
    return _style(fig, 620).update_layout(legend_y=-0.01, hovermode="closest", dragmode="pan")
