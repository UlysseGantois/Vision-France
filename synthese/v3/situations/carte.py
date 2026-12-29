"""Cartographie locale : uv run --no-sync python synthese/v3/situations/carte.py [--partiel] [--verifier]."""
import argparse
from dataclasses import dataclass
from html import escape
from pathlib import Path
import re
import sys
import tempfile

sys.dont_write_bytecode = True
import livraison
from campagne import D, read
from lectures import exiger


@dataclass
class Theme:
    ident: str
    titre: str
    visions: dict
    releve: dict
    lignes: list[str]

    @property
    def dossier(self):
        return f'../../../themes/{self.ident}/dossier.md'


def donnees(partiel):
    reference = read(D/'reference.json')['themes']
    titres = {t['id']: t['titre'] for t in read('themes/taxonomy.json')['themes']}
    exiger(reference.keys() == titres.keys(), 'Taxonomie et référence différentes')
    releves = {}
    for ident in sorted(reference):
        fichier = D/ident/'releve.json'
        if not fichier.is_file():
            exiger(partiel, f'{ident} relevé absent')
            continue
        doc = read(fichier)
        if partiel and 'synthese' not in doc:
            continue
        releves[ident] = doc
    exiger(releves, 'Aucun relevé achevé')
    bilan = livraison.controle([i[:2] for i in releves], intermediaire=partiel)
    exiger(not bilan['erreurs'], ' | '.join(bilan['erreurs']))
    themes = []
    for ident, doc in releves.items():
        chemin = Path('themes')/ident
        noms = {v['id']: v['nom'] for v in read(chemin/'manifest.json')['variantes']}
        lignes = (chemin/'dossier.md').read_text(encoding='utf8').splitlines()
        visions = {}
        for cle in reference[ident]:
            numero, = (i for i, ligne in enumerate(lignes, 1)
                       if ligne.startswith('#') and f'`{cle}`' in ligne)
            visions[cle] = (noms[cle], numero)
        themes.append(Theme(ident, titres[ident], visions, doc, lignes))
    return themes, len(reference)


def ancre(ident):
    return ident.replace('.', '-')


def vision(t, cle):
    return f'vision-{t.ident}-{cle}'


def md(texte):
    return re.sub(r'([\\*\[\]_`<>])', r'\\\1', texte.replace('\n', ' '))


