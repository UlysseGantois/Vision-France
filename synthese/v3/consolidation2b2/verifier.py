"""Rejeu local sans modèle ni réseau, depuis la racine avec uv run --no-sync python -B."""
import re
import sys
import subprocess
from pathlib import Path
from datetime import datetime
from itertools import product

from confronter import ROOT, controle, paquet, PHASES, ORDRES, read, put, fingerprint, sha
from comptes import resultats
from rejeu import reference

def texte(nom):
    return (ROOT/nom).read_text(encoding="utf8").strip()

def presentations(lecture):
    a,b=lecture.split("## Présentation 1 · ")[1].split("## Présentation 2 · ")
    b=b.split("## Protocole réservé")[0]
    def normalise(x):
        _,menu,titre,*corps=x.strip().split("\n\n",3)
        return menu,titre.split(" · ",1)[1],re.sub(r"^> ?", "", corps[0],flags=re.M)
    assert normalise(a)==normalise(b)
    corps=normalise(a)[2]
    assert all(x in corps for x in ("65 ans","75 %","1 200 €","225 €","900 €","13,8","17 ou 22 %",
        "170 ou 220 €","3,7","0,6","cotisations","horaires","refuser"))
    assert lecture.count("## Présentation ")==2

def dossier_jury():
    lecture=texte("lecture.md")
    presentations(lecture)
    annexe=texte("annexe.md")
    a=annexe.index("## Deux couples")
    b=annexe.index("**Assiettes vérifiées")
    c=annexe.index("## Complément juridique")
    contexte=lecture+"\n\n# Éléments de vérification\n\n"+annexe[a:b]+annexe[c:]
    return re.sub(r"\[([^\]]+)\]\([^)]*\)",r"\1",contexte).strip()

def avis():
    premiers=controle("aller")
    suivants=controle("retour")
    assert len(premiers|suivants)==4
    assert {t:paquet(t) for t in PHASES}==read(ROOT/"cles.json")
    traces={}
    for t,f in product(PHASES,ORDRES):
        p=ROOT/"avis"/f/t
        trace=read(p/"trace.json")
        traces[t,f]=datetime.fromisoformat(trace["date"])
        options=trace["options"]
        if f=="codex":
            assert all(v in options for v in ("--ignore-user-config","--no-read-memories","--no-subagents","read-only","high","disabled"))
        else:
            assert "--no-server" in options and trace["resultat"]["num_turns"]==1
        data=read(p/"lecture.md")
        assert set(data)>={"cartes","paires","alertes","questions"}
        for k,champs in [('cartes','code regle mecanismes reconstruction perte contre_exemple avis preuves inconnues'),
                         ('paires','codes situation decisions relation cumul condition objection preuves')]:
            assert all(set(champs.split())<=set(x) for x in data[k])
    audit=read(ROOT/"controle/avis.json")
    temps={k:datetime.fromisoformat(v) for k,v in audit["chronologie_utc_locale"].items()}
    assert all((ROOT/k).is_file() for k in temps)
    assert list(temps.values())==sorted(set(temps.values()))
    for (tour,_),date in traces.items():
        assert temps[f"paquets/{tour}.json"]<date<temps[f"avis/{tour}.json"]
    assert temps['avis/aller.json']<temps['objections.txt']<temps['paquets/retour.json']
    assert temps['avis/retour.json']<temps['cles.json']<temps['controle/jury.txt']
    entree=texte("controle/jury.txt")
    presentations(entree)
    assert sha((entree+"\n").encode())==audit["jury"]["entree_sha256_lf"]
    assert "A_RENFORCER" not in entree and "D1_fix" not in entree
    assert entree.split("# Éléments de vérification")[1]==dossier_jury().split("# Éléments de vérification")[1]

def integrite():
    assert reference()==read(ROOT.parent/"pilote/retraites31b/reference.json")
    variantes={(m["theme_id"],v["id"]) for p in Path("themes").glob("*/manifest.json")
        for m in [read(p)] for v in m["variantes"]}
    assert len(variantes)==72
    programmes=read("synthese/scenarios-globaux.json")["programmes"]
    assert {p["simulation"]["code"] for p in programmes}=={"P1","P2","P3","P4"}
    assert all((c["theme_id"],c["variante_id"]) in variantes for p in programmes for c in p["choix"])
    registre=read(ROOT.parent/"consolidation2a/arbitrages.json")["decisions"]
    assert {d["id"] for d in registre if d["choix"] is None and d["motif"] is None}=={
        "06.reclassement","01.barrage","transversal.continuite","transversal.entraide"}

def verification():
    avis()
    integrite()
    data=resultats()
    assert data==read(ROOT/"resultats.json")
    essais=data["finances"]["essais"]
    for k,bas in zip(("IR17","IR22","activite","IS"),(-31.248,-27.655,-29.597,-25.694)):
        e=essais[k]
        assert round(min(x for ligne in e["solde_par_cout_base_retention"] for col in ligne for x in col),3)==bas
        assert e["central_retention94"]["solde_partiel"]<0
        assert all(t["solde_complet"] is None for t in e["plein"])
    lecture=texte("lecture.md")
    presentations(lecture)
    assert all(lecture.count(x)==2 for x in ("5,8 à 30,7","95 à 94 %","Il ne fixe pas l’âge de départ",
        "De nouveaux trimestres","À dépense égale"))
    try:
        presentations(lecture.replace("13,8","14,8",1))
    except AssertionError:
        pass
    else:
        raise AssertionError("Divergence acceptée entre les deux lectures")
    assert len([l for l in texte("annexe.md").split("## Deux couples")[0].splitlines() if l.startswith('| ')])==6
    print("4 contextes distincts, 6 cartes et 6 paires chacun, traces, comptes, parité, 72 variantes et 72 choix conformes.")

def cloture(sceller=False):
    verification()
    subprocess.run([sys.executable,"-B",str(ROOT.parent/"conception2b/rejeu.py")],check=True)
    assert {p.name for p in ROOT.glob("*.md")}=={"README.md","annexe.md","lecture.md"}
    for p in ROOT.glob("*.md"):
        for link in re.findall(r"\]\(([^)\s]+)\)",texte(p.name)):
            if link.startswith("https://"):
                continue
            cible,_,repere=link.partition("#")
            file=p.parent/cible
            if sceller and link=="scelles.json":
                continue
            assert file.is_file(),(p,link)
            if repere:
                assert repere.startswith('L') and 0<int(repere[1:])<=len(file.read_text(encoding='utf8').splitlines())
    seal=ROOT/"scelles.json"
    files=fingerprint([p for p in ROOT.rglob("*") if p.is_file() and p!=seal
                       and "__pycache__" not in p.parts]+[ROOT.parent/"PROMPT_V3-2b.2.md"])
    if sceller and not seal.exists():
        put(seal,files)
    assert files==read(seal)
    print("V3-2b.2 · dossier, renvois et scellés conformes. Aucun appel de modèle.")

if __name__=="__main__":
    if not __debug__: raise RuntimeError("Activer les assertions")
    if sys.argv[1:]==["--controle"]:
        verification()
    elif sys.argv[1:] in ([],["--sceller"]):
        cloture(bool(sys.argv[1:]))
    else:
        raise ValueError(sys.argv[1:])
