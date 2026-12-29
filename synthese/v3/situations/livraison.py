"""Contrôle hors ligne depuis la racine : uv run --no-sync python synthese/v3/situations/livraison.py 06 01"""
import argparse
import json
from pathlib import Path
import re
import sys
from urllib.parse import unquote

sys.dont_write_bytecode = True
import lectures
from campagne import D, contenu, read, root
from lectures import exiger

STATUTS = {'Prévu explicitement', 'Déduit de la philosophie', 'Choix ouvert'}
RACINE = D.parents[2]


def textes(objet, champs, lieu):
    for champ in champs.split():
        valeur = objet.get(champ)
        exiger(isinstance(valeur, str) and valeur.strip(), f'{lieu} champ vide ou absent {champ}')


def liste(objet, champ, lieu, minimum=0):
    valeurs = objet.get(champ)
    exiger(isinstance(valeurs, list) and len(valeurs) >= minimum,
           f'{lieu} liste {champ} attendue, minimum {minimum}')
    return valeurs


def cible(page, lien, intermediaire=False):
    exiger(isinstance(lien, str) and lien.strip(), f'{page.name} lien vide')
    chemin, _, ancre = unquote(lien).partition('#')
    exiger(not Path(chemin).is_absolute(), f'lien relatif attendu {lien}')
    fichier = (page.parent/chemin).resolve() if chemin else page
    if intermediaire and chemin == '../cartographie.md' and not fichier.exists():
        return fichier
    exiger(fichier.is_relative_to(RACINE) and fichier.is_file(), f'cible absente ou hors dépôt {lien}')
    if re.match(r'L\d', ancre) or fichier.name == 'dossier.md':
        lignes = fichier.read_text(encoding='utf8').splitlines()
        exiger(re.fullmatch(r'L[1-9]\d*', ancre) and int(ancre[1:]) <= len(lignes),
               f'ligne introuvable {lien}')
    elif ancre and fichier.suffix == '.md':
        titres = re.findall(r'^#{1,6}\s+(.+)$', contenu(fichier), re.M)
        ancres = {re.sub(r'[^\w -]', '', titre.lower()).replace(' ', '-') for titre in titres}
        ancres.update(re.findall(r'<a id="([^"]+)">', contenu(fichier)))
        exiger(ancre in ancres, f'section introuvable {lien}')
    return fichier


def pages(r, tours, sections, intermediaire):
    dossier = RACINE/'themes'/r.name/'dossier.md'
    noms = ['citoyen.md', 'arbitrage.md', 'preuves.md']
    if tours[0] == 'A':
        noms.extend(('cle.md', 'sources.md'))
    for nom in noms:
        page = r/nom
        texte = contenu(page)
        exiger(texte, f'{nom} vide')
        liens = set(re.findall(r'\]\(([^)\s]+)', texte))
        liens.update(re.findall(r'^\[[^]]+\]:\s+(\S+)', texte, re.M))
        lignes = set()
        for lien in liens:
            if lien.startswith(('https://', 'http://')):
                continue
            fichier = cible(page, lien, intermediaire)
            if fichier.name == 'dossier.md' and nom in ('citoyen.md', 'preuves.md'):
                exiger(fichier == dossier and re.search(r'#L[1-9]\d*$', lien), f'{nom} dossier ou ligne {lien}')
                lignes.add(lien.split('#')[1])
        if nom == 'citoyen.md':
            exiger(sections <= lignes, f'citoyen.md sections manquantes {sorted(sections-lignes)}')
            exiger('../cartographie.md' in liens, 'citoyen.md lien vers la cartographie absent')
        if nom == 'preuves.md':
            requis = {f'paquets/{tour}.json' for tour in tours}
            requis.update(f'avis/{famille}/{tour}/lecture.md' for famille in lectures.FAMILLES for tour in tours)
            if tours[0] == 'A':
                requis.update(('sources.md', 'cle.md'))
            exiger(requis <= liens, f'preuves.md liens absents {sorted(requis-liens)}')
            exiger(any(re.fullmatch(r'\.\./\.\./pilote/diagnostic08/themes\.md#L\d+', s) for s in liens),
                   'preuves.md passage du diagnostic absent')
            exiger(lignes, 'preuves.md aucun passage du dossier')


