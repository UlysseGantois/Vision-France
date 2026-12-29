"""Rejeu hors ligne depuis la racine : uv run --no-sync python synthese/v3/situations/lectures.py 06 01"""
import argparse
import base64
from datetime import datetime
import json
import re
import sys
import tomllib

sys.dont_write_bytecode = True
from campagne import contenu, prepare, read, root, sha
from essai import MODEL, PROFILE, flux
from scripts.v30_relecture import _lire

FAMILLES = ('codex', 'neon')
ORDRE = '06 01 04 08 16 02 03 14 05 13 15 07 09 10 11 12 17 18'.split()
PIECES = ('trace.json', 'flux.b64', 'lecture.md')


def exiger(condition, message):
    if not condition:
        raise ValueError(message)


def codex(data, trace, paquet):
    profil = PROFILE.read_text(encoding='utf8')
    config = tomllib.loads(profil)
    options = [
        'exec', '--ephemeral', '--ignore-user-config', '--no-read-memories',
        '--no-subagents', '--skip-git-repo-check', '--web-search', 'disabled',
        '-m', config['model'], '--effort', config['model_reasoning_effort'], '-s', 'read-only',
        '-c', 'developer_instructions=' + json.dumps(config['developer_instructions'], ensure_ascii=False),
        '--json', '-',
    ]
    exiger(trace['options'] == options and config['sandbox_mode'] == 'read-only', 'options Codex')
    exiger(trace['modele'] == config['model'] and trace['profil'] == sha(profil.encode()), 'modèle ou profil Codex')
    events = [_lire(line) for line in data.splitlines() if line.strip()]
    types = [e['type'] for e in events]
    exiger(types == ['thread.started', 'turn.started', 'item.completed', 'turn.completed']
           and [i for i, e in enumerate(events) if 'item' in e] == [2],
           f'événements Codex inattendus {types}')
    exiger(events[0]['thread_id'] == trace['contexte'] and events[-1]['usage'] == trace['usage'],
           'contexte ou usage Codex')
    item = events[2]['item']
    exiger(item['type'] == 'agent_message' and trace['etapes'] == ['agent_message'], 'outil ou étape Codex')
    return paquet, item['text'].encode()


def neon(data, trace, paquet):
    options = ['--no-server', '--disable-slash-commands', '--model', MODEL,
               '--input-format', 'stream-json', '--output-format', 'stream-json']
    exiger(trace['options'] == options, 'options Neon')
    raw, meta = flux(data)
    for key, value in meta.items():
        exiger(trace[key] == value, f'flux Neon divergent sur {key}')
    events = [_lire(line) for line in data.splitlines() if line.strip()]
    initial = events[0]['init']
    exiger(initial['cwd'].replace('\\', '/').split('/')[-1] == trace['repertoire'], 'répertoire Neon')
    exiger(initial['permission_mode'] == 'request-review', 'permissions Neon')
    fin = meta['resultat']
    exiger(meta['modele'] == MODEL and fin['status'] == 'SUCCESS' and type(fin['num_turns']) is int
           and fin['num_turns'] == 1 and fin['conversation_id'] == meta['contexte']
           and fin.get('finished_reason') != 'print_timeout', 'modèle ou résultat Neon')
    etapes = [(e['step_update']['step_index'], e['step_update']['step_type']) for e in events[1:-1]]
    exiger(etapes[:1] == [(0, 'user_input')] and len(etapes) >= 2
           and all(etape == (1, 'agent_response') for etape in etapes[1:]), 'outil ou étape Neon')
    message = dict(event='user', message=dict(content=[dict(type='text', text=paquet.decode())]))
    return (json.dumps(message, ensure_ascii=False) + '\n').encode(), raw


