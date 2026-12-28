"""Contrôle des appels, scellement puis supports aveugles sans scores."""
from scripts.v30_gel07 import D,T,L,MODELES,read,verify,sha,encode,save,now
from scripts.v30_lecture05 import flux,requete
from scripts.v30_relecture import _lire
import gzip,json,sys

ORDRE=('AR','GR','AE','GE')
def parse(data):
    s=data.decode('utf8').strip()
    if s.startswith(chr(96)*3) and s.endswith(chr(96)*3):
        s=s.split('\n',1)[1][:-3].strip()
    return _lire(s.encode())

def check(path,g,p,ids):
    name=path.name
    tr=read(path/'trace.json')
    start=read(path/'depart.json')
    b=gzip.decompress((path/'flux.gz').read_bytes())
    raw=(path/'brut.txt').read_bytes()
    guide=(D/f'guides/{g}.md').read_bytes()
    paquet=(D/(p+'.json')).read_bytes()
    assert all(tr[k]==v for k,v in start.items())
    assert tr['debut']>read(D/'gel.json')['utc'] and tr['fin']>=tr['debut']
    assert tr['code']==0 and tr['lot']==name and tr['demande']==MODELES[name[0]]
    assert (tr['flux'],tr['brut'],tr['guide'],tr['paquet'])==tuple(map(sha,(b,raw,guide,paquet)))
    if name.startswith('A'):
        ev=[_lire(l) for l in b.splitlines()]
        assert [e['type'] for e in ev]==['thread.started','turn.started','item.completed','turn.completed']
        assert ev[2]['item']['type']=='agent_message' and ev[2]['item']['text'].encode()==raw
        cid=ev[0]['thread_id']
        assert tr['contextes']==[cid] and tr['usage']==ev[-1]['usage']
        assert tr['options'][-5:]==['--model',MODELES['A'],'--effort','high','-']
        request=guide+b'\n\n'+paquet
    else:
        response,t=flux(b)
        assert response==raw and all(tr[k]==v for k,v in t.items())
        assert t['etapes']==['agent_response','user_input'] and t['modele']==MODELES[name[0]]
        cid=t['contexte']
        r=t['resultat']
        assert r['status']=='SUCCESS' and r['num_turns']==1 and r['conversation_id']==cid
        request=json.dumps(requete(guide,paquet),ensure_ascii=False).encode()+b'\n'
    assert sha(request)==tr['entree']
    for ident in (tr['session'],cid):
        assert ident and ident not in ids
        ids.add(ident)
    return parse(raw)

def stage(controls=False):
    verify()
    ids=set()
    calls={}
    for f in 'AC':
        calls['codage/'+f+'code']=('facteurs','entrees/code'+f)
    for f,lots in L.items():
        for k in lots:
            calls['lectures/'+f+k]=(k[0],'entrees/'+k[1:])
    if controls:
        for f in 'AC':
            for t in T:
                for g in ('lecture','fond'):
                    calls['controles/'+f+g+t]=(g,'supports/'+g+t)
    manifest={'gel':sha((D/'gel.json').read_bytes())}
    data={}
    for path,(g,p) in calls.items():
        for item in ('brut.txt','flux.gz','depart.json','trace.json'):
            k=path+'/'+item
            manifest[k]=sha((D/k).read_bytes())
        if path=='controles/Cfond18':
            tr=read(D/path/'trace.json')
            b=gzip.decompress((D/path/'flux.gz').read_bytes())
            raw,ev=flux(b)
            assert tr['code']==3 and tr['flux']==sha(b) and not raw and not (D/path/'brut.txt').read_bytes()
            assert ev['resultat']['status']=='ERROR' and ev['resultat']['usage']['output_tokens']==0
            assert ev['etapes']==['error_message','user_input'] and ev['contexte'] not in ids
            assert tr['paquet']==sha((D/'supports/fond18.json').read_bytes())
            ids.add(ev['contexte'])
        else:
            data[(D/path).name]=check(D/path,g,p,ids)
    if controls:
        from scripts.v30_complement07 import missing,extract
        for t in T:
            k='Gsuite'+t
            folder='controles/'+k
            for item in ('brut.txt','flux.gz','depart.json','trace.json'):
                manifest[folder+'/'+item]=sha((D/folder/item).read_bytes())
            new=check(D/folder,'fond','supports/suite'+t,ids)
            if t=='18':
                assert (D/'supports/suite18.json').read_bytes()==(D/'supports/fond18.json').read_bytes()
                data['Cfond18']=new
                continue
            original=data['Cfond'+t]
            empty={i for i,v in original['mesures'].items() if missing(v)}
            assert (D/f'supports/suite{t}.json').read_bytes()==extract(t,original)
            assert set(new['mesures'])==empty and not any(missing(v) for v in new['mesures'].values())
            assert not new.get('fiches')
            if t=='06':
                m=new['mesures']['M38']
                assert m.get('w','?')=='?'
                m['w']=original['mesures']['M38']['w']
                m['detail']+=' | Claude, w uniquement. '+original['mesures']['M38']['detail']
            original['mesures'].update(new['mesures'])
        assert {p.parent.name for p in (D/'controles').glob('*/depart.json')}=={
            k.split('/')[1] for k in manifest if k.startswith('controles/')}
    for f,order in L.items():
        times=[read(D/f'lectures/{f}{k}/trace.json') for k in order]
        assert all(a['fin']<=b['debut'] for a,b in zip(times,times[1:]))
    return manifest,data

