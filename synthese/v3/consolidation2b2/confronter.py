"""Préparation et contrôle hors ligne. Appel explicite uniquement, sur paquet figé."""
import base64
import sys
import json
from pathlib import Path
from itertools import combinations

ROOT = Path('synthese/v3/consolidation2b2')
sys.path[:0] = [str(Path.cwd()), str(ROOT.parent/'conception2b')]
import lecture
from scripts.v30_paquets08 import read, put, sha, fingerprint, unique
from scripts.v30_lecture05 import flux
from rejeu import entree, preuves

ORDRES = {'codex': ('251043', 'Lin Sauge Tulipe Coquelicot Iris Genêt'),
          'neon': ('430512', 'Houx Sapin Érable Chêne Mélèze Orme')}
PAIRES = {(0,4),(1,4),(2,4),(3,4),(4,5),(1,2)}
PHASES = ('aller','retour')

def fixer(path, obj, creer):
    if creer and not path.exists():
        put(path, obj)
    assert (read(path) if path.suffix=='.json' else path.read_text(encoding='utf8').strip()) == obj

def paquet(tour, creer=False):
    assert tour in PHASES
    grille=(ROOT.parent/'GRILLE_V3-1.md').read_text(encoding='utf8').strip()
    intro,*cartes,cas=(ROOT/'commun.txt').read_text(encoding='utf8').strip().split('\n@\n')
    assert len(set(cartes))==6 and all(all(x.count(k+'. ')==1 for k in ('Objet et choix','Moyens','Charge','Limite')) for x in cartes)
    if tour=='retour':
        controle('aller')
        cas+='\n'+(ROOT/'objections.txt').read_text(encoding='utf8').strip()
    seals,cles={},{}
    for f,(order,noms) in ORDRES.items():
        noms=noms.split()
        if tour=='retour':
            order=order[3:]+order[:3]
            noms=noms[2:]+noms[:2]
        ids=dict(zip(map(int,order),noms,strict=True))
        cles[f]=[ids[i] for i in range(6)]
        pairs=[(ids[a],ids[b]) for a,b in combinations(ids,2) if tuple(sorted((a,b))) in PAIRES]
        texte='\n\n'.join([grille,intro]+[ids[i]+' · '+cartes[i] for i in ids]+[cas,
            'Paires demandées uniquement — '+', '.join(a+' / '+b for a,b in pairs)+'.'])
        p=ROOT/'paquets'/f/(tour+'.txt')
        fixer(p,texte,creer)
        seals[f]=sha((texte+'\n').encode())
    fixer(ROOT/'paquets'/(tour+'.json'),seals,creer)
    return cles

def controle(tour,creer=False):
    cles=paquet(tour)
    pieces=[]
    contexts=set()
    for f,ids in cles.items():
        p=ROOT/'avis'/f/tour
        trace=read(p/'trace.json')
        assert trace['contexte'] and trace['contexte'] not in contexts
        contexts.add(trace['contexte'])
        entree(trace,(ROOT/'paquets'/f/(tour+'.txt')).read_text(encoding='utf8'),f)
        stream=base64.b64decode((p/'flux.b64').read_text().strip(),validate=True)
        assert sha(stream)==trace['evenements_sha256']
        if f=='neon':
            raw,m=flux(stream)
            assert all(m[k]==trace[k] for k in m) and m['modele']=='gemini-4-neon-high'
            assert m['etapes']==['agent_response','user_input'] and m['resultat']['status']=='SUCCESS'
        else:
            events=[json.loads(line) for line in stream.splitlines() if line.strip()]
            assert [e['thread_id'] for e in events if e['type']=='thread.started']==[trace['contexte']]
            assert [e['usage'] for e in events if e['type']=='turn.completed']==[trace['usage']]
            assert trace['profil']==sha(lecture.PROFILE.read_text(encoding='utf8').encode())
            assert trace['modele']=='gpt-6.3-astra' and '--ephemeral' in trace['options']
            items=[e['item'] for e in events if 'item' in e]
            assert all(i['type'] in ('agent_message','reasoning') for i in items)
            raw=[i['text'] for i in items if i['type']=='agent_message'][-1].encode()
        assert sha(raw)==trace['sortie'] and raw.decode().strip()==(p/'lecture.md').read_text(encoding='utf8').strip()
        avis=json.loads(raw,object_pairs_hook=unique)
        assert sorted(c['code'] for c in avis['cartes'])==sorted(ids)
        assert sorted(tuple(sorted(ids.index(code) for code in ligne['codes'])) for ligne in avis['paires'])==sorted(PAIRES)
        preuves(avis['cartes']+avis['paires'],ids)
        pieces.extend(p.iterdir())
    fixer(ROOT/'avis'/(tour+'.json'),fingerprint(pieces),creer)
    return contexts

if __name__=='__main__':
    if not __debug__: raise RuntimeError("Assertions requises")
    action,*args=sys.argv[1:]
    if action!='ouvrir':
        tour,*famille=args
    if action=='preparer':
        paquet(tour,True)
    elif action=='recueillir':
        paquet(tour)
        lecture.ROOT=ROOT
        lecture.run(famille[0],tour)
    elif action=='sceller':
        controle(tour,True)
    elif action=='ouvrir':
        assert len(controle('aller')|controle('retour'))==4
        fixer(ROOT/'cles.json',{t:paquet(t) for t in PHASES},True)
    else:
        raise ValueError(action)
