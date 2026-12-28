"""Reprise purement technique des seuls contrôles vides après troncature."""
import sys,json
from scripts.v30_appels07 import run,save,D
from scripts.v30_gel07 import read,verify
from scripts.v30_isolement07 import check

def missing(v):
    return all(v[k]=='?' for k in ('commun','p','q','x','y','z')) and 'tronqu' in (v['motif']+v['detail']).lower()

def extract(t,initial):
    source=read(D/f'supports/fond{t}.json')
    ids=[k for k,v in initial['mesures'].items() if missing(v)]
    assert ids and set(initial['mesures'])==set(source['mesures'])
    source['mesures']={k:v for k,v in source['mesures'].items() if k in ids}
    for k in ids:
        if initial['mesures'][k]['w']!='?':
            assert k=='M38'
            del source['mesures'][k]['w']
    source['fiches']={}
    source['pieces']['cibles']=list(source['mesures'])
    return json.dumps(source,ensure_ascii=False,separators=(',',':')).encode()

if __name__=='__main__':
    verify()
    for t in sys.argv[1:]:
        assert t in ('01','06','18')
        if t=='18':
            p=D/'controles/Cfond18'
            assert read(p/'trace.json')['code']==3 and not (p/'brut.txt').read_bytes()
            b=(D/'supports/fond18.json').read_bytes()
        else:
            v=check(D/f'controles/Cfond{t}','fond','supports/fond'+t,set())
            b=extract(t,v)
        save(D/f'supports/suite{t}.json',b)
        run('Gsuite'+t,'G',(D/'guides/fond.md').read_bytes(),b,'controles')
