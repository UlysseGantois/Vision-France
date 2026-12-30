"""Exploration en lecture seule des choix sectoriels et de leur combinaison publiée."""
import json
import re
from pathlib import Path
from typing import TypedDict

from commun import ROOT, THEMES, V3, e, lien, preuve
from situations import cas_theme


SYNTHESE = V3.parent / "scenarios-globaux.md"


class Fourchette(TypedDict):
    min: float
    central: float
    max: float


def ligne(lines: list[str], motif: str, debut: int = 1) -> int:
    """Repérer le passage dans la même édition que celle du lecteur de pièces."""
    for n, texte in enumerate(lines[debut - 1:], debut):
        if re.search(motif, texte):
            return n
    raise ValueError(f"Passage introuvable à partir de la ligne {debut} pour {motif}")


def liste(textes: list[str]) -> str:
    return "<ul>" + "".join(f"<li>{e(t)}</li>" for t in textes) + "</ul>"


def budget(depenses: Fourchette, recettes: Fourchette, solde: dict[str, float]) -> str:
    def montant(valeur: float) -> str:
        return str(valeur).replace(".", ",").replace("-", "−") + " Md€"

    html = (
        '<p>[Estimation ordre de grandeur] Montants annuels en 2032, en milliards d’euros constants de 2026. '
        'Les montants indiquent les écarts par rapport à la trajectoire de référence. '
        'Une baisse des dépenses se lit avec un signe moins.</p><dl>'
    )
    for nom, chiffres in (("Dépenses publiques", depenses), ("Recettes publiques", recettes),
                         ("Solde public", solde)):
        html += f'<dt>{nom}</dt><dd><strong>{montant(chiffres["central"])}</strong> selon l’hypothèse centrale'
        if "min" in chiffres:
            html += f' (de {montant(chiffres["min"])} à {montant(chiffres["max"])})'
        html += "</dd>"
    return html + "</dl><p>Un solde négatif indique un besoin de financement supplémentaire.</p>"


def fiche(num: str, v: dict, dossier: Path, lignes: list[str], scenario: str) -> str:
    debut = ligne(lignes, rf"^### .*\b{re.escape(v['id'])}\b")
    calcul = ligne(lignes, r"^\|.*(?:[Mm]in|Bas).*?[Cc]entral", debut)
    cout = v["impact_budgetaire_annuel_mdeur"]
    depenses = Fourchette(min=cout["depenses_min"], central=cout["depenses_central"], max=cout["depenses_max"])
    recettes = Fourchette(min=cout["recettes_min"], central=cout["recettes_central"], max=cout["recettes_max"])
    html = (
        f'<p class="kicker">{lien("/theme/" + num, THEMES[num]["titre"])}</p>'
        f'<p class="lead">{e(v["vision_directrice"])}</p>'
        '<h2>Qui y gagne et qui en supporte le prix ?</h2>'
        + liste(v["arbitrages_et_perdants"])
        + preuve(dossier, "Lire le choix et ses justifications dans le dossier", debut)
        + '<h2>Deux situations pour comparer les réponses</h2>' + cas_theme(num)
        + '<h2>Comment agir ?</h2>'
    )
    for mecanisme in v["mecanismes_concrets"]:
        html += (f'<details><summary>{e(mecanisme["nom"])}</summary>'
                 f'<p>{e(mecanisme["description"])}</p></details>')
    html += (
        '<h2>Qu’est-ce qui pourrait faire échouer ce choix ?</h2>'
        + liste(v["objections_critiques_integrees"])
        + '<h2>Quels effets sur les comptes publics ?</h2>'
        + budget(depenses, recettes, {"central": cout["solde_net_central"]})
        + '<p>La confiance dans ce chiffrage est faible.</p>'
        + f'<p>{e(cout["hypothese_chiffrage"])}</p>'
        + preuve(dossier, "Vérifier les postes de dépenses et les hypothèses", calcul)
        + '<h2>Quelles décisions faut-il prendre ailleurs ?</h2>'
    )
    for condition in v["dependances_entrantes"]:
        autre = condition["theme_cible"][:2]
        html += (f'<p>{lien("/theme/" + autre, THEMES[autre]["titre"])} · '
                 f'{e(condition["condition_requise"])}</p>')
    return (html + '<h2>Quel scénario reprend cette vision ?</h2>' + scenario
            + f'<p>{lien("/theme/" + num, "Comparer les quatre visions du thème")}</p>')


