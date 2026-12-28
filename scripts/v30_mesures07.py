"""Seuls les champs opérationnels alimentent les masses du diagnostic interne."""
from collections import Counter
from statistics import mean
from scripts.v30_format05 import _mesure
from scripts.v30_quarts03 import MASSES,calculer
from scripts.v30_masses import _hamilton
from scripts.v30_gel07 import read,D,T
from scripts.v30_isolement07 import ORDRE,permutation

def avg(arr):
    return round(mean(arr),5) if arr else None

def dist(a,b):
    return sum(abs(x-y) for x,y in zip(a,b,strict=True))/2

def matrix(rows):
    n=len(rows)
    a,b=Counter(x for x,y in rows),Counter(y for x,y in rows)
    hit=sum(x==y for x,y in rows)
    chance=sum(a[x]*b[x] for x in a)
    return dict(inclus=n,accords=hit,accord=round(hit/n,5) if n else None,
                kappa=round((hit*n-chance)/(n*n-chance),6) if n*n!=chance else None,
                matrice=dict(sorted(Counter(f'{x} → {y}' for x,y in rows).items())))

def operational(m,src,packet):
    m={k:v for k,v in m.items() if k!='proximite'}
    vs={v['id']:v for v in packet['variantes']}
    themes={v['id'] for v in packet['themes']}-{packet['theme_id']}
    err=None
    try:
        _,trace=_mesure(m,src,vs,themes,1)
        reviews=trace['motifs_revue']
    except (ValueError,TypeError,KeyError,IndexError,AttributeError) as e:
        err=str(e)
        reviews=['format']
    if m.get('etiquette') in ('F3-L','F3-P') and not m['decisions']:
        return dict(label=m['etiquette'],q=None,format=err,revue=reviews)
    assert not m['conflit_f1']
    rows=m['decisions']
    assert [r['numero'] for r in rows]==list(range(1,len(rows)+1))
    c=calculer([r['destination'] for r in rows],list(vs))
    q=list(c['masses_apres'].values())
    return dict(q=q,label=MASSES[q.index(max(q))],parts=c['parts'],format=err,revue=reviews,
                r5=m['voie_r5'],instrument=m['instrument'],nb=len(rows),
                renvois=[d.get('theme_cible') for d in rows if 'F1' in d['destination']])

def proof(p,src,packet):
    vs={v['id']:v for v in packet['variantes']}
    opts=set(vs)|{t['id'] for t in packet['themes']}- {packet['theme_id']}|{'aucun','insuffisant'}
    missing=[]
    used=set()
    for k in ('direct','admis','alternative'):
        a=p[k]
        assert a and len(a)==len(set(a)) and set(a)<=opts
        used.update(a)
    def cite(s):
        return bool(s.strip()) and any(s in src[k] for k in ('intitule','precision'))
    if not cite(p['citation']): missing.append('citation')
    if set(p['appuis'])!=used&set(vs): missing.append('périmètre appuis')
    for v,s in p['appuis'].items():
        if v not in vs or not s.strip() or not any(s in doc for doc in [vs[v]['vision_directrice']]+[
                mech[k] for mech in vs[v]['mecanismes_concrets'] for k in ('nom','description')]):
            missing.append(v)
    for h in p['hypotheses']:
        if not cite(h['citation']) or not all(h.get(k) for k in ('saut','concurrente','refutation','retrait')):
            missing.append('hypothèse')
    if not p['hypotheses'] and any(set(p[k])!=set(p['direct']) for k in ('admis','alternative')):
        missing.append('hypothèse non documentée')
    return missing

def alignment(ph,vs,judges,err):
    pair={}
    for s in ('direct','admis','alternative'):
        a,b=[set(p[s]) for p in ph]
        if a==b and len(a)==1 and a<=vs:
            pair[s]='unique'
        elif len(a)>1 or len(b)>1:
            pair[s]='multiple'
        elif a==b and a<= {'aucun','insuffisant'}:
            pair[s]='abstention'
        elif a==b: pair[s]='renvoi'
        else: pair[s]='distinct'
    direct=pair['direct']=='unique'
    ok=direct and not any(err) and all(j['commun']=='D' and j['p']==j['q']=='V' for j in judges)
    def changed(p,s):
        return set(p[s])!=set(p['direct'])
    return dict(**pair,strict=ok,stable=ok and not any(changed(p,s) for p in ph for s in ['admis','alternative']),
                retrait=[changed(p,'admis') for p in ph],
                bascule=[any(changed(p,s) for s in ['admis','alternative']) for p in ph],
                infere=[bool(p['hypotheses']) for p in ph],preuves=err,avis=[j['commun'] for j in judges],
                abus=[any(j[x]=='E' for x in 'pq') for j in judges])

