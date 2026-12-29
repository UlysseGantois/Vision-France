"""Relecture locale sans appel aux modèles. Exécuter depuis la racine."""
import base64, json, tomllib, sys, re
from essai import BASE, prepare, contenu, sha, read, flux, PROFILE, MODEL, put

def controle(themes, tours):
    ids=set()
    dirs=set()
    result={}
    profile=tomllib.loads(contenu(PROFILE))
    for theme in themes:
        root=BASE/theme
        for tour in tours:
            for fam in ('codex','neon'):
                seal=prepare(root,tour)
                p=root/'avis'/fam/tour
                t=read(p/'trace.json')
                assert t['contexte'] not in ids and t['repertoire'] not in dirs
                ids.add(t['contexte'])
                dirs.add(t['repertoire'])
                packet=(contenu(root/'paquets'/fam/(tour+'.txt'))+'\n').encode()
                assert sha(packet)==t['paquet']==seal[fam]
                data=base64.b64decode(contenu(p/'flux.b64'),validate=True)
                assert sha(data)==t['evenements_sha256']
                if fam=='neon':
                    raw,meta=flux(data)
                    initial=json.loads(data.splitlines()[0])['init']
                    assert initial['cwd'].replace('\\','/').split('/')[-1]==t['repertoire']
                    assert initial['permission_mode']=='request-review'
                    body=(json.dumps(dict(event='user',message=dict(content=[dict(type='text', text=packet.decode())])),ensure_ascii=False)+'\n').encode()
                    assert all(t[k]==v for k,v in meta.items())
                    assert t['modele']==MODEL and t['resultat']['num_turns']==1 and t['resultat']['status']=='SUCCESS'
                    assert t['etapes']==['agent_response','user_input']
                    assert '--no-server' in t['options'] and '--disable-slash-commands' in t['options']
                else:
                    body=packet
                    ev=[json.loads(line) for line in data.splitlines() if line.strip()]
                    assert [e['type'] for e in ev]==['thread.started','turn.started','item.completed','turn.completed']
                    assert [e['thread_id'] for e in ev if e['type']=='thread.started']==[t['contexte']]
                    assert [e['usage'] for e in ev if e['type']=='turn.completed']==[t['usage']]
                    items=[e['item'] for e in ev if 'item' in e]
                    assert {i['type'] for i in items}<= {'agent_message','reasoning'}
                    raw=[i['text'] for i in items if i['type']=='agent_message'][-1].encode()
                    assert profile['model']==t['modele'] and sha(PROFILE.read_text(encoding='utf8').encode())==t['profil']
                    assert all(k in t['options'] for k in ['--ephemeral','--ignore-user-config','--no-read-memories','--no-subagents','read-only',profile['model'],profile['model_reasoning_effort']])
                assert sha(body)==t['entree'] and sha(raw)==t['sortie']
                assert raw.decode().strip().replace('\r\n','\n')==contenu(p/'lecture.md')
                refs=set(re.findall(r'\bR\d\d\b',raw.decode()))
                heads=set(re.findall(r"(?m)^(?:\| |#### |\* )(?:\*\*)?`?(R\d\d)\b",raw.decode()))
                assert heads==set(seal[fam+'_cle']), (p,heads)
                result[f'{theme}-{tour}-{fam}']=dict(date=t['date'],contexte=t['contexte'],sortie=t['sortie'],repères_non_cités=sorted(set(seal[fam+'_cle'])-refs),inconnus=sorted(refs-set(seal[fam+'_cle'])))
    return result

if __name__=='__main__':
    args=sys.argv[1:]
    if args and args[0]!='figer':
        print(json.dumps(controle([args[0]],args[1]),ensure_ascii=False,indent=2))
    else:
        results=controle(['06','01'],'ABC')
        batches=[[v['date'] for k,v in results.items() if k.startswith(theme+'-'+tour)] for theme in ['06','01'] for tour in 'ABC']
        assert all(max(a)<min(b) for a,b in zip(batches,batches[1:]))
        sc=BASE/'scelles.json'
        files={str(p.relative_to(BASE).as_posix()):sha(p.read_bytes().replace(b'\r\n',b'\n')) for p in sorted(BASE.rglob('*')) if p.is_file() and p!=sc and '__pycache__' not in p.parts}
        obj=dict(avis=results,sha256_lf=files)
        if args==['figer'] and not sc.exists():
            put(sc,obj)
        assert obj==read(sc)
        print(len(results),'contextes distincts,',len(files),'fichiers vérifiés')
