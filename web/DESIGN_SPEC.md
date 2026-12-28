# Visions France V2 · Spécification de lecture et de navigation

> **Cible du pilote V3-1a, hors application publiée.** Le [plan du porteur](../synthese/v3/PLAN_V3-1.md) et les [conditions de migration](../synthese/v3/IMPACTS_V3-1.md) régissent le démonstrateur. Les parcours V2 ci-dessous documentent l’existant. Les règles de score partisan et de choix unique de la V2 ne s’imposent pas à la comparaison exploratoire.

## Démonstrateur V3-1a · Comprendre avant de choisir

- Ouvrir sur une situation précise. Montrer la décision en jeu, son bénéficiaire et ce qui arrive en cas de refus. Donner le même accès à chaque réponse et à sa meilleure objection. Garder l’inventaire complet et les cas non examinés accessibles depuis la situation. Aucun choix précoché ni mise en avant de la recommandation interne.
- Distinguer « Comparer ces options » et « Ajouter à mon programme ». Le prototype autorise l’exploration de plusieurs réponses par thème, sans écrire dans le panier. Montrer la relation avec un libellé et une condition concrète. Un conflit de ressources peut disparaître si les ressources changent. Une incompatibilité de droits peut subsister. La compatibilité non vérifiée reste visible.
- Utiliser des cases de même taille, des textes courts et des symboles également lisibles sans couleur. Un pourcentage descriptif précise exactement ce qui est compté, avec effectif, dénominateur, période et inconnues. Aucun calcul de proximité implicite, podium ou note d’intensité. Distinguer rapprochement documenté, analogie hypothétique et divergence. Chaque énoncé mène à la source ou à la limite du raisonnement.
- Les lettres changent de sens selon le thème. Une famille transversale peut relier plusieurs options sans dicter de scénario P1–P4. Décrire le compromis du scénario s’il contredit l’intuition donnée par son titre.
- Vérifier au clavier et sur mobile que le lecteur retrouve une autre décision, sa conséquence et la source, puis l’inventaire. Tester si le lecteur distingue une hypothèse d’un droit applicable et sait qu’aucun montant ne résulte d’une comparaison. Distinguer recette technique et test de compréhension auprès de personnes.

## Référence V2

**Phase 0 · Proposition soumise à validation avant implémentation.** La phase 1 organise les parcours et les indicateurs du corpus analytique. La phase 2 valide les sources et les rattachements politiques. Les fonctions marquées **phase 3** deviennent visibles après cette validation. En phase 1, omettre leurs commandes et leurs libellés, y compris à l’accueil. Aucun écran d’attente pour une fonction future.

La première lecture doit permettre de répondre à trois questions. Que change cette option dans la vie des gens ? Qui en bénéficie et qui en supporte le coût ou le risque ? Qu’est-ce qui pourrait la faire échouer ? Un coût élevé ne retire jamais une option de la comparaison. Les preuves, les objections et les hypothèses restent accessibles depuis le passage concerné.

Références de conception · [Feuille de route, §§ 2 à 5 et 7 à 8](../ROADMAP.md) · [Publication et navigation V1, §§ 5 et 6](../TECHNICAL.md) · [Types actuels](src/types.ts) · [Taxonomie](../themes/taxonomy.json).

## 1. S’orienter entre les cinq vues

Quatre destinations principales dans cet ordre, puis un lien secondaire **Méthode & Audit** dans l’en-tête et le pied de page. La marque « Visions France » mène à l’accueil. La destination active est soulignée et porte `aria-current="page"` jusque dans ses sous-vues. Aucun onglet technique supplémentaire dans la navigation générale.

| Destination et adresse canonique | Première action | Passerelle et retour |
|---|---|---|
| **Accueil** · `#accueil` | Choisir l’une des trois intentions | Chaque porte ouvre la destination au niveau Essentiel. Retour à la porte utilisée. |
| **Thèmes** · `#themes` puis `#theme/<theme_id>` | Chercher un sujet ou parcourir les quatre pôles, puis lire quatre options | « Retenir cette option » modifie le programme sur place. « Voir mon programme » ouvre le choix concerné. « Tous les thèmes » retrouve l’index filtré. |
| **Comparer** · `#comparaison` | Confronter les visions P1 à P4 sur les mêmes critères | « Comprendre ce choix » ouvre le thème. « Essayer ce scénario » passe par l’aperçu de remplacement. « Stress-test macro 2027–2032 » ouvre le détail expert. |
| **Mon programme** · `#programme` | Commencer librement, charger une base ou reprendre ses choix | Depuis une alerte, rejoindre chacun des choix ou son dossier. « Revenir à mon programme » retrouve la ligne et l’alerte ouvertes. |
| **Méthode & Audit** · `#methode` | Comprendre l’édition, puis examiner un dossier ou les relations | « Lire le dossier » retrouve le thème. Chaque lien contextuel vers la méthode offre un retour au passage d’origine. |

- Une adresse vide ouvre `#accueil`. Conserver les liens V1, notamment `#theme/05-logement-urbanisme`. `#theme` seul retrouve le dernier thème visité ou l’index. Rediriger `#cockpit` vers `#methode/audit` et `#carte` vers `#methode/interdependances` sans ajouter d’étape à l’historique. Une adresse inconnue offre « Accueil » et « Tous les thèmes ». Un identifiant invalide ne doit jamais ouvrir silencieusement un autre dossier.
- Les sous-vues adressables, dont `#comparaison/stress-test`, ouvrent directement le niveau demandé. Précédent et Suivant restaurent filtres, position, section et déclencheur du départ. Pour une arrivée directe, offrir le retour à la vue parente. Changer de vue conserve sélection, unité, derniers filtres et thème en mémoire. Seul le mode visuel persiste au rechargement (`vf-mode`, clair initialement). Prévenir dans Mon programme que recharger efface les choix. Aucun choix personnel dans l’URL.
- Un index commun présente chaque thème une fois. Employer les identifiants de [la taxonomie](../themes/taxonomy.json) et les quatre pôles d’affichage de [la compilation V1](scripts/build_data.py) dans toutes les vues, boussole comprise. **Économie & Travail** (02, 06, 12, 14), **Écologie & Territoires** (01, 04, 05, 13, 15), **Régalien & Institutions** (03, 09, 10, 16, 17, 18), **Social & Savoir** (07, 08, 11). Ce classement de navigation laisse inchangés les pôles de la taxonomie.

