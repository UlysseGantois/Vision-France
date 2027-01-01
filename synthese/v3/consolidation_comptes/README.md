# Fil 1 · Contrats et échéanciers

**Remise du 31 décembre 2026 pour arbitrage.** Base `ac5ca41`, comprenant les deux livraisons de `2bee5b0` et le relevé de calibration. Les corrections A1 et A2 sont appliquées localement. Les autres décisions restent proposées. Les comptes P1–P4, les scénarios, le moteur macro et les 72 variantes conservent leur contenu de référence. Aucun recalcul de remplacement.

## Ce qui change dans les contrats

**A1.** Une réorientation exige une masse documentée strictement positive et réciproquement. En mode non documenté, les masses restent nulles au sens JSON, sans pondération, réorientation ni exclusion de mesure inexistante. Le mode documenté avec toutes les mesures exclues garde les zéros du protocole et la liste F3. Le schéma vérifie la présence des lignes. Python vérifie aussi la somme, les plafonds, les indices, le propriétaire et les conflits F1/F3. Aucune conclusion sur une fiche réelle.

**A2.** Sur chaque flux conditionnel détaillé, choisir exactement une clé parmi `sans_repli: true`, `montant_repli_central` numérique, y compris 0, ou `repli_indetermine: true`. Une omission, un montant null, une marque fausse, plusieurs clés ou un repli sur un flux inconditionnel sont rejetés. Les trois scénarios publiés conservent les identifiants triés des flux actifs, suspendus, chiffrés en repli, sans repli, à repli inconnu et indéterminés. Deux soldes nuls peuvent ainsi être distingués. En cas d’inconnue active, les trois agrégats du scénario restent null et toutes les lignes restent traçables. Un flux non décomposable contamine les trois scénarios. Inscrire séparément les obligations nées et la part révocable. Le schéma du manifeste a dû évoluer pour accepter et contrôler ces champs. Les 72 variantes historiques n’activent aucune porte détaillée. Aucun repli de scénario ne leur est imputé.

[Contre-exemples et tests de publication](../../../tests/test_contrats_a1_a2.py) · [Deux contrôles et commandes de rejeu](preuves.md)

## Décisions qui changeraient les comptes

**[Estimation ordre de grandeur]** Les écarts directs sont en Md€ constants 2026. Un gain de solde est positif. Le diagnostic emploie le besoin de financement, de signe opposé. Plusieurs décisions peuvent concerner un même contrat. Aucun total des enveloppes exposées n’est proposé.

| Décision à obtenir | Ce qui dépend du choix |
|---|---|
| A3 · P1 | Faire prévaloir le premier engagement sur le rang des priorités. Vérifier D098, D075 et D076 avant la tranche 2028 de 26,25. Suspendre les seuls suppléments non couverts. Le montant évitable reste inconnu. |
| A4 · P2 | Retenir les droits dès 2028 comme dans les deux comptes ou différer les admissions. Si les seuls robots sont intégralement révocables, le solde du 02 en 2028 passe de −1,58 à +0,12. Fixer aussi l’extinction et le sort des créances. |
| A5 · P3 | Identifier les contrats existants dans les 0,275 de mobilité inscrits en 2028. Distinguer le taux normal sectoriel de 23 % dès 2029 du vote supplémentaire qui atteint 11 points en 2030. Définir les prestations reclassées et l’indexation de la compensation. |
| A6 · P4 | Si seuls les clubs sont refusés, conserver le produit fiscal indépendant. Au régime atteint, jusqu’à 0,160 de dépenses dédiées sont évitables hors indemnités. Pour la pointe, faire identifier les sites consommateurs et le rôle du 01 par le gestionnaire. |
| A7 · P2 et P3 | En cas de report de deux ans, préciser si les reprises démarrent au millésime courant ou à celui du vote décalé. La seconde lecture réduit les gains directs cumulés de 6,75 en P2 et 5,50 en P3 sur 2028–2037. Aucun écart pour P1 et P4. |

[Premiers engagements et responsables proposés](engagements.md) · [Votes, foyer, établissement et reports](votes.md)

**Calendriers.** Le [diagnostic des 18 thèmes](diagnostic.md) trouve sur 65 séries comparables 41 besoins civils moindres, 6 supérieurs, 16 identiques et 2 compatibles avec les arrondis. Sept autres choix n’ont qu’un point comparable. Priorité aux soins, aux équipements et aux aides du 11, aux livraisons, aux aides et aux perceptions du 13. En P3-11, les moindres transferts et les moindres recettes se compensent presque. Le décalage des dépenses de fonctionnement et d’investissement fait passer le besoin sous zéro. Contrôler aussi les dates de migration en P1-08 (−4,277 de besoin cumulé) et les 210 000 jours de rappel de P4-03 sans vivier expliqué en 2032. Le décalage d’un an du 11 laisse subsister quatre écarts sur les années communes. Dans le 13, le report conjoint de la taxe et des aides de P2 est documenté. Les autres écarts demandent une justification par contrat, cohorte ou base fiscale. Les coûts de démarrage et le rattrapage peuvent modifier le besoin même à régime final identique.

## Proposition de clôture commune

- **Avant interface**, conserver les deux preuves de contrat, les états inconnus, les dates de première exigibilité, le lien entre chaque décision et sa pièce et une lecture séparée du direct, de la trajectoire héritée et du vote supplémentaire. Demander au pilote de vérifier après les deux remises la traçabilité du Fil 2, ses réserves et ses renvois, sans transfert automatique de coût.
- **Avant modification des comptes**, faire arbitrer les dates, les obligations et les assiettes ci-dessus. Pour les sept séries incomplètes, obtenir un calendrier consolidé. Pour toute révision retenue, documenter le financement, la contrepartie, l’effet sur le service et la voie de sortie avant un éventuel recalcul autorisé.
- **Couverture restante.** Les 18 thèmes internes ne mesurent pas la couverture des propositions partisanes. La calibration du porteur ne teste pas la compréhension autonome des citoyens. Le pilote qualitatif concerne 01, 06, 12 et 18. Aucune collecte sur les quatorze autres thèmes. La réserve des 45 fiches et de leurs dérivés s’applique indépendamment de ce découpage. Option A maintenue, B/C ouvert, R4 .02 en échec, .03 à .05 suspendues. Aucun score.

**Conditions de passage proposées.** Faire vérifier les renvois dans les deux sens et les avis suspendus avec le Fil 2. Avant tout affichage, tester sur cas fictifs qu’un coût inconnu laisse le total indisponible et qu’aucun montant n’est transmis à un acteur. Demander une reformulation autonome à des lecteurs distincts du porteur. Conserver le verrou sur la comparaison quantitative tant que l’échec R4 n’est pas levé par décision dédiée. Tout choix entre B et C reste à arbitrer séparément.

[Contrôles et suites des trois lectures Neon](preuves.md). Arrêt avant recalcul de référence, journal commun, documents partagés, site, commit ou bundle. Aucune autorisation de V3-4.
