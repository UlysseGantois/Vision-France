# V3-2c · Essais courts sur la version illustrée

> **Fin de série proposée le 31 décembre.** Le [bilan des retours](essais2c/bilan.md) et la [note de décision](BILAN_V3-2.md) remplacent la consigne de chercher une prochaine personne. La quatrième version intègre le dernier retour. Conserver ce protocole pour une éventuelle reprise demandée par le porteur.

Avant de remettre une version, appliquer les [règles issues des retours](essais2c/regles-lecture.md), notamment la comparaison des coûts à paramètres constants et la vérification des limites d’une extrapolation nationale. Regrouper les propositions de correction et isoler les décisions de fond.

> **Consigne du porteur du 31 décembre 2026 · Essais itératifs.** Pour les séances suivantes, suivre le [relevé en cours](essais2c/bilan.md) et lancer `uv run --no-sync python -B synthese/v3/essais2c/serveur_essais.py` à la place du serveur historique. Garder l’adresse `/projet` et la fiche d’animation. Après chaque retour, consigner les observations par version, intégrer les améliorations de lecture justifiées et vérifier la nouvelle fiche avant de la montrer. Garder les versions antérieures identifiables et les vingt fichiers du témoin intacts. Rejouer aussi `uv run --no-sync python -B synthese/v3/essais2c/verifier.py`. Ne pas regrouper les réponses à des textes différents comme si les personnes avaient lu la même page. Cette consigne remplace les passages ci-dessous qui imposaient une version unique. Les arbitrages de fond restent au porteur.

Sur demande du porteur, conduire la suite de V3-2c uniquement. L’objectif est de repérer ce qu’une personne découvrant le projet comprend, ce qu’elle confond et ce qu’elle sait retrouver sans aide. Les [décisions du 30 décembre](ARBITRAGES_V3-2d.md) retiennent A pour V3-2. Les essais ne rouvrent pas les quatre orientations validées pour V3. Le réexamen de B et C est prévu avant V3-4.

## Préparation

Lire la [charte](../../AGENTS.md), son [complément scientifique](../AGENTS.md), le [bilan](prototype2c/bilan.md), les [observations du premier essai](prototype2c/essai.md) et les [critères de compréhension](prototype2c/protocole.md). Le premier essai compte une personne déjà familière du texte, deux lectures et aucune tâche de navigation réalisée. Le conserver séparément.

Cette série utilise uniquement la version illustrée en navigation libre. Elle évalue une page et un trajet. Elle ne compare ni les deux intitulés historiques ni deux architectures de navigation. Conserver intacts le protocole initial, les écrans d’entretien, le premier compte rendu et les scellés. Ne pas relancer une étude bibliographique, un jury ou un développement avant les séances.

Vérifier la base locale et les droits Git une fois. Utiliser la fiche illustrée révisée le 30 décembre, témoin `112943b` du [plan soumis](plan-extension-v3.json). Conserver le travail local et la filiation vérifiée, même si les fichiers ont été repris sous un autre commit. Depuis la racine, suivre les [commandes du prototype](prototype2c/README.md).

```powershell
uv run --no-sync python -B synthese/v3/prototype2c/verifier.py
uv run --no-sync python -B synthese/v3/prototype2c/serveur.py --libre
```

