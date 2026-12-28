"""Comparaisons descriptives sur mesures distinctes et sensibilité au codage."""
from scripts.v30_gel07 import D,T,read
from scripts.v30_mesures07 import dist
NAMES=['generique','pluralite','beneficiaire','payeur','refus','temps','perimetre','partage','concurrence','parametre','externe']
FACTORS=NAMES+['pluralite_perimetre','externe_sans_refus']

def flags(code):
    assert len(code)==11 and set(code)<=set('01?')
    d=dict(zip(NAMES,code))
    def both(x,y):
        return '0' if '0' in (x,y) else '?' if '?' in (x,y) else '1'
    d.update(pluralite_perimetre=both(code[1],code[6]),
             externe_sans_refus=both(code[10],{'0':'1','1':'0','?':'?'}[code[4]]))
    return d

def results(labels,q):
    diff=labels[0]!=labels[1]
    if None in q:
        return {'opposes':diff,'eloignes':None}
    a,b=[x[2]>0 for x in q]
    return dict(opposes=diff,eloignes=not diff and dist(*q)>=2,deux=a and b,un=a!=b,
                U_A=a,U_G=b,difficile=diff or a or b or dist(*q)>=2)

def base(data,ms):
    idx=read(D/'entrees/index.json')
    history=read(D.parent/'diagnostic06/statistiques.json')['donnees']
    old=read(D.parent/'diagnostic06/registre.json')['donnees']['occurrences']
    assert set(data['Acode'])==set(idx) and set(data['Ccode'])=={k for k in idx if int(k[1:])%3==0}
    out={}
    for mid,x in idx.items():
        t=x['theme']
        a=data['Acode'][mid]
        c=data['Ccode'].get(mid)
        row=out[mid]=dict(**x,code=a,second=c,facteurs=flags(a[0]),
                          sensibilite=flags((c or a)[0]),editions={})
        for e,z in history['lectures'].items():
            m=x['ancien']
            u=[z[m.split('-')[0]][f]['mesures'][m] for f in 'AG']
            q=[v['quarts'] for v in u]
            labels=[v['etiquette'] for v in u]
            y=results(labels,q)
            if e=='05':
                val=[old.get(f+t+'/'+m,{}).get('editions',{}).get('05') for f in 'AG']
                y.update(reserve=any(v and v['axes'] for v in val),alerte=any(v and v['erreur_corroboree'] for v in val),
                         alerte_A=bool(val[0] and val[0]['erreur_corroboree']),
                         alerte_G=bool(val[1] and val[1]['erreur_corroboree']))
            row['editions'][e]=dict(labels=labels,q=q,issues=y)
        if mid in ms:
            m=ms[mid]
            for g in 'RE':
                u=[m['op'][f+g] for f in 'AG']
                q=[v['q'] for v in u]
                labels=[v['label'] for v in u]
                y=results(labels,q)
                y.update(partage_double=all(m['partage'][g]),partage_simple=any(m['partage'][g]),
                         alerte=any(all(j[f+g]=='E' for j in m['fond']) for f in 'AG'))
                for f in 'AG':
                    y['alerte_'+f]=all(j[f+g]=='E' for j in m['fond'])
                if g=='E':
                    v=m['controle']
                    y.update(retrait=any(v['retrait']),bascule=any(v['bascule']),bascule_A=v['bascule'][0],bascule_G=v['bascule'][1],
                             strict=v['strict'],stable=v['stable'],abus=bool(v['meme_erreur_signalee']))
                if mid=='M38':
                    # Pas de second examen du lien entre w et les autres réponses.
                    from scripts.v30_isolement07 import permutation
                    if permutation(38)['w'][1]==g:
                        y['partage_double']=None
                        if not y['partage_simple']: y['partage_simple']=None
                row['editions'][g]=dict(labels=labels,q=q,issues=y)
    return out

def compare(rows,e,f,y,field='facteurs'):
    groups={'1':[],'0':[],'?':[]}
    for mid,row in rows.items():
        v=row['editions'][e]['issues'].get(y)
        groups[row[field][f] if v is not None else '?'].append((mid,v))
    def rate(k):
        a=groups[k]
        return [sum(bool(v) for _,v in a),len(a)]
    a,b=rate('1'),rate('0')
    delta=round(100*(a[0]/a[1]-b[0]/b[1]),2) if a[1] and b[1] else None
    return dict(exposes=a,absents=b,inconnus=len(groups['?']),ecart=delta,
                atteints=[k for k,v in groups['1'] if v],contre=[k for k,v in groups['1'] if not v])

def contrasts(base):
    out={}
    for e in ('05','R','E'):
        rows={m:r for m,r in base.items() if e in r['editions']}
        issues=next(iter(rows.values()))['editions'][e]['issues']
        groups={k:{m:r for m,r in rows.items() if r['theme']!=k and r['fiche']!=k}
                for k in [*T,*sorted({r['fiche'] for r in rows.values()})]}
        out[e]={}
        for f in FACTORS:
            out[e][f]={}
            for y in issues:
                z=compare(rows,e,f,y)
                z['recodage']=compare(rows,e,f,y,'sensibilite')['ecart']
                z['sans']={k:compare(v,e,f,y)['ecart'] for k,v in groups.items()}
                out[e][f][y]=z
    return out

def differences(base):
    return {f:[k for k,r in base.items() if r['facteurs'][f]!=r['sensibilite'][f]] for f in NAMES}
