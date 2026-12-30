"""Présentation illustrée en lecture libre, distincte des textes d’entretien."""
import json
from commun import V3, e, preuve

ANNEXE = V3 / "consolidation2b2/annexe.md"
SEUIL = 120_000  # Centimes par personne et par mois.


def euros(centimes):
    entier, reste = divmod(centimes, 100)
    return f"{entier:,}".replace(",", " ") + (f",{reste:02d}" if reste else "") + " €"


def complement(ressources, personnes=1):
    """Trois quarts de l'écart positif, arrondis au centime le plus proche."""
    return (3 * max(0, SEUIL * personnes - ressources) + 2) // 4


def segments(parts):
    largeurs = " ".join(f"{n}fr" for n, _ in parts)
    cases = "".join(f'<span class="{classe}"></span>' for _, classe in parts)
    return f'<div class="parts" aria-hidden="true" style="grid-template-columns:{largeurs}">{cases}</div>'


def exemple(titre, retraite, minimum=0):
    deja = retraite + minimum
    ajout = complement(deja)
    total = deja + ajout
    donnees = [(retraite, "pension", "de retraite")]
    if minimum:
        donnees.append((minimum, "minimum", "de minimum vieillesse"))
    donnees.extend([(ajout, "ajout", "de complément"), (SEUIL - total, "reste", "manquent encore pour atteindre le seuil")])
    legende = "".join(f'<li class="{classe}">{euros(n)} {texte}</li>' for n, classe, texte in donnees)
    return f"""<figure class="echelle exemple">
    <figcaption>{e(titre)} · avant impôt</figcaption>
    <div class="borne">Seuil de 1 200 € par mois</div>
    {segments([(n, classe) for n, classe, _ in donnees])}
    <ul>{legende}</ul>
    <strong>{euros(deja)} + {euros(ajout)} = {euros(total)} par mois</strong></figure>"""


