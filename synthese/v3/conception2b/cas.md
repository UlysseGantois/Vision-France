# Qui reçoit quoi, et qui attend ?

[Mandat et contre-épreuves](../consolidation2a/cahier-06.md) · [Droit](droit.md) · [Calcul](calcul.py) · [Résultats au centime](resultats.json).

Situations fictives mensuelles en euros 2026. À 67 ans, pensions liquidées, personnes exonérées de prélèvements sociaux par convention, sans autre revenu ni patrimoine. Les 900 € désignent un montant total déjà établi, tous minima contributifs compris. Ces cas ne prétendent pas liquider la pension d’un salarié de carrière complète à temps plein au SMIC. Deux pensions nettes égales ne permettent pas cette reconstitution. Pour isoler le supplément, fixer les pensions après chaque variation de durée. On suppose les droits au minimum vieillesse demandés et versés sauf indication. Montants après prestations, avant IR et dépenses contraintes. Un euro au nom d’une personne est ici disponible sauf scénario de blocage. Le [budget](budget.md) donne séparément le coût fiscal.

## Les règles comparées

On écrit `[x]+ = max(0,x)`. P comprend bases, complémentaires, majorations et réversions personnelles. R comprend P, les autres ressources propres et la part de minimum vieillesse effectivement payée. H additionne les R. Toutes les extensions sont neutralisées dans les prestations antérieures par hypothèse législative. Seuils exploratoires communs pour comparer les institutions.

* **A, reconnaissance.** À partir de 65 ans, taux plein **et** durée validée complète tous régimes, droits liquidés, `[1 200 − P]+` à chacun, y compris si la résidence est transférée. Cela peut porter les ressources au-delà de 1 200 après ASPA. Le nom de « plancher » masque alors un cumul.
* **B, autonomie.** Dès 65 ans en résidence, droits exigibles liquidés ou inexistants, `0,75 × [1 200 − R]+` à chacun, sans condition de carrière. Le résultat sous la cible vaut `900 + R/4`. C’est un minimum de 900 sur les ressources comptées et un soutien décroissant jusqu’à 1 200. Un taux de 100 % rendrait les 1 200 garantis mais annulerait tout gain de R dans la zone.
* **C, reconnaissance puis besoin familial.** Verser A, puis `[seuil − H − somme(A)]+` aux résidents de 65 ans remplissant les conditions de liquidation, même sans carrière. Seuil de 1 200 seul ou 1 850 en couple. Le second chiffre teste une économie de vie commune, sans prétention à mesurer un besoin. Partage égal entre titulaires, totalité au seul titulaire. **F**, témoin de solidarité de foyer, est le second calcul sans A. Les deux personnes du couple sont éligibles par âge. Le partenaire n’a pas de carrière complète.

## 1. Même pension, parcours différents

