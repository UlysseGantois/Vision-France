"""Adaptateur du pilote B1 v2. Exécution locale sans consultation des fiches."""
from collections import defaultdict
import json
from pathlib import Path
import re
import subprocess
import sys
from urllib.parse import urldefrag

ICI = Path(__file__).resolve().parent
V3 = ICI.parent
sys.path.insert(0, str(V3))
from vague3.verifier import selection, lot
from b1.contrat import (empreintes, etats, exiger, h, lignes, piece, sources, valider_format)


PAGES = {"camille": "../lot06/README.md", "noe": "../lot06/noe.md",
         "usine": "../vague3/18.md", "barrage": "../vague3/01.md", "pompe": "12.md"}
FISC = "12-fiscalite-finances-publiques"
TITRES = {
    "retraite-soixante-deux-ans": ("Retraite à 62 ans", 228),
    "contrats-flexibilite": ("Contrats de flexibilité", 290),
    "chaleur-collective-et-eau": ("Chaleur collective et eau par bassin", 327),
    "autonomie-strategique-multipolaire": ("Autonomie stratégique et coalitions", 341),
    "europe-des-nations": ("Europe des nations", 374),
    "bascule-production-consommation": ("Bascule des impôts de production vers la consommation", 488),
}


def perimetre():
    exiger(__debug__, "Activer les assertions du filtre historique")
    ouverts = selection()
    ouverts["12"] = {k.split("::")[1]: v for k, v in lot.lire(lot.PARTITION)["assignments"].items()
                     if k.startswith(FISC + "::") and v in {"decouverte", "cas_temoins"}}
    exiger(len(ouverts["12"]) == 7, "Partition du 12")
    return ouverts


def charger():
    ouverts = perimetre()
    return ouverts, lot.lire(ICI / "schema.json"), lot.lire(ICI / "exemples.json")


def verifier_migration(d, rejouer=False):
    """Les empreintes historiques restent indépendantes du jeu corrigible."""
    trace = lot.lire(ICI / "migration.json")
    exiger(h(trace) == "010dec95d29b67fca8b06c3a1c5beef793ab5d4567629cfac2a6e6049d0e6b7f",
           "Table de migration modifiée")
    releve = (V3 / "CALIBRATION_V3-3_RESULTATS.md").read_text("utf8")
    exiger(h(releve) == "0bc70f03abb406cb37f516288499173b855bcd0bd1a12451f5ec536f85a3e1e6",
           "Relevé de calibration modifié")
    initiaux = {k: d["avis"][k][0] for k in trace["avis_migres"] if k in d["avis"]}
    exiger(h(initiaux) == "2d56bc59bc49bdca88f171a76a3060c4967d3231fb317d2bbe74dbbdab605d92",
           "Avis de séance manquant ou altéré")
    socle = d["avis"]["I-06-03-1"]
    exiger(len(socle) >= 2 and h(socle[1]) == "9b7ab765fcfc5534686a6df4cfe57b5d76a970bb3f08e038ea32451e79eb87c5",
           "Arbitrage du 1er janvier manquant ou altéré")
    attendus = dict(re.findall(r"`(A-\w+)` \(`([a-f0-9]{64})`", releve))
    exiger(len(attendus) == 7 and attendus.items() <= trace["attributions"].items(), "Empreintes B1")
    usages = re.findall(r"`(U-[a-z]+-[0-9-]+)`", releve)
    exiger(len(usages) == 9 and {trace["usages"][u] for u in usages} ==
           {k for k in initiaux if k.startswith("I-")}, "Correspondance des usages")
    if not rejouer:
        return
    original = json.loads(subprocess.check_output(
        ["git", "show", trace["base"] + ":synthese/v3/b1/exemples.json"], cwd=ICI))
    exiger(trace["attributions"] == {"A-" + k: empreinte_v1(original, k)
                                     for k in original["passages"]}, "Sources initiales")
    exiger(trace["usages"] == {f'U-{k}-{code}-{i}': f'I-{code}-{i}'
                               for code, m in original["mesures"].items()
                               for i, l in enumerate(m["lectures"], 1) for k in sources(l)}, "Usages B1")