def couples():
    # Deux exemples pédagogiques distincts de la comparaison à coût égal de l’annexe.
    camille, partenaire = 90_000, 200_000
    autre = 100_000
    personnel = complement(camille)
    foyer = complement(camille + partenaire, 2)
    cout_perso = personnel + complement(partenaire) + 2 * complement(autre)
    cout_foyer = foyer + complement(2 * autre, 2)
    impot = 10_000
    hausse = impot * 17 // 100
    a, b = camille + personnel, partenaire - impot - hausse
    moitie = (a + b) // 2

    def partage(titre, x, y):
        return f"""<div class="distribution"><h3>{titre}</h3>
        {segments([(x, "pension"), (y, "ajout")])}
        <div><span>Camille <strong>{euros(x)}</strong></span>
        <span>Autre personne <strong>{euros(y)}</strong></span></div></div>"""

    return f"""
    <section class="duo">
    <h2 id="couples" tabindex="-1">En couple, faut-il compter les deux revenus ?</h2>
    <p>Camille vit avec une personne qui reçoit 2 000 € par mois. Le couple dispose donc
    de 2 900 €. Mais si chacun garde son argent, Camille n’a que 900 € pour vivre.</p>
    <p>Dans un autre couple, chacun reçoit 1 000 €, soit 2 000 € à deux.
    <strong>Camille a le revenu le plus faible des quatre. Pourtant, c’est l’autre couple
    qui a le moins pour vivre à deux.</strong></p>
    <p>Quelle version choisir ? On peut comparer les ressources de chacun à 1 200 €,
    ou additionner les ressources des deux personnes et comparer le total à 2 400 €.
    Les aides reçues comptent dans les deux versions. Le complément couvre les trois quarts de ce qui manque.</p>
    <table><caption>Complément mensuel avant impôt · exemple fictif</caption>
    <thead><tr><th scope="col">Ce qu’on compare</th>
    <th scope="col"><svg aria-hidden="true" viewBox="0 0 48 32" width="48" height="32"><circle cx="24" cy="8" r="5"/><path d="M14 30v-4a10 10 0 0 1 20 0v4"/></svg>Protéger<br/>la personne</th>
    <th scope="col"><svg aria-hidden="true" viewBox="0 0 48 32" width="48" height="32"><circle cx="13" cy="8" r="5"/><circle cx="35" cy="8" r="5"/><path d="M3 30v-4a10 10 0 0 1 20 0v4m2 0v-4a10 10 0 0 1 20 0v4"/></svg>Protéger<br/>le foyer</th></tr></thead>
    <tbody>
    <tr><th scope="row">Seuil</th><td>1 200 €<br/>par personne</td><td>2 400 €<br/>à deux</td></tr>
    <tr><th scope="row">Couple de Camille<small>900 € et 2 000 €</small></th>
    <td>{euros(personnel)}<small>pour Camille</small></td><td>{euros(foyer)} à deux</td></tr>
    <tr><th scope="row">Autre couple<small>1 000 € chacun</small></th>
    <td>{euros(complement(autre))} chacun</td><td>{euros(complement(2 * autre, 2))} à deux<small>150 € chacun</small></td></tr>
    <tr><th scope="row">Coût total</th><td>{euros(cout_perso)}</td><td>{euros(cout_foyer)}</td></tr>
    </tbody></table>
    <p>Les 2 900 € du couple de Camille dépassent 2 400 €. Si l’on compte les deux revenus ensemble,
    Camille ne reçoit donc aucun complément, même si l’autre personne ne partage rien.</p>
    <details><summary>Et si l’État dépensait la même somme dans les deux versions ?</summary>
    <p>Dans la version par foyer, l’État dépenserait 225 € de moins.
    Il pourrait consacrer cette différence à l’autre couple, qui recevrait alors 525 € au lieu de 300 €.
    Pour y arriver, il faudrait changer le seuil de la version par foyer.</p>
    <p>{preuve(ANNEXE, "Voir le calcul à budget égal avec les deux couples de l’étude", 19)}.
    L’étude utilise d’autres montants pour tenir compte du minimum vieillesse.</p></details>
    </section>
    <section class="partage">
    <h2>Et si Camille et l’autre personne partageaient tout ?</h2>
    <p>Reprenons la version par personne. Camille reçoit le complément de 225 €.
    Dans cet exemple fictif, l’autre personne paie tout l’impôt du couple.
    On suppose que le complément lui-même n’est pas imposé.</p>
    <table><caption>Ce qui reste chaque mois avant de partager</caption>
    <thead><tr><th scope="col">Par mois</th><th scope="col">Camille</th><th scope="col">Autre personne</th></tr></thead>
    <tbody><tr><th scope="row">Ressources</th><td>{euros(camille)}</td><td>{euros(partenaire)}</td></tr>
    <tr><th scope="row">Complément</th><td>+ {euros(personnel)}</td><td>0 €</td></tr>
    <tr><th scope="row">Impôt habituel</th><td>0 €</td><td>− {euros(impot)}</td></tr>
    <tr><th scope="row">Hausse de 17 % <a href="#financement" aria-label="Pourquoi cette hausse de 17 % ?">¹</a></th><td>0 €</td><td>− {euros(hausse)}</td></tr>
    <tr><th scope="row">Après impôt</th><td>{euros(a)}</td><td>{euros(b)}</td></tr></tbody></table>
    <p class="estimate">¹ Pour financer le complément, on envisage ici une hausse de 17 % de l’impôt déjà dû.
    <a href="#financement">Qui paierait davantage et cette hausse suffirait-elle ?</a></p>
    <figure class="echelle repartition">
    <figcaption>Comment se répartissent les {euros(a + b)} du couple après impôt ?</figcaption>
    {partage("Chacun garde son argent", a, b)}
    {partage("Tout est partagé à parts égales", moitie, moitie)}
    </figure>
    <p>En partageant tout, Camille pourrait dépenser <strong>{euros(moitie - a)} de plus par mois</strong>.
    Le partage vient après le calcul du complément et de l’impôt. Les ressources de départ restent
    les mêmes, donc le complément et l’impôt aussi.</p>
    <details><summary>Et si le couple ne partageait qu’une partie de son argent ?</summary>
    <p>Si chacun gardait 60 % de son argent et mettait les 40 % restants en commun,
    chacun récupérerait la moitié du pot commun. Camille disposerait de {euros((4*a+b)//5)}
    et l’autre personne de {euros((a+4*b)//5)} par mois.
    On ne sait pas comment ce couple s’organiserait en réalité.</p></details>
    </section>"""


