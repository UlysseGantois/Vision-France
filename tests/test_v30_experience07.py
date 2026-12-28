import pytest
from scripts.v30_gel07 import D,read,verify
from scripts.v30_isolement07 import parse,extracts
from scripts.v30_experience07 import render,objects
from scripts.v30_mesures07 import operational,alignment,matrix,aggregate,outcome,dist
from scripts.v30_facteurs07 import flags,results

def test_gel_selection():
    verify()
    idx=read(D/'entrees/index.json')
    assert len(idx)==len({x['ancien'] for x in idx.values()})==60
    assert sum(x['cible'] for x in idx.values())==27
    assert [sum(g in x['groupes'] for x in idx.values()) for g in
            ('couvert','identique','temoin','ecart','piste')]==[16,5,6,3,4]

def test_rejet_doublon():
    with pytest.raises(ValueError): parse(b'{"m":0,"m":1}')

def test_fiche_partielle():
    with pytest.raises(ValueError): aggregate([[4,0,0,0]],2)
    with pytest.raises(ValueError): aggregate([None],1)
    assert aggregate([[1,3,0,0],[4,0,0,0]],2)==[63,37,0,0]
    assert dist([50,50,0,0],[50,0,50,0])==50

def test_etancheite():
    ex=read(D/'fictif.json')
    src=dict(id='M',intitule=ex['R']['decisions'][0]['ancrage'],precision='Délai inconnu.',source='S')
    packet=dict(theme_id='t',themes=[],variantes=[dict(id='V',vision_directrice=ex['E']['proximite']['appuis']['V'],mecanismes_concrets=[])])
    a=operational(ex['R'],src,packet)
    assert a['format'] is None
    ex['E']['proximite']={'direct':['aucun'],'destination':{'F1':4},'r1':'non_transferable','niveau2':True}
    assert operational(ex['E'],src,packet)==a
    ex['E']['decisions'][0]['destination']={'HS_etabli':4}
    assert operational(ex['E'],src,packet)['q']==[0,4,0,0]

def test_abstention_et_inference():
    j=[dict(commun='D',p='V',q='V')]*2
    for v in ['aucun','insuffisant','V']:
        ph=[dict(direct=[v],admis=['V'],alternative=['aucun'],hypotheses=[1])]*2
        x=alignment(ph,{'V'},j,[[],[]])
        assert x['strict']==(v=='V') and not x['stable']
        assert x['direct']==('unique' if v=='V' else 'abstention')
        assert not alignment(ph,{'V'},j,[['citation'],[]])['strict']
        assert not alignment(ph,{'V'},[j[0],dict(j[1],commun='X')],[[],[]])['strict']

def test_criteres_et_decomptes():
    assert matrix([('H','H')]*3)['kappa'] is None
    assert matrix([('H','H'),('H','F')])['kappa']==0
    assert matrix([])['accord'] is None
    assert outcome('1110','1111')=='R'
    assert outcome('1110','1110')=='='
    assert outcome('1000','1100')=='0'
    assert outcome('?','1110')=='?'
    assert extracts('mot court','mot supplémentaire')==['mot court','mot']
    assert flags('000000?0001')['externe_sans_refus']=='1'
    assert results(['H','H'],[[0,2,2,0],[0,4,0,0]])['eloignes']

@pytest.mark.parametrize('name',['arbitrages','tri','publication','../rapport','../../web'])
def test_aucun_export(name):
    with pytest.raises(ValueError): render(name,{},False)

def test_reproduction_et_denoms():
    d=objects()
    for k,obj in d.items(): render(k,obj)
    assert len(d['facteurs']['lignes'])==60
    assert len(d['mesures'])==27
    stats=d['statistiques']
    assert sum(r['editions']['05']['issues']['reserve'] for r in d['facteurs']['lignes'].values())==52
    assert sum(r['editions']['05']['issues']['alerte'] for r in d['facteurs']['lignes'].values())==21
    assert sum(m['controle']['strict'] for m in d['mesures'].values())==1
    assert sum(m['controle']['admis']=='unique' for m in d['mesures'].values())==12
    assert len(stats['tri_exploratoire']['retrait_inference'])==15
    assert sum(any(m['controle']['bascule']) for m in d['mesures'].values())==20
    assert sum(m['second']=='Claude' for m in d['mesures'].values())==12
    assert stats['fiches']['ensemble']['R']['mae']==17 and stats['fiches']['ensemble']['E']['mae']==4
    assert all(not read(D/(k+'.json'))['publication'] for k in d)
    for p in ['E','R','Codex','Gemini']:
        assert stats['fiches']['ensemble'][p]['inclus']==2
        assert stats['fiches']['ensemble'][p]['exclusions_partielles']==16
        assert stats['fiches']['ensemble'][p]['r1']['inclus']==18
        assert stats['mesures']['ensemble'][p]['label']['inclus']==27
        assert stats['mesures']['temoin'][p]['label']['inclus']==6
    assert all('masses' not in f for f in d['fiches'].values() if not f['complet'])
    for k,tab in d['contrastes'].items():
        for v in tab.values():
            for y in v.values():
                assert y['exposes'][1]+y['absents'][1]+y['inconnus']==(60 if k=='05' else 27)
