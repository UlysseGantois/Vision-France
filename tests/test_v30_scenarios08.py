from copy import deepcopy

import pytest

from scripts.v30_scenarios08 import D, SCENARIOS, build, catalogue, matrix, notes, read, render


def test_identifiants_ajustements_et_permutations():
    doc=build()
    assert doc==read(D/'matrice.json')
    assert render(doc).strip()==(D/'matrice.md').read_text(encoding="utf8").strip()
    src=read(SCENARIOS)['programmes'][::-1]
    expected={(p['simulation']['code'],c['theme_id'],c['variante_id']):c['ajustement']
              for p in src for c in p['choix']}
    assert len(expected)==72
    assert {(c['scenario'],c['theme_id'],c['variante_id']):c['ajustement'] for c in doc['choix']}==expected
    for p in src:
        p['choix'].reverse()
    ms=catalogue()
    for m in ms.values():
        m['variantes'].reverse()
        for v,c in zip(m['variantes'],'BCAD'):
            v['lettre']=c
    assert matrix(src,ms,notes())==doc
    assert len({(c['theme_id'],c['variante_id']) for c in doc['choix']})==72


@pytest.mark.parametrize('bad',['id','double','absent','scenario','preuve','alternative','texte','echange'])
def test_echec_matrice(bad):
    src=read(SCENARIOS)['programmes']
    choix=src[0]['choix']
    a=notes()
    k=next(iter(a))
    if bad=='id':
        choix[0]['variante_id']='inconnu'
    if bad=='double':
        choix[0]=deepcopy(choix[1])
    if bad=='absent':
        choix.pop()
    if bad=='scenario':
        src[0]['simulation']['code']=src[1]['simulation']['code']
    if bad=='preuve':
        choix[0]['ajustement']=' '
    if bad=='alternative':
        a[k]=(*a[k][:4],k[1],1,'test')
    if bad=='texte':
        a[k]=(*a[k][:3],'',*a[k][4:])
    if bad=='echange':
        choix[0]['variante_id']=src[1]['choix'][0]['variante_id']
    with pytest.raises(ValueError):
        matrix(src,catalogue(),a)
