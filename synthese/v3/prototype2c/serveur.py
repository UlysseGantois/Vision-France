"""Deux serveurs mutuellement exclusifs. Rien n'est servi depuis le système de fichiers."""
import argparse
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import re
from urllib.parse import parse_qs, quote, unquote, urlsplit

from commun import ICI, V3, PIECES, document, e, lien, preuve
from lecture import ORDRES, lecteur

STYLE = (ICI / "style.css").read_text(encoding="utf-8")
RUBRIQUES = {
    "/situations": ("Situations", ("/cas/", "/question/", "/projet")),
    "/themes": ("Thèmes et visions", ("/theme/", "/vision/")),
    "/principes": ("Principes", ("/principe/",)),
    "/scenarios": ("Scénarios", ("/scenario/",)),
}


def accueil():
    entrees = [
        ("/situations", "36 situations", "Une personne de votre entourage a les moyens de vous aider. Pouvez-vous compter sur cette aide ?", "/cas/06-pension", "Rencontrer Camille et Sacha"),
        ("/themes", "18 thèmes · 72 visions", "Libérer du temps chaque semaine ou partir plus tôt à la retraite ?", "/theme/06", "Comparer quatre projets de travail"),
        ("/principes", "10 principes", "À qui donner la dernière place, au centre de santé ou au tribunal ?", "/principe/1", "Suivre une place rare"),
    ]
    cartes = "".join(f'<section class="card"><p class="kicker">{nombre}</p>'
                     f'<h2>{lien(url, RUBRIQUES[url][0])}</h2><p>{texte}</p>'
                     f'<p>{lien(cas, invitation)}</p></section>'
                     for url, nombre, texte, cas, invitation in entrees)
    return "Qui passe en premier quand tout ne tient pas ?", f"""
    <p class="lead">Un seul créneau reste libre. Faut-il rappeler des jeunes dont on a perdu la trace ou maintenir les consultations prévues ?
    <a href="/cas/08-rappel">Voir qui attendrait</a></p>
    <div class="grid">{cartes}</div>
    <section class="row"><h2><a href="/scenarios">Quatre scénarios pour la France</a></h2>
    <p>Chaque scénario réunit dix-huit décisions. Remontez de l’ensemble aux engagements, à leur coût et aux conditions qui pourraient les faire échouer.</p></section>
    <p class="note">Vous pouvez explorer toutes les réponses. Les exemples sont fictifs. Une vision peut laisser une question ouverte. Aucune visite ne change les programmes.</p>"""