def question(q, visions, lignes, r):
    ident = q['id']
    textes(q, 'question decideur nature', ident)
    for reponse in liste(q, 'reponses', ident, 2):
        textes(reponse, 'option beneficiaire sacrifice', ident)
    for source in liste(q, 'sources', ident, 1):
        exiger(isinstance(source, str) and source.strip(), f'{ident} source vide')
        cible(r/'releve.json', source)
    for m in liste(q, 'liens_mesures', ident):
        exiger(isinstance(m,dict),f'{ident} mesure sans description')
        textes(m, 'acteur auteur url repere public condition decision portee limite', ident)
        exiger(m['url'].startswith('https://') and m.get('millesime'),f'{ident} source non datée')
        partition=read(RACINE/'politique/v3/partition_gelee_v3.json')['assignments']
        exiger(partition.get(r.name+'::'+m['acteur']) in ('decouverte','cas_temoins'),f'{ident} attribution non autorisée')
    liens = q.get('liens_visions')
    exiger(isinstance(liens, dict) and set(liens) == set(visions), f'{ident} couverture des visions')
    for vision, lien in liens.items():
        lieu = f'{ident} {vision}'
        textes(lien, 'statut motif', lieu)
        exiger(lien['statut'] in STATUTS, f'{lieu} statut inconnu')
        numero = lien.get('ligne')
        exiger(type(numero) is int and 1 <= numero <= len(lignes) and lignes[numero-1].strip(),
               f'{lieu} ligne de preuve invalide {numero!r}')
        # Une matrice commune en dehors des sections est également recevable.
        titre = next((s for s in reversed(lignes[:numero]) if s.startswith('## ') or
                      (s.startswith('#') and any(chr(96)+v+chr(96) in s for v in visions))), '')
        if any(chr(96)+v+chr(96) in titre for v in visions):
            exiger(chr(96)+vision+chr(96) in titre, f'{lieu} preuve dans une autre vision, ligne {numero}')


def theme(n, visions, intermediaire):
    r = root(n)
    doc = read(r/'releve.json')
    exiger(doc['theme'] == r.name, 'identifiant de thème')
    if 'visions_a_examiner' in doc:
        exiger(doc['visions_a_examiner'] == visions, 'visions annoncées différentes de la référence')
    lignes = (RACINE/'themes'/r.name/'dossier.md').read_text(encoding='utf8').splitlines()
    cas = [s for s in contenu(r/'cas.txt').splitlines() if s.strip() and s != 'Situations fictives']
    situations = liste(doc, 'situations', n, 1)
    exiger(len(situations) == len(cas) <= 3, 'une ou deux situations, troisième avec justification')
    if len(cas) == 3:
        exiger(contenu(r/'motif-troisieme.txt'), 'troisième situation sans justification')
    ids = set()
    nombre = 0
    for numero, situation, texte in zip(('I', 'II', 'III'), situations, cas):
        textes(situation, 'id situation perte', numero)
        ident = situation['id']
        exiger(ident.startswith(n+'.') and ident != n+'.' and ident not in ids, f'identifiant {ident}')
        ids.add(ident)
        exiger(texte == f"{numero}. {situation['situation']}", f'{ident} texte ou ordre différent de cas.txt')
        for q in liste(situation, 'questions', ident, 1):
            textes(q, 'id', ident)
            cle = q['id']
            exiger(cle.startswith(ident+'.') and cle != ident+'.' and cle not in ids, f'identifiant {cle}')
            ids.add(cle)
            question(q, visions, lignes, r)
            nombre += 1
    for item in liste(doc, 'hors_selection', n):
        textes(item, 'id motif preuve', 'hors sélection')
        exiger(item['id'].startswith(n+'.') and item['id'] not in ids, f"identifiant {item['id']}")
        ids.add(item['id'])
        cible(r/'releve.json', item['preuve'])
    textes(doc['synthese'], 'constat couverture perte objection suite', 'synthèse')
    tours = 'B' if n in ('06', '01') else 'AB'
    if (r/'objections.txt').is_file():
        tours += 'C'
    sections = {f'L{i}' for i, ligne in enumerate(lignes, 1)
                if ligne.startswith('#') and any(f'`{v}`' in ligne for v in visions)}
    exiger(len(sections) == len(visions), 'sections de référence introuvables dans le dossier')
    pages(r, tours, sections, intermediaire)
    return nombre


def controle(themes, intermediaire=False):
    bilan = lectures.controle(themes)
    reference = read(D/'reference.json')['themes']
    bilan['questions'] = {}
    for n in themes:
        try:
            bilan['questions'][n] = theme(n, reference[root(n).name], intermediaire)
        except (OSError, ValueError, KeyError, TypeError, AttributeError, IndexError) as erreur:
            bilan['erreurs'].append(f'{n} {erreur}')
    return bilan


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('themes', nargs='+', choices=lectures.ORDRE)
    parser.add_argument('--intermediaire', action='store_true', help='autoriser la carte commune en attente')
    args = parser.parse_args()
    try:
        resultat = controle(args.themes, args.intermediaire)
    except (OSError, ValueError, RuntimeError) as erreur:
        parser.error(str(erreur))
    print(json.dumps(resultat))
    sys.exit(int(bool(resultat['erreurs'])))
