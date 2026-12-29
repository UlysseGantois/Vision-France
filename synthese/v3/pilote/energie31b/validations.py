"""Lancer à la racine. N'écrit que le relevé des contrôles. Les builds sont locaux."""
import os
import subprocess
import sys
import uuid
import tempfile
from pathlib import Path
sys.path.insert(0,str(Path.cwd()))
from scripts.v30_paquets08 import put,sha

base=Path(__file__).parent
temp=Path(tempfile.gettempdir())/('vf31b-'+uuid.uuid4().hex)
commands=[
    'python -m scripts.v30_diagnostic08',
    'python -m scripts.v31_rejeu',
    'python scripts/validate_manifests.py --strict-all --strict-urls',
    'python scripts/validate_politique.py --full',
    'python scripts/check_synthese.py',
    'python scripts/passage_budgetaire.py',
    'python scripts/simulate_macro_trajectories.py',
    'python -m pytest -q -p no:cacheprovider --basetemp TEMP',
    'npm.cmd --prefix web test',
    'npm.cmd --prefix web run build',
    'npm.cmd --prefix web run build:cf',
]
os.environ['PYTHONUTF8']='1'
os.environ['PATH']=r'C:\Program Files\Git\bin;'+os.environ['PATH']
results=[]
for cmd in commands:
    args=['uv','run','--no-sync']+[str(temp) if a=='TEMP' else a for a in cmd.split()]
    res=subprocess.run(args,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
    end=res.stdout.decode('utf8',errors='replace').strip().splitlines()
    print(cmd,res.returncode,*end[-(3 if not res.returncode else 12):],sep='\n',flush=True)
    results.append(dict(commande='uv run --no-sync '+cmd,code=res.returncode,empreinte=sha(res.stdout),fin=end[-6:]))
if any(x['code'] for x in results):
    sys.exit(1)
put(base/'validations.json',results)