Anna et Joël vivent séparément. La durée D est celle de leur génération. Les trimestres cotisés de Joël, ses périodes assimilées et son taux plein sont des informations distinctes. Fixer le taux plein pour les deux. Seul le manque de durée validée change pour l’accès à A. « Crédit » reprend le test des [huit trimestres résiduels du § 5.3](../../../themes/06-travail-retraites/dossier.md#L230), jamais un droit légal ajouté par défaut. Exclure les périodes déjà couvertes, notamment par l’assurance vieillesse des aidants. Le crédit testé ne change pas par hypothèse la durée cotisée du minimum contributif.

| Une seule variation à chaque comparaison | Droit existant | A | B | C | F |
|---|---:|---:|---:|---:|---:|
| Anna, D, résidente | 1 043,59 | 1 343,59 | 1 160,90 | 1 343,59 | 1 200 |
| Joël, D−1, résident | 1 043,59 | 1 043,59 | 1 160,90 | 1 200 | 1 200 |
| Même Joël, un trimestre résiduel reconnu | 1 043,59 | 1 343,59 | 1 160,90 | 1 343,59 | 1 200 |
| D−2 avec un trimestre, ou D−1 avec doublon | 1 043,59 | 1 043,59 | 1 160,90 | 1 200 | 1 200 |
| D−9 avec neuf demandés, huit admis | 1 043,59 | 1 043,59 | 1 160,90 | 1 200 | 1 200 |
| Anna, D, départ durable à l’étranger | 900 | 1 200 | 900 | 1 200 | 900 |
| Joël, D−1, même départ | 900 | 900 | 900 | 900 | 900 |
| Anna résidente, sans demande d’ASPA | 900 | 1 200 | 1 125 | 1 200 | 1 200 |

La résidence change aussi le **droit de référence**. Comparer les deux dernières lignes concernant Anna hors ASPA pour isoler l’effet propre de la résidence. À durée identique, varier seulement le taux plein retire A si le taux manque, cas logique de contrôle sans affirmer qu’un tel dossier existe pour ce profil. À taux plein identique, 119 puis 120 cotisés peuvent changer la majoration de base et donc P, même si D est déjà atteint. Déplacer D de quatre trimestres, comme dans la réforme de l’âge, admettrait aussi Joël à D−2 si cette définition était reprise. Ne pas attribuer ce résultat au soin.

**Lever la convention de pension constante.** Si une correction porte P de 900 à 920, l’ASPA de la personne seule baisse de 143,59 à 123,59. B ne bouge pas. À durée complète A passe de 300 à 280, réduisant même les ressources finales de 20. Si le trimestre ouvre simultanément A, comparer 280 à zéro. Cette inversion est une objection sérieuse au cumul A. En intégrant A dans l’ASPA, Anna avec P de 900 atteindrait 1 200, dont 300 de supplément et aucune ASPA. Le gain public à déduire serait alors 143,59 seulement si l’aide était réellement servie. Ce serait un autre texte.

## 2. Le revenu du conjoint puis son partage

Chaque cellule donne **Anna / partenaire / ménage**. Seul le revenu du conjoint change à la deuxième ligne. À la troisième, il vire librement 300 € à Anna. Cette somme circule après liquidation et ne crée aucune ressource nouvelle. La dernière ligne reprend la première avec Anna seule demandeuse de l’ASPA, les deux demandant le nouveau droit.

| Paramètre | Avant | A et C | B | F |
|---|---|---|---|---|
| 500, sans partage | 1 010,09 / 610,09 / 1 620,18 | 1 310,09 / 610,09 / 1 920,18 | 1 152,52 / 1 052,52 / 2 205,04 | 1 125 / 725 / 1 850 |
| 2 000, sans partage | 900 / 2 000 / 2 900 | 1 200 / 2 000 / 3 200 | 1 125 / 2 000 / 3 125 | 900 / 2 000 / 2 900 |
| 2 000, partage de 300 | 1 200 / 1 700 / 2 900 | 1 500 / 1 700 / 3 200 | 1 425 / 1 700 / 3 125 | 1 200 / 1 700 / 2 900 |
| 500, un titulaire ASPA | 1 120,18 / 500 / 1 620,18 | 1 420,18 / 500 / 1 920,18 | 1 180,05 / 1 025 / 2 205,05 | 1 235,09 / 614,91 / 1 850 |

**La dépendance ne disparaît pas.** Le conjoint mieux payé fait perdre à Anna 110,09 d’ASPA. B augmente de 142,43 à 225, ce qui ne rend que les trois quarts de la perte. Au total elle perd 27,52. L’écart d’un centime entre les deux foyers modestes sous B vient des arrondis par bénéficiaire. Si le partenaire contrôle le compte et prend les 225, Anna n’a toujours que 900 à sa main, le foyer conserve 3 125. Mesurer l’accès et proposer un canal confidentiel. Si le compte entier est confisqué, même les 900 ne sont plus garantis en pratique.

**Tester l’absorption dans les deux sens.** Pour P de 1 100 et 600, A ajoute 100. Le complément familial qui aurait valu 150 passe à 50. C conserve 1 850, mais verse au total 1 225 et 625 contre 1 175 et 675 sous F. Le premier étage est entièrement absorbé dans le total. Pour 1 100 et 700, le besoin familial de 50 est intégralement supprimé par A, le couple atteint 1 900. Le gain sur F est de 50. Pour 900 et 2 000, A subsiste entièrement. Calculer F en premier puis ajouter A sans régularisation donnerait 1 950 dans le premier exemple, soit 100 de double couverture. En ordre inverse avec régularisation, le total reste `max(H + somme(A), seuil)`. La répartition doit aussi être recalculée.

**Autre cumul.** Seule avec 900 et l’ASPA, Anna recevrait 300 de A et 117,31 de B si l’on additionnait deux simulations isolées. Si A entre d’abord dans R, B tombe à zéro. Si B entre d’abord dans la pension de calcul de A, A résiduel devient 182,69. Le total est identique dans ces deux ordres corrigés pour Anna, pas les titres ni l’exportabilité. Avec Joël sans carrière, la première somme disparaît. Ni combinaison n’est autorisée dans les comptes.

## 3. À quoi renonce-t-on en priorité ?

**[Estimation ordre de grandeur]** Exercice marginal fictif repris du [pilote](../pilote/retraites31b/bilan.md). Maintenir même prélèvement initial, mêmes droits servis, réserve inaccessible, administration déjà payée, publics disjoints et aucune interaction. Supposer des lots indivisibles, juridiquement prêts, sur crédits libres. En année 5 les droits additionnels ont chacun un prix de 0,12 Md€ annuels. Ce sont des extensions du barème ou du public avant vote, jamais des dossiers admis qu’on laisserait impayés.

| Arbitrage à la même date | 0,12 Md€ libres, priorité B | 0,24 Md€ libres | Qui paie ensuite ? |
|---|---|---|---|
| 100 000 compléments de 100 € × 12 contre 25 000 aidants gagnant trois mois à 1 600 € | Servir les compléments. Les aidants attendent, certains manqueront définitivement leur départ avancé. Inverser le vote leur donne ces mois en laissant les retraités sans supplément. | Les deux sont finançables sur l’année. Aucun motif de rang pour reporter les soins. | Les contribuables financent les deux si les recettes se renouvellent. Le complément dure avec la personne, les trois mois avec chaque nouvelle cohorte. Vérifier les interactions de durée et les cotisations perdues avant une vraie décision. |
| Même supplément contre 0,1 point de cotisation salariale sur 120 Md€ de paie fictive | Les actifs renoncent au gain immédiat, 30 € par an pour 30 000 € de paie éligible. À rang inverse, ils gagnent, les faibles revenus à la retraite attendent. | Les deux peuvent être votés si le régime est compensé durablement. | La caisse perd 0,12 de recettes chaque année à paie stable. L’État la compense, transfert interne à éliminer en consolidation. Les actifs imposés peuvent payer plus que leur gain. |

A donnerait le même rang à un public différent. C tranche l’ordre **interne** et laisse le vote externe ouvert. Si la recette est juridiquement affectée à une seule mesure, si un trimestre est dû ou si les deux extensions sont déjà financées, ce conflit disparaît. Une économie annuelle identique ne garantit aucune égalité en valeur actualisée. Pour protéger la même génération dix ans, comparer chaque année survivants × complément, flux d’entrants × mois réellement gagnés et nouvelle paie × taux. L’indexation, les décès et le retour à l’emploi manquent. Aucune actualisation fictive.

## 4. Contrôles de frontière

**Décote.** À 65 ans, une personne vivant avec un conjoint aisé n’a pas encore de pension sans décote et gagne 800 € nets d’activité, sans ASPA. Le projet B ne lui impose pas de liquider à perte. Elle reçoit 300 € et dispose de 1 100 €. Si elle quitte cet emploi et a déjà demandé une pension à taux plein devenue exigible mais non payée, R provisoire de zéro donne 900 €. Un rappel de pension de 800 pour le même mois ramène le complément dû à 300. L’indu de 600 doit être notifié et étalé. Garder la pension non demandée alors qu’elle est exigible à taux plein déclenche l’examen du refus prévu au dossier. Les personnes sans historique reconnu exigent un accès distinct.

**Comparer avec F après financement.** Sur le couple à 900 et 2 000, supposons pour le seul test un IR initial commun de 1 000 € par an, charge supplémentaire inchangée de 170 € dans les deux votes. Le foyer gagne 2 530 € annuels sous B et perd 170 € sous F. Pour les deux pensions de 900 et 500 sans IR, les gains mensuels sont 584,86 et 229,82. F consomme moins à barème donné. À enveloppe nationale égale, il pourrait relever son seuil pour les plus pauvres. Il manque la distribution conjointe pour quantifier ce relèvement ou prétendre à une supériorité distributive. L’attribution du prélèvement à chacun reste inconnue.

**Centimes.** La convention de simulation donne l’éventuel centime indivisible au premier titulaire, avant calcul des droits individuels. Une répartition réelle doit reprendre le montant effectivement payé par la caisse. Les sommes présentées ne reconstituent pas les différences entre barèmes annuels et douzièmes arrondis.

## 5. Après jury · Même argent public, même impôt, deux couples

**[Estimation ordre de grandeur]** Reprendre ensemble les couples à 900 + 500 et 900 + 2 000, deux titulaires potentiels, sans autre prestation nouvelle. Le premier ne paie aucun IR, le second paie 1 000 € par an avant réforme et 1 170 après, par convention entièrement supportés par le second conjoint. Comparer les prestations seules, gestion identique. B coûte 584,86 + 225 = 809,86 € par mois pour ces deux foyers. Fixer pour ce seul test la cible de F à 1 620,18 + 809,86 = 2 430,04 €. Elle reste sous 2 900, donc tout le crédit va au premier couple, par moitié. Ces deux ménages illustrent la distribution à dépense identique, sans prétendre financer la mesure à eux seuls.

| Par personne, après impôt | Sans partage, Anna / partenaire | Si partage égal, chacun |
|---|---:|---:|
| Couple à 900 + 500, B | 1 152,52 / 1 052,52 | 1 102,52 |
| Même couple, F | 1 415,02 / 1 015,02 | 1 215,02 |
| Couple à 900 + 2 000, B | 1 125 / 1 902,50 | 1 513,75 |
| Même couple, F | 900 / 1 902,50 | 1 401,25 |

**Ce que cet essai départage.** Sans partage, le revenu individuel le plus faible des quatre passe de 900 sous F à 1 052,52 sous B. En partage égal, le minimum passe de 1 215,02 sous F à 1 102,52 sous B. Dans le couple modeste, celui qui a la pension la plus faible gagne 37,50 avec B sans partage alors que son foyer perd 225. Le classement s’inverse avec l’accès réel à l’argent. Si le conjoint s’approprie le versement, la garantie de contrôle disparaît. Il faut donc enquêter séparément auprès de chaque personne, sans déduire le partage des comptes bancaires.

L’[Insee, 2012, enquête Emploi du temps 2010](https://www.insee.fr/fr/statistiques/1281044) distingue mise en commun et concertation sur les dépenses. Dans les couples étudiés avec un actif et un retraité, 77 % déclaraient tout mettre en commun. L’enquête requiert au moins un actif. Elle ne donne ni la fréquence de partage intégral pour nos deux retraités ni un taux de confiscation. Ces cas restent des expériences de pensée. Leur chiffrage figure sous `enveloppe_egale` dans le JSON.