def lecture(r, tour, famille, sceau):
    p = r/'avis'/famille/tour
    trace = read(p/'trace.json')
    paquet = (r/'paquets'/famille/(tour+'.txt')).read_text(encoding='utf8').encode()
    exiger(sha(paquet) == trace['paquet'] == sceau[famille], 'empreinte du paquet')
    data = base64.b64decode(contenu(p/'flux.b64'), validate=True)
    exiger(sha(data) == trace['evenements_sha256'], 'empreinte du flux brut')
    entree, sortie = (codex if famille == 'codex' else neon)(data, trace, paquet)
    exiger(sha(entree) == trace['entree'] and sha(sortie) == trace['sortie'], 'empreinte entrée ou sortie')
    texte = sortie.decode().strip().replace('\r\n', '\n')
    exiger(texte and texte + '\n' == (p/'lecture.md').read_text(encoding='utf8'),
           'lecture différente du flux ou vide')
    attendus = set(sceau[famille+'_cle'])
    cites = set(re.findall(r'\b[KT]\d+\b', texte))
    exiger(cites == attendus, f'repères manquants {sorted(attendus-cites)}, inconnus {sorted(cites-attendus)}')
    date = datetime.fromisoformat(trace['date'])
    exiger(date.tzinfo is not None, 'date sans fuseau')
    return date, trace


def controle(themes, partiel=False):
    exiger(themes and all(n in ORDRE for n in themes) and len(themes) == len(set(themes)),
           'numéro de thème inconnu ou répété')
    contextes, repertoires = set(), set()
    bilan = dict(tours=[], attente=[], erreurs=[])
    fin06 = None
    for n in sorted(themes, key=ORDRE.index):
        r = root(n)
        tours = 'B' if n in ('06', '01') else 'AB'
        if (r/'objections.txt').is_file():
            tours += 'C'
        for p in (r/'avis').glob('*/*'):
            if p.parent.name not in FAMILLES or p.name not in tuple(tours):
                bilan['erreurs'].append(f'{n} avis inattendu {p.relative_to(r)}')
        precedent = None
        liste=[(tour,r,False) for tour in tours]
        if (r/'complement').exists():
            liste.append(('C',r/'complement',True))
        for tour,r,complement in liste:
            lot = f'{n}-complement' if complement else f'{n}-{tour}'
            chemins = [r/'avis'/f/tour/nom for f in FAMILLES for nom in PIECES]
            absents = [f'{p.parent.parent.name}/{p.name}' for p in chemins if not p.is_file()]
            if absents:
                precedent = None
                bilan['attente'].append(lot)
                if not partiel:
                    bilan['erreurs'].append(f"{lot} pièces absentes {', '.join(absents)}")
                paquets = [r/'paquets'/(tour+'.json'), *(r/'paquets'/f/(tour+'.txt') for f in FAMILLES)]
                if not any(p.exists() for p in paquets + chemins):
                    continue
            lieu = lot
            try:
                sceau = prepare(n, tour,complement=complement)
                if absents:
                    continue
                dates = []
                for famille in FAMILLES:
                    lieu = f'{lot} {famille}'
                    date, trace = lecture(r, tour, famille, sceau)
                    ident, dossier = trace['contexte'], trace['repertoire']
                    exiger(ident and ident.strip() == ident and ident not in contextes, 'contexte vide ou réutilisé')
                    exiger(re.fullmatch(r'atelier-[\w-]+', dossier) and dossier.casefold() not in repertoires,
                           'répertoire invalide ou réutilisé')
                    contextes.add(ident)
                    repertoires.add(dossier.casefold())
                    dates.append(date)
                lieu = lot
                if tour != tours[0]:
                    exiger(precedent and max(precedent) < min(dates), 'tour précédent incomplet ou hors ordre')
                if n == '01' and tour == 'B' and '06' in themes:
                    exiger(fin06 and fin06 < min(dates), '06 B doit précéder 01 B')
                if n == '06' and tour == 'B':
                    fin06 = max(dates)
                precedent = dates
                bilan['tours'].append(lot)
            except (AssertionError, OSError, ValueError, KeyError, TypeError, IndexError, AttributeError,
                    StopIteration) as erreur:
                detail = str(erreur) or 'préconditions du paquet ou structure du flux invalides'
                bilan['erreurs'].append(f'{lieu} {detail}')
                precedent = None
    bilan['lectures'] = len(bilan['tours']) * 2
    return bilan


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('themes', nargs='+', choices=ORDRE)
    parser.add_argument('--partiel', action='store_true', help='ne contrôler que les paires reçues')
    args = parser.parse_args()
    try:
        resultat = controle(args.themes, args.partiel)
    except (ValueError, OSError, RuntimeError) as erreur:
        parser.error(str(erreur))
    print(json.dumps(resultat))
    sys.exit(int(bool(resultat['erreurs'])))
