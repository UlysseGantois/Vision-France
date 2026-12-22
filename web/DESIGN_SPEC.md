# Vision France · Spécification de lecture

## Parcours

La première page donne une vue d’ensemble du corpus 2027–2037. Le lecteur choisit un thème, compare ses options, vérifie les sources et confronte le dossier aux objections. Il peut ensuite assembler son programme, le confronter aux scénarios publiés et explorer les dépendances entre mesures. Le score évalue le **dossier**. Aucune variante politique ne reçoit ce badge.

Le titre « Vision France » ramène au cockpit. Le bandeau commun dessert successivement **Cockpit & Qualité**, **Lecteur**, **Programme à la carte**, **Comparaison** et **Interdépendances**. La destination active est soulignée en bleu et signalée par `aria-current`. Le lecteur rouvre le dernier thème consulté ou le premier thème disponible. Le bouton de lecture claire ou sombre indique le mode vers lequel il bascule. Premier affichage clair, préférence conservée.

Un lien vers un thème conserve son identifiant officiel. Les quatre pôles de navigation sont **Économie & Travail**, **Écologie & Territoires**, **Régalien & Institutions** et **Social & Savoir**. Même classement dans les cinq vues. Chaque thème apparaît une fois dans l’index. Revenir d’un dossier restitue les filtres et la position dans l’index. Changer de vue conserve les choix du programme.

## Direction visuelle

| Repère | Clair | Sombre |
|---|---|---|
| Papier | `#FAF9F5` | `#111A29` |
| Surface de lecture | `#FFFFFF` | `#192536` |
| Encre | `#14233C` | `#F3F4F6` |
| Texte secondaire | `#506078` | `#B7C4D7` |
| Action et sélection | `#174BBE` | `#96BBFF` |
| Filet de séparation | `#D4DAE2` | `#394860` |

Une revue de service public contemporaine. Manchette en sérif, millésime discret, folios à deux chiffres pour les thèmes, filets fins et espacements réguliers. Réserver les aplats de couleur aux actions ou aux sélections. Distinguer les niveaux par la taille, le blanc et les alignements. Éviter les ombres épaisses, les dégradés et les cadres imbriqués.

- À 1 440 px, centrer sur 1 280 px maximum avec des gouttières de 24 à 32 px. Rythme vertical de 8 px. Titre principal de 44 à 52 px, intertitres de 24 à 30 px. Titres et prose en sérif de lecture, avec Georgia en repli.
- Prose de 18 à 20 px, interligne de 1,65 à 1,8 et mesure cible de 68 à 72 ch. Interface sans sérif système, corps de 15 à 16 px, métadonnées de 13 à 14 px. Chiffres tabulaires alignés à droite, conventions françaises et unités explicites.
- À 390 px, marges de 16 px, titre de 32 à 36 px, texte de 17 à 18 px. Une colonne et menu nommé, vue active identifiable menu fermé. Les libellés longs reviennent à la ligne. Les tableaux larges défilent dans une zone délimitée, nommée et accessible au clavier.

## Les cinq vues

### 1 · Cockpit & Qualité

Placer sous le titre une bande de chiffres avec moyenne des scores disponibles, taux de liens vérifiés et nombre total de variantes. Préciser le périmètre et les dénominateurs dans le détail du calcul. Les agrégats du corpus restent stables quand le filtre « À retravailler » limite la liste aux dossiers à renforcer ou à refaire. Afficher le nombre de résultats et une action pour effacer le filtre.

Présenter les 18 thèmes par pôle en deux colonnes sur écran large. Chaque ligne mène au lecteur et associe numéro, titre complet, score et badge. Associer respectivement le vert, l’ocre et le rouge aux trois badges `SOLID` « Solide », `A_RENFORCER` « À renforcer », `A_REFAIRE` « À refaire ». Un audit absent donne « Non évalué » et reste distinct de ces trois états. Si aucun résultat ne correspond, proposer « Voir tous les thèmes ».

### 2 · Lecteur

Un sélecteur groupé par pôle précède le titre, le score ouvrant l’audit et quelques chiffres clés accompagnés de l’année et de la source. Une commande révèle les autres indicateurs. Garder les faits établis, incertitudes et choix de valeurs identifiables dans la lecture.

