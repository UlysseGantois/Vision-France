"""Essais fictifs en centimes et simulations de seuils en Md€ 2026 à cinq ans."""
from pathlib import Path
import sys
from decimal import Decimal as D, ROUND_HALF_UP

ROOT = Path('synthese/v3/consolidation2b2')
sys.path[:0] = [str(Path.cwd()), str(ROOT.parent/'conception2b')]
from calcul import produire, calcul, hyp
from scripts.v30_paquets08 import put, read

def cents(x):
    return int((D(str(x))*100).to_integral_value(rounding=ROUND_HALF_UP))

def partager(net, fraction):
    x,y=net
    # Centime indivisible au premier sur la part calculée, solde exact au second.
    a=int((x+D(str(fraction))*(y-x)/2).to_integral_value(rounding=ROUND_HALF_UP))
    return [a,x+y-a]

def couples(ref):
    foyer=[ref['cas']['couple_'+k] for k in ('500','2000')]
    ressources=[[cents(x) for x in c['reference'][:2]] for c in foyer]
    impots=[[0,0],[0,117000//12]]
    droits=[[cents(x)-r for x,r in zip(c['B'],rs)] for c,rs in zip(foyer,ressources)]
    assert droits==[[14243,44243],[22500,0]]
    total=sum(map(sum,droits))
    assert total==80986
    cible=sum(ressources[0])+total
    offres={'B':droits}
    # Règle familiale usuelle, paramètres communs, puis deux égalisations du budget.
    for nom,seuil,pente in [('F1850',185000,100),('F2400',240000,75),
                            ('F2430',cible,100),('F2700',270000,75)]:
        offres[nom]=[]
        for rs in ressources:
            # Demi-droit arrondi au centime par personne (deux titulaires).
            part=int((D(max(0,seuil-sum(rs)))*pente/200).to_integral_value(rounding=ROUND_HALF_UP))
            offres[nom].append([part,part])
    assert [sum(map(sum,o)) for o in offres.values()]==[80986,22982,58486,80986,80986]
    out={}
    for mode,versements in offres.items():
        out[mode]=[]
        for i,(r,v,ir) in enumerate(zip(ressources,versements,impots)):
            net=[a+b-t for a,b,t in zip(r,v,ir)]
            acces={str(q):partager(net,q) for q in (0,.25,.4,1)}
            assert all(sum(a)==sum(net) for a in acces.values())
            if mode in ('B','F2430'):
                avant=ref['enveloppe_egale'][str(i)+'-'+mode[0]]
                assert net+[acces['1'][0]]==list(map(cents,avant))
            out[mode].append(dict(R=r,versement=v,IR=ir,menage=sum(net),acces=acces))
    def minimum(m,q):
        return min(min(x['acces'][str(q)]) for x in out[m])
    assert [(minimum('B',q),minimum('F2430',q)) for q in (0,.4,1)]==[(105252,90000),(107252,109502),(110252,121502)]
    assert out['B'][0]['acces']['0.25'][1]==out['F2430'][0]['acces']['0.25'][1]
    # Croisement avant que le minimum familial passe au premier ménage.
    s=D(105252-90000)/D(50125-5000)
    assert 0<s<D(101502-90000)/D(50125-20000)<1
    return dict(centimes=out,partage_bascule_avant_arrondi=float(s))

def finances(ref):
    params=[{k:v[i] for k,v in hyp.items()} for i in range(3)]
    plein=[calcul(**(p|dict(recours=1))) for p in params]
    couts=[b['depense'] for b in plein]
    assert plein[1]==ref['plein_recours_central']
    # Le retrait intégral de la prise en charge publique sur l'activité est une hypothèse.
    bases={'IR17':(92.6,.17),'IR22':(92.6,.22),'activite':(110.670-.432,.19),'IS':(70.5,.27)}
    def stress(rep,t,f,r,d):
        s=rep*f
        base=s*r
        perte=s*(1-r)
        ajout=t*base
        diff=ajout-perte
        taux=(d+perte)/base
        assert abs(base*taux-perte-d)<1e-10
        assert abs(diff-s*((1+t)*r-1))<1e-10
        return {k:round(x,6) for k,x in dict(assiette_avant=s,assiette_apres=base,
            ajout=ajout,perte=perte,differentiel=diff,solde_partiel=diff-d,
            taux_sans_perte_pct=100*d/base,taux_requis_pct=100*taux,
            retention_requise_pct=100*(d/s+1)/(1+t)).items()}|dict(solde_complet=None)
    essais={}
    for nom,(rep,t) in bases.items():
        diag=[stress(rep,t,p['base'],p['comportement'],d) for p,d in zip(params,couts)]
        # Tous les croisements de dépense, de niveau de base et de rétention.
        grille=[[[stress(rep,t,f,r,d)['solde_partiel'] for r in hyp['comportement']]
                 for f in hyp['base']] for d in couts]
        assert [grille[i][i][i] for i in range(3)]==[a['solde_partiel'] for a in diag]
        if nom.startswith('IR'):
            for a,x in zip(diag,ref['test_erosion_ir']):
                assert abs(a['solde_partiel']-x['solde_plein'+nom[2:]])<2e-6
        essais[nom]=dict(repere=round(rep,3),taux=t,plein=diag,
            solde_par_cout_base_retention=grille,
            central_retention94=stress(rep,t,.98,.94,couts[1]),
            solde_recours_initial=[round(a['differentiel']-b['depense'],6)
                for a,b in zip(diag,ref['budgets'])])
    assert essais['IR22']['central_retention94']['solde_partiel']==ref['solde_plein22_retention94']
    return dict(couts_pleins=plein,couts_initiaux=ref['budgets'],hypotheses=hyp,essais=essais)

def resultats():
    ref=produire()
    assert ref==read(ROOT.parent/'conception2b/resultats.json')
    pentes=[]
    for taux in (50,75,100):
        def final(r):
            return r+max(1200-r,0)*taux/100
        assert final(1200)==1200 and final(100)-final(0)==100-taux
        pentes.append(dict(pente=taux,minimum=final(0),a_900=final(900),gain_100=final(1000)-final(900)))
    return dict(couples=couples(ref),carriere=ref['carriere'],marge=ref['priorites'],
                pentes=pentes,finances=finances(ref))

if __name__=='__main__':
    if not __debug__: raise RuntimeError('Assertions requises')
    data=resultats()
    dest=ROOT/'resultats.json'
    if sys.argv[1:]==['--ecrire'] and not dest.exists():
        put(dest,data)
    assert read(dest)==data
    print('Cas 1, 3, 5, pentes, partages et 108 soldes à plein recours conformes.')
