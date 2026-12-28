# Contre-audit du 26 décembre 2026

**Avis de clôture** — Les six livraisons sont présentes. La comparaison reste suspendue. Le mandat de reprise impose la résolution de toutes les revues avant comparaison. Écarter une fiche ou calculer un accord à titre indicatif contournerait cette condition. Aucun résultat de substitution.

## Revue des documents

Quatre contrôles indépendants en lecture seule ont examiné les extraits signalés. Les identifiants de contexte dans [revues.json](revues.json) permettent de relier leurs avis aux lots. Le profil utilisé est `quality-gate`, gpt-6.3-astra en high, sans historique. Chaque contrôleur a reçu le guide et les extraits de son dossier, avec le paquet de son thème pour les deux derniers contrôles. Chaque extrait regroupait la pièce, le motif du lecteur et sa trace de calcul. Ces avis ne sont ni des bulletins supplémentaires ni l’arbitrage d’un désaccord entre lecteurs.

| Contrôle | Constat sur pièces | Limite |
|---|---|---|
| 5a8061 | Deux chemins distincts pour le gel des appels et le retrait d’avantages. Une compression documentée sur la trajectoire énergétique. | La première inspection a jugé les deux cas clôturables sur leurs seuls extraits. Elle ne pouvait pas contrôler les mécanismes historiques hors extraits. |
| 359bb6 | La séparation du commandement et de l’Alliance est motivée. Les faits historiques et le préavis ajoutés n’apparaissent pas dans la pièce. | L’[examen extérieur](verification-otan.md) ne change pas les conditions de la lecture initiale. |
| 556def | Six pièces identiques au paquet. Deux compressions correctes avec justification de fond contestée, quatre cas juridiques mixtes insuffisamment étayés. | Une hypothèse de procédure ne prouve pas une obligation ni les effets du refus d’une voie sur les autres. |
| 951ab6 | Trois cas mixtes sur le travail. Les deux citations F2 sont littérales. Les procédures avancées pour l’âge, les salaires ou les horaires dépassent les indices fournis. | Des alternatives présentées au conditionnel restent à distinguer d’un acte nécessaire et documenté. |

Un nouveau contrôle indépendant a confronté les douze extraits au guide et aux mécanismes pertinents. Il confirme l’identité des pièces, les pertes observées et les huit réserves relatives aux chemins juridiques. L’indice de promulgation en A01/P7a510b2295-3 permet de clore le contrôle du chemin et du refus dans les limites du motif. Le type exact de loi demeure une inférence. La même mention ne suffit pas à justifier d’autres alternatives de suspension ou une permanence du retrait.

**Réserve supplémentaire conservée.** Le contrôle élargi a relevé que la nature fossile du secours invoquée en A01/P6854b3ed6a-1 ne ressort pas du mécanisme cité. L’orchestrateur garde donc cette réserve de fond malgré l’avis initial favorable sur l’arrondi et la voie juridique. Le même critère de preuve s’applique aux deux autres compressions. Le constat sur la visibilité du calcul est clos pour les trois. Aucune destination nouvelle n’est attribuée.

## Rejeu et garantie d’arrêt

Un contrôle technique séparé du code, sans lecture des bulletins, a identifié deux faiblesses. Une clé JSON répétée pouvait masquer un refus de clôture et l’import ordinaire acceptait un identifiant de tiers. Le module rejette maintenant ces deux entrées. Les [tests de régression](../../../../tests/test_v30_campagne03.py) couvrent notamment les clés répétées, le brut modifié, le sixième lot incomplet, une trace de compression et la suspension avant calcul.

L’[inventaire](etat.json) lie les six bruts, les traces, les calculs et les décisions de revue au gel. Le rejeu contrôle chaque lot avec `scripts.v30_trace03`, vérifie séparément les dominantes et la taxonomie et exige un avis par cas signalé. Les contrôles automatisés ne certifient pas le contenu de tous les motifs non signalés. Les analyses de fond ont ciblé les douze occurrences à examiner. La suspension interdit les projections, la comparaison et la recherche de désaccords par rapprochement des réponses.
