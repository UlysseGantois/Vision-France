# V3-3 · Dernier lot technique avant relecture

**1er janvier 2027 · Base `40d4a32` · Phase ouverte.** [Arbitrages](../PASSATION_PILOTAGE_V3-3.md) · [Revue du 31 décembre](../REVUE_V3-3-post-calibration.md) · [File des dix cartes](README.md#dix-cartes) · [Contrôles](controle-v2.md)

Le registre comporte 18 passages, 19 interprétations et 12 liens. Sur 49 objets, 15 ont reçu 16 avis. La [demande de correction initiale](../CALIBRATION_V3-3_RESULTATS.md) et l’adoption de la rédaction simplifiée de [Camille](relecture.md#carte-06-03) restent deux décisions datées, sur deux versions distinctes. Aucun avis sur les dix cartes restantes n’a été saisi. Leurs 34 objets hors séance se répartissent en 11 passages, 14 interprétations et 9 liens. A-age est réutilisé pour Noé.

| Thème pilote | Limite de la remise | Cartes à reprendre |
|---|---|---|
| 06 · Retraites | Distinguer accès, gain et départ. Les deux lectures du discours de Roussel subsistent. Rapprochement du socle suspendu. | 06-09, 06-01 avec 06-02, 06-08, 06-06 avec 06-07 |
| 01 · Barrages | Distinguer titre, vente et eau disponible. Examiner chaque rapprochement séparément. | 01-01, 01-02, 01-03 |
| 18 · Usine | Distinguer l’autorisation politique et l’acte de paiement. Les deux liens de 18-04 gardent chacun leur avis. | 18-02, 18-03, 18-01 |
| 12 · Carburant | Un seul acte examiné, I-748. A-taux, A-prix et I-12-01-1 en attente. Lien `divergence_contre_exemple` conditionnel dans les deux sens. | Aucune carte supplémentaire. Réserve maintenue. |

## Contrôles de cette passe

Les [tests B1](test_b1.py) couvrent la migration, les deux parcours et la saisie sur copies. Ils éprouvent les changements pendant l’aperçu, l’arrêt et la reprise, deux liens indépendants, l’attente, l’accord conditionnel et une panne d’écriture. Les fictions vérifient les limites du rendu et le rejet des champs de scénario. Un motif ou une interprétation en texte libre exige toujours une lecture humaine.

Le [témoin historique isolé et la suite des comptes](../consolidation_comptes/preuves.md) reproduisent A1 et A2 avant correction puis vérifient les contrats courants, les échéanciers, engagements et votes. 38 tests de contrats, 45 tests ciblés de scénarios et 70 tests B1 réussis. Les 18 manifestes, le contrôle de synthèse, le [rejeu du pilote et du lot 06](../vague3/controle.md) avec 279 renvois et la migration B1 passent. Les 72 variantes, les 72 choix et ajustements, le moteur et les flux de référence P1–P4 restent inchangés. Aucun test général susceptible d’ouvrir les fiches réservées, aucune compilation du site ni collecte nouvelle.

**Écart hors suite courante.** Les anciens scripts [01](../pilote/energie31b/comptes.py) et [06](../pilote/retraites31b/comptes.py) échouent déjà sur la base de départ avec A2. Les flux conditionnels 225 et 0, respectivement, omettent le choix de repli. Les deux scripts passent en copie isolée avec la porte de `ac5ca41`. Sur copies uniquement, donner aux flux conditionnels l’hypothèse explicite `sans_repli` reproduit aussi les tableaux avec la porte actuelle. Cette expérience n’établit aucun repli réel. Conserver les témoins et instruire les choix de repli à la reprise des scénarios.

## Contradiction indépendante

Gemini Neon High via agy, une session isolée sans outil, sur le code B1, les tests, le guide, le bilan, les avis et les extraits utiles du lot. Aucun blocage relevé pour la préparation. Les résultats des suites externes ont été contrôlés localement, hors paquet Neon.

Suites données à la lecture. La mention « ambigu » attend la confirmation de la source. Seuls les rapprochements conservés en calibration portent l’avertissement historique sur le type ajouté ensuite. La saisie signale les avis dépendants à réviser et demande une confirmation distincte pour les copies des questions. Les tests exercent aussi le verrou et le réexamen après changement. La consultation effective de la pièce, le temps et les omissions restent déclaratifs. Aucun avis humain simulé ne rejoint le registre.

## Critères proposés pour une clôture limitée

1. Retrouver pour chacune des dix cartes une trace datée de l’examen, de la première lecture, des omissions recherchées, du temps actif et des reprises. Si une mesure manque, l’indiquer. Ne pas extrapoler les 16 minutes de calibration.
2. Relever pour chaque objet examiné son avis et son motif sur la version lue. Pour tout point restant ouvert, nommer la pièce manquante ou la condition de reprise. Une réserve motivée peut terminer la revue d’une carte. Distinguer les objets non examinés, sans leur attribuer d’accord.
3. Vérifier les deux sens des rapprochements, les objections et les refus. Contrôler notamment le maintien de la divergence fiscale, l’absence de transfert de montant ou de condition et la séparation entre texte incomplet et ambiguïté. Rejouer les contrôles ci-dessus et expliquer chaque avis périmé ou à reprendre.
4. Remettre le bilan actualisé des quatre thèmes avec limites et reports. Obtenir du porteur la décision explicite de clôture méthodologique limitée. La relecture du porteur ne démontre ni compréhension autonome ni exhaustivité.

**Travaux reportés.** Les quatorze autres thèmes et le registre complet attendent les premiers enseignements de l’interface. Option A visible hors simulation. B/C **non départagé** en l’absence d’une comparaison à information, exemples et aides équivalents. Les écarts P1-08, P3-11, P4-03, 11, 13, P2-18, P1-01, A3–A7 et le détail juridique par bloc relèvent de la reprise consolidée en fin de V3. Les 45 fiches restent fermées. R4 .02 reste en échec, .03 à .05 suspendues. Aucune activation ni publication.

**Prochain mandat proposé** · « Accompagne-moi pendant la relecture progressive des dix cartes B1, une décision explicite à la fois. Conserve les réserves et remets le bilan pour arbitrage. » Arrêt avant cette séance. La synchronisation documentaire de clôture et l’ouverture de V3-4 attendent les décisions distinctes du porteur.
