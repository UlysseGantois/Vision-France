"""Rejeu local des références, des paquets et des restitutions de V3-0.8."""
from scripts.v30_paquets08 import D, read
from scripts.v30_integrite08 import check_inputs, seal
from scripts.v30_scenarios08 import build, render as matrix_text
from scripts.v30_themes08 import corpus, render, require
from scripts.v30_verifications08 import evidence


def verify():
    seal(D/'scelles.json')
    seal(D/'gel-familles.json')
    contexts=check_inputs()
    data=corpus()
    md=render(data,read(D/'avis.json'))
    require(data==read(D/'themes.json'),'données thèmes')
    require(md.strip()==(D/'themes.md').read_text(encoding='utf8').strip(),'table des thèmes')
    require(evidence()==read(D/'reperes.json'),'repères')
    matrix=build()
    require(matrix==read(D/'matrice.json'),'données matrice')
    require(matrix_text(matrix).strip()==(D/'matrice.md').read_text(encoding='utf8').strip(),'matrice')
    require(not read(D/'arbitrages.json')['autorisation_v3_1'],'autorisation hors diagnostic')
    return dict(themes=len(data),paires=sum(len(x['paires']) for x in data.values()),
                retraits=sum(len(x['retraits']) for x in data.values()),
                choix=len(matrix['choix']),sessions_neon_archivees=contexts)


if __name__=='__main__':
    print(verify())
