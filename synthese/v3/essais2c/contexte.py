"""Compléments de lecture du 31 décembre. Les versions antérieures gardent leur texte."""
from math import prod
from commun import THEMES, V3, preuve
from repere import ANNEXE


def nombre(x, decimales=0):
    return f"{x:,.{decimales}f}".replace(",", " ").replace(".", ",")


def quotidien():
    # CNLE, tableau 3 p. 164, colonne ville moyenne. IPC 2019–2025 puis novembre 2026.
    ipc = prod([1.011, 1.005, 1.016, 1.052, 1.049, 1.020, 1.009, 1.0272])
    lignes = []
    for statut, logement in (("Propriétaire sans emprunt", 402), ("Location sociale", 602),
                             ("Location privée", 855)):
        total = round((1023 + logement) * ipc, -1)
        lignes.append(f'<tr><th scope="row">{statut}</th><td>{nombre(total)} €</td>'
                      f'<td>{nombre(round(logement * ipc, -1))} €</td></tr>')
    return f"""<section>
    <h2 tabindex="-1" id="quotidien">Qu’est-ce que cela changerait au quotidien ?</h2>
    <p>Imaginons que Camille vive seule avec 900 € de retraite et 143,59 € de minimum vieillesse.
    Ses ressources passeraient de <strong>1 043,59 € à 1 160,90 €</strong> par mois
    grâce au projet. Les <strong>117,31 € de plus</strong> représentent un peu moins de la moitié
    du budget d’alimentation et de boissons d’une personne retraitée seule dans notre exemple
    de ville moyenne (environ {nombre(round(228 * ipc, -1))} € par mois).</p>
    <p>Ces 117 € pourraient servir à faire les courses ou à se déplacer pour voir ses proches.
    La même pension laisse bien moins de marge quand il faut payer un loyer.</p>
    <details id="logement"><summary>Propriétaire ou locataire, quel budget pour vivre seul ?</summary>
    <p>Le Conseil national des politiques de lutte contre la pauvreté et l’exclusion sociale
    a demandé à des habitants ce qu’il fallait pour vivre décemment et participer à la vie sociale.
    Voici trois budgets pour une même vie en ville moyenne, avec les mêmes dépenses hors logement.</p>
    <div class="comparatif"><table><caption>Budget mensuel indicatif, logement compris</caption>
    <thead><tr><th scope="col">Situation</th><th scope="col">Total</th><th scope="col">Dont logement</th></tr></thead>
    <tbody>{''.join(lignes)}</tbody></table></div>
    <p>Même sans emprunt, il reste des charges et de l’entretien. Dans le privé, le seul poste logement
    approche ici le revenu de Camille avant le complément. Une aide au logement pourrait réduire
    ce que Camille paie. Nous ne connaissons ni ses droits à cette aide ni son épargne.</p>
    <p><strong>Combien ont déjà un logement à eux ?</strong> Parmi les bénéficiaires du minimum
    vieillesse étudiés par la DREES, 16 % étaient propriétaires, en cours d’achat ou usufruitiers,
    35 % locataires du parc social et 20 % du privé. D’autres étaient notamment hébergés.
    Cette enquête de 2018 ne donne ni le patrimoine ni la part de propriétaires de toutes les
    personnes de 65 ans ou plus ayant moins de 1 200 € à leur nom.</p>
    <p class="estimate">[Estimation ordre de grandeur] · Budgets de référence de 2018 ramenés
    aux prix de novembre 2026 avec l’inflation générale, arrondis à la dizaine d’euros.
    Les loyers locaux peuvent évoluer autrement. Ces repères ne mesurent ni les dépenses
    réelles de Camille ni le minimum vital.
    {preuve(V3 / 'essais2c/budgets.md', 'Vérifier le panier, les prix et les populations', 1)}</p>
    </details></section>"""


def fourchette(couts):
    lignes = []
    for cas, c in zip(("Basse", "Centrale", "Haute"), couts, strict=True):
        lignes.append(f"""<li><strong>{cas} · {nombre(c['depense'], 1)} milliards</strong><br>
        {nombre(c['verses_M'], 3)} millions de personnes × {nombre(c['unite'])} € par mois × 12 mois
        + {nombre(1000 * (c['gestion'] + c['investissement']))} millions d’euros de frais.</li>""")
    return f"""<details id="fourchette"><summary>Pourquoi le coût varie-t-il autant ?</summary>
    <p>Combien de personnes rempliraient les conditions en 2032 ? Et de combien leurs ressources
    seraient-elles inférieures au seuil ? Dans l’hypothèse haute, le nombre de bénéficiaires
    est plus de deux fois et demie plus grand et chacun reçoit en moyenne deux fois plus.</p>
    <ul>{''.join(lignes)}</ul>
    <p>Dans les trois cas, toutes les personnes éligibles demandent l’aide. On fait varier
    le nombre de personnes de 65 ans ou plus, la part éligible (15, 23 ou 34 %) et les ressources
    moyennes des bénéficiaires (920, 800 ou 640 € par mois). Il faudrait connaître ensemble les
    pensions, aides déjà versées et autres revenus de chaque personne pour resserrer l’estimation.</p>
    <p class="estimate">[Estimation ordre de grandeur] · Dépenses annuelles en euros de 2026, montants arrondis.
    Ces hypothèses n’ont pas de probabilité connue. Le coût réel pourrait sortir de cette fourchette.
    {preuve(ANNEXE, 'Retrouver les calculs à recours intégral', 55)}</p></details>"""