Vérifier l’accès à [la page illustrée](http://127.0.0.1:8726/projet) et à [l’accueil](http://127.0.0.1:8726/). Adapter le port si nécessaire. Laisser le serveur sur la boucle locale. Il suffit que le participant ait accès à l’écran et puisse naviguer. Ne contacter personne, ne publier aucun lien et ne collecter ni identité, ni situation financière, ni préférence politique.

**Avant de commencer**, demander au porteur si un volontaire découvrant la page est disponible ou s’il a déjà recueilli des notes anonymisées. À défaut, rendre le lien local et la fiche ci-dessous disponibles pour une séance ultérieure. Ne pas simuler de lecteur. Si le porteur anime lui-même les séances, accepter ses notes sans exiger d’enregistrement.

## Séance de 10 à 15 minutes · Guide réservé à l’animateur

Viser deux ou trois premières découvertes sur la même version, à titre exploratoire. Un lecteur à la fois. Ne montrer ni le guide, ni les réponses attendues, ni les observations des autres participants. Obtenir l’accord pour des notes anonymes. La personne peut arrêter ou passer une question. Ne pas lui demander de lire deux fois le projet.

**1. Lecture libre, environ trois minutes.** Ouvrir directement `/projet`. Dire « Nous testons la page. Vous pouvez la parcourir comme vous voulez, ouvrir les détails et revenir en arrière. Ensuite, racontez-moi ce que vous avez compris du projet, comme si vous l’expliquiez à un proche. » Laisser finir sans corriger. Noter les éléments spontanés avant de relancer. Le temps est indicatif.

**2. Une situation qui change, environ quatre minutes.** Poser seulement les questions encore utiles, une à la fois. Garder la page accessible. Aucun calcul mental imposé.

- « Que recevrait Camille et comment le montant est-il déterminé ? Que représentent les 1 200 € ? »
- « Les mêmes personnes gardent les mêmes revenus. Demain, elles décident de tout partager. Qu’est-ce qui changerait pour Camille ? Qu’est-ce qui resterait pareil ? »
- « D’où viendrait l’argent du projet ? Que sait-on de la possibilité de le financer ? »
- « Si l’argent ne suffit pas pour tout faire, qui devrait attendre et pour quoi ? »
- « Que pourrait-on accepter ou refuser séparément ? »

Demander si nécessaire « Qu’est-ce qui vous fait dire cela ? ». Ne pas souffler la réponse. Distinguer une difficulté de vocabulaire, de repérage, de calcul et d’interprétation. Noter toute aide apportée et la réponse qui suit séparément.

**3. Navigation, environ quatre minutes.** Depuis la page du projet, demander « Retrouvez ce qui permet de vérifier un chiffre de financement, puis revenez au passage que vous lisiez. » Observer si la personne trouve un justificatif pertinent et revient au bon endroit. Noter le premier obstacle et les éventuelles aides. Si le temps le permet, repartir de l’accueil et demander « Retrouvez une situation où deux personnes attendent une seule place disponible. Le texte permet-il de savoir qui passe en premier ? » Accepter plusieurs trajets justifiés. Ne pas confondre une tâche passée avec un échec.

**4. Fin.** Demander « Qu’est-ce qui vous a le plus gêné ou manqué ? » Apporter les précisions souhaitées après les observations. Ne pas traiter une appréciation positive des figures comme une preuve de compréhension.

## Fiche à remplir par séance

Conserver hors de l’écran du lecteur les repères suivants. Dans l’exemple, les 225 € s’ajoutent aux 900 € de Camille. Les 1 200 € sont un seuil. À ressources comptées inchangées, le partage privé intervient après le calcul du droit et de l’impôt. Il modifie l’argent accessible. Les pistes fiscales restent incertaines. Des droits supplémentaires pour les aidants ou une baisse de cotisations pourraient être différés. L’âge de départ et les horaires restent des décisions distinctes.

Copier cette grille en notes anonymes. Une ligne non abordée reste « non présentée ». Une absence de réponse ne vaut pas contradiction. Utiliser les catégories du [protocole](prototype2c/protocole.md).

| Point observé | Spontané ou sans aide | Après relance ou aide | Obstacle ou contre-exemple |
|---|---|---|---|
| Bénéficiaire, calcul et seuil | | | |
| Partage privé et argent accessible | | | |
| Payeur et incertitude du financement | | | |
| Priorité et renoncement | | | |
| Liberté de combinaison | | | |
| Justificatif et retour au passage | | | |
| Autre situation, si proposée | | | |

## Bilan et décision

Après les séances disponibles, restituer en une page les observations, les cas contraires, les points non testés et les corrections prioritaires. Distinguer ce que le porteur rapporte de ce que l’animateur a pu observer. Ne pas additionner les réponses d’une même personne comme autant de lecteurs. Un petit échantillon de convenance repère des difficultés sans établir un taux de réussite dans la population.

- Si plusieurs personnes confondent encore calcul et partage, perdent le financement ou le renoncement, ou restent bloquées au même endroit, isoler le passage en cause. Proposer une correction ciblée et un moyen de la vérifier. Toute version modifiée reste distincte des observations antérieures.
- Si les explications et la navigation sont convaincantes, recommander au porteur la clôture exploratoire de V3-2c en précisant les limites. S’il manque des observations décisives, les nommer sans imposer une nouvelle campagne.
- Une préférence pour la cinquième carte ou le droit transversal reste une décision de représentation. Une comparaison ergonomique ultérieure exigerait deux parcours réellement différents à contenu politique constant. Cette série ne justifie ni exclusivité ni activation.

Consigner uniquement les résultats réels dans `synthese/v3/essais2c/bilan.md`, à part de l’[essai initial](prototype2c/essai.md). Préserver les vingt fichiers du témoin. En l’absence de volontaire ou de notes, rester disponible pour la séance sans produire un nouveau bilan vide. Au jalon, appliquer les règles de journal et de livraison Git de la charte. Déclencher `journal-phase` une fois pour la série et réserver `sync-docs-phase` à la clôture validée. Conserver le catalogue, les 45 fiches fermées et P1–P4. Aucune activation, publication, simulation nouvelle ni ouverture de V3-3.
