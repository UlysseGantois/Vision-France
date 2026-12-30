"""Parcours libres à partir de la sélection 2a et des relevés scellés."""
import json
import re

from commun import ROOT, V3, THEMES, e, lien, md, preuve
from prevention import QUESTIONS_PREVENTION


SELECTION = V3 / "consolidation2a/selection.md"
SITUATIONS = V3 / "situations"
PRINCIPES = json.loads((SITUATIONS / "renvois.json").read_text(encoding="utf-8"))
CAS = {}
QUESTIONS = {}
LIGNES = {}
for theme in THEMES.values():
    fichier = SITUATIONS / theme["theme_id"] / "releve.json"
    contenu = fichier.read_text(encoding="utf-8")
    for n, ligne in enumerate(contenu.splitlines(), 1):
        ancre = re.search(r'"id": "(\d\d\.\w+\.\w+)"', ligne)
        if ancre:
            LIGNES[ancre[1]] = n
    for cas in json.loads(contenu)["situations"]:
        CAS[cas["id"]] = cas
        for question in cas["questions"]:
            QUESTIONS[question["id"]] = question


def route(ident):
    return ("/cas/" if ident.count(".") == 1 else "/question/") + ident.replace(".", "-")


def libelle(ident, texte):
    """Prénoms d'emprunt dans la vue libre uniquement. Les pièces gardent leur formulation."""
    if not ident.startswith("06.pension"):
        return texte
    return (texte.replace("Anna seule", "Camille uniquement").replace("Anna", "Camille")
            .replace("Joël", "Sacha").replace("envers le conjoint", "envers l’autre personne")
            .replace("Retraités déjà admissibles", "Personnes à la retraite déjà admissibles")
            .replace("Aidants", "Personnes qui aident un proche"))


def selection():
    """Les ancres des récits délimitent les extraits, y compris les ajouts de fin de thème."""
    textes = {}
    source = SELECTION.read_text(encoding="utf-8")
    sections = re.split(r'<a id="(\d\d-[^"]+)"></a>', source)
    for ancre, bloc in zip(sections[1::2], sections[2::2]):
        ident = ancre.replace("-", ".")
        lignes = bloc.split('<a id="t', 1)[0].strip().splitlines()
        titre, principale = re.fullmatch(
            r"### \[(.+?)\]\(\.\./situations/cartographie.md#([^)]+)\)", lignes[0]
        ).groups()
        paragraphes = []
        ajout = ""
        for ligne in lignes[1:]:
            if ligne.startswith("**Hypothèse de prolongement éditorial"):
                ajout = (f'<aside class="note"><h2>Prolongement éditorial</h2>'
                         f'<p>{md(ligne, SELECTION)}</p></aside>')
            elif ligne.startswith("|"):
                # Les trois conduites européennes restent sur le même plan, y compris sur mobile.
                choix, effet = (champ.strip() for champ in ligne.strip("|").split("|"))
                if choix == "Conduite":
                    paragraphes.append('<h2>Trois conduites après le refus</h2>')
                elif choix != "---":
                    paragraphes.append(f'<div class="row"><h3>{e(choix)}</h3><p>{e(effet)}</p></div>')
            elif ligne:
                paragraphes.append(f"<p>{md(ligne, SELECTION)}</p>")
        if ident == "06.pension":
            titre = "En couple, combien d’argent reste à la disposition de Camille ?"
            paragraphes = [
                "<p>Camille et Sacha vivent dans deux foyers distincts avec la même petite pension. "
                "Camille a une carrière complète. Sacha a interrompu son activité pour aider un proche. "
                "Si Camille se met en couple, compter un revenu inaccessible pourrait créer une dépendance. "
                "L’ignorer réduirait à budget égal ce qui reste aux foyers pauvres. "
                "<strong>Choix ouvert</strong> dans les quatre visions, y compris sur la priorité "
                "entre complément et trimestres pour soins.</p>"
            ]
        textes[ident] = titre, principale.replace("-", "."), "".join(paragraphes), ajout
    return textes


RECITS = selection()


def liste(liens):
    return '<ul class="links">' + "".join(f"<li>{item}</li>" for item in liens) + "</ul>"


def cas_theme(num):
    return liste(lien(route(i), recit[0]) for i, recit in RECITS.items() if i[:2] == num)


