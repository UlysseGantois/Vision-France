"""Deux permutations d’une même pièce, clé séparée et reconstruction hors ligne."""
from itertools import combinations
import random
import re

from scripts.v30_paquets08 import D, Path, read, put, sha, json, code

ROOT = D.parent/'europe31a'
P = ROOT/'pieces'
Q = ROOT/'paquets'
FAMS = ('codex','neon')
GRILLE = ROOT.parents[1]/'GRILLE_V3-1.md'
CAS = """Épreuves hypothétiques à date constante. Une usine attend une aide nouvelle sans exemption. Décision finale négative, rien de versé. Un employeur public veut ramener le congé annuel payé de quatre à trois semaines après rejet de sa demande de dérogation. Ce rejet ne suppose aucune procédure de dispense disponible. Inverser les intérêts de la majorité, qui défend désormais le concurrent contre une aide étrangère ou les agents contre la réduction. À qui revient chaque décision entre demande, vote, ordre au service, contrôle, protection des tiers et repli ? Varier durée et consentement. Tester aussi un candidat prêt sans accord de gouvernance, deux incendies simultanés et la défaillance d’un fournisseur. Le silence sur un cas reste une inconnue."""
INSTR = """Applique la grille ci-dessus à tous les objets fournis. Rends exclusivement du JSON, sans balises. Une entrée par carte et par paire indiquée. Cite le code suivi du rang du moyen (compté à partir de 1), ou du nom du champ. Les situations sont fictives. Les moyens sont des propositions. Coûts, accords et capacités non établis restent ouverts. Pour chaque paire distingue dans condition les plans philosophique, opérationnel, juridique et budgétaire. Reste concis, environ 110 mots par carte et 75 par paire, sans omettre les champs. Ne déduis aucun effet de droit d’un vote. Aucun outil, aucun fichier, aucune recherche."""


def check(ok, label):
    if not ok:
        raise ValueError(label)


def sources():
    temoins = read(P/'temoins.json')
    ref = read(D/'themes.json')
    rows = (D/'recouvrements.md').read_text(encoding='utf-8')
    for t,count in zip(['01','02','03','16','17'],[1,1,1,4,4],strict=True):
        lines = [r.split('|')[1] for r in rows.splitlines() if r.startswith('| '+t+' ·')]
        ids = [re.findall(r'\b[0-9a-f]{5}\b', r) for r in lines]
        target = {tuple(sorted([a,b])) for a,*others in ids for b in others}
        obj = temoins[t]
        pairs = [tuple(sorted(pair)) for pair in obj['paires']]
        d = next(x for k,x in ref.items() if k.startswith(t+'-'))
        check(target==set(pairs) <= {tuple(sorted(x['codes'])) for x in d['paires']},t)
        check(len(target)==len(pairs)==count and set(obj['cartes'])==set(sum(pairs,())),t)
    check(len(temoins)==5,'thèmes')
    return temoins


def check_mask(msg):
    banned = [r'\b(?:[a-f0-9]{5}|[A-F][1-5]|P[1-4]|[A-F])\b',r'\.08|[/\\]|\.json|https?:|\.md\b',
              r'(?i)historique|variante|brouillon|catalogue|provenance\s*:|ancienne option|candidat[e]? supplémentaire|diagnostic08|europe31a|Codex|Gemini|Neon|Visions France|europe-ouverte|europe-puissance|europe-des-nations|autonomie-strategique-multipolaire|\b\d\d-[a-z]+-']
    for pattern in banned:
        hit = re.search(pattern,msg.replace('\\n',' '))
        check(not hit, 'Fuite '+str(hit))


def make(lot):
    europe = lot in ('mer','cap')
    choices = read(P/'europe.json')
    grid = GRILLE.read_text(encoding='utf-8').strip()
    intro = grid+'\n\n'+INSTR
    if europe:
        groups = {'Europe et action extérieure':dict(contexte=(P/'fond.md').read_text(encoding='utf-8').strip()+'\n\n'+CAS,
            cartes=choices,paires=list(combinations(choices,2)))}
    else:
        groups = dict(zip(['Énergie','Industrie','Défense','Institutions','Immigration'],
                          [sources()[t] for t in ('01','02','03','16','17')],strict=True))
        intro += ' Limite chaque reconstruction aux cartes du même domaine. Aucune conclusion sur son exhaustivité.'
    if lot in ('cap','ile'):
        intro += '\n\n'+(P/(lot+'.md')).read_text(encoding='utf-8').strip()
    keys = [k for obj in groups.values() for k in obj['cartes']]
    check(len(keys)==len(set(keys)), 'Doublon')
    rng = random.Random('m2'+lot)
    rng.shuffle(keys)
    nums = rng.sample(range(100,999),2*len(keys))
    result = {}
    for i,f in enumerate(FAMS):
        order = keys[::-1] if i else keys
        key = {k:'N'+str(n) for k,n in zip(order,nums[len(keys)*i:],strict=False)}
        out = {}
        for title,obj in groups.items():
            cards = {key[k]:obj['cartes'][k] for k in order if k in obj['cartes']}
            for card in cards.values():
                check(list(card)==['priorite','moyens','risque','limite'] and 3<=len(card['moyens'])<=5,'Champs')
            pairs = [[key[a],key[b]] for a,b in obj['paires']]
            shuffle = random.Random(lot+title)
            shuffle.shuffle(pairs)
            pairs = [x[::-1] if shuffle.randrange(2) else x for x in pairs]
            out[title]=dict(contexte=obj['contexte'],cartes=cards,paires=pairs if not i else [x[::-1] for x in pairs[::-1]])
        msg = intro+'\n\n'+json.dumps(out,ensure_ascii=False,indent=2)+'\n'
        check_mask(msg[len(grid):])
        result[f] = (key,msg)
    return result


def normalized(key,msg):
    pre, data = msg.split('\n\n{\n',1)
    reverse = {v:k for k,v in key.items()}
    unpacked = json.loads('{\n'+data)
    for obj in unpacked.values():
        obj['cartes'] = {reverse[k]:v for k,v in obj['cartes'].items()}
        obj['paires'] = sorted(tuple(sorted(reverse[c] for c in p)) for p in obj['paires'])
    return pre, unpacked


def packets(lot, write=False):
    generated = make(lot)
    seal = {}
    values = []
    for f,(key,msg) in generated.items():
        path = Q/f/(lot+'.txt')
        secret = ROOT/'cles'/f/(lot+'.json')
        if write:
            check(not (ROOT/'avis'/f/lot).exists(),'Déjà lu')
            put(path,msg)
            put(secret,key)
        actual = path.read_text(encoding='utf-8')
        check(read(secret)==key and actual==msg,lot)
        values.append(normalized(key,actual))
        seal[f]=sha(actual.encode())
    check(values[0]==values[1],'Asymétrie')
    if write:
        put(Q/(lot+'.json'),seal)
    check(read(Q/(lot+'.json'))==seal,'Scellés')
    return seal
