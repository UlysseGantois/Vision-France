# Vérification hors ligne de la livraison

[Résultats et identifiants de session](validations.json) · [Incidents de collecte](sessions.md). Le 28 décembre 2026, 609 tests Python et 30 tests web réussis. Les deux builds locaux et les contrôles ci-dessous ont abouti. Les six détails de la maquette ont été ouverts et refermés au clavier à 320, 390 et 1 440 pixels. Le premier passage de pytest a rencontré un répertoire temporaire partagé inaccessible et deux restitutions en cours de régénération. La suite intégrale a ensuite été rejouée avec un répertoire neuf. Une ligne vide terminale de d4.md est conservée à l’identique dans la pièce scellée.

Exécuter depuis la racine du dépôt avec l’environnement existant. Les commandes de lecture ne sollicitent aucun modèle. Le diagnostic reste indépendant de l’interface et ne charge aucune fiche politique.

```powershell
uv run --no-sync python -m scripts.v30_diagnostic08
uv run --no-sync python -m pytest -q -p no:cacheprovider tests/test_v30_diagnostic08.py tests/test_v30_scenarios08.py
uv run --no-sync node scripts/v30_maquettes08.mjs
```

Le contrôle Node utilise Playwright installé dans web et Edge sous Windows. Pour un cache uv protégé, définir `$env:UV_CACHE_DIR = "$env:TEMP\vf08-uv"` avant ces commandes. Les tests qui utilisent des fichiers temporaires peuvent recevoir un répertoire neuf par `--basetemp`.

## Parcours des preuves

1. [Grille et cas fictif](grille.md), [pièces de départ](gel.json), [dilemmes et paquets](avant-lecture.json), [sessions](sessions.md). Les six fichiers objets sont des extraits de constats du dépôt, datés par leurs manifestes. Le diagnostic compare des textes et des situations hypothétiques. Il ne valide pas les données, sources étrangères, coûts ou lois cités dans les archives.
2. Les fonctions de `v30_paquets08` identifient chaque vision par les cinq premiers caractères de SHA-256 de `08/<theme_id>/<variante_id>`. Le code est un pseudonyme reproductible. Chaque rang de moyen est affiché en base 1 et enregistré dans le chemin de preuve en base 0. Le texte en 07 est débarrassé des seuls repères de lettres. Les autres citations viennent des libellés, descriptions, arbitrages et blocages des manifestes.
3. [Paquets](paquets) et lectures sur les mêmes pièces. Les fichiers sceau-1.json à sceau-6.json fixent les entrées de la contradiction. Les fichiers flux.b64 se décodent en événements JSON ligne par ligne. `v30_integrite08` reconstitue la requête, compare son empreinte et celle des réponses et contrôle le modèle annoncé, les étapes, les identifiants distincts et les textes. Les échecs sans sortie ne valent pas avis. Le module `v30_neon08` est réservé à la collecte et ne fait pas partie du rejeu.
4. [Gel transversal](gel-familles.json) et [correspondances](lectures-scenarios.txt). Dans ce fichier, chaque ligne après le code du programme donne le code local et le numéro du mécanisme, les repères de famille ou un tiret, la relation, puis l’analyse et l’autre choix. La jointure retrouve les identifiants du scénario et du manifeste. La permutation des lettres, des thèmes et des programmes ne doit rien changer.
5. [Empreintes de restitution](scelles.json). SHA-256 après passage des fins de ligne CRLF à LF pour les fichiers texte. Les événements décodés sont comparés octet pour octet. Les réponses humaines à venir ne sont pas scellées dans le diagnostic. Les choix de .07 restent protégés.

Les modules `v30_themes08`, `v30_scenarios08` et `v30_verifications08` peuvent réécrire leurs seules restitutions depuis les entrées conservées avec `uv run --no-sync python -m scripts.<module>`. Le rejeu normal les reconstruit en mémoire. Il ne régénère aucun avis et ne modifie aucun fichier gelé. Les contrôles détectent un écart aux pièces fournies, y compris un changement de texte, pas une erreur de jugement commune aux deux lecteurs.

## Contrôles généraux

```powershell
uv run --no-sync python scripts/validate_manifests.py --strict-all --strict-urls
uv run --no-sync python scripts/validate_politique.py --full
uv run --no-sync python scripts/check_synthese.py
uv run --no-sync python scripts/passage_budgetaire.py
uv run --no-sync python scripts/simulate_macro_trajectories.py
uv run --no-sync python -m pytest -q -p no:cacheprovider
uv run --no-sync npm.cmd --prefix web test
uv run --no-sync npm.cmd --prefix web run build
uv run --no-sync npm.cmd --prefix web run build:cf
```

Sous Windows, rendre Git Bash disponible dans PATH pour le dernier contrôle. Ces commandes vérifient les contrats existants sur le dépôt complet, sans nouvelle lecture éditoriale des fiches réservées. Les builds sont locaux. Aucun déploiement, contrôle HTTP général ou test de compréhension humaine n’est inclus.
