"""Les contrôles visent l’intégrité des preuves, jamais la vérité d’une préférence."""
from copy import deepcopy
from itertools import combinations
import json

import pytest

from scripts.v30_paquets08 import D, batches, read, views
from scripts.v30_themes08 import corpus, row, render
from scripts.v30_integrite08 import check_inputs, seal
from scripts.v30_verifications08 import evidence


def test_integrite_et_contextes():
    assert check_inputs()==14
    assert evidence()==read(D/'reperes.json')
    assert [a['choix'] for a in read(D.parent/'experience07/arbitrages.json')['decisions']]==list('AABA')
    seal(D/'scelles.json')


def test_paires_retraits_et_publication():
    rows=corpus()
    assert len(rows)==18
    assert sum(len(r['paires']) for r in rows.values())==108
    assert len({(t,x['variante_id']) for t,r in rows.items() for x in r['retraits'].values()})==72
    for t,r in rows.items():
        assert {tuple(sorted(p['codes'])) for p in r['paires']}==set(combinations(sorted(r['retraits']),2))
        for p in r['paires']:
            assert len(p['sources'])==2
            for key,source in zip(p['codes'],p['sources']):
                assert source['theme_id']==t and source['variante_id']==r['retraits'][key]['variante_id']
                assert source['preuve'].strip()
    md=render(rows,read(D/'avis.json'))
    assert md.strip()==(D/'themes.md').read_text(encoding='utf8').strip()
    assert rows==read(D/'themes.json')


def test_permutation_locale():
    for i,(_,ms) in enumerate(batches(),1):
        for m in ms:
            data=read(D/f'c{i}.json')[m['titre']]
            changed=deepcopy(m)
            changed['variantes'].reverse()
            for v,c in zip(changed['variantes'],'BDAC'):
                v['lettre']=c
            assert views(changed)==views(m)
            assert row(changed,data)==row(m,data)


@pytest.mark.parametrize('defaut',['doublon','sens_inverse','retrait','inconnu','preuve','cas','rang','id_repete'])
def test_echecs_paire(defaut):
    m=next(batches())[1][0]
    h=read(D/'c1.json')[m['titre']]
    p=h['paires'][0]
    if defaut=='doublon':
        h['paires'][-1]=p
    if defaut=='sens_inverse':
        h['paires'][-1]=p[2:4]+p[:2]+p[4:]
    if defaut=='retrait':
        del h['retraits'][p[0]]
    if defaut=='inconnu':
        p[0]='abc00'
    if defaut=='preuve':
        for v in m['variantes']:
            for a in v['mecanismes_concrets']:
                a['description']=' '
    if defaut=='cas':
        p[4]=''
    if defaut=='rang':
        p[1]=0
    if defaut=='id_repete':
        m['variantes'][1]['id']=m['variantes'][0]['id']
    with pytest.raises(ValueError):
        row(m,h)


def test_integrite_fichier_protege(tmp_path):
    p=tmp_path/'preuve.md'
    p.write_text('modifié',encoding='utf8')
    f=tmp_path/'gel.json'
    f.write_text(json.dumps({str(p.as_posix()):'0'*64}),encoding='utf8')
    with pytest.raises(ValueError):
        seal(f)


def test_choix_humains_admissibles():
    a=read(D/'arbitrages.json')
    assert all(x['choix'] in [None,'',*x['options']] and x['recommandation'] for x in a['decisions'])
    assert len({x['id'] for x in a['decisions']})==len(a['decisions'])


def test_doublon_json(tmp_path):
    p=tmp_path/'reponse.json'
    p.write_text('{"code":1,"code":2}',encoding='utf8')
    with pytest.raises(ValueError):
        read(p)


def test_reserve_et_liens():
    import re
    kept=read(D/'paquets/familles.json')
    seen={key for batch in kept for group in batch.values() for key in group}
    held={key for group in read(D/'paquets/c6.json')['catalogue'].values() for key in group}
    assert len(kept)==5 and all(len(batch)==3 for batch in kept)
    assert len(seen)==60 and len(held)==12 and not seen & held
    for path in D.glob('*.md'):
        for href in re.findall(r'\]\(([^)#]+)',path.read_text(encoding='utf-8-sig')):
            if not href.startswith('http'):
                assert (path.parent/href).exists(),(path,href)
