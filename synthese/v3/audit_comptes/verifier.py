"""Audit B hors ligne, à lancer avec uv run --no-sync python -B."""
import argparse
import csv
import io
import json
import subprocess
import sys
from collections import Counter
from decimal import Decimal as D
from pathlib import Path
from jsonschema import Draft202012Validator

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT / 'scripts'))
from audit_manifests import OUT, build_audit, read_json, require
import simulate_macro_trajectories as sim
import arbitrages_macro
import replis_macro
from validate_politique import verify_alignment, transferable_budget
from porte_juridique import evaluer_porte_juridique

BASE = 'de332ecf0de9630db18c6d3b0dfa369f6d72a955'
POSTES = ('fonctionnement', 'investissement', 'transferts')


def identique(path):
    name = path.relative_to(ROOT).as_posix()
    ref = subprocess.check_output(['git', 'show', BASE + ':' + name], cwd=ROOT)
    require(path.read_bytes().replace(b'\r\n', b'\n') == ref.replace(b'\r\n', b'\n'),
            'Différence avec de332ec dans ' + name)


def references():
    files = [ROOT / 'themes/taxonomy.json', ROOT / 'schemas/manifest.schema.json',
             ROOT / 'schemas/alignement_politique.schema.json', ROOT / 'politique/protocole_v3.json']
    files += [OUT / (n + '.json') for n in ('registre-dependances', 'matrice-dependances',
             'modele-macro', 'scenarios-globaux', 'ventilation-programmes')]
    files += [ROOT / 'scripts' / (n + '.py') for n in ('simulate_macro_trajectories',
              'passage_budgetaire', 'arbitrages_macro', 'replis_macro', 'audit_manifests',
              'dependency_registry', 'porte_juridique', 'validate_politique')]
    for path in files:
        identique(path)
    variants = {}
    for theme in read_json(files[0])['themes']:
        tid = theme['id']
        path = ROOT / 'themes' / tid / 'manifest.json'
        identique(path)
        doc = read_json(path)
        require(len(doc['variantes']) == 4 and doc['theme_id'] == tid, tid)
        for v in doc['variantes']:
            require(set(v['contraintes_juridiques']) == {'niveau_normatif','blocages_identifies'},
                    'Revoir la couverture R5')
            variants[tid, v['id']] = v
    programmes = read_json(OUT / sim.S)['programmes']
    choix = [(c['theme_id'], c['variante_id']) for p in programmes for c in p['choix']]
    require(len(variants) == len(choix) == 72 and set(choix) == set(variants), 'Choix altérés')
    require(sum(len(p['conditions_suspensives']) for p in programmes) == 109, 'Conditions')
    europe = HERE.parent / 'pilote/europe31a/pieces/comptes.json'
    identique(europe)
    doc = read_json(europe)
    etats = Counter()
    for v in doc['visions']:
        compte = variants[doc['theme_id'],v['id']]['impact_budgetaire_annuel_mdeur']
        for ligne in v['lignes']:
            require(ligne['transfert_budgetaire'] is None, 'Transfert externe du 18')
            etats[ligne['refus_du_prerequis']] += 1
        for poste in ('depenses','recettes'):
            total = sum(l['montants'][1] for l in v['lignes']
                        if (l['nature']=='recettes') == (poste=='recettes'))
            require(total == v[poste][1] == compte[poste+'_central'], v['id'])
    require(etats == {'autonome':10,'suspendu':6,'indéterminé':2}, 'Blocs du 18')
    print('Base complète identique (CRLF neutralisé) · 72 variantes, 72 choix et ajustements, '
          'corrections, calendriers, 109 conditions, barèmes et moteur. R5 détaillé absent des 72.')