def alternatives():
    choix = [
        ("06", "semaine-trente-deux-heures", "Passer progressivement à 32 heures",
         "Financer notamment les remplacements pour maintenir les services. Les employeurs devraient trouver les personnes à recruter."),
        ("12", "bascule-production-consommation", "Compenser en partie une hausse de TVA",
         "Aider les ménages et couvrir les achats publics devenus plus chers. La hausse de TVA servirait aussi à réduire certains impôts des entreprises. Des consommateurs resteraient perdants."),
        ("03", "autonomie-haute-intensite", "Renforcer les capacités militaires françaises",
         "Recruter, acheter des équipements et constituer des stocks. Une partie de cette dépense diminuerait une fois les stocks constitués."),
    ]
    lignes = []
    for theme, cle, titre, description in choix:
        v = next(v for v in THEMES[theme]["variantes"] if v["id"] == cle)
        b = v["impact_budgetaire_annuel_mdeur"]
        bas, centre, haut, recettes = [nombre(b[k], 2).rstrip("0").rstrip(",")
                                      for k in ("depenses_min", "depenses_central", "depenses_max", "recettes_central")]
        lignes.append(f"""<li><a href="/vision/{cle}">{titre}</a> · <strong>{centre} milliards</strong>
        ({bas} à {haut}). {description} Recettes prévues au centre du calcul : {recettes} milliards.</li>""")
    return f"""<details id="alternatives"><summary>Que pourrait-on faire d’autre avec environ 14 milliards par an ?</summary>
    <p id="autres-projets" tabindex="-1">Le complément coûterait 13,8 milliards dans l’hypothèse centrale. Voici trois projets de
    Visions France dont les <strong>dépenses publiques annuelles avant recettes</strong> sont proches.</p>
    <ul>{''.join(lignes)}</ul>
    <p>Renoncer au complément ne libérerait pas automatiquement 14 milliards.
    On pourrait aussi renoncer à la hausse d’impôt. Chaque projet a ses propres recettes et ses propres
    contraintes. On peut en combiner certains à condition de vérifier les moyens disponibles.</p>
    <p class="estimate">[Estimation ordre de grandeur] · Milliards d’euros de 2026 en 2032,
    avant intérêts. Les montants entre parenthèses correspondent aux hypothèses basse et haute.</p></details>"""


def contextualiser(article, couts):
    origine = f"""<details id="origine"><summary>Pourquoi étudier cette idée en plus des quatre visions du travail ?</summary>
    <p>Les quatre visions proposent de travailler moins chaque semaine, de partir plus tôt,
    de prolonger sa carrière ou de protéger son revenu entre deux emplois.
    Dans chaque cas, Camille peut encore avoir 900 € à son nom à 67 ans,
    avec un conjoint qui touche 2 000 €. Qui lui garantit alors un revenu personnel supplémentaire ?</p>
    <p>Aucune des <a href="/theme/06">quatre visions</a> ne prévoit ce versement.
    L’idée étudiée donnerait la priorité à l’autonomie financière, même sans carrière complète et même
    dans un couple aisé. Reste à décider si cette protection pourrait accompagner plusieurs visions
    ou justifierait de choisir un autre projet à leur place.</p>
    <p>{preuve(ANNEXE, 'Comparer les cinq priorités et leurs coûts', 5)}</p></details>"""
    seuil = f"""<details id="seuil"><summary>Pourquoi 1 200 € et pourquoi les trois quarts ?</summary>
    <p>Visions France a choisi le même chiffre pour comparer plusieurs façons d’aider.
    Il fixe le revenu à partir duquel l’aide s’arrête. Nous ne l’avons déduit ni d’un seuil
    de pauvreté ni du prix d’un panier de courses.</p>
    <p>Avec 900 € de ressources, Camille recevrait <strong>150 €</strong> si on fixait le seuil à
    1 100 €, <strong>225 €</strong> à 1 200 € et <strong>300 €</strong> à 1 300 €.
    Relever le seuil aide davantage et ouvre le droit à plus de monde, ce qui coûte plus cher.</p>
    <p>Avec la règle des trois quarts, si la retraite passe de 900 à 1 000 €, l’aide baisse de
    75 €. Camille garde donc 25 € de plus par mois. Couvrir tout l’écart garantirait 1 200 €,
    mais les 100 € de retraite supplémentaires ne changeraient plus le total.</p>
    <p>{preuve(V3 / 'conception2b/cas.md', 'Retrouver les règles comparées', 7)}</p></details>"""
    for marque, ajout in [
        ('<a href="#couples">', '<a href="#quotidien">Le quotidien</a>'),
        ('</section>', origine),
        ('<p class="estimate">Exemples fictifs', seuil),
        ('<section>\n<h2 id="couples"', quotidien()),
        ('<details id="gestion">', fourchette(couts) + '<p><a href="#autres-projets">Comparer avec d’autres projets autour de 14 milliards par an</a></p>'),
        ('</section>\n<section>\n<h2 id="preuves"', alternatives()),
    ]:
        if marque not in article:
            raise ValueError(marque)
        article = article.replace(marque, ajout + "\n" + marque, 1)
    return article.replace("Troisième version · Vie commune", "Quatrième version · Budget quotidien").replace(
        "Proposition de Visions France à l’étude · hors des scénarios actuels",
        "Proposition à l’étude · hors simulation")
