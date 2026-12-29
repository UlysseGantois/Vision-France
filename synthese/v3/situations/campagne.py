"""Depuis la racine, uv run --no-sync python synthese/v3/situations/campagne.py 06 B [collecter]."""
from pathlib import Path
import random, re, sys, json, concurrent.futures
D = Path(__file__).resolve().parent
sys.path.insert(0,str(D.parent/'pilote/essai31c'))
import essai
from essai import read, put, sha, contenu

def root(n):
    return D/next(t['id'] for t in read('themes/taxonomy.json')['themes'] if t['numero']==int(n))

def fixe(p, obj, create):
    if create and not p.exists():
        put(p,obj)
    if (read(p) if p.suffix=='.json' else contenu(p)) != obj:
        raise ValueError(f'Pièce différente {p}')

def prepare(n,lot,create=False,complement=False):
    if not __debug__:
        raise RuntimeError("Réactiver les assertions")
    r=root(n)
    if complement:
        assert lot=='C'
        r=r/'complement'
    a,b=contenu(D.parent/'GRILLE_PHILOSOPHIES.md').split('## A · Découverte')[1].split('## B · Confrontation')
    pilot=n in ('06','01')
    if lot=='A':
        assert not pilot
        intro=a.strip()+'\n\n'+contenu(r/'faits.txt')
        cards=[]
    else:
        assert lot in ('B','C')
        cases=contenu(r/'cas.txt')
        titles=re.findall(r'^(I{1,3})\. ',cases,re.M)
        assert titles and titles==['I','II','III'][:len(titles)]
        if len(titles)==3:
            assert contenu(r/'motif-troisieme.txt')
        intro=contenu(D.parent/'GRILLE_SITUATIONS.md')+'\n\n'+cases
        if not pilot:
            intro=b.strip()+'\n\n'+contenu(r/'faits.txt')+'\n\n'+intro
            intro+='\n\nRéponse concise, environ 850 mots au total. Regrouper dans une ligne par carte le retrait, la meilleure reconstruction et les conduites dans les deux cas, en citant le repère exact. Détailler surtout les différences qui changent la décision.'
            if len(titles)!=2:
                intro=intro.replace('dans les deux cas','dans chaque situation fournie')
        if lot=='C':
            intro+='\n\nObjections à éprouver\n'+contenu(r/'objections.txt')
        cards=contenu(r/'cartes.txt').splitlines()
        assert len(cards)==len(set(cards))>=4
        intro+='\n\nCartes'
    assert not re.search(r'https?:|M\d\d|P[1-4]\b|partisan|variante|V3|catalogue|\.json|Codex|Gemini|Neon',intro+''.join(cards),re.I)
    seal={'fond':sha(json.dumps([intro,cards],ensure_ascii=False).encode())}
    for fam,letter in [('codex','K'),('neon','T')]:
        ids=[letter+str(i+1) for i in range(len(cards))]
        rng=random.Random(n+lot+fam)
        rng.shuffle(ids)
        rows=[f'{k} · {v}' for k,v in zip(ids,cards)]
        rng.shuffle(rows)
        msg='\n'.join([intro,*rows])
        fixe(r/'paquets'/fam/(lot+'.txt'),msg,create)
        seal[fam]=sha((msg+'\n').encode())
        seal[fam+'_cle']=ids
    fixe(r/'paquets'/(lot+'.json'),seal,create)
    return seal

def prerequisite(n,lot):
    # La correction d’une entrée après une lecture exige une reprise séparée.
    r=root(n)
    if lot=='C' or (lot=='B' and n not in ('06','01')):
        previous='B' if lot=='C' else 'A'
        seal=prepare(n,previous)
        for fam in ('codex','neon'):
            t=read(r/'avis'/fam/previous/'trace.json')
            assert t['paquet']==seal[fam]
    if n=='01':
        for fam in ('codex','neon'):
            assert read(root('06')/'avis'/fam/'B/trace.json')['paquet']==prepare('06','B')[fam]

if __name__=='__main__':
    n,lot,*mode=sys.argv[1:]
    complement=lot=='complement'
    if complement:
        lot='C'
    r=root(n)
    essai.ROOT=r/'complement' if complement else r
    print(prepare(n,lot,True,complement),flush=True)
    if mode:
        assert mode[0]=='collecter'
        prerequisite(n,lot)
        with concurrent.futures.ThreadPoolExecutor(2) as pool:
            list(pool.map(lambda f:essai.run(f,lot),mode[1:] or ['codex','neon']))