def questions(cas, premiere=None, exclure=None):
    items = sorted(cas["questions"], key=lambda q: q["id"] != premiere)
    return liste(lien(route(q["id"]), q["question"]) for q in items if q["id"] != exclure)


def principes(ids):
    liens = [lien(f"/principe/{n}", titre)
             for n, (titre, debut, suite, _) in enumerate(PRINCIPES, 1)
             if ids.intersection([debut, *suite])]
    return "<h2>Dans d’autres secteurs</h2>" + liste(liens) if liens else ""


def projet(ident):
    if ident not in ("06.pension", "06.pension.ressources"):
        return ""
    return ('<aside class="note"><h2>Un projet à l’étude</h2>'
            + lien("/projet", "Un revenu à son nom à la retraite · examiner le projet et son financement")
            + "</aside>")


def recit(ident):
    titre, premiere, intro, ajout = RECITS[ident]
    cas = CAS[ident]
    num = ident[:2]
    pieces = SITUATIONS / THEMES[num]["theme_id"]
    return titre, (
        f'<p class="kicker">Situation fictive · {e(THEMES[num]["titre"])}</p>{intro}'
        '<h2>Les décisions à prendre</h2>' + questions(cas, premiere)
        + projet(ident) + principes({q["id"] for q in cas["questions"]})
        + '<aside class="note"><p class="kicker">Question éditoriale · aucune vision engagée</p>'
        + '<h2>Comment éviter de revivre ce dilemme ?</h2>'
        + f'<p>{e(QUESTIONS_PREVENTION[ident])}</p></aside>'
        + '<h2>Vérifier le récit</h2>' + liste([
            lien("/theme/" + num, "Les quatre visions · " + THEMES[num]["titre"]),
            preuve(pieces / "citoyen.md", "Récit original · les prénoms diffèrent" if ident == "06.pension" else "Récit complet"),
            preuve(pieces / "preuves.md", "Pièces et objections"),
            preuve(SELECTION, "Lire la sélection originale", ident.replace(".", "-")),
        ])
        + ajout
    )


def reponses(q):
    offres = []
    for source in q["reponses"]:
        rep = {k: libelle(q["id"], v) for k, v in source.items()}
        offres.append(f'<section class="card"><h3>{e(rep["option"])}</h3>'
                      f'<p><strong>Qui en bénéficie ?</strong> {e(rep["beneficiaire"])}</p>'
                      f'<p><strong>À quel prix ?</strong> {e(rep["sacrifice"])}</p></section>')
    return '<div class="grid">' + "".join(offres) + "</div>"


def visions(q):
    theme = THEMES[q["id"][:2]]
    dossier = ROOT / "themes" / theme["theme_id"] / "dossier.md"
    textes = []
    for vision in theme["variantes"]:
        cle = vision["id"]
        lecture = q["liens_visions"][cle]
        portee = lecture.get("portee_explicite")
        texte = f'<p><strong>Ce qui est prévu.</strong> {e(portee)}</p>' if portee else ""
        textes.append(
            f'<section class="row"><h3>{lien("/vision/" + cle, vision["nom"])}</h3>'
            f'<span class="tag">{e(lecture["statut"])}</span><p>{e(lecture["motif"])}</p>{texte}'
            + preuve(dossier, f'Lire le passage · ligne {lecture["ligne"]}', lecture["ligne"])
            + '</section>'
        )
    return "".join(textes)


