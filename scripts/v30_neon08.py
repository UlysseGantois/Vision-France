"""Collecte facultative, hors du rejeu. Envoi du seul paquet anonyme en entrée standard."""
import base64
import datetime
import subprocess
import sys
import tempfile

from scripts.v30_paquets08 import D, Path, json, put, sha
from scripts.v30_lecture05 import flux, requete

AGY = Path.home() / 'AppData/Local/Microsoft/WinGet/Packages/Google.AntigravityCLI_Microsoft.Winget.Source_8wekyb3d8bbwe/agy.exe'
MODEL = 'gemini-4-neon-high'


def collect(name):
    if name not in {f'{k}{i}' for k in 'cr' for i in range(1,7)} | {'familles','familles2'}:
        raise ValueError(name)
    out = D/'neon'/name
    if out.exists():
        raise FileExistsError(out)
    piece = 'familles' if name=='familles2' else name
    packet = (D/'paquets'/f'{piece}.json').read_bytes()
    instruction='court' if name in ('r2','r3','r4','r6') else name[0]
    guide = (D/'paquets'/f'{instruction}.md').read_bytes()
    data = json.dumps(requete(guide,packet), ensure_ascii=False).encode()+b'\n'
    args = [str(AGY),'--no-server','--disable-slash-commands','--model',MODEL,
            '--input-format','stream-json','--output-format','stream-json']
    with tempfile.TemporaryDirectory(prefix='vf08-') as cwd:
        meta = dict(date=datetime.datetime.now(datetime.timezone.utc).isoformat(),
                    entree=sha(data), options=args[1:], repertoire=Path(cwd).name)
        p = subprocess.run(args,cwd=cwd,input=data,capture_output=True,timeout=1200)
    put(out/'flux.b64',base64.b64encode(p.stdout).decode())
    meta['code']=p.returncode
    try:
        result,details=flux(p.stdout)
    except Exception:
        put(out/'incident.json',meta)
        print(p.stderr.decode(errors='replace')[-350:])
        raise
    meta.update(details)
    put(out/'trace.json',meta)
    print(name,meta['contexte'],meta['modele'],meta['etapes'],len(result),flush=True)
    if p.returncode or meta['modele']!=MODEL or meta['resultat']['status']!='SUCCESS' or meta['etapes']!=['agent_response','user_input']:
        raise RuntimeError(meta['resultat']['status'])
    put(out/'lecture.md',result.decode())


if __name__=='__main__':
    for name in sys.argv[1:]:
        collect(name)
