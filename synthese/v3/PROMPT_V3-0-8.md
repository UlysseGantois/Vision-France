# V3-0.8 · Combien de visions par thème et quels principes communs ?

Exécute ce mandat quand je te demande de le lancer. La clôture des campagnes .01 à .07 est déjà consignée. Commence par en vérifier la cohérence. Conduis ensuite le diagnostic des 18 thèmes jusqu’à la remise des arbitrages et d’une proposition de plan pilote. Ne t’arrête pas à la préparation des scripts.

## 1. Cadre et reprise

Lis AGENTS.md, le bandeau de CURRENT_PHASE_DEV.md, ROADMAP.md §§ 0, 3 à 6 et synthese/v3/CLOTURE_V3-0.md. Contrôle les choix A/A/B/A de pilote/experience07/arbitrages.json sous synthese/v3/. Consulte les passages utiles de rapport.md, determinants.md, pistes.md et contre-audit.md dans ce même répertoire. Réserve ces textes à l’orchestrateur. Le comparatif historique est clos. Le message fixe du rejeu .07 décrit son état de livraison antérieur aux décisions. Ne rouvre aucun arbitrage déjà acté.

Vérifie une fois les droits Git, le bundle Visions-France-V3-0-cloture.bundle sur base 8df777d, sa filiation avec bd9cd35 et les éventuels écarts locaux. Préserve le travail présent. Utilise uv run --no-sync et les écritures temporaires validées puis renommées. Écris les livrables dans synthese/v3/pilote/diagnostic08/ avec modules et tests séparés. Évite les lectures intégrales de dossiers, manifestes, anciens jurys ou de _input_audit.json. Utilise des extractions ciblées par champ avec chemins et identifiants vérifiables.

J’autorise le contre-audit par Gemini Neon High via agy sur les seuls paquets anonymisés nécessaires. Vérifie modèles et quotas. Aucune nouvelle notation de parti, aucun objectif de couverture, accord, κ ou MAE. R4 .02 reste en échec, suspensions .03 à .05 maintenues. Les 45 fiches externes restent fermées. Ne change ni corpus, ni variantes, ni scénarios, ni règles gelées, ni interface publique. Aucun transfert, aucun push, aucun lancement de V3-1.

## 2. Séparer la découverte et la contradiction

Prépare une grille courte et un exemple fictif avant les lectures. Enregistre le mandat, les critères et les empreintes des pièces. Conserve les identifiants des sessions disponibles et les limites d’indépendance. Travaille par lots de trois thèmes maximum au sein du diagnostic, deux agents lourds simultanés au plus. Profils nommés du dépôt, tâches courtes, `fork_turns="none"`, sans sous-délégation. Stocke les résultats intermédiaires et ne remonte que les résumés utiles.

1. **Découverte indépendante.** À partir de l’objet du thème et de contraintes documentées, demande une première liste de dilemmes concrets sans montrer les quatre réponses, les axes 2×2, les partis, les P1–P4, les quotas, les candidats de .07 ni les préférences du porteur. Cherche les points où des personnes de bonne foi choisiraient différemment en cas de pénurie, de refus ou d’échec. N’impose aucun nombre de dilemmes. Scelle cette liste.
2. **Confrontation au catalogue.** Transmets les mêmes pièces anonymisées à un analyste Codex et à Neon, séparément, sans résultats adverses ni conclusions attendues. Utilise des codes locaux permutés. Fournis pour chaque vision la priorité, les mécanismes, les bénéficiaires, les perdants, les contraintes et les extraits discriminants. Préserve les formulations exactes. Un silence du paquet demande une vérification ciblée avant toute conclusion d’absence. Conserve séparément les lectures initiales.
3. **Contre-épreuve.** Réunis les propositions des deux lecteurs et les pistes déjà documentées, dont les barrages, le plancher de pension et le pouvoir de suspension européen. Déduplique les formulations et retire les noms de partis et d’auteurs. Charge Neon de réfuter chaque ajout ou redondance sérieusement proposé, et Codex d’éprouver les pistes propres à Neon. Inclure des cas où les deux concluent à la suffisance du catalogue. Conserver la meilleure objection, la réponse et ce qui ferait changer le verdict. Si Neon est indisponible, poursuivre les travaux locaux et marquer les avis manquants sans simuler d’indépendance.

## 3. Examiner l’utilité marginale de chaque vision

Pour chacun des 18 thèmes, examiner les six paires historiques, soit 108 comparaisons courtes. Pour chaque paire, donner un cas où les décisions se séparent, le principe en jeu et la source. Si introuvable, signaler « séparation non démontrée ». Demander aussi ce que perdrait le lecteur si chaque vision était intellectuellement retirée et les trois autres combinées. Ne rien supprimer. Le recouvrement de mécanismes ne suffit pas à démontrer une redondance.

Pour chaque lacune plausible, documenter les tests suivants.