def contrats():
    # Uniquement les fonctions pures sur contre-exemples construits, aucune lecture de fiches.
    t, u = '04-transports-mobilites', '06-travail-retraites'
    amounts = {'acces-garanti': {'_mecanismes':['exemple']}}
    f1 = dict(mesure_index=1, poids_pct=25, theme_cible=u, proprietaire_comptable=u, motif='Essai')
    part = dict(variante_id='acces-garanti', poids_pct=25)
    link = dict(mode='unique', ponderation_variantes=[part], hors_spectre_pct=25,
                hors_spectre_etabli_pct=25, indetermine_pct=25, reoriente_inter_themes_pct=25,
                degre_proximite='partiel', convergences=['Test'], divergences_et_hors_spectre=['Test'],
                angles_morts=['Test'], chiffrage_interpole=None, reorientations_f1=[f1],
                transfert_budgetaire=dict(statut='non_transferable', mecanismes_couverts=[],
                perimetre_identique=False, financements_documentes=False, calibrage_comparable=False,
                justification='Aucun montant transféré'))
    schema = read_json(ROOT/'schemas/alignement_politique.schema.json')
    validator = Draft202012Validator({'$defs':schema['$defs'], '$ref':'#/$defs/rattachement'})
    validator.validate(link)
    nd = dict(link, mode='non_documente', degre_proximite='non_documente', convergences=[],
              divergences_et_hors_spectre=[], ponderation_variantes=[], reorientations_f1=[],
              hors_spectre_pct=None, hors_spectre_etabli_pct=None, indetermine_pct=None,
              reoriente_inter_themes_pct=None)
    validator.validate(nd)
    require(not validator.is_valid(dict(nd,indetermine_pct=0)), 'Null R3 remplacé par zéro')

    def test(value, ok):
        try:
            verify_alignment(value, amounts, t, n_measures=4)
        except ValueError:
            require(not ok, 'Cas admissible refusé')
        else:
            require(ok, 'Anomalie synthétique acceptée')
    test(link, True)
    test(nd, True)
    # Limite de la référence à signaler si elle est levée à l'avenir.
    incoherent = dict(nd, reorientations_f1=[f1])
    validator.validate(incoherent)
    test(incoherent, True)
    for delta in (dict(indetermine_pct=24), dict(indetermine_pct=26), dict(hors_spectre_pct=40),
                  dict(reorientations_f1=[]), dict(reorientations_f1=[dict(f1,proprietaire_comptable=t)]),
                  dict(reorientations_f1=[dict(f1,poids_pct=10)]*2),
                  dict(exclusions_f3=[dict(mesure_index=1,code='F3-P')]),
                  dict(chiffrage_interpole=0),
                  dict(transfert_budgetaire={'statut':'integral_transferable'})):
        test(dict(link, **delta), False)
    test(dict(link, mode='hors_spectre', ponderation_variantes=[], hors_spectre_pct=0,
              hors_spectre_etabli_pct=0, indetermine_pct=0, reoriente_inter_themes_pct=0,
              reorientations_f1=[], exclusions_f3=[dict(mesure_index=i, code='F3-P')
                                                  for i in range(1,5)]), True)
    for statut in ('non_transferable','indetermine','partiel_identifie'):
        tb = dict(statut=statut, mecanismes_couverts=['exemple'])
        card = dict(statut_qualification='qualifiee_v3', theme_id=t, mesures_phares=[None]*4,
                    rattachement_vision_france=dict(link,transfert_budgetaire=tb))
        require(transferable_budget(card, amounts) is None, 'Transfert sans table')
    tb = dict(statut='partiel_identifie', mecanismes_couverts=['exemple'])
    dep = dict(min=1,central=2,max=3)
    rec = dict(min=2,central=3,max=4)
    ligne = dict(variante_id='acces-garanti',mecanisme='exemple',depenses=dep,recettes=rec)
    table = dict(lignes=[ligne],depenses=dep,recettes=rec,solde_net=dict(min=-1,central=1,max=3))
    for valeur,ok in ((table,True),(dict(table,lignes=[ligne,ligne]),False),
                      (dict(table,solde_net=dict(min=1,central=1,max=1)),False),
                      (dict(table,lignes=[dict(ligne,mecanisme='absent')]),False)):
        test(dict(link, transfert_budgetaire=dict(tb,table_externe_reconciliee=valeur)),ok)
    for extra, attendu, ids in (({}, 0, []), ({'montant_repli_central':0}, 0, ['F']),
                                ({'repli_indetermine':True}, None, [])):
        niveau = 'loi_ordinaire'
        flux = dict(id='F', type_flux='depense', conditionnel=True, conditions_requises=['C'],
                    montant_mdeur_central=1, **extra)
        resultat = evaluer_porte_juridique(dict(niveaux_normatifs_r5=[niveau],
                    conditions_juridiques=[dict(id='C', niveau_normatif=niveau)], flux_juridiques=[flux]))
        require([resultat[k]['solde_net_central'] for k in ('a_droit_constant','apres_realisation',
                'refus_repli')] == [0,-1,attendu] and resultat['refus_repli']['flux_repli']==ids, 'R5')
    print('R1/R3/R5 · tests fonctionnels synthétiques, aucune conclusion par fiche.')


def proche(x, y):
    require(abs(x-y) < D('0.000002'), f'Identité comptable rompue {x} ≠ {y}')


