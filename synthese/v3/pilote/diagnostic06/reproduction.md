# Rejouer le diagnostic hors ligne

Depuis la racine du dépôt avec l’environnement uv du projet déjà disponible, sous PowerShell. Les deux premières commandes Python historiques .03 et .04 conservent leur barrière, le vérificateur .05 reproduit le refus du contexte. Ces commandes ne transmettent aucune pièce à un modèle.

```powershell
$env:UV_CACHE_DIR = Join-Path $env:TEMP 'vf06-uv'
$env:PYTHONUTF8 = '1'
uv run --no-sync python -m scripts.v30_campagne03
uv run --no-sync python -m scripts.v30_lecture04
uv run --no-sync python -m scripts.v30_bilan04
uv run --no-sync python -m scripts.v30_verifier05
uv run --no-sync python -m scripts.v30_diagnostic06 --verifier
```

Sans `--verifier`, la dernière commande régénère uniquement cinq JSON dans ce répertoire, par fichiers temporaires validés puis renommés. Elle n’écrit ni dans les archives ni dans [tri.json](tri.json). Les interprétations, extraits de contrôle, recommandations et textes de rapport sont des pièces éditoriales. Les sorties de calcul sont reproductibles sans relecture par modèle.

- [Intégrité](integrite.json) confronte guides, paquets, scellés et traces. La copie de travail a été comparée au bundle .05 vérifié sur `8df777d`, tête `3ad34a4`. 75 différences sur 867 fichiers suivis, toutes de fins de ligne. Le [mandat](mandat.md) hors bundle est inclus dans la livraison. Le profil de la session protège le Git principal. Les commits et la vérification du bundle utilisent des copies temporaires distinctes.
- Le [plan initial](plan-initial.json) et les [empreintes](empreintes.json) ont été enregistrés avant rapprochement. L’encodage du canal PowerShell a substitué des points d’interrogation aux caractères non ASCII du premier plan. La [transcription lisible](plan.json) conserve les règles et l’empreinte de l’original. L’antériorité est déclarative, sans horodatage tiers. L’archive documentaire F2 .03 peut être restituée en LF par Git. Le vérificateur .05 rétablit uniquement ses CRLF en copie temporaire, avec contrôle du hash attendu. Les bruts et les paquets ne sont jamais convertis.
- [Statistiques](statistiques.json) reprend en premier les trois premières sorties du générateur `v30_relecture.livrables` et compare tout l’objet .02 à [accord.json](../reprise02/accord.json). La suite utilise les adaptateurs .03, .04 et .05 en mémoire, avec branche fermée pour les quatre incidents .04. Toute nouvelle absence, clé répétée, empreinte ou unité divergente arrête le rejeu. Aucun ajustement d’une réponse. Aucune sélection selon l’accord. Le détail par occurrence est sous `donnees.lectures.<édition>.<fiche>.<A ou G>.mesures`. Les motifs R1 et N2 restent ceux des lecteurs. Les quatre composantes sont dans l’ordre couvert, hors spectre établi, indéterminé, réorienté. Les parts explicites de la trace rejetée sont conservées pour examen, jamais agrégées.
- [Registre](registre.json) rapproche les motifs historiques et les écarts observés. [Obligations](obligations.json) énumère les candidatures et écarts avant arbitrage. Les noyaux textuels dans le module sont des repères éditoriaux, sans effet sur les statistiques. Les sources sont les paquets anonymisés et les avis archivés. Les références aux choix antérieurs renvoient à la [validation .03](../campagne03/validation.json).
- [Sensibilité](sensibilite.json) contrôle chaque citation de [hypotheses.json](hypotheses.json) et compare les destinations qualitatives selon trois lectures. Stabilité signifie identité de la question à instruire, sans validation du moyen. Aucun calcul de score n’utilise ces hypothèses ou les réponses humaines futures.

Le [journal des commandes](rejeux.json) conserve les sorties et codes de retour historiques et locaux, dont les contrôles .02 exécutés dans la copie d’origine. Un code zéro de rejeu peut signifier « comparaison suspendue ». Les trois exceptions attendues des interfaces de comparaison et de dépôt sont dans [validation.json](validation.json). `macro_tables.py` seul ne produit aucune sortie. Les vérifications de cohérence sont celles des validateurs. Le contrôle structurel global n’a alimenté aucun diagnostic à partir des 45 fiches externes.

```powershell
uv run --no-sync python scripts/validate_manifests.py --strict-all --strict-urls
uv run --no-sync python scripts/validate_politique.py --full
uv run --no-sync python scripts/check_synthese.py
uv run --no-sync python scripts/passage_budgetaire.py
uv run --no-sync python scripts/simulate_macro_trajectories.py
uv run --no-sync python scripts/macro_tables.py
uv run --no-sync pytest -q -p no:cacheprovider --basetemp (Join-Path $env:TEMP ([guid]::NewGuid().ToString('N')))
$env:PATH = 'C:\Program Files\Git\bin;' + $env:PATH
Push-Location web
uv run --no-sync npm.cmd run test
uv run --no-sync npm.cmd run build
uv run --no-sync npm.cmd run build:cf
Pop-Location
```

Les tests web supposent les dépendances locales et Git Bash sur Windows. Aucun déploiement. Pour vérifier le bundle cumulatif dans un dépôt disposant de la base, utiliser `git bundle verify Visions-France-V3-0-diagnostic06.bundle`, récupérer sa référence HEAD dans une copie propre, puis y rejouer le diagnostic avec `--verifier`. L’environnement virtuel peut être désigné par `UV_PROJECT_ENVIRONMENT`.