def seal(controls=False,write=False):
    target=D/('scelles-controles.json' if controls else 'scelles.json')
    m,data=stage(controls)
    if write:
        save(target,encode(dict(utc=now(),sha256=m)))
    assert read(target)['sha256']==m
    return data

def permutation(i):
    # Latin square mélangé, distinct des colonnes de comparaison.
    return dict(zip('wxyz',[('GE','AR','GR','AE')[(i+j)%4] for j in range(4)]))

def extracts(a,b):
    def shorten(s,n):
        return s if len(s)<=n else s[:n+1].rsplit(' ',1)[0][:n]
    n=min(len(a),len(b),300)
    return [shorten(s,n) for s in (a,b)]

def support(data,write=False):
    for j,t in enumerate(T):
        pa=read(D/f'entrees/{t}.json')
        ab={k:data[k+t] for k in ORDRE}
        fiches,rows,pairs={},{},{}
        for f in pa['fiches']:
            fid=f['id']
            fiches[fid]={l:{a:ab[k][fid][a] for a in ('r1','motif_r1')} for l,k in permutation(int(fid[1:])).items()}
            mi=[m['id'] for m in f['mesures'] if m['id'] in pa['cibles']]
            for k,notes in ab.items():
                assert set(notes)=={u['id'] for u in pa['fiches']}
                assert [m['id'] for m in notes[fid]['mesures']]==mi
            for z,mid in enumerate(mi):
                orig={k:notes[fid]['mesures'][z] for k,notes in ab.items()}
                i=int(mid[1:])
                rows[mid]={l:{a:b for a,b in orig[k].items() if a!='proximite'} for l,k in permutation(i).items()}
                for h,family in enumerate('AG'):
                    e=orig[family+'E']
                    ph=e['proximite']
                    rows[mid]['pq'[(i+h)%2]]=ph
                    r=orig[family+'R']['motif']
                    assert 'proximite' not in orig[family+'R']
                    pair=extracts(r,ph['arbitrage']+' '+e['motif'])
                    pairs[mid+str(h+1)]=pair[::-1] if (h+j)%2 else pair
        docs={k:pa[k] for k in ('theme_id','variantes','themes')}
        docs['mesures']=[m for f in pa['fiches'] for m in f['mesures'] if m['id'] in rows]
        for g,obj in [('fond',dict(pieces=pa,fiches=fiches,mesures=rows)),('lecture',dict(pieces=docs,paires=pairs))]:
            p=D/f'supports/{g}{t}.json'
            if write:
                save(p,encode(obj))
            assert p.read_bytes()==encode(obj)

if __name__=='__main__':
    if sys.argv[1:]==['--sceller']:
        support(seal(write=True),write=True)
    elif sys.argv[1:]==['--sceller-controles']:
        support(seal())
        seal(True,True)
    else:
        support(seal())
        seal(True)
