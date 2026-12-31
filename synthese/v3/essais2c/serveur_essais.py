"""Lecture locale itérative, à côté du témoin scellé du 30 décembre."""
import argparse
from base64 import b64encode
from hashlib import sha256
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
from pathlib import Path
from string import Template
import sys
from urllib.parse import urlsplit

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parent / "prototype2c"))
from commun import V3, preuve
from repere import ANNEXE, SEUIL, complement, euros, segments
from serveur import catalogue, rendu
from contexte import contextualiser


def barre(retraite):
    """Montrer les quatre quarts de l'écart sur la même échelle que la retraite."""
    ecart = SEUIL - retraite
    ajout = complement(retraite)
    return f"""<div class="origine">
    <div class="bornes"><span>Retraite · {euros(retraite)}</span><span>Seuil · {euros(SEUIL)}</span></div>
    <div class="mesure-aide" aria-hidden="true" style="grid-template-columns:{retraite}fr {ecart}fr">
    <span class="acquis"></span><span class="quarts"><i></i><i></i><i></i><i></i></span></div>
    <div class="ecart">Écart de {euros(ecart)}</div>
    <p>{euros(SEUIL)} − {euros(retraite)} = {euros(ecart)} d’écart</p>
    <p class="verse"><strong>75 % de {euros(ecart)} = {euros(ajout)} versés</strong></p>
    <p class="legende">La partie hachurée représente le quart non couvert, soit {euros(ecart-ajout)}.</p>
    </div>"""


def somme(titre, retraite, minimum=0, illustrer=False):
    lignes = [("pension", retraite, "de retraite")]
    if minimum:
        lignes.append(("minimum", minimum, "de minimum vieillesse"))
    lignes.append(("ajout", complement(retraite + minimum), "de complément"))
    total = sum(v for _, v, _ in lignes)
    liste = "".join(f'<li class="{c}"><b>{euros(v)}</b> {texte}</li>' for c, v, texte in lignes)
    return f"""<figure class="echelle"><figcaption>{titre} · avant impôt</figcaption>
    {barre(retraite) if illustrer else ""}
    <div class="somme"><ul>{liste}</ul>
    <svg aria-hidden="true" viewBox="0 0 20 100" preserveAspectRatio="none">
    <path d="M1 1 Q10 1 10 12 V40 Q10 50 19 50 Q10 50 10 60 V88 Q10 99 1 99"
      fill="none" stroke="currentColor" stroke-width="2" vector-effect="non-scaling-stroke"/></svg>
    <strong>{euros(total)}<small>par mois</small></strong></div></figure>"""


def partage(titre, x, y):
    return f"""<div class="distribution"><h4>{titre}</h4>
        {segments([(x, "pension"), (y, "ajout")])}
        <div><span>Camille <strong>{euros(x)}</strong></span>
        <span>Alex <strong>{euros(y)}</strong></span></div></div>"""


def vie_commune():
    pension = 90_000
    ressources = pension + 14_359
    seule = complement(ressources)
    total = ressources + seule
    aide = complement(pension)
    ensemble = pension + aide
    return Template((ICI / "vie-commune.html").read_text(encoding="utf-8")).substitute(
        seule=euros(seule), total=euros(total), aide=euros(aide), ensemble=euros(ensemble),
        perte_foyer=euros(total - pension), perte_individuelle=euros(total - ensemble),
        source=preuve(ANNEXE, "Retrouver le calcul pour une personne seule", 51))


