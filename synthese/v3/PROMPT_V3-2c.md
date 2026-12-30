# V3-2c · Prototyper les parcours et tester ce que le lecteur comprend

Ce mandat s’exécute sur demande du porteur. V3-2b est close. Le [jury de la dernière passe](consolidation2b2/controle/avis.json) a jugé les textes aptes à un test sous réserve des précisions intégrées. La compréhension humaine, la représentation définitive, le financement et l’activation restent ouverts. Aucune V3-2b.3.

**Question directrice.** En partant d’une situation vécue, un lecteur peut-il expliquer ce qu’une politique changerait, qui en supporterait le prix, ce qu’il resterait libre de choisir et comment vérifier une affirmation ?

## Reprise

Lire [AGENTS.md](../../AGENTS.md), les sections actives de [CURRENT_PHASE_DEV](../../CURRENT_PHASE_DEV.md), [ROADMAP](../../ROADMAP.md) et [STATE](../../STATE.md), le [mandat V3-2](PROMPT_V3-2.md), les [arbitrages européens](ARBITRAGES_V3-1a.md), la [sélection citoyenne](consolidation2a/selection.md), les [questions communes](situations/transversales.md) et la [décision de fin de 2b](consolidation2b2/README.md). Utiliser le [protocole de lecture](consolidation2b2/lecture.md) et son [annexe](consolidation2b2/annexe.md) comme références. Consulter les passages utiles du [cadrage UX](../../web/DESIGN_SPEC.md) et le [routage](../../config/codex_routing.json).

Vérifier une fois les droits Git, l’état de travail et la base effective. La livraison V3-2b.2 est le sommet `304b354` sur `a28071d`, éventuellement repris sous une autre référence locale. Vérifier le bundle s’il est présent et rejouer `uv run --no-sync python -B synthese/v3/consolidation2b2/verifier.py`. Préserver le travail local et la filiation vérifiée. Isoler les nouveaux fichiers dans `synthese/v3/prototype2c/`, hors compilation du site public.

## 1. Chercher les preuves avant de figer les écrans et le test

Appliquer le [complément scientifique](../AGENTS.md). Limiter l’ensemble de la phase à cinq méta-analyses pertinentes au maximum, sans minimum ni synthèse statistique à produire. Les solutions inédites restent testables. Pour le 06, le [repère sur le niveau de vie et le logement](reperes/06-niveau-de-vie.md) peut éclairer la navigation libre après les deux lectures. Préserver les textes et le déroulé de l’expérience.

Faire une recherche bibliographique ciblée en français et en anglais **avant** de choisir le protocole et la présentation des chiffres. Priorité aux questions dont la réponse changerait une décision de conception.

- Comment repérer un malentendu sans orienter la réponse par une relance ?
- Comment distinguer compréhension d’un arbitrage, difficulté de calcul et effet du format des nombres ?
- Que peut-on conclure de deux lectures successives lorsque la seconde bénéficie de la première ?

Chercher les revues de littérature, études comparatives ou expérimentales pertinentes et guides méthodologiques publics. Rechercher aussi des résultats contraires. Ouvrir les sources originales, dater et citer les passages décisifs. Pour chaque décision importante, noter brièvement la question, les requêtes et bases consultées, le résultat, la population et la méthode, les limites de transposition et ce qui change dans le prototype. Si la preuve manque, nommer l’hypothèse à tester. Conserver cette trace dans le protocole. Aucune prétention à l’exhaustivité.

Points de départ à revérifier en session :