def markdown(themes, portee):
    liens = read(D/'renvois.json') if (D/'renvois.json').exists() else []
    lignes = ['# Les visions en situation', '', portee, '',
              '[Explorer la carte interactive](cartographie.html) · [Index des visions](#visions)', '',
              '<a id="themes-et-situations"></a>', '', '## Thèmes et situations', '']
    for t in themes:
        lignes.append(f'- [{t.ident[:2]} · {md(t.titre)}](#{t.ident}) · [Preuves]({t.ident}/preuves.md)')
        for s in t.releve['situations']:
            questions = ' · '.join(f"[{md(q['question'])}](#{ancre(q['id'])})" for q in s['questions'])
            lignes.append(f"  - [{s['id']}](#{ancre(s['id'])}) · {questions}")
    lignes.extend(['', '<a id="visions"></a>', '', '## Index des visions', ''])
    for t in themes:
        lignes.extend([f'### {md(t.titre)}', ''])
        for cle, (nom, section) in t.visions.items():
            lignes.extend([f'<a id="{vision(t, cle)}"></a>', '',
                           f'**[{md(nom)}]({t.dossier}#L{section})** · `{cle}` · [Preuves]({t.ident}/preuves.md)', ''])
            for cas in t.releve['situations']:
                for q in cas['questions']:
                    lien = q['liens_visions'][cle]
                    lignes.append(f"- [{md(q['question'])}](#{ancre(q['id'])}) · "
                                  f"[{lien['statut']}]({t.dossier}#L{lien['ligne']})")
            lignes.append('')
    for t in themes:
        lignes.extend([f'<a id="{t.ident}"></a>', '', f'## {t.ident[:2]} · {md(t.titre)}', '',
                       f'[Récit]({t.ident}/citoyen.md) · [Preuves]({t.ident}/preuves.md) · '
                       f'[Arbitrage]({t.ident}/arbitrage.md) · [Relevé]({t.ident}/releve.json)', ''])
        synthese = t.releve['synthese']
        lignes.extend([' '.join(md(synthese[k]) for k in ('constat', 'couverture', 'perte', 'objection', 'suite')), ''])
        for s in t.releve['situations']:
            lignes.extend([f"<a id=\"{ancre(s['id'])}\"></a>", '', f"### {s['id']}", '',
                           md(s['situation']), '', f"**Ce que ce cas révèle** · {md(s['perte'])}", ''])
            for q in s['questions']:
                lignes.extend([f"<a id=\"{ancre(q['id'])}\"></a>", '', f"#### {md(q['question'])}", '',
                               f"{q['id']} · {md(q['nature'])} · Qui décide ? {md(q['decideur'])}", ''])
                for reponse in q['reponses']:
                    lignes.append(f"- **{md(reponse['option'])}** · Bénéficiaire — {md(reponse['beneficiaire'])}. "
                                  f"Sacrifice — {md(reponse['sacrifice'])}.")
                lignes.extend(['', '**Lecture des visions**', ''])
                for cle, (nom, _) in t.visions.items():
                    lien = q['liens_visions'][cle]
                    lignes.append(f"- [{md(nom)}](#{vision(t, cle)}) · **{lien['statut']}**. "
                                  f"{md(lien['motif'])} [Ligne {lien['ligne']}]({t.dossier}#L{lien['ligne']})")
                for m in q['liens_mesures']:
                    lignes.extend(['', f"**Lecture éditoriale à vérifier avant publication** · {md(m['portee'])}. "
                                      f"[{md(m['auteur'])}, {m['millesime']}]({m['url']}) · {md(m['repere'])}. "
                                      f"{md(m['public'])} {md(m['condition'])} {md(m['decision'])} {md(m['limite'])}"])
                for titre, depart, suite, _ in liens:
                    if q['id'] in [depart, *suite]:
                        lignes.extend(['', f'Autres thèmes · [{md(titre)}](transversales.md#renvoi-{ancre(depart)})'])
                lignes.extend(['', ' · '.join(f'[{source}]({t.ident}/{source})' for source in q['sources']), '',
                               '[Retour aux thèmes](#themes-et-situations) · [Index des visions](#visions)', ''])
    return '\n'.join(lignes).rstrip() + '\n'


STYLE = """
*{box-sizing:border-box}
:root{color-scheme:light;--papier:#f8f6f0;--encre:#102f3c;--vert:#145c58;--filet:#c4cfc8;--pale:#e7efea}
body{margin:0;background:var(--papier);color:var(--encre);font:1.04rem/1.58 system-ui,sans-serif;overflow-wrap:anywhere}
a{color:var(--vert);text-decoration-thickness:1px;text-underline-offset:.2em}
a:hover{text-decoration-thickness:2px}
:focus-visible{outline:3px solid #ad4516;outline-offset:3px}
h1,h2,h3,h4,p{margin:0 0 .85rem}
h1,h2,h3,h4{line-height:1.16;text-wrap:balance}
h1,h2,h3{font-family:Georgia,serif;font-weight:normal}
h1{font-size:clamp(2.4rem,5vw,4.7rem);letter-spacing:-.04em}
h2{font-size:clamp(1.9rem,3.8vw,3rem)}
h3{font-size:clamp(1.45rem,2.5vw,2rem)}
h4{font-size:1.12rem}
header{background:var(--encre);color:white}
header nav,main,footer{max-width:76rem;margin:auto;padding:1rem clamp(1rem,4vw,3rem)}
header nav,.outils{display:flex;flex-wrap:wrap;gap:.5rem 1.4rem;align-items:center}
header a{color:white;display:inline-block;padding:.35rem 0}
header strong{margin-right:auto;letter-spacing:.08em;font-size:.86rem}
main{padding-top:2rem;padding-bottom:3rem}
.intro{max-width:65ch;font:1.23rem/1.55 Georgia,serif}
.meta,small{font-size:.92rem;color:#425864}
.tag{display:inline-block;font-size:.85rem;font-weight:650;color:var(--vert);background:var(--pale);padding:.18rem .62rem}
.grille{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:1.15rem}
.choix a{display:block;text-decoration:none;padding:1.3rem;background:var(--vert);color:white;font-size:1.18rem}
.choix a:hover{background:#153e46}
.choix strong{display:block;font:1.7rem Georgia,serif}
.themes{display:flex;gap:.45rem;flex-wrap:wrap;margin:1.6rem 0 2.4rem}
.themes a{background:#fff;border:1px solid var(--filet);padding:.5rem .85rem;text-decoration:none}
.themes a:hover{background:var(--pale)}
.groupe,article{border-top:1px solid var(--filet);padding-top:1.75rem;margin-top:1.75rem}
.groupe:target,article:target{border-top:3px solid var(--vert)}
.bloc{background:white;border:1px solid var(--filet);padding:1.25rem}
.bloc p:last-child{margin-bottom:0}
.vision{display:flex;flex-direction:column;justify-content:space-between}
.vision a{font:1.38rem/1.3 Georgia,serif}
li+li{margin-top:.55rem}
ul{padding-left:1.2rem}
summary{cursor:pointer;color:var(--vert);text-decoration:underline;text-underline-offset:.2em;padding:.6rem 0}
blockquote{border-left:3px solid var(--filet);padding-left:1rem;margin:1rem 0}
[hidden]{display:none}
footer{border-top:1px solid var(--filet)}
@media(max-width:44rem){.grille{grid-template-columns:1fr}header strong{width:100%}.bloc{padding:1rem}main{padding-top:1.35rem}}
@media print{header,footer,.themes,.choix{display:none}.grille{display:block}.bloc{break-inside:avoid}body{background:white}}
"""

