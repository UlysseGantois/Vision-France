# V3-3 · Bilan après calibration et proposition de clôture

**31 décembre 2026 · Avis au porteur.** Les [contrats et échéanciers](consolidation_comptes/README.md) et [B1 v2](b1/consolidation-b1-v2.md) sont remis sur la base `ac5ca41`. V3-3 reste ouverte. La proposition ci-dessous modifie la séquence de couverture prévue. Elle requiert une décision du porteur.

## Ce que les contrôles établissent

Les contrôles communs ont reproduit les anomalies A1 et A2 dans le témoin isolé, puis vérifié les corrections actuelles. Les 38 tests du fil 1, 55 tests B1 et 45 tests ciblés sur les comptes et scénarios passent. Les 18 manifestes, le contrôle de synthèse, la migration B1 et les 279 renvois des vérificateurs du pilote et du lot 06 passent aussi. Les données, le moteur et les résultats P1–P4 restent inchangés. Les tests de contrats ne qualifient pas les fiches réservées. Les 72 variantes historiques ne disposent toujours pas d’un contrôle juridique détaillé par bloc.

Comparaison des empreintes à `ac5ca41` selon [le calcul du dépôt](../../scripts/audit_manifests.py). Corpus et publication identiques. Gouvernance modifiée par les deux schémas et la feuille de route, exécution modifiée par les deux scripts de validation. Le [contrôle de synthèse](../../scripts/check_synthese.py) compare le corpus indépendamment de ces évolutions. Aucun témoin historique remplacé.

Le [registre des échéanciers](consolidation_comptes/choix.csv) donne deux lectures complémentaires des mêmes 72 choix.

- **Sens des écarts.** Sur 65 séries comparables, 41 besoins simulés sont plus faibles, 6 plus élevés, 16 identiques et 2 compatibles avec les arrondis. Sept autres séries ne fournissent qu’un point.
- **Justification.** Parmi les 47 différences hors arrondis, 7 adaptations de coalition sont décrites et leur montant reste à justifier. Les 40 autres écarts restent à réconcilier. Un report de dépense peut aussi retarder le service rendu. Ce comptage ne chiffre aucune économie.

Maintenir les comptes comme référence de travail. Comparer les scénarios au témoin du même moteur. Avant publication, documenter d’abord le changement de signe du 11 en P3, la migration du 08 en P1, le personnel du 03 en P4, les profils du 13 et la prolongation des fonds temporaires du 11. Examiner aussi P2-18 et P1-01, deux écarts importants sans calendrier réconcilié. Toute correction de référence reste distincte. Voir le [diagnostic](consolidation_comptes/diagnostic.md), les [premiers engagements](consolidation_comptes/engagements.md) et les [votes supplémentaires](consolidation_comptes/votes.md).

## Décisions humaines

Les [avis de calibration](CALIBRATION_V3-3_RESULTATS.md) sont repris dans les [cartes](b1/relecture.md). Cinq passages sont confirmés, deux restent en attente et onze n’ont pas été examinés pendant la séance. Un avis sur le passage ne valide pas ses usages. La qualification des liens ajoutée ensuite reste éditoriale.

**Socle de Camille, formulation proposée au porteur.** Camille touche déjà une pension. Elle fait partie des retraités visés. Le texte annonce un socle sans condition dès 65 ans, sans préciser si une personne sans pension en bénéficierait. Le mot « conserver » ne dit pas quelles règles actuelles subsisteraient. Aucune durée de cotisation n’est indiquée. Si le socle remplace une part égale des 900 € de Camille, elle ne gagne rien. S’il s’ajoute à sa pension sans réduire ses autres droits, elle gagne. Il manque le montant et la règle pour les pensions déjà liquidées. Le passage sur la capitalisation ne permet pas de calculer l’effet pour Alex, dont on ignore s’il cotise encore. [Texte de Nouvelle Énergie](https://www.unenouvelleenergie.fr/notre-programme/reussir-une-nouvelle-ambition-francaise/) · [Carte à arbitrer](b1/relecture.md#carte-06-03).

L’[amendement I-748](https://www.assemblee-nationale.fr/dyn/17/amendements/3210A/AN/748) renvoyait encore un écran de maintenance lors de la revue. Maintenir les réserves. La comparaison fiscale reste un contre-exemple conditionnel.

## Dernier lot proposé, sur autorisation seulement

1. **Rendre la relecture praticable.** Préparer une saisie locale légère avec aperçu avant validation. Associer l’avis à la version réellement lue, au passage, à l’interprétation ou au lien choisi. Conserver motifs et historique. Tester sur copie le refus d’un avis périmé, la dissociation de deux liens et le maintien d’un avis en attente. Aucun visa déduit.
2. **Terminer la revue du pilote.** Présenter les dix cartes hors séance, groupées par difficulté ou source commune. Relever les temps observés, sans extrapoler les 16 minutes initiales. Autoriser une réserve motivée comme issue finale de la revue. Vérifier les omissions et les lectures dans les deux sens. Ne rendre aucune pièce inaccessible bloquante pour les autres.
3. **Vérifier sur cas fictifs les limites d’affichage.** Une divergence ne constitue pas un soutien. Une donnée manquante ne vaut pas zéro. Un montant ou une condition de scénario ne se transfère jamais automatiquement à un acteur. Distinguer une source non vérifiée d’une ambiguïté confirmée.
4. **Décider de la sortie.** Livrer le bilan des quatre thèmes, des points suspendus et du travail restant sur les quatorze autres. Pour le 12, un seul acte a été examiné. Avant V3-4, remettre le choix B/C avec la mention « non départagé » en l’absence de comparaison équitable. Garder l’option A hors simulation. Soumettre séparément au porteur la clôture méthodologique limitée, le report du reste de la couverture et l’ouverture de V3-4.

Si cette séquence est approuvée, commencer V3-4 par un prototype hors publication et des lecteurs découvrant les cas. Comparer B et C à information, exemples et aides équivalents, en observant d’abord la compréhension spontanée du financement, du sacrifice et du refus séparé. Si la comparaison reste indécise, maintenir A. Le registre sur les 18 thèmes reste à réaliser. Aucune décision de publication, de recalcul ou de réouverture des 45 fiches.