def outcome(a,b):
    if '?' in (a,b): return '?'
    assert all(len(s)==4 and set(s)<=set('01') for s in [a,b])
    return {(True,False):'R',(False,True):'E',(True,True):'=',(False,False):'0'}[a=='1110',b=='1110']

def reading(x,rev):
    a,b,lis,guess,why=x
    def code(k):
        return ('ER' if rev else 'RE')['GD'.index(k)] if k in ('G','D') else k
    if rev: a,b=b,a
    return dict(R=a,E=b,utile=outcome(a,b),clair=code(lis),devine=code(guess),motif=why)

def opinion(j,i):
    key=permutation(i)
    return {k:j[l] for l,k in key.items()}

def shared(j,i,g):
    vals={l for l,k in permutation(i).items() if k[1]==g}
    return any(set(pair)==vals for pair in j['partage'])

def build(data):
    idx=read(D/'entrees/index.json')
    ms,fs={},{}
    for jt,t in enumerate(T):
        p=read(D/f'entrees/{t}.json')
        jud=[data[f+'fond'+t] for f in 'AC']
        for j in jud:
            assert set(j['mesures'])==set(p['cibles']) and set(j['fiches'])=={f['id'] for f in p['fiches']}
        for f in p['fiches']:
            fid=f['id']
            answers={k:data[k+t][fid] for k in ORDRE}
            targets=[x for x in f['mesures'] if x['id'] in p['cibles']]
            full=len(targets)==len(f['mesures'])
            for n,src in enumerate(targets):
                mid=src['id']
                i=int(mid[1:])
                j=[a['mesures'][mid] for a in jud]
                m={k:a['mesures'][n] for k,a in answers.items()}
                assert all(x['id']==mid for x in m.values())
                op={k:operational(a,src,p) for k,a in m.items()}
                ph=[m[k]['proximite'] for k in ('AE','GE')]
                ev=alignment(ph,{v['id'] for v in p['variantes']},j,[proof(h,src,p) for h in ph])
                ev['par_lecteur']={f:[u['pq'[(i+h)%2]] for u in j] for h,f in enumerate('AG')}
                ev['meme_erreur_signalee']=[f for f,avis in ev['par_lecteur'].items() if avis==['E','E']]
                ev['rapprochement_admis_controle']=(ev['admis']=='unique' and not any(ev['preuves'])
                    and all(u['commun'] in ('I','D') and u['p']==u['q']=='V' for u in j))
                source2='Gemini' if t=='18' or mid in ('M09','M11','M12','M15','M19','M38','M43','M44','M45') else 'Claude'
                ms[mid]=dict(**idx[mid],titre=src['intitule'],op=op,proximites=ph,controle=ev,
                    second=source2,limite={'M08':'fin des hypothèses q tronquée','M38':'w Claude, reste Gemini, partage avec w non vérifiable'}.get(mid),
                    fond=[opinion(u,i) for u in j],partage={g:[shared(u,i,g) for u in j] for g in 'RE'},
                    motifs=[dict(motif=u['motif'],detail=u['detail']) for u in j],
                    lecture={c:{a:reading(data[c+'lecture'+t][mid+str(h+1)],(h+jt)%2)
                                for h,a in enumerate('AG')} for c in 'AC'})
            j=[a['fiches'][fid] for a in jud]
            for a in answers.values():
                assert a['r1'] in ('indetermine','non_transferable') and type(a['niveau2']) is bool
            fs[fid]=dict(theme=t,second='Gemini' if t=='18' else 'Claude',complet=full,cibles=[x['id'] for x in targets],total=len(f['mesures']),
                         avis=[opinion(u,int(fid[1:])) for u in j],strict=[u['strict'] for u in j],motifs=[u['motif'] for u in j],
                         reponses={k:{a:b for a,b in v.items() if a!='mesures'} for k,v in answers.items()})
            if full:
                fs[fid]['masses']={k:aggregate([ms[x['id']]['op'][k]['q'] for x in targets],len(f['mesures'])) for k in ORDRE}
    assert len(ms)==27 and len(fs)==18
    return ms,fs

def aggregate(rows,total):
    if not rows or len(rows)!=total or any(q is None for q in rows):
        raise ValueError('fiche incomplète ou exclue')
    return _hamilton([sum(x) for x in zip(*rows,strict=True)],100)

