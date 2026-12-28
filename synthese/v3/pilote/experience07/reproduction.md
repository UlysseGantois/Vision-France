# Rejouer V3-0.7 hors ligne

Depuis la racine du dépôt, sous PowerShell avec l’environnement du projet installé. Le [journal des écarts](incidents.md) distingue les deux tentatives techniques initiales, les lectures et les contrôles complémentaires. Aucun compte de modèle n’est nécessaire au rejeu.

```powershell
$env:UV_CACHE_DIR = Join-Path $env:TEMP 'vf07-uv'
$env:PYTHONUTF8 = '1'
uv run --no-sync python -m scripts.v30_diagnostic06 --verifier
uv run --no-sync python -m scripts.v30_experience07 --verifier
uv run --no-sync pytest -q -p no:cacheprovider tests/test_v30_experience07.py
```

La commande .07 vérifie le [gel](gel.json), les deux séries de scellés [lectures](scelles.json) et [contrôles](scelles-controles.json), les recompositions de supports puis compare octet par octet sept JSON et deux tables Markdown. Sans l’option de vérification, elle réécrit uniquement ces neuf sorties sous ce répertoire, via fichiers temporaires vérifiés puis renommés. Elle n’ouvre ni le tri .06 ni [vos choix](arbitrages.json). Ne pas utiliser Python optimisé. Les modules de collecte ne sont jamais exécutés par le rejeu. Ne pas relancer la campagne.

## Piste de vérification

- [Mandat](mandat.md), [plan antérieur aux lectures](plan.md), [exemple](fictif.json), [différence de référence](guides/R.diff) et [différence expérimentale](guides/E.diff). Les modifications communes bornent la sortie aux cibles et rendent explicites les dimensions du motif R1, sans modifier la règle. E ajoute seulement le champ décrit dans [ajout](guides/ajout.md).
- `v30_paquets07` retrouve la sélection depuis les statistiques .06 et vérifie les intitulés et précisions par rapport à .02 et .05. L’index est privé au préparateur. M01 à M60 suivent l’ordre des fiches gelées. Les paquets gardent les variantes et thèmes officiels. Les codeurs reçoivent uniquement leurs pièces et le dictionnaire, sans cibles de lecture ni résultat. Les répertoires [codage](codage/), [lectures](lectures/) et [contrôles](controles/) conservent départ, trace, flux événementiel gzip et brut. A désigne Codex, G Gemini, C Claude. Exemple AE06 désigne la réponse Codex au guide E sur le thème 06. Les CLI ont fonctionné en processus neufs, sans reprise. Les profils nommés des délégations natives sont distincts des appels CLI.
- `v30_isolement07` confronte trace, horodatage, identifiant, événements, contenu final, empreintes de requête et réponse. Les éventuelles balises Markdown externes sont retirées uniquement en mémoire. Les clés doubles sont interdites. `v30_complement07` détermine quelles questions de fond n’ont reçu aucune réponse exploitable. Les [supports](supports/) anonymisés peuvent être reconstruits mot à mot. Pour le fond, les lettres w x y z sont permutées à chaque mesure et à chaque fiche, p et q alternent. Pour la tâche commune, le suffixe 1 désigne Codex et 2 Gemini. E est à droite pour 1 et à gauche pour 2 en 01 et 18, dans l’autre ordre en 06. La comparaison des motifs ne livre ni la clé ni un score aux juges.
- `v30_mesures07` contrôle les lignes sans le champ philosophique avec le validateur .05, réutilise le calcul exact des quarts et la fonction Hamilton historiques. Les quatre coordonnées suivent l’ordre couvert, hors spectre établi, indéterminé, réorienté. Les parts sont des quarts. Distance en points par mesure = 25 × demi-somme des écarts. Par fiche, addition des quarts de toutes ses mesures, Hamilton à 100, demi-somme absolue puis moyenne sur les fiches complètes. Pour une matrice de n paires, κ = (n × accords − produit scalaire des marges) / (n² − produit scalaire des marges). Une attente de 1 donne null. Les matrices creuses omettent les cellules nulles.
- [Mesures](mesures.json) contient le registre des preuves et inférences dans `donnees.Mxx.proximites`, ordre Codex puis Gemini. Chaque entrée donne citation, appuis, test, hypothèses (saut, concurrente, réfutation, retrait), et les trois scénarios. Les 23 hypothèses déclarées s’ajoutent aux hypothèses F2 et preuves de retrait opérationnelles dans les bruts. Les inférences non déclarées signalées par les contrôleurs restent dans leurs motifs. [Fiches](fiches.json) conserve R1 et les motifs de candidature. [Statistiques](statistiques.json) contient les ventilations, matrices et retraits, ainsi que le tri exploratoire. Les effectifs de mesure de chaque strate sont ceux de la clé R.attendus, ceux des comparaisons de lecture commune sont doublés. Les sous-groupes se recoupent, sans perte de ligne. [Obligations](obligations.json) énumère la revue à conserver par fiche et les renvois historiques.
- `v30_facteurs07` reconstruit [les 60 lignes](facteurs.json) et [les contrastes](contrastes.json). Le deuxième code remplace le premier dans la seule sensibilité. La conjonction est fausse si un terme est absent, même si l’autre est inconnu. Les retraits `sans` conservent chaque fiche et thème en tant que clé de la population retirée. Les codes de contrôle sont détaillés dans les [grilles](guides/). Les modules de tableaux produisent [les transitions](tableau.md) et [les facteurs](facteurs.md). Les conclusions et les exemples commentés sont éditoriaux.
- [Provenance](provenance.json) conserve les compteurs par appel, sans additionner raisonnement et sortie. Pour les lecteurs Codex, entrées R / E 66 529 / 67 696, sorties 32 937 / 41 952. Pour Gemini, entrées 83 411 / 84 624, sorties déclarées 222 053 / 232 964 dont raisonnement 185 897 / 188 156. Les conventions fournisseur diffèrent. Aucune conversion monétaire. Les totaux ne couvrent pas les délibérations de l’orchestrateur, les délégations natives ou les essais préalables.

## Contrôles locaux

[Résultats](validation.json). Les quatre premières commandes vérifient les suspensions et incidents préexistants. Le diagnostic .06 ci-dessus compare aussi .02 à la référence historique. Aucun balayage HTTP et aucun déploiement. Le contrôle structurel global n’alimente pas l’expérience.

```powershell
uv run --no-sync python -m scripts.v30_campagne03
uv run --no-sync python -m scripts.v30_lecture04
uv run --no-sync python -m scripts.v30_bilan04
uv run --no-sync python -m scripts.v30_verifier05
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

## Bundle cumulatif

Le Git principal est protégé. La livraison est construite sur la tête a51d66d de .06. Le bundle unique `Visions-France-V3-0-experience07.bundle` requiert la base 8df777d. Depuis une copie propre contenant cette base, vérifier avec `git bundle verify`, récupérer HEAD du bundle par `git fetch`, puis extraire FETCH_HEAD en mode détaché dans cette copie. Exécuter les deux rejeux ci-dessus. Sous Windows, pour une copie sans environnement propre, désigner l’environnement installé du projet par `UV_PROJECT_ENVIRONMENT`. Le bundle inclut le mandat dans synthese/v3 et son archive. Les anciens bundles restent locaux et ne sont pas incorporés comme fichiers.
