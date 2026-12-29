"""Vérification locale sans réseau. Aucun appel de modèle."""
import sys, base64, itertools, re
from pathlib import Path
from lecture import prepare, read, sha, json, put
from scripts.v30_lecture05 import flux
from scripts.v30_paquets08 import fingerprint

def parse(raw):
    return json.loads(raw[raw.index('{'):raw.rindex('}')+1])

def entree(meta,msg,f):
    body=msg.encode() if f=='codex' else (json.dumps(dict(event='user',message=dict(content=[dict(type='text', text=msg)])),ensure_ascii=False)+'\n').encode()
    assert sha(body)==meta['entree'] and sha(msg.encode())==meta['paquet']

def controle(root):
    seen=set()
    for tour in ['aller','retour']:
        seals=prepare(root,tour)
        for f in ['neon','codex']:
            p=root/'avis'/f/tour
            meta=read(p/'trace.json')
            assert meta['contexte'] not in seen
            seen.add(meta['contexte'])
            assert meta['paquet']==seals[f]
            msg=(root/'paquets'/f/(tour+'.txt')).read_text(encoding='utf8')
            entree(meta,msg,f)
            try: entree(dict(meta,entree='0'*64),msg,f)
            except AssertionError: pass
            else: raise ValueError('Trace altérée acceptée')
            stream=base64.b64decode((p/'flux.b64').read_text().strip(),validate=True)
            assert sha(stream)==meta['evenements_sha256']
            if f=='neon':
                raw,m=flux(stream)
                assert m['etapes']==['agent_response','user_input'] and m['modele']=='gemini-4-neon-high'
                assert m['resultat']['status']=='SUCCESS' and m['contexte']==meta['contexte']
            else:
                events=[json.loads(line) for line in stream.splitlines() if line.strip()]
                assert [e['thread_id'] for e in events if e['type']=='thread.started']==[meta['contexte']]
                assert meta['profil']==sha(Path('.codex/agents/evaluateur-aveugle.toml').read_text(encoding='utf8').encode())
                items=[e['item'] for e in events if 'item' in e]
                assert all(i['type'] in ('agent_message','reasoning') for i in items)
                assert meta['modele']=='gpt-6.3-astra' and '--ephemeral' in meta['options']
                raw=[i['text'] for i in items if i['type']=='agent_message'][-1].encode()
            assert sha(raw)==meta['sortie']
            assert raw.decode().strip()==(p/'lecture.md').read_text(encoding='utf8').strip()
            data=parse(raw.decode())
            keys=seals[f+'_cle']
            assert sorted(x['code'] for x in data['cartes'])==sorted(keys)
            pairs=[tuple(sorted(x['codes'])) for x in data['paires']]
            assert sorted(pairs)==list(itertools.combinations(sorted(keys),2)),pairs
            assert all(x['preuves'] for x in data['cartes']+data['paires'])
            print(root.name,tour,f,len(keys),len(pairs))
    return seen

def reference():
    source=Path('synthese')
    scenario=read(source/'scenarios-globaux.json')['programmes']
    assert len(scenario)==4 and all(len({x['theme_id'] for x in p['choix']})==len(p['choix'])==18 for p in scenario)
    keys=['choix','conditions_suspensives','corrections_appliquees','budget','simulation','calendrier']
    return dict(pieces=fingerprint([source/x for x in ['v3/baseline_ref.json','matrice-dependances.json','registre-dependances.json','modele-macro.json','ventilation-programmes.json','scenarios-globaux.json']]+list(Path('themes').glob('*/manifest.json'))),
        programmes={p['id']:{k:sha(json.dumps(p[k],sort_keys=True).encode()) for k in keys} for p in scenario})

if __name__=='__main__':
    if not __debug__: raise RuntimeError("Activer les assertions")
    base=Path('synthese/v3/pilote')
    roots=[base/'retraites31b',base/'energie31b']
    assert not controle(roots[0]).intersection(controle(roots[1]))
    assert read(roots[0]/'reference.json')==reference()
    from table import index
    for root in roots:
        assert (root/'comparaison.md').read_text(encoding='utf8')==index(root)
        assert all(x['choix'] is None for x in read(root/'arbitrages.json'))
        qa=read(root/'recette.json')
        assert {s['width'] for s in qa['ecrans']}=={320,390,1440}
        assert not any(s['erreurs'] for s in qa['ecrans'])
        for k,digest in qa['sha256'].items():
            b=(root/k).read_bytes()
            lf=b.replace(b'\r\n',b'\n')
            assert digest in (sha(lf),sha(lf.replace(b'\n',b'\r\n')))
        sc=root/'scelles.json'
        files=[p for p in root.rglob('*') if p.is_file() and p!=sc and '__pycache__' not in p.parts]
        assert read(sc)==fingerprint(files)
    print('Référence, empreintes et huit lectures intactes.')
