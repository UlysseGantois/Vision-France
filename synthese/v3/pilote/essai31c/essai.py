"""Depuis la racine, uv run --no-sync python synthese/v3/pilote/essai31c/essai.py 06 A [collecter]."""
from pathlib import Path
import sys, re, json, random
sys.path.insert(0,str(Path.cwd()))
from scripts.v30_paquets08 import put, read, sha
from concurrent.futures import ThreadPoolExecutor

BASE = Path(__file__).resolve().parent
def contenu(p):
    return p.read_text(encoding="utf8").strip()

def save(p, v, create):
    if create and not p.exists():
        put(p,v)
    assert (read(p) if p.suffix=='.json' else contenu(p)) == v, p

def prepare(root, tour, create=False):
    assert tour in 'ABC' and len(tour)==1
    grille=contenu(BASE.parent.parent/'GRILLE_PHILOSOPHIES.md')
    guide='## '+grille.split('## ')[1 if tour=='A' else 2].strip()
    intro=contenu(root/'faits.txt')
    cards=[] if tour=='A' else contenu(root/'cartes.txt').splitlines()
    extra=contenu(root/'objections.txt') if tour=='C' else ''
    assert len(set(cards))==len(cards)
    assert all(len(c.split(' | '))==3 for c in cards)
    assert not re.search(r'https?:|M\d\d|P[1-4]\b|historique|partisan|variante|V3|catalogue|Niveau [012]|\.json|Codex|Gemini|Neon|lecteur',intro+''.join(cards)+extra,re.I)
    seals={}
    for fam,offset in [('codex',10),('neon',50)]:
        rng=random.Random(root.name+tour+fam)
        names=rng.sample(range(offset,offset+40),len(cards))
        order=list(range(len(cards)))
        rng.shuffle(order)
        lines=[f'R{names[i]} · {cards[i]}' for i in order]
        msg='\n\n'.join(filter(None,[guide,intro,'\n'.join(lines),extra]))
        if lines:
            assert sorted(x[6:] for x in msg.split('\n\n')[guide.count('\n\n')+intro.count('\n\n')+2].splitlines())==sorted(cards)
        seats=root/'paquets'
        save(seats/fam/(tour+'.txt'),msg,create)
        seals[fam]=sha((msg+'\n').encode())
        seals[fam+'_cle']=['R'+str(n) for n in names]
    if tour=='A':
        assert seals['codex']==seals['neon']
    save(seats/(tour+'.json'),seals,create)
    return seals

# Collecte adaptée de scripts/v31_sessions.py
"""Collecte facultative hors du rejeu, répertoires vierges, entrée standard seule."""
import base64
import datetime as dt
import os
import subprocess
import sys
import tempfile
import tomllib

from scripts.v30_lecture05 import flux
from scripts.v30_neon08 import AGY, MODEL
from scripts.v30_paquets08 import Path, json, put, sha


PROFILE = Path('.codex/agents/evaluateur-aveugle.toml')


def run(family, lot):
    if family not in ('codex', 'neon') or lot not in ('A','B','C'):
        raise ValueError('lot')
    packet = ROOT/'paquets'/family/(lot+'.txt')
    msg = packet.read_text(encoding='utf-8')
    seal = json.loads((packet.parent.parent/(lot+'.json')).read_text(encoding='utf-8'))
    if seal[family] != sha(msg.encode()):
        raise ValueError('Entrée non scellée')
    out = ROOT/'avis'/family/lot
    if out.exists():
        raise FileExistsError(out)
    profile = tomllib.loads(PROFILE.read_text(encoding='utf-8'))
    model = MODEL if family=='neon' else profile['model']
    meta = dict(date=dt.datetime.now(dt.timezone.utc).isoformat(), paquet=seal[family], modele=model)
    if family=='neon':
        args = [AGY, '--no-server', '--disable-slash-commands', '--model', model,
                '--input-format','stream-json','--output-format','stream-json']
        body = (json.dumps(dict(event='user',message=dict(content=[dict(type='text', text=msg)])),
                           ensure_ascii=False)+'\n').encode()
    else:
        exe = Path(os.environ['APPDATA'])/'npm/node_modules/@openai/codex/node_modules/@openai/codex-win32-x64/vendor/x86_64-pc-windows-msvc/bin/codex.exe'
        args = [exe,'exec','--ephemeral','--ignore-user-config','--no-read-memories',
                '--no-subagents','--skip-git-repo-check','--web-search','disabled',
                '-m',model,'--effort',profile['model_reasoning_effort'],'-s',profile['sandbox_mode'],
                '-c','developer_instructions='+json.dumps(profile['developer_instructions'],ensure_ascii=False),
                '--json','-']
        body = msg.encode()
        meta.update(profil=sha(PROFILE.read_text(encoding='utf-8').encode()))
    with tempfile.TemporaryDirectory(prefix='atelier-') as cwd:
        meta.update(repertoire=Path(cwd).name, entree=sha(body), options=args[1:])
        if list(Path(cwd).iterdir()):
            raise ValueError('Dossier occupé')
        proc = subprocess.run(args,cwd=cwd,input=body,capture_output=True,timeout=1200)
    if proc.returncode:
        print(proc.stderr.decode(errors='replace')[-350:],proc.stdout.decode(errors='replace')[-350:])
        raise RuntimeError(proc.returncode)
    if family=='neon':
        raw, details = flux(proc.stdout)
        if details['resultat']['num_turns']!=1 or details['modele']!=model or details['resultat']['status']!='SUCCESS' or details['etapes']!=['agent_response','user_input']:
            raise ValueError(details['etapes'])
        meta.update(details)
    else:
        events = [json.loads(x) for x in proc.stdout.splitlines() if x.strip()]
        items = [e['item'] for e in events if 'item' in e]
        if any(i['type'] not in ['agent_message','reasoning'] for i in items):
            raise ValueError([i['type'] for i in items])
        context, = [e['thread_id'] for e in events if e['type']=='thread.started']
        usage, = [e['usage'] for e in events if e['type']=='turn.completed']
        raw = [i['text'] for i in items if i['type']=='agent_message'][-1].encode()
        meta.update(contexte=context,usage=usage,etapes=sorted(set(i['type'] for i in items)))
    meta.update(sortie=sha(raw),evenements_sha256=sha(proc.stdout))
    put(out/'flux.b64',base64.b64encode(proc.stdout).decode())
    put(out/'trace.json',meta)
    put(out/'lecture.md',raw.decode())
    print(family,lot,meta['contexte'],len(raw),flush=True)


if __name__=='__main__':
    theme,tour,*mode=sys.argv[1:]
    assert theme in ('06','01')
    ROOT=BASE/theme
    prepare(ROOT,tour,create=True)
    if mode==['collecter']:
        with ThreadPoolExecutor(2) as pool:
            list(pool.map(lambda f:run(f,tour),['codex','neon']))
