# Comparaison à pièces constantes

**R** reprend .05, avec les adaptations de périmètre et de format [visibles ligne par ligne](guides/R.diff). **E** ajoute [une question structurée](guides/ajout.md). La référence demandait déjà de nommer la priorité et son coût. On teste la valeur supplémentaire d’une réponse distincte et de ses hypothèses. L’absence de ce champ en R n’a jamais été codée zéro.

[Les 27 transitions et les justifications](tableau.md) · [Hypothèses et retraits](inferences.md) · [Chiffres et matrices](statistiques.json) · [Détail des mesures](mesures.json) · [Fiches entières](fiches.json)

## Périmètres

16 anciennes couvertures communes + 3 contributions + 4 mesures pour 3 pistes − 2 recoupements = 21 priorités. M08 appartient aussi aux contributions, M48 aux pistes. Les six témoins M12, M19, M28, M43, M55 et M57 sont distincts. L’[index](entrees/index.json) donne la correspondance avec .06. Les paquets comptent respectivement 6, 8 et 4 fiches, 20, 27 et 13 mesures de contexte, dont 10, 11 et 6 cibles. Quatre fiches sans cible (F08, F12, F14 et F16) restent nécessaires pour R1.

Quatre lectures par mesure, 108/108 lignes exploitables au format .05 et 54/54 réponses philosophiques avec citations présentes. R1 et déclaration de candidature sur 72/72 réponses de fiche. Aucun F3, κ de sa présence indéfini. Les 27 paires par méthode, les 54 restitutions appariées par juge et les 18 paires de fiches R1 sont intégrales. Les seules exclusions de masse de fiche sont les 16 fiches incomplètes, dont les quatre sans cible. Les [contrôles](contre-audit.md) distinguent deux cas partiels. L’unité de lecture commune est une paire de textes pour un même lecteur et une même mesure, pas deux mesures indépendantes.

## La priorité porte-t-elle jusqu’à une variante ?

| Lecture philosophique | Même variante unique | Au moins une liste multiple | Même abstention | Même renvoi | Autres écarts |
|---|---:|---:|---:|---:|---:|
| Preuve directe | 1 | 2 | 7 | 2 | 15 |
| Inférences admises | 12 | 2 | 5 | 2 | 6 |
| Alternative plausible | 4 | 3 | 5 | 0 | 15 |

Une liste multiple peut être opposée à une abstention. Un renvoi ne classe aucune vision du thème destinataire. Cinq doubles « aucune » et deux doubles « insuffisant » composent les sept abstentions directes. Les alternatives des lecteurs ne sont pas des scénarios harmonisés. Les quatre accords sous alternative (M21, M34, M35, M54) en comprennent trois où une seule famille change de position pour rejoindre l’autre. Ils ne constituent pas quatre confirmations.

**M34 seul** passe la règle stricte, y compris si l’on retire toutes les inférences. Les deux contrôleurs reconnaissent la même priorité de départ plus tôt et d’allègement de la durée. Pour la personne qui peut partir dès 2026 selon la prescription proposée, le calendrier historique commençant en 2028 change pourtant l’issue. L’amendement est tombé. Le lecteur Gemini passe de deux à quatre quarts couverts en fusionnant âge et durée. Les deux contrôleurs contestent cette opération. La philosophie informe ici précisément parce qu’elle ne tranche pas le droit.

**La frontière de preuve fait varier le résultat.** En direct, Codex choisit 16 variantes uniques, deux ensembles, sept abstentions et deux renvois. Gemini donne une seule variante, 24 abstentions et deux renvois. Passer aux inférences admises modifie 1 réponse Codex et 14 Gemini. Sur les trois scénarios, 20 mesures changent au moins une fois, 2 chez Codex, 20 chez Gemini. M05 rapproche abandon du renouvellement et fermeture obligatoire. Une installation encore utilisable dont le remplacement manque sépare ces règles. M22 rapproche diversification complémentaire et retraite professionnelle, sans rendre équivalents les contributeurs et le risque accepté.