- [CDC/NCHS, 2024, Cognitive Interviewing](https://www.cdc.gov/nchs/ccqder/question-evaluation/cognitive-interviewing.html) pour les relances et l’analyse qualitative. Adapter au test de textes politiques.
- [Insee, 2012, La mise en commun des revenus dans les couples](https://www.insee.fr/fr/statistiques/1281044) et [Chang et Ko, 2026, Intrahousehold inequality and savings in retirement](https://onlinelibrary.wiley.com/doi/full/10.3982/QE2462) pour contrôler les limites des exemples sur les couples. L’enquête française impose au moins un actif. Le modèle sur couples retraités américains n’établit aucun taux de partage en France. Conserver les cas fictifs comme tels.

Séparer les résultats empiriques, les hypothèses du prototype et les préférences normatives. Si une nouvelle évaluation de fond est nécessaire, suivre la [méthode](METHODE_PHILOSOPHIES.md). Fournir aux lecteurs indépendants le même dossier factuel anonymisé, avec éléments contradictoires et limites. Garder les références identifiantes dans une table de correspondance à part. Aucun accès de recherche supplémentaire pendant la lecture aveugle. Ne pas rejouer le jury de 2b pour un changement de présentation.

## 2. Construire un prototype local parcourable

Confier le parcours à `architecte-ux` dans une note locale, puis la réalisation à `dev-frontend` par lots courts. Réutiliser les données existantes par extraction ciblée. Privilégier un prototype autonome avec commande locale reproductible, utilisable sur téléphone et ordinateur, sans écriture dans les données de production.

Offrir trois entrées qui se rejoignent et permettent de revenir au point de départ.

1. **Thèmes et visions.** Naviguer parmi les 18 thèmes et les 72 visions historiques. Rendre les choix, sacrifices et sources accessibles sans connaître les identifiants internes.
2. **Situations.** Reprendre les 36 entrées de 2a, avec accès aux 98 questions. Montrer qui décide, qui gagne, qui attend et ce qui pourrait éviter de revivre le dilemme. Conserver les statuts « Prévu explicitement », « Déduit de la philosophie » et « Choix ouvert ». Identifier les prolongements éditoriaux à part.
3. **Principes transversaux.** Suivre une même question entre plusieurs thèmes, par exemple la répartition d’une place rare en santé et en justice. Montrer ce qui change quand la ressource, l’autorité ou les personnes exposées changent. Laisser accessibles les réponses concurrentes.

Montrer comment les quatre scénarios P1–P4 combinent les choix et leurs compromis. Permettre de remonter à leurs hypothèses, coûts et preuves. L’exploration ne modifie aucun panier. Soigner particulièrement le parcours du 06 et au moins un parcours entre secteurs. Vérifier aussi un thème où les visions ne tranchent pas le même cas de manière opposée. Aucun classement partisan ni profil politique du lecteur.

## 3. Isoler l’expérience de lecture du thème 06

Prévoir un mode d’entretien distinct de la navigation libre. Le participant découvre ce mode avant toute exposition au reste du prototype si les deux essais sont réunis. Séparer écran du lecteur, consignes de l’animateur et corrigé. Ne jamais afficher les réponses attendues avant la fin des deux lectures.

- Reprendre les deux versions de [lecture.md](consolidation2b2/lecture.md) avec le même corps, le même espace et la même hiérarchie. Seul l’encadrement « cinquième carte » ou « droit transversal » varie. Tester automatiquement la parité, y compris les aides, les montants et leur ordre. Rien de présélectionné.
- Aérer les données de financement de manière identique. Garder la version exacte du test. Des montants arrondis peuvent faciliter l’exploration libre si les valeurs précises sont accessibles. Ne pas introduire une différence d’arrondi entre versions. Proposer la même aide au calcul sur demande et en noter l’usage.
- Respecter les trois situations du protocole, l’ordre alterné des présentations et les réponses spontanées avant relance. Distinguer titulaire du droit et accès effectif, seuil et minimum, âge d’ouverture et âge de départ, coût et incertitude, sacrifice et faculté de refus. Tester l’exclusivité seulement après les deux lectures. Le scénario de partage à 40 % est un exemple fictif. Il ne décrit ni une fréquence observée ni un seuil universel.
- Avant tout essai, écrire les relances neutres et les critères d’interprétation. Comparer d’abord les premières expositions, puis décrire séparément les effets de seconde lecture, les réponses assistées et la navigation. Consigner les contre-exemples. Une préférence déclarée ne démontre pas une meilleure compréhension. Si les deux versions entretiennent la même confusion, laisser l’arbitrage ouvert.

## 4. Tester avec des personnes quand elles sont disponibles

Préparer une séance courte, un guide d’animation et une grille de notes sans identifiants. Proposer au porteur un premier essai en conditions réelles dès que le prototype est utilisable. Ne contacter aucun tiers, publier aucun lien ni enregistrer de données personnelles sans autorisation. Ne demander ni situation financière ni préférence électorale. Aucune télémétrie.

Si des personnes volontaires sont disponibles, recueillir leur accord, conduire les séances possibles et distinguer observations, interprétations et modifications. Documenter les limites du recrutement. Si aucun lecteur n’est disponible, livrer le prototype prêt à tester et indiquer précisément « compréhension humaine non testée ». Dans ce cas, le prochain jalon est l’essai humain de V3-2c. Aucun résultat simulé, aucun passage automatique en 2d.

## 5. Contrôles et remise

Vérifier les parcours dans les deux sens, le clavier, le focus, le contraste, le zoom, le mobile et le bureau. Confier à `qa-visuelle` des passes de deux à quatre captures ciblées. Contrôler les renvois aux preuves, la couverture des données, la parité des présentations et la séparation du corrigé. Rejouer les contrôles antérieurs pertinents, les tests du prototype et les vérifications de non-régression. Distinguer les résultats techniques des observations humaines.

Livrer le prototype avec sa commande de lancement, le protocole et ses références, puis un bilan court séparant aptitudes techniques, observations humaines, incertitudes et décisions du porteur. Préserver les [quatre arbitrages réservés](consolidation2a/arbitrages.json), les scellés, les 45 fiches fermées, le catalogue, les schémas, le site et P1–P4. Aucun recalcul macro, ajout actif, déploiement ou ouverture de V3-2d.

Respecter la charte pour les écritures atomiques, `uv run --no-sync` et la livraison Git, mandat inclus. Si Git est protégé, livrer un unique bundle cumulatif vérifié depuis la base locale effective. Déclencher `journal-phase` au jalon pour CURRENT_PHASE_DEV.md et HISTORIQUE.md. Réserver `sync-docs-phase` à la fin de phase validée pour les documents concernés, dont ROADMAP.md. Arrêt pour arbitrage humain.
