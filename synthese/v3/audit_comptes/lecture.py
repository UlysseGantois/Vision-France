"""Prépare ou soumet uniquement les pièces désignées, sans session reprise."""
from pathlib import Path
import json
import subprocess
import sys

HERE = Path(__file__).resolve().parent
phase = sys.argv[1]
assert phase in ('methode','rapport')
if phase == 'methode':
    data = json.loads((HERE.parents[1]/'scenarios-globaux.json').read_text(encoding='utf8'))
    pieces = []
    for p in data['programmes']:
        sim = p['simulation']
        pieces += [p['nom'],p['vision'],str([c['variante_id'] for c in p['choix']]),sim['arbitrage']]
        for nom, rows in (('temoin',sim['temoin']),('central',sim['chemins']['central'])):
            pieces.append(nom + ' 2027-32 (direct Md 2026, solde %, dette %) '+str([
                [r[k] for k in ('marge_directe','solde_pib_pct','dette_pib_pct')] for r in rows]))
    task = """Contredis indépendamment les choix structurants AVANT rédaction. Propose les tests discriminants et erreurs à éviter pour chacun des quatre scénarios et les comptes. Plan envisagé : distinguer témoin natif sans secteurs ni couverture (primaire en part tendancielle, intérêts endogènes, volumes +1%, prix +2%), convention à déficit constant, direct annuel, simulation et votes additionnels. R1 flux stricts sans analogie, R3 quatre masses sans accès aux fiches, R5 par bloc avec replis. Cherche les points où le cadre pourrait induire en erreur, les neutralisations et les ressources rares. Ne présume rien des pièces absentes."""
else:
    pieces = [(HERE/name).read_text(encoding='utf8') for name in ('rapport.md','annexe.md')]
    pieces.append('Extrait des tables annuelles, lignes 2032 et en-têtes dans l’ordre P1 à P4.\n'+
                  '\n'.join(x for x in (HERE/'trajectoires.md').read_text(encoding='utf8').splitlines()
                            if x.startswith(('| 2032 |','| Année |','## P'))))
    task = """Relis le rapport et ses annexes en contradicteur indépendant. Relève les erreurs démontrables, omissions et conclusions excessives en citant le passage, les calculs et la correction utile. Teste les quatre promesses avec une exigence égale, les différences de périmètre, hypothèses, bornes et décisions. Ne présume rien des pièces absentes."""
prompt = "Réponds en français sur ces pièces uniquement. Aucun outil, aucun accès disque ou web. Pas de rédaction de fichiers. 800 mots maximum. "+task+"\n\n"+"\n\n".join(pieces)
if '--envoyer' not in sys.argv:
    print(len(prompt))
    sys.exit()
proc = subprocess.run(['agy','--model','gemini-4-neon-high','--effort','high','--mode','plan',
    '--disable-slash-commands','--log-file',str(HERE/f'agy-{phase}.log'),
    '--print-timeout','300s','-p',prompt],cwd=HERE,stdout=subprocess.PIPE)
proc.check_returncode()
reply = proc.stdout.decode('utf8').strip()
if len(reply)<350:
    sys.exit(reply)
target = HERE/f'neon-{phase}.md'
tmp = target.with_suffix('.tmp')
tmp.write_text(reply+'\n',encoding='utf8')
tmp.replace(target)
print(reply)