PAIRS={'R':('AR','GR'),'E':('AE','GE'),'Codex':('AR','AE'),'Gemini':('GR','GE')}
def measures(ms):
    out={}
    for g,(a,b) in PAIRS.items():
        rows=[m['op'] for m in ms]
        pairs=[(r[a]['q'],r[b]['q']) for r in rows if r[a]['q'] and r[b]['q']]
        out[g]=dict(attendus=len(ms),**{k:matrix([(r[a][k],r[b][k]) for r in rows]) for k in ('label','r5','instrument','nb')},
                    distances_incluses=len(pairs),distance=avg([25*dist(x,y) for x,y in pairs]),
                    delta_moyen=[avg([25*(y[i]-x[i]) for x,y in pairs]) for i in range(4)],
                    couvert=dict(Counter('hausse' if y[0]>x[0] else 'baisse' if y[0]<x[0] else '=' for x,y in pairs)))
    for c in 'AC':
        out['juge_'+c]={}
        for f in ['A','G','AG']:
            rows=[m['lecture'][c][k] for m in ms for k in f]
            out['juge_'+c][f]=dict(attendus=len(rows),**{k:dict(Counter(r[k] for r in rows)) for k in ('utile','clair','devine')},
                criteres={k:[sum(r[k][i]=='1' for r in rows if '?' not in r[k]) for i in range(4)] for k in 'RE'})
    for k in ORDRE:
        out[k]=dict(erreurs_double=sum(all(j[k]=='E' for j in m['fond']) for m in ms),
                    erreurs_simple=sum(any(j[k]=='E' for j in m['fond']) for m in ms),
                    format=[m['ancien'] for m in ms if m['op'][k]['format']])
    out['philosophie']={k:dict(Counter(str(m['controle'][k]) for m in ms)) for k in ('direct','admis','alternative','strict','stable','rapprochement_admis_controle')}
    return out

def cards(fs):
    out={}
    for g,(a,b) in PAIRS.items():
        masses=[v['masses'] for v in fs if v['complet']]
        rows=[u['reponses'] for u in fs]
        out[g]=dict(attendus=len(fs),**{k:matrix([(r[a][k],r[b][k]) for r in rows]) for k in ('r1','niveau2')},
                    mae=avg([dist(x[a],x[b]) for x in masses]),inclus=len(masses),
                    exclusions_partielles=len(fs)-len(masses))
    return out

def summaries(ms,fs):
    sets={'ensemble':list(ms.values())}
    for t in T: sets[t]=[m for m in ms.values() if m['theme']==t]
    for g in ['identique','temoin','couvert','piste','ecart']:
        sets[g]=[m for m in ms.values() if g in m['groupes']]
    sets['priorite']=[m for m in ms.values() if 'temoin' not in m['groupes']]
    for judge in ('Claude','Gemini'):
        sets['controle_'+judge]=[m for m in ms.values() if m['second']==judge]
    sets['controle_entier']=[m for m in ms.values() if not m['limite']]
    sets['sans_inference']=[m for m in ms.values() if not any(m['controle']['infere'])]
    sets['avec_inference']=[m for m in ms.values() if any(m['controle']['infere'])]
    sets['format_commun']=[m for m in ms.values() if not any(r['format'] for r in m['op'].values())]
    for fid in fs: sets['sans_'+fid]=[m for m in ms.values() if m['fiche']!=fid]
    return dict(mesures={k:measures(v) for k,v in sets.items()},tri_exploratoire=screen(ms),
                fiches={k:cards([f for fid,f in fs.items() if (k not in T or f['theme']==k) and k!='sans_'+fid])
                        for k in ['ensemble',*T,*['sans_'+fid for fid in fs]]})

def screen(ms):
    out={}
    for g in 'RE':
        errors={mid for mid,m in ms.items() if any(all(j[f+g]=='E' for j in m['fond']) for f in 'AG')}
        for fields in (['label'],['q'],['q','nb','instrument','r5']):
            selected={mid for mid,m in ms.items() if any(m['op']['A'+g][a]!=m['op']['G'+g][a] for a in fields)}
            out[g+'_'+'_'.join(fields)]=dict(revue=sorted(selected),alertes_manquees=sorted(errors-selected))
    out['direct_sans_issue_commune']=[i for i,m in ms.items() if m['controle']['direct'] in ('distinct','multiple')]
    out['retrait_inference']=[i for i,m in ms.items() if any(m['controle']['retrait'])]
    out['accord_avec_quatre_avis_favorables']=[i for i,m in ms.items()
        if m['controle']['direct'] in ('unique','renvoi','abstention')
        and all(x==['V','V'] for x in m['controle']['par_lecteur'].values())]
    return out
