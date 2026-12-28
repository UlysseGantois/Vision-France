"""Gel préalable. Ne lance aucune lecture."""
import json, difflib
from pathlib import Path
from scripts.v30_appels07 import D, save as create, now, sha, MODELES
from scripts.v30_paquets07 import produire
from scripts.v30_quarts03 import calculer
from scripts.v30_format05 import _mesure

H = Path('politique/v3/preparation05/aveugle')
def save(p,b):
    if p.exists() and p.read_bytes()==b and not (D/'gel.json').exists():
        return
    create(p,b)
T = ('01','06','18')
L = {'A':'R01 E01 E06 R06 R18 E18'.split(),'G':'E01 R01 R06 E06 E18 R18'.split()}
def encode(x):
    return json.dumps(x,ensure_ascii=False,indent=2).encode()+b'\n'

def read(p):
    def unique(kv):
        if len(dict(kv))!=len(kv):
            raise ValueError('clé double')
        return dict(kv)
    return json.loads(p.read_bytes(),object_pairs_hook=unique)

def paths():
    return [p for p in (list((D/'entrees').glob('*'))+list((D/'guides').glob('*'))+
             [D/'plan.md', D/'mandat.md',D/'fictif.json',H/'guide.md', D.parent/'diagnostic06/statistiques.json',
              *[H/(t+'.json') for t in T],Path('politique/protocole_v3.json'),
              *[Path(f'scripts/v30_{k}07.py') for k in ('paquets','gel','appels')]]) if p.is_file()]

def hashes():
    return {p.as_posix():sha(p.read_bytes()) for p in sorted(paths())}

def verify():
    gel=read(D/'gel.json')
    if hashes()!=gel['sha256'] or gel['lots']!=L or gel['modeles']!=MODELES:
        raise ValueError('Gel altéré')
    for k,obj in produire().items():
        if read(D/'entrees'/f'{k}.json')!=obj:
            raise ValueError('Divergence de paquet')

def freeze():
    save(D/'mandat.md',Path('synthese/v3/PROMPT_V3-0-7.md').read_bytes().replace(b'\r\n',b'\n'))
    old=(H/'guide.md').read_text(encoding='utf8')
    ref=old.replace(' · Grille V3-0.5','').replace('Examiner toutes les mesures.', 'Examiner toutes les fiches.').replace('Traiter toutes les fiches et chaque mesure une seule fois.', 'Traiter toutes les fiches, et uniquement les mesures inscrites dans cibles pour la classification par mesure.')
    ref+="""
## Périmètre et présentation

Aucun outil, fichier, historique, mémoire, sous-agent ou échange. Le paquet suit directement. Chaque fiche entière, y compris sans cible, reçoit R1 et la déclaration de candidature de la section 4. Dans motif_r1 distinguer flux, périmètre, période, transition et régime cible, inconnus inclus. Dans mesures rendre uniquement les id figurant dans cibles, dans leur fiche et ordre d’origine, [] si aucune. Aucune classification des autres mesures. Tout exemple est fictif. Réponse compacte, sans développement superflu. Ne jamais extrapoler montant, autorisation, impossibilité ou candidature.
"""
    exp=ref+'\n'+(D/'guides/ajout.md').read_text(encoding='utf8')
    for k,s in [('R',ref),('E',exp)]:
        save(D/f'guides/{k}.md',s.encode())
        save(D/f'guides/{k}.diff',''.join(difflib.unified_diff(old.splitlines(True),s.splitlines(True),'guide05',k)).encode())
    m=json.loads(old.split(''+'```json'+'')[1].split('```')[0])['Z']['mesures'][0]
    v={'V':dict(id='V',vision_directrice='achat municipal de lampes, surcoûts à la charge de la ville',mecanismes_concrets=[])}
    piece=dict(id='M',intitule=m['decisions'][0]['ancrage'],precision='Délai inconnu.',source='S')
    _mesure(m,piece,v,set(),1)
    assert calculer([{'V':4},{'F2':4},{'HS_etabli':4}],list(v))['masses_apres']==dict(couvert=2,HS_etabli=1,F2=1,F1=0)
    ph=dict(direct=['V'],admis=['V'],alternative=['V'],citation=piece['intitule'],appuis={'V':v['V']['vision_directrice']},
            arbitrage='La ville assume le dépassement au lieu du fournisseur, délai inconnu.',test='Le prix monte.',hypotheses=[])
    assert ph['citation'] in piece['intitule'] and set(ph['direct'])==set(ph['appuis'])
    save(D/'fictif.json',encode(dict(R=m,E=dict(m,proximite=ph),abstention=['insuffisant'])))
    for f in ('A','C'):
        packets=[]
        for t in T:
            p=read(D/f'entrees/{t}.json')
            packets.append(dict(theme=p['theme_id'],variantes=p['variantes'],mesures=[m for fiche in p['fiches'] for m in fiche['mesures'] if f=='A' or int(m['id'][1:])%3==0]))
        save(D/f'entrees/code{f}.json',encode(packets))
    save(D/'gel.json',encode(dict(utc=now(),lots=L,modeles=MODELES,sha256=hashes())))
    verify()

if __name__=='__main__':
    freeze()