NAVIGATION = """
const vues = [...document.querySelectorAll('main > section')];
function afficher() {
  const cible = document.getElementById(decodeURIComponent(location.hash.slice(1))) || vues[0];
  const page = cible.closest('main > section') || vues[0];
  for (const section of vues) section.hidden = section !== page;
  document.title = page.querySelector('h2').textContent + ' · Visions France';
  const destination = page.contains(cible) ? cible : page;
  destination.focus({preventScroll: true});
  if (destination === page) window.scrollTo(0, 0);
  else destination.scrollIntoView();
}
window.addEventListener('hashchange', afficher);
afficher();
"""

def source(t, numero):
    return (f'<details><summary>Lire la ligne {numero} du dossier</summary>'
            f'<blockquote>{escape(t.lignes[numero-1])}</blockquote>'
            f'<a href="{t.dossier}#L{numero}">Ouvrir le dossier à la ligne {numero}</a></details>')


def index(themes, portee):
    nav = ''.join(f'<a href="#{t.ident}">{t.ident[:2]} · {escape(t.titre)}</a>' for t in themes)
    yield f'''<section id="index" tabindex="-1">
    <h2>Quel choix voulez-vous examiner ?</h2><p>{portee}</p>
    <div class="grille choix">
      <a href="#situations"><strong>Par situation</strong>Comparer les réponses et leurs sacrifices</a>
      <a href="#visions"><strong>Par vision</strong>Voir ce que chaque texte permet de décider</a>
    </div>
    <nav class="themes" aria-label="Thèmes">{nav}</nav>'''
    for t in themes:
        yield f'''<article id="{t.ident}" tabindex="-1"><h3>{t.ident[:2]} · {escape(t.titre)}</h3>
        <p>{escape(t.releve['synthese']['constat'])}</p>
        <details><summary>Portée et objections</summary>
        <p>{escape(t.releve['synthese']['couverture'])} {escape(t.releve['synthese']['perte'])}</p>
        <p><strong>Objection</strong> · {escape(t.releve['synthese']['objection'])}</p>
        <p><strong>Suite</strong> · {escape(t.releve['synthese']['suite'])}</p></details>
        <p><a href="#situations-{t.ident}">Situations</a> · <a href="#visions-{t.ident}">Visions</a>
        · <a href="{t.ident}/preuves.md">Preuves</a></p></article>'''
    yield '</section>'
    for mode, titre in (('situations', 'Choisir une situation'), ('visions', 'Choisir une vision')):
        yield f'<section id="{mode}" tabindex="-1"><h2>{titre}</h2>'
        yield f'<nav class="themes" aria-label="Thèmes par {mode}">{nav.replace("#", "#"+mode+"-")}</nav>'
        for t in themes:
            yield f'<article id="{mode}-{t.ident}" tabindex="-1"><h3>{t.ident[:2]} · {escape(t.titre)}</h3>'
            yield '<div class="grille">'
            if mode == 'situations':
                for s in t.releve['situations']:
                    yield f'''<div class="bloc"><h4><a href="#{ancre(s['id'])}">{escape(s['questions'][0]['question'])}</a></h4>
                    <p>{escape(s['situation'])}</p></div>'''
            else:
                for cle, (nom, _) in t.visions.items():
                    yield f'''<div class="bloc vision"><a href="#{vision(t,cle)}">{escape(nom)}</a>
                    <small>{cle}</small></div>'''
            yield '</div></article>'
        yield '</section>'


