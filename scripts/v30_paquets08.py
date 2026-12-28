"""Extraits internes V3-0.8. Aucune entrée partisane ni donnée de scénario dans les paquets."""
import hashlib
import json
import re
from pathlib import Path

D = Path('synthese/v3/pilote/diagnostic08')
LOTS = ['010203','040506','070809','101112','131415','161718']


def sha(b):
    return hashlib.sha256(b).hexdigest()


def unique(pairs):
    out = {}
    for key, value in pairs:
        if key in out:
            raise ValueError(f'Clé répétée {key}')
        out[key] = value
    return out


def read(p):
    return json.loads(Path(p).read_text(encoding="utf-8-sig"), object_pairs_hook=unique)


def put(p, obj):
    p.parent.mkdir(parents=True, exist_ok=True)
    b = (obj.strip() if isinstance(obj, str) else json.dumps(obj, ensure_ascii=False, indent=2)) + '\n'
    tmp = p.with_suffix(p.suffix+'.tmp')
    tmp.write_bytes(b.encode())
    if tmp.read_bytes()!=b.encode() or (p.suffix=='.json' and read(tmp)!=obj):
        raise ValueError(p)
    tmp.replace(p)


def fingerprint(paths):
    return {p.as_posix():sha(p.read_bytes().replace(b'\r\n',b'\n')) for p in sorted(paths)}


def batches():
    for lot in LOTS:
        yield lot, [read(next(Path('themes').glob(lot[i:i+2]+'-*/manifest.json'))) for i in (0,2,4)]


def code(t,v):
    return sha(('08/'+t+'/'+v).encode())[:5]


def views(m):
    t = m['theme_id']
    out = dict(sorted((code(t,v['id']),dict(priorite=v['vision_directrice'],
        moyens=[[a['nom'],a['description']] for a in v['mecanismes_concrets']],
        arbitrages=v['arbitrages_et_perdants'], contraintes=v['contraintes_juridiques']['blocages_identifies']))
        for v in m['variantes']))
    if t.startswith('07-'):
        for key, row in out.items():
            row['moyens']=[[n.split(' — ',1)[-1],s] for n,s in row['moyens']]
            out[key]=json.loads(re.sub(r'\b[A-D]([1-5])\b',r'[moyen \1]',json.dumps(row,ensure_ascii=False)))
    return out


def init():
    put(D/'grille.md',"""# Instruction préalable du 28 décembre 2026

[Mandat](../../PROMPT_V3-0-8.md). Clôture f2048c6. Distinguer extrait, hypothèse et préférence. Rechercher la décision à situation constante, la personne exposée et le coût accepté en cas de refus. Tester deux à deux et par retrait, opposer la meilleure combinaison compatible, changer un seuil, chercher un cas contraire et une preuve de clôture. Un instrument sans principe autonome ou une règle transversale se signale séparément. Le silence exige retour au texte. Suspendre le jugement si nécessaire.

Exemple inventé. Un observatoire n’a plus qu’une nuit claire. L’équipe en attente depuis un an passe avant le projet le mieux classé selon l’ancienneté, après lui selon le mérite. Doubler le temps déjà attendu conserve le conflit. Si les deux critères désignent la même équipe, ce cas ne les sépare plus.

D’abord les dilemmes sur les seuls constats. Puis les lectures sur paquet commun permuté et les tentatives de réfutation. Pour la recherche transversale, garder les thèmes 16 à 18 à part avant les prédictions. Ne dévoiler les choix de scénario qu’ensuite. Aucun objectif de résultat. Scellés locaux SHA-256 en LF, sans tiers horodateur.""")
    for lot,ms in batches():
        packet={}
        for m in ms:
            s=m['diagnostic_france']['constat_synthetique']
            for stop in ['Les quatre','Quatre choix','Les variantes','Quatre variantes','Les choix']:
                s=s.split(stop)[0]
            packet[m['theme_id']]=[m['titre'],s[:380].rsplit('. ',1)[0]]
        put(D/'objets'/f'{lot}.json',packet)
    paths = [D/'grille.md',D.parents[1]/'PROMPT_V3-0-8.md',D.parents[1]/'CLOTURE_V3-0.md',
             D.parent/'experience07/arbitrages.json',*D.glob('objets/*.json'),
             *Path('themes').glob('*/manifest.json'),*Path('themes').glob('*/dossier.md'),
             Path('themes/taxonomy.json'),Path('politique/protocole_v3.json'),
             D.parents[1]/'plan-pilote-v3-1.json',Path('AGENTS.md')]
    put(D/'gel.json',fingerprint(paths))


if __name__=='__main__':
    init()
