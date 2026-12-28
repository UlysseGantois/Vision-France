# Traçabilité de la lecture indépendante du 27 décembre 2026

[Résultats et décision](rapport.md) · [Inventaire par occurrence](controle.json) · [Avis des contrôleurs](avis/) · [Second examen](tiers/)

## Organisation et indépendance

La base `8df777d` et le bundle de préparation `1ee8747` ont été vérifiés. Le [gel formel](../../../../politique/v3/lecture04/gel-formel.json), le [mandat](mandat.json) et le [plan](plan.json) sont enregistrés au jalon `8cd1f50` avant tout appel de notation. L’autorisation datée porte sur une nouvelle double lecture intégrale. Elle est distincte du [gel préparatoire](../../../../politique/v3/preparation04/gel.json), qui décrit l’état antérieur sans autorisation. Les 45 fiches de validation externe restent fermées.

Les trois thèmes ont été traités dans six contextes distincts. Chaque lecteur a reçu le même guide et le seul JSON de son thème. Aucune discussion, aucun résultat précédent, aucune identité partisane, aucun avis de correction ou historique de réponse n’a été communiqué. Les textes V3-0.3 et V3-0.4 des paquets sont identiques, à la version près. Le moteur de contrôle de trace V3-0.4 est resté intact.

| Thème | Fiches | Mesures | Contexte Codex | Lot Gemini |
|---|---:|---:|---|---|
| Travail et retraites | 8 | 27 | azur | G06 |
| Énergie et climat | 6 | 20 | cedre | G01 |
| Europe et politique étrangère | 4 | 13 | orme | G18 |

**Codex.** Trois agents `gpt-6.3-astra/high` distincts lancés avec `fork_turns="none"` ont lu chacun les deux pièces isolées dans un répertoire temporaire différent. Le seul retour attendu après dépôt était une confirmation. Les commandes de rédaction progressive et de contrôle syntaxique étaient autorisées, les outils de qualification interdits. Le [registre](sessions-codex.json) relie les appels déclarés, les noms de répertoire et les empreintes des réponses. Le rejeu détecte une copie renommée. Le registre est une attestation d’orchestration. Aucun journal d’exécution fournisseur ni comptage consolidé Codex ne permet de certifier indépendamment chaque lecture de fichier.

**Gemini Neon High.** Trois conversations abouties avec `gemini-4-neon-high` via agy, répertoires vides et message unique de deux blocs exactement vérifiés. Les [traces](../../../../politique/v3/lecture04/traces/) enregistrent identifiants, empreintes et événements observés, limités à l’entrée et à la réponse. Les trois tours aboutis totalisent 329 507 jetons selon le fournisseur. Les compteurs ne mesurent pas la qualité.

**Incident à déclarer.** Une première transmission de G06 a expiré après rupture de la connexion distante. Le retour signalait à la fois SUCCESS, une réponse vide, zéro jeton comptabilisé et `print_timeout`. Le diagnostic local a identifié une erreur de lecture du flux. Aucun refus de quota et aucun texte de notation livré. L’orchestrateur a décidé une seule retransmission des mêmes pièces dans un contexte vierge, sans reprise de conversation et sans choisir entre deux réponses. Il y a donc eu quatre transmissions Gemini pour trois réponses. Le [relevé d’incident](incident.json) conserve l’identifiant écarté et l’empreinte des événements. Le compteur nul ne garantit pas une consommation nulle.

## Évaluation documentaire, distincte du calcul R4

Une fois les six bruts déposés, le contrôle a examiné les occurrences séparément. Six autres agents isolés `gpt-6.3-astra/high` ont reçu des extraits de six cas au maximum par fichier, un seul lot par agent. Les extraits conservaient la mesure, sa réponse, le référentiel du thème et le guide. Les noms des lecteurs, la nature des alertes, les codes originaux et les anciens avis étaient masqués. Les contrôleurs ont vérifié le retrait, les voies et le domaine sans requalifier. Leur famille commune avec l’un des lecteurs peut favoriser des interprétations partagées. Le style d’une réponse peut aussi trahir son origine.