def projet():
    from repere import couples, exemple, financement
    annexe = V3 / "consolidation2b2/annexe.md"
    return "Faut-il compléter les petits revenus à partir de 65 ans ?", f"""
    <p class="kicker">Proposition de Visions France à l’étude · hors des scénarios actuels</p>
    <p class="lead">Certaines personnes arrivent à 65 ans avec une petite retraite ou sans pension.
    L’État devrait-il leur verser chaque mois un <strong>complément de revenu</strong>,
    même si elles n’ont jamais travaillé ?</p>
    <p>Recevoir ce complément à son nom permettrait de moins dépendre de ses proches.
    Encore faudrait-il pouvoir disposer librement de cet argent.
    Il faudrait trouver de quoi le financer, quitte à reporter d’autres mesures.</p>
    <p>Dans ce projet, on pourrait demander le complément dès 65 ans.
    <strong>L’âge de départ à la retraite resterait un choix distinct.</strong>
    Rien n’est décidé sur les montants ni sur le financement.</p>
    <nav class="sommaire" aria-label="Dans cette fiche"><a href="#calcul">Le calcul</a>
    <a href="#couples">La vie en couple</a><a href="#financement">Qui paierait ?</a>
    <a href="#priorite">Qui attendrait ?</a></nav>
    <h2 id="calcul" tabindex="-1">Quel complément pour Camille ?</h2>
    <p>Camille a 67 ans et touche 900 € de retraite par mois. Commençons par compter
    uniquement les <strong>ressources de Camille</strong>.</p>
    <p>Il manque 300 € pour atteindre le seuil de 1 200 € par mois.
    L’Assurance retraite couvrirait les trois quarts de cet écart.
    Camille recevrait donc <strong>225 € de complément</strong>.</p>
    {exemple("Le mois de Camille", 90_000)}
    <p>Si Camille n’avait aucune ressource, ce complément serait de 900 € par mois.</p>
    <p class="estimate">Exemples fictifs · [Estimation ordre de grandeur] pour les sommes proposées</p>
    <h2>Qui pourrait demander ce complément ?</h2>
    <p>Le projet s’adresse aux personnes de 65 ans ou plus qui résident en France de façon
    durable et régulière, même sans carrière. Cette condition de résidence reste à vérifier.</p>
    <p>Il faudrait d’abord demander les retraites disponibles sans décote et les pensions
    de réversion auxquelles on a droit. Les sommes reçues compteraient dans le calcul du complément.</p>
    <details><summary>Pourquoi la décote et la réversion comptent-elles ici ?</summary>
    <p>Quand il manque des trimestres, le taux qui sert à calculer la retraite peut être réduit.
    C’est la <strong>décote</strong>. Le projet n’obligerait personne à prendre sa retraite
    avec cette réduction pour demander le complément.</p>
    <p>Après le décès d’un conjoint ou d’un ex-conjoint, on peut, sous conditions, toucher
    une partie de sa retraite. C’est la <strong>pension de réversion</strong>.
    Elle s’ajouterait aux autres ressources avant de calculer ce qui manque.</p>
    <p class="estimate">Régime général · Sources consultées le 30 décembre 2026 ·
    <a href="https://www.service-public.gouv.fr/particuliers/vosdroits/F21552">Service Public, calcul de la retraite</a>
    · <a href="https://www.lassuranceretraite.fr/portail-info/sites/pub/home/retraite/retraite-reversion-veuvage/pension-reversion.html">Assurance retraite, réversion</a></p></details>
    <p>Les ressources sont les revenus et les aides que la personne reçoit, dont le minimum vieillesse.
    On les compte après les prélèvements sociaux et avant l’impôt sur le revenu.
    On suppose ici que les autres aides ne baisseraient pas. Il reste à le vérifier.</p>
    <details id="minimum"><summary>Et si la personne reçoit déjà le minimum vieillesse ?</summary>
    <p>Prenons une personne qui vit seule. À ses 900 € de retraite s’ajoutent 143,59 € de minimum
    vieillesse. Elle reçoit donc déjà <strong>1 043,59 € par mois</strong>.</p>
    <p>Il manque 156,41 € pour atteindre 1 200 €. Le complément couvrirait les trois quarts
    de cet écart, soit 117,31 €. On a déjà compté le minimum vieillesse une fois.</p>
    {exemple("Avec le minimum vieillesse", 90_000, 14_359)}
    <p>Le montant du minimum vieillesse peut lui-même dépendre des ressources du couple.
    On prend ici le montant reçu par cette personne seule.</p>
    <p>{preuve(annexe,"Retrouver l’exemple de la personne seule",51)}</p></details>
    {couples()}
    {financement()}
    <h2 id="priorite" tabindex="-1">Si l’argent manque, qui devrait attendre ?</h2>
    <p>Imaginons que l’État puisse financer une seule mesure nouvelle.
    Le projet donnerait la priorité au complément. Chacun garderait ses droits déjà acquis.
    Voici ce que ce choix changerait selon la mesure reportée.</p>
    <ul class="arbitrage">
    <li><strong>Des aidants ne pourraient pas partir plus tôt à la retraite.</strong>
    Ils ont interrompu leur travail pour s’occuper d’un proche. Il peut leur manquer
    des trimestres pour partir à la date souhaitée. Leur accorder ces trimestres
    supplémentaires devrait attendre.</li>
    <li><strong>Les salariés attendraient une baisse de leurs cotisations.</strong>
    Prélever moins de cotisations sur leur salaire augmenterait leur paie nette.
    En reportant cette baisse, on reporte aussi le gain sur leur fiche de paie.</li></ul>
    <details id="budget"><summary>Que pourrait-on faire avec 120 millions d’euros ?</summary>
    <p>Voici deux façons de dépenser la même somme sur un an. Ces chiffres fictifs
    illustrent le choix sur une partie du budget. Le complément pour tout le pays coûterait bien plus.</p>
    <div class="grid">
    <section class="card"><h3>Compléter des revenus</h3>
    <p>100 000 personnes recevraient en moyenne 100 € de plus par mois pendant un an.</p>
    <strong>100 000 × 100 € × 12 mois<br/>= 120 millions d’euros</strong></section>
    <section class="card"><h3>Avancer des départs</h3>
    <p>25 000 aidants partiraient trois mois plus tôt avec une retraite de 1 600 € par mois.</p>
    <strong>25 000 × 1 600 € × 3 mois<br/>= 120 millions d’euros</strong></section></div>
    <p>Le second calcul compte seulement les trois mois de retraite payés plus tôt.
    Il faudrait aussi vérifier les cotisations perdues, les remplacements et les effets sur les autres aides.</p>
    <p>{preuve(annexe,"Vérifier les deux calculs et l’exemple des cotisations",53)}</p></details>
    <h2>Peut-on soutenir le complément et refuser la hausse d’impôt ?</h2>
    <p>Oui. Il faudrait alors trouver un autre financement ou revoir le projet.
    On peut aussi donner la priorité aux aidants, changer les horaires de travail
    ou avancer l’âge de départ, avec ou sans ce complément. Pour associer plusieurs réformes,
    il faudrait vérifier ensemble leurs coûts et leurs effets sur les droits de chacun.</p>
    <h2>Vérifier et contester</h2>
    <ul><li>{preuve(annexe,"Priorités et compatibilités",5)}</li>
    <li>{preuve(annexe,"Carrières et seuil",41)}</li>
    <li>{preuve(annexe,"Montants précis et financements possibles",55)}</li>
    <li>{preuve(annexe,"Limites de la preuve et du droit",78)}</li>
    <li>{preuve(V3 / "reperes/06-niveau-de-vie.md","Même pension, même niveau de vie après le logement ?")}</li></ul>
    <div class="links"><a href="/cas/06-pension">Retrouver Camille et Sacha</a>
    <a href="/theme/06">Les quatre visions</a><a href="/scenarios">Les scénarios actuels</a></div>"""


