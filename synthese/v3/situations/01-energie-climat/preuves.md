# Énergie et climat · preuves et limites

[Situations](citoyen.md) · [Relevé](releve.json) · [Questions au porteur](arbitrage.md) · [État de campagne](../README.md)

## Contrôle documentaire du 29 décembre 2026

- [RTE, décembre 2026](https://www.rte-france.com/bases-electricite/consommation-electricite/essor-data-centers-france) donne une part de 57 % pour les centres de données dans la puissance réservée aux consommateurs. Le dénominateur est la puissance réservée, soit 21 GW sur 37 GW. On ne connaît par cette part ni le taux d’acceptation ni l’effet de la solidité financière. Comparer les décisions locales à demande, date, souplesse et maturité comparables. [CRE, 2026, évaluation nationale, synthèse et p. 28–31](https://www.cre.fr/fileadmin/Documents/Rapports_et_etudes/2026/Rapport_2026_Flexibilites.pdf#page=29) distingue notamment la saturation contractuelle. Une capacité physiquement inutilisée peut rester engagée.
- [Direction des affaires juridiques, 2026](https://www.economie.gouv.fr/daj/la-loi-visant-relancer-les-investissements-dans-le-secteur-de-lhydroelectricite-pour-contribuer-la-transition-energetique-ete-promulguee-le-29) distingue la transition vers un titre de longue durée et l’ouverture de capacités commerciales virtuelles. [CRE, consultation du 3 septembre 2026](https://www.cre.fr/fileadmin/Documents/Consultations_publiques/2026/260903_CP_2026-14_Hydro.pdf) porte sur les produits commerciaux. Une consultation ne prouve aucun résultat d’enchère. La page du Journal officiel n’a pas pu être relue directement lors de ce contrôle. Aucune conclusion juridique sur une nouvelle échéance.
- La possibilité de reprendre une réservation, l’autorité habilitée à départager les demandes et le statut précis d’un ouvrage doivent être vérifiés au cas par cas. Les garanties équivalentes, les offres et le conflit d’étiage sont fictifs. L’équivalence suppose notamment que le financement et les sanctions soient crédibles. Aucun cumul de crédits ou d’effacements n’est calculé.

## Repères pour contrôler la fidélité des cartes

Lignes des [cartes avant permutation](cartes.txt). Les repères ne valent pas attribution d’une conduite.

| Ligne | Passage à contrôler | Limite de l’extrait |
|---|---|---|
| 1 | [Renouvellement nucléaire, § 5.2](../../../../themes/01-energie-climat/dossier.md#L206), ligne 214 | Vérifier le périmètre de l’engagement contractuel industriel avant d’étendre une condition de réservation à la file locale. |
| 3 | [Dividende climatique, § 5.3](../../../../themes/01-energie-climat/dossier.md#L242), lignes 249–251 | Distinguer l’effacement volontaire, la mesure du rebond et les conditions du raccordement. |
| 5 | [Contrats de flexibilité, § 5.4](../../../../themes/01-energie-climat/dossier.md#L282), lignes 288–292 | Négociation sur les services essentiels et coordination des lignes. Contrôler qui peut effectivement réduire sa demande. |
| 7 | [Chaleur et eau, § 5.5](../../../../themes/01-energie-climat/dossier.md#L321), lignes 327–331 | Séparer bilan du bassin, priorités d’étiage, titre et vente. |

Les lignes 2 et 6 opposent prévisibilité et réserve pour les absents. Les lignes 4, 8 et 9 séparent préférence conditionnée, première attribution et sélection à charges égales. [Origines de V3-1c](../../pilote/essai31c/01/sources.md) · [Complément sur le raccordement](../../pilote/essai31c/01/raccordement.md). La première préparation omettait deux passages décisifs aux lignes 214 et 251 du dossier. [Version écartée avant envoi](avant-controle-interne/B.json).

## Chaîne de preuve

- [Diagnostic .08](../../pilote/diagnostic08/themes.md#L32) · [Contre-épreuves](../../pilote/essai31c/01/preuves.md) · [Découverte](../../pilote/essai31c/01/paquets/A.json) · [Confrontation](../../pilote/essai31c/01/paquets/B.json) · [Contradiction antérieure](../../pilote/essai31c/01/paquets/C.json).
- [Situations communes](cas.txt) · [Entrée Codex](paquets/codex/B.txt) · [Entrée Neon](paquets/neon/B.txt) · [Clés séparées et empreintes](paquets/B.json). Le nom technique B désigne ici l’envoi initial de 0C.
- Les [extraits M09 et M18](../../pilote/experience07/entrees/01.json) sont anonymes. Une source institutionnelle sur les ouvrages ne suffit pas à les attribuer à un parti. 

## Ce que les objections ont changé

Au premier tour, Neon T4 envisage une reprise si le contrat de consommation manque. Codex K3 distingue l’exigence préalable et la reprise. Au retour T9 et K6 refusent d’étendre le critère industriel à une réservation locale existante. Il faudrait une clause de retrait, sa date et son champ. L’ordre de dépôt et l’ordre de maturité ne coïncident pas nécessairement. Une priorité au premier projet prêt demande encore une règle en cas d’égalité. La réponse carbone proposée par Codex exige des émissions évitées vérifiées. Inverser les dates ne suffit pas à la réfuter.

Les deux lecteurs distinguent les moyens de déplacer une pointe du droit d’accès. La production qui menacerait l’eau potable ou les obligations écologiques est exclue sous la quatrième vision. Neon T7 attribuait initialement le choix estival aux instances de bassin. Codex K1 puis K7 distingue le bilan de la commande des lâchers. Le texte désigne le responsable du bilan et ne suffit pas à attribuer l’ordre opérationnel.

Le concours à charges égales remplace le maintien du titulaire pour le service rendu, sans reproduire la préférence. Au second tour K4 et K5 permettent de faire varier le statut de titulaire, en gardant les noms et la qualité des offres constants. Si seul le risque de défaut change, il faut revérifier l’équivalence. Le retrait d’une préférence ne donne pas les commandes au concurrent. Le changement de régime initial n’exprime aucune règle perpétuelle. Le [retrait des autres principes](../../pilote/essai31c/01/preuves.md) reste documenté. Le lexique français et la proximité entre certaines cartes et les cas sont reconnaissables, sans preuve de l’origine d’une carte.

[Première lecture Codex](avis/codex/B/lecture.md) · [Première lecture Neon](avis/neon/B/lecture.md) · [Objections communes](objections.txt) · [Nouvelle clé](paquets/C.json) · [Réponse Codex](avis/codex/C/lecture.md) · [Réponse Neon](avis/neon/C/lecture.md) · [Décisions par vision](releve.json)

## Rapprochements publics après démasquage

Recherche sur le renouvellement des titres hydroélectriques, la commande de travaux et la commercialisation par des tiers. Le communiqué précise quels pouvoirs conserver à l’État. Aucune règle vérifiée pour départager les demandes de raccordement de même maturité.

**Qui peut commercialiser la production ?** [Groupe La France insoumise à l’Assemblée nationale, 2026](https://lafranceinsoumise.fr/2026/02/05/barrages-hydroelectriques-moins-de-controle-public-sans-garantie-dinvestissement/) · Communiqué du 5 février 2026 sur les barrages hydroélectriques, liste des garanties demandées. « La possibilité que l’Etat puisse demander des travaux »

État et exploitants des barrages hydroélectriques. Au changement de régime d’exploitation, des travaux sont nécessaires sur le parc. **Rapprochement partiel.** Conserver à l’État la faculté de demander des travaux. Le groupe défend la quasi-régie et conteste la vente obligatoire aux enchères d’une part de la production d’EDF. L’opposition à une vente imposée ne tranche pas la demande volontaire des tiers. Le communiqué ne départage pas deux offres assorties des mêmes obligations et ne fixe pas les priorités d’étiage.

Ce rapprochement éditorial attend une vérification humaine avant toute publication. Il ne désigne pas l’auteur d’une pièce anonymisée et ne vaut ni accord général ni transfert.

## Échos dans les autres thèmes

[Qui perd sa place quand la capacité manque ?](../transversales.md#renvoi-01-ligne-place) · [Le remplaçant protège-t-il vraiment le même service ?](../transversales.md#renvoi-02-antiseptique-secours) · [Qu’est-ce qu’une limite à ne pas franchir ?](../transversales.md#renvoi-13-secheresse-debit)