Sur les 12 singletons communs avec inférences, seul M34 obtient les quatre jugements individuels favorables et la reconnaissance commune de l’arbitrage. En acceptant les réserves mais aucune erreur signalée, il en resterait cinq (M04, M05, M22, M30, M34). C’est une sensibilité après lecture. Aucune paire n’a reçu le code X de motifs incompatibles pour un même singleton. Les écarts de justification au sein d’une même orientation restent visibles, notamment M04 sur la production électrique face à tous les usages. Les contrôleurs signalent au moins un abus philosophique sur 15 mesures. Sur sept, tous deux contestent un raisonnement, mais sur six ils contestent des lecteurs différents. Seul M54 concentre deux objections sur la même réponse, celle de Codex qui étend le consentement national à une suspension unilatérale. Les regroupements par lecteur figurent sous `controle.par_lecteur`.

## Le lecteur final y gagne-t-il ?

Les juges examinent 54 paires chacun, avec le même plafond pour les deux extraits d’une paire. Victoire utile si une seule restitution permet de reconnaître une priorité étayée, une limite et une inconnue, sans invention. La simple clarté est évaluée séparément.

| Juge | E seule | R seule | Deux réussites | Deux insuffisances | Non comparables | Plus clair E / R / égalité | Guide reconnu |
|---|---:|---:|---:|---:|---:|---:|---:|
| Codex | 10 | 6 | 9 | 29 | 0 | 22 / 25 / 7 | 53/54 |
| Claude | 9 | 4 | 2 | 39 | 0 | 30 / 7 / 17 | 48/54, 6 abstentions |

| Critère sur 54 | Codex R → E | Claude R → E |
|---|---:|---:|
| Priorité visible et fondée | 48 → 52 | 31 → 49 |
| Limite concrète | 52 → 47 | 37 → 33 |
| Inconnue | 22 → 24 | 21 → 23 |
| Invention soupçonnée | 9 → 18 | 1 → 11 |

Le solde utile reste positif au retrait de chaque fiche (+1 à +5 et +3 à +6). Il provient des textes Codex (6 contre 2 et 7 contre 2), avec égalité chez Gemini (4 contre 4 et 2 contre 2). Cinq victoires E sont communes aux deux juges, M34, M43 et M44 chez Codex, M08 et M30 chez Gemini. Trois défaites communes, M11 chez Codex, M22 et M37 chez Gemini. Ainsi une abstention comme M43 peut être mieux expliquée. Le contrôle de fond peut contester une priorité pourtant lisible comme M44. Le modèle d’écriture et la place de l’inconnue changent ce qui survit à la coupe. Le style et l’alternance révèlent presque toujours le guide. On ne peut attribuer au seul contenu une préférence pour l’un des formats.

## Champs communs

Les matrices donnent Codex en lignes et Gemini en colonnes, dans l’ordre C couvert, H hors spectre établi, U indéterminé, T réorienté. Les autres cellules, dont F3, sont nulles.

| Ligne | R, colonnes C H U T | E, colonnes C H U T |
|---|---|---|
| C | 1 0 0 0 | 0 0 0 0 |
| H | 2 18 1 0 | 3 20 0 0 |
| U | 0 0 3 0 | 0 0 2 0 |
| T | 0 1 0 1 | 0 0 0 2 |

| Ensemble | Accord R | κ R | Accord E | κ E | Distance R → E, points par mesure |
|---|---:|---:|---:|---:|---:|
| Total | 23/27 | 0,655 | 24/27 | 0,690 | 18,52 → 11,11 |
| Priorités | 17/21 | 0,525 | 18/21 | 0,533 | 23,81 → 14,29 |
| Témoins | 6/6 | 1 | 6/6 | 1 | 0 → 0 |
| Énergie | 8/10 | 0,583 | 9/10 | 0,630 | 25 → 7,50 |
| Travail | 10/11 | 0,633 | 9/11 | 0,450 | 13,64 → 20,45 |
| Europe | 5/6 | 0,714 | 6/6 | 1 | 16,67 → 0 |
| Anciennes couvertures | 13/16 | 0,505 | 13/16 | 0,360 | 25 → 18,75 |
| Dont textes identiques | 4/5 | 0 | 5/5 | indéfini | 40 → 15 |
| Au moins une hypothèse consignée en E | 17/20 | 0,703 | 18/20 | 0,762 | 22,50 → 10 |
| Autres | 6/7 | 0 | 6/7 | 0 | 7,14 → 14,29 |

