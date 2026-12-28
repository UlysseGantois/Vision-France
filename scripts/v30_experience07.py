"""Rejeu local sans appel de modèle, accès réseau ou écriture dans les arbitrages."""
from collections import Counter
import argparse, json
from scripts.v30_gel07 import D,read,T
from scripts.v30_isolement07 import seal,support,ORDRE
from scripts.v30_mesures07 import summaries,build,dist,PAIRS
from scripts.v30_facteurs07 import base,contrasts,differences

FILES={'mesures','fiches','statistiques','facteurs','contrastes','obligations','provenance'}

def obligations(ms,fs):
    out={}
    for fid,f in fs.items():
        d=out[fid]={'candidatures':{k:v['motif_n2'] for k,v in f['reponses'].items() if v['niveau2']},
                    'mesures':{},'ecarts':{},'tiers':[]}
        for g,(a,b) in PAIRS.items():
            d['ecarts'][g]=[key for key in ('r1','niveau2') if f['reponses'][a][key]!=f['reponses'][b][key]]
            if d['ecarts'][g]: d['tiers'].append(g)
            if f['complet'] and f['masses'][a]!=f['masses'][b]:
                d['ecarts'][g].append('masses')
        if d['candidatures']:
            d['tiers'].append('contrôler chaque règle et soumettre les litiges même en cas de double oui')
        for mid in f['cibles']:
            m=ms[mid]
            v=m['op']
            detail={g:[key for key in ('label','q','parts','r5','renvois','instrument','nb')
                       if v[a].get(key)!=v[b].get(key)] for g,(a,b) in PAIRS.items()}
            d['mesures'][mid]=dict(ecarts=detail,revues={k:u['revue'] for k,u in v.items() if u['revue']},
                                    avis=m['fond'],proximite=m['controle'])
            for k,u in v.items():
                if u['label'].startswith('F3'): d['tiers'].append([mid,k,'F3'])
    return dict(historique='../diagnostic06/obligations.json',
        regle='Revue intégrale des écarts. Tiers aveugle indépendant puis validation humaine pour tout litige F3, R1 ou candidature, même sous deux oui. Aucun lecteur ne tranche son propre cas. Les comparaisons entre guides sont des sensibilités, sans arbitrage officiel. Aucun dossier soldé.',
        fiches=out)

def provenance():
    events=[]
    usage={}
    for folder in ('codage','lectures','controles'):
        for p in sorted((D/folder).glob('*/trace.json')):
            t=read(p)
            events.extend([(t['debut'],1),(t['fin'],-1)])
            usage[t['lot']]=t['usage'] if 'usage' in t else t['resultat']['usage']
            if folder=='controles':
                assert t['debut']>=read(D/'scelles.json')['utc']
    n=peak=0
    for _,x in sorted(events):
        n+=x
        peak=max(n,peak)
    assert peak<=2 and n==0
    return dict(simultanes=peak,compteurs_fournisseurs=usage)

def objects():
    support(seal())
    data=seal(True)
    ms,fs=build(data)
    rows=base(data,ms)
    return dict(mesures=ms,fiches=fs,statistiques=summaries(ms,fs),
        facteurs=dict(lignes=rows,divergences=differences(rows)),contrastes=contrasts(rows),
        obligations=obligations(ms,fs),provenance=provenance())

def render(name,data,verify=True):
    if name not in FILES:
        raise ValueError('sortie interdite')
    p=D/f'{name}.json'
    obj=dict(version='07',usage='diagnostic interne',publication=False,go_v3_1=False,transfert=False,donnees=data)
    raw=(json.dumps(obj,ensure_ascii=False,allow_nan=False,sort_keys=True,indent=2)+'\n').encode()
    if verify:
        if p.read_bytes()!=raw:
            raise ValueError('rejeu divergent '+name)
    else:
        tmp=p.with_suffix('.json.tmp')
        tmp.write_bytes(raw)
        if read(tmp)!=obj: raise ValueError('écriture incomplète')
        tmp.replace(p)

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verifier',action='store_true')
    args=parser.parse_args()
    if not __debug__: raise RuntimeError('contrôles Python requis')
    data=objects()
    assert set(data)==FILES
    for k,v in data.items(): render(k,v,args.verifier)
    from scripts.v30_tableaux07 import make
    make(args.verifier)
    print('V3-0.7 · usage interne uniquement · décisions humaines ouvertes · V3-1 fermé')

if __name__=='__main__': main()
