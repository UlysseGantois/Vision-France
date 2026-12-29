"""Depuis la racine, uv run --no-sync python synthese/v3/conception2b/calcul.py [--ecrire]."""
from decimal import Decimal as D, ROUND_HALF_UP
from itertools import product
from pathlib import Path
import json
import sys

ROOT = Path(__file__).parent
def cent(x):
    return float(D(str(round(x, 6))).quantize(D("0.01"), rounding=ROUND_HALF_UP))

def cas(p, complet, conjoint=None, partage=0, residence=True, recours=True, unique=False):
    """P et R coïncident hors ASPA dans les cas types, conjoint sans carrière complète."""
    couple = conjoint is not None
    h = p + (conjoint or 0)
    aspa = max((1620.18 if couple else 1043.59) - h, 0) if residence and recours else 0
    if unique and couple:
        aspa = min(1043.59, aspa)
    def part(amount):
        # Convention de test : centime impair au premier titulaire.
        return cent(cent(amount)/2)
    ra = cent(p + (part(aspa) if couple and not unique else aspa))
    rb = cent(h + aspa - ra)
    a = max(1200-p, 0) if complet else 0
    b = lambda r: cent(.75 * max(1200-r, 0)) if residence else 0
    f = max((1850 if couple else 1200) - h - aspa, 0) if residence else 0
    def ligne(x, y):
        return [cent(ra+partage+x), cent(rb-partage+y), cent(h+aspa+x+y)]
    def foyer(base):
        residu = max(f-base, 0)
        premier = part(residu) if couple else cent(residu)
        return ligne(base+premier, cent(residu-premier))
    return dict(aspa=cent(aspa), reference=ligne(0,0), A=ligne(a,0),
                B=ligne(b(ra),b(rb) if couple else 0), C=foyer(a), foyer=foyer(0))

# Hypothèses de stress. Les montants, fractions et moyens ne sont pas des observations.
hyp = dict(stock=[1,1.07,1.14], eligibles=[.15,.23,.34], recours=[.65,.85,1],
           r_moyen=[920,800,640], minutes=[30,60,120], cout_h=[40,50,60],
           equipes=[10,20,40], cout_equipe_M=[.5,1,1.5], base=[1,.98,.90],
           comportement=[1,.95,.85])
def calcul(stock,eligibles,recours,r_moyen,minutes,cout_h,equipes,cout_equipe_M,
           base,comportement,taux=.75,majoration_ir=.17):
    pop=(3.992+3.661+7.686)*stock
    payes=pop*eligibles*recours
    unite=taux*(1200-r_moyen)
    brut=payes*12*unite/1000
    # Temps annuel rapporté aux éligibles, incluant la recherche des absents.
    gestion=pop*eligibles*minutes/60*cout_h/1000
    investissement=equipes*cout_equipe_M/1000
    dep=brut+gestion+investissement
    assiette=92.6*base*comportement
    recettes=majoration_ir*assiette
    return {k:round(v,6) for k,v in dict(pop_M=pop,verses_M=payes,unite=unite,
        brut=brut,remplace=0,economies=0,gestion=gestion,investissement=investissement,
        depense=dep,assiette=assiette,recettes=recettes,solde=recettes-dep,
        taux_equilibre_pct=dep/assiette*100,seuil_eligibles_pct=(recettes-investissement)
        *100000/(pop*(recours*12*unite+minutes/60*cout_h))).items()}

