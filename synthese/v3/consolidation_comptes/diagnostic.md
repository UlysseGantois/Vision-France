# D’où viennent les écarts entre dossiers et comptes civils ?

**31 décembre 2026 · [Estimation ordre de grandeur] · 72 choix examinés.** Sur 65 échéanciers comparables, le besoin cumulé de la simulation est inférieur dans 41 cas, supérieur dans 6, identique dans 16 et compatible avec les arrondis dans 2. Sept choix ne donnent qu’un point commun exploitable. Les huit premiers cas, 11 et 13, ont bien le même signe. **Le passage à des profils de coalition contribue aux écarts, sans fournir une explication unique.** Il existe aussi des fonds transitoires dégressifs, des recettes avancées ou retardées, des décalages de première année et des exceptions calculées par cohorte.

[72 rapprochements, rangs, lignes des dossiers et motifs de coalition](choix.csv) · [360 lignes annuelles](annuites.csv) · [Pont historique des huit choix](origine.csv) · [Calcul](echeanciers.py) · [Pièces avant engagement](engagements.md)

## Lire les chiffres

Les valeurs sont des Md€ constants 2026, flux directs centraux additionnels des administrations publiques françaises, hors intérêts nationaux, opérations financières, retours de croissance, vote supplémentaire et financement résiduel. Besoin = dépenses − ressources. Les dépenses civiles regroupent fonctionnement, investissement et transferts avant économies. Ajouter aux recettes les pertes déjà négatives et les économies positives. Le besoin est l’opposé de la marge directe. **Écart = besoin civil − besoin du dossier** sur les mêmes exercices. Un écart négatif ne garantit aucune économie exécutable. Le remplacement à titre de test du calendrier civil par celui du dossier changerait le besoin du signe opposé, toutes choses égales par ailleurs. Les programmes sont alternatifs.

Chaque clé relie un choix des [scénarios](../../scenarios-globaux.json) aux champs `depenses_civiles` et `assiettes` du [modèle](../../modele-macro.json). La comparaison suit l’identifiant de variante, puis son rang vérifié dans le manifeste et le tableau du dossier. Les lignes F/I/T et les assiettes multipliées par leurs profils retrouvent les vingt marges directes annuelles. Les corrections de la [ventilation](../../ventilation-programmes.json) sont déjà intégrées. Les opérations hors demande restent dans le direct si elles y figurent. Les colonnes D et R du dossier restent vides quand on lit seulement un solde. Les reclassements symétriques peuvent déplacer D et R sans changer leur différence. Une cellule vide n’est jamais imputée à zéro.

| Comparaison par choix | Moindre | Supérieur | Nul | Arrondi | Indéterminé |
|---|---:|---:|---:|---:|---:|
| 2028–2032 complets | 37 | 5 | 16 | 2 | 0 |
| 2028–2031 communs | 4 | 1 | 0 | 0 | 0 |
| Point isolé 2031 ou 2032 | 0 | 0 | 0 | 0 | 7 |
| Hors 11 et 13, toutes fenêtres | 33 | 6 | 16 | 2 | 7 |

Il y a **320 comparaisons annuelles** sur ces 65 choix. En isolant les dix annuités des deux séries arrondies du 04, il reste 145 écarts négatifs, 48 positifs et 117 nuls à la précision de calcul. Le contrôle arrondit les produits des profils à huit décimales comme les sorties du moteur, ce qui élimine de faux écarts de l’ordre de 10⁻¹⁵ sur 06 et 12. Il conserve les écarts bruts aux tables du 04, dont les annuités et le cumul ont été arrondis séparément au millième. Les sept points isolés portent le nombre de points lisibles à 327. Les 33 autres lignes conservent les montants civils seuls.

## 11 · Pourquoi P3 passe d’un besoin à une capacité de financement

