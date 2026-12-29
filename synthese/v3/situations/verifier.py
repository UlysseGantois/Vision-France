"""Rejeu local sans appel de modèle, depuis la racine du dépôt."""
import sys
import subprocess
from campagne import D, root, read, sha, put
from reference import controle, exiger
from livraison import controle as livrer, cible
import re
from lectures import ORDRE


def verifier():
    exiger(__debug__, "Activer les assertions")
    ref = controle()
    exiger(ref == read(D/'reference.json'), "Référence locale")
    state = read(D/'reprise.json')
    exiger(list(state) == [root(n).name for n in ORDRE], "Ordre des thèmes")
    exiger(all(d['choix'] is None and d['motif'] is None for d in read(D/'arbitrages.json')['decisions']), "Décision anticipée")
    partiel = '--partiel' in sys.argv
    ns = [k[:2] for k,v in state.items() if v['statut']=='examiné']
    exiger(ns and (partiel or ns == ORDRE), "Thèmes incomplets")
    for n in ns:
        row=state[root(n).name]
        exiger(row['etape_validee'] and row['prochaine_action'] and not row['blocage'],n)
        for link in row['preuves']:
            exiger((D/link).is_file(), link)
    result = livrer(ns,partiel)
    exiger(not result['erreurs'], str(result['erreurs']))
    args = ['--partiel'] if partiel else []
    subprocess.run([sys.executable,str(D/'carte.py'),'--verifier',*args],check=True)
    if not partiel:
        for nom in ('README.md','bilan.md','transversales.md','cartographie.md'):
            page=D/nom
            texte=page.read_text(encoding='utf8')
            for lien in set(re.findall(r'\]\(([^)\s]+)', texte)):
                if lien == 'scelles.json' and sys.argv[1:] == ['initialiser'] and not (D/lien).exists():
                    continue  # Le sceau sera écrit après les autres vérifications.
                if not lien.startswith(('https://','http://')):
                    cible(page,lien)
        liens = [m for n in ns for s in read(root(n)/'releve.json')['situations']
                 for q in s['questions'] for m in q['liens_mesures']]
        sources = [m for f in D.glob('rapprochements-*.json')
                   for doc in read(f).values() for m in doc['liens']]
        for m in liens:
            exiger(m in sources, 'Rapprochement sans preuve')
            sources.remove(m)
        exiger(not sources, 'Source retenue sans question')
        files = {f.relative_to(D).as_posix():sha(f.read_bytes().replace(b'\r\n',b'\n'))
                 for f in sorted(D.rglob('*')) if f.is_file() and f!=D/'scelles.json' and '__pycache__' not in f.parts}
        if sys.argv[1:]==['initialiser'] and not (D/'scelles.json').exists():
            put(D/'scelles.json',files)
        exiger(files==read(D/'scelles.json'),"Intégrité de la campagne")
    print(len(ns),"thèmes,",sum(result["questions"].values()),"questions,",result["lectures"],"lectures vérifiées.")


if __name__=='__main__':
    verifier()
