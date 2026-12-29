"""Relecture locale. Ne contacte aucun fournisseur et n'ouvre aucune fiche politique."""
import base64
import tomllib
import re
from itertools import combinations

from scripts.v30_lecture05 import flux
from scripts.v30_paquets08 import fingerprint, unique
from scripts.v31_comptes import produire, rapport
from scripts.v31_paquets import D, Path, read, sha, json, check, ROOT, P, Q, FAMS, packets, sources, code

A = ROOT/'avis'
LOTS = ('mer','lac','cap','ile')
PROFILE = Path('.codex/agents/evaluateur-aveugle.toml')


def coverage(answer, data):
    cards = {k for group in data.values() for k in group['cartes']}
    limits = {k:len(v['moyens']) for group in data.values() for k,v in group['cartes'].items()}
    pairs = sorted(tuple(sorted(p)) for group in data.values() for p in group['paires'])
    check(sorted(c['code'] for c in answer['cartes'])==sorted(cards),'Retraits manquants ou doublons')
    check(sorted(tuple(sorted(p['codes'])) for p in answer['paires'])==pairs,'Paires manquantes ou doublons')
    for section,fields in [('cartes','code regle mecanismes reconstruction perte contre_exemple avis preuves inconnues'),
                           ('paires','codes situation decisions relation cumul condition objection preuves')]:
        for row in answer[section]:
            check(set(fields.split()) <= row.keys() and isinstance(row['preuves'],list) and row['preuves'], 'Champs ou preuves')
            if section=='paires':
                check(row['condition'] and row['relation'] and row['cumul'], 'Condition ou relation absente')
            for k,n in re.findall(r'\b(N[0-9]{3})\b(?:\.([0-9]+))?',json.dumps(row,ensure_ascii=False)):
                check(k in limits and (not n or 1<=int(n)<=limits[k]),'Repère invalide '+k+'.'+n)
    check(all(isinstance(answer[k],list) for k in ('alertes','questions')), 'Format')


def lecture(f,l):
    folder=A/f/l
    meta=read(folder/'trace.json')
    packet=(Q/f/(l+'.txt')).read_text(encoding='utf-8')
    data=json.loads('{\n'+packet.split('\n\n{\n',1)[1],object_pairs_hook=unique)
    check(sha(packet.encode())==meta['paquet'],'Empreinte des pièces')
    stream=base64.b64decode((folder/'flux.b64').read_bytes().strip(),validate=True)
    check(sha(stream)==meta['evenements_sha256'],'Flux brut')
    if f=='neon':
        raw,detail=flux(stream)
        check(all(meta[k]==v for k,v in detail.items()),'Trace agy')
        check(meta['modele']=='gemini-4-neon-high' and meta['resultat']['status']=='SUCCESS'
              and meta['resultat']['num_turns']==1 and meta['etapes']==['agent_response','user_input'],'Neon')
        body=(json.dumps(dict(event='user',message=dict(content=[dict(type='text', text=packet)])),
                         ensure_ascii=False)+'\n').encode()
    else:
        body=packet.encode()
        cfg=tomllib.loads(PROFILE.read_text(encoding='utf-8'))
        check(meta['profil']==sha(PROFILE.read_text(encoding='utf-8').encode()),'Profil')
        args=meta['options']
        check(meta['modele']==cfg['model']==args[args.index('-m')+1]
              and args[args.index('--effort')+1]==cfg['model_reasoning_effort']
              and json.loads(args[args.index('-c')+1].split('=',1)[1])==cfg['developer_instructions']
              and args[args.index('-s')+1]=='read-only'
              and {'--no-subagents','--no-read-memories','--ephemeral'}<=set(args),'Options')
        ev=[json.loads(line) for line in stream.splitlines() if line.strip()]
        check([e['type'] for e in ev]==['thread.started','turn.started','item.completed','turn.completed']
              and ev[2]['item']['type']=='agent_message' and ev[0]['thread_id']==meta['contexte']
              and ev[-1]['usage']==meta['usage'],'Événements Codex')
        raw=ev[2]['item']['text'].encode()
    check(meta['entree']==sha(body) and meta['sortie']==sha(raw),'Empreintes entrée et sortie')
    s=raw.decode()
    check((folder/'lecture.md').read_text(encoding='utf-8')==s.strip()+'\n','Lecture altérée')
    answer=json.loads(s[s.index('{'):s.rindex('}')+1],object_pairs_hook=unique)
    coverage(answer,data)
    return meta,answer


