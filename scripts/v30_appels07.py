"""Canal de collecte séparé du rejeu. Aucun appel implicite."""
from pathlib import Path
import datetime as dt
import json, tempfile, subprocess, sys, hashlib, shutil, gzip
from scripts.v30_lecture05 import flux, requete

D = Path('synthese/v3/pilote/experience07')
AGY = Path.home()/'AppData/Local/Microsoft/WinGet/Packages/Google.AntigravityCLI_Microsoft.Winget.Source_8wekyb3d8bbwe/agy.exe'
MODELES = dict(A='gpt-6.3-astra',G='gemini-4-neon-high',C='claude-opus-5-5-high')
def sha(b):
    return hashlib.sha256(b).hexdigest()

def save(path,b):
    if path.exists():
        raise FileExistsError(path)
    path.parent.mkdir(parents=True,exist_ok=True)
    tmp = path.with_suffix(path.suffix+'.tmp')
    with tmp.open('xb') as f:
        f.write(b)
    assert tmp.read_bytes()==b
    tmp.replace(path)

def now():
    return dt.datetime.now(dt.timezone.utc).isoformat()

def run(name,family,guide,packet,folder):
    base=D/folder/name
    model=MODELES[family]
    if family=='A':
        args=[shutil.which('codex.cmd'),'exec','--ephemeral','--ignore-user-config','--no-read-memories',
              '--skip-git-repo-check','--no-subagents','--web-search','disabled','--sandbox','read-only',
              '--json','--model',model,'--effort','high','-']
        data=guide+b'\n\n'+packet
    else:
        args=[str(AGY),'--no-server','--disable-slash-commands','--model',model,
              '--input-format','stream-json','--output-format','stream-json']
        data=json.dumps(requete(guide,packet),ensure_ascii=False).encode()+b'\n'
    meta=dict(debut=now(),lot=name,guide=sha(guide),paquet=sha(packet),demande=model,entree=sha(data),
              options=args[1:])
    save(base/'depart.json',json.dumps(meta,indent=2).encode())
    with tempfile.TemporaryDirectory(prefix='vf-') as tmp:
        meta['session']=Path(tmp).name
        p=subprocess.run(args,input=data,capture_output=True,cwd=tmp)
    meta.update(fin=now(),code=p.returncode,flux=sha(p.stdout))
    save(base/'flux.gz',gzip.compress(p.stdout,mtime=0))
    try:
        if family=='A':
            events=[json.loads(line) for line in p.stdout.splitlines()]
            ids=[e['thread_id'] for e in events if e['type']=='thread.started']
            items=[e['item'] for e in events if e['type']=='item.completed']
            meta.update(contextes=ids,etapes=[i['type'] for i in items],usage=events[-1].get('usage'))
            result=next(i['text'] for i in reversed(items) if i['type']=='agent_message').encode()
        else:
            result,t=flux(p.stdout)
            meta.update(t)
        save(base/'brut.txt',result)
        meta.update(brut=sha(result))
    except Exception as e:
        meta['incident']=str(type(e))
        print(p.stderr.decode(errors='replace')[-600:],p.stdout[:350])
    save(base/'trace.json',json.dumps(meta,ensure_ascii=False,indent=2).encode())
    print(name,p.returncode,meta.get('etapes'),meta.get('incident'),len(p.stdout),flush=True)

if __name__=='__main__':
    for name in sys.argv[1:]:
        if name.startswith('test'):
            run(name,name[4],b'Sans aucun outil ni recherche. Rends le JSON compact seul pour ce cas fictif avec une cle "choix" contenant le nom de la couleur indiquee.',b'{"couleur":"ocre"}','essais')
        else:
            from scripts.v30_gel07 import verify,L,T
            verify()
            f=name[0]
            if name in [a+n for a in L for n in L[a]]:
                g,p,folder=name[1],'entrees/'+name[2:],'lectures'
            elif name in ['Acode','Ccode']:
                g,p,folder='facteurs','entrees/code'+f,'codage'
            elif f in 'AC' and name[1:-2] in ('fond','lecture') and name[-2:] in T:
                g,p,folder=name[1:-2],'supports/'+name[1:],'controles'
            else:
                raise ValueError(name)
            run(name,f,(D/f'guides/{g}.md').read_bytes(),(D/(p+'.json')).read_bytes(),folder)