def produire():
    params=[{k:v[i] for k,v in hyp.items()} for i in range(3)]
    budgets=[calcul(**p) for p in params]
    milieu=params[1]
    sens={k:[calcul(**(milieu|{k:x}))['solde'] for x in v] for k,v in
          (hyp|dict(taux=[.5,.75,1],majoration_ir=[.10,.15,.17,.20])).items()}
    tests={k:cas(900,**v) for k,v in {
        'Anna':dict(complet=True),'Joel':dict(complet=False),
        'Anna_depart':dict(complet=True,residence=False),
        'Joel_depart':dict(complet=False,residence=False),
        'sans_demande':dict(complet=True,recours=False),
        'couple_500':dict(complet=True,conjoint=500),
        'couple_unique_ASPA':dict(complet=True,conjoint=500,unique=True),
        'couple_2000':dict(complet=True,conjoint=2000),
        'partage_300':dict(complet=True,conjoint=2000,partage=300)}.items()}
    tests['absorption']=cas(1100,True,600)
    tests['partielle']=cas(1100,True,700)
    tests['carriere_seule']=cas(900,True,2000,recours=False)
    for i,q in product(range(0,2001,50),repeat=2):
      for p in (i,i+.01):
        t=cas(p,True,q)
        for k in ('reference','A','B','C','foyer'):
            x,y,z=t[k]
            assert x>=0 and y>=0 and cent(x+y)==z
        assert t['C'][2]==max(t['A'][2],1850)
        assert t['B'][2]>=t['reference'][2]
    for k in ("B","C","foyer"):
        x,y,z=cas(900.01,True,500)[k]
        assert cent(x+y)==z
    assert tests['Anna']['B']==tests['Joel']['B']==[1160.9,0,1160.9]
    assert tests['Anna_depart']['A'][0]==1200 and tests['Joel_depart']['B'][0]==900
    assert tests['couple_500']['aspa']==220.18 and tests['partage_300']['B']==[1425,1700,3125]
    assert tests['couple_2000']['C']==[1200,2000,3200]
    assert tests['absorption']['C'][2]==tests['absorption']['foyer'][2]
    for b in budgets:
        assert abs(b['solde']-b['recettes']+b['depense'])<2e-6
        assert abs(b['depense']-sum(b[i] for i in ('brut','gestion','investissement')))<2e-6
    rang=dict(garantie=100000*100*12/1e9,soins=25000*3*1600/1e9,
              baisse=120e9*.001/1e9)
    assert all(v==.12 for v in rang.values())
    carriere={}
    for manque,credit,doublon in [(0,0,0),(1,0,0),(1,1,0),(2,1,0),(1,1,1),(9,9,0)]:
        residuel=min(8,max(credit-doublon,0))
        c=cas(900,residuel>=manque)
        carriere[f"{manque}/{credit}/{doublon}"]=[c[k][0] for k in ("A","B","C","foyer")]
    assert carriere["1/1/0"]==carriere["0/0/0"]
    assert carriere["1/1/1"]==carriere["2/1/0"]==carriere["9/9/0"]==carriere["1/0/0"]
    plein=calcul(**(milieu|dict(recours=1)))
    assert plein["solde"]>0 and calcul(**(milieu|dict(recours=1,majoration_ir=.15)))["solde"]<0
    fiscal=[]
    for p,b in zip(params,budgets):
        perte=92.6*p["base"]*(1-p["comportement"])
        plein_cout=calcul(**(p|dict(recours=1)))["depense"]
        fiscal.append(dict(perte_ir=round(perte,6),recettes_net17=round(b["recettes"]-perte,6),
            solde_net17=round(b["solde"]-perte,6),
            solde_plein17=round(b["recettes"]-perte-plein_cout,6),
            recettes_net22=round(b["assiette"]*.22-perte,6),
            seuil_net17=round(100000*(b["recettes"]-perte-b["investissement"])/(b["pop_M"]*(12*b["unite"]+p["minutes"]/60*p["cout_h"])),6),
            seuil_net22=round(100000*(b["assiette"]*.22-perte-b["investissement"])/(b["pop_M"]*(12*b["unite"]+p["minutes"]/60*p["cout_h"])),6),
            solde_plein22=round(b["assiette"]*.22-perte-plein_cout,6),
            taux_plein_pct=round(100*(plein_cout+perte)/b["assiette"],6)))
    assert [round(x,2) for x in (plein["seuil_eligibles_pct"],fiscal[1]["seuil_net17"],fiscal[1]["seuil_net22"])]==[24.43,16.86,24.05]
    # Deux ménages, même budget, IR annuel fictif de 1 000 pour le second.
    a,h=tests["couple_500"],tests["couple_2000"]
    transfert=cent(sum(c["B"][2]-c["reference"][2] for c in (a,h)))
    cible=cent(a["reference"][2]+transfert)
    assert cible==2430.04 and cible<h["reference"][2]
    egal={}
    for i,c in enumerate((a,h)):
        for mode in ("B","F"):
            x,y=c["B" if mode=="B" else "reference"][:2]
            if mode=="F" and i==0:
                x,y=x+transfert/2,y+transfert/2
            y-=i*1170/12
            egal[f"{i}-{mode}"]=[cent(x),cent(y),cent((x+y)/2)]
    assert sum(sum(egal[f"{i}-B"][:2]) for i in (0,1))==sum(sum(egal[f"{i}-F"][:2]) for i in (0,1))
    retention94=round(92.6*.98*(1.22*.94-1)-plein["depense"],6)
    assert round(retention94,2)==-.48
    return dict(enveloppe_egale=egal,solde_plein22_retention94=retention94,test_erosion_ir=fiscal,carriere=carriere,plein_recours_central=plein,
                demarrage_M=[2*p['equipes']*p['cout_equipe_M'] for p in params],
                effet_aspa_M=[round(100000*200*12*x/1e6,3) for x in (1,-.75,.25)],
                hypotheses=hyp,budgets=budgets,solde_a_un_facteur=sens,
                cas=tests,priorites=rang,
                soldes_croises=[[round(r['recettes']-d['depense'],6) for r in budgets] for d in budgets])

if __name__=='__main__':
    if not __debug__: raise RuntimeError("Assertions requises")
    p=ROOT/'resultats.json'
    data=produire()
    if sys.argv[1:]==['--ecrire']:
        tmp=p.with_suffix('.json.tmp')
        tmp.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf8',newline='\n')
        assert json.loads(tmp.read_text(encoding='utf8'))==data
        tmp.replace(p)
    assert data==json.loads(p.read_text(encoding='utf8'))
    print('Comptes, cas, 3 362 couples et tests de rang conformes.')
