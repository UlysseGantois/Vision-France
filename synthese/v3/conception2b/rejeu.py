"""Vérification locale sans réseau. Aucun appel de modèle."""
import sys, base64, itertools, re
from pathlib import Path
from lecture import prepare, read, sha, json, put
from scripts.v30_lecture05 import flux
from scripts.v30_paquets08 import fingerprint, unique

def parse(raw):
    # L’aller Codex contient cette chaîne non JSON. Correction de lecture unique, sans évaluation.
    bad = '"Prune · Object et choix".replace("Object", "Objet")'
    if bad in raw:
        assert raw.count(bad)==1 and sha(raw.encode())=="b54637928831563eb1f7a752263850b0c082278da082c735ad9fa518f4010028"
        raw=raw.replace(bad, '"Prune · Objet et choix"')
    return json.loads(raw,object_pairs_hook=unique)

def preuves(items,keys):
    allowed={f"S{i}" for i in range(1,5)}
    allowed.update(k+sep+c for k in keys for sep in ("."," · ")
                   for c in ("Objet et choix","Moyens","Charge","Limite"))
    for item in items:
        refs=item['preuves']
        assert isinstance(refs,list) and refs and set(refs)<=allowed, refs

def entree(meta,msg,f):
    body=msg.encode() if f=='codex' else (json.dumps(dict(event='user',message=dict(content=[dict(type='text', text=msg)])),ensure_ascii=False)+'\n').encode()
    assert sha(body)==meta['entree'] and sha(msg.encode())==meta['paquet']

def controle(root):
    seen=set()
    for tour in ['aller','retour']:
        seals=prepare(root,tour)
        for f in ['neon','codex']:
            p=root/'avis'/f/tour
            meta=read(p/'trace.json')
            assert meta['contexte'] not in seen
            seen.add(meta['contexte'])
            assert meta['paquet']==seals[f]
            msg=(root/'paquets'/f/(tour+'.txt')).read_text(encoding='utf8')
            entree(meta,msg,f)
            try: entree(dict(meta,entree='0'*64),msg,f)
            except AssertionError: pass
            else: raise ValueError('Trace altérée acceptée')
            stream=base64.b64decode((p/'flux.b64').read_text().strip(),validate=True)
            assert sha(stream)==meta['evenements_sha256']
            if f=='neon':
                raw,m=flux(stream)
                assert m['etapes']==['agent_response','user_input'] and m['modele']=='gemini-4-neon-high'
                assert m['resultat']['status']=='SUCCESS' and m['contexte']==meta['contexte']
            else:
                events=[json.loads(line) for line in stream.splitlines() if line.strip()]
                assert [e['thread_id'] for e in events if e['type']=='thread.started']==[meta['contexte']]
                assert meta['profil']==sha(Path('.codex/agents/evaluateur-aveugle.toml').read_text(encoding='utf8').encode())
                items=[e['item'] for e in events if 'item' in e]
                assert all(i['type'] in ('agent_message','reasoning') for i in items)
                assert meta['modele']=='gpt-6.3-astra' and '--ephemeral' in meta['options']
                raw=[i['text'] for i in items if i['type']=='agent_message'][-1].encode()
            assert sha(raw)==meta['sortie']
            assert raw.decode().strip()==(p/'lecture.md').read_text(encoding='utf8').strip()
            data=parse(raw.decode())
            keys=seals[f+'_cle']
            assert sorted(x['code'] for x in data['cartes'])==sorted(keys)
            pairs=[tuple(sorted(x['codes'])) for x in data['paires']]
            assert sorted(pairs)==list(itertools.combinations(sorted(keys),2)),pairs
            preuves(data['cartes']+data['paires'],keys)
            try: preuves([dict(preuves=['inconnu'])],keys)
            except AssertionError: pass
            else: raise ValueError("Preuve fictive acceptée")
            print(root.name,tour,f,len(keys),len(pairs))
    return seen

def reference():
    source=Path('synthese')
    scenario=read(source/'scenarios-globaux.json')['programmes']
    assert len(scenario)==4 and all(len({x['theme_id'] for x in p['choix']})==len(p['choix'])==18 for p in scenario)
    keys=['choix','conditions_suspensives','corrections_appliquees','budget','simulation','calendrier']
    return dict(pieces=fingerprint([source/x for x in ['v3/baseline_ref.json','matrice-dependances.json','registre-dependances.json','modele-macro.json','ventilation-programmes.json','scenarios-globaux.json']]+list(Path('themes').glob('*/manifest.json'))),
        programmes={p['id']:{k:sha(json.dumps(p[k],sort_keys=True).encode()) for k in keys} for p in scenario})

def verifier_r5(data):
    from scripts.porte_juridique import evaluer_porte_juridique
    niveaux=dict(eu="acte_ue_art_288_tfue",droit="loi_ordinaire",
                 finances="loi_ordinaire",service="reglementaire")
    b=data["budgets"][1]
    flows=[dict(id=k,type_flux="recette" if k=="recettes" else "depense",
                conditionnel=True, conditions_requises=list(niveaux),
                montant_mdeur_central=b[k],decomposable=True)
           for k in ("brut","gestion","investissement","recettes")]
    def gate():
        return evaluer_porte_juridique(dict(niveaux_normatifs_r5=sorted(set(niveaux.values())),
                   conditions_juridiques=[dict(id=k,niveau_normatif=v) for k,v in niveaux.items()],
                   flux_juridiques=flows))
    g=gate()
    for mode in ("a_droit_constant","refus_repli"):
        assert g[mode]["solde_net_central"]==0 and len(g[mode]["flux_suspendus"])==4
    assert abs(float(g["apres_realisation"]["solde_net_central"])-b["solde"])<2e-6
    flows.append(dict(flows[0],id="interactions",montant_mdeur_central=None))
    assert gate()["apres_realisation"]["indetermine"]
    flows[-1]["repli_indetermine"]=True
    assert gate()["refus_repli"]["indetermine"]
    # Essai distinct de refus après une première campagne de développement engagée.
    flows.pop()
    flows.append(dict(id="preparation",type_flux="cout_transition",conditionnel=False,
                      conditions_requises=[],montant_mdeur_central=b["investissement"]))
    assert float(gate()["refus_repli"]["solde_net_central"])==-b["investissement"]

if __name__=="__main__":
    if not __debug__: raise RuntimeError("Activer les assertions")
    from calcul import produire
    import subprocess
    root=Path("synthese/v3/conception2b")
    assert len(controle(root))==4
    assert reference()==read(root.parent/"pilote/retraites31b/reference.json")
    data=produire()
    assert data==read(root/"resultats.json")
    verifier_r5(data)
    for page in root.glob("*.md"):
        for link in re.findall(r'\]\(([^)\s]+)\)',page.read_text(encoding="utf8")):
            if not link.startswith("https://"):
                target,_,anchor=link.partition("#")
                path=page.parent/target
                if link=="scelles.json" and sys.argv[1:]==["--sceller"]:
                    continue
                assert path.is_file(),(page,link)
                if anchor.startswith("L"):
                    assert int(anchor[1:])<=len(path.read_text(encoding="utf8").splitlines())
    subprocess.run([sys.executable,"-B",str(root.parent/"consolidation2a/verifier.py")],check=True)
    seal=root/"scelles.json"
    files=fingerprint([p for p in root.rglob("*") if p.is_file() and p!=seal
                       and "__pycache__" not in p.parts])
    if sys.argv[1:]==["--sceller"] and not seal.exists():
        put(seal,files)
    assert files==read(seal)
    print("V3-2b : quatre avis, comptes, R5, référence, renvois et empreintes conformes.")