def registre(params, programmes):
    buf = io.StringIO(newline='')
    writer = csv.writer(buf, lineterminator='\n')
    writer.writerow(['cle','theme','variante','poste','ligne','2028','2029','2030','2031','2032',
                     'base_ou_limite','condition_ou_ajustement','transfert_externe'])
    rows = params['assiettes']
    require(Counter(x['nature'] for x in rows) == {'recette':45,'perte':8,'economie':5}
            and len({x['cle'] for x in rows})==50, 'Assiettes')
    for p in programmes:
        z = p['simulation']
        code = z['code']
        cumul = [D(0)]*5
        for c in p['choix']:
            key = code+'-'+c['theme_id'][:2]
            civil = params['depenses_civiles'][key]
            def ajouter(poste, ligne, profil, calcul, condition, signe):
                writer.writerow([key,c['theme_id'],c['variante_id'],poste,ligne,*profil,calcul,condition,
                                 'non instruit'])
                for j, montant in enumerate(profil):
                    cumul[j] += signe * montant
            for k in POSTES:
                ajouter(k, 'avant économies', civil[k], civil['calcul'], c['ajustement'], -1)
            for x in rows:
                if x['cle'] == key:
                    ajouter(x['nature']+' '+x.get('poste',''), x['nom'],
                            [v*x['manifeste'] for v in x['profil']], x['calcul'], x['condition'], 1)
        for montant, x in zip(cumul,z['chemins']['central'][1:],strict=True):
            proche(montant, x['marge_directe'])
    return buf.getvalue()


def blocs(programmes):
    """Un préalable par couple retenu. Ne pas répéter de montant entre conditions."""
    reg = read_json(OUT / 'registre-dependances.json')['dependances']
    mat = {x['id']:x for x in read_json(OUT / 'matrice-dependances.json')['dependances_bloquantes']}
    buf = io.StringIO(newline='')
    writer = csv.writer(buf, lineterminator='\n')
    writer.writerow(['cle','dependance','variante','theme_cible','variante_cible','classe',
                     'condition','avant_execution','si_echec','montant_repli_R5'])
    vus = set()
    for p in programmes:
        choix = {x['theme_id']:x['variante_id'] for x in p['choix']}
        gates = {x['id']:x for x in p['conditions_suspensives']}
        for d in reg:
            if choix[d['theme_source']] != d['variante']:
                continue
            ident = d['id']
            key = p['simulation']['code']+'-'+d['theme_source'][:2]
            row = mat[ident]
            cible = choix[d['theme_cible']]
            require((ident in gates) == (cible in row['sous_conditions']), ident)
            statut = gates[ident]['criticite'] if ident in gates else 'compatible'
            writer.writerow([key,ident,d['variante'],d['theme_cible'],cible,statut,d['condition'],
                             row['avant_execution'],row['si_echec'],'non intégré au manifeste'])
            require(ident not in vus, ident)
            vus.add(ident)
    require(len(vus)==113,'Blocs incomplets')
    return buf.getvalue()


