# 06 · Comptes des quatre variantes et essais isolés

**[Estimation ordre de grandeur]** Écarts annuels des administrations publiques en 2032, cinq ans après 2027, en Md€ constants 2026 avant intérêts. Les montants reproduisent les simulations internes de la [section 5 du dossier](../../../../themes/06-travail-retraites/dossier.md#L149). Les colonnes associent les hypothèses défavorable, centrale et favorable au solde. Choisir les extrêmes indépendamment fausserait le calcul. F couvre le fonctionnement, I les actifs publics, T les transferts, R la variation signée des recettes. Les ménages et employeurs assurent aussi des paiements privés. Leur incidence finale reste à mesurer.

**R1.** Chaque ligne porte `null` pour l’attribution externe, y compris les zéros de calendrier. Les comptes des variantes sont alternatifs. Aucun poids de proximité ne finance une ligne. Pour en détacher un mécanisme il faudrait vérifier identité de bénéficiaire, assiette, montant, date, payeur et contrepartie, puis réconcilier aussi les frais communs et la perte de recettes induite. Les frais communs sans clé documentée restent indivis. Les deux essais en fin de note suivent la même règle. Un guide de lecture seul conserve tous les flux et droits de la vision choisie, avec un écart propre nul.

**Rejeu depuis la racine, dans PowerShell**

```powershell
$env:UV_CACHE_DIR='.uv-cache'
uv run --no-sync python synthese/v3/pilote/retraites31b/comptes.py
```

Le script lit les cellules et les formules du dossier, additionne les flux signés en décimales exactes, contrôle les trois colonnes et rapproche leurs bornes et leur centre du [manifeste](../../../../themes/06-travail-retraites/manifest.json). Il vérifie les blocages actifs dans le [registre](../../../../synthese/registre-dependances.json), puis les trois états avec le [moteur R5](../../../../scripts/porte_juridique.py). L’option `--ecrire` régénère uniquement les deux zones balisées de cette note. Une modification de structure des tableaux impose de réviser les repères L du dossier. Les effectifs et les assiettes de ce modèle restent à vérifier sur données individuelles.

## R5 · Conditions de chaque bloc et conséquences du refus

Projection locale des conditions du manifeste et des [replis de la synthèse](../../../rapport-interdependances.md#L75). Le script prend le vote national comme condition commune de chaque groupe de flux. Les opérations ci-dessous précisent les actes supplémentaires à obtenir selon le bloc. Cette projection de travail ne vaut ni validation juridique ni activation du contrat dans le catalogue.

- **À droit constant**, aucun nouveau bloc conditionnel ne produit de flux. Le solde différentiel des seuls flux suspendus vaut zéro. Si les moyens de préparation sont engagés indépendamment, leurs coûts de 2027 restent à payer dans les trois états. Leur ventilation F/I est inconnue. Le calcul à cinq ans exclut ce décaissement antérieur.
- **Conditions réalisées**, chaque groupe ouvre ses lignes du tableau et chaque perte de recette suit son fait générateur. Le solde affiché suppose l’ensemble des conditions remplies. Les deux zéros de V3 découlent du calendrier. Le modèle public exclut les versements professionnels de 12 / 10 / 8 Md€ si le classement privé est confirmé.
- **Refus avant ouverture**, retirer ensemble les dépenses et recettes rattachées à chaque groupe refusé. Le refus total laisse les préparations déjà engagées. En refus partiel, conserver les groupes autorisés encore exécutables, réestimer les coûts partagés et les nouvelles bases. **Après ouverture**, les droits liquidés, commandes, recours, frais de rupture et obligations envers les salariés déjà engagés subsistent. Leur solde au refus reste inconnu tant que manquent les cohortes, échéanciers et contrats. Même limite pour des actifs déjà livrés. Aucune reprise forfaitaire du solde central.

| Variante et bloc | Condition réalisée | Refus ou repli ciblé |
|---|---|---|
| V1 H | Texte sur les horaires et accords de transition, contrôle des heures, gardes couvertes et crédits de relève D036–037 | Reporter le palier sans relève, maintenir emplois, salaires et marchés engagés. Écart de productivité à vérifier avant de réduire les effectifs. |
| V1 A | Aide privée admissible, autorisation si nécessaire, heures libérées vérifiées | Geler les nouveaux versements concernés, conserver les engagements licites. Solde central si seule l’aide entière est suspendue avant engagement et que les autres flux tiennent, −8,05. |
| V1 D et P | Vote distinct des distributions et de la paie, assiettes simulées par 12 | Refuser D retire 0,90 au centre, refuser P retire 3,80. Reporter les paliers futurs si la couverture manque. Le besoin subsiste pour les paliers engagés. |
| V2 O | Vote du calendrier et des durées, relevés consolidés, coordination des régimes et financement D038 | Différer les nouvelles cohortes et leur perte de cotisations. Les pensions en paiement continuent. L’écart futur après liquidation reste à recalculer. |
| V2 S et G | Soins attestés après autres validations, outils et recours disponibles | Sans preuve, instruire le reliquat. Conserver les droits acquis et les lots livrés. Gestion commune à ventiler avant tout retrait partiel. |
| V2 C et X | Vote des deux prélèvements et simulation par foyer sur paie restante et excédents corrigés | Si seule X manque, à calendrier financé identique, le solde central devient +1,8905. Si C manque, le besoin devient 9,2752. Recalculer la paie en cas de report. |
| V3 D | Préavis, dérogations et reclassements opérationnels D039 | Geler le relèvement non instruit. En 2032, aucun gain direct à reprendre. Les protections plus favorables subsistent. |
| V3 A et G | Crédits publics, instruction des expositions, autorisation des adaptations privées quand requise | Différer les factures privées refusées. Les équipements publics autorisés et recours restent à financer. Le seul retrait des aides privées donnerait −1,55 au centre. |
| V3 K | Fonds supervisés, droits portables, classement confirmé, crédit financé D040 | Différer les nouveaux fonds et le crédit lié. Honorer les droits constitués. Si le classement change, reprendre tout le périmètre avant consolidation. |
| V4 B, M et P | Barème, modulation conventionnelle et contribution votés, rapprochement D041 | Revenir au barème initial pour la paire refusée, gains et pertes ensemble. Retirer P seul laisse −7,20 au centre si toutes les charges subsistent. |
| V4 T, G et F | D042, rapprochement individuel, recours humain, places disponibles et factures distinctes | Instruire manuellement les cas litigieux. Différer les achats indisponibles, maintenir mensualités promises, commandes et recours. Les intermissions privées restent à la charge des membres. |

Les soldes partiels ci-dessus sont des tests à autres lignes fixes. Le financement résiduel appelle des crédits ou une ressource supplémentaire du 12. V3 teste la dette au démarrage. Les solutions de remplacement des § 5.2 à 5.5 ne s’ajoutent pas aux recettes affichées. Ni le surplus central V2 ni les éventuels reports de chômage, de maladie ou de minima ne constituent une recette affectée disponible pour une autre vision.

## Comptes par ligne et dépendances

Les flèches indiquent le sens du service demandé ou de l’effet produit. Le registre conserve la variante demandeuse comme source technique de la dépendance. Pour toute combinaison, contrôler le couple formation et indemnisation sur un même mois, les postes et gardes chez les employeurs, la paie après départ, les seuils communs avec 12, les relevés étrangers et le partage des systèmes. Les liens inverses en fin de section ajoutent des demandes de capacité, sans financement automatique.

<!-- comptes -->

### V1 · Semaine de 32 heures et maîtrise des horaires

| Bloc/type | Poste | Base et formule | Déf. / central / fav. | Contrôle | R1 |
| --- | --- | --- | --- | --- | --- |
| L205 · H/F | Relève publique | Fonctionnement, 240 000 × 55 000 € / 240 000 × 50 000 € / 140 000 × 50 000 € | 13,2 / 12 / 7 | Relève nette par garde | null |
| L206 · H/F | Contrôle et négociation | Fonctionnement, 4 000/3 000/2 000 ETP × 50 000 € | 0,2 / 0,15 / 0,1 | Contrôleurs distincts des relèves | null |
| L207 · H/I | Équipements publics | Investissement, 4 000/3 000/2 000 projets × 200 000 € | 0,8 / 0,6 / 0,4 | Projet public livré une fois | null |
| L208 · A/T | Aides uniques | Transferts, 180 000/120 000/60 000 nouveaux établissements × 10 000 € | 1,8 / 1,2 / 0,6 | Un établissement une fois | null |
| L210 · D/R | Distributions | 2 % × 35/45/55 Md€ | 0,7 / 0,9 / 1,1 | Consolider les distributions | null |
| L211 · P/R | Contribution salariale | 0,5 % × 720/760/780 Md€ effectivement assujettis | 3,6 / 3,8 / 3,9 | Paie à quotité constante | null |
| F | Total |  | 13,4 / 12,15 / 7,1 |  | null |
| I | Total |  | 0,8 / 0,6 / 0,4 |  | null |
| T | Total |  | 1,8 / 1,2 / 0,6 |  | null |
| FIT | Total |  | 16 / 13,95 / 8,1 |  | null |
| R | Total |  | 4,3 / 4,7 / 5 |  | null |
| R − FIT | Solde direct |  | -11,7 / -9,25 / -3,1 |  | null |

Préparation 2027, charge conservée si engagée, 0,15 Md€. Financement résiduel signé (positif si besoin) 11,7 / 9,25 / 3,1.

| Flux de capacité | Registre ou effet | Condition ou conséquence |
| --- | --- | --- |
| 08 → 06 | D036 | Identifier les relèves qualifiées par établissement, spécialité et plage de garde avant chaque palier. |
| 12 → 06 | D037 | Microsimuler les distributions et la paie assujetties puis financer le besoin récurrent et les intérêts. |
| 16 → 06 | forte | Coordonner les horaires des collectivités, les remplacements et le mandat territorial de négociation. |
| 06 → 02 | tension | La hausse du coût horaire peut réduire les marges des sites exposés à la concurrence et modifier les cycles d’utilisation des équipements. |
| 06 → 17 | tension | Les besoins locaux de relève peuvent accélérer les demandes de reconnaissance des qualifications étrangères dans les métiers en tension. |

### V2 · Retraite à 62 ans financée par la répartition

| Bloc/type | Poste | Base et formule | Déf. / central / fav. | Contrôle | R1 |
| --- | --- | --- | --- | --- | --- |
| L238 · O/T | Pensions avant la date de référence | Transferts, 718 000 équivalents de cohorte × 12/6/3 mois × 1 600 € | 13,7856 / 6,8928 / 3,4464 | Avant date de référence | null |
| L239 · O/T | Supplément après la date de référence | Transferts, stock de 600 000/400 000/200 000 × 3 000 € annuels | 1,8 / 1,2 / 0,6 | Seul écart après référence | null |
| L240 · S/T | Droits résiduels pour soins | Transferts, 300 000/200 000/100 000 × 1 200 € | 0,36 / 0,24 / 0,12 | Dernier effet résiduel par trimestre | null |
| L241 · G/F | Gestion et recours | Fonctionnement, 4 000/3 000/2 000 ETP × 50 000 € | 0,2 / 0,15 / 0,1 | Recours inclus | null |
| L242 · G/I | Systèmes des caisses | Investissement, 150/100/50 lots × 1 M€ | 0,15 / 0,1 / 0,05 | Lot de caisse unique | null |
| L244 · C/R | Cotisations supplémentaires | 1,5 % × 760/784,38/800 Md€ de paie restante | 11,4 / 11,7657 / 12 | Paie restante | null |
| L245 · X/R | Pensions élevées et capital | 2 % × 30/30/40 Md€ de fractions excédentaires taxables | 0,6 / 0,6 / 0,8 | Seul excédent après correctif | null |
| L246 · O/R | Cotisations de référence perdues | 718 000 × 12/6/3 mois × 50 % × 600 €, signe négatif | -2,5848 / -1,2924 / -0,6462 | Perte de référence une fois | null |
| F | Total |  | 0,2 / 0,15 / 0,1 |  | null |
| I | Total |  | 0,15 / 0,1 / 0,05 |  | null |
| T | Total |  | 15,9456 / 8,3328 / 4,1664 |  | null |
| FIT | Total |  | 16,2956 / 8,5828 / 4,3164 |  | null |
| R | Total |  | 9,4152 / 11,0733 / 12,1538 |  | null |
| R − FIT | Solde direct |  | -6,8804 / 2,4905 / 7,8374 |  | null |

Préparation 2027, charge conservée si engagée, 0,05 Md€. Financement résiduel signé (positif si besoin) 6,8804 / -2,4905 / -7,8374.

| Flux de capacité | Registre ou effet | Condition ou conséquence |
| --- | --- | --- |
| 12 → 06 | D038 | Microsimuler la paie restante et les fractions excédentaires de pensions et de capital après correctif familial. |
| 08 → 06 | forte | Définir les justificatifs de soins familiaux et suivre les droits des personnes en incapacité ou déjà sorties de l’emploi. |
| 18 → 06 | forte | Obtenir les relevés des périodes cotisées à l’étranger avant la mise en paiement des carrières européennes. |
| 06 → 02 | tension | Des départs rapprochés peuvent interrompre la transmission des compétences dans les métiers industriels rares. |
| 06 → 08 | synergie | Des aidants peuvent dégager davantage de temps pour les soins familiaux. Le suivi doit mesurer l’aide effectivement assurée et les prestations utilisées. |

### V3 · Vie active prolongée et retraite professionnelle

| Bloc/type | Poste | Base et formule | Déf. / central / fav. | Contrôle | R1 |
| --- | --- | --- | --- | --- | --- |
| L276 · K/T | Crédit d’impôt remboursable | Transferts, 6/4,5/3 millions de bénéficiaires hypothétiques × 200 € moyens après plafonds | 1,2 / 0,9 / 0,6 | Crédit payable après plafonds | null |
| L277 · A/T | Adaptation des postes privés | Transferts, 75 000/50 000/25 000 adaptations × 10 000 € | 0,75 / 0,5 / 0,25 | Facture privée unique | null |
| L278 · A/I | Adaptation des postes publics | Investissement, mêmes nombres d’actifs publics distincts × 10 000 € | 0,75 / 0,5 / 0,25 | Actif public distinct | null |
| L279 · G/F | Instruction, recours et contrôle public | Fonctionnement, 4 000/3 000/2 000 ETP × 50 000 € | 0,2 / 0,15 / 0,1 | Supervision incluse | null |
| L280 · D/T | Pensions différées et prestations de report | Aucun assuré concerné par la nouvelle règle d’âge avant 2033 | 0 / 0 / 0 | Premier palier ultérieur | null |
| L282 · D/R | **Recettes SEC 2010** | Aucune cotisation publique de maintien en emploi liée au nouveau palier en 2032 | 0 / 0 / 0 | Cotisations privées exclues | null |
| F | Total |  | 0,2 / 0,15 / 0,1 |  | null |
| I | Total |  | 0,75 / 0,5 / 0,25 |  | null |
| T | Total |  | 1,95 / 1,4 / 0,85 |  | null |
| FIT | Total |  | 2,9 / 2,05 / 1,2 |  | null |
| R | Total |  | 0 / 0 / 0 |  | null |
| R − FIT | Solde direct |  | -2,9 / -2,05 / -1,2 |  | null |

Préparation 2027, charge conservée si engagée, 0,05 Md€. Financement résiduel signé (positif si besoin) 2,9 / 2,05 / 1,2.

| Flux de capacité | Registre ou effet | Condition ou conséquence |
| --- | --- | --- |
| 08 → 06 | D039 | Rendre opérationnelles la reconnaissance des expositions, la médecine du travail et les voies de reclassement ou de dérogation. |
| 12 → 06 | D040 | Financer le démarrage avant 2033, simuler le crédit sur les paies et confirmer le classement comptable des fonds. |
| 14 → 06 | forte | Rapprocher les employeurs multiples, les périodes cotisées et les expositions avec rectification humaine des dossiers. |
| 18 → 06 | forte | Organiser la supervision prudentielle et la conservation des droits lors des mobilités transfrontalières. |
| 06 → 02 | synergie | Le maintien de salariés expérimentés facilite la transmission des qualifications lorsque les postes peuvent être adaptés. |
| 06 → 08 | tension | Les reports vers la maladie ou l’invalidité et la moindre disponibilité des aidants peuvent accroître les besoins de prise en charge. |

### V4 · Continuité de revenu entre deux emplois et progression salariale

| Bloc/type | Poste | Base et formule | Déf. / central / fav. | Contrôle | R1 |
| --- | --- | --- | --- | --- | --- |
| L316 · F/F | Formations supplémentaires | Fonctionnement, 1,2/0,8/0,4 million de places × 3 500 € | 4,2 / 2,8 / 1,4 | Place additionnelle hors 07 | null |
| L317 · G/F | Conseil et contrôle | Fonctionnement, 12 000/8 000/4 000 ETP × 50 000 € | 0,6 / 0,4 / 0,2 | Conseiller distinct | null |
| L318 · G/I | Équipements et logiciels publics | Investissement, 300/200/100 lots × 1 M€ | 0,3 / 0,2 / 0,1 | Lot livré une fois | null |
| L319 · T/T | Garantie résiduelle | Transferts, 1,2/0,8/0,4 million de personnes uniques × 5 mois équivalents × 700 € | 4,2 / 2,8 / 1,4 | Mois net des autres droits | null |
| L321 · B/R | Cotisations restaurées | Équivalent différentiel de 2 points × 200/250/250 Md€ | 4 / 5 / 5 | Tranches restaurées | null |
| L322 · B/R | Allègements supplémentaires | Équivalent différentiel de 2 points × 400/300/200 Md€ sur d’autres tranches | -8 / -6 / -4 | Autres tranches | null |
| L323 · M/R | Malus additionnel encaissé | Équivalent différentiel de 0,4 point × 100/125/150 Md€ | 0,4 / 0,5 / 0,6 | Écart au barème initial | null |
| L324 · M/R | Bonus additionnel accordé | Équivalent différentiel de 0,4 point × 150/125/100 Md€ sur d’autres employeurs | -0,6 / -0,5 / -0,4 | Autres employeurs | null |
| L325 · P/R | Contribution mutualisée | 0,5 % × 720/760/780 Md€ | 3,6 / 3,8 / 3,9 | Paie déjà sollicitée en V1 | null |
| F | Total |  | 4,8 / 3,2 / 1,6 |  | null |
| I | Total |  | 0,3 / 0,2 / 0,1 |  | null |
| T | Total |  | 4,2 / 2,8 / 1,4 |  | null |
| FIT | Total |  | 9,3 / 6,2 / 3,1 |  | null |
| R | Total |  | -0,6 / 2,8 / 5,1 |  | null |
| R − FIT | Solde direct |  | -9,9 / -3,4 / 2 |  | null |

Préparation 2027, charge conservée si engagée, 0 Md€. Financement résiduel signé (positif si besoin) 9,9 / 3,4 / -2.

| Flux de capacité | Registre ou effet | Condition ou conséquence |
| --- | --- | --- |
| 12 → 06 | D041 | Simuler le nouveau barème sur les paies individuelles et consolider les écarts de cotisations avec le bonus-malus de référence. |
| 07 → 06 | forte | Assurer la capacité de formation continue et identifier les places supplémentaires après prise en compte de l’apprentissage. |
| 14 → 06 | D042 | Rapprocher les revenus effectivement versés par personne et par mois avec journal des corrections et accès au recours humain. |
| 16 → 06 | forte | Coordonner les achats régionaux, les financements déjà engagés et les disponibilités de conseil dans chaque bassin. |
| 06 → 02 | synergie | La reconnaissance des qualifications et la baisse du coût de certaines promotions peuvent faciliter les reconversions industrielles locales. |
| 06 → 07 | tension | La commande de 800 000 places supplémentaires au central peut concurrencer l’apprentissage pour les formateurs et les équipements disponibles. |
| 06 → 18 | tension | Les réembauches frontalières nécessitent des justificatifs communs et une coordination des périodes déjà indemnisées. |

### Autres variantes qui sollicitent le 06

| Lien | Demandeur | Capacité à réserver |
| --- | --- | --- |
| D019 | projection-reserve-volontaire | Concilier les jours de réserve avec les droits d’absence, les calendriers professionnels et les remplacements réellement possibles. |
| D045 | garantie-territoriale-parcours | Identifier les droits et financements existants après rupture d'apprentissage et délimiter précisément les prestations complémentaires de C4. |
| D049 | reseau-hospitalier-etat | Organiser les gardes, les repos, les remplacements et les reconversions par qualification. |
| D054 | autonomie-choisie | Rendre les horaires, les rémunérations, les trajets payés et les remplacements compatibles avec la fidélisation des équipes. |
| D105 | sortie-du-travail-irregulier | Mobiliser les inspections du travail et reconstituer les heures, les rémunérations et les allégements déjà enregistrés. |

<!-- fin comptes -->

## Trois décisions indépendantes

**[Estimation ordre de grandeur]** Tests unitaires de dimensionnement en année pleine 2032. Tous les nombres d’assurés, écarts, mois et taux retenus ici sont des hypothèses de calcul. Aucune distribution observée des écarts, aucun taux de recours et aucun effectif national de refus de reclassement ne sont déduits de ces tests. Les repères de paie et de pension viennent des lignes 211, 238 et 246 du même dossier. Les colonnes sont des situations appariées, indépendantes des trois soldes historiques.

<!-- essais -->

| Flux isolé | Bas / milieu / haut | R1 |
| --- | --- | --- |
| T différentiel | 0,06 / 0,12 / 0,18 | null |
| R dédiée potentielle | 0,72 / 0,76 / 0,78 | null |
| Marge avant F et I | 0,66 / 0,64 / 0,6 | null |
| T si volume × 10 | 0,6 / 1,2 / 1,8 | null |
| Marge avant F et I si volume × 10 | 0,12 / -0,44 / -1,02 | null |
| T départ | 0,0048 / 0,0096 / 0,0192 | null |
| R perdue si emploi de référence à 50 % | -0,0009 / -0,0018 / -0,0036 | null |
| Solde départ avant F et I | -0,0057 / -0,0114 / -0,0228 | null |

<!-- fin essais -->

### Greffe sans ordre de priorité

Fixer un seuil individuel mensuel G en euros bruts constants, une date et une règle d’éligibilité. Pour une personne à taux plein ayant acquis la durée exigée, additionner une fois par personne-mois les pensions personnelles de base et complémentaires de tous les régimes, minima de pension et droits pour soins déjà liquidés inclus. Soit P ce montant avant extension. Les caisses transmettent chaque fraction et la caisse coordinatrice notifie, verse une fois et instruit la contestation. Reconstituer les trimestres communs et les périodes de soins avant de statuer. Une carrière fractionnée satisfaisant la durée totalisée entre au même titre. Si une interruption laisse la durée incomplète, le test strict exclut le dossier. Une règle de proratisation demanderait une simulation distincte. Un droit manquant appelle une correction du dossier avant calcul.

Le complément vaut `max(0, G − P)`. Les ressources du ménage et l’aide vieillesse sous conditions de ressources sont suivies séparément. Tout effet sur cette aide est à simuler au niveau du foyer, sans économie anticipée. Une cible moyenne ne déclenche aucun versement individuel. À date identique, les cas G − 100, G et G + 100 donnent 100, 0 et 0 € mensuels. Deux régimes qui versent ensemble G − 100 ouvrent un seul paiement de 100 €. Déplacer la date déplace les mois servis et peut modifier P. À pension égale, six mois servis de moins diminuent le versement annuel de 600 € pour cet exemple. Un minimum déjà assuré sur le même champ ramène l’écart à zéro.

Pour 100 000 personnes-années, T = 12 × 100 000 × (50 / 100 / 150 € d’écart moyen positif) ÷ 10⁹. Le transfert s’ajoute après la liquidation propre au calendrier testé, y compris sa nouvelle durée et ses éventuels droits de soins. Le versement anticipé se décompose entre pension et seul écart restant. Supprimer le cumul des écarts de référence et des garanties brutes. F = dossiers supplémentaires × coût de traitement + recours × coût unitaire, I = lots informatiques nouveaux × prix livré, chacun en euros divisés par 10⁹. Quantités et prix inconnus, déduire les moyens de caisse déjà ouverts. Sans hiérarchie, le budget général finance T + F + I sous réserve de crédits votés. La greffe n’arbitre aucune concurrence entre prestations. Solde complet inconnu.

### Garantie prioritaire sous plafond

À droit constant, les droits acquis sont servis. Sous condition de vote, recouvrer un prélèvement **additionnel** de 0,1 point sur 720 / 760 / 780 Md€ de paie réellement assujettie après départs. Le payeur choisi pour cet essai est le salarié. Vérifier le recouvrement net, les exonérations et l’incidence cumulée avec 12, les contributions des quatre comptes et les fonds professionnels. Le rendement du tableau est un plafond brut théorique, destiné exclusivement à ce test.

Avant ouverture, la caisse couvre les engagements déjà pris, la gestion et l’investissement nécessaires. Le différentiel passe avant toute nouvelle bonification de durée ou baisse de taux. Le reliquat reste en réserve. À recette centrale 0,76 et T de 0,12, F + I et engagements antérieurs doivent tenir dans 0,64. À 1 million de personnes-années au même écart de 100 €, T atteint 1,20. Il manque 0,44 avant gestion. **Suspendre l’extension entière non couverte** et reporter les concessions concurrentes. Aucune réduction proportionnelle des droits acquis. Si le financement est refusé avant vote, aucun prélèvement neuf ni ouverture nouvelle. Si la recette baisse après ouverture, maintenir les engagements, geler les admissions nouvelles non couvertes et faire arbitrer le manque par le 12. Le coût résiduel et la réserve effective sont inconnus. Le sacrifice durable touche les cotisants et ceux qui attendaient des concessions sur la durée ou le taux. Pour établir une priorité propre, vérifier ce report sur plusieurs cohortes, même à calendrier inchangé.

### Départ après échec du reclassement

À droit constant dans le modèle, instruire un aménagement, un reclassement et les dérogations existantes. L’échec seul ne déclenche aucun paiement supplémentaire dans ce test de référence. Isoler ensuite une hypothèse où la caisse accorde sur constat contradictoire d’échec un départ effectivement avancé, avec recours humain, après retrait des personnes déjà couvertes. Le coût d’instruction reste dû même si le départ est refusé. Les 1 000 nouveaux entrants du test reçoivent chacun 3 / 6 / 12 mois × 1 600 € avant leur date de référence. R = −1 000 × mois × 50 % × 600 € ÷ 10⁹ si la moitié aurait cotisé. Si tous étaient déjà hors emploi, cette perte directe devient nulle. Recalculer les éventuelles pertes sur la nouvelle paie et les différences après la date de référence, décès compris.

F = dossiers instruits, refus compris × coût d’instruction + recours × coût du recours. I = interfaces additionnelles × coût de livraison. Diviser par 10⁹, retirer la gestion déjà couverte par V3. Les paramètres et le financement de ces postes restent inconnus. Le régime doit couvrir le besoin direct et ses frais par crédits supplémentaires ou par un vote distinct sur paie, au taux égal au besoin divisé par la paie restante. Le prélèvement de la garantie est réservé. Tant que le financement et la décision individuelle manquent, différer le nouveau droit, maintenir instruction, recours et paiements ouverts. Croiser 08, 12, 14 et les carrières étrangères via 18. Déduire les mois déjà avancés en V2 ou par dérogation, puis recalculer le différentiel éventuel sur la pension obtenue. Aucune prestation évitée en 06 ou 08 sans preuve du paiement remplacé.
