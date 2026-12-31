# Annexe indépendante · Incohérences, conséquences et décisions

**31 décembre 2026 · référence de332ec · propositions sans changement des montants.** Les constats portent sur les comptes internes et les contrats de validation. Les 45 fiches réservées et leurs dérivés restent exclus. Une contradiction entre deux textes peut être établie sans savoir quel calendrier est le bon. Un besoin élevé, un effort fiscal ou une hausse de dette relèvent d’un choix à expliciter.

## A · Écarts démontrables

| Cas et preuve reproductible | Conséquence | Correction proposée au porteur |
|---|---|---|
| A1 · R3. Dans [le vérificateur](verifier.py), `incoherent` ajoute une réorientation F1 de 25 à un rattachement `non_documente` dont les masses sont nulles au sens JSON. Le sous-schéma l’accepte et [verify_alignment](../../../scripts/validate_politique.py#L141) sort avant le contrôle F1. | Une ligne de propriété pourrait subsister sans masse à réorienter. Démonstration sur objet synthétique uniquement. Aucun constat sur une fiche réelle. | Interdire les réorientations en mode non documenté dans les deux contrôles. Tester aussi les exclusions F3 et conserver la différence entre valeur inconnue et zéro. |
| A2 · R5. La branche [refus](../../../scripts/porte_juridique.py#L188) retourne un solde nul sur une dépense conditionnelle isolée sans montant de repli ni indication d’indétermination. Zéro explicite et absence de donnée se distinguent seulement dans la liste de flux. | Un lecteur du seul total peut confondre suspension sans reste et coût de sortie inconnu. Aucun des 72 manifestes historiques n’utilise ce calcul détaillé. | Rendre explicite par bloc « aucun repli », « chiffré » ou « inconnu ». Avant engagement, isoler les obligations déjà nées. |
| A3 · P1. La [première tranche](../../scenarios-globaux.md#L183) dépend de D075 et D076 en 2028. D076 est rangée en années 2–3. D098, accord avant investiture, est aussi à vérifier avant ouverture des crédits. | Filtrer sur les sept priorités peut laisser passer 26,25 Md€ de tranche annuelle sans preuve du financement de sortie. Le texte de la condition maintient le préalable. | Faire prévaloir la date du premier engagement. Distinguer tranche déjà autorisée et supplément suspendu. |
| A4 · P2. Le [calendrier lisible](../../scenarios-globaux.md#L413) annonce les allègements en 2029. Le [JSON](../../scenarios-globaux.json) précise pour cette année « les premiers crédits de robotisation ». Les clés P2-02 inscrivent dès 2028 une perte nette de recettes de 0,75, une dépense de robotisation de 1,70, une économie de CIR de 0,97 et une gestion de 0,10. | Le premier solde direct du 02 vaut −1,58 et suppose déjà des décisions. La seule annonce d’un audit en 2028 ne précise pas les premières cohortes. | Donner la date d’effet de chaque tranche, les créances à honorer et l’extinction. Arbitrer le décalage avant de recalculer. |
| A5 · P3. Mobilité engagée avant les premiers contrats annoncés. Le [test d’incidence](../../../scripts/replis_macro.py#L42) conserve aussi pour les entreprises un taux initial de TVA de 20 % commun alors que le [12](../../../themes/12-fiscalite-finances-publiques/dossier.md#L494) porte le taux normal à 23 % dès la bascule. | Les 0,275 de 2028 ne prouvent aucun retour assuré. Le rapport des prix du test additionnel de 2030 part de 1,20 pour le panier normal. Après bascule il faudrait justifier le dénominateur 1,23 et séparer les produits reclassés. Le cas illustratif n’est pas le compte consolidé. | Isoler préparation et services achetés sur contrats existants. Reconstituer pour un même foyer et un même établissement la séquence des deux hausses, le volume, la marge et la compensation. |
| A6 · P4. D071 demande de retirer les produits propres à l’étape refusée. Le [choix 11](../../scenarios-globaux.md#L2000) chiffre à zéro ceux des clubs. Le registre de pointe électrique cite 01 sans variante 01 dans la liste correspondante de la matrice. | Une suppression de la recette entière du 11 retirerait des impôts indépendants. Deux lectures du goulot par thème et par variante peuvent diverger. Aucun tel retrait dans le calcul central. | Nommer les produits à préserver. Exposer si 01 est fournisseur transversal ou compléter la liste après vérification. |
| A7 · [Vote reporté](../../../scripts/arbitrages_macro.py#L152). Le barème est décalé de deux ans, la reprise utilise le montant du millésime courant dès 2030. P3 reprend 5,5 en 2030 alors que la séquence initiale commence par zéro en 2028 puis 5,5 en 2029. | Le report n’est pas la translation intégrale de toutes les lignes. Le texte « jusqu’en 2030 » est ambigu. Le même décalage atteint la reprise P2. | Séparer la date de reprise des allègements du report de la CSG, de la TVA et des pensions. Ne pas annoncer deux années de décalage uniforme. |

## B · Échéanciers à réconcilier

**[Estimation ordre de grandeur]** Écart de besoin = (dépenses − recettes) de la simulation moins le même calcul du dossier. Cumuls directs de cinq exercices en Md€ 2026. Un signe négatif signifie un besoin moindre en simulation. [Détail et limites de comparaison](dependances.md) · [Calcul](dependances.py).

| Champ | P1 | P2 | P3 | P4 |
|---|---:|---:|---:|---:|
| [13](../../../themes/13-agriculture-alimentation/dossier.md#L156), mêmes dates 2028–2032 | −0,2305 | −0,5927 | −0,3220 | −0,4317 |
| [11](../../../themes/11-drogues-addictions/dossier.md), simulation 2028–2032 contre dossier 2027–2031 | −0,2100 | −0,1986 | −1,8063 | −1,0232 |

**Contrôle sur les seules dates communes du 11.** Pour chaque année 2028 à 2031, soustraire du besoin civil du poste le besoin consolidé du dossier de la même année. Retirer 2027 du dossier et 2032 de la simulation. Les écarts ne se résument pas au changement de millésime.

| Écart de besoin 11, Md€ 2026 | 2028 | 2029 | 2030 | 2031 | Cumul commun |
|---|---:|---:|---:|---:|---:|
| P1 | −0,0984 | −0,1785 | −0,1857 | −0,1434 | −0,6060 |
| P2 | −0,1997 | −0,1791 | −0,1382 | −0,0976 | −0,6146 |
| P3 | −0,5722 | −0,5334 | −0,2212 | +0,0605 | −1,2663 |
| P4 | −0,2462 | −0,2944 | −0,1296 | +0,0390 | −0,6312 |

Les huit cumuls initiaux de besoin sont inférieurs dans la simulation. Ce signal justifie une recherche d’omissions et de charges décalées. Ces deux thèmes ciblés ne donnent pas une estimation du biais sur l’ensemble des dépenses.

Sur le 13, retenir pour P3 la ligne corrigée de V2. P2 documente la déclaration à blanc et la première perception en 2030. Un décalage peut être voulu. Exiger une table de passage par exercice entre profil initial et variante de coalition, en distinguant provision, perception et extinction. Sur le 11, P3 passe d’un besoin de 1,191 à une capacité de 0,6153. Ne pas ajouter la différence aux comptes. Réconcilier les dates, les droits ouverts et les accises avant de qualifier un montant manquant. D069 doit être instruit avant toute recette dépendante, même classé en accompagnement.

## C · Hypothèses fragiles et compromis légitimes

- **P1.** Les contributions du 06 dégagent un excédent sectoriel central. Le 08 coûte 28,8 pour 20,6 de recettes et la répartition des primes évitées diffère de celle des contributions. Le besoin courant global de 19,16 est une borne comptable sous la ventilation retenue. Il ne prouve pas l’impossibilité de protéger davantage. Demander quels paiements s’éteignent et qui finance les autres.
- **P2.** Le redéploiement suppose des économies qui survivent aux recours et aux transferts de charge. La perte d’un service peut constituer le prix assumé d’une priorité régalienne. Une mission toujours exercée par une autre administration n’est une économie consolidée qu’à hauteur du coût effectivement évité.
- **P3.** Les droits de formation, l’accessibilité et l’incidence fiscale sont trois conditions distinctes. Sur une entreprise de services avec peu de foncier, la contribution mutualisée et la contraction des ventes peuvent dépasser l’aide. L’établissement industriel propriétaire peut connaître le cas inverse. Comparer les fiches de paie et les établissements exposés, sans sommer des populations fictivement identiques.
- **P4.** La réduction du temps peut compenser une perte de revenu pour certains salariés. Si les aidants récupèrent les heures manquantes, cette compensation change de bénéficiaire. Publier le temps réellement disponible par branche, sexe et situation d’aide, et vérifier les autorisations de rappel.

**Désaccords de valeur.** Le partage des risques avec les partenaires européens, le retrait de prestations au profit des capacités régaliennes, la préférence pour le maintien résidentiel ou le prix accepté pour le temps libre relèvent du mandant et des citoyens. La correction comptable consiste à exposer le sacrifice. Elle ne décide pas de son acceptabilité.

## D · Doubles comptes à prévenir

Les cinq corrections SEC appliquées une fois modifient à égalité les deux colonnes centrales. DC01 et DC02 restent inactives car la compétitivité horizontale de P2 ne cohabite ni avec la bascule de P3 ni avec la fiscalité patrimoniale de P4. Aucune économie interscénarios. Ne pas ajouter le remboursement du principal au déficit, convertir les primes évitées en recette, recycler la recette carbone, compter deux fois les 4,20 de TVA publique ou réutiliser les 2,20 de substitutions déjà déduites dans P2. Rapprocher séparément les assiettes d’impôt sur le revenu de la défense et des autres politiques, les distributions de P4 après financement des relèves, les places de formation 06/07 et les logements 05/17. Deux taxes sur une même personne peuvent se cumuler. Deux promesses sur une même place exigent un second créneau.

Les [lignes déjà votées](../../modele-macro.json) n’entraînent aucune déduction automatique. Sans table contrat–exercice–bénéficiaire, l’additionnalité et le disponible dans le socle restent ouverts. La simultanéité des 18 choix ne constitue pas une preuve de compatibilité physique. Aucun chiffrage de remplacement n’est activé.
