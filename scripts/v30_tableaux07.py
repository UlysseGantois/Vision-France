"""Annexes de lecture calculées à partir des sorties internes vérifiées."""
from scripts.v30_gel07 import D,read,T
from scripts.v30_mesures07 import dist,PAIRS
from scripts.v30_facteurs07 import FACTORS
from collections import Counter

def table(head,rows):
    return '\n'.join(['| '+' | '.join(str(x).replace('|','/').replace('\n',' ') for x in line)+' |' for line in [head,['---']*len(head),*rows]])+'\n'

def fraction(a):
    return f'{a[0]}/{a[1]}'

def fmt(v):
    return '—' if v is None else str(round(v,2)).replace('.',',')

def annex(rows,cs):
    doc=['# Table des déterminants','[Retour à l’analyse](determinants.md). La première fraction compte les cas atteints parmi les exposés, la seconde parmi les absents. ? regroupe facteur ou résultat inconnu. Δ est la différence en points de pourcentage. Δ bis substitue le second codage sur les vingt mesures prévues. Les colonnes de retrait montrent les extrêmes après exclusion d’une fiche puis d’un thème. Un tiret signifie que l’écart est incalculable. Les identifiants illustrent respectivement un cas atteint et un cas non atteint parmi les exposés. Le détail intégral, y compris les inconnues, est dans [contrastes.json](contrastes.json).',
    'La difficulté composite exploratoire réunit toute part F2, toute opposition de dominantes et toute distance de 50 points ou plus à dominante commune. Les lignes alerte concernent au moins une réponse contestée par les deux contrôles. Une erreur commune aux lecteurs exige en plus un même raisonnement signalé dans la paire. Les séries ne sont pas cumulées.']
    for e,tab in cs.items():
        doc.append('## '+{'05':'Historique .05 · 60 mesures','R':'Référence · 27 mesures','E':'Expérience · 27 mesures'}[e])
        for y in next(iter(tab.values())):
            doc.append('### '+y)
            lines=[]
            for f in FACTORS:
                d=tab[f][y]
                def span(key):
                    values=[v for k,v in d['sans'].items() if k.startswith('F')==key and v is not None]
                    return ' à '.join(map(fmt,[min(values),max(values)])) if values else '—'
                lines.append([f,fraction(d['exposes']),fraction(d['absents']),d['inconnus'],fmt(d['ecart']),
                              fmt(d['recodage']),span(True),span(False),next(iter(d['atteints']),'—'),next(iter(d['contre']),'—')])
            doc.append(table(['Signe','Oui','Non','?','Δ','Δ bis','Fiche','Thème','Cas','Contre'],lines))
    return '\n\n'.join(doc).rstrip()+'\n'

def display(m):
    return ''.join(map(str,m['q'])) if m['q'] else m['label']

def detail(ms,fs,rows):
    lines=[]
    variants={}
    for t in T:
        for i,v in enumerate(read(D/f'entrees/{t}.json')['variantes']):
            variants[v['id']]=t+chr(65+i)
    def show(s):
        return '+'.join(variants.get(x,x.split('-')[0] if x[:2].isdigit() else {'aucun':'∅','insuffisant':'?'}.get(x,x)) for x in s)
    for k,m in ms.items():
        g=m['groupes']
        old=rows[k]['editions']
        def before(e):
            return '/'.join({'couvert':'C','HS_etabli':'H','F2':'U','F1':'T'}[x] for x in old[e]['labels'])
        def pair(z):
            return ' / '.join(display(m['op'][f+z]) for f in 'AG')
        v=m['controle']
        ph=[' → '.join(show(p[x]) for x in ('direct','admis','alternative')) for p in m['proximites']]
        lines.append([k+' '+m['fiche'],m['titre'],', '.join(g),before('02'),before('05'),pair('R'),pair('E'),*ph,
                     '/'.join(v['avis']),('stable' if v['stable'] else 'oui') if v['strict'] else '—'])
    doc=['# Les 27 mesures et les 18 fiches','[Retour à la comparaison](comparaison.md). Ordre Codex / Gemini. C, H, U, T désignent couverture, hors spectre, indétermination et renvoi. Chaque groupe de quatre chiffres donne les quarts dans cet ordre. Ainsi 0220 conserve H par le départage. Chaque flèche passe de la preuve directe aux inférences admises puis à l’alternative. ∅ signifie aucune proximité établie, ? information insuffisante, un numéro seul renvoie au thème. Les deux avis sont dans l’ordre Codex / second contrôle (Claude ou Gemini selon chaque notice), avec les codes de la [grille](guides/fond.md).',
         table(['Code','Variante'],[[c,k] for k,c in variants.items()]),
         table(['ID','Pièce','Groupes','.02','.05','R','E','Codex','Gemini','Avis','Strict'],lines),
         '## Fiches entières pour R1 et déclaration de candidature',
         'I signifie indéterminé, N non transférable. Un + indique au moins une candidature déclarée par ce lecteur. Le contrôle strict porte sur le flux, pas sur la candidature. Les deux dernières colonnes donnent les distances entre lecteurs sur les seules fiches à couverture de lecture complète.']
    def mark(m):
        return ('I' if m['r1']=='indetermine' else 'N')+('+' if m['niveau2'] else '−')
    doc.append(table(['ID','Cibles','R','E','Flux strict','Distance R','Distance E'],
               [[k,str(len(v['cibles']))+'/'+str(v['total']),*[' / '.join(mark(v['reponses'][a+g]) for a in 'AG') for g in 'RE'],
                 ' / '.join(v['strict']),*[fmt(dist(v['masses']['A'+g],v['masses']['G'+g])) if v['complet'] else '—' for g in 'RE']] for k,v in fs.items()]))
    doc+=['## Ce que les lecteurs ont rapproché et ce que les contrôleurs contestent',
          'Les justifications sont reproduites telles quelles. Une objection est un avis. Les clés des restitutions de contrôle permutent à chaque mesure, la correspondance est donnée sur chaque ligne. Les champs détaillés figurent dans [mesures.json](mesures.json).']
    from scripts.v30_isolement07 import permutation
    for mid,m in ms.items():
        doc.append('### '+mid+' · '+m['titre'])
        i=int(mid[1:])
        doc.append('Clé du contrôle  '+', '.join(k+' = '+v for k,v in permutation(i).items())+
                   (', p = Gemini, q = Codex.' if i%2 else ', p = Codex, q = Gemini.'))
        for label,p in zip(['Codex','Gemini'],m['proximites']):
            doc.extend(['**'+label+'**  '+p['arbitrage'],'Cas discriminant proposé  '+p['test']])
        doc.append(('Second contrôle par '+m['second']+'. '+(m['limite'] or '')).rstrip())
        for label,j in zip(['Codex',m['second']],m['motifs']):
            doc.extend(['**Contrôle '+label+'**  '+j['motif'],j['detail']])
    return '\n\n'.join(doc)+'\n'

def make(verify=True):
    def data(s):
        return read(D/(s+'.json'))['donnees']
    rows=data('facteurs')['lignes']
    for name,s in [('tableau',detail(data('mesures'),data('fiches'),rows)),('facteurs',annex(rows,data('contrastes')))]:
        path=D/(name+'.md')
        raw=s.encode()
        if verify:
            if path.read_bytes()!=raw: raise ValueError('table divergente')
        else:
            tmp=path.with_suffix('.md.tmp')
            tmp.write_bytes(raw)
            assert tmp.read_bytes()==raw
            tmp.replace(path)