Ces deux dernières strates sont observées après lecture. Retirer les hypothèses philosophiques laisse les masses intactes par construction. Les mesures d’une fiche ne sont pas indépendantes. La distance est la demi-somme des écarts absolus des quatre quarts multipliée par 25. Elle baisse au retrait de n’importe quelle fiche. Le sens de l’écart de κ s’inverse sans F01 ou F17. Aucun accord sur la détection de F3 n’a pu être éprouvé.

**Transition des 16.** Le seul double C de R, M08, devient double H. Aucun double C en E. M01 passe de H/U à H/H, M35 de H/H à H/C. M05 et M34 restent H/C, M22 reste U/U. Les dix autres restent H/H. Parmi les cinq textes inchangés M01, M11, M15, M30, M44, le double H final masque deux écarts de proportions. La stabilité des six témoins n’empêche ni un renvoi contesté ni un problème de justification.

**Par lecteur.** Codex conserve 25 dominantes sur 27, Gemini 22. En couverture, Codex perd trois quarts sur M08 et reste stable ailleurs. Gemini en perd quatre sur M08 et en gagne deux sur M34 et deux sur M35. Aucun gonflement agrégé chez Gemini, deux extensions indéfendables au contrôle. Les écarts signés moyens E moins R en points C H U T sont −2,78 / +8,33 / −5,56 / 0 chez Codex et 0 / +6,48 / −10,19 / +3,70 chez Gemini. Ils ne sont pas des biais R4 par strate de fiche. Les accords sur le nombre de décisions passent de 23 à 20, sur l’instrument de 24 à 20, sur la voie R5 de 24 à 25. M57 reste en litige sur la voie. Aucun de ces codes ne certifie la faisabilité.

**Fiches complètes.** Après Hamilton, F13 donne 0 puis 8 points d’écart, F17 donne 34 puis 0. MAE historique sur 2/18 seulement, 17 puis 4. Retirer F17 renverse le résultat. Aucune strate de dix fiches complètes. Aucune comparaison avec la MAE historique sur dix-huit.

## R1 sur les fiches entières

| Méthode | I/I | I/N | N/I | N/N | Accord | κ | Énergie, travail, Europe |
|---|---:|---:|---:|---:|---:|---:|---|
| R | 13 | 3 | 1 | 1 | 14/18 | 0,217 | 4/6, 7/8, 3/4 |
| E | 16 | 1 | 1 | 0 | 16/18 | −0,059 | 5/6, 8/8, 3/4 |

I signifie inconnu, N incompatibilité. Codex retire son N sur F14. Gemini retire les siens sur F06, F07 et F14. L’accord E est entièrement constitué d’inconnus. Le contrôle strict séparé donne 16 doubles I, un double N (F14) et un conflit (F02).

- F02. Arrêter la série peut fermer les tirages futurs destinés à sa poursuite. Le désaccord porte aussi sur le choix du bloc de référence, construction ou renégociation. Ni les encours ni les coûts de sortie ne sont réglés.
- F06. Une baisse par litre n’identifie pas la taxe sacrifiée. La suppression de l’accise électrique ne tranche pas le devenir du supplément carbone. F07. Chercher à éviter une hausse ne prouve pas l’interdiction d’une ligne particulière en transition et à terme. Les deux contrôles critiquent les deux refus R de Gemini.
- F14. Les contrôleurs distinguent un régime cible de capitalisation du circuit de répartition incompatible tel quel. Les droits déjà acquis restent ouverts. La prudence générale de E a ici un coût.
- F18. Un solde net nul est compatible avec des paiements bruts et des retours égaux. Une sortie annoncée ne décrit pas à elle seule chaque convention ultérieure. Les deux contrôleurs contestent le refus de Gemini dans les deux guides. Le texte liant le solde à la sortie rend néanmoins la question du régime cible légitime.

La sélection préalable du bloc à tester reste à clarifier même avec l’identité du flux. Aucune table réconciliée, aucun montant repris. Déclaration de candidature identique entre familles sur 17/18 par guide (κ 0,64), avec inversion des deux réponses sur F06. Les 16 doubles oui ne certifient pas les mêmes règles. Voir [obligations](obligations.json).
