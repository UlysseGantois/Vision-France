# 03 — Défense et armées — Audit contradictoire des quatre variantes

*Note préparatoire à la rédaction du dossier final — 21 décembre 2026 — Horizon 2027–2037.*

## 1. Verdict général et corrections transversales

**Les quatre variantes présentent des philosophies défendables, mais aucune ne constitue encore une programmation militaire entièrement financée et exécutable.** A achète une capacité administrative sans démontrer son rendement stratégique. B finance la coordination sans identifier précisément les capacités nationales abandonnées. C repose sur une disponibilité professionnelle hypothétique. D équilibre son budget grâce à des économies immobilières sans assiette documentée.

La variante D présente une anomalie budgétaire bloquante. Les trois autres nécessitent principalement une consolidation des hypothèses de volume, de transition et de rendement fiscal.

*Périmètre documentaire — La lecture locale du dépôt étant bloquée, cet audit utilise les trois notes et la charte reproduites dans la commande. Les identifiants intersectoriels sont limités à ceux présents dans ces documents. Leur concordance exhaustive avec `taxonomy.json` reste à contrôler.*

### 1.1. Programmation militaire et phasage

La [loi n° 2026-791 du 16 août 2026, article 3](https://www.legifrance.gouv.fr/eli/loi/2026/8/16/ARMD2602476L/jo/texte) confirme les crédits de paiement actualisés, hors pensions, de 57,1 Md€ en 2026, 63,3 en 2027, 69,5 en 2028, 72,6 en 2029 et 75,7 en 2030. Le total légal atteint 435,7 Md€ sur 2024–2030. Les annuités affichées donnent 435,9 Md€ par addition, conséquence des arrondis explicitement signalés dans la loi.

**Correction arithmétique.** `[Estimation ordre de grandeur]` À inflation conventionnelle de 2 %, `75,7 / 1,02⁴ = 69,9351`, soit **69,94 Md€ 2026**, au lieu de 69,93. Cette reconduction en volume après 2030 demeure une convention. Elle pourrait sous-estimer les engagements industriels déjà contractés et la progression des coûts de maintenance.

La [Cour des comptes, décembre 2026](https://www.ccomptes.fr/sites/default/files/2026-11/20261201-note-thematique-Moyens-politique-de-Defense.pdf#page=17) constate 8,1 Md€ de charges reportées fin 2025. Toute programmation supplémentaire doit distinguer apurement des charges anciennes, crédits nouveaux et paiements liés aux autorisations d'engagement antérieures.

Le phasage proposé représente `10 % + 25 % + 50 % + 75 % = 160 %` d'une annuité avant 2031.

| Variante | Dépenses brutes cumulées 2027–2030 | Dépenses annuelles centrales dès 2031 |
|---|---:|---:|
| A | 2,88 | 1,80 |
| B | 1,44 | 0,90 |
| C | 0,72 | 0,45 |
| D | 1,44 | 0,90 |

`[Estimation ordre de grandeur]` Md€ constants 2026, dépenses brutes centrales multipliées par 1,6 pour le cumul. Ces suppléments doivent être explicitement intégrés aux lois de finances successives. Leur compatibilité avec les plans de recrutement et les commandes existantes reste indémontrée.

### 1.2. L'équilibre fiscal est construit par hypothèse

La [DGFiP, statistiques n° 53, novembre 2026](https://www.impots.gouv.fr/sites/default/files/media/9_statistiques/0_etudes_et_stats/0_publications/dgfip_statistiques/2026/num53_11/dgfip_stat_53_ir_2025.pdf) recense désormais 20,1 millions de foyers imposés et 92,6 Md€ d'impôt net sur les revenus 2025. Actualiser le repère de la note 03.

L'assiette pertinente est la somme des cotisations individuelles positives après avantages fiscaux, avant acomptes, diminuée des pertes de recouvrement et réactions comportementales. L'impôt net agrégé comprend des restitutions. La DGFiP inclut également certaines contributions spécifiques dont le traitement dans la majoration proposée doit être défini.

Les hypothèses de 80 / 90 / 100 Md€ restent utilisables comme simulations. Leur présentation comme assiette recouvrable nécessiterait une microsimulation détaillée, notamment sur les revenus mobiliers et les possibilités de décalage temporel.

La majoration accroît aussi la valeur marginale de certaines réductions fiscales pour les contribuables restant imposables. Son rendement dépend donc des politiques simultanées de `12-fiscalite-finances-publiques`.

En droit constitutionnel, conserver une appréciation cohérente des facultés contributives du foyer et contrôler les effets cumulés des prélèvements. La [décision n° 2012-662 DC du Conseil constitutionnel](https://www.legifrance.gouv.fr/cons/id/CONSTEXT000027147057) fournit un avertissement pertinent. La [CEDH, *Arnaud et autres c. France*, 2015](https://hudoc.echr.coe.int/app/conversion/docx/html/body?id=001-150301&library=ECHR) impose également d'éviter une charge individuelle excessive. Aucun élément disponible ne démontre une incompatibilité intrinsèque des taux proposés.

### 1.3. Déficit public, emprunts européens et engagements alliés

Trois corrections sont indispensables.

- **SEC 2010.** Les [chapitres 3](https://ec.europa.eu/eurostat/esa2010/chapter/view/3) et [20 d'Eurostat](https://ec.europa.eu/eurostat/esa2010/chapter/view/20/) distinguent entretien courant, amélioration durable, acquisition militaire et opération financière. Les travaux immobiliers doivent être ventilés selon leur nature économique. Un décalage entre paiement et livraison modifie la trésorerie et potentiellement la dette sans produire simultanément une dépense équivalente.
- **SAFE.** Le [Conseil de l'UE, 10 avril 2026](https://www.consilium.europa.eu/fr/press/press-releases/2026/04/10/safe-final-green-light-for-financial-assistance-to-czechia-and-france/) a approuvé pour la France un prêt maximal d'environ 15,09 Md€, comprenant un préfinancement d'environ 2,26 Md€. Le [règlement 2025/1106](https://eur-lex.europa.eu/eli/reg/2025/1106/oj/fra/pdf#page=11) limite la période d'approbation des versements au 31 décembre 2030. Vérifier les opérations déjà couvertes. Un emprunt procure de la liquidité, augmente la dette et entraîne des intérêts. Son principal ne constitue aucune recette budgétaire.
- **Clause dérogatoire.** La France demeure absente de la [liste des activations du Conseil, actualisée en novembre 2026](https://www.consilium.europa.eu/en/policies/national-escape-clause-for-defence-expenditure-nec/). La flexibilité maximale de 1,5 % du PIB jusqu'en 2028 exige une activation. Certaines recommandations autorisent des livraisons ultérieures sous conditions, comme celle concernant le [Danemark, juillet 2025](https://eur-lex.europa.eu/eli/C/2025/3963/oj/eng). Aucune marge française correspondante ne doit être inscrite.

Enfin, la [déclaration OTAN de La Haye, 2025](https://nato.int/en/about-us/official-texts-and-resources/official-texts/2025/06/25/the-hague-summit-declaration) distingue dépenses principales et résilience. Aucun tableau fourni ne permet d'établir la contribution exacte des variantes aux engagements de 2035.

## 2. Variante A — Autonomie de décision nationale

**Verdict — Cohérence stratégique plausible, rendement capacitaire insuffisamment démontré.**

### 2.1. Effets pervers et captation

Les intégrateurs historiques peuvent transformer les obligations documentaires en prestations propriétaires coûteuses, contrôler la certification des repreneurs et facturer plusieurs fois les mêmes connaissances. Les organismes de formation peuvent maximiser les inscriptions en privilégiant les qualifications faciles. Les ateliers publics risquent de reproduire des capacités privées sous-utilisées.

Le nombre de dossiers contrôlés mesure une activité administrative. Il ne garantit aucune capacité supplémentaire de décision indépendante.

### 2.2. Audit budgétaire

Les additions sont correctes. `[Estimation ordre de grandeur]` Fonctionnement central de `3 000 × 100 000 € + 30 000 × 10 000 € + 30 × 10 M€ = 0,90 Md€`, auquel s'ajoutent 0,90 Md€ immobiliers.

Trois assiettes manquent. Identifier les qualifications réellement supplémentaires, les ateliers exclus des programmations existantes et les droits de maintenance déjà acquis. Le ratio de dix parcours annuels par poste public créé exige une définition explicite des bénéficiaires industriels.

Les frais d'habilitation, l'équipement des ateliers, les systèmes informatiques et la maintenance des bâtiments successivement rénovés sont absents. Une même enveloppe annuelle ne peut absorber indéfiniment l'entretien d'un parc croissant.

### 2.3. Transposition étrangère

Le [National Audit Office britannique, Ajax, 2022](https://www.nao.org.uk/reports/the-ajax-programme/) documente des échéances manquées en 2020 puis 2021 malgré un contrat à prix ferme, avec des problèmes de bruit et de vibrations. Cet échec justifie des essais indépendants. Il ne démontre aucun rendement causal particulier de 3 000 recrutements français.

### 2.4. Droit national et européen

L'[article 346 TFUE](https://eur-lex.europa.eu/eli/treaty/tfeu_2012/art_346/oj/fra) exige une nécessité liée aux intérêts essentiels de sécurité. Une préférence nationale générale serait juridiquement fragile. La [directive 2009/81/CE, articles 22 et 23](https://eur-lex.europa.eu/eli/dir/2009/81/oj?locale=fr) offre des instruments relatifs à la confidentialité et à la sécurité d'approvisionnement.

Privilégier des obligations fonctionnelles vérifiables. Une reprise forcée de droits industriels préexistants exigerait un fondement distinct et une analyse patrimoniale. Encadrer contractuellement les nouveaux droits et rémunérer les licences nécessaires.

### 2.5. Exécution et acceptabilité

L'État risque de recruter chez ses propres fournisseurs, ralentissant les livraisons qu'il souhaite sécuriser. Les grands groupes résisteront à l'ouverture des données techniques. Les PME peuvent gagner des marchés tout en perdant leurs ingénieurs les plus expérimentés.

### 2.6. Angles morts intersectoriels

**Entrées** — `07-education-recherche` pour les formateurs et `14-numerique-ia` pour les outils de reprise. **Sorties** — concurrence avec `01-energie-climat` sur les compétences nucléaires et avec `02-industrie-souverainete` sur les spécialistes de production.

## 3. Variante B — Spécialisation alliée

**Verdict — Le sacrifice stratégique annoncé reste abstrait tant qu'aucune fonction nationale réellement mutualisée n'est désignée.**

### 3.1. Effets pervers et comportements stratégiques

Chaque partenaire peut conserver les activités industrielles rentables, transférer les charges de soutien et réserver ses capacités disponibles à ses propres forces pendant une crise. Une procédure arbitrale efficace après plusieurs mois peut être inutile pendant une indisponibilité immédiate.

Les consortiums dominants bénéficieront de marchés élargis et pourront imposer leurs référentiels aux fournisseurs plus petits.

### 3.2. Audit budgétaire

`[Estimation ordre de grandeur]` Les 0,90 Md€ centraux comprennent 0,54 de fonctionnement et 0,36 d'investissements. La migration représente `18 × 10 M€ = 0,18 Md€` annuels. Elle doit disparaître après la dernière cohorte identifiée.

À volumes constants, hors migration et sans charges nouvelles, la dépense récurrente deviendrait **0,576 / 0,720 / 0,864 Md€**. Cette économie éventuelle dépend de l'extinction effective des contrats transitoires.

La coexistence des anciens et nouveaux services, les indemnités de sortie et les adaptations immobilières restent sans devis. Une quote-part versée à un opérateur étranger exige également une qualification SEC précise selon la propriété économique et les prestations effectivement reçues.

### 3.3. Transposition étrangère

Les forces danoises documentent l'[arrivée des premiers F-35 en septembre 2023](https://www.forsvaret.dk/da/nyheder/2023/danmarks-f-35-er-landet/) et le [retrait des F-16 en janvier 2026](https://www.forsvaret.dk/da/nyheder/2026/efter-artiers-tro-tjeneste-f-16-takker-af/). Cette transition pluriannuelle démontre la nécessité d'une coexistence temporaire. Elle ne mesure aucune économie française de mutualisation. Les missions ultramarines et aéronavales françaises augmentent le coût d'une indisponibilité alliée.

### 3.4. Obstacles juridiques

L'[article 53 de la Constitution](https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000006527534/) impose une autorisation législative pour certains accords engageant les finances de l'État. Une signature gouvernementale peut donc être insuffisante.

L'[article 35](https://www.legifrance.gouv.fr/loda/id/JORFTEXT000000571356/2026-08-23) maintient l'information parlementaire sous trois jours après le début d'une intervention extérieure et l'autorisation de sa prolongation au-delà de quatre mois. Aucun accord de soutien ne doit contourner ces compétences.

Les exclusions de la directive 2009/81/CE, notamment son [article 13](https://eur-lex.europa.eu/legal-content/FR/TXT/PDF/?uri=CELEX%3A32009L0081#page=19), sont circonscrites. Le [règlement EDIP 2025/2643](https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX%3A32025R2643#page=27) prévoit une enveloppe initiale jusqu'en 2027. Aucun financement automatique de la maintenance ultérieure ne peut être retenu.

### 3.5. Exécution et acceptabilité

Les 1 800 postes de coordination restent sans décomposition par spécialité. Les salariés, élus locaux et sous-traitants des sites menacés disposent d'incitations puissantes pour maintenir une duplication permanente. Le contribuable paierait alors simultanément l'autonomie résiduelle et la mutualisation.

### 3.6. Angles morts intersectoriels

**Entrées** — `18-europe-politique-etrangere` pour les engagements réciproques. **Sorties** — besoins logistiques de `04-transports-mobilites`, reconversions dans `06-travail-retraites`, perte éventuelle de compétences dans `02-industrie-souverainete`.

## 4. Variante C — Réserve volontaire territoriale

**Verdict — Instrument mesurable et relativement réversible, dont l'efficacité dépend du coût supporté hors du budget militaire.**

### 4.1. Effets pervers

Les employeurs peuvent demander une indemnisation pour des absences déjà acceptées. Les unités peuvent requalifier des journées auparavant financées. Les volontaires les plus disponibles capteront les nouvelles possibilités, tandis que les métiers civils indispensables resteront sous-représentés.

### 4.2. Audit du chiffrage

Le [Sénat, avis budgétaire 2027, 2026](https://www.senat.fr/rap/a26-158-6/a26-158-6-syn.pdf#page=10) relève une baisse des crédits de réserve de 318,8 à 277,4 M€, malgré une hypothèse de 36 jours d'activité et une cible de 80 000 réservistes en 2030. Il faut reconstruire le tendanciel avant de promettre des journées additionnelles.

`[Estimation ordre de grandeur]` Sur `50 000 × 15 = 750 000` journées supplémentaires, seulement 250 000 remplacements sont financés. Le taux de couverture atteint un tiers. Les 500 000 journées restantes peuvent comprendre des jours non travaillés ou des absences absorbées sans remplacement. Leur coût professionnel demeure inconnu.

La solde et le remplacement correspondent à deux dépenses distinctes. En revanche, exclure tout remboursement d'un coût déjà pris en charge par une autre administration. Ajouter transport, hébergement, équipement, instruction et traitement des demandes.

### 4.3. Transposition étrangère

Le [rapport RH des forces suédoises, 2024, page 11](https://www.forsvarsmakten.se/globalassets/02-om-forsvarsmakten/myndighetsinformation/dokument/arsredovisningar/2024/forsvarsmaktens-arsredovisning-2024-bilaga-1-2-och-5.pdf#page=11) constate 2 532 recrutements et 2 403 fins de contrat, contre environ 1 700 sorties en 2023. Le manque de temps domine les motifs de départ. Le mécanisme est pertinent pour la France, mais l'effet d'une indemnité de remplacement sur la fidélisation reste à établir.

### 4.4. Droit du travail et aides publiques

Le [Code du travail, articles L.3142-89 et suivants](https://www.legifrance.gouv.fr/codes/section_lc/LEGITEXT000006072050/LEGISCTA000047919932/?anchor=LEGIARTI000047926123) prévoit dix jours ouvrés, avec limitation possible à cinq pour certaines entreprises de moins de cinquante salariés. Le [préavis supplétif est d'un mois](https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000054703435). Au-delà du droit applicable, le [Code de la défense, article L.4221-4](https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000006540370), encadre l'accord patronal et impose la motivation du refus sous quinze jours.

Les remboursements sélectifs aux entreprises doivent être examinés au regard des [articles 107](https://eur-lex.europa.eu/eli/treaty/tfeu_2016/art_107/oj?eliuri=eli%3Atreaty%3Atfeu_2016%3Aart_107%3Aoj&locale=fr) et [108 TFUE](https://eur-lex.europa.eu/legal-content/FR/TXT/?qid=1785118298904&uri=CELEX%3A12016E108). Vérifier avantage économique, sélectivité, incidence sur les échanges et régime d'exemption éventuel.

### 4.5. Exécution et acceptabilité

L'hôpital, les artisans et les petites entreprises peuvent manquer de remplaçants même intégralement indemnisés. Mille postes supplémentaires ne garantissent pas la disponibilité des médecins et instructeurs nécessaires. Les collègues non réservistes supporteront une partie de la charge.

### 4.6. Angles morts intersectoriels

**Entrées** — `06-travail-retraites` et `08-sante-autonomie`. **Sorties** — concurrence avec les réserves de `10-securite-maintien-ordre` et les personnels indispensables à `01-energie-climat`. Un même spécialiste ne peut être comptabilisé simultanément dans plusieurs dispositifs de crise.

## 5. Variante D — Continuité civile et militaire

**Verdict — Rejeter le solde central présenté tant que les suppressions immobilières ne sont pas individualisées.**

### 5.1. Effets pervers

Les collectivités peuvent rebaptiser des rénovations ordinaires en projets de résilience. Les opérateurs ont intérêt à retenir des indicateurs de continuité faciles à satisfaire. Les cabinets d'évaluation peuvent devenir les principaux bénéficiaires du dispositif.

### 5.2. Audit budgétaire et correction bloquante

Les cent campagnes d'évaluation coûtent autant que les cent prestations de continuité. Avec les 1 000 postes, l'évaluation et la maîtrise d'ouvrage absorbent un tiers de l'enveloppe centrale. Aucun comparatif ne justifie cette proportion.

Les suppressions annoncées représentent `25 × 10 M€ + 40 × 5 M€ = 0,45 Md€`. Il manque la liste des opérations, leurs crédits tendanciels, les engagements existants et les coûts évités nets.

`[Estimation ordre de grandeur]` En retenant provisoirement **zéro économie certifiée**, le tableau devient le suivant.

| Md€ 2026/an | Min | Central | Max |
|---|---:|---:|---:|
| Fonctionnement | 0,40 | 0,50 | 0,60 |
| Investissement | 0,32 | 0,40 | 0,48 |
| Recette fiscale | 0,50 | 0,45 | 0,40 |
| **Solde public corrigé** | **−0,22** | **−0,45** | **−0,68** |

Une suppression de travaux reportés, transférés aux collectivités ou suivis de réparations plus coûteuses ne constitue aucune économie intégrale.

### 5.3. Transposition étrangère

La [Cour des comptes européenne, rapport spécial 04/2025](https://www.eca.europa.eu/ECAHTMLNews/NEWS-SR-2025-04/en/body.html) constate l'épuisement dès 2023 des crédits de mobilité militaire 2021–2027 et une sélection insuffisamment coordonnée. Cet échec justifie l'évaluation des chaînes complètes. Il ne valide ni les prix unitaires français ni la dépense systématique de 2 M€ par campagne.

### 5.4. Droit constitutionnel et européen

Les [articles 72 et 72-2 de la Constitution](https://www.legifrance.gouv.fr/loda/texte_lc/LEGITEXT000006071194/) imposent de respecter la libre administration et les obligations financières liées aux transferts ou extensions de compétences. Distinguer contractualisation volontaire et obligation nouvelle.

La [directive 2014/24/UE, article 16](https://eur-lex.europa.eu/eli/dir/2014/24/2024-01-01/fra) encadre les marchés mixtes. L'usage militaire partiel ne dispense pas automatiquement des procédures applicables aux travaux civils. Une subvention bénéficiant à un exploitant concurrentiel exige aussi un examen des aides d'État.

### 5.5. Exécution et acceptabilité

Les collectivités les mieux dotées en ingénierie risquent de capter les enveloppes. Les territoires ultramarins peuvent subir des coûts logistiques et des délais incompatibles avec les forfaits nationaux. Les administrations perdant leurs rénovations chercheront à les reclasser en dépenses obligatoires.

### 5.6. Angles morts intersectoriels

**Entrées** — `16-institutions-decentralisation` et `12-fiscalite-finances-publiques`. **Sorties** — chevauchements avec `01-energie-climat`, `04-transports-mobilites`, `08-sante-autonomie` et `14-numerique-ia`. Chaque investissement partagé doit avoir un propriétaire budgétaire unique dans la synthèse macroéconomique.

## 6. Arbitrages finaux et garde-fous

### 6.1. Variantes insuffisamment différenciées

**A et B** financent toutes deux des administrations contractuelles, des installations et des prestations de vérification. Exiger que A conserve une compétence nationale précisément désignée et que B accepte explicitement d'en mutualiser une autre.

**C et D** contribuent toutes deux à la résilience territoriale. Leur distinction devient robuste si C mesure exclusivement la disponibilité humaine additionnelle et D la continuité effective d'un service.

Les quatre variantes demeurent des compléments relativement limités à la LPM. Elles ne permettent pas, seules, d'arbitrer le format global des forces, la profondeur des stocks ou la trajectoire nucléaire après 2030.

### 6.2. Sources faibles et vérifications complémentaires

- Réconcilier les différentes éditions statistiques OTAN utilisées dans les notes 01 et 02 avant toute comparaison internationale.
- Obtenir les coûts complets actualisés des programmes majeurs, les échéanciers d'engagement après 2030 et la ventilation française des financements SAFE.
- Documenter les prix de formation, de rénovation, de certification et de migration par des marchés comparables effectivement attribués.
- Vérifier les journées de réserve réalisées par catégorie professionnelle et le coût complet des remplacements.
- Exiger l'inventaire immobilier contradictoire de D et une microsimulation fiscale commune aux quatre variantes.

### 6.3. Garde-fous opérationnels

**A — Autonomie nationale**

1. Conditionner chaque extension des recrutements à une réduction mesurée de dépendance contractuelle, vérifiée par un tiers habilité.
2. Financer les qualifications sur certification obtenue et insertion constatée.
3. Exiger un essai réel de reprise avant le paiement intégral des prestations de réversibilité.

**B — Spécialisation alliée**

1. Identifier avant signature le service national destiné à être remplacé et son coût complet.
2. Tester contractuellement l'accès simultané des partenaires en situation de demande exceptionnelle.
3. Fixer une échéance de fermeture des dispositifs transitoires, avec vote explicite de toute prolongation.

**C — Réserve volontaire**

1. Comparer les journées supplémentaires à une cohorte témoin et mesurer la fidélisation à deux ans.
2. Plafonner l'indemnisation au coût supplémentaire justifié, déduction faite des autres remboursements.
3. Suspendre localement l'extension lorsque les absences dégradent un service civil essentiel.

**D — Continuité territoriale**

1. Retenir zéro redéploiement avant certification indépendante des économies.
2. Prévoir un format initial autofinancé. `[Estimation ordre de grandeur]` Dix tranches de travaux à 20 M€, cinquante prestations à 2 M€, vingt-cinq évaluations à 2 M€ et 1 000 postes à 100 000 € représentent **0,36 / 0,45 / 0,54 Md€** annuels, selon les hypothèses de prix communes.
3. Conditionner les extensions au rétablissement vérifié du service, au financement de l'entretien futur et à l'absence de double financement.

### 6.4. Bilan épistémologique

**Faits établis.** La programmation augmente fortement, les engagements antérieurs contraignent les crédits futurs et les instruments européens distinguent emprunts, subventions et flexibilité budgétaire.

**Incertitudes.** Le rendement stratégique des recrutements, les économies de mutualisation, l'élasticité de disponibilité des réservistes et les économies immobilières restent insuffisamment documentés.

**Choix normatifs.** Le prix acceptable de l'indépendance nationale, la dépendance consentie envers les alliés, la mobilisation du travail civil et la priorité accordée aux infrastructures partagées doivent faire l'objet d'arbitrages politiques explicites. Aucun équilibre comptable construit par hypothèse ne permet de les trancher.