def exploration():
    import visions
    import situations
    return {"/": accueil(), "/projet": projet(), **situations.pages(), **visions.pages()}


def encadrer(titre, contenu):
    return f"""<!doctype html><html lang="fr"><head><meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>{e(titre)} · Visions France</title><style>{STYLE}</style></head>
    <body><a class="skip" href="#lecture">Aller au contenu</a>{contenu}</body></html>"""


def rendu(pages, url):
    demande = urlsplit(url)
    route = unquote(demande.path)
    if pages is None:
        raise ValueError("Mode inconnu")
    if "/suite" in pages:
        if route not in pages:
            return 404, encadrer("Indisponible", '<main id="lecture"><h1>Page indisponible</h1></main>')
        return 200, encadrer("Lecture", f'<main id="lecture" tabindex="-1">{pages[route]}</main>')
    statut = 200
    if route in pages:
        titre, corps = pages[route]
    elif route in PIECES:
        titre, corps = document(PIECES[route])
    else:
        statut, titre, corps = 404, "Page introuvable", '<a href="/">Retrouver les trois entrées</a>'
    nav = ""
    for index, (nom, prefixes) in RUBRIQUES.items():
        actif = ' aria-current="page"' if route == index or route.startswith(prefixes) else ""
        nav += f'<a href="{index}"{actif}>{nom}</a>'
    retour = ""
    chemin = []
    for origine in parse_qs(demande.query).get("depuis", [""])[0].split("|")[-12:]:
        parent, _, numero = origine.rpartition(":")
        if (parent in pages or parent in PIECES) and numero.isdecimal() and len(numero) <= 5:
            chemin.append(origine)
    if chemin:
        parent, _, numero = chemin[-1].rpartition(":")
        precedent = "?depuis=" + quote("|".join(chemin[:-1]), safe="/:") if len(chemin) > 1 else ""
        retour = f'<a class="back" href="{e(parent)}{precedent}#repere-{numero}">← Revenir au passage précédent</a>'

    compteur = 0

    def baliser(match):
        nonlocal compteur
        compteur += 1
        cible, sep, ancre = match[1].partition("#")
        depuis = quote("|".join([*chemin, route]), safe="/:")
        return f'<a id="repere-{compteur}" href="{cible}?depuis={depuis}:{compteur}{sep}{ancre}"'

    corps = re.sub(r'<a href="(/[^"?]+)"', baliser, corps)
    return statut, encadrer(titre, f"""
    <header><div class="bar"><a class="brand" href="/">Visions France</a>
    <nav aria-label="Explorer">{nav}</nav></div></header>
    <main id="lecture" tabindex="-1">{retour}<h1>{e(titre)}</h1>{corps}</main>
    <footer><div>Édition de travail · France 2027–2037 · Lecture seule · <a href="/">Accueil</a></div></footer>""")


def catalogue(ordre=None):
    if ordre:
        return {route: lecteur(i) for route, i in zip(("/", "/suite"), ORDRES[ordre])}
    return exploration()


def serveur(port, ordre=None):
    pages = catalogue(ordre)

    class Requete(BaseHTTPRequestHandler):
        def log_message(self, *args):
            pass

        def do_GET(self):
            try:
                code, html = rendu(pages, self.path)
            except ValueError:
                code, html = 400, "Adresse invalide"
            data = html.encode()
            self.send_response(code)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(data)))
            self.send_header("Cache-Control", "no-store")
            self.send_header("Referrer-Policy", "no-referrer")
            self.send_header("Content-Security-Policy", "default-src 'none'; style-src 'unsafe-inline'; frame-ancestors 'none'; base-uri 'none'; form-action 'none'")
            self.end_headers()
            self.wfile.write(data)

    return ThreadingHTTPServer(("127.0.0.1", port), Requete)


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    mode = cli.add_mutually_exclusive_group(required=True)
    mode.add_argument("--libre", action="store_true")
    mode.add_argument("--ordre", choices=ORDRES)
    cli.add_argument("--port", type=int, default=8726)
    args = cli.parse_args()
    with serveur(args.port, args.ordre) as http:
        print(f"http://127.0.0.1:{http.server_port}/", flush=True)
        try:
            http.serve_forever()
        except KeyboardInterrupt:
            pass