def empreinte_v1(d, p):
    # La décision humaine porte sur le passage en contexte, y compris les autres
    # versions de la mesure. L'accès HTTP seul n'invalide pas une attribution.
    def preuve(k):
        return [{a: v for a, v in piece(d, k).items() if a != "acces"},
                {a: v for a, v in d["passages"][k].items() if a not in {"visa", "attribution"}}]

    mesures = {c: m for c, m in d["mesures"].items()
               if any(p in sources(l) for l in m["lectures"])}
    contexte = {k: preuve(k) for m in mesures.values() for l in m["lectures"] for k in sources(l)}
    paquet = [p, mesures, contexte, [d["cas"][m["cas"]] for m in mesures.values()]]
    return h(paquet)


def valider(ouverts, schema, d):
    ref = lot.lire(V3 / "situations/reference.json")["themes"]
    questions = {}
    for t in ref:
        if t[:2] in ouverts:
            situations = lot.lire(V3 / "situations" / t / "releve.json")["situations"]
            questions[t] = {q["id"] for s in situations for q in s["questions"]}
    valider_format(schema, d, ouverts, ref, questions)
    verifier_migration(d)
    exiger({cas: obj[2] for cas, obj in d["cas"].items()} == PAGES, "Pages du pilote")
    exiger({cle for cle, _, _ in lignes(d)} ==
           {v[2:] for v in lot.lire(ICI / "migration.json")["usages"].values()}, "Interprétation perdue")
    for code, m in d["mesures"].items():
        t = d["cas"][m["cas"]][0]
        exiger(("incidence" in m) == (t == FISC), "Séparer règle, incidence et incertitude")
        natures = {piece(d, l["passage"])["nature"] for l in m["lectures"]}
        portee = {"question écrite": "individuelle", "amendement": "amendement rejeté"}
        attendu = "versions distinctes" if len(natures) > 1 else portee.get(min(natures), min(natures))
        exiger(m["portee"] == attendu, "Portée incompatible avec la pièce")
        for l in m["lectures"]:
            exiger(l["liens"].keys() <= TITRES.keys(), "Vision hors pilote")
            if m["portee"] == "individuelle" or code in {"06-03", "06-05"}:
                exiger(not l["liens"], "Rapprochement suspendu")
            if code == "12-01":
                exiger(l["passage"] == "taux" and l["appuis"] == ["prix"] and
                       list(l["liens"]) == ["bascule-production-consommation"] and
                       l["liens"]["bascule-production-consommation"]["type"] == "divergence_contre_exemple",
                       "Contre-exemple requis")
    lectures = {cle: l for cle, _, l in lignes(d)}
    exiger({l["passage"] for l in d["mesures"]["18-03"]["lectures"]} == {"recours", "sortie"},
           "Version effacée")
    exiger(set(lectures["18-04-1"]["liens"]) ==
           {"autonomie-strategique-multipolaire", "europe-des-nations"}, "Deux motifs distincts")
    exiger(d["passages"]["vie"]["fond"] == "ambigu" and
           d["passages"]["prix"]["fond"] == "effet incertain", "Nature du doute")


def verifier_visions(d):
    # Aucune ouverture à partir d'une URL ou d'un chemin libre.
    extraits = {}
    ref = lot.lire(V3 / "situations/reference.json")["themes"]
    for t, visions in ref.items():
        for v in TITRES.keys() & set(visions):
            cible = V3.parents[1] / "themes" / t / "dossier.md"
            with cible.open(encoding="utf8") as fichier:
                ligne = next(l for i, l in enumerate(fichier, 1) if i == TITRES[v][1]).rstrip("\n")
            extraits[v] = ligne
            for cle, _, lecture in lignes(d):
                if v in lecture["liens"]:
                    exiger(h([t, v, ligne]) == lecture["liens"][v]["preuve_vision"],
                           f"L-{cle}-{v} · vérifier la ligne de la vision et mettre à jour sa preuve")
    return extraits


def ancre(nom):
    return f'<a id="{nom}"></a>'


def adresse(d, k):
    url = piece(d, k)["url"]
    page = d["passages"][k].get("page")
    return f"{urldefrag(url)[0]}#page={page}" if page else url


TYPES = {
    "convergence_mecanisme": "Mécanisme commun",
    "priorite_commune": "Priorité commune",
    "convergence_conditionnelle": "Convergence sous condition",
    "divergence_contre_exemple": "Contre-exemple · divergence",
}