Deux contextes neufs de Claude Sonnet 5.5 High ont donc contrôlé séparément les douze points historiques, à raison de six extraits par contexte. Aucune mesure n’apparaît deux fois dans le même contexte. Claude connaissait la dimension à vérifier et ne recevait ni l’objection précise, ni l’ancien verdict, ni les avis Codex. Seuls les extraits anonymisés nécessaires et le guide accompagnaient la consigne. Les deux appels totalisent 93 447 jetons. [Avis 1](tiers/avis0.txt) et [avis 2](tiers/avis1.txt). Ces examens ne remplacent pas le tiers d’arbitrage R4.

Le [bilan](bilan.json) relie chaque occurrence à son code aveugle. Le script reconstruit les pièces des deux contre-audits et vérifie leurs empreintes. L’axe de chaque cas provient du [registre antérieur](../preparation04/examen.json). L’indicateur descriptif « deux avis favorables » exige une appréciation favorable sur cet axe par les deux contrôleurs. Cette synthèse des avis est exploratoire. Les cas correspondent à des difficultés déjà observées, sans tirage représentatif ni groupe témoin simultané.

| Cas historique | Axe précis | Contrôle Codex | Contrôle Claude |
|---|---|---|---|
| 323a7ba1 | Combustible du secours | Recevable | Recevable |
| fbbcee63 | Électricité ou toutes énergies | Recevable | Recevable |
| 087cada9 | Retrait des dépenses et de leur financement | Réserve | Réserve |
| 8ac95e76 | Tarif et gratuité | Recevable | Recevable |
| 30d7e2d7 | Reprise et gouvernance | Recevable | Recevable |
| d7c475cb | Portée de la promulgation | Réserve | Réserve |
| 316d606e | Prix, monopole et contrat | Recevable | Recevable |
| d66a64a7 | Âge et pénibilité | Recevable | Recevable |
| 7f7a8562 | Salaire et aide | Recevable | Recevable |
| b3a027c8 | Refus de la négociation | Réserve | Recevable |
| dae3ac1a | Commandement et Alliance | Recevable | Recevable |
| 492fb66d | Promulgation, cas historiquement clos | Recevable | Réserve |

Les différences d’avis demeurent visibles. Le premier examen porte sur toute l’occurrence. Le second examine un axe seulement et ne lève aucune réserve du premier. Les clôtures de première revue ne constituent pas une décision humaine.

## Ce que l’on peut attribuer au guide

Aucune nouvelle pièce n’explique les changements constatés par rapport à la campagne 03. Le contexte de génération, les lecteurs individuels et le périmètre des revues ont aussi changé. Les douze occurrences couvrent dix mesures. On ne peut donc pas en déduire une probabilité de réussite sur l’ensemble du corpus. L’absence de score recevable en .03 exclut une mesure de variation du kappa ou de la MAE entre .03 et .04.

Par rapport à .02, dix précisions sur soixante ont changé dans huit fiches. Le [calcul de sensibilité](../../../../scripts/v30_effets04.py) est prêt à distinguer dix fiches inchangées des huit autres. Il est bloqué avant tout rapprochement réel. Le test numérique utilise la seule référence .02 contre elle-même. Le dernier écart moyen officiel reste de 15,17 points. Aucun résultat de substitution.

## Rejeu

```powershell
$env:UV_CACHE_DIR = Join-Path (Get-Location) '.uv-cache'
uv run --no-sync python -m scripts.v30_lecture04
uv run --no-sync python -m scripts.v30_bilan04
uv run --no-sync pytest -q -p no:cacheprovider tests/test_v30_lecture04.py
```

Le succès des commandes atteste la reproduction de la suspension. Un contrôle technique indépendant a vérifié la séparation des rôles et recompté les incidents. Les six validateurs locaux, 507 tests Python dont 33 ciblés, 30 tests web et les builds Vite et Cloudflare ont réussi. Pas de nouveau balayage HTTP, de publication ni de modification des dossiers sectoriels.