### Accueil en trois blocs

L’en-tête et le pied de page encadrent exactement ces trois blocs. Aucun tableau, note, compteur de contrôle, jauge ni graphique. La promesse se lit en trois lignes éditoriales avec retour naturel si la largeur ou le zoom l’exige.

**1 · Promesse**

> Explorez les choix pour la France de 2027 à 2037.<br>
> Découvrez qui y gagne, qui paie et ce qui peut échouer.<br>
> Combinez des mesures et voyez lesquelles se contredisent.

**2 · Trois portes de même importance**, sur une rangée au bureau et empilées sur mobile. Un titre actionnable et une phrase par porte.

| Porte | Aide et destination |
|---|---|
| **Comprendre un sujet** | « Logement, santé, énergie, retraites… » Vers `#themes`, avec accès par pôle ou préoccupation courante. Un raccourci de sujet ouvre directement sa fiche N1. |
| **Comparer les visions** | « Découvrez ce que chaque scénario privilégie et ce qu’il sacrifie. » Vers `#comparaison`, onglet Choix de société. En phase 3, « Comparer les visions et les partis ». |
| **Composer ou mixer mon programme** | « Partez de zéro ou adaptez un scénario. » Vers `#programme`, avec reprise si une sélection existe. En phase 3, ajouter « ou un programme de parti » avant le point final. |

**3 · Contrat de confiance** · « 18 thèmes · 72 options contrastées · Sources publiques vérifiables » et lien discret « Comment travaillons-nous sans parti pris ? » vers Méthode & Audit. Les deux comptes viennent du catalogue de l’édition. Si l’un est indisponible, signaler la couverture manquante sans inventer de total.

## 2. Matrice des trois profondeurs

**N1 · Essentiel** s’ouvre par défaut pour une lecture de 1 à 3 minutes. Trois repères chiffrés au maximum dans le premier écran, hors dates, identifiants et navigation. **N2 · Approfondir** se déplie à la demande pour 10 à 20 minutes de lecture. **N3 · Expert & Audit** ouvre les contrôles et les hypothèses à la demande. Les contenus N2 et N3 de l’accueil sont des destinations, jamais des blocs supplémentaires. Les détails d’expert s’ouvrent aussi directement depuis N1.

| Vue | N1 · Essentiel | N2 · Approfondir | N3 · Expert & Audit |
|---|---|---|---|
| Accueil | Promesse, trois portes, confiance | Depuis une porte, accès aux preuves ou à la critique dans la vue choisie | Depuis le contrat, accès aux contrôles de l’édition |
| Thèmes | Constat, trois chiffres datés et sourcés, quatre visions, bénéficiaires, personnes exposées, ordre de grandeur, alerte majeure et talon d’Achille | Mécanismes, profils, risques, expériences étrangères et transposabilité, idées reçues, dossier, Avocat du diable, sources, relations locales et écarts avec les partis en phase 3 | Hypothèses et calcul du montant, méthode des bornes, notes motivées du dossier et contrôles via Méthode & Audit |
| Comparer | Choix de société, concessions, profils simplifiés, financement, solde ajusté et fragilité de chaque scénario. Panorama en phase 3 sur demande | Choix par thème, calendrier des mesures, sept catégories du profil, textes des scénarios, critique, éléments de preuve et divergences documentées | Stress-test macro 2027–2032, ressources, passage aux comptes nationaux, corrections, conditions et registre |
| Mon programme | Couverture, choix par thème, solde ajusté, conflits bloquants expliqués. Mixage en phase 3 | Mécanismes en cause, tensions et synergies, fourchette, provenance et boussole en phase 3 | Détail du calcul et des corrections applicables, prérequis, liens vers la méthode et les simulations des seuls scénarios publiés |
| Méthode & Audit | Origine des données, date, portée, limites, distinction entre faits, incertitudes et valeurs | Méthode de constitution des dossiers, critères de lecture, sens des estimations et des sources | Ancien cockpit, notes et verdicts, contrôles HTTP, graphe complet et liste équivalente, règles de calcul et pièces d’audit |

Titres des commandes explicites, par exemple « Voir les mécanismes », « Ouvrir la critique de l’Avocat du diable », « Voir l’impact sur la dette et les impôts requis ». Afficher le niveau en complément. Le lecteur peut fermer un détail sans perdre sa place. Une objection déterminante est résumée dès N1, même si sa démonstration relève de N2.

## 3. Inventaire des indicateurs

Les huit décisions du § 4.1 de la feuille de route s’appliquent aux composants de synthèse. Les textes sources intégraux restent consultables. Pour les indicateurs propres à l’édition, calculer les effectifs à partir des pièces compilées, y compris les corrections, conditions, relations et URL. Un changement d’édition doit mettre à jour à la fois le total et son périmètre.

