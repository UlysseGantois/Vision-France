# Contrôles de la campagne V3-0.5

Le [mandat de session](mandat.json) autorisait une campagne sous conditions. La copie de travail a pour base `8df777d`. Le bundle .04 a été vérifié et restauré à `f788ced` dans une copie séparée. Les 75 différences relevées sur les 774 fichiers suivis disparaissent à normalisation des fins de ligne. Les deux commandes .04 reproduisent la suspension, avec 116 formes recevables, quatre incidents, seize réserves sur 55 examens et trois recoupements.

## Préparation

Le [registre](registre.json) distingue les 17 occurrences et les 16 mesures concernées. Le [périmètre de recherche](../../../../politique/v3/coffre05/perimetre.json) donne la décision pour chacune des 60 mesures. Le coffre sépare [triage initial](../../../../politique/v3/coffre05/triage.json), [cas analogues et question nouvelle](../../../../politique/v3/coffre05/analogues.json) et [vérification indépendante](../../../../politique/v3/coffre05/controle.json). Les références de pièces commencent à zéro. L’orchestrateur a transcrit les conclusions du vérificateur en lecture seule. La formulation retenue seule est versée au [delta](../../../../politique/v3/preparation05/delta.json). Les silences concernent les passages consultés. Ils ne constituent pas une preuve d’absence.

Le premier [essai fictif](essais/rejet.json) a échoué sur quatre citations terminées par un point absent de la variante et deux conditions placées dans le mauvais champ. Le guide précise la ponctuation et illustre la condition résiduelle. L’[essai suivant](essai.json) a utilisé les mêmes 27 mesures fictives dans un autre contexte. Les douze situations répétées ont produit 78 970 octets, 27 lignes recevables et 19 contrôles requis. Les deux sorties sont conservées. Les [objections techniques](audit-initial.json) ont été testées avant le [second avis](audit.json). Le [jury](jury.json) a examiné l’essai et les pièces anonymes sans ancien avis. Le gel `bc80060` précède la notation.

## Transmission et suspension

Les [appels](appels/) et les [sessions](sessions.json) relient les six répertoires distincts aux deux pièces de chaque lot. Les trois lecteurs Codex ont été créés avec `fork_turns="none"` et le profil prévu. Leurs identités et paramètres reposent sur l’attestation de l’orchestrateur. Le registre ne certifie pas chaque accès à un fichier. Pour Gemini, les [flux bruts](../../../../politique/v3/lecture05/flux/) sont conservés sans perte et confrontés aux réponses et aux identifiants. L’[erreur d’option](options-cli.json) précède toute transmission. Le [mode flux de la CLI](https://antigravity.google/docs/cli/headless/) a ensuite consommé une seule requête par conversation. Aucune retransmission et aucun remplacement.

Le [contrôle de contexte](incident-contexte.json) a relevé un nom de tâche employé en .04 pour un contrôle de fond et attribué de nouveau en .05 à un lecteur. Il s’agit de deux sessions de travail distinctes. Les six répertoires actuels sont neufs et les identifiants Gemini distincts. L’homonymie ne démontre pas une reprise de conversation. Le code gelé refuse ce nom. L’incident reste bloquant, sans renommage ni modification du contrôle.

Le [diagnostic séparé](../../../../scripts/v30_diagnostic05.py) exige que le rejet soit reproduit et que la collision soit exactement celle enregistrée. Il vérifie les autres empreintes et ne produit aucune projection. Les douze contrôleurs Codex, distincts des lecteurs, examinent chacun les extraits anonymes d’un seul lot. Les deux passes utilisent des codes différents. Chacun reçoit le guide, la [consigne](consigne-revue.json) et ses extraits. Aucune sélection historique, note adverse ni objection précédente ne lui est communiquée. Le style peut suggérer une origine. Les deux contrôles appartiennent à la même famille que l’un des lecteurs.

Un avis défavorable suffit à conserver une réserve. Une erreur corroborée désigne deux qualifications d’erreur sur un même axe. Les motifs détaillés peuvent différer. Une inconnue est recensée par occurrence et peut coexister avec une réponse recevable. Les fréquences de réserves ne sont pas directement comparables à celles de .04, dont les examens étaient ciblés.

## Rejeu hors ligne

```powershell
$env:UV_CACHE_DIR = Join-Path $env:TEMP 'uv-v305'
uv run --no-sync python -m scripts.v30_verifier05
uv run --no-sync pytest -q -p no:cacheprovider --basetemp (Join-Path $env:TEMP ([guid]::NewGuid().ToString('N')))
```

Le vérificateur exige les octets originaux. Si Git restitue l’ancien audit F2 .03 en LF, une copie temporaire reconstitue ses seules fins de ligne CRLF et vérifie l’empreinte enregistrée. Aucun paquet, guide ou brut ne fait l’objet de cette conversion. Une commande réussie reproduit la suspension.