def programme(sc: dict, lignes: list[str], renvois: dict[str, str]) -> str:
    code = sc["simulation"]["code"]
    nom = sc["nom"]
    debut = ligne(lignes, rf"^# \d+\. {re.escape(nom)}$")
    annexe = ligne(lignes, rf"^### {re.escape(nom)} \(")
    comptes = ligne(lignes, r"^\| Md€ 2026/an", annexe)
    financement = ligne(lignes, r"^### \d+\.3\. Financement", debut)
    b = sc["budget"]
    html = (
        '<p class="lead">' + e(sc["vision"].removeprefix("Couche 1 — Le choix de société. ")) + '</p>'
        + preuve(SYNTHESE, "Lire les arbitrages entre politiques", ligne(lignes, r"^### \d+\.2\.", debut))
        + '<h2>Où le projet risque-t-il de se heurter à ses limites ?</h2>'
        + f'<p>{e(sc["talon_achille"])}</p>'
        + '<h2>Comment financer ces choix ?</h2>'
        + f'<p>{e(sc["simulation"]["arbitrage"])}</p>'
        + budget(b["depenses"], b["recettes"], b["solde_net"])
        + '<p>Ces comptes sectoriels supposent que les conditions de mise en œuvre sont réunies. '
          'Les bornes du solde croisent recettes basses et dépenses hautes, puis l’inverse. '
          'La trajectoire de dette dépend aussi du calendrier, de l’activité et des intérêts.</p>'
        + '<div class="links">'
        + preuve(SYNTHESE, "Vérifier les montants consolidés", comptes)
        + preuve(SYNTHESE, "Retrouver les hypothèses de financement", financement)
        + preuve(SYNTHESE, "Comprendre le calcul des bornes", ligne(lignes, r"^### 6\.1\."))
        + preuve(SYNTHESE, "Examiner la simulation annuelle", ligne(lignes, rf"^### {code} · {re.escape(nom)}$"))
        + '</div><h2>Les dix-huit décisions et leurs conditions</h2>'
    )
    for choix in sc["choix"]:
        num = choix["theme_id"][:2]
        ident = choix["variante_id"]
        theme = THEMES[num]
        vision = next(v for v in theme["variantes"] if v["id"] == ident)
        condition = re.sub(r"^D\d+(?:(?: et | à |, )D\d+)*\. ", "", choix["ajustement"])
        passage = ligne(lignes, rf"^\| {re.escape(theme['theme_id'])} \| {re.escape(ident)} \|", annexe)
        html += (
            f'<section class="row" id="choix-{num}"><h3>{e(theme["titre"])}</h3>'
            f'<p>{lien("/vision/" + ident, vision["nom"])}</p>'
            f'<p>{e(condition)}</p>'
            + preuve(SYNTHESE, "Vérifier les conditions · " + theme["titre"], passage) + '</section>'
        )
        renvois[ident] = (f'<p>{lien("/scenario/" + code + "#choix-" + num, code + " · " + nom)}</p>'
                          f'<p>{e(condition)}</p>')
    return html + lien("/scenarios", "Comparer les quatre scénarios")


def pages() -> dict[str, tuple[str, str]]:
    programmes = json.loads(SYNTHESE.with_suffix(".json").read_text(encoding="utf-8"))["programmes"]
    lignes = SYNTHESE.read_text(encoding="utf-8").splitlines()
    routes = {}
    renvois = {}
    index = ('<p class="lead">Chaque scénario associe une vision par thème. '
             'Ouvrez un projet pour voir qui en supporte le prix et dans quelles conditions '
             'il pourrait aboutir.</p><div class="grid">')
    for sc in programmes:
        code = sc["simulation"]["code"]
        url = "/scenario/" + code
        titre = code + " · " + sc["nom"]
        routes[url] = titre, programme(sc, lignes, renvois)
        index += (f'<section class="card"><h2>{lien(url, titre)}</h2>'
                  f'<p>{e(sc["simulation"]["arbitrage"])}</p></section>')
    routes["/scenarios"] = "Quatre scénarios pour 2037", index + '</div>'

    index = ('<p class="lead">Chaque thème propose quatre visions et deux situations '
             'pour en examiner les conséquences.</p><div class="grid">')
    for num, theme in THEMES.items():
        url = "/theme/" + num
        index += f'<div class="card">{lien(url, theme["titre"])}</div>'
        dossier = ROOT / "themes" / theme["theme_id"] / "dossier.md"
        lignes = dossier.read_text(encoding="utf-8").splitlines()
        corps = '<h2>Deux situations à explorer</h2>' + cas_theme(num)
        corps += '<h2>Quatre visions historiques</h2><div class="grid">'
        for v in theme["variantes"]:
            adresse = "/vision/" + v["id"]
            corps += (f'<section class="card"><h3>{lien(adresse, v["nom"])}</h3>'
                      f'<p>{e(v["axe_strategique"])}</p></section>')
            routes[adresse] = v["nom"], fiche(num, v, dossier, lignes, renvois[v["id"]])
        corps += '</div>'
        if num == "06":
            corps += ('<aside class="note"><h2>Une proposition à l’étude</h2>'
                      + lien("/projet", "Un revenu à son nom à la retraite · examiner le projet hors des scénarios")
                      + '</aside>')
        routes[url] = theme["titre"], corps + lien("/themes", "Parcourir les dix-huit thèmes")
    routes["/themes"] = "Thèmes et visions", index + '</div>'
    return routes
