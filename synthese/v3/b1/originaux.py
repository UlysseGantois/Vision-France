"""Lecture locale facultative. Aucune source distante dans les tests ou le rendu versionné."""
from html import unescape
from io import BytesIO
from pathlib import Path
import re
import tempfile
from urllib.parse import urldefrag

if __package__:
    from . import verifier as b
else:
    import verifier as b

# Bornes de sélection, jamais de texte reconstitué. Deux plages distinctes à Yerres.
PLAGES = {
    "vie": [("Et concernant nos retraités", "Et c'est le minimum vital.")],
    "age": [("Fabien Roussel demande l'abrogation", "exonérations de cotisations..")],
    "universel": [("– conserver un", "dispositif individuel de son choix.")],
    "front": [("Nous proposons que l’on puisse déroger", "régressions sociales.")],
    "retrait": [("Nous proposons un moratoire sur les directives", "possibles les aides d’État.")],
    "recours": [("La directive européenne dite", "l’incarcération du clandestin."),
                ("À ceux qui me reprocheront", "Europe gaullienne des nations souveraines.")],
    "sortie": [("Rassembler les pays européens volontaires", "entre les peuples européens.")],
    "arbitrer": [("La négociation d’un Traité", "la hiérarchie des normes.")],
    "vallee": [("Nous veillerons cependant", "un mécanisme de marché encadré.")],
    "edf": [("Les barrages hydroélectriques seront", "dans le giron d’EDF.")],
}
PAGES_PDF = {"front": 9, "retrait": 20, "sortie": 3, "edf": 5, "vallee": 17}


def extraire(k, contenu):
    if k in PAGES_PDF:
        from pypdf import PdfReader
        brut = PdfReader(BytesIO(contenu)).pages[PAGES_PDF[k] - 1].extract_text()
        brut = re.sub(r"(?<=\w)- *\r?\n(?=[a-z])", "", brut)
    else:
        page = re.sub(r"<script\b.*?</script>", "", contenu.decode("utf8"), flags=re.I | re.S)
        brut = unescape(re.sub(r"<[^>]+>", " ", page))
    texte = " ".join(brut.split())
    paragraphes = []
    for debut, fin in PLAGES[k]:
        occurrences = set()
        for match in re.finditer(re.escape(debut), texte):
            i = match.start()
            j = texte.index(fin, i) + len(fin)
            b.exiger(j - i < 1400, f"{k} · champ modifié")
            occurrences.add(texte[i:j])
        b.exiger(len(occurrences) == 1, f"{k} · borne absente ou ambiguë")
        paragraphes.append(occurrences.pop())
    return paragraphes


def lire_sources(d):
    import requests
    from pypdf.errors import PyPdfError

    urls = {k: urldefrag(b.adresse(d, k))[0] for k in PLAGES}
    b.exiger(b.h(urls) == "d900afa959921c4132dba9cf077bf2f32ed080c9ed1e0a4eec165b304833e505", "Adresses différentes de la sélection contrôlée")
    recus = {}
    for url in dict.fromkeys(urls.values()):
        try:
            reponse = requests.get(url, timeout=15, allow_redirects=False)
            if reponse.status_code == 200:
                recus[url] = reponse.content
        except requests.RequestException:
            pass
    extraits = {}
    for k, url in urls.items():
        if url not in recus:
            print(f"A-{k} · original non reçu")
            continue
        try:
            extraits[k] = extraire(k, recus[url])
        except (ValueError, KeyError, IndexError, PyPdfError) as erreur:
            print(f"A-{k} · vérifier la version ({erreur})")
    return extraits


def preparer(d, extraits):
    """Les textes intégraux restent sur leurs sites. Ne montrer qu'une sélection conforme."""
    cartes = b.cartes(d, b.etats(d))
    for k in PLAGES:
        source = b.citation(d, k)
        entete = source.split("\n\n>")[0]
        if k not in extraits:
            remplacement = "**Original non reçu pour cette lecture.**\n\n" + source
        else:
            p = d["passages"][k]
            b.exiger(b.h(extraits[k]) == p["original"], f"A-{k} · version différente, revoir la preuve")
            b.exiger(any(p["recherche"] in x for x in extraits[k]), f"A-{k} · mot absent")
            texte = "\n\n> […]\n\n".join("> " + x for x in extraits[k])
            remplacement = entete + "\n\n**Paragraphe original · mise en page normalisée**\n\n" + texte
        cartes = cartes.replace(source, remplacement)
    return cartes.replace("Les résumés donnent le voisinage du texte.",
                          "Quand l’original est disponible, le paragraphe remplace le résumé.")


def main():
    args = b.charger()
    b.valider(*args)
    d = args[-1]
    b.verifier_visions(d)
    extraits = lire_sources(d)
    cartes = preparer(d, extraits)
    # La copie de travail n'est ni versionnée ni incorporée au site.
    cartes = re.sub(r"\]\(((?:\.\./)?[a-zA-Z0-9/.-]+\.md)(#[a-z0-9-]+)?\)",
                    lambda m: "](" + (b.ICI / m[1]).resolve().as_uri() + (m[2] or "") + ")", cartes)
    chemin = Path(tempfile.mkdtemp(prefix="vf-b1-")) / "relecture.md"
    tmp = chemin.with_suffix(".md.tmp")
    tmp.write_text(cartes, encoding="utf8")
    b.exiger(tmp.read_text("utf8") == cartes, "Écriture incomplète")
    tmp.replace(chemin)
    print(f"{len(extraits)}/{len(PLAGES)} passages reçus et conformes · {chemin}")


if __name__ == "__main__":
    main()
