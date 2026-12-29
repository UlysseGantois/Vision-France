# Journal de contrôle · 29 décembre 2026

[Mandat](../../PROMPT_V3-1c.md) · [Méthode](../../METHODE_PHILOSOPHIES.md) · [Consignes](../../GRILLE_PHILOSOPHIES.md)

## Chaîne de lecture

Deux préparateurs neufs par thème ont travaillé séparément sur le diagnostic puis sur les omissions. Leurs principaux apports et les liens publics figurent dans les annexes [06](06/sources.md) et [01](01/sources.md). L’équipe de préparation du contrôle a travaillé pendant la contradiction du 06. Les lectures du 01 ont commencé après la fixation des six avis du 06.

| Tour | 06 | 01 | Entrée |
|---|---|---|---|
| Découverte A | [Paquet](06/paquets/codex/A.txt) · [Identité](06/paquets/A.json) | [Paquet](01/paquets/codex/A.txt) · [Identité](01/paquets/A.json) | Bloc A et faits identiques octet pour octet. |
| Confrontation B | [Codex](06/paquets/codex/B.txt) · [Neon](06/paquets/neon/B.txt) · [Clé](06/paquets/B.json) | [Codex](01/paquets/codex/B.txt) · [Neon](01/paquets/neon/B.txt) · [Clé](01/paquets/B.json) | Bloc B, mêmes faits et trois champs par carte, ordre et repères permutés. |
| Retour C | [Codex](06/paquets/codex/C.txt) · [Neon](06/paquets/neon/C.txt) · [Clé](06/paquets/C.json) | [Codex](01/paquets/codex/C.txt) · [Neon](01/paquets/neon/C.txt) · [Clé](01/paquets/C.json) | Bloc B, nouvelle permutation et objections identiques, sans ancien avis ni nom de lecteur. |

Chaque appel fixe la sortie et le flux d’événements par empreinte avant comparaison. Chaque paire a terminé avant le tour suivant. Les clés des repères sont dans les JSON et les correspondances éditoriales dans les sources, hors des entrées. L’orchestrateur chargé de construire les paquets connaît les origines et le mandat. Il a consulté les extraits utiles de 1b pour les cartes et, après le 06, le bilan commun qui mentionne aussi le 01. Seuls les juges sont masqués. Le rapprochement final avec les travaux antérieurs est séparé de leurs réponses.

## Routage et limites d’isolement

- Codex CLI 0.180.0 en mode éphémère, instructions, modèle gpt-6.3-astra, effort high et lecture seule du [profil évaluateur](../../../../.codex/agents/evaluateur-aveugle.toml). Configuration utilisateur ignorée, mémoires, recherche web et sous-agents désactivés. Le flux atteste l’identifiant et un unique message produit. Le routage est vérifié sur la commande et le profil, sans attestation indépendante du serveur sur le modèle servi.
- agy exécuté par son chemin WinGet après contrôle de la liste des modèles. Gemini Neon High confirmé par chaque événement initial, serveur embarqué, sans reprise ni commandes obliques. Un tour réussi par session. Les seuls types d’étapes sont l’entrée et la réponse. L’initialisation annonce 60 outils en mode de revue. Aucun appel n’est observé. L’interdiction d’usage ne constitue pas un retrait technique de toutes les capacités.
- Contrôles de quota au démarrage, agy usage indiquait 98 % restants sur les fenêtres Gemini hebdomadaire et cinq heures. Le serveur local Codex indiquait 2 % consommés sur la fenêtre hebdomadaire, sans deuxième fenêtre renseignée. Aucun refus de quota. Les chiffres sont des observations de session, sans identifiant de compte conservé.
- Douze répertoires temporaires vérifiés vides et douze conversations distinctes. Entrée standard seule. Aucun accès aux travaux antérieurs dans les événements. Des jetons d’entrée Codex sont marqués en cache. Les consignes internes des deux logiciels et le contexte implicite ne sont pas intégralement observables. Le dossier vierge et les traces ne prouvent pas un isolement absolu.

## Incidents et biais

Les deux sorties Neon B énumèrent des numéros absents et supposent un jeu plus vaste. Les numéros étaient tirés dans des plages discontinues. Les mentions supplémentaires apparaissent dans le commentaire sur le masquage, jamais comme retraits. Le retour précise le caractère arbitraire des codes. Le cadre français, les termes techniques, la précision variable et la concentration de cartes sur la pension ou les barrages restent reconnaissables. Aucun statut ni auteur révélé dans les avis. Les objections communes dirigent l’attention. Les désaccords, les omissions et les regroupements éditoriaux sont relevés dans les preuves par thème. L’égalité formelle des champs ne rend pas les périmètres également larges.

Le cache uv standard et le répertoire temporaire pytest étaient protégés. Des chemins temporaires dédiés ont permis la reprise. agy a nécessité l’exécution autorisée hors sandbox. Le nettoyage du répertoire temporaire du contrôle de quota Codex a signalé un verrou après lecture. La copie Git a été refaite sans liens physiques. L’option de copie des fichiers publics a été refusée par la CLI Vite, puis le build a réussi via son API avec la copie désactivée. Aucun de ces incidents ne remplace une lecture. Les flux locaux contiennent les chemins techniques des dossiers temporaires. Pas de publication.

## Rejeu hors ligne

Depuis la racine, lancer `uv run --no-sync python synthese/v3/pilote/essai31c/verifier.py`. Le script compare les paquets recalculés, les clés, les traces, les empreintes des réponses brutes et les fichiers de lecture, puis les repères effectivement examinés. L’inventaire final normalise les fins de ligne en LF. Les dates sont celles du lancement. Les empreintes locales permettent de détecter une divergence par rapport à la remise, sans horodatage certifié. Aucun appel de modèle dans le rejeu.

Ont aussi réussi la validation stricte des 18 manifestes, 35 tests ciblés (profil et rejeu V3-1, diagnostic .08), TypeScript sans émission et la compilation Vite hors du site à partir des données déjà générées. Aucun rechargement du corpus politique ni nouvelle génération de données. Le test ne couvre pas la suite intégrale, l’interface en navigateur ou un déploiement.
