# Reproduire le contrôle local

Le [protocole préalable](protocole.md) consigne le GO, l’écart d’historique Git et le contrôle de filiation. La [grille inchangée](../../GRILLE_V3-1.md) précède chaque paquet. Aucun appel de modèle dans le rejeu.

## Depuis la racine

```powershell
$env:UV_CACHE_DIR = "$env:TEMP\vf31-cache"
$env:PYTHONUTF8 = '1'
$env:PATH = "C:\Program Files\Git\bin;$env:PATH"
uv run --no-sync python -m scripts.v30_diagnostic08
uv run --no-sync python -m scripts.v31_comptes --check
uv run --no-sync python -m scripts.v31_rejeu
uv run --no-sync python scripts/validate_manifests.py --strict-all --strict-urls
uv run --no-sync python scripts/check_synthese.py
uv run --no-sync python scripts/passage_budgetaire.py
uv run --no-sync python scripts/simulate_macro_trajectories.py
uv run --no-sync python -m pytest -q -p no:cacheprovider --basetemp "$env:TEMP\vf31a-tests-$([guid]::NewGuid().ToString('N'))"
uv run --no-sync npm.cmd --prefix web test
uv run --no-sync npm.cmd --prefix web run build
uv run --no-sync npm.cmd --prefix web run build:cf
uv run --no-sync node scripts/v31_recette.mjs
```

L’environnement de travail contient les dépendances verrouillées et Edge. La recette ouvre le fichier local hors ligne, réécrit son seul [compte rendu](recette.json) et place deux captures temporaires hors du dépôt. Le navigateur peut être choisi avec PW_CHANNEL. Les commandes de compilation sont locales. Elles vérifient les données existantes par les contrats techniques habituels. Aucune campagne, qualification, consultation éditoriale ni transmission de fiche politique. Aucun test de validation externe. [Résultats de livraison](validations.json).

## Séparation des rôles et incidents

* En contexte neuf et sans délégation imbriquée, socle a préparé les connaissances, conception a travaillé sur un mandat abstrait sans dépôt documentaire, temoins a condensé les cartes de contrôle et comptes a rapproché les flux. L’orchestrateur, qui connaît les origines, a composé les cartes européennes, construit les permutations et synthétisé les objections. Il n’est pas évaluateur. Les hypothèses chiffrées du catalogue sont des entrées internes vérifiées par rapprochement, sans revalidation économétrique.
* Le profil quality-gate (filtre) a confronté les cartes aux passages sources avant envoi. L’ordre originel des paires et la longueur des listes de moyens distinguaient les hypothèses. La permutation et la séparation des contrôles et retours en cinq étapes ont précédé toute lecture. Deux précisions ont levé les ambiguïtés sur le non-renouvellement nucléaire et la présence irrégulière. Les quatre séries effectivement envoyées sont conservées sans réécriture. À la seconde passe, les objections et compléments sont identiques, avec un nouveau jeu de codes. Une dernière nuance en T3 rend hypothétique l’accord sur un retour. Le filtre de provenance a été durci et éprouvé sur des fuites fictives.
* Chaque paire d’avis est scellée indépendamment avant sa confrontation. Les clés sont séparées des [supports](paquets). Les codes N sont locaux à chaque session. Un repère de mécanisme renvoie au rang dans la carte condensée. Les [tables après levée](tables.json) relient la clé stable, le nom du lot, la famille, l’avis et les preuves brutes. Les onze rapprochements sont développés à partir des sept lignes .08 et contrôlés sur themes.json. Aucun classement.
* **Codex.** Le lanceur charge directement le profil .codex/agents/evaluateur-aveugle.toml pour quatre processus Codex CLI éphémères, gpt-6.3-astra high, lecture seule. Pas de fil parent, aucune reprise, mémoire, recherche ou sous-délégation. Le transport par entrée standard permet de conserver la réponse intégrale sans accorder de lecture de fichier au juge. L’option de filiation des agents n’est pas un paramètre de cette CLI. Les autres agents ont été lancés avec fork_turns="none".
* **Gemini.** agy 1.6.4, modèle gemini-4-neon-high confirmé. Avant envoi, agy usage indiquait 85 % hebdomadaires et 58 % sur cinq heures. Quatre processus sans serveur partagé, sans reprise ni commande oblique. Seul le texte du paquet anonyme passe par entrée standard. Le lanceur de collecte scripts/v31_sessions.py est distinct du rejeu et refuse de remplacer une sortie. Les autorisations système nécessaires à agy et au cache uv sont distinctes des données de lecture.
* Même exigence pour les deux familles. Nouveau répertoire vide et aléatoire par appel, sans chemin de pièce dans la demande. Les événements reçus ne montrent aucune utilisation d’outil. Les événements d’initialisation d’agy contiennent le chemin Windows du répertoire temporaire, avec le nom du compte local, et des outils disponibles. Aucun nom de dépôt ou de pièce dans ces chemins. Garder les traces en local. Le contrôle a posteriori ne garantit pas une impossibilité technique d’accès ni l’absence d’instructions de plateforme ou de cache fournisseur. Les lecteurs ont reconnu un contexte français et des mécanismes courants. Aucun n’a attribué de statut historique à une carte. Les objections indiquent qu’il s’agit d’un réexamen et peuvent attirer l’attention sur certains conflits. Aucune lecture écartée pour fuite confirmée.
* Contrôle indépendant de clôture par quality-gate (controle_final). Les trois corrections du démonstrateur distinguent le déclenchement d’une exception des autorisations de paiement, la priorité par gravité du vote diplomatique, et la divergence possible sur l’adhésion d’une incompatibilité certaine. Contrôle du veto et des références numériques renforcé, recette rejouée et réserves levées. Le [jury](pieces/jury.md) a reçu la conception sans les avis. Les agents atelier, recette et vue ont assuré création, parcours Playwright et inspection de deux captures. Le recadrage après rechargement a été corrigé par retour en haut et vérification de la position du logo. Le test ne mesure pas la compréhension humaine.

## Lecture des traces

Dans avis/{famille}/{lot}, lecture.md restitue la sortie et flux.b64 conserve les événements bruts. trace.json contient l’identifiant d’exécution, les empreintes, les étapes et la consommation déclarée. Les fichiers d’entrée sont reconstruits et rapprochés des empreintes locales. Les événements ne constituent pas une attestation indépendante de la réception ni un horodatage tiers. Les sceaux SHA-256 normalisent CRLF en LF sur le texte. Les événements décodés sont comparés octet pour octet. Les contrôles des repères numériques directs détectent les codes ou rangs impossibles, sans valider le sens de chaque citation.

| Appels formels | Entrées | Sorties |
|---|---:|---:|
| Codex, premières lectures | 27 594 | 15 350 |
| Codex, contradictions | 28 531 | 16 663 |
| Neon, premières lectures | 37 375 | 79 000 |
| Neon, contradictions | 38 370 | 79 792 |

Unités déclarées par les fournisseurs, non comparables à coût constant. Les tâches de préparation, les contrôleurs et le jury n’exposent pas de décompte équivalent. [Empreintes des livrables et références](scelles.json). La recette dépend du navigateur et son empreinte du HTML est contrôlée séparément. Le statut de livraison est hors du sceau des pièces.
