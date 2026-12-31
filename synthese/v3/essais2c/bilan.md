# Essais du complément de revenu · Bilan proposé le 31 décembre 2026

## Dernier retour transmis et décision proposée

**Recommandation au porteur.** Terminer la série exploratoire et clore V3-2 avec l’option A déjà arbitrée. La décision de clôture reste à prendre. Garder la [fiche révisée](http://127.0.0.1:8726/projet) comme exemple pour la méthode de lecture. La compréhension en première découverte et le retour autonome depuis une preuve restent à vérifier sur la future interface. Le [mandat V3-3](../PROMPT_V3-3.md) attend une autorisation distincte.

**Dernière personne, notes du porteur.** Elle demande d’où vient le seuil, ce que permet de payer l’aide selon le logement et le patrimoine, ce que l’on pourrait financer à la place et pourquoi les chiffrages divergent autant. La [version vie commune](http://127.0.0.1:8726/projet-31-vie-commune) était proposée. La version effectivement consultée, le caractère spontané des remarques, les relances et le trajet de lecture ne sont pas consignés. Ces questions justifient des explications. Elles ne prouvent ni incompréhension ni maîtrise du reste.

**Révision du 31, quatrième version.** L’origine du choix et du seuil, [le quotidien selon le logement](http://127.0.0.1:8726/projet#quotidien), le calcul des trois coûts à recours intégral et [trois autres usages de moyens publics](http://127.0.0.1:8726/projet#autres-projets) complètent la fiche. Les [sources et limites des budgets](budgets.md) distinguent ressources propres, logement et patrimoine. Le panier actualisé ne calibre pas le seuil. Aucune lecture humaine de cette révision n’est attestée. Les vérifications techniques portent sur les calculs, les liens, l’ouverture des volets et la navigation à trois largeurs.

**Retour du porteur.** La justification d’une nouvelle vision et le lien entre promesse et financement de P1–P4 nécessitent une réponse à l’échelle du projet. Voir la [note stratégique et les exemples de rédaction](../BILAN_V3-2.md) et les [règles transférables](regles-lecture.md). Les révisions successives ont mis au jour des questions utiles de lecture. Elles n’autorisent aucun taux de réussite, aucun choix entre B et C et aucune généralisation du [pré-tri assisté](lisibilite.md).

## Avant le dernier retour · Troisième version du 31 décembre

### Question signalée par le porteur · Effet de la vie commune

Le porteur signale qu’une question d’une personne testant la fiche a suscité une discussion sur la perte d’aide à la mise en couple. Le raisonnement transmis ensuite vient de Neon. La formulation initiale de la question, la version lue, les éventuelles relances et le trajet de lecture ne sont pas documentés ici. Ne pas déduire une séance supplémentaire, une préférence ou une difficulté de compréhension.

La [version précédente](http://127.0.0.1:8726/projet-31-v3) reste disponible. Le [cas ajouté dans le volet des aides existantes](http://127.0.0.1:8726/projet#vie-commune) reprend les deux règles pédagogiques à 75 % et l’[exemple de la personne seule](../consolidation2b2/annexe.md#L51). L’Aspa versée entre dans les ressources avant le calcul du complément. Distinguer la variation déjà présente avec l’Aspa et l’effet propre du projet. Les comportements de mise en couple et les risques de fausse déclaration restent des hypothèses.

**Correctif avant séance.** La relecture de Neon a signalé que le seuil ajusté n’apparaissait que dans le détail. Le tableau affiche désormais les deux seuils avant les versements. Les montants restent identiques. Lors de la reformulation libre, relever si la personne évoque spontanément qui devrait attendre, puis distinguer ce qu’elle retrouve après relance. La fatigue de lecture est une hypothèse à vérifier. Cet avis éditorial ne compte pas comme une séance.

### Relecture du porteur de la [deuxième version du 31](http://127.0.0.1:8726/projet-31-v2)

Le porteur demande si les deux modes de calcul coûtent autant en France et souhaite limiter les reprises sur les futures fiches. Le tableau est désormais accompagné d’une limite explicite et d’une explication dépliable. À 2 400 € pour deux, sous hypothèses communes, le calcul familial peut réduire les versements. À 2 700 €, les écarts se compensent uniquement dans l’exemple. Les montants nationaux publiés dans la fiche portent sur le droit individuel. Aucune nouvelle estimation nationale ni observation de lecteur.

### Relecture du porteur de la [première version du 31](http://127.0.0.1:8726/projet-31-v1)

Le porteur trouvait le montant du complément plus difficile à expliquer sans la barre. Il souhaitait nommer le second couple et recentrer le passage sur la décision publique. Il a demandé si le même foyer pouvait payer 20 000 € d’impôt et bénéficier du complément. Cette relecture ne constitue pas une nouvelle première découverte.

La deuxième version combine barre et accolade, nomme Claude et Dominique et remplace le graphique du partage par les conséquences des deux règles. Le cas fiscal distingue revenu personnel et imposition commune, avec les hypothèses et le calcul au [barème 2026 de Service Public](https://www.service-public.gouv.fr/particuliers/vosdroits/F1419). Le montant d’impôt fictif de 100 € par mois reste un exemple générique, sans attribution à Camille et Alex. Aucune nouvelle observation de lecteur sur cette version à ce stade.

## Préparation et première version du 31 décembre 2026

Le porteur demande une amélioration après chaque retour. Ouvrir [la fiche en cours](http://127.0.0.1:8726/projet) avec le serveur des essais ci-dessous. Le [témoin du 30 décembre](http://127.0.0.1:8726/projet-30-decembre) et ses fichiers restent intacts. Le serveur historique ne propose que la version initiale.

```powershell
uv run --no-sync --cache-dir .uv-cache python -B synthese/v3/essais2c/serveur_essais.py
```

Garder la [fiche d’animation](../prototype2c/fiche-essais.pdf) hors de la vue du participant. Inscrire la version en tête des notes anonymes. Garder la première explication avant les relances. Relever notamment à quoi sert le seuil, ce qui change à budget égal et ce que le partage change pour Camille. Ne pas suggérer les réponses. Conserver le trajet de vérification et de retour. Distinguer une première découverte d’une relecture.

La fiche révisée regroupe les questions sur le couple, nomme Alex, montre le calcul par accolade et met la répartition des 525 € au premier niveau. Elle distingue l’effet net de l’impôt et les frais de gestion. Le sommaire suit la lecture. Un volet présente des prestations françaises comparables. L’étude à budget égal et les hypothèses financières d’origine restent accessibles.

Chaque version a ses propres observations. Un retour différent avec un autre lecteur et un texte modifié ne permet pas d’attribuer l’écart à la réécriture. La vérification technique se rejoue avec `uv run --no-sync --cache-dir .uv-cache python -B synthese/v3/essais2c/verifier.py`.

## 31 décembre 2026 · Retour transmis par le porteur

Une personne a commenté la [version illustrée du 30 décembre](../prototype2c/bilan-essais.md). Les remarques ci-dessous proviennent des notes du porteur. Le caractère de première découverte, les éventuelles relances et le trajet de navigation ne sont pas renseignés. L’[essai initial](../prototype2c/essai.md) reste distinct.

### Ce que rapporte la personne

- **Se repérer.** Elle souhaite garder le sommaire sur le côté pendant la lecture.
- **Lire le calcul.** Dire qu’une somme « manque encore » peut laisser croire qu’il faudrait la verser. Elle propose une accolade reliant les deux lignes, 900 € de retraite et 225 € de complément, au total de 1 125 € par mois.
- **Comprendre le choix en couple.** Les deux grands titres donnent l’impression de sujets distincts. Elle propose de regrouper les deux questions sous « La vie en couple », de nommer la personne qui vit avec Camille et de présenter le dilemme avant les exemples. Elle juge important de rendre visible ce que les 225 € de différence permettraient de verser à l’autre couple. Elle voit mal à quoi sert l’exemple du partage intégral.
- **Comprendre le coût.** Elle demande combien coûterait la gestion du complément et si un foyer pourrait verser davantage d’impôt qu’il ne recevrait d’aide. Il s’agit d’une question soulevée pendant la lecture.

### Ce que ce retour laisse ouvert

L’utilité de l’exemple de partage a été mise en question. Les notes ne permettent pas de conclure que la personne a confondu le calcul du droit et l’argent effectivement accessible. La reformulation libre, les renoncements, la recherche d’un justificatif et le retour au passage ne sont pas documentés. Aucune conclusion de fréquence ni de réussite.

La question du porteur sur les aides françaises et le compte joint est distincte du retour de cette personne. La [grille de séance](../PROMPT_V3-2c-essais.md) reste inchangée pour les prochaines lectures.