def financement():
    f = json.loads(ANNEXE.with_name("resultats.json").read_text(encoding="utf-8"))["finances"]
    bas, centre, haut = (a["depense"] for a in f["couts_pleins"])
    ir17, ir22 = (f["essais"][cle]["plein"][1] for cle in ("IR17", "IR22"))
    base = ir17["assiette_avant"]

    def montant(valeur, decimales=1):
        return f"{valeur:.{decimales}f}".replace(".", ",")

    def barre(label, x, classe=""):
        largeur = 100 * x / base
        return f"""<div class="mesure"><div>{e(label)} <strong>{montant(x)} Md€</strong></div>
        <div class="rail" aria-hidden="true"><div class="{classe}" style="width:{largeur:.3f}%"></div></div></div>"""

    return f"""
    <h2 id="financement" tabindex="-1">Qui paierait davantage ?</h2>
    <p>Pour financer le complément personnel, une piste serait d’augmenter
    <strong>l’impôt sur le revenu des foyers qui en paient déjà</strong>, actifs ou retraités.
    On étudie deux hausses possibles, séparément.</p>
    <p>Pour un foyer qui paie 100 € d’impôt par mois en moyenne, la hausse de 17 %
    porterait l’impôt à <strong>117 €</strong>. Avec la hausse de 22 %, ce serait
    <strong>122 €</strong>. Un foyer qui ne paie pas cet impôt ne paierait rien de plus.</p>
    <h3>Est-ce que cela suffirait pour tout le pays ?</h3>
    <p>Si toutes les personnes concernées demandaient le complément, il coûterait entre
    {montant(bas)} et {montant(haut)} milliards d’euros par an. L’estimation centrale
    est de {montant(centre)} milliards, frais de gestion compris.</p>
    <figure class="echelle financement">
    <figcaption>Coût et recettes en 2032 · milliards d’euros par an aux prix de 2026</figcaption>
    <p class="estimate">[Estimation ordre de grandeur] · Hypothèse centrale · même échelle depuis zéro</p>
    {barre("Impôt sur le revenu avant réforme", base, "base")}
    {barre("Coût du complément, gestion comprise", centre, "cout")}
    {barre("Recettes supplémentaires nettes avec la hausse de 17 %", ir17["differentiel"])}
    {barre("Recettes supplémentaires nettes avec la hausse de 22 %", ir22["differentiel"])}
    </figure>
    <p><strong>À 17 %</strong>, il manquerait {montant(-ir17["solde_partiel"])} milliards d’euros par an.
    <strong>À 22 %</strong>, il resterait {montant(ir22["solde_partiel"])} milliard dans ce calcul.</p>
    <p>Cette marge est fragile. Pour 100 € d’impôt attendus après la hausse, on suppose que
    l’État en encaisserait 95 €. S’il en encaissait 94 €, il manquerait environ
    500 millions d’euros par an, même avec la hausse de 22 %.
    <strong>Le financement reste incertain.</strong></p>
    <p>{preuve(ANNEXE, "Vérifier le coût et les recettes des deux hausses d’impôt", 55)}</p>
    <details><summary>D’où viennent les chiffres ?</summary>
    <p>La référence de {montant(base,3)} milliards est une hypothèse pour 2032.
    Le calcul part de l’impôt net provisoire de 2025, après réductions et crédits, soit
    {montant(f["essais"]["IR17"]["repere"])} milliards d’euros courants, multiplié par un facteur
    supposé de 0,98. Cette approximation inclut les restitutions. La somme des seuls impôts
    positifs qui seraient majorés reste à établir.</p>
    <p>On compare ce que l’État encaisserait après la hausse avec ce qu’il aurait perçu sans réforme.
    La perte supposée touche à la fois l’impôt initial et la hausse. À 22 %, pour 100 € d’impôt initial,
    l’État attendrait 122 €. S’il en encaisse 95 %, il reçoit 115,90 €, soit 15,90 € de plus qu’avant.</p>
    <p>{preuve(ANNEXE, "Vérifier la référence de la DGFiP et ses limites", 72)} ·
    {preuve(ANNEXE, "Vérifier ce qui change entre 95 % et 94 %", 68)}</p></details>"""
