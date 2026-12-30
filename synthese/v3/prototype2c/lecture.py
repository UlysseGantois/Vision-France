"""Un seul extrait par écran. L’animateur change d’adresse après les trois cas."""
import re
from commun import V3, e

SOURCE = V3 / "consolidation2b2" / "lecture.md"
ORDRES = {"carte-droit": (0, 1), "droit-carte": (1, 0)}
AIDE = ("Vous pouvez demander le calcul. Dites quelle opération vous voudriez faire. "
        "La personne qui vous accompagne peut effectuer cette opération pour vous.")


def extraire():
    texte = SOURCE.read_text(encoding="utf-8")
    intro, a, b, protocole = re.split(r"^## .+$", texte, flags=re.M)
    consigne = re.search("« (.*?) »", intro)[1]
    blocs = []
    for version in (a, b):
        lignes = [s for l in version.splitlines() if (s := l.removeprefix(">").strip())]
        contexte, titre, *corps = lignes
        assert len(corps) == 5
        blocs.append((contexte, titre.removeprefix("### "), corps))
    assert blocs[0][0] == blocs[1][0] and blocs[0][2] == blocs[1][2]
    enonces = re.findall(r"^\d\. (.+)$", protocole, re.M)
    limites = (" Quelle somme", " Quelle différence", " Qui attend")
    conditions = re.search(r"Dans les deux premières situations, [^.]+\.", protocole)[0]
    cas = [t[:t.index(fin)] for t, fin in zip(enonces, limites, strict=True)]
    return consigne, blocs, conditions, cas


def gras(texte):
    return re.sub(r"\*\*(.*?)\*\*", r"<strong>\1</strong>", e(texte))


def lecteur(index):
    consigne, blocs, conditions, cas = extraire()
    contexte, titre, paragraphes = blocs[index]
    parties = []
    for i, t in enumerate(paragraphes):
        label, contenu = t[2:].split("** ", 1)
        if i == 2:
            contenu = contenu.replace(". Une piste", ".\nUne piste").replace(
                ". Dans le scénario", ".\nDans le scénario").replace(
                ". Le financement", ".\nLe financement")
        parties.append("<section><h2>" + e(label) + "</h2>" +
                       "".join(f"<p>{e(x)}</p>" for x in contenu.splitlines()) + "</section>")
    exercices = []
    for i, t in enumerate(cas):
        label, faits = t[2:].split("** ", 1)
        condition = f"<p>{e(conditions)}</p>" if i < 2 else ""
        exercices.append(f'<details><summary>{e(label)}</summary>{condition}<p>{e(faits)}</p></details>')
    cadre, objet = titre.split(" · ")
    return f"""<article class="reader">
    <p class="lead">{e(consigne)}</p><p class="context">{gras(contexte)}</p>
    <h1><span>{e(cadre)} ·</span> {e(objet)}</h1>
    <p class="estimate">[Estimation ordre de grandeur] pour toutes les sommes proposées.</p>
    {''.join(parties)}
    <aside><h2>Situations fictives</h2><p>Ouvrez chaque situation sur invitation.</p>
    {''.join(exercices)}
    <details><summary>Aide au calcul</summary><p>{e(AIDE)}</p></details></aside>
    </article>"""