def tableaux(params, programmes, results):
    lines = ['# Comptes annuels des quatre scénarios', '',
        '**[Estimation ordre de grandeur]** Rejeu du moteur de de332ec. Les flux directs, le PIB réel additionnel, les retours sur prélèvements et les gains du vote sont en Md€ 2026. Encours, intérêts, solde et ajustement stock-flux (ASF) en Md€ courants. Ratios en % du PIB, écarts de ratio en points. Les écarts comparent les niveaux de la même année au témoin. Arrondis après calcul.', '',
        '## 1 · Témoin commun et convention du § 9.2', '']
    def table(headers, data):
        lines.extend(['| '+headers+' |','|'+'---|'*(headers.count('|')+1)])
        for label, *vals in data:
            lines.append('| '+str(label)+' | '+' | '.join(f'{v:.3f}'.replace('.',',') for v in vals)+' |')
        lines.append('')
    t = next(iter(results.values()))['temoin']
    require(all(z['temoin']==t for z in results.values()), 'Témoins divergents')
    fixe = D(122)
    rows = []
    for j,r in enumerate(t):
        if j:
            fixe = fixe/D('1.0302')+5
            require(all(r[k]==0 for k in ('marge_directe','effet_activite','retour_po',
                    'ajustement_stock_flux','mesures_depenses','mesures_recettes','financement')), 'Témoin')
            proche(r['dette'],t[j-1]['dette']-r['solde'])
        rows.append([r['annee'],r['pib_nominal'],r['solde_primaire'],r['interets'],r['solde'],
                     r['solde_pib_pct'],r['dette'],r['dette_pib_pct'],fixe])
    table('Année | PIB courant | Primaire | Intérêts | Solde | Solde % | Dette | Dette % | Dette % si déficit 5 %', rows)
    for p in programmes:
        z = results[p['id']]
        code = z['code']
        central = z['chemins']['central']
        require(z['sans_couverture']==[{k:v for k,v in x.items() if k!='surcout_oat'}
                                       for x in central], 'Couverture au centre')
        lines += ['## '+code+' · '+p['nom'], '', '### 2 · Effet direct annuel', '',
                  'Dépenses additionnelles nettes des économies. F, I et T désignent fonctionnement, investissement et transferts. Une perte de recettes est déjà déduite. Le direct vaut recettes moins F, I et T. Les actifs financiers passent par l’ASF.', '']
        rows, ecarts, ratios, votes = [], [], [], []
        for j,(s,x,b) in enumerate(zip(z['comptes_sectoriels'],central[1:],t[1:],strict=True),1):
            y = x['annee']
            direct = x['marge_directe']
            proche(direct,s['recettes']-sum(s[k] for k in POSTES))
            rows.append([y,*(s[k] for k in POSTES),s['recettes'],direct,x['ajustement_stock_flux']])
            prix = x['indice_prix']
            require(prix==b['indice_prix'], 'Prix différents')
            di = x['interets']-b['interets']
            ds = x['solde']-b['solde']
            proche(ds,prix*(direct+x['retour_po'])-di)
            proche(x['dette'],central[j-1]['dette']-x['solde']+x['ajustement_stock_flux'])
            ecarts.append([y,x['effet_activite'],x['retour_po'],di,x['solde'],ds,x['solde_pib_pct'],
                           x['solde_pib_pct']-b['solde_pib_pct']])
            dd = x['dette']-b['dette']
            num = 100*dd/b['pib_nominal']
            den = 100*x['dette']*(1/x['pib_nominal']-1/b['pib_nominal'])
            delta = x['dette_pib_pct']-b['dette_pib_pct']
            proche(num+den,delta)
            ratios.append([y,x['dette'],dd,num,den,x['dette_pib_pct'],delta])
        table('Année | F | I | T | Recettes | Direct | ASF courant', rows)
        lines += ['### 3 · Solde et dette simulés', '',
                  'Δ solde = indice des prix × (direct + retour sur prélèvements) − Δ intérêts. Dette finale = dette précédente − solde + ASF. Effet encours = 100 × Δ dette / PIB témoin. Effet PIB = 100 × dette du scénario × (1/PIB scénario − 1/PIB témoin), en valeurs courantes. Les deux effets s’additionnent.', '']
        table('Année | Δ PIB réel | Retour | Δ intérêts | Solde | Δ solde | Solde % | Δ points',ecarts)
        table('Année | Dette | Δ dette | Effet encours | Effet PIB | Dette % | Δ points',ratios)
        lines += ['Dette en 2032 sous les sensibilités natives. Le témoin central ne subit aucun choc de taux. Les colonnes de stress sont des niveaux.', '']
        table('Réponse | 75 % | 125 % | +50 pb | +100 pb | Prudent | Favorable | Sans produits sectoriels | Choc combiné',
              [[code,*(z['sensibilite_multiplicateurs'][k][-1] for k in ('reponse_75','reponse_125')),
               *(z['chemins'][k][-1]['dette_pib_pct'] for k in ('plus50','plus100')),
               *(z[k][-1]['dette_pib_pct'] for k in ('prudent','favorable','sans_produits_sectoriels','choc_combine'))]])
        v = params['arbitrages_complementaires']['programmes'][code]
        lines += ['### 4 · Vote supplémentaire éventuel', '', v['incidence'], '',
                  'Points supplémentaires de CSG activité, TVA normale et minoration de revalorisation. Reprise en Md€ 2026 incluse dans le gain. Le gain est additionnel au direct du scénario. Le report décale la mise en œuvre au sens du script arbitrages_macro, avec reprise au niveau du millésime courant.','']
        for l,r in zip(v['leviers'],v['chemins']['vote'][:5],strict=True):
            proche(l['bornes'][1],r['gain_direct'])
            votes.append([l['annee'],l['csg_points'],l['tva_points'],l['sous_indexation_points'],
                          l['reprise'],*l['bornes'],-r['deficit_pib_pct'],r['dette_pib_pct']])
        table('Année | CSG | TVA | Pension | Reprise | Gain bas | Gain central | Gain haut | Solde % | Dette %',votes)
        table('Option | Solde % 2032 | Dette % 2032 | Solde % 2037 | Dette % 2037',
              [[nom,-path[4]['deficit_pib_pct'],path[4]['dette_pib_pct'],-path[9]['deficit_pib_pct'],
                path[9]['dette_pib_pct']] for nom,path in v['chemins'].items()])
        repli = params['replis_complementaires']['programmes'][code]
        lines += ['Prolongation conventionnelle du scénario après 2032. '+v['hypothese'], '',
                  'Report matériel testé séparément sous stress. '+repli['report'], '',
                  'Autre décision après vote. '+repli['decision']+' Plafond annuel de '+str(repli['plafond']).replace('.',',')+' Md€ 2026 en 2037.','']
    return '\n'.join(lines)