def page_question(q):
    ident = q["id"]
    parent = ident.rsplit(".", 1)[0]
    cas = CAS[parent]
    num = ident[:2]
    pieces = SITUATIONS / THEMES[num]["theme_id"]
    autres = questions(cas, exclure=ident) if len(cas["questions"]) > 1 else ""
    contexte = cas["situation"]
    if parent == "06.pension":
        contexte = ("Camille et Sacha ont le même âge et la même résidence. Chacun de ces deux foyers "
                    "compte une personne et la même petite pension pour seule ressource. "
                    "Camille a une carrière complète au taux plein. Sacha a interrompu son activité "
                    "pour soigner un proche et pourrait compléter sa carrière grâce à un crédit de durée. "
                    "Que verser à chaque personne ? Si Camille vit ensuite en couple avec une personne aisée, "
                    "faut-il compter l’argent qui ne serait pas partagé ? S’il faut choisir entre une nouvelle "
                    "garantie et de nouveaux crédits de durée, quelle mesure attendrait ?")
    return q["question"], (
        f'<p class="kicker">{lien(route(parent), RECITS[parent][0])}</p>'
        f'<p>{e(contexte)}</p><p><strong>Qui décide ?</strong> {e(q["decideur"])}</p>'
        '<h2>Les options et leurs conséquences</h2>' + reponses(q)
        + '<h2>Que prévoient les quatre visions ?</h2>' + visions(q)
        + projet(ident) + principes({ident})
        + ('<h2>Dans la même situation</h2>' + autres if autres else "")
        + '<h2>Examiner les objections</h2>' + liste([
            preuve(pieces / "preuves.md", "Les pièces et les objections du thème"),
            preuve(pieces / "releve.json", "Le relevé des réponses", LIGNES[ident]),
            lien("/theme/" + num, THEMES[num]["titre"]),
        ])
    )


def comparaison():
    return (
        '<h2>Qui peut attendre ?</h2><div class="grid">'
        '<section class="card"><h3>Santé · une demi-journée</h3>'
        '<p>L’équipe répartit son temps selon les règles du bassin. En ville, elle pense prévenir '
        'davantage de complications. Au village, elle connaît mal le risque pris par les jeunes '
        'qui ont perdu le contact. Que changerait leur demande de rappel ?</p>'
        + lien(route("08.rappel.temps"), "Comparer les deux usages de la demi-journée")
        + '</section><section class="card"><h3>Justice · une audience</h3>'
        '<p>Le tribunal fixe la date. Les biens d’une famille restent bloqués depuis des années. '
        'L’autre risque de perdre son logement avant la prochaine audience. Garderiez-vous le même '
        'ordre si une aide protégeait le logement jusque-là ?</p>'
        + lien(route("09.audience.rang"), "Comparer le rang des deux dossiers")
        + '</section></div><p>Dans les deux cas, les quatre visions laissent la priorité ouverte. '
        'Qui devrait vérifier les conséquences du report pour ceux qui attendent ?</p>'
    )


def principe(n, titre, debut, suite, explication):
    corps = f'<p class="lead">{e(explication)}</p>'
    if n == 1:
        corps += comparaison()
    corps += '<h2>Comparer les décisions</h2>'
    for ident in [debut, *suite]:
        q = QUESTIONS[ident]
        parent = ident.rsplit(".", 1)[0]
        corps += (f'<section class="row"><h3>{e(THEMES[ident[:2]]["titre"])}</h3>'
                  f'<p>{lien(route(ident), q["question"])}</p>'
                  f'<p><strong>Qui décide ?</strong> {e(q["decideur"])}</p>'
                  f'{lien(route(parent), RECITS[parent][0])}</section>')
    return titre, corps + preuve(SITUATIONS / "transversales.md", "Lire le rapprochement original",
                                 "renvoi-" + debut.replace(".", "-"))


def pages():
    index = ('<p class="lead">36 situations fictives, 98 questions. Qui décide, qui en bénéficie '
             'et qui doit attendre ?</p><div class="grid">')
    for num, theme in THEMES.items():
        index += (f'<section class="card"><h2>{lien("/theme/" + num, theme["titre"])}</h2>'
                  f'{cas_theme(num)}</section>')
    entrees = '<p class="lead">Quand la même question se pose ailleurs, maintiendriez-vous votre réponse ?</p>'
    routes = {"/situations": ("Partir d’une situation", index + "</div>")}
    for ident in CAS:
        routes[route(ident)] = recit(ident)
    for ident, q in QUESTIONS.items():
        routes[route(ident)] = page_question(q)
    for n, (titre, debut, suite, explication) in enumerate(PRINCIPES, 1):
        adresse = f"/principe/{n}"
        routes[adresse] = principe(n, titre, debut, suite, explication)
        secteurs = " · ".join(dict.fromkeys(THEMES[i[:2]]["titre"] for i in [debut, *suite]))
        entrees += f'<section class="row"><h2>{lien(adresse, titre)}</h2><p>{e(secteurs)}</p></section>'
    routes["/principes"] = "D’un secteur à l’autre", entrees
    return routes
