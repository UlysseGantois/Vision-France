"""Depuis la racine, uv run --no-sync python .../lecture.py répertoire tour [famille]."""
import sys, re
from pathlib import Path
sys.path.insert(0,str(Path.cwd()))
from scripts.v30_paquets08 import put, read, sha, json


def prepare(root, tour, save=False):
    base = (root/'cas.txt').read_text(encoding='utf8').strip().split('\n@\n')
    intro,*cards,cases=base
    if tour=='retour':
        cases+='\n'+(root/'objections.txt').read_text(encoding='utf8').strip()
    assert len(set(cards))==len(cards)==7
    assert not re.search(r'https?:|M\d\d|P[1-4]\b|historique|partisan|variante|V3|catalogue|Niveau|provenance|\.json',intro+''.join(cards)+cases,re.I)
    grille=Path('synthese/v3/GRILLE_V3-1.md').read_text(encoding='utf8').strip()
    seals={}
    for f,order,labels in [('codex','4206513','Jade Ambre Opale Azur Prune Ocre Lilas'),('neon','1365042','Orme Hêtre Pin Saule Frêne If Pinson')]:
        names=labels.split()
        if tour=='retour':
            order=order[2:]+order[:2]
            names=names[::-1]
        ids=dict(zip(map(int,order),names))
        txt='\n\n'.join([grille,intro]+[ids[i]+' · '+cards[i] for i in ids]+[cases])+'\n'
        p=root/'paquets'/f/(tour+'.txt')
        if save and not p.exists(): put(p,txt)
        assert p.read_text(encoding='utf8')==txt
        assert sorted(x.split(' · ',1)[1] for x in txt.split('\n\n')[len(grille.split('\n\n'))+1:-1])==sorted(cards)
        seals[f]=sha(txt.encode())
        seals[f+'_cle']=[ids[i] for i in range(7)]
    path=root/'paquets'/(tour+'.json')
    if save and not path.exists(): put(path,seals)
    assert read(path)==seals
    return seals

import base64
import datetime as dt
import os
import subprocess
import tempfile
import tomllib

from scripts.v30_lecture05 import flux
from scripts.v30_neon08 import AGY, MODEL
from scripts.v30_paquets08 import Path, json, put, sha


PROFILE = Path('.codex/agents/evaluateur-aveugle.toml')


def run(family, lot):
    if family not in ('codex', 'neon') or lot not in ('aller','retour'):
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
        proc = subprocess.run(args,cwd=cwd,input=body,capture_output=True,timeout=1800)
    if proc.returncode:
        print(proc.stderr.decode(errors='replace')[-350:],proc.stdout.decode(errors='replace')[-350:])
        raise RuntimeError(proc.returncode)
    if family=='neon':
        raw, details = flux(proc.stdout)
        if details['modele']!=model or details['resultat']['status']!='SUCCESS' or details['etapes']!=['agent_response','user_input']:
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
    root=Path(sys.argv[1])
    tour=sys.argv[2]
    assert tour in ('aller','retour')
    prepare(root,tour,len(sys.argv)==3)
    if len(sys.argv)>3:
        ROOT=root
        run(sys.argv[3],tour)
