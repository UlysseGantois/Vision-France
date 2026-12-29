# Le prix de l’autonomie personnelle

**[Estimation ordre de grandeur]** France, écart annuel aux droits existants en 2032, cinquième année à partir de 2028, Md€ constants 2026 avant intérêts. Confiance faible. [Formules exécutables](calcul.py) · [Entrées, sorties et cas](resultats.json) · [Règles](dossier.md) · [Comparaison des historiques](impact.md).

**Le résultat utilisable pour décider est un seuil.** À 300 € par mois en moyenne, une majoration de 17 % de l’impôt net positif couvre environ 24,43 % d’éligibles parmi les 65 ans et plus du scénario central si tous demandent. Ce seuil direct suppose l’impôt initial inchangé. Si la contraction de base réduit aussi l’IR existant, le seuil tombe à **16,86 % à 17 % de majoration** et remonte à **24,05 % à 22 %**. La part réelle est inconnue. La différence entre 23 et 25 % pourrait suffire à renverser le vote. Le solde public complet demeure indéterminé.

## Ce qui a été mesuré

* [Insee, 13 janvier 2026, population par âge](https://www.insee.fr/fr/statistiques/2381474). 3,992 + 3,661 + 7,686 = **15,339 millions** de résidents de 65 ans ou plus. Somme de classes arrondies. Elle comprend les personnes sans pension ainsi que celles encore en emploi. Le champ France inclut Mayotte. Le projet y testerait le même complément après l’allocation locale, sous adaptation juridique.
* [Cour des comptes, mai 2026, chapitre IX, p. 294, note 429](https://www.ccomptes.fr/sites/default/files/2026-05/20260527-RALFSS-2026-9-Petites-pensions-de-retraite.pdf#page=6). Fin 2020, en ajoutant les réversions, le rapport situe à **35 %** la part sous 1 200 € sur son champ de retraités résidents, 5,6 millions de personnes. [DREES, édition 2026, fiche 5, p. 62-63](https://www.drees.solidarites-sante.gouv.fr/sites/default/files/2026-10/Les%20retrait%C3%A9s%20et%20les%20retraites%20-%20%C3%89dition%202026_0.pdf#page=62) observe en 2020, sous ou à 1 000 € bruts de droit direct, 34 % des résidents retraités, 49 % des femmes et 15 % des hommes. Les seuils de 2020 sont nominaux. Ces deux repères signalent la taille du risque et son asymétrie. Aucun ne donne la distribution de R en 2032. Les autres revenus, les revalorisations et l’ASPA réduisent les écarts à cible fixe, l’inclusion de personnes sans pension peut les creuser. Ne jamais additionner ces populations.
* [DGFiP Statistiques 53, novembre 2026, p. 1 et tableau 4](https://www.impots.gouv.fr/sites/default/files/media/9_statistiques/0_etudes_et_stats/0_publications/dgfip_statistiques/2026/num53_11/dgfip_stat_53_ir_2025.pdf). Impôt net des revenus 2025 après réductions et crédits, estimation provisoire **92,6 Md€ courants**, 20,1 millions de foyers imposés. Les 10 % du haut du revenu fiscal de référence par part représentent 73 % de l’impôt net. Le total inclut les restitutions. La somme des seules cotisations positives est au moins aussi grande au même millésime. Employer 92,6 comme proxy raboté ne garantit aucun plancher en 2032. Ne pas appliquer mécaniquement les 73 % à la surtaxe.

## Construction des trois tests

Chaque colonne est une hypothèse explicite de dimensionnement, sans probabilité. « Central » est un devis conditionnel. Les valeurs 15/23/34 % explorent un champ ramené à environ deux cinquièmes, deux tiers ou presque toute la fréquence de 35 % observée sur un autre champ. Il n’existe ici ni conversion statistique ni borne extrême démontrée. Les moyennes de R correspondent par exemple à des mélanges de personnes à 400 et 1 000 € avec respectivement 13⅓, 33⅓ et 60 % dans le premier groupe. Ce sont des compositions d’essai, pas des effectifs constatés. La linéarité sous 1 200 permet de travailler sur la moyenne **des payés**. Une sélection par taille de l’écart impose de la modifier avec le recours.

| Paramètre de calcul | Dépense min | Central | Dépense max |
|---|---:|---:|---:|
| Stock 2026 × multiplicateur démographique de test | ×1 | ×1,07 | ×1,14 |
| Fraction remplissant toutes les conditions | 15 % | 23 % | 34 % |
| Fraction effectivement servie, équivalents année pleine | 65 % | 85 % | 100 % |
| Millions servis | 1,496 | 3,209 | 5,945 |
| R moyen mensuel avant complément, € 2026 | 920 | 800 | 640 |
| Unité mensuelle = 0,75 × (1 200 − R) | 210 | 300 | 420 |
| Minutes annuelles par éligible, accueil et contrôle compris | 30 | 60 | 120 |
| Coût complet horaire proposé en € | 40 | 50 | 60 |
| Équipes de développement durable × M€/an | 10 × 0,5 | 20 × 1 | 40 × 1,5 |

Les stocks testent stabilité et deux rythmes d’augmentation. Le recours va d’une démarche difficile à une couverture intégrale, sans importer une fréquence anglaise ou celle des seuls isolés de 2016. Les moyens correspondent à des **enveloppes de service proposées** à éprouver, sans prix de marché avéré. Au centre, 3,775 millions d’heures comprennent instruction, médiation, sollicitations sans droit, recours et travail fiscal additionnel. Une heure par éligible en moyenne peut être très insuffisante. Suivre heures réellement consommées et files par pays de carrière. Développement d’actifs logiciels réutilisables seul en investissement, entretien courant en gestion. Si les développements ne sont pas immobilisables, les reclasser sans changer le total. Deux campagnes initiales au même format coûteraient 0,010 / 0,040 / 0,120 Md€ cumulés en amont, hors année 5. Les moyens de formation et reprises d’historiques restent à deviser séparément avant engagement.

| Écart aux droits existants, Md€/an | Min | Central | Max |
|---|---:|---:|---:|
| Transferts bruts = millions servis × unité × 12 / 1 000 | 3,769 | 11,551 | 29,965 |
| Prestations remplacées, économies certaines | 0 | 0 | 0 |
| Interaction mécanique si neutralisations votées | 0 | 0 | 0 |
| Fonctionnement = millions éligibles × heures × prix / 1 000 | 0,046 | 0,189 | 0,713 |
| Investissement annuel | 0,005 | 0,020 | 0,060 |
| **Dépense directe nette avant financement** | **3,820** | **11,760** | **30,738** |
| Recettes, triées indépendamment | 12,043 | 14,656 | 15,742 |
| **Solde direct, recettes moins dépenses aux bornes croisées** | **−18,696** | **+2,896** | **+11,922** |

Le JSON apparie dépenses basses aux recettes hautes et inversement. Sa matrice donne les neuf croisements. Aucune économie de pension, d’aide au logement, d’emploi ou de succession. Les revenus déjà servis, y compris réversions et part individuelle de minimum vieillesse, réduisent l’écart **avant** application du taux. Les soustraire une seconde fois serait une fausse économie.

## Qui paie, même si tout le monde demande ?

Le Parlement voterait une majoration de **17 % du montant positif d’IR** du foyer après réductions et crédits, avant imputation des acomptes, sans taxation du nouveau complément et sans minorer les restitutions. Impôt nul ou négatif, zéro. Pour 1 000 / 5 000 / 20 000 € d’impôt, effort annuel de 170 / 850 / 3 400 €. Un couple touchant 225 € par mois mais acquittant 20 000 € d’impôt perdrait 700 € par an en consolidé. La personne peut gagner en pouvoir de décision tandis que le ménage perd. Incidence réelle à vérifier entre conjoints. Employeurs sans charge directe, actifs et retraités imposés contributeurs. Jeunes foyers susceptibles de payer bien avant de pouvoir recevoir. Remplacer par un prélèvement salarial concentrerait l’effort sur les actifs. À assiette fictive de 1 000 Md€, il faudrait 1,38 point pour couvrir 13,798 Md€ avant réaction. Aucune telle assiette disponible n’est présumée.

Convention de translation volontairement prudente, aucune hausse nominale des 92,6 de 2025 portée au crédit du projet. En euros constants de test, rapport entre base future et ce repère = 0,90 / 0,98 / 1,00 avant réactions, puis rétention de 85 / 95 / 100 % après différés, arbitrages de déclaration et recouvrement. Ces facteurs incluent le changement de millésime et, pour le premier, l’incertitude de périmètre et de déflation. Ce ne sont ni un déflateur constaté ni des élasticités estimées. Recettes = 92,6 × facteurs × 17 %. Contrôler sur fichiers fiscaux le traitement des revenus étrangers, plafonnements, crédits remboursables et contributions temporaires. Toute perte d’IR initial induite par la réforme doit aussi être soustraite au bouclage, au-delà de la seule contraction de l’assiette du supplément. Par exemple une perte effective de 5 % sur 90,748 Md€ coûterait encore 4,537 Md€ et inverserait le signe central.

À paramètres centraux, le point mort direct est à 13,64 % de majoration, **16,01 % à plein recours**. Avec 15 %, il manque alors 0,867 Md€. Avec 17 %, il reste 0,857 Md€ sur 13,798 de dépenses. Aucune marge n’est réaffectée avant observation. Une moyenne R de 640 € seule fait passer le solde à −1,725 Md€, une part éligible de 34 % seule à −2,719. Couvrir tout l’écart au lieu des trois quarts donne −0,955. En stress cumulé, il faudrait mécaniquement 43,39 % de majoration à comportement inchangé, hypothèse peu crédible. Refuser l’ouverture sans nouveau vote de financement. Une fois ouvert, assurer les créances et présenter les crédits rectificatifs, sans reporter la facture sur les files d’attente.

## Ce qui manque au coût public complet

Garder trois groupes disjoints à l’entrée. Pour les déjà payés à l’ASPA, R contient la part servie. Pour les éligibles sans demande, R n’en contient aucune. Pour les autres, y compris les personnes sans pension française, le droit personnel est instruit directement. Les effectifs croisés avec les autres revenus et le recours au nouveau droit sont inconnus. Le scénario agrège ces trois groupes sous une moyenne conditionnelle, sans leur attribuer de parts fictives.

**Interaction comportementale.** Si l’accueil fait entrer 100 000 non-recourants fictifs à 200 € par mois d’ASPA tous déjà payés au nouveau droit et le restant, et si chacun reste sous la cible, la branche vieillesse verse 240 M€ de plus et l’État 180 M€ de moins. Coût consolidé +60 M€ avant récupération successorale. Inversement, des renoncements motivés par la succession peuvent accroître le complément et réduire la protection totale. Chiffrer le stock non récupérable et les successions futures par année de décès. N’inscrire aucune récupération comme recette nouvelle.

Avant dépôt, apparier sous habilitation échantillon interrégimes, fiscalité individuelle et commune, pensions étrangères, prestations, non-pensionnés et résidence. Reconstituer mensuellement le droit antérieur puis les deux branches avec et sans démarche. Mesurer les restes à payer, entrées et décès, isoler le supplément d’activité ou son retrait, la perte éventuelle de prélèvements existants et l’incidence des changements de résidence. Publier intervalles par sexe, génération, décile de ménage, territoire et durée. Contrôler hors échantillon les dispersions et les refus, puis faire certifier par une équipe distincte.

Identité de rapprochement à périmètre et période fixes, en sus du coût direct déjà simulé à R inchangé. Ajouter la variation des aides et du complément induite par les changements de recours, les coûts de transition encore dus et les pertes d’impôts existants. Retrancher uniquement les récupérations additionnelles encaissées. Si R intègre déjà les nouveaux recours, ne pas reprendre leur effet sur le complément. L’exportation éventuelle suppose une autre population et une nouvelle simulation. Aucune hypothèse de croissance, de baisse du chômage ou d’auto-financement ne ferme le solde.

## Décision de financement sous risque fiscal

La recette directe du tableau distingue l’encaissement nouveau de ce que perdrait le fisc sur l’impôt existant. **Ne pas voter sur le seul excédent apparent de 2,896.** Le test `test_erosion_ir` impute par prudence toute la fraction non retenue à une véritable baisse d’impôt initial, au lieu d’un simple défaut de collecte de la majoration. Soit S = 92,6 × facteur de base et r = rétention. Recette différentielle = S × r × taux − S × (1 − r). Le second terme frappe l’ancien impôt, le premier le supplément. Ne jamais le déduire deux fois.

| Scénario de dépense | Bas | Central | Haut |
|---|---:|---:|---:|
| Perte possible sur ancien IR | 0 | 4,537 | 12,501 |
| Recette différentielle à 17 % | 15,742 | 10,118 | −0,458 |
| Solde après cette perte | +11,922 | −1,642 | −31,197 |
| Solde à recours intégral, 17 % | +9,893 | −3,680 | −31,197 |
| Solde à recours intégral, **22 %** | +14,523 | +0,630 | −27,655 |

**Recommandation pour l’instruction fiscale**. Confronter au barème de départ à 17 % un taux de 22 %, premier entier au-dessus du seuil central de 21,27 % dans ce test à plein recours. Sur 1 000 € d’IR, 220 € supplémentaires, sur 20 000 €, 4 400 €. Le changement de taux peut lui-même modifier la rétention. Le second scénario à comportement fixé ne démontre donc pas que le prélèvement suffira. Plutôt que de parier sur des absences de demande, fixer la clause de lancement sur le plein recours et sur une estimation indépendante des pertes de recettes. Ni 17 ni 22 % n’est une décision acquise. Si le prélèvement nécessaire est refusé, ne pas ouvrir la prestation. Ne pas imputer la différence aux programmes nationaux.

**Après jury, fragilité à un point près.** Sous les hypothèses centrales à plein recours et à 22 %, abaisser la rétention de 95 à 94 % fait perdre 90,748 × 1,22 × 0,01 = 1,107 Md€. Le solde passe de +0,630 à **−0,477 Md€**. Ce test figure sous `solde_plein22_retention94`. Il interdit de considérer le taux renforcé comme une garantie de financement.