def verifier_rapport(params, programmes):
    """Les cinq tableaux de synthèse par panier sont lus comme des nombres, avant arrondi à 0,01."""
    rows = (HERE / 'rapport.md').read_text(encoding='utf8').splitlines()
    for p in programmes:
        z = p['simulation']
        code = z['code']
        central = z['chemins']['central']
        x, t = central[-1], z['temoin'][-1]
        directs = [y['marge_directe'] for y in central[1:]]
        vote = params['arbitrages_complementaires']['programmes'][code]
        l, path = vote['leviers'][-1], vote['chemins']['vote']
        repli = params['replis_complementaires']['programmes'][code]
        expected = [
            [*directs, sum(directs)],
            [x['solde_pib_pct'],x['solde_pib_pct']-t['solde_pib_pct'],x['solde']-t['solde'],
             x['dette']-t['dette'],x['dette_pib_pct'],x['dette_pib_pct']-t['dette_pib_pct']],
            [x['marge_directe']+z['comptes_sectoriels'][-1]['investissement'],x['ajustement_stock_flux'],
             z['sensibilite_multiplicateurs']['reponse_75'][-1],z['prudent'][-1]['dette_pib_pct'],
             z['favorable'][-1]['dette_pib_pct']],
            [l['csg_points'],l['tva_points'],*l['bornes'],*(path[j]['deficit_pib_pct'] for j in (1,4,9)),
             path[4]['dette_pib_pct']],
            [params['tva']['taux_depart_pct'] + (3 if code=='P3' else 0) + l['tva_points'],l['reprise'],
             l['retraites_nettes'],path[4]['effet_activite']-x['effet_activite'],path[1]['ecart_ue_cumule'],
             path[9]['dette_pib_pct'],repli['suite'][-1]['dette_pib_pct']]]
        lines = [row for row in rows if row.startswith('| '+code+' |')]
        for line, numbers in zip(lines,expected,strict=True):
            raw = line.split('|',2)[2].replace('−','-').replace(',','.')
            values = [D(x) for x in raw.split() if x not in ('|','/','→','%')]
            for displayed, target in zip(values,numbers,strict=True):
                require(abs(displayed-target) <= D('0.005'), f'{line} · {displayed} ≠ {target}')
    print('20 lignes des cinq tableaux P1–P4 du rapport vérifiées à 0,005 près.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--generer', action='store_true', help='Écrire seulement les trois tables locales')
    args = parser.parse_args()
    references()
    contrats()
    model = read_json(OUT / sim.M)
    params = model['simulation']
    s = read_json(OUT / sim.S)
    programmes = s['programmes']
    results = sim.verify(build_audit(), model, s, read_json(OUT / sim.bridge.BRIDGE))
    alt = arbitrages_macro.calculer(programmes, model)
    require(alt==params['arbitrages_complementaires'] and
            replis_macro.calculer(alt,model)==params['replis_complementaires'], 'Votes ou replis')
    import dependances
    bilan = dependances.verifier()
    verifier_rapport(params,programmes)
    for nom, data in [('flux.csv',registre(params,programmes)), ('blocs.csv',blocs(programmes)),
                      ('trajectoires.md',tableaux(params,programmes,results))]:
        target = HERE/nom
        if args.generer:
            tmp = target.with_suffix('.tmp')
            tmp.write_text(data,encoding='utf8')
            require(tmp.read_text(encoding='utf8')==data and len(data)>1000,'Écriture')
            tmp.replace(target)
        require(target.read_text(encoding='utf8')==data, 'Table locale périmée '+nom)
    print('Rejeu exact du moteur, des votes et des replis. 274 lignes de flux et 20 ponts annuels vérifiés.')
    print(json.dumps(bilan, ensure_ascii=False, default=str))


if __name__ == '__main__':
    main()
