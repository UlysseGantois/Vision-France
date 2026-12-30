"""Contrôles du prototype, sans écrire ni contacter de site distant."""
from collections import Counter
from html import unescape
import json
import re
from urllib.parse import unquote, urlsplit

from commun import THEMES, PIECES, V3, e
from lecture import AIDE, SOURCE
from repere import complement
from serveur import catalogue, rendu
from situations import libelle


def normaliser(s):
    return " ".join(unescape(re.sub("<[^>]+>", " ", s)).split())


def parite():
    source = SOURCE.read_text(encoding="utf-8")
    a, b = re.split(r"^## .+$", source, flags=re.M)[1:3]
    ab, ba = catalogue("carte-droit"), catalogue("droit-carte")
    assert set(ab) == set(ba) == {"/", "/suite"}
    assert ab["/"] == ba["/suite"] and ab["/suite"] == ba["/"]
    assert ab["/"].replace("<span>5 ·</span>", "<span>Droit transversal ·</span>") == ab["/suite"]
    consigne = re.search("« (.*?) »", source)[1]
    situations = re.findall(r"^\d\. (.+)$", source, re.M)
    for s, page in zip((a, b), ab.values()):
        assert consigne in page
        assert page.count('class="duo"') == page.count('class="echelle"') == 0
        enonces = re.findall(r'<details><summary>(.*?)</details>', page)[:3]
        for original, affiche in zip(situations, enonces, strict=True):
            assert original.replace("**", "").startswith(re.sub("Dans les deux premières situations, [^.]+. ", "", normaliser(affiche)))
        attendu = " ".join(s.replace(">", "").replace("**", "").replace("###", "").split())
        contenu = normaliser(page.split('<p class="context">')[1].split("<aside>")[0])
        contenu = contenu.replace(" [Estimation ordre de grandeur] pour toutes les sommes proposées.", "")
        assert contenu == attendu
        assert re.findall(r"\d[\d ,]*", contenu) == re.findall(r"\d[\d ,]*", attendu)
        assert page.count("<section>") == 5 and page.count("<details>") == 4 and AIDE in page
        assert all(t not in page for t in ("<script", "checked", " open", "href=", "809,86", "Une seule des cinq", "animateur"))
    for route in ["/projet", "/themes", "/animation.md", "/grille.md", "/../consolidation2b2/annexe.md", *PIECES]:
        assert rendu(ab, route)[0] == 404
    print("Deux ordres, lecture source, consigne commune, aide, nombres, ordre et isolement conformes.")


def verifier_projet(corps):
    # Centimes, arrondi individuel. La comparaison pédagogique ne fixe pas le budget.
    assert [complement(r) for r in (0, 90_000, 104_359, 120_000, 200_000)] == [
        90_000, 22_500, 11_731, 0, 0
    ]
    assert complement(290_000, 2) == 0
    assert complement(200_000, 2) == 2 * complement(100_000) == 30_000
    assert set(re.findall(r'href="#([^"]+)"', corps)) <= set(re.findall(r' id="([^"]+)"', corps))
    texte = normaliser(corps)
    for valeur in ("1 043,59 € + 117,31 € = 1 160,90 €", "Coût total 525 € 300 €",
                   "Après impôt 1 125 € 1 883 €", "Camille 1 504 €", "379 € de plus",
                   "17 %", "22 %"):
        assert valeur in texte, valeur
    assert corps.count("<svg") == 2 and "Droit transversal" not in corps


def verifier():
    pages = catalogue()
    parite()
    assert len(pages) == 244
    for prefixe, nombre in (("cas", 36), ("question", 98), ("theme", 18), ("vision", 72),
                            ("principe", 10), ("scenario", 4)):
        assert sum(k.startswith("/" + prefixe + "/") for k in pages) == nombre
    statuts = Counter()
    for theme in THEMES.values():
        path = V3 / "situations" / theme["theme_id"] / "releve.json"
        for cas in json.loads(path.read_text(encoding="utf-8"))["situations"]:
            recit = pages["/cas/" + cas["id"].replace(".", "-")][1]
            assert "Comment éviter de revivre ce dilemme" in recit
            for question in cas["questions"]:
                route = "/question/" + question["id"].replace(".", "-")
                assert route in recit
                html = pages[route][1]
                for rep in question["reponses"]:
                    assert all(e(libelle(question["id"], rep[k])) in html for k in ("option", "beneficiaire", "sacrifice"))
                for cle, item in question["liens_visions"].items():
                    assert "/vision/" + cle in html and e(item["motif"]) in html
                    assert e(item["statut"]) in html and "#L" + str(item["ligne"]) + '"' in html
                    statuts[item["statut"]] += 1
    assert sum(statuts.values()) == 392
    assert pages["/question/06-pension-ressources"][1].count(">Choix ouvert<") == 4
    assert pages["/question/06-nuit-rotation"][1].count(">Choix ouvert<") == 4
    assert pages["/question/11-salome-achat"][1].count(">Prévu explicitement<") == 4
    verifier_projet(pages["/projet"][1])
    assert all(not re.search(r"\b(Anna|Joël)\b", titre + corps) for titre, corps in pages.values())
    for sc in json.loads((V3.parent / "scenarios-globaux.json").read_text(encoding="utf-8"))["programmes"]:
        route = "/scenario/" + sc["simulation"]["code"]
        assert len(sc["choix"]) == 18
        for choix in sc["choix"]:
            vue = "/vision/" + choix["variante_id"]
            assert vue in pages[route][1] and route + "#choix-" + choix["theme_id"][:2] in pages[vue][1]
    print(dict(statuts), "· 72 choix réciproques.")
    vus, attentes, ids = set(), {"/"}, {}
    renvois = []
    while attentes:
        route = attentes.pop()
        if route in vus:
            continue
        vus.add(route)
        code, html = rendu(pages, route)
        assert code == 200 and html.count("<h1>") == 1, route
        cibles = re.findall(r' id="([^"]+)"', html)
        assert len(cibles) == len(set(cibles)), route
        ids[route] = set(cibles)
        for ref in re.findall(r'href="(/[^"]*)"', html):
            url = urlsplit(unescape(ref))
            dest = unquote(url.path)
            attentes.add(dest)
            if url.fragment:
                renvois.append((route, dest, url.fragment))
    assert set(pages) <= vus, set(pages) - vus
    erreurs = [(src, cible, ancre) for src, cible, ancre in renvois if ancre not in ids[cible]]
    assert not erreurs, (len(erreurs), erreurs[:12])
    assert rendu(pages, "/preuve/../../AGENTS.md")[0] == 404
    print(len(pages), "pages accessibles,", len(vus) - len(pages), "pièces,", len(renvois), "liens internes avec ancre vérifiés.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Réactiver les assertions Python.")
    verifier()
