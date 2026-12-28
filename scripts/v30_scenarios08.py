"""Jointure exacte par identifiants. Les rangs des tableaux ne sont jamais des identifiants."""
from scripts.v30_paquets08 import D, Path, batches, code, put, read
from scripts.v30_themes08 import ref, require

SCENARIOS=Path('synthese/scenarios-globaux.json')


def catalogue():
    return {m['theme_id']:m for _,ms in batches() for m in ms}


def notes():
    out={}
    for line in (D/'lectures-scenarios.txt').read_text(encoding='utf8').splitlines():
        if line in ('P1','P2','P3','P4'):
            pid=line
            continue
        tag,body,other=line.split('|')
        k,f,kind=tag.split()
        sa,alternative=other.split(' ',1)
        key,n=k.split('.')
        alt,j=sa.split('.')
        require((pid,key) not in out,key)
        out[pid,key]=int(n),f,kind,body,alt,int(j),alternative
    return out


def matrix(programmes,ms,annotations):
    rows={}
    seen=set()
    ids=set()
    for p in programmes:
        pid=p['simulation']['code']
        require(pid in ('P1','P2','P3','P4') and pid not in ids,pid)
        ids.add(pid)
        for c in p['choix']:
            t,v=c['theme_id'],c['variante_id']
            require(t in ms and (pid,t) not in rows,t)
            idx={x['id']:x for x in ms[t]['variantes']}
            require(v in idx and len(idx)==len(ms[t]['variantes']),v)
            k=code(t,v)
            require((pid,k) in annotations and (pid,k) not in seen,k)
            seen.add((pid,k))
            i,f,kind,body,alt,j,test=annotations[pid,k]
            others=[x for key,x in idx.items() if code(t,key)==alt]
            require(len(others)==1 and alt!=k,alt)
            require(kind in ('appui','condition','compromis','tension'),kind)
            require(all(x.strip() for x in (p['vision'],c['ajustement'],body,test)),k)
            lien,objection=body.split('. ',1)
            require(lien.strip() and objection.strip(),k)
            families=[] if f=='—' else f.split('+')
            require(set(families)<=set('F'+str(i) for i in range(1,8)),f)
            rows[pid,t]=dict(scenario=pid,programme_id=p['id'],theme_id=t,variante_id=v,code=k,
                nom=idx[v]['nom'],familles=families,relation=kind,lien=lien+'.',objection=objection,
                vision_locale=idx[v]['vision_directrice'],preuve=ref(t,idx[v],i),
                ajustement=c['ajustement'],alternative=dict(code=alt,nom=others[0]['nom'],
                epreuve=test,preuve=ref(t,others[0],j)))
    require(set(rows)=={(f'P{i}',t) for i in range(1,5) for t in ms} and len(rows)==72,'population')
    require(seen==set(annotations),'annotation orpheline')
    return dict(source=SCENARIOS.as_posix(),promesses={p['simulation']['code']:dict(id=p['id'],
        nom=p['nom'],texte=p['vision']) for p in sorted(programmes,key=lambda p:p['id'])},
        choix=[rows[k] for k in sorted(rows)])


def render(doc):
    lines=['# Les décisions des quatre programmes','',
           '[Familles et limites](familles.md) · [Données et extraits](matrice.json) · [Source des ajustements](../../../scenarios-globaux.json)','',
           ' · '.join(f'[{p}](#{p.lower()})' for p in sorted(doc['promesses'])), '',
           'Chaque contre-proposition sert une dimension de la promesse et indique sa contrepartie. Les rattachements aux familles sont des interprétations. Un tiret laisse le rapprochement ouvert. Les ajustements sont reproduits tels quels. Le numéro après le point désigne le moyen du manifeste, en comptant depuis 1.']
    by_id={(x['theme_id'],x['scenario']):x for x in doc['choix']}
    lines.extend(['','| Thème | P1 | P2 | P3 | P4 |','|---|---|---|---|---|'])
    for t in sorted({t for t,_ in by_id}):
        links=[]
        for pid in sorted(doc['promesses']):
            item=by_id[t,pid]
            tag=' + '.join(item['familles']) or '—'
            links.append(f'[{item["relation"]} · {tag}](#{pid.lower()}-{t[:2]})')
        lines.append('| '+t.replace('-',' ')+' | '+' | '.join(links)+' |')
    for pid,p in sorted(doc['promesses'].items()):
        lines.extend(['',f'## {pid}','',f'**{p["nom"]}**','',p['texte'],''])
        for x in doc['choix']:
            if x['scenario']!=pid:
                continue
            t=x['theme_id']
            a=x['alternative']
            def anchor(y):
                return y['code']+'.'+str(int(y['preuve']['champ'].split('/')[-1])+1)
            tags=' + '.join(x['familles']) or '—'
            lines.extend([f'<a id="{pid.lower()}-{t[:2]}"></a>', '',f'### {t[:2]} · {x["nom"]}', '',
                f'**{x["relation"].capitalize()} · {tags}** — {x["lien"]} {x["objection"]}', '',
                f'[Moyen {anchor(x)}](../../../../themes/{t}/manifest.json) · {x["preuve"]["nom"]}.',
                '',f'**Ajustement du scénario** — {x["ajustement"]}', '',
                f'**Autre choix · {anchor(a)}** — « {a["nom"]} » {a["epreuve"]}', ''])
    return '\n'.join(lines)


def build():
    return matrix(read(SCENARIOS)['programmes'],catalogue(),notes())


if __name__=='__main__':
    data=build()
    put(D/'matrice.json',data)
    put(D/'matrice.md',render(data))
