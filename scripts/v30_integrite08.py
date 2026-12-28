"""Contrôles hors ligne. Aucune inférence de jugement à partir des empreintes."""
import base64
import json
import re
from scripts.v30_lecture05 import flux, requete
from scripts.v30_paquets08 import D, Path, fingerprint, read, sha
from scripts.v30_lectures08 import packets
from scripts.v30_themes08 import require


def seal(path):
    info=read(path)
    require(info and fingerprint(map(Path,info))==info,str(path))


def check_trace(name,seen):
    out=D/'neon'/name
    data=base64.b64decode((out/'flux.b64').read_bytes().strip(),validate=True)
    response,details=flux(data)
    trace=read(out/'trace.json')
    ident=trace['contexte']
    require(ident and ident not in seen and trace['code']==0,name)
    seen.add(ident)
    require(all(trace[k]==v for k,v in details.items()),name)
    require(trace['modele']=='gemini-4-neon-high' and trace['etapes']==['agent_response','user_input'],name)
    r=trace['resultat']
    require(r['status']=='SUCCESS' and r['num_turns']==1 and r['conversation_id']==ident,name)
    require(response.decode().strip()==(out/'lecture.md').read_text(encoding='utf8').strip(),name)
    packet={'familles':D/'premier-essai.json','familles2':D/'paquets/familles.json'}.get(name,D/'paquets'/f'{name}.json')
    guide='court' if name in ('r2','r3','r4','r6') else name[0]
    query=requete((D/'paquets'/f'{guide}.md').read_bytes(),packet.read_bytes())
    require(sha(json.dumps(query,ensure_ascii=False).encode()+b'\n')==trace['entree'],name)


def check_inputs():
    seen=set()
    for path in ['gel.json','avant-lecture.json']:
        seal(D/path)
    for i,catalogue in enumerate(packets(),1):
        a,b=[read(D/f'paquets/{k}{i}.json') for k in 'cr']
        require(a['catalogue']==catalogue==b['catalogue'],str(i))
        require(a['dilemmes']==(D/f'd{i}.md').read_text(encoding='utf-8-sig'),str(i))
        require(b['hypotheses']==read(D/f'hypotheses-{i}.json'),str(i))
        seal(D/f'sceau-{i}.json')
    for p in (D/'paquets').glob('*.json'):
        require(not re.search(r'\b(?:[A-D][1-5]|P[1-4]|RN|LFI|DLF|LR|PS|PCF)\b|variante_id|theme_id',p.read_text(encoding='utf8')),str(p))
    for name in ['familles','familles2',*[f'{k}{i}' for k in 'cr' for i in range(1,7)]]:
        check_trace(name,seen)
    return len(seen)