# Une carte par décision concrète, y compris les deux questions individuelles en regard.
CARTES = [
    ("Camille et le minimum", ["06-05"]),
    ("Camille et le socle", ["06-03"]),
    ("Une aide à l’usine", ["18-04"]),
    ("Le plein de carburant", ["12-01"]),
    ("Camille et les deux minimums", ["06-01", "06-02"]),
    ("Deux questions sur les ressources du couple", ["06-06", "06-07"]),
    ("Le départ de Noé · page de campagne", ["06-09"]),
    ("Le départ de Noé · livre", ["06-08"]),
    ("Le barrage · exploitant", ["01-01"]),
    ("Le barrage · gestion de la vallée", ["01-02"]),
    ("Le barrage · enchères", ["01-03"]),
    ("L’usine · vote parlementaire", ["18-01"]),
    ("L’usine · référendum", ["18-02"]),
    ("L’usine · deux versions à comparer", ["18-03"]),
]
PONTS = {
    "usine": "[R5 · Si la décision négative demeure, qui peut autoriser le paiement et sur quelle preuve ?](../vague3/preuves18.md#droit)",
    "barrage": "[Préalable physique · Si la réserve doit tenir jusqu’en août, quelle énergie peut encore être livrée en juillet ?](../vague3/preuves01.md#eau)",
    "pompe": "[R1 · Qui reçoit le gain si le prix payé ne baisse pas, et quelle recette faudrait-il remplacer ?](12.md)",
    "camille": "[R1 · Quels droits existants seraient remplacés avant de compter une dépense supplémentaire ?](../lot06/preuves.md#socle)",
    "noe": "[Préalable · Quelles périodes sont reconnues pour le taux plein ?](../lot06/preuves.md#depart)",
}


def avis(d, etat, cible):
    texte = f'**{etat[cible]}**'
    if cible in d["avis"] and not etat[cible].startswith("à réexaminer"):
        a = d["avis"][cible][-1]
        texte += ' · ' + a["motif"]
        if "condition" in a:
            texte += ' ' + a["condition"]
    return texte


def attribution(d, etat, k):
    etat_a = etat["A-" + k]
    fond = d["passages"][k]["fond"]
    if etat_a != "confirmée":
        if fond == "ambigu":
            fond = "sens à vérifier sur la pièce"
        return f"**{etat_a}** · attribution non confirmée. Lecture provisoire · {fond}"
    return f"**{etat_a}** · " + ("texte ambigu" if fond == "ambigu" else fond)


def citation(d, k):
    s, p = piece(d, k), d["passages"][k]
    manque = (" **Texte intégral non reproduit ici, lecture directe à compléter.**"
              if s["lecture"] != "texte intégral" else "")
    return (f'[{s["auteur"]}]({adresse(d,k)}) · {s["nature"]} · {s["date"]} · {p["repere"]}'
            f'\n\nCtrl+F **{p["recherche"]}** · {s["lecture"]} · {s["acces"]}.{manque}'
            f'\n\n> « {p["extrait"]} »\n\n**Contexte résumé par la rédaction.** {p["contexte"]}')


def rapprochement(d, etat, cle, v, lien, destination):
    cible = f"L-{cle}-{v}"
    portee = ""
    if etat[cible] == "accord de principe":
        portee = " L’accord porte uniquement sur l’affichage d’une divergence, sous réserve de lecture."
    elif etat[cible] == "conserver" and d["avis"][cible][-1]["origine"].startswith("CALIBRATION_"):
        portee = " L’avis porte sur le rapprochement. Le type proposé reste à relire."
    opposition = " Choix opposés, aucun soutien déduit." if lien["type"] == "divergence_contre_exemple" else ""
    return (f'**{TYPES[lien["type"]]}** (type proposé) · [{TITRES[v][0]}]({destination}) · {lien["raison"]} '
            f'**Limite.** {lien["limite"]}{opposition}\n\nAvis sur ce lien · {avis(d, etat, cible)}{portee}')


def analyse(d, etat, cle, m, l, prefixe):
    blocs = [f'### {cle} · {m["mesure"]} ({m["portee"]})',
             f'**Texte principal** · A-{l["passage"]}' +
             (f' · **Contexte** · {", ".join("A-" + k for k in l["appuis"])}' if l["appuis"] else "")]
    blocs += [f'**Lecture.** {l["sens"]} **Objection.** {l["objection"]}',
              f'**Conséquence.** {l["effet"]} Coût propre {m["cout"]}.',
              'Avis éditorial · ' + avis(d, etat, "I-" + cle)]
    if "incidence" in m:
        for titre, champ in [("Règle", "regle"), ("Incidence", "mecanisme"), ("Incertitude", "incertitude")]:
            blocs.append(f'**{titre}** · {m["incidence"][champ]}')
    for v, lien in l["liens"].items():
        blocs.append(rapprochement(d, etat, cle, v, lien, prefixe + "#" + v))
    if not l["liens"]:
        blocs.append(f'**Rapprochement suspendu.** {l["refus"]}')
    return blocs


