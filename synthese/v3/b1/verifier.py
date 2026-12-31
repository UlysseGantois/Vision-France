"""Prototype hors site. Sans option, vérifie aussi la fraîcheur des deux sorties."""
from collections import defaultdict
from hashlib import sha256
import json
from pathlib import Path
import re
import sys
from urllib.parse import urldefrag

from jsonschema import Draft202012Validator, FormatChecker

ICI = Path(__file__).resolve().parent
V3 = ICI.parent
sys.path.insert(0, str(V3))
from vague3.verifier import selection, lot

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


def exiger(condition, message):
    if not condition:
        raise ValueError(message)


def perimetre():
    exiger(__debug__, "Activer les assertions du filtre historique")
    ouverts = selection()
    ouverts["12"] = {k.split("::")[1]: v for k, v in lot.lire(lot.PARTITION)["assignments"].items()
                     if k.startswith(FISC + "::") and v in {"decouverte", "cas_temoins"}}
    exiger(len(ouverts["12"]) == 7, "Partition du 12")
    return ouverts


def charger(suffixe=""):
    ouverts = perimetre()  # Aucune fiche ni chemin fourni par les exemples n'est ouvert.
    schema = lot.lire(ICI / ("schema.json" + suffixe))
    Draft202012Validator.check_schema(schema)
    return ouverts, schema, lot.lire(ICI / ("exemples.json" + suffixe))


def sources(lecture):
    return [lecture["passage"], *lecture["appuis"]]


def lignes(d):
    for code, mesure in d["mesures"].items():
        for i, lecture in enumerate(mesure["lectures"], 1):
            yield f"{code}-{i}", mesure, lecture


def piece(d, p):
    return d["pieces"][d["passages"][p]["piece"]]


def empreinte(d, p):
    # La décision humaine porte sur le passage en contexte, y compris les autres
    # versions de la mesure. L'accès HTTP seul n'invalide pas une attribution.
    def preuve(k):
        return [{a: v for a, v in piece(d, k).items() if a != "acces"},
                {a: v for a, v in d["passages"][k].items() if a not in {"visa", "attribution"}}]

    mesures = {c: m for c, m in d["mesures"].items()
               if any(p in sources(l) for l in m["lectures"])}
    contexte = {k: preuve(k) for m in mesures.values() for l in m["lectures"] for k in sources(l)}
    paquet = [p, mesures, contexte, [d["cas"][m["cas"]] for m in mesures.values()]]
    return sha256(json.dumps(paquet, sort_keys=True, ensure_ascii=False).encode()).hexdigest()


def statut(d, p):
    passage = d["passages"][p]
    if "visa" in passage and passage["visa"]["empreinte"] != empreinte(d, p):
        return "à revalider"
    return passage["attribution"]


def valider(ouverts, schema, d):
    Draft202012Validator(schema, format_checker=FormatChecker()).validate(d)
    exiger(not re.search(r"\w\?\w|\ufffd", json.dumps(d, ensure_ascii=False)), "Encodage à vérifier")
    ref = lot.lire(V3 / "situations/reference.json")["themes"]
    questions = {}
    for t in ref:
        if t[:2] in ouverts:
            situations = lot.lire(V3 / "situations" / t / "releve.json")["situations"]
            questions[t] = {q["id"] for s in situations for q in s["questions"]}
    passages = d["passages"]
    exiger(set(d["cas"]) == set(PAGES), "Cas du pilote")
    for cas, (theme, _, page) in d["cas"].items():
        exiger(theme in questions and page == PAGES[cas], cas)
    exiger(set(d["pieces"]) == {p["piece"] for p in passages.values()}, "Pièce orpheline")
    exiger(set(passages) == {s for _, _, l in lignes(d) for s in sources(l)}, "Passage orphelin")
    exiger(len({(p["piece"], p["repere"]) for p in passages.values()}) == len(passages), "Doublon de passage")
    for k, p in passages.items():
        exiger(("visa" in p) == (p["attribution"] != "en attente"), "Visa humain requis")
        if p["attribution"] == "confirmée":
            exiger(piece(d, k)["lecture"] not in ("extrait indexé", "corps indexé"), "Contexte à compléter")
        if p["fond"] == "ambigu":
            exiger(any(len({l["effet"] for l in m["lectures"] if l["passage"] == k}) > 1
                       for m in d["mesures"].values()), "Ambiguïté écrasée")
    for code, m in d["mesures"].items():
        t = d["cas"][m["cas"]][0]
        exiger(code[:2] == t[:2], code)
        exiger(("incidence" in m) == (t == FISC), "Séparer règle, incidence et incertitude")
        natures = {piece(d, l["passage"])["nature"] for l in m["lectures"]}
        portee = {"question écrite": "individuelle", "amendement": "amendement rejeté"}
        attendu = "versions distinctes" if len(natures) > 1 else portee.get(min(natures), min(natures))
        exiger(m["portee"] == attendu, "Portée incompatible avec la pièce")
        for l in m["lectures"]:
            exiger(l["passage"] not in l["appuis"], "Auto-appui")
            for k in sources(l):
                exiger(piece(d, k)["acteur"] in ouverts[t[:2]], "Hors périmètre")
            exiger(set(l["liens"]) <= set(ref[t]) & TITRES.keys(), "Vision étrangère au cas")
            exiger(set(l["questions"]) <= questions[t], "Question étrangère au thème")
            exiger(len(set(map(tuple, l["liens"].values()))) == len(l["liens"]), "Motif unique recopié")
            if m["portee"] == "individuelle":
                exiger(not l["liens"], "Questions individuelles du lot hors engagements")
    # Témoins propres à cette livraison, distincts des cardinalités du format.
    exiger({m["cas"] for m in d["mesures"].values()} == PAGES.keys(), "Décision manquante")
    exiger({l["passage"] for l in d["mesures"]["18-03"]["lectures"]} == {"recours", "sortie"},
           "Version effacée")
    exiger(passages["vie"]["fond"] == "ambigu" and passages["prix"]["fond"] == "effet incertain",
           "Sens de la règle et incertitude empirique")
    exiger(any(len(l["liens"]) > 1 for _, _, l in lignes(d)), "Perte des liens multiples")