def fiche(temoin, modele, *, revision=False, comparaison=False, cohabitation=False, contexte=False):
    # Reprendre à l’identique les blocs communs de la version scellée.
    intro = temoin[:temoin.index('<nav class="sommaire"')]
    conditions = temoin[temoin.index("<p>Le projet s’adresse"):temoin.index("<p>Il manque 156")]
    financement = temoin[temoin.index('<h2 id="financement"'):temoin.index('<h2 id="priorite"')]
    impots, cout = financement.split("<h3>Est-ce que cela suffirait", 1)
    cout, recettes = ("<h3>Est-ce que cela suffirait" + cout).split('<figure class="echelle financement">', 1)
    if comparaison:
        cout = cout.replace("Si toutes les personnes concernées demandaient le complément",
                            "Avec le calcul <strong>par personne</strong>, si toutes les personnes concernées demandaient le complément")
    priorite, preuves = temoin[temoin.index('<h2 id="priorite"'):].split("<h2>Vérifier et contester</h2>")
    priorite = priorite.replace("<h2>Peut-on soutenir", "<h3>Peut-on soutenir").replace("hausse d’impôt ?</h2>", "hausse d’impôt ?</h3>")
    preuves = preuves.replace("Retrouver Camille et Sacha", "Autre situation · Camille et Sacha")
    aide = complement(90_000)
    autres = 2 * complement(100_000)
    seuils = ""
    if comparaison:
        # Claude et Dominique reçoivent toute l'enveloppe, à 75 % de l'écart.
        seuil_foyer = 200_000 + (aide + autres) * 4 // 3
        seuils = f"""<tr><th scope="row">Seuil de calcul</th>
        <td>{euros(SEUIL)}<small>par personne</small></td>
        <td>{euros(seuil_foyer)}<small>par couple</small></td></tr>"""
    a, b = 90_000 + aide, 200_000 - 11_700
    moitie = (a + b) // 2
    figure = f"""<figure class="echelle repartition">
    <figcaption>Les mêmes {euros(a+b)} après impôt, deux façons de les répartir</figcaption>
    {partage("Chacun garde son argent", a, b)}
    {partage("Tout est partagé à parts égales", moitie, moitie)}</figure>"""
    couts = json.loads(ANNEXE.with_name("resultats.json").read_text(encoding="utf-8"))["finances"]["couts_pleins"]
    bas, centre, haut = [t["gestion"] + t["investissement"] for t in couts]
    devis = V3 / "conception2b/budget.md"
    article = Template(modele).substitute(
        vie_commune=vie_commune() if cohabitation else "",
        introduction=intro, conditions=conditions, calcul=somme("Le mois de Camille", 90_000, illustrer=revision),
        minimum=somme("Avec le minimum vieillesse", 90_000, 14_359),
        preuve_minimum=preuve(ANNEXE, "Retrouver l’exemple de la personne seule", 51),
        preuve_budget=preuve(ANNEXE, "La comparaison de l’étude", 19),
        seuils=seuils, aide=euros(aide), autres=euros(autres), budget=euros(aide + autres),
        partage=figure, difference=euros(moitie-a), part_camille=euros((4*a+b)//5),
        part_alex=euros((a+4*b)//5), impots=impots, cout=cout,
        preuve_impot=preuve(devis, "Vérifier le calcul du gain net", 46),
        preuve_gestion=preuve(devis, "Vérifier les hypothèses de gestion", 25),
        frais=round(centre*1000), part_frais=f"{100*centre/couts[1]['depense']:.1f}".replace(".", ","),
        bas=round(bas*1000), haut=round(haut*1000),
        recettes='<figure class="echelle financement">' + recettes, priorite=priorite, preuves=preuves)
    if comparaison:
        # Garder la version précédente accessible, sans dupliquer l'article.
        avant, apres = article.split('<details><summary>Comment obtenir le même budget dans cet exemple ?', 1)
        apres = apres.split('</details>', 1)[1]
        comparaison_html = (ICI / "cout-national.html").read_text(encoding="utf-8")
        article = avant + Template(comparaison_html).substitute(
            exemple=preuve(ANNEXE, "Comparer deux autres couples", 28),
            methode=preuve(ANNEXE, "Quelles données faudrait-il réunir ?", 82),
        ) + apres
        version = "Vie commune" if cohabitation else "Seuils visibles"
        article = article.replace("Deuxième version", "Troisième version · " + version)
    if contexte:
        article = contextualiser(article, couts)
    return article.replace(" ?", " ?")


def creer(port):
    pages = catalogue()
    titre, corps = pages["/projet"]
    pages["/projet-30-decembre"] = pages["/projet"]
    pages["/projet-31-v1"] = titre, fiche(corps, (ICI / "fiche-31.html").read_text(encoding="utf-8"))
    modele = (ICI / "fiche-31-v2.html").read_text(encoding="utf-8")
    pages["/projet-31-v2"] = titre, fiche(corps, modele, revision=True)
    pages["/projet-31-v3"] = titre, fiche(corps, modele, revision=True, comparaison=True)
    pages["/projet-31-vie-commune"] = titre, fiche(corps, modele, revision=True, comparaison=True, cohabitation=True)
    pages["/projet"] = titre, fiche(corps, modele, revision=True, comparaison=True, cohabitation=True, contexte=True)
    style = (ICI / "lecture.css").read_text(encoding="utf-8")
    script = (ICI / "sommaire.js").read_text(encoding="utf-8")
    empreinte = b64encode(sha256(script.encode()).digest()).decode()

    class Requete(BaseHTTPRequestHandler):
        def log_message(self, *args):
            pass

        def do_GET(self):
            politique = ("default-src 'none'; style-src 'unsafe-inline'; frame-ancestors 'none'; "
                         "base-uri 'none'; form-action 'none'")
            try:
                code, html = rendu(pages, self.path)
                if urlsplit(self.path).path in ("/projet", "/projet-31-v1", "/projet-31-v2", "/projet-31-v3", "/projet-31-vie-commune"):
                    html = html.replace("</head>", f"<style>{style}</style></head>")
                    html = html.replace("</body>", f"<script>{script}</script></body>")
                    politique += f"; script-src 'sha256-{empreinte}'"
            except ValueError:
                self.send_error(400)
                return
            data = html.encode()
            self.send_response(code)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(data)))
            self.send_header("Cache-Control", "no-store")
            self.send_header("Referrer-Policy", "no-referrer")
            self.send_header("Content-Security-Policy", politique)
            self.end_headers()
            self.wfile.write(data)

    return ThreadingHTTPServer(("127.0.0.1", port), Requete)


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--port", type=int, default=8726)
    with creer(cli.parse_args().port) as http:
        print(f"http://127.0.0.1:{http.server_port}/projet", flush=True)
        try:
            http.serve_forever()
        except KeyboardInterrupt:
            pass
