# V3-2b.2 · Dernière passe avant le prototype citoyen

Ce mandat s’exécute uniquement sur demande du porteur. Il autorise une étude hors catalogue sur le thème 06. Il laisse au porteur la décision de lancer V3-2c.

**Question de sortie.** Peut-on montrer honnêtement à un lecteur ce qu’il gagnerait, ce qu’il sacrifierait et ce qu’il pourrait encore choisir en optant pour une garantie personnelle à la retraite ?

La [première passe](conception2b/README.md) a mis en évidence une priorité que les quatre visions historiques ne reproduisent pas intégralement. Le [jury](conception2b/evaluation.md) a rendu un avis `A_RENFORCER`. L’accord de principe du porteur permet de poursuivre l’étude. Le barème, le financement, la représentation et l’intégration restent à décider.

## Reprise

Lire la [charte](../../AGENTS.md), les sections actives de [CURRENT_PHASE_DEV](../../CURRENT_PHASE_DEV.md) et de la [feuille de route](../../ROADMAP.md), le [mandat V3-2](PROMPT_V3-2.md) et le [bilan de 2b](conception2b/bilan.md). Consulter les pièces liées ci-dessous selon les besoins. Respecter le [routage](../../config/codex_routing.json) et les limites de concurrence.

Le dépôt observé à la préparation du mandat contient la première passe dans `a28071d`. La livraison antérieure portait la référence `e79646e` dans un bundle distinct. Vérifier le HEAD courant, l’état de travail et les droits Git une fois. Rejouer depuis la racine `uv run --no-sync python -B synthese/v3/conception2b/rejeu.py`. Si la référence locale passe ces contrôles, poursuivre depuis elle sans exiger la présence du bundle antérieur. Préserver les travaux locaux.

Travailler dans `synthese/v3/consolidation2b2/`. Conserver les pièces, avis et scellés antérieurs. Réutiliser les résultats solides et limiter les nouveaux travaux aux trois questions suivantes.

## 1. Que perd-on si la garantie devient un choix transversal ?

Produire un seul tableau comparant les 32 heures, le départ à 62 ans, la prolongation de la vie active, la continuité de l’emploi et du salaire, et l’autonomie économique à la retraite. Reprendre les [correspondances](conception2b/impact.md). Appliquer le même test à chaque proposition.

- Quelle décision change lorsque les ressources manquent ? Qui en paie le prix ?
- Que perd-on si l’on retire cette vision et que l’on recompose son meilleur équivalent avec les autres ?
- Quelles décisions peuvent être prises ensemble ? Où rencontre-t-on un conflit de droits, de calendrier, de ressources ou de financement ? Indiquer les inconnues.

La possibilité de cumul ne suffit ni à écarter une vision ni à autoriser l’addition des budgets. Distinguer autonomie du principe, compatibilité opérationnelle et représentation à l’écran. Vérifier notamment si l’on peut accepter la garantie et refuser un changement d’âge ou d’horaires, et réciproquement.

Préparer pour V3-2c deux présentations courtes à contenu identique, l’une sous forme de cinquième carte complète, l’autre sous forme de droit transversal. Conserver dans les deux le coût, le financement envisagé, l’ordre des priorités, le renoncement et les possibilités de refus. Isoler ce que changerait une règle d’exclusivité. Ne pas imposer cette règle dans un seul des deux textes puis attribuer la différence à leur mise en page.

## 2. À dépense égale, qui est le mieux protégé ?

Reprendre les [cas 1, 3 et 5](conception2b/cas.md) et les [calculs](conception2b/calcul.py). Opposer la garantie personnelle B à la garantie familiale F présentée comme une option autonome. Conserver la carrière A et l’articulation C comme repères lorsque leur présence change la conclusion.

- Reproduire les deux couples du cas 5 à dépense et impôt identiques. Ajouter un partage partiel explicite. Distinguer versement nominatif, argent effectivement accessible et revenu du ménage après financement. Montrer quand le classement s’inverse et selon quel critère.
- Isoler autant que possible l’effet du choix de l’unité de ressources de celui du seuil et de la pente. Distinguer la comparaison à paramètres communs de celle à enveloppe égale. Si les deux conditions ne peuvent être réunies, le dire.
- Montrer en un tableau ce que changent les pentes de 50, 75 et 100 % à seuil constant. Expliquer le minimum obtenu à ressources nulles et le gain conservé sur 100 € de ressources supplémentaires sous le seuil. Traiter les interactions avec les aides antérieures séparément. Les 65 ans, les 1 200 € et les 75 % restent des hypothèses.

Les cas fictifs illustrent des mécanismes. Ils ne mesurent ni la fréquence du partage ni l’effet national. Réserver au test humain la compréhension des deux présentations.

## 3. Qui financerait le nouveau droit ?