def cartes(d, etat):
    file = ["# Relecture · une carte à la fois",
            "[Préparer les cartes avec paragraphes originaux](controle-v2.md) · Lisez les passages ensemble puis notez ce que vous en retenez "
            "et ce qui manque. Les citations sont des extraits. Les résumés donnent le voisinage du texte. "
            "Les points entre crochets marquent une coupure. La seconde partie reste fermée au départ.",
            " · ".join(f'[{titre}](#carte-{codes[0]})' for titre, codes in CARTES)]
    vus = set()
    for titre, codes in CARTES:
        entrees = [(cle, m, l) for cle, m, l in lignes(d) if cle.rsplit("-", 1)[0] in codes]
        cas = entrees[0][1]["cas"]
        passages = list(dict.fromkeys(k for _, _, l in entrees for k in sources(l)))
        file += ["---", ancre("carte-" + codes[0]), "## " + titre, "**Cas fictif.** " + d["situations"][cas]]
        for k in passages:
            if k not in vus:
                file.append(ancre(k))
            file += [f'### Passage A-{k}', citation(d, k)]
        file += ["**Avant de déplier** · Que garantit le texte dans ce cas ? Quel mot ou passage vous fait hésiter ? "
                 "Notez votre réponse, le temps actif et tout problème d’accès.",
                 "<details><summary>Confronter ma lecture aux objections, aux liens et aux avis</summary>"]
        if any("A-" + k in d["avis"] for k in passages):
            file.append("Les avis de séance concernent les extraits et les usages examinés. "
                        "Les ajouts de présentation et de contexte restent à relire.")
        for k in passages:
            p = d["passages"][k]
            statut = attribution(d, etat, k)
            if "A-" + k in d["avis"] and not etat["A-" + k].startswith("à réexaminer"):
                statut += " · " + d["avis"]["A-" + k][-1]["motif"]
            if k in vus:
                statut += f' · [Attribution déjà présentée](#{k}) · ne pas la ressaisir.'
            file += [f'**A-{k}** · {statut}', f'{p["question"]} {p["sondage"]}']
            vus.add(k)
        for cle, m, l in entrees:
            file += analyse(d, etat, cle, m, l, "lectures.md")
        file += [PONTS[cas], "Décidez séparément pour chaque lecture et, au besoin, pour chacun de ses liens. "
                 "Un texte peut être fidèle et garder deux sens. Notez le motif et la preuve qui changerait votre avis.",
                 f'[Page citoyenne]({PAGES[cas]}) · [Retour aux parcours](lectures.md#{cas}) · [Mode de saisie](README.md)',
                 "</details>"]
    return "\n\n".join(file) + "\n"


def rendre(d):
    etat = etats(d)
    index = defaultdict(list)
    guide = ["# D’une conviction aux visions, et retour",
             f'Consultation du {d["consultation"]}. Exemples choisis. Les rapprochements proposés '
             'par Visions France n’engagent aucun acteur. Aucun financement transféré. '
             'Les avis de séance ne valident ni les résumés ajoutés ni la présentation v2.',
             "[Entrer par une vision](#visions) · [Relire sans voir l’analyse](relecture.md) · [Bilan](README.md)"]
    for cas, (_, question, _) in d["cas"].items():
        guide.append(f"[{question}](#{cas})")
    for cas, (theme, question, page) in d["cas"].items():
        guide += [ancre(cas), f"## {question}", f"[Lire le cas]({page}) · [Comparer les visions](#visions)", PONTS[cas]]
        for cle, m, l in lignes(d):
            if m["cas"] != cas:
                continue
            carte = next(codes[0] for _, codes in CARTES if cle.rsplit("-", 1)[0] in codes)
            guide += [ancre(cle), f'[Carte de relecture](relecture.md#carte-{carte})']
            for k in sources(l):
                guide.append(citation(d, k) + f' Attribution · {attribution(d, etat, k)}.')
            guide += analyse(d, etat, cle, m, l, "")
            for v in l["liens"]:
                index[v].append((cle, m, l, theme))
            if l["questions"]:
                mention = "Analogie limitée à l’instruction de la caisse après refus" if cas == "usine" else "Questions ouvertes"
                guide.append(mention + " · " + " · ".join(
                    f'[{q}](../situations/cartographie.md#{q.replace(".", "-")})' for q in l["questions"]))
            guide.append(f"[Revenir à la question](#{cas})")
    guide += [ancre("visions"), "## Partir des visions possibles",
              "Une divergence indique un choix opposé. Les cas sans rapprochement restent accessibles par question."]
    for v, entrees in sorted(index.items()):
        titre, numero = TITRES[v]
        theme = entrees[0][3]
        cible = f'../../../themes/{theme}/dossier.md#L{numero}'
        guide += [ancre(v), f"### [{titre}]({cible})"]
        for cle, m, l, _ in entrees:
            auteurs = " · ".join(f'[{piece(d,k)["auteur"]} / {k}]({adresse(d,k)}) '
                                f'({piece(d,k)["date"]}, {piece(d,k)["lecture"]}, {attribution(d, etat, k)})'
                                for k in sources(l))
            guide += [f'[{m["mesure"]}](#{cle}) · {m["portee"]} · {auteurs}',
                      f'{l["sens"]} **Objection.** {l["objection"]} Coût propre {m["cout"]}. Avis éditorial · **{etat["I-"+cle]}**.',
                      rapprochement(d, etat, cle, v, l["liens"][v], cible),
                      f'[Revoir ma question](#{m["cas"]})']
    return {"lectures.md": "\n\n".join(guide) + "\n", "relecture.md": cartes(d, etat)}