def lot(l):
    packets(l)
    seal=fingerprint([p for f in FAMS for p in (A/f/l).glob('*')])
    check(len(seal)==6 and seal==read(A/(l+'.json')),'Scellés des avis')
    return {f:lecture(f,l) for f in FAMS}


def tables():
    refs={}
    for t in ['01','02','03','16','17','18']:
        path=next(Path('themes').glob(t+'-*/manifest.json'))
        m=read(path)
        for v in m['variantes']:
            key=code(m['theme_id'],v['id']) if t!='18' else v['id']
            refs[key]=dict(source=path.as_posix(),id=v['id'],champs=['vision_directrice','mecanismes_concrets','arbitrages_et_perdants'])
    for k in ('initiative','faculte'):
        refs[k]=dict(source=(P/'conception.md').as_posix(),id=k,champs=['Quatre mécanismes proposés','Choix politiques en concurrence'])
    groups={'18':read(P/'europe.json')} | {t:v['cartes'] for t,v in sources().items()}
    check(set(groups['18'])=={k for k,r in refs.items() if '18-' in r['source']}|{'initiative','faculte'},'Clés Europe')
    cards={k:dict(theme=t,reference=refs[k],avis={}) for t,g in groups.items() for k in g}
    pairs={}
    seen=set()
    for l in LOTS:
        sessions=lot(l)
        for f,(meta,x) in sessions.items():
            check(meta['contexte'] and meta['contexte'] not in seen,'Contexte réutilisé')
            seen.add(meta['contexte'])
            reverse={v:k for k,v in read(ROOT/'cles'/f/(l+'.json')).items()}
            col=f+'-'+l
            for row in x['cartes']:
                cards[reverse[row['code']]]['avis'][col]=[row['code'],row['avis']]
            for row in x['paires']:
                u,v=sorted(reverse[c] for c in row['codes'])
                check(cards[u]['theme']==cards[v]['theme'],'Paire intersectorielle')
                entry=pairs.setdefault(u+' + '+v,dict(theme=cards[u]['theme'],avis={}))
                entry['avis'][col]=[row['codes'],row['relation'],row['cumul'],row['condition']]
    check(len(cards)==20 and len(pairs)==26 and all(len(r['avis'])==4 for r in [*cards.values(),*pairs.values()]),'Couverture')
    check(set(' + '.join(sorted(p)) for p in combinations(groups['18'],2))=={k for k,v in pairs.items() if v['theme']=='18'},'Exhaustivité')
    return dict(cartes=cards,paires=pairs)


def main():
    check(tables()==read(ROOT/'tables.json'),'Tables')
    accounts=produire()
    check(accounts==read(P/'comptes.json') and rapport(accounts).strip()==(P/'comptes.md').read_text(encoding='utf-8').strip(),'R1')
    lines=read(P/'procedures.json')['lignes']
    check(len({x['id'] for x in lines})==len(lines)==10 and all(x[k] is None for x in lines for k in
          ('constant','realise','repli','transfert_budgetaire')),'Transfert indu')
    qa=read(ROOT/'recette.json')
    check(sha((ROOT/'demonstrateur.html').read_bytes())==qa['sha256']
          and {x['width'] for x in qa['ecrans']}=={320,390,1440}
          and all(not x['erreurs'] for x in qa['ecrans']),'Recette')
    check(all(x['choix'] is None for x in read(ROOT/'arbitrages.json')['decisions']),'Arbitrage anticipé')
    check(len(read(D/'matrice.json')['choix'])==72 and not read(D/'arbitrages.json')['autorisation_v3_1'],'Gel .08')
    ref=read(ROOT/'scelles.json')
    check(fingerprint(map(Path,ref))==ref,'Intégrité')
    print('8 lectures, 6 cartes Europe, 15 paires, 14 cartes témoins, 11 paires. Intégrité vérifiée.')


if __name__=='__main__':
    main()
