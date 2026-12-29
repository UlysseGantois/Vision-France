"""Index des avis après scellement des deux tours. Aucun jugement automatisé."""
from rejeu import *

def index(root):
    controle(root)
    names=(root/'cle.txt').read_text(encoding='utf8').strip().splitlines()
    out=['# Lecture contradictoire après levée de l’aveugle','Les repères dans les réponses restent ceux de chaque séance. Les deux avis portent chacun sur les mêmes cas. Les étiquettes de paire ne suffisent pas à établir un accord. Ouvrir les décisions pour lire les restrictions et contre-exemples.']
    records={}
    for t in ['aller','retour']:
        for f in ['codex','neon']:
            loc='avis/'+f+'/'+t+'/lecture.md'
            data=parse((root/loc).read_text(encoding='utf8'))
            keys=read(root/'paquets'/(t+'.json'))[f+'_cle']
            label='['+f.title()+' '+t+']('+loc+')'
            out.append(label+' · '+' · '.join(a+' = '+b for a,b in zip(keys,names,strict=True)))
            records[label]=(keys,data)
    def section(title, rows):
        out.extend(['## '+title]+rows)
    for i,name in enumerate(names):
        rows=[]
        for label,(keys,data) in records.items():
            card=next(x for x in data['cartes'] if x['code']==keys[i])
            rows.append(label+' · '+keys[i]+' · '+str(card['avis'])+'\n\n**Retrait** '+str(card['reconstruction'])+'\n\n**Perte** '+str(card['perte'])+'\n\n**Réfutation** '+str(card['contre_exemple']))
        section(name,rows)
    for i,j in itertools.combinations(range(6),2):
        rows=[]
        for label,(keys,data) in records.items():
            pair=next(x for x in data['paires'] if set(x['codes'])=={keys[i],keys[j]})
            rows.append(label+' · '+' / '.join(pair['codes'])+' · '+str(pair['relation'])+' · '+str(pair['cumul'])+'\n\n'+str(pair['condition'])+'\n\n**Objection** '+str(pair['objection']))
        section(names[i]+' × '+names[j],rows)
    return '\n\n'.join(out)+'\n'

if __name__=='__main__':
    root=Path(sys.argv[1])
    put(root/'comparaison.md',index(root))