Le [dossier 11](../../../themes/11-drogues-addictions/dossier.md#L464) donne les dépenses finales de trois administrations et les recettes de deux, en M€ divisés ici par 1 000, compensations internes éliminées. Les dossiers couvrent 2027–2031, les simulations 2028–2032. Le dernier écart de chaque ligne reproduit le constat initial en ajoutant au cumul commun le besoin civil 2032 et en retranchant le besoin sectoriel 2027.

| Choix | Δ dépenses commun | Δ ressources commun | Δ besoin commun | Civil 2032 | Dossier 2027 | Δ cinq ans décalés |
|---|---:|---:|---:|---:|---:|---:|
| P1 V3 | −0,7020 | −0,0960 | −0,6060 | 0,429 | 0,033 | −0,2100 |
| P2 V1 | −0,5556 | +0,0590 | −0,6146 | 0,588 | 0,172 | −0,1986 |
| P3 V2 | −2,7033 | −1,4370 | −1,2663 | −0,103 | 0,437 | −1,8063 |
| P4 V4 | −1,3512 | −0,7200 | −0,6312 | −0,206 | 0,186 | −1,0232 |

- **P1.** Les charges du dossier progressent par cinquièmes de 0,465. La simulation retarde les équipements et la préparation. Elle applique les cinquièmes au produit net de 0,036. Dans le dossier les jeux rapportent déjà 0,060 par an, la perte de 0,024 d’amendes commence en 2029. Aucun des deux comptes ne finance la période par des ventes de cannabis.
- **P2.** Le dossier ouvre immédiatement 0,040 d’examen par an, date les parcours et inscrit la perte annuelle de 0,030 d’amendes avant les paiements et confiscations progressifs. La simulation échelonne les contrôles et applique les cinquièmes à la perte finale nette de 0,015. Elle porte ainsi −0,030 de ressources sur quatre ans contre −0,089. Dater les contrôles effectivement armés, les parcours et chaque droit.
- **P3.** Le [fonds de reconversion](../../../themes/11-drogues-addictions/dossier.md#L323) coûte 0,60 + 0,60 + 0,40 + 0,20 = 1,80 sur les dates communes. La ligne de transferts civile vaut 0,010 + 0,040 + 0,100 + 0,164 = 0,314. **−1,486** de différence sur cette ligne et −1,2173 sur le reste des dépenses. Les ressources moindres compensent 1,437. Le dossier fait monter les boissons, modélise le tabac par année, ouvre les jeux dès 2027 et retire les amendes en 2031. Le profil civil applique les cinquièmes à 1,549 net. Le besoin commun passe de +0,754 à −0,5123. Sur les fenêtres décalées, +1,191 devient −0,6153. D069 et les droits des bénéficiaires doivent départager les hypothèses avant de conclure à une omission.
- **P4.** Même contrôle sur le fonds viticole, 0,900 contre 0,198, soit −0,702. Le reste des dépenses explique −0,6492 et les ressources moindres compensent 0,720. Les jeux et amendes ont leurs dates propres comme en P1, le vin et la bière progressent par cinquièmes dans le dossier. Les clubs ne produisent aucune recette publique. Sur la seule année 2031, l’écart de besoin redevient positif en P3 (+0,0605) et P4 (+0,0390).

**Ce qui fait basculer le solde.** En P3, fonds et ressources ensemble changent le besoin de −1,486 + 1,437 = −0,049. Il resterait un besoin de +0,705. Les autres dépenses font franchir zéro. Le [compte V2](../../../themes/11-drogues-addictions/dossier.md#L243) applique aux soins, commissions, prévention, logement et équipements 40 + 60 + 80 + 100 %, soit 2,8 années pleines. Le fonctionnement passe de 1,096 × 2,8 = 3,0688 à 2,0167 (−1,0521), les investissements de 0,150 × 2,8 = 0,420 à 0,255 (−0,165). L’arrondi des administrations explique −0,0002 de plus. En P4, fonds et ressources augmentent ensemble le besoin de 0,018. Le [fonctionnement](../../../themes/11-drogues-addictions/dossier.md#L413) passe de 0,450 × 2,8 à 0,693 (−0,567) et les équipements de 0,060 × 2,8 à 0,0858 (−0,0822). L’imputation par service à l’intérieur de F reste inconnue.

**Décision à prendre.** Conserver les fonds dégressifs pour couvrir les premières sorties, ou limiter les admissions initiales et identifier ceux qui attendent. Vérifier si les premiers bénéficiaires ont déjà un droit, si les aides restent des paiements uniques et si le 13 couvre les mêmes projets. La comparaison assimile les transferts à ces fonds d’après les mécanismes et montants terminaux des manifestes. Le fichier civil n’identifie aucun bénéficiaire. Aucune indemnité manquante n’est établie.

## 13 · Même période, calendriers différents

Le [dossier 13](../../../themes/13-agriculture-alimentation/dossier.md#L156) distingue une provision 2027 de 0,010 par option hors comparaison. De 2028 à 2032, dépenses par cinquièmes, fiscalité à 0/25/50/75/100 %, avec exceptions explicites. Les colonnes suivantes montrent les écarts par nature après prise en compte de ces exceptions.

| Choix | Δ fonctionnement | Δ investissement | Δ transferts | Δ ressources | Δ besoin |
|---|---:|---:|---:|---:|---:|
| P1 V4 | +0,0375 | −0,2700 | +0,0520 | +0,0500 | −0,2305 |
| P2 V1 | +0,0423 | 0 | −0,7350 | −0,1000 | −0,5927 |
| P3 V2 corrigée | −0,0052 | −0,0420 | −0,2580 | +0,0168 | −0,3220 |
| P4 V3 | +0,0333 | −0,0300 | −0,3600 | +0,0750 | −0,4317 |

- **P1.** Les cuisines sont avancées à 40/80/100/100/100 % dans le dossier, soit 0,840 contre 0,570 en simulation. Les tarifs suivent les repas (0,225 × 3), la contribution les paliers fiscaux (0,100 × 2,5). Le profil civil applique trois années équivalentes aux deux. Exiger les dates de commande et la capacité existante avant de retenir les repas et tarifs.
- **P2.** Déclaration à blanc en 2028–2029 et première perception en 2030 à mi-rendement, puis 75 et 100 %. Le décalage enlève la seule tranche fiscale de 2029, soit 0,100. Les aides suivent ces mêmes paliers, 0,98 × 2,25 contre 0,98 × 3. Le conseil suit son propre profil. C’est une adaptation explicite sous D078, qui reporte aussi des aides aux exploitants.
- **P3.** La [ligne corrigée](../../../themes/13-agriculture-alimentation/dossier.md#L261) inclut déjà 0,150 de remplacement et le foncier rectifié. Écarter la ligne antérieure à 1,950 de dépenses et 0,162 de recettes. Le dossier donne 0,0216 × 2,5 + 80 000 hectares-années × 150 € / 10⁹ = 0,066 contre 0,0276 × 3 = 0,0828. Dès 2028, 0,00552 en simulation malgré un parc d’ouverture nul et une première fraction fiscale nulle au dossier. Rapprocher baux, achats et droits d’installation avant de retenir cette recette.
- **P4.** Le dossier attend 2029 pour le premier quart de la redevance. La simulation compte 0,030 dès 2028 et retarde les reconversions. Vérifier la première facturation du bassin et le calendrier des contrats sous D081. La compatibilité de D080 ne vaut pas autorisation de percevoir.

## Tester l’origine commune

Dans l’instantané Git `897c05f` du seul modèle, les huit mêmes variantes avaient des dépenses et des ressources proportionnelles par cinquièmes. Le modèle de `0d7b04e` contient déjà les huit nouveaux profils. Le [pont par exercice](origine.csv) calcule sur dates communes « modèle antérieur moins dossier actuel » puis « civil actuel moins modèle antérieur ». Ce repère intermédiaire mesure un changement de méthode et de ventilation, sans constituer une troisième référence.

| Clé | Premier écart | Changement ultérieur | Somme |
|---|---:|---:|---:|
| P1-11 | −0,2760 | −0,3300 | −0,6060 |
| P2-11 | −0,5590 | −0,0556 | −0,6146 |
| P3-11 | −0,9600 | −0,3063 | −1,2663 |
| P4-11 | −0,3880 | −0,2432 | −0,6312 |
| P1-13 | −0,2900 | +0,0595 | −0,2305 |
| P2-13 | −0,2000 | −0,3927 | −0,5927 |
| P3-13 | −0,0168 | −0,3052 | −0,3220 |
| P4-13 | −0,0750 | −0,3567 | −0,4317 |

Le premier écart existe déjà dans les huit cas. La modification suivante accroît même le besoin de P1-13. **Un changement de millésime seul est exclu**, car les écarts persistent sur dates communes et le 13 garde les mêmes dates. La seconde hypothèse, un étalement plus lent des dépenses avec recettes calculées à partir du régime final, explique une partie du signal. Sur les 72 choix, 47 des 58 lignes de ressources suivent les cinquièmes. En excluant les quatre montants centraux nuls, la proportion est de 43 sur 54 et, sur les seuls 65 choix comparables, de 36 sur 47. Plusieurs lignes peuvent servir un même choix. Sur 41 besoins inférieurs, 25 ont une dépense cumulée plus basse à ressources inchangées, 12 ont aussi un écart de ressources et 4 sont comparés sur le seul besoin. Trois des douze écarts de ressources reflètent la précision des bases du 18. Cinq besoins supérieurs tiennent à une dépense plus forte à ressources identiques. Pour le sixième, P2-05, la baisse des ressources l’emporte sur celle des dépenses.

Le test de sensibilité retire les huit choix de départ et les thèmes faisant intervenir un profil conventionnel reconstruit dans ce contrôle (01, 03, 07, 08, 14, 15, 18). Restent **13 moindres, 4 supérieurs, 11 nuls, 2 compatibles avec les arrondis et 6 indéterminés**. Cette exclusion vise les 27 choix comparables des sept thèmes nommés, y compris les paliers déduits d’un texte. D’autres séries utilisent également des formules explicites, notamment les quatre du 13. Les hypothèses de calendrier et de coalition sont liées entre thèmes. Un décompte de signes n’est ni une mesure de biais en euros ni une inférence causale. Il ne prouve aucune intention d’alléger les comptes.

## Qualification sur les 18 thèmes et repères complémentaires

Le [registre](choix.csv) localise les lignes de chaque dossier et reproduit le motif du profil et l’ajustement du choix. Sept adaptations ont un calendrier alternatif explicite à contrôler (P1-03, P4-03, P1-08, P2-13, P1-16, P4-16, P1-18). Pour les 40 autres écarts hors arrondis, l’ordre des opérations peut être motivé sans que les quotités annuelles soient réconciliées. Les conditions de coalition ne justifient pas automatiquement le montant. Hors 11 et 13, on compte 6 adaptations et 33 autres écarts. La distinction qualifie la précision du calendrier alternatif, sans présumer que le calendrier sectoriel doit l’emporter.

| Thème | Passage au besoin comparable et limite décisive |
|---|---|
| 01 | Illustration proportionnelle des flux centraux, hors principal et garanties. Le contrôle est conditionnel à cette convention. P3 dépasse le dossier de 0,180 malgré les mêmes ressources. Vérifier le calendrier du dividende et des investissements. |
| 02 | P2 retrouve la chronique en droits après SEC01, C3S et PEA en pertes, CIR en économie. Pour les trois autres, marchés, sites ou ateliers sont datés partiellement. Seul le point 2032 est repris. |
| 03 | Cinquièmes hors rappels V4, avec jours par promotion à 200 €. P1 diffère les contributions. En P4, 30 000 + 48 000 anciens à cinq jours donnent 390 000 jours en 2032 contre 600 000 financés. Justifier les 210 000 jours, soit 0,042 au même coût journalier hors frais fixes, par un autre vivier ou une autre durée avant d’envisager une correction. |
| 04 | Solde B.9 inversé. Pour P1, somme affichée 2,043, cumul publié 2,042, civil 2,04178. Pour P2, 0,272 publié contre 0,27207. Toutes leurs annuités sont à moins de 0,0005 des lignes publiées. P3 et P4 coïncident. |
| 05 | P2 compare 2028–2031, surtaxe temporaire et primes évitées datées au dossier, économies lissées après SEC02. Δ dépenses −0,3506 et Δ ressources −1,350. Les trois autres points 2031 ne suffisent pas à comparer les séries. Hors intérêts des offices de 0,018 pour P1. SEC03 Jeanbrun et SEC04 droits de mutation déplacent simultanément les deux colonnes. |
| 06 | Solde direct hors cotisations privées capitalisées et hors préparations de 2027. Les quatre séries concordent. |
| 07 | Sur 2028–2032, fractions de 30/60/100/100/100 %, stocks d’ouverture de 0,1/0,4/1/2/3 tranches exploitées après livraison en fin d’exercice, sans moyenne intra-annuelle. Déduire trois tranches d’exploitation du montant final avant d’appliquer le profil, puis ajouter le stock × coût de tranche. D au rythme central. Le civil échelonne les rentrées et marchés autrement. |
| 08 | Cinquièmes hors vagues ponctuelles non datées. En P1, migration des remboursements et contributions par paliers, Δ dépenses −16,225 et Δ recettes −11,948, soit −4,277. Aucune prime évitée ajoutée en recette. |
| 09 | Dépenses centrales, recettes nulles. Rapprocher la date de livraison des places et des sites avec les cohortes de recrutement. |
| 10 | Déploiement, installations comprises. Le civil aboutit aux annuités de croisière. L’écart 2032 de −0,0012 en P4 et −0,0024 en P2 correspond à l’installation ponctuelle. Vérifier les cohortes déjà équipées. |
| 12 | Profil primaire, économies nettes de transition. P1 exclut les 3,29 d’intérêts de régime. P3 n’ajoute pas les 4,20 de TVA publique neutralisés sur la demande. Les quatre séries coïncident. |
| 14 | Pour B, C et D, retirer les 10 % de 2027 et suivre les cinq paliers. P3 ouvre les corrections informatiques tôt (+0,1449 de besoin cumulé). A ne date que le parc, un point complet en 2032. |
| 15 | Dépenses du tableau et recettes progressives, provision 2027 de 0,001 exclue. Les premières dépenses sont plus lentes. P1 ne diffère que de −0,0001 en cumul, sensible à la précision des postes. |
| 16 | Cohortes, expertises préalables et scrutin unique, voie du Congrès en P1. Les calendriers de démarrage et le cumul divergent. Vérifier le paiement unique du scrutin avant prolongation. |
| 17 | Coûts nets déjà signés en besoin. Le dossier distingue charges fixes et arrivées, le civil fait progresser aussi des charges de démarrage. SEC05 réintègre les tutorats de P4 des deux côtés. |
| 18 | A, C et D par cinquièmes sur bases fiscales avant arrondi, réservations et concours corrigés inclus. En B, 0,30 × palier + 16 % de l’appel résiduel. Les intérêts européens du parc financé entrent dans la charge de l’Union. Son émission nette et son prélèvement direct réduisent l’appel aux budgets nationaux. Aucune émission n’est une recette française. Le prélèvement européen direct hors budget français reste séparé. La coalition P1 reporte les contributions en 2030. |

**Avant et après la fenêtre.** La colonne 2027 de [choix.csv](choix.csv) isole les besoins explicités ou calculables, dont, dans l’ordre P1 à P4, 0,05 / 0,05 / 0,10 / 0,15 pour le 06. Un blanc laisse la préparation ou le périmètre à documenter. Une valeur nulle peut correspondre à des moyens existants. La comparaison principale s’arrête en 2032. Le [prolongement A7](../../../scripts/arbitrages_macro.py#L55) repart du dernier compte agrégé et ne redéroule pas les 72 calendriers. La surtaxe de P2-05 est déjà nulle au terme et les installations ponctuelles du 10 sont déjà exclues du régime civil. En revanche, les fonds du 11 restent à 0,200 et 0,100 au terme civil, sans extinction individualisée dans la prolongation. Une absence de nouvelles promotions à compter de 2033 au lieu du maintien représenterait, conditionnellement, 5 × ces montants, soit 1 et 0,5 de dépenses en moins. La fin du tableau en 2031 ne prouve aucune extinction des créances. Pour [P1-16](../../../themes/16-institutions-decentralisation/dossier.md#L245), cinq fois 0,049 contre quatre × 0,024 + 0,049 avec un seul scrutin donneraient 0,100 de différence. Ces sensibilités ne modifient aucun chemin A7.

**Arbitrage proposé.** Demander en premier les droits de reconversion du 11, les dates de perception et de livraison du 13, le vivier du 03 et les contrats de migration du 08. Pour chaque changement de calendrier, faire viser les engagements déjà nés, le service différé, le rattrapage ou l’abandon et l’assiette réellement ouverte. Garder les montants de référence tant que le porteur n’a pas choisi.
