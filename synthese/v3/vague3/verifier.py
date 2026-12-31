"""Rejeu local sans fiches partisanes. --web ajoute les requêtes vers les sources publiques."""
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import re
import sys
from urllib.parse import urldefrag, urlsplit

ICI = Path(__file__).resolve().parent
V3 = ICI.parent
ROOT = V3.parents[1]
sys.path.insert(0, str(V3))
from lot06 import verifier as lot

THEMES = {"01": "01-energie-climat", "06": lot.THEME, "18": "18-europe-politique-etrangere"}
TAILLES = {"01": (6, 1), "06": (8, 2), "18": (4, 2)}
PAGES = ("README.md", "01.md", "18.md", "preuves01.md", "preuves18.md",
         "sources01.md", "sources06.md", "sources18.md", "controle.md")
LIEN = re.compile(r"\]\(([^)]+)\)")
ANCRE = re.compile(r'<a id="([^"]+)"></a>')


def selection():
    lot.perimetre()  # Empreinte et effectifs avant tout contenu
    groupes = lot.lire(lot.PARTITION)["assignments"]
    ouverts = {}
    for code, theme in THEMES.items():
        acteurs = {cle.split("::")[1]: groupe for cle, groupe in groupes.items()
                   if cle.startswith(theme + "::") and groupe in {"decouverte", "cas_temoins"}}
        assert Counter(acteurs.values()) == dict(zip(("decouverte", "cas_temoins"), TAILLES[code]))
        ouverts[code] = acteurs
    return ouverts


def controle_liens(pages):
    admis = set(pages) | {lot.PARTITION, ICI / "verifier.py", lot.ICI / "verifier.py"}
    admis.update(V3 / nom for nom in ("ARBITRAGES_V3-1a.md", "ARBITRAGES_V3-2d.md", "b1/README.md",
                 "PROMPT_V3-3-pilote-06-01-18.md", "PROMPT_V3-3.md",
                 "situations/01-energie-climat/citoyen.md", "situations/18-europe-politique-etrangere/citoyen.md"))
    admis.update(ROOT / "themes" / theme / "dossier.md" for theme in THEMES.values())
    nombre, urls = 0, set()
    for page, contenu in pages.items():
        ids = ANCRE.findall(contenu)
        assert len(set(ids)) == len(ids) and "\ufffd" not in contenu and not re.search(r"\w\?\w", contenu), page
        for lien in LIEN.findall(contenu):
            chemin, ancre = urldefrag(lien)
            if chemin.startswith("https://"):
                assert urlsplit(chemin).hostname and not re.search(r"\s", lien)
                urls.add(chemin)
                continue
            if page.parent == lot.ICI:  # liste fermée vérifiée par le rejeu du lot
                continue
            cible = (page.parent / chemin).resolve() if chemin else page
            assert cible in admis and cible.is_file(), (page, lien)
            if ancre:
                if re.fullmatch(r"L[1-9]\d*", ancre):
                    lignes = cible.read_text(encoding="utf-8").splitlines()
                    assert lignes[int(ancre[1:]) - 1].strip(), lien
                else:
                    assert cible in pages and ANCRE.findall(pages[cible]).count(ancre) == 1, lien
            nombre += 1
    return nombre, urls


def reception(url):
    import requests
    try:
        with requests.get(url, timeout=15, stream=True) as reponse:
            debut = next(reponse.iter_content(8192), b"").lower()
            if b"en cours de maintenance" in debut:
                return "maintenance"
            if reponse.status_code != 200 or not debut:
                return f"HTTP {reponse.status_code} ou vide"
            if ".pdf" in url.lower() and not debut.startswith(b"%pdf-"):
                return "PDF non reçu"
            if b"just a moment" in debut or b"javascript is required" in debut:
                return "interstitiel"
            return "document reçu"
    except requests.RequestException as erreur:
        return type(erreur).__name__


def verifier(web=False):
    ouverts = selection()
    lot.verifier()
    pages = {p: p.read_text(encoding="utf-8") for dossier, noms in ((ICI, PAGES), (lot.ICI, lot.PAGES))
             for p in (dossier / nom for nom in noms)}
    nombre, urls = controle_liens(pages)
    for code, acteurs in ouverts.items():
        registre = pages[ICI / f"sources{code}.md"]
        assert Counter(ANCRE.findall(registre)) == Counter(sorted(acteurs)), code
        assert "31 décembre 2026" in registre and "Vérification humaine en attente" in registre
        preuve = pages[lot.ICI / "preuves.md" if code == "06" else ICI / f"preuves{code}.md"]
        for acteur, groupe in acteurs.items():
            section = registre.split(f'<a id="{acteur}"></a>')[1].split('<a id=')[0]
            assert ("· témoin" in section) == (groupe == "cas_temoins"), (code, acteur)
            retour = "../lot06/preuves.md" if code == "06" else f"preuves{code}.md"
            assert f"[Retour au cas et à sa limite]({retour}#" in section
            assert "https://" in section and "«" in section, (code, acteur)
            assert f"sources{code}.md#{acteur})" in preuve, (code, acteur)
        assert len(set(re.findall(r"themes/" + THEMES[code] + r"/dossier.md#L(\d+)", preuve))) >= 4
        lectures = (lot.ICI / "README.md", lot.ICI / "noe.md") if code == "06" else (ICI / f"{code}.md",)
        for lecture in lectures:
            page = pages[lecture]
            assert "Attributions à vérifier humainement" in page and "#visions)" in page
            renvois = {lien.split("#")[1] for lien in LIEN.findall(page)
                       if lien.split("#")[0].endswith(f"sources{code}.md") and "#" in lien}
            assert renvois == set(acteurs), (lecture, renvois ^ set(acteurs))
            if code != "06":
                assert not re.search(r"1\s?200|75\s?%|225\s?€|525\s?€", page + preuve)
    assert "noe.md" in LIEN.findall(pages[lot.ICI / "README.md"])
    assert "README.md" in LIEN.findall(pages[lot.ICI / "noe.md"])
    europe = pages[ICI / "18.md"].split('id="conduites"')[1].split("###")[0]
    assert len(re.findall(r"^\| \*\*", europe, re.M)) == 3
    for choix in ("Appliquer la décision", "Négocier une exception", "Engager immédiatement"):
        assert europe.count(choix) == 1
    print(f"Vague · 23 couples ouverts, 3 registres, {nombre} liens locaux hors lot, "
          f"{len(urls)} URL distinctes hors fragments, 3 conduites.")
    if web:
        with ThreadPoolExecutor(max_workers=5) as pool:
            resultats = dict(zip(sorted(urls), pool.map(reception, sorted(urls))))
        for url, statut in resultats.items():
            if statut != "document reçu":
                print(statut, url)
        print(dict(Counter(resultats.values())))


if __name__ == "__main__":
    if not __debug__ or sys.argv[1:] not in ([], ["--web"]):
        raise ValueError("Assertions requises. Seule option possible, --web")
    verifier(bool(sys.argv[1:]))