def verifier_liens(sorties):
    permis = {"README.md", "controle-v2.md", "12.md", "incidence.md", "couverture.md", *PAGES.values()}
    ancres = {"../situations/cartographie.md", "../vague3/preuves18.md",
              "../vague3/preuves01.md", "../lot06/preuves.md"}
    for texte in sorties.values():
        ids = re.findall(r'<a id="([^"]+)"></a>', texte)
        exiger(len(set(ids)) == len(ids), "Ancre dupliquée")
        for lien in re.findall(r"\]\(([^)]+)\)", texte):
            cible, ident = urldefrag(lien)
            if cible.startswith("https://"):
                continue
            if not cible or cible in sorties:
                exiger(not ident or sorties.get(cible, texte).count(ancre(ident)) == 1, lien)
            else:
                chemin = (ICI / cible).resolve()
                if cible in ancres:
                    exiger(chemin.read_text("utf8").count(ancre(ident)) == 1, lien)
                elif re.fullmatch(r"\.\./\.\./\.\./themes/(01|06|12|18)-[a-z-]+/dossier.md", cible):
                    exiger(re.fullmatch(r"L\d+", ident) and chemin.is_file(), lien)
                else:
                    exiger(cible in permis and not ident and chemin.is_file(), lien)
    aller, retour = sorties["lectures.md"].split(ancre("visions"))
    for bloc in (aller.split(ancre("12-01-1"))[1].split("<a id=")[0],
                 retour.split(ancre("bascule-production-consommation"))[1].split("<a id=")[0]):
        exiger("**Contre-exemple · divergence**" in bloc, "Divergence absente")


def main():
    exiger(sys.argv[1:] in ([], ["--generer"], ["--migration"], ["--suivi"]), "Option inconnue")
    args = charger()
    valider(*args)
    d = args[-1]
    if "--migration" in sys.argv:
        verifier_migration(d, rejouer=True)
        print("B1 initial · 18 empreintes et 23 usages retrouvés. Séance · 7 empreintes et 9 usages.")
    verifier_visions(d)
    if "--suivi" in sys.argv:
        etat = etats(d)
        for cible, digest in empreintes(d).items():
            print(f"{cible} · {etat[cible]} · {digest}")
    sorties = rendre(d)
    verifier_liens(sorties)
    for nom, texte in sorties.items():
        path = ICI / nom
        if "--generer" in sys.argv:
            tmp = path.with_suffix(".md.tmp")
            tmp.write_text(texte, encoding="utf8", newline="\n")
            exiger(tmp.read_text("utf8") == texte, nom)
            tmp.replace(path)
        exiger(path.read_text("utf8") == texte, f"{nom} périmé")
    print(f'{len(CARTES)} cartes · {len(d["passages"])} passages · {sum(1 for _ in lignes(d))} lectures · '
          f'{sum(len(l["liens"]) for _, _, l in lignes(d))} liens · '
          f'{sum(map(len, d["avis"].values()))} avis sur {len(d["avis"])} objets')
    for cible, etat in etats(d).items():
        if etat.startswith("à réexaminer"):
            print(cible, etat)


if __name__ == "__main__":
    main()