def pages(t):
    liens = read(D/'renvois.json') if (D/'renvois.json').exists() else []
    retour = (f'<nav class="outils" aria-label="Dans le thème"><a href="#situations-{t.ident}">Situations du thème</a>'
              f'<a href="#visions-{t.ident}">Visions du thème</a><a href="{t.ident}/preuves.md">Preuves</a>'
              f'<a href="{t.ident}/arbitrage.md">Arbitrage</a></nav>')
    for s in t.releve['situations']:
        yield f'''<section id="{ancre(s['id'])}" tabindex="-1">
        <p class="meta">{escape(t.titre)} · {s['id']}</p><h2>La situation</h2>
        <p class="intro">{escape(s['situation'])}</p><p>{escape(s['perte'])}</p>{retour}'''
        for q in s['questions']:
            yield f'''<article id="{ancre(q['id'])}" tabindex="-1">
            <p class="meta">{q['id']} · {escape(q['nature'])}</p><h3>{escape(q['question'])}</h3>
            <p><strong>Qui décide ?</strong> {escape(q['decideur'])}</p><div class="grille">'''
            for rep in q['reponses']:
                yield f'''<div class="bloc"><h4>{escape(rep['option'])}</h4>
                <p><strong>Qui en bénéficie ?</strong> {escape(rep['beneficiaire'])}</p>
                <p><strong>Quel sacrifice ?</strong> {escape(rep['sacrifice'])}</p></div>'''
            yield '</div><h4 class="groupe">Ce que disent les visions</h4><div class="grille">'
            for cle, (nom, _) in t.visions.items():
                lien = q['liens_visions'][cle]
                yield f'''<div class="bloc"><h4><a href="#{vision(t,cle)}">{escape(nom)}</a></h4>
                <p><span class="tag">{lien['statut']}</span></p><p>{escape(lien['motif'])}</p>
                {source(t, lien['ligne'])}</div>'''
            yield '</div>'
            for m in q['liens_mesures']:
                yield f'''<aside class="bloc"><h4>Lecture éditoriale à vérifier avant publication</h4>
                <p><a href="{escape(m['url'])}">{escape(m['auteur'])}, {m['millesime']}</a> · {escape(m['repere'])}</p>
                <p>{escape(m['public'])} · {escape(m['condition'])}</p>
                <p><strong>{escape(m['portee'])}</strong> · {escape(m['decision'])} {escape(m['limite'])}</p></aside>'''
            for titre, depart, suite, _ in liens:
                if q['id'] in [depart, *suite]:
                    yield f'<p>Autres thèmes · <a href="#renvoi-{ancre(depart)}">{escape(titre)}</a></p>'
            yield '<p class="outils">' + ''.join(
                f'<a href="{t.ident}/{escape(p)}">{escape(p)}</a>' for p in q['sources']) + '</p></article>'
        yield retour + '</section>'
    for cle, (nom, section) in t.visions.items():
        yield f'''<section id="{vision(t,cle)}" tabindex="-1"><p class="meta">{escape(t.titre)} · {cle}</p>
        <h2>{escape(nom)}</h2><p><a href="{t.dossier}#L{section}">Lire la vision complète · ligne {section}</a></p>
        {retour}'''
        for s in t.releve['situations']:
            yield f'<div class="groupe"><h3><a href="#{ancre(s["id"])}">{s["id"]}</a></h3>'
            yield f'<p class="intro">{escape(s["situation"])}</p>'
            for q in s['questions']:
                lien = q['liens_visions'][cle]
                yield f'''<article><h4><a href="#{ancre(q['id'])}">{escape(q['question'])}</a></h4>
                <p><span class="tag">{lien['statut']}</span></p><p>{escape(lien['motif'])}</p>
                {source(t, lien['ligne'])}
                <p><a href="#{ancre(q['id'])}">Comparer les réponses et les sacrifices</a></p></article>'''
            yield '</div>'
        yield retour + '</section>'


