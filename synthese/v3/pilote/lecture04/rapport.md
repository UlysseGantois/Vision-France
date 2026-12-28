# V3-0.4 · Ce que la nouvelle méthode a changé

27 décembre 2026 · [Mandat](mandat.json) · [Plan enregistré avant lecture](plan.json) · [Bilan vérifiable](bilan.json) · [Contre-audit et limites](contre-audit.md)

**Les deux familles ont terminé. La méthode documente mieux plusieurs décisions, mais la reproductibilité des scores demeure inconnue.** Les contrôles interdisent la comparaison des notes. Aucun accord, kappa, écart de masses, biais ou classement provisoire n’a été produit pour cette campagne. La dernière référence chiffrée reste [V3-0.2](../reprise02/accord.json), en échec. Aucun passage à V3-1.

## Le résultat qui répond à la question sur les progrès

Sur les **11 objections** qui restaient ouvertes dans la [campagne précédente](../campagne03/rapport.md), deux contrôles indépendants jugent que **8 sont traitées sur le point précis qui posait problème**. Ils maintiennent deux objections et divergent sur la dernière. Ces chiffres décrivent la documentation produite sur les mêmes pièces. Ils ne mesurent pas l’accord entre les deux lecteurs politiques.

| Problème antérieur | Examinés | Deux avis favorables | Deux réserves | Avis divergents |
|---|---:|---:|---:|---:|
| Procédure juridique et effet d’un refus | 8 | 6 | 1 | 1 |
| Périmètre et technologie en énergie | 2 | 2 | 0 | 0 |
| Survie d’une économie sans les achats | 1 | 0 | 1 | 0 |
| **Total** | **11** | **8** | **2** | **1** |

**Pourquoi 8 ne signifie pas 8 dossiers réglés.** Sur ces huit occurrences, cinq ont aussi reçu un avis favorable sur l’ensemble de la réponse examinée. L’une de ces cinq reste rejetée par le validateur. **Quatre sur onze** franchissent donc les trois contrôles. Les autres peuvent avoir corrigé le point initial et introduit ou révélé un autre défaut.

Le douzième cas historique, déjà clos sur un périmètre limité, sert de témoin. L’examen général accepte la nouvelle réponse. Le contre-audit conteste qu’une date de promulgation suffise à établir une condition juridique. Cette divergence est conservée. Aucune clôture ancienne n’est modifiée.

## Pourquoi aucun score ne peut être publié

Une occurrence désigne la réponse d’un lecteur à une mesure. Les 18 fiches du pilote contiennent 60 mesures, soit 120 occurrences pour deux lecteurs. Les six réponses sont scellées.

- **116 sur 120** passent les contrôles de forme. Les [quatre incidents](etat.json) sont détaillés ci-dessous.
- **55 examens indépendants** couvrent les 51 alertes documentaires, les quatre incidents et la totalité des cas historiques, sans doublon. Sur les 55, 39 ont un avis favorable et 16 restent ouverts. Les 65 autres occurrences ont été contrôlées automatiquement et n’ont pas reçu ce même examen de fond.
- Trois incidents se trouvent aussi parmi les 16 réserves. Cela donne **17 occurrences bloquantes distinctes**. Cette liste décrit les obstacles à l’import et les avis de première revue. Le contre-audit ciblé ajoute des nuances séparées.
- Les déclencheurs de revue ont changé. Comparer directement les onze anciennes réserves au nombre actuel de seize donnerait une impression trompeuse de dégradation.

| Incident | Diagnostic | Conséquence |
|---|---|---|
| `G18/P71688e9ef1-2` et `G18/Pb60e7d6c60-2` | Le détecteur réagit à « pas de conflit F1 » et « sans conflit F1 ». Chaque réponse désigne un propriétaire. | Deux faux positifs de détection. Le second cas conserve une réserve de fond sur le retrait d’une décision. |
| `G06/Pd4405f2b56-4` | Le même marqueur juridique est répété dans le motif. | Rejet formel. Les contrôleurs divergent aussi sur les conséquences d’un échec de la négociation. |
| `A01/P6854b3ed6a-1` | Le raisonnement et les preuves décrivent quatre décisions, la liste de calcul n’en porte que trois. | Incohérence interne. Même si la destination finale paraît identique, la réponse n’est pas reproductible telle quelle. |

Les [tests de régression](../../../../tests/test_v30_lecture04.py) reproduisent les trois types d’incidents sur des fictions. Aucune réponse n’a été réécrite, aucun cas retiré et aucune règle assouplie. Même si les quatre problèmes de forme disparaissaient, **13 autres réserves de fond** suffiraient à maintenir la suspension.

## Ce qui mérite encore du travail

Les [16 réserves](revues.json) portent sur le découpage ou le retrait dans dix cas, la comparabilité du domaine ou du sacrifice dans six et les voies juridiques dans deux. Deux cas cumulent deux motifs. L’obstacle le plus fréquent est la preuve qu’une décision peut exister seule.

- **Salaire et aide aux entreprises.** L’aide vise les petites entreprises qui en ont besoin. La mention séparée d’une condition salariale ne permet pas de déduire ce qui se passerait si la hausse disparaissait.
- **Financement de deux commandes.** La lecture ne déduit plus une suppression autonome de crédits de leur simple réaffectation. Elle doit encore dire si les commandes restent prescrites et exécutables sans cette ressource, ou si cette conséquence est inconnue.
- **Calendrier et procédure.** Une date peut délimiter les installations concernées sans établir la procédure requise. Sur 116 occurrences formellement acceptées, 108 ont le marqueur juridique « inconnu », quatre « mixte » et quatre « acte ». La prudence limite les affirmations sans preuve. Elle peut aussi masquer des indices exploitables. Ces chiffres n’établissent pas l’exactitude des 108 abstentions.

**Recommandation.** Avant d’engager une autre campagne, éprouver sur fictions un formulaire qui dérive le nombre de décisions de la liste de preuves, enregistre le conflit F1 dans un champ explicite et sépare le marqueur juridique du texte libre. Pour le fond, distinguer trois questions dans le test de retrait. Que prescrit le texte initial ? Que maintient-il explicitement si la décision voisine disparaît ? Qu’est-ce qui reste matériellement exécutable ? Une inconnue sur la troisième question ne tranche pas les deux premières. Cette proposition n’est pas appliquée au gel actuel.

Les contrôles ont consommé l’autorisation d’une campagne. Aucune décision politique, réouverture de la validation externe, modification des variantes ni nouvelle campagne n’est engagée.