Prendre le [budget de première passe](conception2b/budget.md) comme référence. Conserver les essais de majoration de 17 et 22 % du **montant positif de l’impôt sur le revenu**. Étudier deux autres financements qui répartissent réellement l’effort autrement. Choisir les assiettes selon la qualité des preuves disponibles et expliciter les usages concurrents des recettes.

Comparer à service identique, notamment à plein recours central. Donner pour chacun la base, la formule, le taux nécessaire, le rendement différentiel, les perdants, les interactions avec le thème 12 et la condition qui ferait échouer le financement. Distinguer clairement hausse du prélèvement, perte éventuelle de recettes existantes et solde public complet. Tester la sensibilité aux bornes déjà disponibles. Ne compter aucune ressource deux fois.

Vérifier en session les sources primaires datées de toute nouvelle donnée ou affirmation juridique et donner leurs URL directes. Respecter les conventions de la charte, dont la mention `[Estimation ordre de grandeur]`. Si une assiette manque, donner le seuil calculable et la preuve manquante. Ne pas fabriquer un rendement ni considérer un financement comme adopté.

Garder les compléments empiriques et juridiques à **une page chacun au maximum**, intégrés à l’annexe. Résumer les bornes, les données jointes requises pour une microsimulation et les conséquences de la réserve européenne selon les trois scénarios R5. Réutiliser [l’étude juridique](conception2b/droit.md). Ne rouvrir une recherche que si une pièce nouvelle peut modifier une affirmation nécessaire au prototype ou au chiffrage des deux financements.

## Évaluation et décision de sortie

Une seule confrontation ciblée suivant la [méthode](METHODE_PHILOSOPHIES.md) et la [grille](GRILLE_V3-1.md). Utiliser un paquet commun anonymisé, avec F sur sa propre carte à égalité de détail avec B. Centrer les questions sur la symétrie du retrait, la comparaison B/F à coût égal et les sacrifices présentés. Limiter les paires aux comparaisons utiles. Codex et Gemini Neon High via agy rendent leurs avis indépendants, scellés avant objections communes et contradiction, puis démasquage. Signaler toute limite de procédure. Ne pas rejouer la découverte ni la campagne complète.

Confier à `quality-gate` les contrôles de calcul et de symétrie. Soumettre ensuite les pièces utiles à un nouveau `jury-editorial` isolé, sans ancien verdict, rapports antérieurs ni justifications de correction. Préparer pour lui des extraits autonomes qui ne révèlent pas les conclusions précédentes.

**Seul critère éditorial de passage proposé pour V3-2c** — les deux présentations permettent-elles de tester loyalement la compréhension du droit, de son coût, des renoncements et des choix encore possibles, sans promesse de financement ni de faisabilité acquise ? Demander au jury un avis motivé sur ce point et les éventuelles formulations trompeuses à corriger. Distinguer les réserves qui affectent la lecture de celles qui conditionneraient une activation en V3-2d.

Une incertitude financière ou juridique correctement exposée peut rester ouverte. La préparation du prototype ne nécessite pas un verdict gouvernemental global `SOLID`. Le test de lecture réel appartient à V3-2c. Reprendre le [protocole proposé](conception2b/bilan.md), avec ordre alterné et réponses libres. Aucun agent ne remplace un lecteur humain.

## Livraison et arrêt

Limiter la restitution à trois documents courts, accompagnés des scripts, résultats et pièces de contrôle nécessaires.

1. Une note de décision de deux pages au plus avec recommandation, meilleur argument contraire, réserves et arbitrages du porteur.
2. Les deux présentations et le protocole de lecture pour V3-2c.
3. Une annexe réunissant le tableau des cinq visions, les cas, les financements, les sources et les limites.

Vérifier les calculs, les renvois, les scellés et la non-régression des 72 variantes et des 72 choix de P1–P4. Exécuter les contrôles locaux pertinents. Distinguer les tests exécutés des résultats antérieurs. Appliquer la charte pour les écritures atomiques, `uv run --no-sync` et la livraison Git. Si Git est protégé, produire un seul bundle cumulatif vérifié depuis la base locale effective, mandat inclus.

Déclencher `journal-phase` à la fin du jalon pour [CURRENT_PHASE_DEV.md](../../CURRENT_PHASE_DEV.md) et [HISTORIQUE.md](../../HISTORIQUE.md). Réserver `sync-docs-phase` à la clôture validée de la phase, avec mise à jour des documents concernés, dont [ROADMAP.md](../../ROADMAP.md).

Laisser ouverts les [quatre arbitrages réservés](consolidation2a/arbitrages.json). Ne toucher ni au catalogue, ni aux schémas, ni à la charte, ni à P1–P4, ni au site. Aucun recalcul macro de proposition, score partisan, accès aux 45 fiches réservées, prototype ou déploiement.

**Fin de V3-2b après cette passe.** Aucun V3-2b.3. En cas de difficulté persistante, présenter au porteur la décision précise et ses conséquences. Arrêt au bilan, sans lancement automatique de V3-2c.