- **Dilemme.** Quelle décision change pour quelle personne à circonstances identiques ? Qui perd un droit, un pouvoir, une ressource ou une protection ? Distinguer une priorité normative des faits connus et des hypothèses.
- **Meilleure objection.** Reconstruire la combinaison historique la plus favorable à la réfutation. Vérifier la compatibilité des autorités, publics, dates, ressources et droits exclusifs. Interdiction de compléter implicitement une variante. Identifier le cas où cette combinaison suffit ou échoue.
- **Robustesse.** Faire varier montant, durée ou seuil. Donner un cas frontière, un cas contraire et la preuve qui fermerait la piste. Examiner si le même principe tranche plusieurs situations sans multiplier artificiellement les exemples.
- **Cohérence.** Esquisser trois à cinq mécanismes compatibles pour une piste de nouvelle vision, sans rédiger de variante. Distinguer une règle sectorielle d’un axe transversal qui peut modifier plusieurs visions. Documenter les conditions de refus et les inconnues juridiques ou budgétaires, sans anticiper R5 ni le jury.

Conclure en langage courant. Les issues possibles incluent maintien des quatre, clarification externe, mécanisme manquant, vision candidate, recouvrement à examiner ou preuve insuffisante. Une lacune d’instrument qui modifie les droits reste explicitement hors du Niveau 1. Ne pas forcer une candidature ni la résoudre par vote. Une idée minoritaire peut être substantielle. Si une recherche est décisive, la limiter aux faits manquants, avec source primaire vérifiée en session, date et URL. Une recherche ne décide pas d’une préférence politique.

## 4. Chercher des familles sans imposer P1–P4

Avant de révéler les scénarios, demander à deux lecteurs indépendants de regrouper les choix sectoriels sur la base de règles de décision communes. Masquer ordre, lettres, programmes, partis et numéros de scénario. Ne pas fixer le nombre de familles. Autoriser le chevauchement, une vision isolée et l’absence de famille robuste. Exiger pour chaque famille une règle qui prédit une décision dans un autre thème et un contre-exemple crédible. Tester cette prédiction sur un thème tenu à l’écart de sa formulation, puis distinguer ce qui résiste de ce qui a été reformulé après observation.

Révéler ensuite uniquement les champs nécessaires de synthese/scenarios-globaux.json. Rattacher les choix par `theme_id` et `variante_id`, jamais par position. Distinguer la vision locale de l’ajustement ajouté par le scénario. Pour chacun des 72 choix, documenter brièvement la relation à la promesse du scénario, avec preuve, objection et éventuel compromis. Tester si un autre choix historique servirait mieux la promesse et quelle contrainte il sacrifierait. Ne pas confondre tension normative, compromis explicite et incohérence d’exécution. Aucune réaffectation automatique.

## 5. Rendre les résultats utilisables

Livre un rapport lisible en cinq minutes et des annexes navigables.

- **rapport.md** précise ce que quatre visions laissent échapper, les redondances possibles, ce qui traverse les thèmes et les décisions qui exigent un humain.
- **themes.md** et données structurées présentent les 18 conclusions et les 108 paires. Pour chaque thème, montrer ce que l’on sait du nombre de visions utiles, les cas discriminants et les incertitudes. Aucun nombre optimal inventé.
- **familles.md** et matrice des 72 choix confrontent les familles découvertes aux promesses P1–P4. Illustrer les convergences, les compromis et les ruptures par des cas vérifiables.
- **contre-audit.md** conserve les désaccords Codex/Neon, les réfutations réussies et les limites de preuve. Distinguer vérifications techniques et jugements de valeur.
- **arbitrages.json** regroupe les vraies décisions de valeur, avec options, conséquences, recommandation et choix vide. Présenter d’abord l’inventaire sans quota, puis un scénario réalisable sous la charte actuelle. Signaler toute pression sur les plafonds de 9 ajouts, 7 thèmes et 2 sixièmes variantes. Aucun droit acquis au premier thème traité.
- **plan-pilote-propose.md** prépare V3-1a sur l’Europe si justifié, puis V3-1b sur les retraites et l’énergie. Décrire ce qui fermerait chaque piste. Prévoir le contrôle R5, l’intégration macro, le jury SOLID, le test externe après conception et les GO humains requis. Laisser intact le plan provisoire historique.
- **lecture-visuelle.md** compare deux maquettes statiques légères hors site, une grille de mesures et une lecture par arbitrage. Conserver la vue d’ensemble, la provenance, l’inconnu et le détail au clic envisagé. Montrer quand une proportion descriptive est calculable et quand une visualisation sans échelle évite une fausse précision. Prévoir mobile et accessibilité. Aucun score doctrinal, aucun pourcentage fictif présenté comme observé.

Documente le rejeu hors ligne. Teste les identifiants, les doublons, les 108 paires, les 72 choix, l’indépendance à la permutation des lettres, les preuves manquantes et l’intégrité des fichiers protégés. Lance les validations du dépôt, pytest, tests web et builds. Journal à la fin du jalon seulement. Si Git est protégé, livre un unique bundle cumulatif vérifié en copie propre. Termine par les liens et les décisions restantes. Arrête-toi avant V3-1.
