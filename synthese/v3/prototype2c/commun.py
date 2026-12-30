"""Lecture seule. Chaque pièce est enregistrée par le catalogue, jamais par l'URL demandée."""
import json
import re
from html import escape as e
from pathlib import Path

ICI = Path(__file__).resolve().parent
V3 = ICI.parent
ROOT = V3.parents[1]
THEMES = {p.parent.name[:2]: json.loads(p.read_text(encoding="utf-8"))
          for p in sorted((ROOT / "themes").glob("[0-9][0-9]-*/manifest.json"))}
PIECES = {}


def lien(url, titre):
    if not url.startswith(("/", "#", "https://", "http://")) or url.startswith("//"):
        raise ValueError(url)
    return f'<a href="{e(url)}">{e(titre)}</a>'


def preuve(path, titre, ligne=None):
    path = Path(path).resolve()
    rel = path.relative_to(ROOT).as_posix()
    if not path.is_file() or not rel.startswith(("synthese/", "themes/")):
        raise ValueError(rel)
    route = "/preuve/" + rel
    PIECES[route] = path
    anchor = str(ligne or "").lstrip("#")
    if anchor.isdecimal():
        anchor = "L" + anchor
    return lien(route + ("#" + anchor if anchor else ""), titre)


def md(texte, fichier):
    def link(m):
        label, target = m.groups()
        if target.startswith(("https://", "http://")):
            return lien(target, label)
        name, _, anchor = target.partition("#")
        path = (Path(fichier).parent / name).resolve() if name else Path(fichier)
        if path.name == "cartographie.md" and anchor:
            return lien("/question/" + anchor, label)
        if path.name == "selection.md" and anchor:
            return lien("/theme/" + anchor[1:] if re.fullmatch(r"t\d\d", anchor)
                        else "/cas/" + anchor, label)
        if path.is_file() and (path.name in {"sources.md", "dossier.md", "preuves.md",
                                             "ARBITRAGES_V3-1a.md", "citoyen.md", "cartes.txt"}
                               or path.parent.name in {"conception2b", "consolidation2b2"}
                               and path.name in {"budget.md", "droit.md", "impact.md", "cas.md", "dossier.md", "annexe.md"}):
            # Deux liens d'archives au format titre ou à l'ancienne ligne du diagnostic.
            if path.name == "citoyen.md" and anchor == "une-demi-journée-pour-deux-groupes":
                anchor = "L5"
            if label == "diagnostic local § 2" and path.parent.name == "01-energie-climat" and anchor == "L23":
                anchor = "L26"
            return preuve(path, label, anchor)
        return e(label)

    def format_text(t):
        return re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", e(t))

    chunks, i = [], 0
    for m in re.finditer(r"\[([^\]]+)\]\(([^)]+)\)", texte):
        chunks.extend([format_text(texte[i:m.start()]), link(m)])
        i = m.end()
    return "".join(chunks) + format_text(texte[i:])


def document(path):
    """Numéros stables du corpus. Aucun HTML du document n’est exécuté."""
    lines = path.read_text(encoding="utf-8-sig").splitlines()
    out = [f'<p class="kicker">{e(path.relative_to(ROOT).as_posix())}</p>',
           '<p>Document de travail de l’édition étudiée. Les propositions et exemples ne décrivent pas des droits acquis. Les liens externes quittent le prototype.</p>']
    en_table = False
    for n, line in enumerate([*lines, ""], 1):
        if en_table and not line.startswith("|"):
            out.append("</tbody></table></div>")
            en_table = False
        if line.startswith("|") and (en_table or n < len(lines) and re.match(r"^\|\s*:?-+", lines[n])):
            if re.fullmatch(r"[|:\s-]+", line):
                continue
            tag = "td" if en_table else "th"
            cells = [md(cell.strip().strip(chr(96)), path) for cell in line.strip("|").split("|")]
            if not en_table:
                out.append(f'<div class="table" role="region" aria-label="Tableau ligne {n}" tabindex="0"><table><thead>')
            out.append(f'<tr id="L{n}" tabindex="-1"><{tag}><small>{n}</small></{tag}>' +
                       "".join(f"<{tag}>{v}</{tag}>" for v in cells) + "</tr>")
            if not en_table:
                out.append("</thead><tbody>")
            en_table = True
            continue
        if not line.strip():
            continue
        anchor = re.fullmatch(r'<a id="([\w-]+)"></a>', line.strip())
        if anchor:
            out.append(f'<span id="{anchor[1]}" tabindex="-1"></span>')
            continue
        tag = "h2" if line.startswith("#") else "p"
        out.append(f'<{tag} id="L{n}" class="line" tabindex="-1"><small>{n}</small> '
                   + md(line.lstrip("# "), path) + f'</{tag}>')
    return lines[0].lstrip("# ") if lines[0].startswith("#") else path.name, "".join(out)
