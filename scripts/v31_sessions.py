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

ROOT = Path('synthese/v3/pilote/europe31a')
PROFILE = Path('.codex/agents/evaluateur-aveugle.toml')


def run(family, lot):
    if family not in ('codex', 'neon') or lot not in ('mer', 'lac', 'cap', 'ile'):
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
    run(*sys.argv[1:])