- **Variantes** ouvre une matrice avec les mêmes critères pour chaque option. Une sélection explicite donne accès aux mécanismes, gagnants, perdants, risques et chiffrages détaillés. Lire une variante laisse le programme inchangé. Une action séparée permet de la retenir.
- **Dossier** restitue la hiérarchie du Markdown et ses tableaux. Un sommaire fixe à droite suit la section en lecture. « Avocat du diable » et « Audit » ouvrent une seconde colonne à côté du passage lu. Le sommaire se replie alors. Le volet se ferme en conservant la position. Sur petit écran, sommaire et critique s’ouvrent à la demande en panneaux pleine largeur.
- **Idées reçues** associe chaque affirmation à sa discussion et à ses réserves. **Sources** indique titre, organisme, année, lien et dernier statut HTTP connu. Différencier réponse du serveur, accès bloqué et absence de contrôle. Un lien accessible ne garantit pas la validité du raisonnement.

### 3 · Programme à la carte

Choisir une variante par thème, par pôle. Les quatre préréglages indiquent leur provenance et leur disponibilité. Charger un préréglage remplace la sélection de manière explicite. Une modification ultérieure signale un programme personnalisé.

Le bandeau reste visible pendant les choix. Afficher couverture sur 18, solde central, bornes croisées, recettes, dépenses, ventilation entre fonctionnement, investissements et transferts, puis alertes ouvrant le tiroir des conflits. À 390 px, conserver le solde, la couverture et l’accès aux alertes, puis déplier le détail. Chaque conflit nomme les thèmes, explique le mécanisme et renvoie aux choix concernés.

Exprimer les montants en Md€ constants 2026 par an à cinq ans. Solde central = recettes centrales − dépenses centrales. Bornes = recettes minimales − dépenses maximales et recettes maximales − dépenses minimales, hors corrélations. Qualifier les résultats partiels. Distinguer besoin de financement et déficit au sens du SEC 2010.

### 4 · Comparaison

Aligner les quatre méta-programmes par critère. Lire d’abord la vision et le budget, puis le profil macroéconomique, le calendrier, la dette et le talon d’Achille. Ouvrir la note de cohérence budgétaire depuis les chiffres. Sur mobile, choisir les scénarios à comparer ou parcourir les profils successivement. Un lien vers le programme permet d’essayer un scénario disponible.

### 5 · Interdépendances

Filtres combinables par pôle, thème et nature de relation, légende et remise à zéro. Les arêtes indiquent leur sens. Une sélection au clic ou au clavier ouvre l’origine, la cible, la nature et l’explication, avec liens vers les deux dossiers. Une liste équivalente donne accès aux mêmes relations et sert de parcours principal sur petit écran. Distinguer « Aucun lien pour ces filtres » et « Analyse indisponible ».

## États transversaux et recette

Signaler les synthèses **provisoires** près des contenus concernés. Si une synthèse manque, nommer la pièce attendue, garder les autres vues disponibles et expliquer les commandes désactivées. Toute donnée absente s’affiche comme indisponible. Aucun zéro, conflit, scénario ou lien de dépendance fictif. En cas d’erreur de chargement, garder la navigation et proposer de réessayer.

- Tester en clair et sombre à **1 440 × 900** et **390 × 844**. La première vue montre le titre, les indicateurs, le filtre et au moins un thème sans défilement. Aucun débordement horizontal de la page, même avec les titres et URL les plus longs.
- Vérifier le texte courant à 4,5:1 minimum et les grands caractères, contours interactifs et indicateurs de focus à 3:1. Laisser un anneau de focus de 2 px au moins. Viser des cibles tactiles de 44 × 44 px.
- Parcourir sans souris depuis le lien d’évitement. Tabulation dans l’ordre de lecture, flèches entre onglets, Entrée ou Espace pour activer les commandes. Échap ferme les panneaux et replace le focus sur le déclencheur. Contenir la tabulation dans les seuls dialogues modaux.
- Vérifier à 200 % de zoom que les éléments fixes ne masquent ni cible d’ancre, ni focus, ni fin de texte. Annoncer discrètement les changements de total et de résultats aux lecteurs d’écran. Respecter la préférence de réduction des animations.