| Indicateur et décision | N1 · Essentiel | N2 · Approfondir | N3 · Expert & Audit |
|---|---|---|---|
| 1. Dette/PIB et déficit/PIB 2032 · **fusionner les trois occurrences** | Une phrase repère dans Comparer, sans valeur répétée. « Les simulations vont jusqu’en 2032 et dépendent du financement retenu. » | Lien vers les simulations depuis le calendrier, sans colonne de ratios | Un seul emplacement, Comparer → Stress-test macro. Valeurs 2032 dans les séries 2027–2032, avec tableau accessible associé |
| 2. Budget sectoriel brut et ajusté · **garder le solde ajusté, reléguer la décomposition** | Un solde ajusté central par programme ou sélection | Même solde avec fourchette ajustée et explication. Aucun second bloc du budget | Brut → corrections applicables → ajusté, motifs et montants. Sept corrections de référence dans la feuille de route. Détail recettes, dépenses, fonctionnement, investissement productif, transferts et min/central/max |
| 3. Verdict `SOLID` et filtre « À retravailler » · **reléguer** | Absents | Absents | Méthode & Audit uniquement. Notes /5 du dossier et par axe, justification, défauts, verdict, filtre et effectif |
| 4. Taux de liens HTTP vérifiés · **regrouper** | Lien de preuve sans indicateur technique | Uniquement dans Sources du thème, avec statuts individuels | Méthode & Audit uniquement pour les agrégats, dénominateurs et statuts de l’édition |
| 5. Confiance par variante · **fusionner la ligne répétée** | Une mention commune par comparaison, badge textuel sur les seules exceptions | Préciser l’incertitude de l’option ouverte | Niveau source, hypothèse, calcul et horizon. Signaler toute confiance manquante |
| 6. Statique, net dynamique, marge directe, retour sur prélèvements obligatoires · **traduire et reléguer** | « Coût net des mesures ? », « Qui finance ? », « Incertitude ? » | Réponses en langage courant et lien vers la preuve | Assiettes, passage du statique au net dynamique, marge directe, retour PO, barèmes CSG/TVA/pensions, plafonds P2 et passage SEC 2010 |
| 7. Profil macro qualitatif · **fusionner sept catégories en trois polarités** | Favorable / Mitigé-Incertain / Défavorable, sur chacun des cinq critères | Répartition détaillée en sept catégories, effectifs et limites | Accès aux hypothèses des variantes et aux sources |
| 8. Graphe des interdépendances · **garder le contexte et reléguer le réseau** | Alerte majeure liée au thème ou aux choix actifs | Conflits, tensions, synergies et explications locales reliées aux deux options | Méthode & Audit → Interdépendances, réseau complet, prérequis, origines et liste filtrable |

**Règles de lecture du profil.** Croissance du PIB, emploi, inflation, émissions de gaz à effet de serre et inégalités gardent chacun leur ligne. N2 reprend très négatif, négatif, neutre, positif, très positif, incertain et indisponible. Afficher des comptages non pondérés, avec le nombre de variantes renseignées. En N1, regrouper les intensités d’un même sens, réunir neutre et incertain au centre, conserver les absences hors du dénominateur avec couverture visible. La polarité dépend du sens documenté de l’effet sur le critère. Une hausse des émissions ne peut être présentée comme favorable par simple lecture du signe positif. Expliciter la convention de chaque critère dans la méthode et faire vérifier son sens avant publication. Si l’interprétation manque, laisser l’effet non classé et montrer le détail. Aucun score composite, gagnant automatique ou classement de scénarios.

## 4. Comprendre les montants et les mots

### Deux questions budgétaires distinctes

**Solde des mesures choisies** · Sous la vision, afficher l’effet annuel supplémentaire à cinq ans en euros constants 2026. Pour une option isolée, employer « Effet de cette option » et son solde propre. Pour plusieurs choix, employer le solde ajusté. Recettes centrales moins dépenses centrales donnent le solde central. Accompagner un signe négatif de « besoin de financement » et un signe positif d’« amélioration du solde ». Préciser le périmètre partiel dès qu’un choix manque ou échappe au calcul.

**Déficit national** · Réserver aux comptes complets un autre onglet et un autre titre, avec année et unité propres. Ne jamais placer ces deux indicateurs dans un même bloc visuel, y compris en vue étroite. Le passage entre les deux renvoie aux hypothèses publiées. Aucune trajectoire déduite d’une sélection libre, d’un mélange ou d’un montant converti en % du PIB.

**Séparation définitive entre poids doctrinaux (`poids_pct`) et flux budgétaires (`transfert_budgetaire`, R1)** · Un poids doctrinal mesure uniquement la part des propositions d’une fiche rattachée à une variante. Il ne constitue **jamais** un coefficient multiplicateur de dépenses ou de recettes publiques. Toute interpolation financière linéaire par `poids_pct` est interdite par défaut. L’attribution d’un budget du modèle à une position partisane (y compris pour un rattachement à 100 % dans `wholeSelection()`, lors de la restauration ou à l’export) exige une qualification explicite `transfert_budgetaire.statut = "integral_transferable"` (périmètre, financements et calibrage démontrés) ou, en cas de `partiel_identifie`, une table externe réconciliée par mécanisme ; à défaut, le montant est `null` (« Budget indisponible »), jamais `0`.

### Sélecteur d’unité et traçabilité

Près du premier montant compatible, proposer un contrôle natif nommé « Unité des montants annuels ». Valeur initiale **Md€/an**. Le changement est immédiat, commun aux vues, sans rechargement, déplacement du focus ni modification des choix. Actualiser montants, bornes, libellés, tableaux et textes accessibles ensemble. « Comment est calculé cet équivalent ? » montre le montant de départ, la formule, la source, son année et ses limites.

Soit **x** le montant sectoriel annuel signé en milliards d’euros constants 2026. Les trois références fixes de cette édition ont été vérifiées le 24 décembre 2026. Les compiler avec unité, périmètre, millésime et URL pour un calcul reproductible hors ligne.

