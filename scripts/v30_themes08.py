"""Résolution par identifiants et restitution des confrontations historiques."""
from itertools import combinations
from scripts.v30_paquets08 import D, batches, code, put, read


def require(ok, msg):
    if not ok:
        raise ValueError(msg)


def index(m):
    t = m['theme_id']
    v = {code(t,x['id']): x for x in m['variantes']}
    require(len(v)==len(m['variantes'])==4,t)
    return dict(sorted(v.items()))


def ref(t,v,n):
    require(type(n) is int and 1<=n<=len(v['mecanismes_concrets']),v['id'])
    a=v['mecanismes_concrets'][n-1]
    require(a['description'].strip() and a['nom'].strip(),v['id'])
    return dict(theme_id=t,variante_id=v['id'],champ=f'mecanismes_concrets/{n-1}',
                priorite=v['vision_directrice'],
                source=f'themes/{t}/manifest.json',nom=a['nom'],preuve=a['description'])


def row(m,lecture):
    t=m['theme_id']
    v=index(m)
    require(set(lecture['retraits'])==set(v) and all(x.strip() for x in lecture['retraits'].values()),t)
    missing=set(combinations(v,2))
    pairs=[]
    for a,i,b,j,cas,principe in lecture['paires']:
        key=tuple(sorted((a,b)))
        require(key in missing and cas.strip() and principe.strip(),str(key))
        missing.remove(key)
        pairs.append(dict(codes=[a,b],cas=cas,principe=principe,sources=[ref(t,v[a],i),ref(t,v[b],j)]))
    require(not missing,str(missing))
    return dict(theme_id=t,titre=m['titre'],paires=pairs,
                retraits={k:dict(variante_id=x['id'],nom=x['nom'],perte=lecture['retraits'][k]) for k,x in v.items()},
                lecture=lecture['lecture'],pistes=lecture['pistes'])


def corpus():
    out={}
    for i,(_,ms) in enumerate(batches(),1):
        data=read(D/f'c{i}.json')
        require(set(data)=={m['titre'] for m in ms},str(i))
        for m in ms:
            out[m['theme_id']]=row(m,data[m['titre']])
    require(len(out)==18,'thèmes')
    return out


def render(data,final):
    require(set(final)=={t[:2] for t in data},'avis')
    md=['# Quelles décisions changerait-on en retirant une vision ?', '',
        '[Bilan](rapport.md) · [Données et citations intégrales](themes.json) · [Contre-épreuves](contre-audit.md)', '',
        'Les scènes sont hypothétiques. À ressources contraintes, une priorité peut déplacer une autre dépense sans interdire sa poursuite ailleurs. Une séparation par paire ne prouve ni l’irréductibilité de chaque ensemble ni un nombre optimal. Les retraits sont des expériences de pensée. Les codes renvoient à la même vision dans chaque lecture. Le numéro après le point désigne le moyen du manifeste en comptant depuis 1.', '',
        '[Onze séparations non démontrées dans le cas initial](recouvrements.md) · [Droits manquants](epreuves.md)', '',
        '| Thème | Lecture du nombre de visions | Paires dont le cas initial ne sépare pas les réponses |',
        '|---|---|---|']
    for t,r in data.items():
        open_cases=sum('non démontrée' in p['cas'].lower() for p in r['paires'])
        md.append(f'| [{t[:2]} · {r["titre"]}](#t{t[:2]}) | {final[t[:2]][0]} | {open_cases} sur 6 |')
    for i,(t,r) in enumerate(data.items()):
        n=t[:2]
        lot=i//3+1
        avis=final[n]
        r['conclusion']=avis
        md.extend(['',f'<a id="t{n}"></a>', '',f'## {n} · {r["titre"]}', '',
            f'**{avis[0]}** {avis[1]}','',
            f'[Manifeste](../../../../themes/{t}/manifest.json) · [Dossier](../../../../themes/{t}/dossier.md) · [Dilemmes](d{lot}.md) · [Lecture Codex](c{lot}.json) · [Lecture Neon](neon/c{lot}/lecture.md) · [Réfutation](neon/r{lot}/lecture.md)','',
            '### Ce qui disparaîtrait avec chaque retrait',''])
        for k,x in r['retraits'].items():
            md.append(f'- **{k} · {x["nom"]}** — {x["perte"]}')
        md.extend(['','### Décisions comparées','', '| Moyens | Même situation, décisions comparées | Principe |','|---|---|---|'])
        for p in r['paires']:
            ids=' / '.join(k+'.'+str(int(s['champ'].split('/')[-1])+1) for k,s in zip(p['codes'],p['sources']))
            md.append(f'| {ids} | {p["cas"]} | {p["principe"]} |')
        md.extend(['','### Lecture initiale et hypothèses à contredire','',r['lecture']])
        for h in r['pistes']:
            md.extend(['',f'**{h["idee"]}** {h["cas"]} {h["objection"]}', '',
                       f'{h["variation"]} {h["cloture"]} {h["portee"]}'])
        md.extend(['','[Retour au sommaire](#quelles-décisions-changerait-on-en-retirant-une-vision)'])
    return '\n'.join(md)


if __name__=='__main__':
    data=corpus()
    put(D/'themes.md',render(data,read(D/'avis.json')))
    put(D/'themes.json',data)