def ancre(nom):
    return f'<a id="{nom}"></a>'


def adresse(d, k):
    url = piece(d, k)["url"]
    page = d["passages"][k].get("page")
    return f"{urldefrag(url)[0]}#page={page}" if page else url


def citation(d, k):
    s, p = piece(d, k), d["passages"][k]
    return (f'[{s["auteur"]}]({adresse(d,k)}) · {s["nature"]} · {s["date"]} · {p["repere"]}'
            f'\n\n« {p["extrait"]} »\n\nAccès technique — {s["acces"]} · '
            f'Lecture — {s["lecture"]} · Attribution humaine — **{statut(d, k)}** · '
            f'Incertitude de fond — {p["fond"]}')


def rendre(d):
    index, file = defaultdict(list), defaultdict(list)
    entete = (f'Consultation du {d["consultation"]}. Exemples choisis. Les rapprochements proposés '
              'par Visions France n’engagent aucun acteur. Aucun financement transféré.')
    guide = ["# D’une conviction aux visions, et retour", entete,
             "[Entrer par une vision](#visions) · [File humaine](relecture.md) · [Bilan](README.md)"]
    for cas, (theme, question, page) in d["cas"].items():
        guide.append(f"[{question}](#{cas})")
    for cas, (theme, question, page) in d["cas"].items():
        guide += [ancre(cas), f"## {question}", f"[Lire le cas]({page}) · [Comparer les visions](#visions)"]
        for cle, m, l in lignes(d):
            if m["cas"] != cas:
                continue
            code = cle.rsplit("-", 1)[0]
            guide += [ancre(cle), f'### {code} · {m["mesure"]} ({m["portee"]})']
            for k in sources(l):
                file[k].append((cle, m, l))
                prefixe = "Passage" if k == l["passage"] else "À confronter"
                guide.append(f'[{prefixe}](relecture.md#{k}) · {citation(d, k)}')
            guide.append(f'**Lecture proposée.** {l["sens"]}\n\n**Objection.** {l["objection"]}'
                         f'\n\n**Conséquence.** {l["effet"]} Coût propre {m["cout"]}.')
            if "incidence" in m:
                for titre, champ in [("Règle", "regle"), ("Incidence", "mecanisme"), ("Incertitude", "incertitude")]:
                    guide.append(f'**{titre}** — {m["incidence"][champ]}')
            for v, (raison, limite) in l["liens"].items():
                titre, numero = TITRES[v]
                guide.append(f'[{titre}](#{v}) · {raison} **Limite.** {limite}')
                index[v].append((cle, m, l, theme))
            if not l["liens"]:
                guide.append(f'**Rapprochement suspendu.** {l["refus"]}')
            if l["questions"]:
                contexte = ("Analogie avec la caisse frontalière, limitée à l’instruction après refus"
                            if cas == "usine" else "Questions ouvertes")
                guide.append(contexte + " · " + " · ".join(
                    f'[{q}](../situations/cartographie.md#{q.replace(".", "-")})' for q in l["questions"]))
            guide.append(f"[Revenir à la question](#{cas})")
    guide += [ancre("visions"), "## Partir des visions possibles",
              "Seuls les liens instruits ici apparaissent. Les abstentions restent accessibles par chaque cas."]
    for v, entrees in sorted(index.items()):
        titre, numero = TITRES[v]
        theme = entrees[0][3]
        guide += [ancre(v), f"### [{titre}](../../../themes/{theme}/dossier.md#L{numero})"]
        for cle, m, l, _ in entrees:
            raison, limite = l["liens"][v]
            auteurs = " · ".join(f'[{piece(d,k)["auteur"]} / {k}]({adresse(d,k)}) '
                                f'({piece(d,k)["date"]}, {piece(d,k)["lecture"]}, {statut(d,k)})'
                                for k in sources(l))
            guide.append(f'[{m["mesure"]}](#{cle}) · {m["portee"]} · {auteurs}\n\n{raison} **Limite.** {limite} '
                         f'**Objection.** {l["objection"]} [Revoir ma question](#{m["cas"]})')
    nb = sum(map(len, index.values()))
    total = sum(map(len, file.values()))
    bilan = (f'{len(d["pieces"])} pièces · {len(file)} passages · {len(d["mesures"])} mesures · '
             f'{sum(1 for _ in lignes(d))} lectures · {nb} liens vers une vision · {total} usages de passage')
    queue = ["# Relecture humaine par passage", entete, bilan,
             f'{len(file)} décisions d’attribution et {total} décisions sur les usages, soit '
             f'{len(file)+total} décisions prévues. Chaque usage inclut ses objections et ses liens. '
             'Motiver séparément toute dissociation. Les sondages font partie de la décision sur le passage. '
             'Aucune durée estimée. Un accord ne valide aucune autre ligne. Quand deux passages sont liés, '
             'lire les deux avant de conclure et suspendre la conclusion commune si l’un des deux manque.',
             "Consigner pour chaque décision son identifiant, la version, le nom du relecteur, la date, "
             "le motif et la suite (conserver, corriger ou suspendre). Noter les temps observés et les reprises. "
             "Une correction de fond oblige à revoir les usages touchés. [Méthode](README.md)"]
    for priorite, titre in [("bascule", "Ce qui pourrait inverser la réponse"), ("sondage", "Sondages complémentaires")]:
        queue.append(f"## {titre}")
        for k, usages in file.items():
            p = d["passages"][k]
            if p["priorite"] != priorite:
                continue
            queue += [ancre(k), f'### {k} · {p["question"]}', citation(d, k),
                      f'**A-{k}** · Vérifier l’attribution et la portée. **Omission à chercher.** {p["sondage"]}',
                      f'Empreinte de la version examinée · `{empreinte(d,k)}`']
            if "visa" in p:
                visa = p["visa"]
                queue.append(f'Dernier avis ({visa["date"]}, {visa["par"]}) · {visa["motif"]}')
            for cle, m, l in usages:
                role = "principal" if k == l["passage"] else "contexte"
                autres = " · ".join(f'[{s}](#{s})' for s in sources(l) if s != k)
                queue.append(f'**U-{k}-{cle}** · [{m["mesure"]}](lectures.md#{cle}) · {role} · '
                             f'{m["portee"]}\n\n{l["sens"]} **Objection.** {l["objection"]} '
                             f'**Effet.** {l["effet"]}\n\nDécider si cet usage et ses limites tiennent. '
                             'Décision éditoriale en attente.')
                if autres:
                    queue.append(f'Lire ensemble avec {autres}.')
    return {"lectures.md": "\n\n".join(guide) + "\n", "relecture.md": "\n\n".join(queue) + "\n"}