| Libellé | Valeur affichée avant arrondi | Référence et précaution à afficher |
|---|---|---|
| **Md€/an** | x | Unité native à cinq ans. Revenir à cette unité restitue la valeur de départ. |
| **€/ménage/an** | x × 1 000 000 000 / H | H = 31 274 741 ménages, [Insee, France entière, FAM T1, Ensemble, recensement 2023, géographie 2026](https://www.insee.fr/fr/statistiques/2011101?geo=FE-1). Répartition théorique à parts égales. La charge réelle dépend des mesures et des ménages. |
| **% du budget de l’État** | 100 × x / B | B = 458,859 Md€, [Direction du Budget, loi de finances initiale 2026, 27 février 2026](https://www.budget.gouv.fr/reperes/loi_de_finances/articles/chiffres-cles-budget-etat-2026). Comparaison aux charges nettes du budget général voté. Le périmètre des réformes peut être plus large. |
| **% du PIB** | 100 × x / Y | Y = 3 051 Md€, [Gouvernement, Rapport économique, social et financier annexé au PLF 2027, publié en 2026, tableaux prévisionnels détaillés 1, tableau 1, p. 189](https://www.budget.gouv.fr/documentation/file-download/34372#page=189). Prévision de PIB nominal 2026, susceptible de révision. |

- Repartir des valeurs natives à chaque conversion. Arrondir uniquement l’affichage, en français, à deux décimales pour les équivalents, avec signe et unité. Pour un effet non nul inférieur au seuil d’affichage, augmenter la précision ou indiquer « moins de 0,01 » avec le sens de l’effet. Garder la précision utile en Md€/an et la valeur complète en N3.
- Cas de recette synthétique · **−1 Md€/an** donne **−31,97 €/ménage/an**, **−0,22 % du budget de l’État** et **−0,03 % du PIB**. +1 conserve les valeurs absolues et inverse le signe. Tester zéro, valeurs absentes, bornes et retour à l’unité initiale.
- Refuser une référence absente, invalide ou non positive. Seule l’unité touchée est indisponible, avec motif et repli sur Md€/an. Les séries macro, stocks, taux, barèmes, chiffres du diagnostic et citations gardent leurs propres unités.

**Fourchette prudente ↔ optimiste** · Montrer deux extrémités chiffrées et le repère central, en texte et sur une ligne graduée. En N3, expliquer que la borne basse combine recettes minimales et dépenses maximales, la haute recettes maximales et dépenses minimales. Ces combinaisons ignorent les corrélations et ne donnent aucune probabilité. Si les bornes coïncident, afficher une valeur unique. Si elles manquent, garder le central disponible et signaler « Fourchette indisponible ». Reprendre la mention « [Estimation ordre de grandeur] » lorsque l’estimation le requiert, avec formule et hypothèses accessibles.

### Glossaire inline

Souligner en pointillés les termes techniques conservés. Une commande dans la phrase, nommée « Définition de … », ouvre au clic, au toucher, avec Entrée ou Espace une explication d’une ou deux phrases en français courant. État `aria-expanded`, contenu associé par `aria-controls`, lecture à la suite du terme. Échap ou une nouvelle activation ferme l’aide et rend le focus. Aucun survol obligatoire. Sur mobile, déplier dans le flux sans masquer le paragraphe.

| Terme | Texte court proposé |
|---|---|
| SEC 2010 | Ce cadre européen fixe les règles communes pour enregistrer les opérations dans les comptes nationaux. Le moment de l’enregistrement peut différer de celui du paiement. |
| OAT | L’État français emprunte notamment en émettant des obligations assimilables du Trésor. Quand les taux montent, renouveler ses emprunts peut coûter plus cher. |
| CSG | La contribution sociale généralisée est un prélèvement sur plusieurs catégories de revenus qui participe au financement de la protection sociale. |
| Condition suspensive | La mesure attend qu’une condition soit remplie. Le détail précise ce qui arrive si elle échoue. |
| Ordre de grandeur | Cette estimation indique l’échelle d’un montant. Sa précision dépend des hypothèses affichées. |
| Point de base | Cent points de base valent un point de pourcentage. Une hausse de 50 points de base ajoute donc un demi-point au taux. |

## 5. Parcours détaillés de phase 1

### Thèmes · comprendre, vérifier, contester

1. **Trouver.** Deux colonnes de pôles au bureau, une sur mobile. Afficher numéro et titre complet. Un champ « Quel sujet vous intéresse ? » filtre les titres et les synonymes éditoriaux explicites. « Se loger » mène à Logement et urbanisme. Afficher le nombre de résultats et « Effacer les filtres ». Un sélecteur groupé par pôle permet de changer de thème depuis la fiche.
2. **Comprendre.** Ouvrir sur le constat et les trois premiers repères documentés de `diagnostic.chiffres_cles` dans l’ordre publié, avec indicateur, valeur, année et source. Si le thème en fournit moins, conserver les seuls repères disponibles. « Voir les autres chiffres » les révèle en N2. Identifier textuellement « Fait établi », « Incertitude » et « Choix de société ».
3. **Confronter.** Quatre options à critères identiques, sans préférence initiale. En premier, la vision, ce qu’elle privilégie, les gagnants, ce que d’autres paient ou abandonnent et le risque assumé. Puis l’ordre de grandeur et l’éventuel obstacle majeur. Sur mobile, un sélecteur et quatre résumés successifs remplacent la matrice. Distinguer « Lire » de « Retenir cette option ». Signaler le choix existant avant de le remplacer et permettre d’annuler le changement.
4. **Identifier les effets par profil.** Partir de `arbitrages_et_perdants` et des passages étayés de la variante. Présenter « Qui gagne ? » et « Qui paie ou renonce à quoi ? » avec le mécanisme en cause. Citer, quand documentés, actifs, retraités, ménages modestes, propriétaires, locataires, entreprises, territoires ruraux ou urbains. Un même profil peut apparaître des deux côtés. Laisser « Non précisé » en l’absence de preuve. Ne jamais déduire un gain individuel de l’équivalent par ménage.
5. **Vérifier et contester.** Montrer les mécanismes, instruments et hypothèses, puis les expériences étrangères avec résultat, limites, effets secondaires et conditions de transposition. Relier les idées reçues à leur discussion et aux sources. La critique de l’Avocat du diable est accessible depuis le résumé et depuis le dossier. Ouvrir l’audit du dossier renvoie à Méthode & Audit avec retour au passage lu.
6. **Lire en profondeur.** Le dossier complet conserve sa structure, ses tableaux, ses liens et un sommaire de section à droite. Ouvrir la critique à côté du passage replie le sommaire. Si deux colonnes de lecture ne tiennent plus, utiliser un panneau pleine largeur. À la fermeture, retrouver le paragraphe et la commande. Sources affiche les métadonnées disponibles, le lien et son état de contrôle. Une référence sans URL reste lisible.

### Comparer · tester une vision

- **Choix de société** est l’onglet initial. Aligner P1 à P4 sur vision, choix structurants, gagnants, concessions, talon d’Achille, puis financement, incertitude et profil. Chaque colonne offre « Voir les choix par thème » et « Essayer ce scénario ». Sur écran étroit, permettre de choisir les scénarios à confronter et de lire leurs réponses successivement, critère par critère.
- **Approfondir** donne accès aux choix et ajustements des 18 thèmes, au calendrier des mesures, à la revue globale avec preuves et limites et aux textes publiés. Le détail financier ouvre la note de cohérence budgétaire. Préserver les liens vers l’ouvrage et le registre lorsqu’ils existent.
- **Stress-test macro 2027–2032** possède un sélecteur de scénario, une mesure Dette/PIB ou Déficit/PIB et une hypothèse de taux OAT centrale, +50 ou +100 points de base. Une seule représentation active des séries publiées avec axes, années, légende textuelle et tableau équivalent. Restituer les hypothèses, intérêts, recettes, dépenses, besoins, financement, assiettes, barèmes et contrôles P2 disponibles. Séparer le calcul sectoriel et son passage aux comptes nationaux dans des sections distinctes.
- **Conditions de mise en œuvre** permet de parcourir toutes les conditions suspensives, de retrouver les verrous de l’an 1, les conditions structurelles des ans 2 et 3 et les accompagnements. Pour chaque entrée, lire condition, priorité motivée, vérification avant exécution, conséquence d’un échec et lien vers la variante. Une simulation manquante n’interdit pas la lecture d’une vision.

### Mon programme · choisir et traiter un conflit

À vide, « Commencer librement » et « Partir d’un scénario d’analyse » sont disponibles. Prévisualiser la couverture et les choix remplacés avant tout chargement sur une sélection existante. « Remplacer mes choix » et « Annuler » laissent la décision explicite. Une modification marque la sélection « Personnalisée ». Permettre de retirer un choix ou de tout effacer avec confirmation.

Une seule option active par thème en phase 1. Le bandeau compact garde trois repères pendant la sélection, y compris à 390 px. **Thèmes choisis sur 18**, **solde ajusté** et **conflits bloquants** ouvrent respectivement les thèmes à compléter, la fourchette et les alertes. Qualifier le total de partiel tant que nécessaire. Les corrections, ventilations et sources sont accessibles depuis le calcul N3.

Après chaque changement, recalcul local et annonce discrète des résultats. Compter les conflits par groupe du moteur, afficher le détail de chaque relation et des prérequis manquants. Nommer les deux thèmes, expliquer le problème et proposer de revoir l’un ou l’autre choix. Le lecteur garde la décision. Le solde d’une combinaison conflictuelle porte l’avertissement « Conflit à résoudre ». Les tensions et synergies restent consultables séparément. N’annoncer « Aucun conflit détecté » que sur le périmètre effectivement évalué.

### Méthode & Audit · vérifier l’édition

- Ouvrir sur le périmètre, la date d’édition, les conventions de preuve, la distinction entre scénarios et programmes réels, la critique et les limites des calculs. Depuis chaque chiffre, rejoindre la bonne section plutôt que le début du guide.
- **Qualité des dossiers** reprend moyenne, distribution des verdicts, ressources uniques, contrôles et notes détaillées. Étiquettes « Solide », « À renforcer », « À refaire » et « Non évalué » distinctes. Le filtre « À retravailler » couvre les verdicts « À renforcer » et « À refaire », sans modifier les agrégats globaux. Donner les dénominateurs. Les notes évaluent les dossiers et la revue de synthèse selon leur périmètre, jamais une option, un parti ou un candidat.
- **Contrôle des sources** distingue liens recensés, contrôlés, accessibles, accès bloqué, erreur et absence de contrôle. Un refus 403 peut traduire un blocage automatisé. La disponibilité du lien ne démontre pas la qualité de la preuve. Montrer le périmètre de dédoublonnage et distinguer corpus, synthèse et total global.
- **Interdépendances** associe réseau et liste équivalente. Combiner les filtres pôle, thème et nature, afficher le résultat et « Réinitialiser ». Légende textuelle, sens des liens, source, cible, nature, explication, origine et accès aux deux dossiers au clic ou au clavier. La liste est prioritaire sur mobile. Cette carte des relations entre mesures se distingue de la carte de proximité entre programmes.

## 6. Phase 3 · Explorer les programmes réels

Les [acteurs](../politique/acteurs.json) et les [rattachements validés](../schemas/alignement_politique.schema.json) forment une couche séparée. Compter uniquement les acteurs retenus après le pilote, soit neuf ou dix selon la décision sur Debout la France. Donner à chacun le même espace, les mêmes questions et le même ordre de preuve. Ordre alphabétique du nom officiel par défaut. Aucune étiquette de bloc idéologique, recommandation de vote, note /5, couleur de verdict ou assimilation d’un parti entier à une variante.

### Révéler les étiquettes au bon moment

| Contexte | État initial | Action et résultat |
|---|---|---|
| Thèmes | Noms, repères et couleurs des partis masqués | « Voir les partis proches » pour une seule option ou **« Tout afficher »** pour l’ensemble des rattachements dans Thèmes. « Tout masquer » rétablit l’état initial. |
| Mon programme | Rattachements masqués, boussole fermée | Révéler une ligne ou l’ensemble sur demande. Ouvrir la boussole ou choisir une base partisane rend les noms visibles dans ce panneau. Fermer le panneau conserve les choix. |
| Comparer → Programmes des partis, Panorama et fiche d’un parti | Noms et repères directement visibles | Consulter la source, entrer dans le thème ou choisir cette position pour son programme. |

Les états de révélation sont indépendants par vue et réinitialisés au rechargement. Tant qu’un nom est masqué, aucun indice de couleur, logo, infobulle ni nom accessible ne le révèle. Les mentions « hybride », « hors spectre », « non documenté » et l’année de référence restent lisibles. Dans un contexte révélé, associer le nom officiel, `repere_texte` et la couleur `couleurs.clair` ou `couleurs.sombre` sur le fond correspondant. La couleur d’un acteur et la lettre d’une option remplissent deux fonctions distinctes.

### Lire une position et ses preuves

Chaque fiche concerne un couple acteur et thème. Les identifiants de variantes renvoient au manifeste validé du thème, sans déduction à partir de la lettre de la cellule. Ouvrir sur le degré de proximité, la répartition des poids, les convergences et divergences, puis montrer les deux à quatre mesures phares des positions documentées avec leurs sources primaires, leur date, le millésime et l’état du chiffrage. Distinguer « Non chiffré », « Chiffré par le parti » et « Évalué par un organisme indépendant ». Rendre les angles morts et les conditions manquantes aussi visibles que les points communs.

Donner priorité à 2027, puis identifier précisément les textes récents, propositions ou votes utilisés. Distinguer un vote d’un engagement de programme. Pour tout recours à 2022, afficher **« Source 2022 · non actualisé 2027 »** dès la première lecture de la position, dans le détail et lors du chargement. Dans la matrice compacte, un repère « 2022 » renvoie à cette mention complète visible dans la légende et l’intitulé accessible.

| Mode publié | Représentation | Effet sur le programme |
|---|---|---|
| `unique` | Une variante de poids entier compris entre 1 et 100 %, son nom, sa lettre (`A`–`F`) et le degré de proximité | Même à 100 %, l’option n’est chargée dans le calcul budgétaire (`wholeSelection()`, restauration, export) que si `transfert_budgetaire.statut === "integral_transferable"`. Dans tous les autres cas (`partiel_identifie` sans table externe réconciliée, `non_transferable`, `indetermine`), conserver la répartition des 4 masses et signaler le budget `null` (indisponible, jamais `0`). |
| `hybride_pondere` | Barre proportionnelle et poids exacts de deux à six variantes (`A`–`F`), y compris les parts minoritaires | Conserver la répartition complète des 4 masses. Aucune interpolation linéaire automatique par `poids_pct` : budget `null` tant qu’aucune table externe réconciliée par mécanisme ne prouve un transfert partiel identifié. |
| `hors_spectre` | « Hors spectre » avec détail de la proposition | Conserver la position et signaler l’absence d’équivalent chiffrable dans le corpus (`transfert_budgetaire.statut` non transférable ou indéterminé). |
| `non_documente` | « Non documenté », aucune mesure et `millesime_source` à `null` en l’absence de pièce | Laisser le thème à compléter, sans inférer une opposition, une position neutre ou un coût nul. |

Les poids désignent des parts de rattachement doctrinal, jamais une probabilité ni une fraction budgétaire. La conservation des masses suit strictement **4 masses explicites** (R3) : $\sum_k w_k + HS_{\text{établi}} + U_{\text{indéterminé}} + T_{\text{réorienté}} = 100$ (soit `ponderation_variantes` + `hors_spectre_etabli_pct` + `indetermine_pct` + `reoriente_inter_themes_pct` = 100, avec `hors_spectre_pct` conservé comme vue agrégée ou décomposée clairement dans l’interface ; une dégradation documentaire F2 augmente $U_{\text{indéterminé}}$ sans jamais gonfler $HS_{\text{établi}}$). Pour `non_documente`, les masses valent `null`. Préserver séparément le chiffrage publié par l’acteur et le statut `transfert_budgetaire` du modèle.

**Contrat de lecture des fiches.** Le fichier d’un acteur regroupe les fiches par thème dans un tableau. Appliquer le [schéma](../schemas/alignement_politique.schema.json) à chaque fiche, avec contrôle des formats. Le pilote porte sur trois thèmes. En édition complète, vérifier une seule occurrence de chacun des 18 identifiants officiels et le même `acteur_id` dans tout le fichier. Un fichier incomplet ou invalide déclenche l’état « Données indisponibles ». Seule une fiche explicitement `non_documente` autorise le libellé « Non documenté ».

Pour chaque position documentée, présenter deux à quatre mesures. Relier la date de chaque pièce à sa source et distinguer la date de consultation. Avant publication, contrôler aussi en Python les identifiants de variantes du thème, leur unicité, la somme des poids avec le reliquat (100 %) et le recalcul des fourchettes. Les [tests de contrat](../tests/test_contrats_phase0.py) illustrent ces contrôles sur des exemples fictifs. L’interface ne corrige jamais une pondération incohérente.

### Mixer sans perdre la provenance

1. Dans Mon programme, garder le départ libre et présenter deux groupes de bases, **Scénarios d’analyse (P1–P4)** et **Programmes des partis**. Avant remplacement, détailler thèmes couverts, hybrides, reliquats, trous documentaires et reprises de 2022. Charger uniquement après action explicite.
2. « Changer ce thème » permet de choisir une variante analytique ou la position d’un autre acteur. Laisser les autres thèmes intacts. Conserver par ligne source, millésime, choix, poids et limites. Permettre de revenir à l’état précédent. Une lecture ou un changement de filtre ne modifie aucun choix.
3. Recalculer immédiatement le solde net et les conflits sur les éléments évaluables. Distinguer thèmes choisis et thèmes chiffrés. Une partie exclue rend le montant **partiel**, avec accès à la liste des exclusions. Si rien n’est chiffrable, écrire « Solde indisponible ». Si les corrections applicables ne peuvent être établies, afficher « Solde ajusté indisponible » et expliquer pourquoi. Le brut reste en N3.
4. Un hybride ne se réduit jamais à sa variante dominante. Distinguer les conflits certains des incompatibilités potentielles entre composantes pondérées. Signaler toute couverture incomplète du moteur de relations ou de corrections. Réserver les affirmations de compatibilité aux cas calculés par une règle validée. Aucune variante supplémentaire ni modification de la synthèse de référence.

### Boussole · « À qui ressemble votre sélection ? »

Panneau facultatif dans Mon programme. Comparer la sélection à P1–P4 et à chacun des acteurs retenus, globalement et par pôle. Afficher le recouvrement descriptif avec le nombre de thèmes comparables sur le nombre de thèmes choisis, **les masses couvertes** (dont $HS_{\text{établi}}$, $U_{\text{indéterminé}}$ et $T_{\text{réorienté}}$), les exclusions, les principales convergences et les écarts. La couverture accompagne toujours le résultat. Préserver un ordre stable, sans podium ni préférence implicite.

**Convention proposée à valider avant intégration.** Pour un thème comparable, associer chaque option à son poids publié en points de pourcentage, avec 100 pour un choix analytique entier. Additionner les minimums des deux poids pour chaque identifiant de variante commun. Faire la moyenne arithmétique des recouvrements sur les thèmes comparables du périmètre, un poids égal par thème. Exclure les thèmes sans choix, sans documentation ou entièrement hors spectre et indiquer leur nombre et leur motif. Les reliquats ne sont ni renormalisés ni réputés identiques. Sans thème comparable, afficher « Aucun thème comparable » et proposer de poursuivre les choix. Le pourcentage décrit la part de choix couverts en commun. Il ne mesure ni la qualité du programme ni l’adhésion de la personne.

### Panorama et carte de proximité

**Comparer → Programmes des partis → Panorama** · Matrice intégrale de **18 thèmes × 9–10 partis**. Les lignes sont groupées par les quatre pôles. En-tête et première colonne restent lisibles au défilement dans la région de tableau. Sélectionner de 2 à 10 acteurs distincts, dans la limite des acteurs disponibles. Filtrer par pôle, revenir à l’ordre des thèmes ou trier dans chaque pôle par **« Recouvrement faible »** ou **« Recouvrement élevé »** (libellés strictement descriptifs, jamais « Plus clivants » ni « Plus consensuels »). Proposer « Programmes 2027 uniquement » et « Réinitialiser ». Masquer les positions d’un autre millésime en les indiquant « Hors filtre », sans les transformer en données manquantes.

- Pour le tri, utiliser le recouvrement moyen entre paires comparables des acteurs visibles sur le thème, croissant pour « Recouvrement faible » et décroissant pour « Recouvrement élevé ». Indiquer le nombre de paires et les masses couvertes, garder les thèmes non comparables à part et départager les ex æquo par le numéro de thème. Conserver les filtres entre matrice et carte.
- Afficher une pastille **`A`–`F`** par option selon l’ordre publié **dans ce thème** (4 variantes historiques, jusqu’à 6 en extension V3 Niveau 2 ; couleurs distinctes WCAG AA pour `E` et `F`). Relier la lettre à son identifiant réel et au nom complet dans la légende de ligne. Pour un hybride, mini-barre proportionnelle représentant tous les segments (`A`–`F`), avec lettres et pourcentages en texte. Réserver des repères distincts au hors spectre établi ($HS_{\text{établi}}$), à l’indéterminé ($U_{\text{indéterminé}}$), au réorienté ($T_{\text{réorienté}}$), à « Non documenté » et à « 2022 ».
- Activer une cellule ouvre un tiroir latéral avec le nom de l’acteur, le thème, les preuves, les écarts, l’estimation le cas échéant et les liens « Comprendre le thème » et « Choisir pour mon programme ». Le fermer rend la cellule visible et active. Un tableau sémantique associe en-têtes de ligne et de colonne. Pour éviter une longue suite de tabulations, proposer une seule entrée clavier dans la grille interactive, puis les flèches entre cellules, Début et Fin sur la ligne et Entrée ou Espace pour ouvrir.
- **À 390 px**, remplacer le tableau large par un **face-à-face de deux partis**. Deux sélecteurs nommés excluent les doublons. Conserver le pôle et le millésime, naviguer thème par thème et présenter les deux réponses sous chaque critère avec le même espace. Si le bureau comportait plus de deux colonnes, reprendre les deux premières visibles et permettre de changer la paire. Le retour au bureau retrouve la sélection étendue. Un seul acteur éligible donne accès à sa fiche et à « Effacer les filtres ».

**Onglet Carte de proximité 2D** · Situer les acteurs et P1–P4 par projection déterministe précompilée en Python, globale et par pôle. Publier la méthode retenue (MDS ou ACP/PCA), la distance, le traitement des absences, la couverture et les limites de projection. À périmètre égal, filtrer les acteurs masque des points sans déplacer les autres. Distinguer acteurs, scénarios et sélection personnelle par forme et texte. Les axes n’ont aucune étiquette idéologique. Avertir que la projection peut déformer les distances.

La sélection personnelle active apparaît par projection dans le repère fourni à la compilation, avec une transformation déterministe documentée et testée. Si les données sont insuffisantes, expliquer l’absence de point et proposer la boussole. Ne jamais placer un point arbitraire au centre. Clic ou clavier ouvre les thèmes communs et les écarts. Une liste équivalente donne accès à chaque point, y compris en cas de superposition ou sur écran étroit. Aucune requête à un modèle externe.

## 7. États vides, chargement et erreurs

| Situation | Réponse et action |
|---|---|
| Chargement d’une fiche ou d’une pièce | Garder le titre, la navigation et les choix. Annoncer « Chargement… » dans la région concernée. En cas d’échec, nommer la pièce et proposer « Réessayer ». Ne pas montrer l’ancien thème sous le nouveau titre. |
| Recherche, filtre d’audit ou filtre de relations vide | « Aucun thème pour ces critères », « Aucun dossier à retravailler » ou « Aucun lien pour ces filtres ». Donner le nombre de résultats et une remise à zéro locale. |
| Sélection vide | « Aucun thème choisi » et les points de départ. Solde et alertes en attente du premier choix. |
| Pièce de synthèse absente ou provisoire | Distinguer disponibilité (`ready`) et caractère provisoire (`draft`). Nommer l’élément absent, expliquer les actions indisponibles et signaler « Provisoire » près des contenus concernés. Laisser les autres vues utilisables. |
| Source, chiffrage, évaluation ou analyse absent | « Non contrôlé », « Non chiffré », « Non évalué » ou « Analyse indisponible » selon le cas. Un zéro n’est affiché que s’il est établi. |
| Aucune position après filtrage, rapprochement insuffisant ou panne politique | Distinguer « Hors filtre », « Aucun thème comparable » et « Données indisponibles ». Effacer le filtre, compléter les choix ou réessayer selon la cause. Les quatre scénarios analytiques restent accessibles si leurs pièces sont disponibles. |

## 8. Direction visuelle et accessibilité

Conserver la manchette en sérif, le millésime discret, les numéros de thèmes à deux chiffres et les filets fins de la V1. La hiérarchie suit la lecture, avec de l’espace avant les preuves et un titre explicite pour la critique. Réserver les aplats aux actions et sélections. Éviter les cadres imbriqués. Le bouton de mode indique le mode vers lequel il bascule.

| Usage | Clair | Sombre |
|---|---|---|
| Papier | `#FAF9F5` | `#111A29` |
| Surface | `#FFFFFF` | `#192536` |
| Encre | `#14233C` | `#F3F4F6` |
| Texte secondaire | `#506078` | `#B7C4D7` |
| Action et sélection | `#174BBE` | `#96BBFF` |
| Filet décoratif | `#D4DAE2` | `#394860` |

- **Bureau à 1 440 px** · Contenu centré sur 1 280 px maximum, gouttières internes de 24 à 32 px et rythme vertical de 8 px. Titre principal de 44 à 52 px, intertitres de 24 à 30 px. Prose en sérif, Georgia en repli, de 18 à 20 px, interligne de 1,65 à 1,8 et mesure cible de 68 à 72 ch. Interface sans sérif système de 15 à 16 px, métadonnées de 13 à 14 px. Chiffres tabulaires alignés à droite.
- **Mobile à 390 px** · Marges de 16 px, titre de 32 à 36 px et prose de 17 à 18 px. Une colonne, menu nommé indiquant la vue active même fermé et lien Méthode & Audit toujours accessible. Autoriser les retours à la ligne des noms et URL. Les seuls tableaux documentaires trop larges défilent dans une région nommée, délimitée et accessible au clavier. Passer en disposition étroite dès que le contenu ne tient plus, y compris au zoom.
- **Contraste** · Texte courant au moins 4,5:1 selon le [W3C, WCAG 2.2, 2024, critère 1.4.3](https://www.w3.org/TR/WCAG22/#contrast-minimum). Grands caractères, contours fonctionnels, tracés utiles et focus au moins 3:1. Tester chaque couleur d’acteur sur papier et surface dans les deux modes. Les filets décoratifs ne délimitent jamais seuls un champ. Associer texte, forme ou motif à toute couleur porteuse de sens.
- **Clavier** · Lien d’évitement en premier, un titre principal par vue, titre de page mis à jour et focus sur la destination. Tabulation dans l’ordre de lecture. Flèches entre onglets, Entrée ou Espace pour activer les boutons. Échap ferme menu, aide ou panneau et retrouve le déclencheur. Contenir la tabulation uniquement dans les dialogues modaux. Un panneau non modal laisse le texte accessible.
- **Confort** · Anneau de focus visible d’au moins 2 px. Cibles tactiles de 44 × 44 px pour les commandes, zones de définition intégrées lisibles et espacées. À 200 % de zoom, désactiver la fixation des bandeaux s’ils masquent un titre, la cible ou la fin du texte. Annoncer discrètement les changements de total et de résultats sans relire la page. Respecter la réduction des animations.

## 9. Critères de recette avant livraison

**Phase 0** · Soumettre la spécification et les contrats à validation explicite avant tout développement. Faire relire séparément les libellés de première lecture et les conventions de calcul. Les critères suivants décrivent la recette des phases d’implémentation.

| Parcours à vérifier | Résultat observable |
|---|---|
| Première visite, à 1 440 × 900 et 390 × 844, clair et sombre | Les trois portes sont repérables sans défiler à taille standard. La confiance suit immédiatement. Aucun indicateur technique. Un lecteur non initié explique l’objet du site et choisit la bonne porte en moins de 30 secondes. |
| Index → fiche → critique → source → retour | Au plus trois chiffres repères en tête de fiche. Les quatre options sont accessibles sans changer la sélection. Fermer puis revenir retrouve le paragraphe, les filtres et le focus. Les anciens liens ouvrent la bonne vue. |
| Choix → conflit → modification → retour | Le bandeau affiche trois repères, sans masquer le contenu. L’alerte conduit aux deux choix. L’annulation retrouve la sélection, le solde et les alertes antérieurs. |
| Comparer → Stress-test → Méthode | Aucune répétition des valeurs 2032 hors du stress-test. Aucune juxtaposition du solde sectoriel et du déficit national. Chaque série, barème, correction, condition, critique et lien de preuve reste atteignable. |
| Unités, clavier et modes | Les conversions signées du § 4 passent dans les quatre unités. Tester jusqu’au dernier contrôle sans souris, lecture des définitions et fermeture comprises. Vérifier les contrastes et l’absence de débordement horizontal de la page, y compris à 200 % de zoom. |
| Ressource manquante ou filtre sans résultat | L’état décrit au § 7 est annoncé, la reprise est possible et aucun résultat fictif n’apparaît. |
| Phase 3 · masquage, mixage, boussole | Vérifier les états initiaux, « Tout afficher », le retour au masquage, les quatre modes de rattachement, les couvertures à 50 % et au-dessus, la mention 2022 et la conservation des poids. À entrées égales, retrouver le même résultat et les mêmes exclusions. |
| Phase 3 · Panorama et carte | Sur bureau, les 18 lignes et toutes les colonnes retenues sont accessibles. Sur mobile, la paire se lit sans défilement horizontal. Même position, mêmes sources et mêmes limites dans la cellule, le tiroir et le face-à-face. Carte et liste ouvrent les mêmes détails. |

Prévoir des passes visuelles de deux à quatre captures ciblées. Compléter les tests fonctionnels et le build de phase 1 par une lecture indépendante sans connaissance du dépôt. En phase 3, ajouter les tests des pondérations, des conversions, de la proximité et de la projection, puis un audit de symétrie des libellés et du traitement des acteurs.