def parcours(themes):
    questions = {q['id']: (t.titre, q['question']) for t in themes
                 for s in t.releve['situations'] for q in s['questions']}
    yield '<section id="communes" tabindex="-1"><h2>Questions communes</h2>'
    yield '<p class="intro">Changer de secteur peut changer la réponse. Qui supporte la perte dans chacun des cas ?</p>'
    for titre, depart, suite, texte in read(D/'renvois.json'):
        yield f'<article id="renvoi-{ancre(depart)}" tabindex="-1"><h3>{escape(titre)}</h3><p>{escape(texte)}</p><ul>'
        for cle in [depart, *suite]:
            theme, question = questions[cle]
            yield f'<li><strong>{escape(theme)}</strong> · <a href="#{ancre(cle)}">{escape(question)}</a></li>'
        yield '</ul></article>'
    yield '</section>'


def html(themes, portee):
    corps = list(index(themes, portee))
    commun = ''
    if (D/'renvois.json').exists():
        commun = '<a href="#communes">Questions communes</a>'
        corps.extend(parcours(themes))
    for t in themes:
        corps.extend(pages(t))
    return f'''<!doctype html>
<html lang="fr"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'unsafe-inline'; script-src 'unsafe-inline'; base-uri 'none'">
<title>Les visions en situation</title><style>{STYLE}</style></head>
<body><header><nav aria-label="Parcours"><strong>VISIONS FRANCE</strong>
<a href="#index">Thèmes</a><a href="#situations">Situations</a><a href="#visions">Visions</a>{commun}</nav></header>
<main><h1>Les visions en situation</h1>
{chr(10).join(corps)}
</main><footer><a href="#index">Tous les thèmes</a> · <a href="cartographie.md">Version Markdown</a></footer>
<script>{NAVIGATION}</script></body></html>
'''


def publier(partiel, verifier):
    themes, total = donnees(partiel)
    nombre = sum(len(s['questions']) for t in themes for s in t.releve['situations'])
    portee = (f"{'Carte partielle · ' if len(themes) < total else ''}{len(themes)} thèmes sur {total} "
              f"· {sum(len(t.visions) for t in themes)} visions · {nombre} questions")
    sorties = {'cartographie.md': markdown(themes, portee), 'cartographie.html': html(themes, portee)}
    for nom, texte in sorties.items():
        ids = re.findall(r' id="([^"]+)"', texte)
        liens = re.findall(r'href="#([^"]+)"' if nom.endswith('html') else r'\]\(#([^)]+)\)', texte)
        exiger(len(set(ids)) == len(ids), f'{nom} identifiants en double')
        exiger(set(liens) <= set(ids), f'{nom} ancres absentes {sorted(set(liens)-set(ids))}')
    if verifier:
        for nom, texte in sorties.items():
            exiger((D/nom).read_text(encoding='utf8') == texte, f'{nom} à régénérer')
    else:
        with tempfile.TemporaryDirectory(dir=D) as tmp:
            for nom, texte in sorties.items():
                fichier = Path(tmp)/nom
                fichier.write_bytes(texte.encode())
                exiger(fichier.read_bytes() == texte.encode(), f'écriture incomplète {nom}')
            for nom in sorties:
                (Path(tmp)/nom).replace(D/nom)
    print(portee, '·', 'fichiers conformes' if verifier else 'fichiers générés')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--partiel', action='store_true', help='inclure les seuls relevés achevés')
    parser.add_argument('--verifier', action='store_true', help='comparer les deux fichiers sans écriture')
    args = parser.parse_args()
    try:
        publier(args.partiel, args.verifier)
    except (ValueError, KeyError, TypeError, OSError, RuntimeError) as erreur:
        parser.error(str(erreur))
