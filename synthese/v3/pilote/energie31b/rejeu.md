# Contrôle de livraison hors ligne

Dans PowerShell depuis la racine, avec les dépendances du dépôt disponibles. Les deux premières recettes de lecture ont été exécutées sur Edge. Leur relance réécrit leurs preuves locales, potentiellement différentes selon le navigateur. Vérifier les sceaux avant une nouvelle collecte et travailler sur une copie pour reproduire les recettes et builds.

```powershell
$env:PYTHONUTF8 = '1'
$env:UV_CACHE_DIR = "$PWD/.uv-cache"
$r = 'synthese/v3/pilote/retraites31b'
$e = 'synthese/v3/pilote/energie31b'
uv run --no-sync python "$r/rejeu.py"
uv run --no-sync python "$r/comptes.py"
uv run --no-sync python "$e/comptes.py"
uv run --no-sync node "$r/recette.mjs"
uv run --no-sync node "$e/recette.mjs"
uv run --no-sync python "$e/validations.py"
```

[Commandes et résultats](validations.json). TEMP désigne un dossier temporaire unique. Les validateurs techniques lisent les contrats existants. Aucun dossier réservé fourni aux lecteurs. Les deux compilations locales ne déploient rien. La simulation vérifie seulement les références publiées. Les contrôles Python supposent les assertions actives.

## Filiation et méthode

**Incident Playwright 06.** La reprise du test a révélé une attente expirée vers la pièce de conception et une vérification de focus intermittente. La recette attend explicitement la destination et le focus, observe ensemble l’action et l’ouverture de la pièce et journalise la cible en cas d’échec. Après une nouvelle expiration pendant la mise au point, trois exécutions complètes consécutives ont réussi. L’origine exacte de l’intermittence reste inconnue.

Au départ, branche feat/v3-extension-spectre sur 0d7b04e avec les trois livraisons européennes présentes. Vérification des bundles et lecture dans un dépôt de travail séparé, chaîne 8df777d → 0d7b04e → 7a93153 → 069a2c5 → d11c7da. Les fichiers de cette dernière clôture correspondaient aux fichiers locaux avant instruction. Écriture refusée dans le .git principal au premier contrôle. Une livraison cumulative porte la suite de d11c7da avec prérequis 8df777d. Aucun push.

Les préparateurs, concepteurs, contrôleurs et jurys ont reçu des contextes isolés. Le contrôle qualité a porté sur les pièces et sur le protocole. Les jurys ont jugé les conceptions stabilisées. Le 06 a été clos avant l’ouverture du 01. Les clés locales suivent l’ordre des paragraphes de cas.txt, avec une permutation propre à chaque paquet. Aucun fichier de clé dans les entrées. Le même texte de grille précède chaque lot. Les deux retours ont reçu exactement les mêmes objections au sein de chaque thème. Les empreintes de texte normalisent les fins de ligne.

**Écart de lancement à connaître.** Comme en 1a, le [collecteur](../retraites31b/lecture.py) charge le profil evaluateur-aveugle directement par CLI, dans un nouveau processus sans fil parent, avec commandes de recherche, mémoire et sous-agents désactivés. Cette interface n’expose pas le paramètre natif fork_turns="none" demandé. Les agents de préparation distincts ont été lancés avec ce paramètre. La collecte par entrée standard permet de conserver les sorties brutes sans donner au juge de fichier à ouvrir. Quota numérique Codex non relevé, disponibilité constatée par les quatre exécutions réussies. Neon High listé par agy, quota Gemini initial 93 % sur cinq heures, 100 % hebdomadaire. Aucun refus de quota. L’exécutable agy était inaccessible en sandbox, lancement autorisé hors sandbox en répertoire vide, sans reprise ni serveur partagé. Les outils annoncés par agy restent techniquement disponibles sous contrôle. Aucune action d’outil observée. La trace ne prouve pas l’absence absolue d’un contexte implicite du fournisseur.

**Rejeu sans modèle.** Les huit dossiers avis contiennent réponse lisible, événements bruts encodés en base64 et trace. Pour chaque lot le contrôle reconstruit les paquets et requêtes, vérifie les empreintes, les identifiants de contexte, les types d’événements, la réponse extraite, les six cartes, les quinze paires non ordonnées et la présence de repères. Une entrée altérée est testée. Les tables de comparaison sont reconstruites, les arbitrages vérifiés vides et les pièces comparées à scelles.json. Les sceaux détectent des écarts de fichiers. Ils ne certifient ni l’attribution des causes, ni la justesse de chaque repère, ni un horodatage indépendant. Les objections conservées doivent être lues avec les avis, en particulier le masquage partiel et les limites de la première condensation signalés dans chaque bilan.
