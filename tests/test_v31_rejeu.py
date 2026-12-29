import copy
import json

import pytest

from scripts.v31_paquets import check_mask, make, normalized, packets, sources
from scripts.v31_rejeu import coverage, lecture, LOTS, main


@pytest.mark.parametrize('leak',['Brouillon','Historique','P4','0303c','A2','diagnostic08','europe-ouverte','../notes/avis.md'])
def test_fuites(leak):
    with pytest.raises(ValueError,match='Fuite'):
        check_mask('Situation fictive '+leak)


@pytest.mark.parametrize('l', LOTS)
def test_symetrie(l):
    packets(l)
    rows=make(l)
    key, text=rows['codex']
    key2, text2=rows['neon']
    assert list(key)==list(reversed(list(key2)))
    assert not set(key.values()).intersection(key2.values())
    assert normalized(key,text)==normalized(key2,text2)
    assert normalized(key,text+' ')!=normalized(key2,text2.replace('sont des propositions','sont des obligations'))


def test_onze_temoins():
    assert {t:len(g['paires']) for t,g in sources().items()}=={'01':1,'02':1,'03':1,'16':4,'17':4}


@pytest.mark.parametrize('section',['cartes','paires'])
def test_doublon_a_effectif_constant(section):
    _,answer=lecture('codex','mer')
    edited=copy.deepcopy(answer)
    edited[section][-1]=edited[section][0]
    _,msg=make('mer')['codex']
    with pytest.raises(ValueError,match='doublons'):
        coverage(edited,json.loads('{\n'+msg.split('\n\n{\n',1)[1]))


def test_rejeu_hors_ligne():
    main()


@pytest.mark.parametrize('champ,valeur',[('condition',{}),('preuves',['N000.19']),('preuves',['N836.19'])])
def test_repere_et_condition(champ,valeur):
    _,answer=lecture('codex','mer')
    answer['paires'][0][champ]=valeur
    _,msg=make('mer')['codex']
    with pytest.raises(ValueError):
        coverage(answer,json.loads('{\n'+msg.split('\n\n{\n',1)[1]))