def verifier_liens(sorties):
    permis = {ICI / nom for nom in ("README.md", "12.md", "incidence.md", "couverture.md")}
    permis.update((ICI / n).resolve() for n in PAGES.values())
    for texte in sorties.values():
        for lien in re.findall(r"\]\(([^)]+)\)", texte):
            cible, ident = urldefrag(lien)
            if cible.startswith("https://"):
                continue
            if not cible or cible in sorties:
                exiger(not ident or sorties.get(cible, texte).count(ancre(ident)) == 1, lien)
            else:
                chemin = (ICI / cible).resolve()
                if cible == "../situations/cartographie.md":
                    exiger(chemin.read_text("utf8").count(ancre(ident)) == 1, lien)
                elif re.fullmatch(r"\.\./\.\./\.\./themes/(01|06|12|18)-[a-z-]+/dossier.md", cible):
                    exiger(re.fullmatch(r"L\d+", ident) and
                           chemin.read_text("utf8").splitlines()[int(ident[1:])-1].strip(), lien)
                else:
                    exiger(chemin in permis and chemin.is_file(), lien)


def main():
    exiger(sys.argv[1:] in ([], ["--generer"]), "Option possible --generer")
    args = charger()
    valider(*args)
    sorties = rendre(args[-1])
    verifier_liens(sorties)
    for nom, texte in sorties.items():
        path = ICI / nom
        if sys.argv[1:]:
            tmp = path.with_suffix(".md.tmp")
            tmp.write_text(texte, encoding="utf8")
            exiger(tmp.read_text("utf8") == texte, nom)
            tmp.replace(path)
        exiger(path.read_text("utf8") == texte, f"{nom} périmé")
    print(sorties["relecture.md"].splitlines()[4])


if __name__ == "__main__":
    main()
