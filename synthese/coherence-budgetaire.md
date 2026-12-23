# Cohérence budgétaire des quatre programmes

**Bouclage au 23 décembre 2026.** Les quatre choix financent leurs politiques nouvelles si le Parlement vote les barèmes présentés ici. Ils laissent tous un déficit national supérieur à 3 % du PIB en 2029, puis une dette en hausse en 2032. Le test porte donc sur quatre trajectoires de tension européenne. Aucune ne peut être présentée comme une stabilisation de la dette.

La comparaison de la cinquième annuité continue de mesurer le coût des 18 choix. Le compte civil part des échéances réelles ou proposées, retire les ressources sans base suffisante et ajoute la réponse de l’activité, du recouvrement et de la dette. Les nouvelles mesures fiscales sont des décisions proposées. Leur produit n’est pas acquis. Les droits déjà ouverts passent avant tout nouvel engagement.

Le [registre de financement](registre-financement.md) donne les 72 rapprochements, les assiettes, les précédents, les profils annuels et les 105 conditions. Les [scénarios](scenarios-globaux.md) détaillent le vote à tenir en premier et les mesures de repli. La reproduction hors ligne s’effectue avec `uv run --no-sync python scripts/simulate_macro_trajectories.py`, puis `uv run --no-sync python scripts/check_synthese.py` pour contrôler aussi les tableaux et les preuves.

## 1. Décisions à prendre

**[Estimation ordre de grandeur]**

| Programme | Besoin civil | Financement direct | Retour sur prélèvements | Déficit 2029 | Déficit 2032 | Dette 2032 | +50 pb | +100 pb |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| P1 | 14,54 | 62,43 | −16,95 | 5,21 | 5,96 | 132,25 | 133,41 | 134,60 |
| P2 | 9,75 | 60,56 | −16,13 | 5,27 | 5,82 | 131,67 | 132,83 | 134,01 |
| P3 | 11,88 | 61,55 | −14,88 | 5,12 | 5,80 | 131,26 | 132,41 | 133,59 |
| P4 | 9,32 | 58,33 | −16,27 | 5,15 | 5,87 | 131,38 | 132,54 | 133,71 |

Trois premières colonnes chiffrées en Md€ 2026 pour 2032. Le besoin civil comprend les pertes et les dépenses primaires, après revue des bases. Le financement direct réunit les trois instruments nationaux nets. Les cinq dernières colonnes donnent des pourcentages du PIB. Les deux chocs de taux concernent uniquement la dette de 2032 dans ce tableau.

| Programme | critique_an1 | structurelle_an2_3 | accompagnement | Total |
|---|---:|---:|---:|---:|
| P1 | 8 | 12 | 6 | 26 |
| P2 | 8 | 15 | 2 | 25 |
| P3 | 8 | 11 | 5 | 24 |
| P4 | 8 | 16 | 6 | 30 |
| Total | 32 | 54 | 19 | 105 |

### Ce que coûtent les choix au rythme de comparaison

Les seules recettes des dossiers ne couvrent intégralement aucun des quatre portefeuilles au centre. Les deux tableaux suivants gardent la cinquième annuité sectorielle et les corrections de consolidation. Le calendrier, le financement, la dette et les droits éteints font l’objet de comptes séparés aux sections 7 à 15.

| Programme | Dépenses | Recettes | Solde défavorable | Solde central | Solde favorable | Conditions |
|---|---:|---:|---:|---:|---:|---:|
| P1 | 19,34595 | 7,236275 | −22,747563 | −12,109675 | −2,813101 | 26 |
| P2 | 9,33605 | 3,858786 | −12,338794 | −5,477264 | +2,160742 | 25 |
| P3 | 14,0781 | 4,561225 | −16,812569 | −9,516875 | −2,794972 | 24 |
| P4 | 11,735125 | 3,3107375 | −15,24484725 | −8,4243875 | −2,15889675 | 30 |

[Estimation ordre de grandeur] Md€ constants 2026 par an, à cinq ans. Dépenses et recettes au centre, avant financement commun. Solde défavorable = recettes minimales moins dépenses maximales. La borne favorable croise les autres extrêmes. Ces tests n’attribuent aucune probabilité aux combinaisons.

| Programme | D brutes | R brutes | ΔD = ΔR | F | I | T | G | Hors solde | Trésorerie avant couverture |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| P1 | 19,34595 | 7,236275 | 0 | 6,09755 | 5,469 | 7,7794 | 12,109675 | 2,527 | 14,636675 |
| P2 | 17,10605 | 11,628786 | −7,77 | 4,13905 | 1,231 | 3,966 | 5,477264 | 0 | 5,477264 |
| P3 | 14,4041 | 4,887225 | −0,326 | 5,8814 | 7,202 | 0,9947 | 9,516875 | 0 | 9,516875 |
| P4 | 11,915125 | 3,4907375 | −0,18 | 2,76055 | 3,1444 | 5,830175 | 8,4243875 | 0,02625 | 8,4506375 |

Md€ constants 2026 à cinq ans. F + I + T = D brutes + ΔD. G = D − R. Une acquisition d’actifs financiers ou de créances augmente la trésorerie à mobiliser sans détériorer le solde si la valeur est recouvrable. La colonne de trésorerie exclut le refinancement du principal de l’État. Les lignes détaillées et les trois sensibilités d’activité sont reproduites en annexe.

Il faut décider à la fois du financement de G, de la trajectoire nationale et des droits qui peuvent réellement être ouverts. La matrice recense 21 conflits à arbitrer et 105 conditions. Aucun conflit bloquant n’est activé dans les quatre choix. Le nombre de conditions indique l’étendue des décisions restant à prendre. L’avis juridique, le classement comptable et le vote des collectivités restent déterminants.

### Changements depuis la V1

Comparaison des manifestes avec le commit `82928c8`. Les 72 identifiants sont conservés ainsi que la sélection de chaque programme. Les trois premières colonnes numériques comptent, sur quatre variantes, les rubriques dont la rédaction ou le contenu a changé. La suivante porte sur les montants annuels, bornes comprises. Les colonnes P1 à P4 donnent l’écart de solde central avant corrections de consolidation. Une valeur positive réduit le besoin.

| Thème | Mécanismes | Dépendances entrantes | Effets sortants | Budgets | ΔP1 | ΔP2 | ΔP3 | ΔP4 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 01-energie-climat | 4 | 1 | 2 | 3 | +0,008 | 0 | +0,006 | 0 |
| 02-industrie-souverainete | 4 | 3 | 0 | 3 | +0,08 | 0 | −1,398 | −0,315 |
| 03-defense-armee | 4 | 2 | 1 | 1 | 0 | 0 | 0 | 0 |
| 05-logement-urbanisme | 4 | 4 | 4 | 4 | +2,571 | −2,5 | +0,019 | −0,405 |
| 06-travail-retraites | 4 | 4 | 3 | 3 | −0,009 | −0,0204 | +0,0133 | 0 |
| 07-education-recherche | 4 | 1 | 0 | 3 | −0,0895 | 0 | −0,0004 | −0,0002 |
| 08-sante-autonomie | 4 | 1 | 2 | 4 | +0,028075 | +0,026636 | −0,005775 | −0,004475 |
| 11-drogues-addictions | 4 | 4 | 4 | 4 | +0,102 | −0,247 | −0,314 | −0,899 |
| 18-europe-politique-etrangere | 4 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |

Md€ constants 2026 par an, à cinq ans. Les neuf autres dossiers conservent leurs montants et leurs mécanismes. Les changements de liens n’ont aucun effet budgétaire.

| Passage entre deux états | P1 | P2 | P3 | P4 |
|---|---:|---:|---:|---:|
| Solde consolidé V1 | −15,45025 | −3,6065 | −8,567 | −8,9007125 |
| Variation des soldes des manifestes | +2,690575 | −2,740764 | −1,679875 | −1,623675 |
| Variation des corrections de consolidation | +0,65 | +0,87 | +0,73 | +2,1 |
| Solde consolidé après révision | −12,109675 | −5,477264 | −9,516875 | −8,4243875 |

La dernière ligne additionne les trois précédentes. Les corrections V1 de logement retiraient des ressources déjà votées ou non consolidables. Leur disparition après révision des bases sectorielles évite une seconde déduction. Elle ne constitue pas un financement mobilisable. Les autres reclassements actifs sont neutres sur les soldes.

## 2. Ligne de base française 2026–2027

### 2.1. Agrégats nationaux

Le tableau reprend les prévisions de l’article liminaire du texte adopté le 18 décembre 2026 par l’Assemblée nationale [S25] et de l’avis révisé du Haut Conseil des finances publiques du 17 décembre [S02]. Les montants nominaux de solde de la version du 16 décembre [S01] servent au seul rapprochement des millésimes. Ces prévisions doivent être remplacées par les comptes d’exécution dès leur publication.

| Indicateur | 2026 | 2027 | Source |
|---|---:|---:|---|
| PIB nominal implicite, Md€ courants | ≈ 3 049 | ≈ 3 130 | Assemblée nationale, 2026, S25, calcul |
| Croissance réelle du PIB | +0,2 % | +0,5 % | HCFP, 2026, S02 |
| Croissance nominale du PIB corrigée des jours ouvrables | +1,9 % | +2,7 % | HCFP, 2026, S02 |
| Déflateur du PIB | +1,7 % | +2,1 % | HCFP, 2026, S02 |
| Dépenses publiques hors crédits d’impôt, Md€ courants | 1 744 | 1 787 | Assemblée nationale, 2026, S25 |
| Dépenses publiques hors crédits d’impôt / PIB | 57,2 % | 57,1 % | Assemblée nationale, 2026, S25 |
| Progression des dépenses en volume | +0,7 % | +0,1 % | Assemblée nationale, 2026, S25 |
| Prélèvements obligatoires / PIB | 43,9 % | 44,4 % | Assemblée nationale, 2026, S25 |
| Prélèvements obligatoires implicites, Md€ courants | ≈ 1 338,5 | ≈ 1 389,5 | S25, calcul |
| Solde public effectif / PIB | −5,4 % | −5,0 % | Assemblée nationale, 2026, S25 |
| Solde du texte du 16 décembre, Md€ courants | −166,2 | −159,9 | Assemblée nationale, 2026, S01 |
| Solde structurel / PIB potentiel | −5,0 % | −4,3 % | Assemblée nationale, 2026, S25 |
| Composante conjoncturelle du solde | −0,4 pt | −0,8 pt | Assemblée nationale, 2026, S25 |
| Dette de Maastricht / PIB | 119,5 % | 122,0 % | Assemblée nationale, 2026, S25 |
| Dette implicite, Md€ courants | ≈ 3 643,5 | ≈ 3 818,1 | S25, calcul |
| Charge d’intérêts des APU / PIB | 2,7 % | 3,0 % | HCFP, 2026, S02 |
| Charge d’intérêts implicite des APU, Md€ courants | ≈ 82,3 | ≈ 93,9 | S25 et S02, calcul |
| Inflation IPC | 2,2 % | 2,4 % | HCFP, 2026, S02 |
| Inflation sous-jacente | 1,2 % | 2,6 % | HCFP, 2026, S02 |
| Taux d’épargne des ménages | 17,6 % | 17,4 % | HCFP, 2026, S02 |
| Évolution de l’investissement total | −1,3 % | −0,6 % | HCFP, 2026, S02 |

**[Estimation ordre de grandeur] Reconstitution des montants implicites**

> PIB 2026 = 1 744 / 0,572 ≈ 3 049

> PIB 2027 = 1 787 / 0,571 ≈ 3 130

> Prélèvements obligatoires = PIB × taux de prélèvements

> Dette de fin d’année = PIB × ratio de dette

> Intérêts de l’exercice = PIB × ratio de charge

Un point de PIB représente environ 30,49 Md€ courants en 2026 et 31,30 Md€ courants en 2027.

### 2.2. Écarts de rapprochement à conserver

Les soldes en euros publiés rapportés aux PIB implicites donnent environ −5,45 % en 2026 et −5,11 % en 2027. Le rapprochement avec les ratios affichés laisse subsister un écart, particulièrement en 2027.

Le HCFP situe le déficit révisé de 2027 autour de 5,15 % avant ajustements complémentaires et de 5,05 % après ajustements. Son appréciation signale des risques principalement défavorables.

La synthèse conserve les montants et ratios publiés avec leurs conventions respectives. Toute trajectoire ultérieure devra employer une série nominale homogène et documenter les différences de millésime.

Deux précautions supplémentaires s’imposent.

- Les prélèvements obligatoires excluent certaines recettes publiques, notamment des ventes et revenus patrimoniaux. La différence entre dépenses et prélèvements obligatoires ne reconstitue donc pas directement le déficit.
- La dépense publique hors crédits d’impôt demande un rapprochement avec la comptabilité nationale détaillée avant toute comparaison avec les corrections sectorielles.

### 2.3. Conditions de financement souverain

| Référence | Valeur | Date ou horizon |
|---|---:|---|
| TEC 10 français | 4,54 % | 21 décembre 2026 |
| Rendement fédéral allemand à dix ans, coupon annuel | 3,25 % | 21 décembre 2026 |
| Écart indicatif France–Allemagne | 129 points de base | 21 décembre 2026 |
| Rendement allemand zéro coupon à dix ans | 3,28 % | 21 décembre 2026 |
| Écart avec la référence allemande zéro coupon | 126 points de base | 21 décembre 2026 |
| Hypothèse gouvernementale révisée de taux français à dix ans | 4,80 % | Fin 2027 |

Référence du modèle au 21 décembre 2026. Le TEC 10 français est de 4,54 % [S03]. La Bundesbank [S04] donne un taux zéro coupon de 3,28 % à dix ans. [Estimation ordre de grandeur] Avec ses taux de 1 à 10 ans de 3,01 / 3,04 / 3,01 / 3,00 / 3,01 / 3,05 / 3,10 / 3,16 / 3,22 / 3,28 %, les facteurs Pₖ = (1 + zₖ)⁻ᵏ donnent un rendement au pair à coupon annuel de (1 − P₁₀) / ΣPₖ ≈ 3,25 %. L’écart indicatif atteint 129 points de base, contre 126 avec la seule référence zéro coupon. Le 22 décembre, le rapprochement de 4,61 % et 3,28 % au pair donne environ 133 points. Ces pages quotidiennes sont mobiles. La prévision gouvernementale de fin 2027 est de 4,8 % [S02, § 16].

Le TEC 10 et la courbe allemande permettent un rapprochement de références de maturité constante. Les conventions de calcul expliquent la différence entre les deux estimations de spread.

L’Agence France Trésor présente 310 Md€ d’émissions à moyen et long terme nettes de rachats pour 2026 et 340 Md€ dans la présentation initiale de 2027. Cette dernière indique un besoin prévisionnel de financement de l’État de 339,7 Md€ et une charge budgétaire de sa dette de 72,9 Md€.

Sources — [Agence France Trésor, 2026, programme indicatif de financement](https://www.aft.gouv.fr/fr/programme-indicatif-financement-letat) et [Agence France Trésor, 2026, présentation initiale du budget de l’État pour 2027](https://www.aft.gouv.fr/fr/budget-etat?trk=article-ssr-frontend-pulse_little-text-block).

La charge de 72,9 Md€ concerne l’État dans un cadrage initial. La charge implicite de 93,9 Md€ concerne l’ensemble des administrations publiques dans le cadrage révisé. Leur addition constituerait un double compte.

### 2.4. Diagnostic macroéconomique initial

Trois mécanismes structurent la contrainte de départ.

**Une faiblesse persistante de l’activité** limite la capacité d’absorption d’une consolidation rapide. Une baisse simultanée de la demande publique, de l’investissement privé et du revenu disponible peut réduire le rendement budgétaire attendu des mesures de redressement.

**Un déficit structurel élevé** signifie qu’une amélioration conjoncturelle ne suffira vraisemblablement pas à résorber l’écart entre ressources et engagements permanents.

**Une dette élevée et progressivement refinancée à des taux plus coûteux** réduit la marge disponible pour financer de nouveaux engagements sans dégrader la trajectoire de dette.

La stratégie macroéconomique devra donc traiter simultanément le niveau de la demande, le potentiel productif et la soutenabilité de la dette.

---

### Base commune du compte civil

**[Estimation ordre de grandeur]** Les ratios arrondis du texte adopté le 18 décembre [S25] fixent le niveau, avec la charge d’intérêts de l’avis révisé du HCFP [S02]. Les ratios et l’inflation viennent de publications de dates différentes. Pour obtenir un compte fermé, le PIB nominal est la dépense divisée par sa part et le PIB réel est ce montant divisé par le déflateur cumulé depuis 2026. Cela donne 3065,23 Md€ 2026 en 2027, soit une croissance implicite de 0,534 %, proche de 0,5 % avant arrondis. Aucun recalage caché.

Les ressources totales sont les dépenses hors crédits d’impôt plus le solde signé. Les recettes hors prélèvements sont ainsi résiduelles. L’intérêt est une composante de la dépense. Le solde primaire de 2027 est exactement −2,0 points dans cette reconstruction, contre environ −2,1 dans le cadrage antérieur du HCFP. L’ajustement stock-flux de 2027 est déduit des deux stocks et du solde. Il n’est pas reconduit. La série agrégée conserve la convention de présentation hors crédits d’impôt du texte adopté. Les changements de crédits restituables sont comptés en dépenses à la marge. Un compte SEC brut complet exigerait de reconstituer le stock de crédits d’impôt et les données de chaque sous-secteur.

Les prévisions européennes d’automne [N12, N13, N15] étaient antérieures au dernier vote national. Ne pas alterner leur dette de 122,1 % et les 122,0 % du texte dans le même stock. Pour 2028, reprendre uniquement leur croissance réelle de 1,4 % sans nouvelle politique. Prolonger ensuite à 1 % réel par an et 2 % de prix dès 2028, hypothèses de travail. Hors décision, recettes et dépenses primaires progressent comme le PIB tendanciel nominal. Ainsi, ni les gels d’un projet de loi déjà intégrés à la base ni l’incidence d’un scénario de croissance plus rapide n’apportent de crédits supplémentaires.

| Année | PIB réel | PIB courant | Recettes | Dépenses | Intérêts | Primaire | Solde | Dette | Ajustement stock-flux |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2026 | 3048,95 | 3048,95 | 1579,36 | 1744,00 | 82,32 | −82,32 | −164,64 | 3643,50 | base |
| 2027 | 3065,23 | 3129,60 | 1630,52 | 1787,00 | 93,89 | −62,59 | −156,48 | 3818,11 | 18,13 |

## 3. Méthode de consolidation budgétaire

### 3.1. Périmètre et conventions

L’unité de consolidation est l’ensemble des administrations publiques, comprenant l’État, les organismes d’administration centrale, les administrations publiques locales et les administrations de sécurité sociale.

Le solde de référence est la capacité ou le besoin de financement en comptabilité nationale, agrégat B.9 du SEC 2010.

Sources — [Eurostat, 2026, définitions de la procédure concernant les déficits excessifs](https://ec.europa.eu/eurostat/web/government-finance-statistics/excessive-deficit-procedure) et [Eurostat, SEC 2010, chapitre 20, consultation 2026](https://ec.europa.eu/eurostat/esa2010/chapter/view/20/).

Chaque assemblage retient exactement une variante dans chacun des 18 thèmes. Les 72 variantes sont alternatives à l’intérieur de leurs thèmes respectifs.

Pour chaque colonne, additionner les dépenses D et les recettes R de chaque variante retenue. Appliquer une seule fois les règles dont toutes les variantes sont présentes. Le solde central vaut R au centre moins D au centre. Les deux limites valent R minimum moins D maximum, puis R maximum moins D minimum. Vérifier les reclassements sur les deux bornes avant de présenter les comptes.

Les bornes croisées décrivent une amplitude comptable hors corrélations. Elles ne constituent ni des intervalles de confiance ni des scénarios macroéconomiques associés à une probabilité.

Les dispositifs dont les dépenses dépendent directement d’une recette doivent également être testés avec leurs relations économiques propres. Cette précaution concerne particulièrement le dividende climatique, le dégrèvement de CFE et les programmes soumis à des plafonds de volumes.

### 3.2. Fonctionnement, investissement et transferts

Le fonctionnement comprend rémunérations, consommations intermédiaires, entretien ordinaire et achats de services. L’investissement comprend actifs durables livrés et R&D effectivement capitalisable. Les subventions d’équipement et les aides versées à des tiers restent des transferts en capital. La capitalisation de la recherche exige de séparer administration, enseignement et maintenance. Une subvention d’investissement ne devient pas automatiquement un actif détenu par les APU. Le déficit courant économique se mesure sur les ressources et charges récurrentes, entretien et transferts compris. Le solde structurel corrige aussi la conjoncture et les éléments temporaires. Il ne se déduit pas en ajoutant tous les investissements au B.9.

Une réduction d’impôt limitée au montant dû diminue la recette. Un crédit restituable est enregistré en dépense pour l’intégralité du droit reconnu, selon le SEC 2010 [S12, §§ 20.167–170] et la fiche Insee sur la base 2020 [S32]. La réduction PEA et la déduction Jeanbrun sont des moindres recettes. La baisse du crédit d’impôt recherche est une dépense évitée. Le futur crédit industrie verte est modélisé comme restituable, sous réserve de reconduction des modalités décrites par la DGFiP [S33]. Les primes encaissées et l’estimation de pertes sont présentées séparément. Le risque économique moyen des garanties n’est pas à lui seul un constat en droits acquis.

### 3.3. Déficit courant, déficit structurel et investissement

Trois notions doivent être maintenues séparément.

**Le solde public effectif** mesure les recettes et dépenses non financières de l’exercice.

**Le solde courant économique** mesure la couverture des charges récurrentes, y compris les rémunérations, l’entretien, les prestations et les transferts permanents.

**Le solde structurel** corrige également les effets de la conjoncture et des mesures ponctuelles.

L’addition de l’investissement au solde public ne permet pas de retrouver directement le solde structurel.

La grandeur S + I indique ce qui resterait à couvrir si la totalité de l’investissement était éligible à l’emprunt. Elle surestime la marge mobilisable quand les dépenses concernent une acquisition de terrain ou un simple renouvellement. Le premier programme impose un plafond plus strict.

### 3.4. Garanties et acquisitions financières

Une prise de participation présentant une contrepartie économique crédible peut relever d’une opération financière. Un soutien sans perspective suffisante de rendement doit être examiné comme un transfert en capital.

Une garantie individuelle constitue ordinairement un engagement éventuel. Le SEC prévoit des traitements particuliers lorsque l’appel apparaît quasi certain dès l’origine et pour les garanties standardisées.

Sources — [Eurostat, 2022, Manual on Government Deficit and Debt, chapitre 3.2](https://ec.europa.eu/eurostat/documents/3859598/16029761/KS-GQ-23-002-EN-N.pdf#page=167) et [Eurostat, SEC 2010, chapitre 20, paragraphes 20.255 à 20.257, consultation 2026](https://ec.europa.eu/eurostat/esa2010/chapter/view/20/).

Pour chaque garantie, suivre séparément le montant nominal garanti, la perte économique attendue, les éventuelles provisions, le décaissement et son incidence sur le solde B.9.

Le modèle conserve les provisions prudentes des manifestes lorsque la documentation contractuelle demeure insuffisante. Un appel de garantie ultérieur devra être rapproché de la perte déjà comptabilisée.

## 4. Passage de la présentation sectorielle au compte consolidé

Sept reclassements restent actifs. La numérotation conserve la trace des règles antérieures. C003, C005 à C012 et C014 ont perdu leur objet après retrait ou intégration des lignes dans les dossiers. Les règles C015 à C017 isolent les effets de Jeanbrun, de la réduction de souscription et du crédit d’impôt recherche.

Une dépense fiscale présentée en emploi devient une moindre recette. Une subvention évitée classée en ressource devient une baisse de dépenses. En valeur centrale, les deux corrections d’une même ligne ont un montant identique. Pour les extrêmes, la correction au minimum des recettes correspond à celle au maximum des dépenses, et inversement. On préserve ainsi les bornes du solde croisé. La variante est rapprochée après l’ensemble des opérations qui la concernent.

| Code | Variante | Δ dépenses, min / centre / max | Δ recettes, min / centre / max |
|---|---|---:|---:|
| C001 | comp-horizontale | −5,2 / −5,4 / −5,5 | −5,5 / −5,4 / −5,2 |
| C002 | clusters-facteurs | −0,3 / −0,2 / −0,1 | −0,1 / −0,2 / −0,3 |
| C004 | choc_offre_georgiste | −1,1 / −0,8 / −0,5 | −0,5 / −0,8 / −1,1 |
| C013 | sobriete_reallocation | −0,12 / −0,18 / −0,252 | −0,252 / −0,18 / −0,12 |
| C015 | subsidiarite_incitative | −0,084 / −0,126 / −0,168 | −0,168 / −0,126 / −0,084 |
| C016 | comp-horizontale | −0,35 / −0,6 / −0,95 | −0,95 / −0,6 / −0,35 |
| C017 | comp-horizontale | −1,2 / −0,97 / −0,7 | −0,7 / −0,97 / −1,2 |

**C001** · [Estimation ordre de grandeur] La perte externe de C3S est rangée parmi les emplois sectoriels. Retrancher 5,20 / 5,40 / 5,50 des dépenses et le même coût des recettes en ordre inverse. La compensation CNAV est déjà neutralisée.

**C002** · [Estimation ordre de grandeur] L’économie d’apprentissage de 0,10 / 0,20 / 0,30 figure au crédit des pôles. La classer en baisse des transferts en conservant les loyers en recettes. Exclure les annulations déjà acquises au tendanciel. Après C002, D = 3,65 / 5,828 / 8,418, R = 0,05 / 0,1 / 0,2 et S = −8,368 / −5,728 / −3,45 Md€. Les trois soldes sont inchangés.

**C004** · [Estimation ordre de grandeur] Les économies de MaPrimeRénov’ et d’APL, de 0,50 / 0,80 / 1,10, sont déjà inscrites en ressources. Les classer en transferts évités. Aucun rendement de PTZ ou d’hôtellerie ne subsiste. Après C004, D = −0,59 / 0,14 / 0,87, R = 0 / 0 / 0 et S = −0,87 / −0,14 / +0,59 Md€. Les trois soldes sont inchangés.

**C013** · [Estimation ordre de grandeur] La compensation départementale des DMTO reste interne aux administrations publiques. Il subsiste une moindre recette externe de 0,120 / 0,180 / 0,252 avec application du plafond de 3 %. Après C013, D = 0,845 / 1,66 / 2,5, R = −0,06 / 0,185 / 0,456 et S = −2,56 / −1,475 / −0,389 Md€. Les trois soldes sont inchangés.

**C015** · [Estimation ordre de grandeur] Les trois cohortes nouvelles du dispositif Jeanbrun entraînent une perte d’impôt de 0,084 / 0,126 / 0,168. Il s’agit d’une moindre recette, sans versement additionnel aux bailleurs. Après C015, D = 0,69 / 1,365 / 2,14, R = 0,392 / 0,674 / 0,936 et S = −1,748 / −0,691 / +0,246 Md€. Les trois soldes sont inchangés.

**C016** · [Estimation ordre de grandeur] La réduction à la souscription du PEA-Industrie est plafonnée à l’impôt dû. L’enveloppe de 0,35 / 0,60 / 0,95 est une moindre recette au sens du SEC 2010 [S12, § 20.168].

**C017** · [Estimation ordre de grandeur] Le CIR restituable relève des dépenses [S12, § 20.168 et S32]. Les économies cumulées du barème de groupe et de la tranche haute valent 0,70 / 0,97 / 1,20. Les retirer aussi des ressources. Après C001, C016, C017, D = −1,15 / −0,87 / −0,55, R = −5,85 / −4,8 / −3,15 et S = −5,3 / −3,93 / −2 Md€. Les trois soldes sont inchangés.

### Dépenses déjà votées et économies revendiquées

L’écart se mesure contre le droit et les engagements existants au 23 décembre 2026. Le registre rapproche identifiant du bénéficiaire, opération physique, autorisation, payeur final, exercice et justificatif de service fait. Une annulation exige un crédit réellement ouvert, non engagé et non repris dans un autre gage. Une mesure temporaire expirée ne finance pas un programme permanent.

Le régime des meublés [S20], la taxe sur la vacance [S21] et les conditions du prêt à taux zéro [S22, S23] ne fournissent aucune recette nouvelle dans les quatre variantes révisées du logement. Le supplément de loyer [S24] reste chez les organismes concernés. Les retraits anciens de ces postes, des nuitées hôtelières ou de ressources de même origine disparaissent avec eux. Le passage des offices est déjà intégré. Les droits fiscaux antérieurs de Jeanbrun ne sont pas déduits une seconde fois.

Les dépenses de protection contre les addictions comprennent les seules phases juridiquement exécutables. Le produit des clubs et des ventes commerciales est nul à cinq ans. Les droits sur les boissons sont calculés nets de la référence et des reports de volumes. Ne pas ajouter les contributions facultatives sur l’IS aux gages de l’assemblage.

Le financement par suppression de lignes existantes est limité aux annulations effectives. La réduction des aides à l’apprentissage ne repose que sur 0,20 au centre après référence. Les crédits du CIR et les exonérations d’heures déjà repris dans un programme ne peuvent financer ni une deuxième variante, ni le redressement national.

## 5. Contrôles contre le double compte

Champ. Les 18 thèmes proposent 72 variantes mutuellement exclusives à l’intérieur de chaque thème. Les quatre programmes sont audités sur leurs sélections réelles. Après 7 règles conditionnelles de présentation, leurs soldes sont −12,109675 / −5,477264 / −9,516875 / −8,4243875 Md€ au centre dans l’ordre P1 à P4. Chaque correction est appliquée une seule fois à chaque programme concerné. Les 105 conditions sont instruites selon le choix du programme. Une synergie potentielle ne finance rien avant rapprochement des pièces.

1. Impôt sur le revenu. Les options de défense sont exclusives. Les majorations s’appliquent en proportion de la cotisation d’impôt positive initiale, sans application en cascade. Pour chaque foyer, rapprocher fiscalité de la culture, services numériques, contribution de solidarité, dispositifs sur le revenu fiscal de référence et charges déjà consommées. Vérifier les plafonds et le montant réellement imputable. Sur une même cotisation, la somme des taux n’est qu’une borne avant comportements. Les compléments de G ne peuvent financer H.

2. TVA et fiscalité des sociétés. Séparer travaux résidentiels de confort, hébergement, taux alimentaires et consommation déplacée. L’économie d’impôt sur les sociétés induite par la contribution de reconversion est déjà déduite des recettes. Les clubs ne produisent aucune TVA additionnelle retenue au budget public. Le régime commercial du cannabis reste hors période. En présence de plusieurs prélèvements sur un même entrepreneur, simuler ensemble bénéfice imposable, cotisations et plafonds.

3. Achats. Au rythme plein, le supplément des marchés de résilience vaut 28 × 50 % × 5 % = 0,700 dans le quatrième programme, contre 6 × 50 % × 10 % = 0,300 sur le périmètre civil du premier. Ces choix sont alternatifs. N’imputer aucune prime sur un lot de défense déjà financé. Le troisième programme prévoit 0,090 d’achats évités et 0,100 de conventions supprimées. Les retirer si l’achat ou la convention doit être reconstitué en dehors du périmètre. Une économie de moyens techniques ne vaut pas une économie de personnel.

4. Énergie. Reconstituer la même facture avant et après réforme, en distinguant assiette physique, taxes, soutien et bénéficiaire. Aucune ressource automatique d’enchères européennes n’est ajoutée. Appliquer ensemble les effets sur le complément national et sur les versements aux ménages. Une aide à l’équipement ne finance pas en plus la production correspondante. Séparer coût du parc, prix contractuel et prix livré par tranche de consommation [S31].

5. Crédits existants. L’économie d’apprentissage de 0,20 au centre est comptée une seule fois par C002. Les 500 conventions de plafond-depense-achats et les 48 de renovation-par-redeploiement relèvent de variantes exclusives. Rapprocher par ligne, contrat et bénéficiaire final les décisions d’annulation. Le crédit additionnel de recherche ne reçoit aucune annulation déjà utilisée. Les loyers des pôles sont des flux externes seulement si le preneur n’est pas une autre administration.

6. Eau. La chaleur collective et les contrats écologiques de bassin appartiennent à deux programmes distincts. Aucune annuité de programme ne cumule les deux barèmes. Pour un choix personnalisé, un même mètre cube d’irrigation ne peut être retenu deux fois sans définition légale des deux prélèvements, mesure des restitutions et nouvelle simulation de la demande nette par ouvrage. Après une restriction d’usage, réviser simultanément volume taxable et capacité des installations.

7. Europe. Le marché des services et la réserve civile mobilisent respectivement 0,0162 et 0,0324 de financement français central. Ces options sont mutuellement exclusives. Les services contractuels méditerranéens déjà compris dans les dons ne sont pas payés une seconde fois au titre de la formation. Une réaffectation du budget communautaire évince d’autres dépenses. N’inscrire aucune participation de l’Union sans notification de l’octroi et contrôle des aides déjà reçues.

8. Foncier et mutations. La substitution de valeur cadastrale n’est pas une recette additionnelle. Consolider les offices et leurs emprunts ensemble. Pour la baisse des droits de mutation, la compensation départementale disparaît et la moindre recette demeure. Ne pas additionner la valeur des actifs du registre des transmissions et les plus-values effectivement réalisées. Les baisses de droits dépendent des produits vérifiés de l’exercice précédent.

9. Hébergement touristique. La comparaison du dossier est remplacée au calendrier civil par la règle D066. L’année 2028 comprend les compensations, l’exploitation et les logiciels sans dégrèvement. La baisse de CFE dépend ensuite du produit net réellement liquidé. Voir §§ 13.2 et 15 et le registre P2-12. Contrôler les nuitées après changement de destination des logements.

10. Logement et rénovation. Dans P2, le recentrage de MaPrimeRénov’ de 0,50 et les 0,30 d’APL évitées n’apparaissent que comme économies de transfert. La reconduction de 0,40 en P3 vise une autre variante. Identifier chaque opération par logement, lot, opérateur, catégorie de bénéficiaire et exercice. Vérifier séparément les places réservées aux addictions et les contingents de Logement d’abord. Un financement de suivi sanitaire ne crée jamais une seconde place.

11. Salaires et cotisations. Les contributions de reconversion et de santé peuvent affecter les mêmes employeurs. Simuler les déclarations sociales par tranche et l’incidence cumulée sur le bénéfice taxable. Les 0,3582 nets du dossier P2-06 ne sont pas retenus. Le produit employeur est nul et la réserve de perte d’IS atteint 0,0512 au centre. Les crédits de parcours figurent au programme 103. Voir D034. Pour P1, le rendement de 0,435 sur pensions reste hors couverture, la moins-value de 0,045 est provisionnée. Cent cinquante mille diagnostics en 2028 au lieu de trente mille coûteraient 120 000 × 600 € = 0,072 de plus. Ce stress de calendrier ne se cumule pas avec les vagues déjà financées. La masse salariale, la réserve de trois mois et les cotisations de branche ne sont pas des gains de productivité.

12. Transport et carburants. Simuler conjointement litres, kilomètres, motorisations, détours et remboursements. Les trajets détournés d’une zone tarifée modifient aussi les autres prélèvements. Le coût d’accise lié au remplacement du thermique est déjà inclus dans kilometres-electrifies. Identifier les véhicules, bornes et trajets subventionnés par un autre secteur avant d’engager les achats.

13. Capacités partagées. Inscrire chaque équipe, salle, poste de travail, vacation et équipement au registre du porteur final. Un contrat de recherche commun exige un calendrier distinct des cours. Les places de transport scolaire, les heures de répit et les jours de réserve se vérifient par site et créneau. Croiser la spécialisation des enquêteurs avec les relèves, la disponibilité des juridictions et les personnels recrutés ailleurs. Les économies supposées d’un partage ne sont pas gagées.

14. Santé et prélèvements sur les salaires. Les quatre options sont exclusives. La cotisation santé s’applique à une base simulée de 754 Md€. Sa recette directe retranche 25 % d’impôt sur les sociétés sur la moitié de la charge. La variante du payeur unique retranche en outre la perte de taxe de solidarité additionnelle sur la baisse supposée des primes. La perte d’IS porte sur chaque euro de charge déductible une seule fois. Simuler les deux contributions du deuxième programme sur les mêmes entreprises en distinguant les salaires compris entre deux et quatre SMIC pour la reconversion. Limiter la perte d’IS cumulée aux bénéfices réellement imposables et réconcilier la base des majorations de cotisation fiscale avant mise en recouvrement. Le solde direct du secteur inclut déjà ces pertes centrales.

15. Dépollution des sols. [Estimation ordre de grandeur] Le programme 3 retient deux enveloppes distinctes pour les friches. Les pôles industriels financent 95 sites équivalents × 8 M€ = 0,760 Md€ sur les seuls terrains de production. Les communes financent 200 opérations × 1 M€ = 0,200 Md€ sur des travaux additionnels destinés au logement. Rapprocher parcelle, marché, facture, bénéficiaire final et exercice avant engagement. Pour un site mixte, ventiler les travaux communs sur métrés et purger les indemnités privées, le Fonds vert et les crédits antérieurs. Si les pôles avaient déjà réglé 20 factures de 1 M€ reprises intégralement dans la seconde enveloppe, diminuer de 0,020 Md€ l’investissement consolidé et la charge du logement. G passerait de 9,516875 à 9,496875 et la couverture prudente de 10,616875 à 10,596875. Inscrire une seule fois les travaux communs au registre des capacités physiques. Aucun chevauchement n’est établi par les seules enveloppes, le centre conserve donc les deux périmètres séparés.

### Assiettes communes et exposition industrielle

#### Incidence et capacité industrielles

Le coût de production du parc ne fixe pas le prix livré à l’usine. Le SDES [S31] observe au premier semestre 2026 un prix hors TVA de 150,0 €/MWh pour l’ensemble des entreprises. Il atteint 204,9 €/MWh entre 0,02 et 0,5 GWh par an et 72,2 €/MWh au-delà de 150 GWh. Ces classes incluent des activités non manufacturières. Les 132,7 €/MWh d’écart entre moyennes ne mesurent ni une subvention, ni le gain d’un contrat. Avant de financer un raccordement, comparer pour chaque établissement le prix de fourniture, le réseau, les taxes irrécupérables, la durée de couverture et les heures de modulation. Tester un même profil de consommation et une année météorologique identique.

[Estimation ordre de grandeur] Pour dix pôles, 180 000 logements à desservir sur quatre tranches équivalentes représentent 10 × 4 × 4 500 logements, dont une partie peut déjà exister. Exiger un inventaire de logements disponibles, de trajets et d’autorisations. Une sélection limitée à huit pôles ramène l’ordre de grandeur à 144 000 et les travaux de 3,80 à 3,04 Md€ par an à pleine charge. Réviser loyers, entretien et places de formation sur les seuls contrats effectivement signés.

### Pensions et indemnisation des reconversions

**Données observées.** La DREES [S34] recense fin 2020 environ 15,706 millions de titulaires de droits directs résidant en France. Dans la distribution des pensions brutes de droit direct, 8 % dépassent alors 3 000 € par mois et le centile supérieur commence au-delà de 5 150 €. Ces montants sont ceux de la période d’observation. Les pensions prises en compte, la majoration pour enfants et la date diffèrent de l’assiette fiscale projetée par le thème 06. Les données agrégées ne permettent pas d’en exclure les composantes exonérées personne par personne.

**[Estimation ordre de grandeur] Test d’effectif pour P1.** Conserver uniquement l’effectif indicatif de 15,706 millions × 8 % ≈ 1,256 million, sans projeter les pensions de 2020. À cet effectif, une base taxable annuelle de 18,85 Md€ exige un dépassement net moyen de 18,85 milliards / (1 256 480 × 12) ≈ 1 250 € 2026 par mois. La base centrale de 24 Md€ en demanderait environ 1 592. À 1 000 € par mois et par personne, la base tombe à 15,078 Md€ et le solde de la fin de carrière à 0,02 × 15,078 − 0,045 − 0,332 ≈ −0,075. Le test de financement retient par prudence 15 Md€. La stabilité de l’effectif n’est pas présumée. Revalorisations, renouvellement des cohortes, mois de droits et exclusions modifient simultanément les deux facteurs. Le rapprochement des individus entre régimes et déclarations fiscales demeure nécessaire.

**Données observées.** France Travail [S35] indique, pour les entrées en formation de 2025 des personnes hors obligation d’emploi, 251 heures en moyenne avec une aide individuelle à la formation et 512 heures tous financements confondus. Ces durées concernent deux populations différentes de la cohorte visée ici. Selon l’Unédic [S36], l’allocation en formation dépend des droits disponibles et, sous conditions, de prolongations. La durée pédagogique ne suffit donc pas à établir le versement complémentaire.

**[Estimation ordre de grandeur] Test de durée de reconversion, P2-06.** Pour 40 000 formations à 20 € l’heure, substituer 251 ou 512 heures aux 300 heures du centre modifie le besoin de −0,0392 ou +0,1696. Avec un relais de 4 000 € pour 16 000 personnes et 512 heures, la dépense totale atteindrait 0,3376 + 0,1696 + 0,0304 = 0,5376. Le besoin avec réserve d’IS serait de 0,5888. Le programme 103 ne provisionne aucun de ces deux suppléments. Ramener le plafond d’admissions à 50 238 pour 0,3376 à 6 720 € par parcours hors droits antérieurs. Réexaminer les durées, les crédits et la ventilation avant la décision.

## 6. Déficit, trésorerie et exposition du bilan public

Les sections 3 à 6 suivent le périmètre des dossiers. Les produits et économies mentionnés dans cette référence sont soumis à une nouvelle décision, ligne par ligne, au registre. En particulier, les primes industrielles de P4 sont écartées. Le surcoût des deux défaillances vaut 4,674 en régime civil. Les loyers des offices et les droits sur les transmissions sont également écartés. La rémunération des avances et des offices passe intégralement dans la charge nationale.

Le besoin de trésorerie additionnel est présenté en positif. [Estimation ordre de grandeur] B_cash = −S + acquisitions financières nettes + variation des créances fiscales recouvrables + autres décalages de paiement − ressources de trésorerie non déjà prises en compte. Le besoin brut de l’émetteur ajoute les remboursements de principal et autres opérations de financement. La variation de dette de Maastricht tient compte du financement effectif, des actifs mobilisés et des ajustements stock-flux. Les émissions refinançant une échéance ne constituent pas une dépense SEC supplémentaire [S05, S06, S10].

Industrie sous contrôle national. Sur dix opérations annuelles de 0,50, le programme classe 2,50 en transferts et 2,50 en titres financiers, sous l’hypothèse d’une perspective crédible de rendement de marché. Au centre, le secteur mobilise 3,50 de déficit et 2,50 de titres, soit 6,00 de trésorerie. Reclasser l’intégralité des titres en transfert détériore le solde de 2,50 et ramène simultanément l’opération financière à zéro. Le besoin de trésorerie reste 6,00. Si les pertes d’exploitation persistent quatre ans, le besoin passe à 6,80 avant reclassement.

Nucléaire. Distinguer emprunts garantis hors des administrations, bonifications déjà inscrites, provisions éventuelles et pertes réalisées. Un prêt privé ou extérieur aux APU reste en dehors du besoin de trésorerie de l’État si aucun tirage public ni appel de garantie n’est établi. Contrôler l’emprunteur et le risque final avant engagement. Les tirages de la Caisse des dépôts de 0,8 / 1,6 / 2,4 / 3,2 / 4 Md€ sans remboursement laissent 8 Md€ au début de 2032 et 12 à la fin. Sur la moyenne de 10 Md€, la bonification de 3 % coûte 0,30, déjà comptée. À poursuite inchangée de 4 par an jusqu’à fin 2037, le stock serait de 32, l’encours moyen du dernier exercice de 30 et la bonification de 0,90 avant remboursement. La surcharge de 0,60 à l’horizon 2037 exige des crédits distincts. Aucune production nouvelle d’EPR2 n’est créditée à ces deux échéances.

Garanties industrielles. Quinze milliards tirés au plafond donnent 15 × 3,5 % × 60 % = 0,315 de perte moyenne, 0,030 de gestion et 0,150 de primes. La charge nette est 0,195. Une défaillance simultanée de deux filières donne 6 × 80 % + 9 × 3,5 % × 60 % = 4,989 de pertes et réduit les primes à 0,090. L’écart défavorable est 4,989 − 0,315 + 0,150 − 0,090 = 4,734. La perte centrale est remplacée. Les sommes appelées, les recouvrements et les pertes définitives n’ont pas le même calendrier.

Offices fonciers. Le compte historique consolide 1,500 d’achats de terrains, les loyers de 0,045 et les intérêts de 0,018. Le solde −3,489 se rapprochait de 3,216 de besoin des autres administrations et de 0,300 de tirages de l’office par une hausse des liquidités de 0,027. Dans le compte civil, aucun loyer n’est retenu. La contribution au dépôt est nulle et les intérêts entrent dans le portefeuille national. L’emprunt de 0,300 ne s’ajoute ni aux recettes ni à l’endettement déjà calculé à partir du solde. Une sortie du périmètre APU demanderait de réexaminer le transfert en capital de 1,200 et les engagements publics.

Dans le deuxième programme, comptabiliser la seule variation du stock d’avances récupérables au titre du dividende climatique. Les quatre roulements annuels sur des encours de 0,12625 / 0,25250 / 0,37875 / 0,505 / 0,505 totalisent des avances brutes de 0,505 / 1,010 / 1,515 / 2,020 / 2,020. Après remboursements, le flux additionnel est nul la dernière année. La charge de 3 % sur 0,505 = 0,01515 est déjà déduite dans le secteur et exclue d’un second prélèvement d’intérêts. Dans le quatrième, la hausse de créances fiscales de 0,02625 au cinquième exercice s’ajoute à G. L’intégralité des droits est déjà comprise dans la recette. Une perte de recouvrement définitive relève du solde. Les réserves de groupements d’employeurs, les contributions privées de branche et les investissements de stockage à risque privé ne sont pas des ressources budgétaires publiques.

Engagements différés. Les cinq cohortes de contrats écologiques laissent 0,900 sur 2033–2036. Pour les partenariats méditerranéens, deux nouvelles conventions par an sur cinq ans impliquent 30 années de présence cumulées. Dépense 2028–2032 de 0,060 de fonctionnement, 0,030 d’équipement et 0,600 de transferts, soit 0,690. Les dons restant à payer après 2032 représentent 20 tranches × 20 M€ = 0,400 si les services futurs sont rendus. Les enquêtes de sortie du ministère sont engagées à la clôture de la convention et payées sur livraison l’année suivante. Deux enquêtes à 0,20 M€ chacune ajoutent 0,0004 Md€ par an sur 2033–2037. Restes à payer à fin 2032 de 0,4004 et dépenses totales, fonctionnement courant compris, de 0,1764 / 0,1324 / 0,0884 / 0,0444 / 0,0004. Le cumul de 2027 à 2037 est de 1,132 Md€. Les dépenses européennes et les renouvellements informatiques suivent leurs calendriers propres.

#### Garanties industrielles par cohorte

[Estimation ordre de grandeur] Le compte de comparaison conserve le test au plafond de 15 Md€. La trajectoire alternative suppose 3 Md€ de nouveaux tirages en début d’année, aucune échéance avant six ans, puis la sortie des défauts à la fin de chaque exercice. Pour une cohorte j encore vivante à la date t, l’exposition avant les défauts de l’année vaut 3 × 0,965ᵗ⁻ʲ. Les primes valent 1 % de l’exposition et les pertes après recouvrement 3,5 % × 60 %. Les frais de gestion restent de 0,030 Md€ par an.

| Année | 2028 | 2029 | 2030 | 2031 | 2032 | Exposition | Primes | Défauts bruts | Perte nette de recouvrement | Coût avec frais après primes |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2028 | 3,0000 | 0,0000 | 0,0000 | 0,0000 | 0,0000 | 3,0000 | 0,0300 | 0,1050 | 0,0630 | 0,0630 |
| 2029 | 2,8950 | 3,0000 | 0,0000 | 0,0000 | 0,0000 | 5,8950 | 0,0590 | 0,2063 | 0,1238 | 0,0948 |
| 2030 | 2,7937 | 2,8950 | 3,0000 | 0,0000 | 0,0000 | 8,6887 | 0,0869 | 0,3041 | 0,1825 | 0,1256 |
| 2031 | 2,6959 | 2,7937 | 2,8950 | 3,0000 | 0,0000 | 11,3846 | 0,1138 | 0,3985 | 0,2391 | 0,1552 |
| 2032 | 2,6015 | 2,6959 | 2,7937 | 2,8950 | 3,0000 | 13,9861 | 0,1399 | 0,4895 | 0,2937 | 0,1838 |

Les cinq premières colonnes chiffrées identifient le millésime de tirage. Les défauts bruts mesurent le capital défaillant et la perte suppose 40 % de récupération. Les appels effectifs peuvent être décalés. La sortie des prêts en défaut réduit l’exposition de 2032 à 13,9861 Md€ et le coût net à environ 0,184 Md€, contre 0,195 au plafond. Le stress simultané de deux filières se calcule sur la référence au plafond, sans cumul avec la trajectoire des survivants.

## 7. Cadre macroéconomique de simulation

### 7.1. Références empiriques des multiplicateurs

La réestimation du modèle Mésange par la Direction générale du Trésor et l’Insee fournit deux références utiles pour l’économie française.

| Écart de PIB réel induit par un choc permanent de 1 point de PIB | 1 an | 2 ans | 3 ans | 5 ans | 10 ans |
|---|---:|---:|---:|---:|---:|
| Investissement public non gagé | 1,31 | 1,38 | 1,22 | 0,93 | 0,57 |
| Dépense publique composite | 0,78 | 1,06 | 1,03 | 0,86 | 0,53 |

Sources — [DG Trésor et Insee, 2017, modèle Mésange, variante d’investissement public, p. 104](https://www.tresor.economie.gouv.fr/Articles/6a2dad15-9ce3-4cdd-986d-857cb6dfb75c/files/1905c60b-391d-4389-a1b5-ee103895cb73#page=104) et [DG Trésor et Insee, 2017, variante composite de dépense publique, p. 107](https://www.tresor.economie.gouv.fr/Articles/6a2dad15-9ce3-4cdd-986d-857cb6dfb75c/files/1905c60b-391d-4389-a1b5-ee103895cb73#page=107).

Ces résultats incorporent déjà des comportements de consommation, des importations supplémentaires et des effets de prix. Leur utilisation directe interdit de retrancher une seconde fois les mêmes fuites.

La Direction générale du Trésor rappelle également les limites d’une simulation d’investissement générique qui ne modélise pas explicitement un gain supplémentaire de productivité du capital public.

Source — [DG Trésor, 2024, présentation du module Mésange Vert, p. 27](https://www.tresor.economie.gouv.fr/Articles/7b1004b8-1182-4ec9-b01d-3c386e6be026/files/a1ce02b3-f58e-470b-8506-e55ae6616647#page=27).

### 7.2. Ce que changent les nouvelles décisions

**[Estimation ordre de grandeur]** La trajectoire civile superpose des variations de flux. Une mesure versée en continu pendant cinq ans déclenche une seule réponse à un échelon. Une suppression en 2032 déclenche une réponse de signe inverse, même si les effets des versements antérieurs se prolongent. Pour chaque famille k, l’effet en t vaut la somme des variations annuelles du poste réel depuis 2028, multipliées par sa réponse à l’horizon t − année de variation + 1.

Les réponses de la DG Trésor et de l’Insee en 2017 [S13, S14, document Mésange, PDF p. 104, 107, 114, 117 et 119] intègrent déjà consommation, épargne et importations. Interpolation linéaire de l’an 4. Le test d’investissement correspond à un investissement générique réellement livré. La baisse d’IR est un repère de revenu disponible pour les transferts en espèces. Les hausses de CSG et de TVA ont le signe opposé aux impulsions positives du tableau. La simulation d’un allègement de CSG est inversée par hypothèse locale de symétrie.

| Type de flux réel | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|
| Fonctionnement | 1,0578 | 1,2343 | 1,1470 | 1,0224 | 0,8978 |
| Investissement productif | 1,3100 | 1,3800 | 1,2200 | 1,0750 | 0,9300 |
| Transferts et revenu disponible | 0,4100 | 0,8300 | 0,8800 | 0,8450 | 0,8100 |
| CSG | 0,4100 | 0,8400 | 0,9000 | 0,8550 | 0,8100 |
| TVA | 0,3200 | 0,6600 | 0,7200 | 0,7650 | 0,8100 |

Le choc composite de Mésange comprend 8 % d’investissement, 46 % de prestations en espèces et 46 % de rémunérations, de prestations en nature et de consommations intermédiaires. Le fonctionnement implicite est donc (composite − 0,08 × investissement − 0,46 × transferts) / 0,46. Par construction ces trois colonnes retrouvent la variante composite. Cette décomposition est une hypothèse identifiable, avec une sensibilité commune de 75 et 125 % au § 14. Elle ne prétend pas identifier la réponse spécifique de chaque recrutement.

Retirer du calcul de demande les terrains existants, les apports et provisions sans commande, la bonification de financement ainsi que les versements extérieurs identifiés. Les autres recettes sectorielles diminuent le revenu disponible, pertes comprises avec leur signe. Le dividende carbone annule alors sa collecte dans l’impulsion agrégée. Il peut redistribuer fortement entre ménages. Le modèle ne valorise ni gain de productivité immédiat ni hausse des ventes de cannabis. Les sections d’offre ci-dessous précisent les conditions d’un éventuel gain futur.

### 7.3. Assiettes et retour de l’activité

**[Estimation ordre de grandeur]** Pour une ligne sectorielle, le rendement statique annuel vaut assiette × coefficient × fraction déployée. Le produit direct net multiplie ce résultat par une part conservée, ou suit les règles nationales du § 13. Les corrections de base décrivent l’évitement, les substitutions entre produits, les exonérations et les interactions à conjoncture inchangée. Les prix de biens achetés par les administrations sont consolidés dans le point de TVA. L’érosion liée aux anciens droits sur carburants reste une moins-value. Un prélèvement dont la base n’est pas démontrée reste à zéro dans le compte retenu.

Le PIB réel est la tendance augmentée des effets des impulsions. Les prélèvements déjà en place réagissent à l’écart de production à élasticité unitaire, soit ΔPO en Md€ 2026 = 44,4 % × ΔPIB réel, en référence à la part 2027 [S25]. Ce terme agrégé ne s’applique ni au stock des nouveaux barèmes ni au montant des recettes non fiscales. Les élasticités déclaratives sont traitées comme des transferts d’assiette à production donnée. Une même perte identifiée sur un volume physique ne revient pas comme choc de production autonome. Le modèle ne résout pas simultanément les salaires, la composition de la dépense, les prix et les importations. Les taux effectifs de prélèvement et le chômage devront être réestimés en exécution.

### 7.4. Calendrier et limites de l’exercice

**[Estimation ordre de grandeur]** 2027 est l’ancrage budgétaire commun, sans flux discrétionnaire nouveau. Les crédits d’amorçage antérieurs sont reportés sur 2028 sans reprendre les recettes théoriques de 2027. Leur report accroît les dépenses du premier exercice. Le regroupement des tranches suppose une exécution rapide et ne garantit aucune capacité matérielle. Un retard de livraison implique de décaler les volumes, les financements conditionnels et les recettes associées.

Le registre décrit les 72 profils. Les montants primaires civils sont avant économies et hors intérêts. Les économies reclassées du CIR, des APL, de MaPrimeRénov’, de l’apprentissage et des conventions ou achats sont retirées au seul niveau documenté. La grille de dépenses courantes et d’investissement n’applique une montée par cinquièmes qu’en l’absence de meilleure information. Le fonctionnement et l’investissement du thème 11 sont décalés d’un an pour cinq annuités. Les fonds viticoles s’éteignent en 2031, sans rattrapage de 2027. Les fonds de transition, les crédits robotisation, le soutien locatif, les droits temporaires de mutation et le renouvellement des sites de calcul suivent leur propre date.

Le déflateur convertit les montants additionnels en euros courants de l’exercice. La recette nationale est la ressource tendancielle plus les nouveaux prélèvements directs, les pertes et les retours sur PIB. La dépense primaire est sa tendance plus les coûts civils, les revalorisations induites et les économies en sens inverse. Les effets de la fiscalité indirecte sur certains revenus revalorisés sont isolés dans le compte des politiques. Le déflateur commun reste exogène. Ces choix rendent comparables les options sans transformer la simulation en prévision d’inflation.

### 7.4 bis. Sensibilité à la définition du choc de TVA

**[Estimation ordre de grandeur]** Mésange [S13, PDF p. 114, § 4.1.5, mise en œuvre] normalise l’impulsion sur le supplément initial de TVA hors achats publics. Le choc porte sur l’ensemble des emplois taxables. Son application à la seule hausse du taux normal constitue une approximation. Le compte central utilise donc la TVA statique consolidée, avant indexation. La réaction des revenus ne réduit pas une deuxième fois ce choc. Les dépenses indexées et les retours sociaux directs demeurent des postes budgétaires séparés. En sensibilité, utiliser la TVA après ces interactions pour le seul calcul d’activité. Les autres écritures demeurent les mêmes.

Effets en 2032 sur le PIB réel et les prélèvements en Md€ 2026, puis dette en % du PIB. Les écarts mesurent le risque de transposer une réponse agrégée à des assiettes différentes. Pour P2, le choc initial accroît la baisse de PIB d’environ 1,90 Md€ et les pertes de prélèvements de 0,84 par rapport à la convention après indexation.

| Choix | PIB avec choc initial | PIB après indexation | Retour initial | Retour après indexation | Dette centrale | Dette après indexation |
|---|---:|---:|---:|---:|---:|---:|
| P1 | −38,172 | −37,173 | −16,948 | −16,505 | 132,248 | 132,167 |
| P2 | −36,325 | −34,424 | −16,128 | −15,284 | 131,671 | 131,515 |
| P3 | −33,522 | −32,283 | −14,884 | −14,334 | 131,259 | 131,156 |
| P4 | −36,636 | −35,164 | −16,267 | −15,613 | 131,382 | 131,258 |

### 7.5. Effet sur le PIB potentiel après 2032

L’investissement peut améliorer durablement la production si l’actif réduit un coût de transport, augmente la capacité électrique disponible, améliore une qualification ou permet une production additionnelle.

**[Estimation ordre de grandeur]**

> K(t) = (1 − δ) × K(t−1) + investissement livré en t

> Variation du PIB potentiel en t = ρ × capital utile en t

Le modèle propose de tester trois rendements économiques annuels de 0 / 3 / 6 % et trois hypothèses de dépréciation de 2 / 4 / 8 %, adaptées à la nature des actifs.

Le rendement nul doit être conservé lorsque l’investissement remplace un équipement existant sans gain de capacité, reste inutilisé ou manque de personnel.

Un gain potentiel ne sera retenu dans la trajectoire 2033–2037 qu’après établissement de quatre éléments :

1. la livraison de l’actif ;
2. son utilisation additionnelle ;
3. le financement de son entretien ;
4. l’existence d’un effet productif mesurable.

---

## 8. Contraintes extérieure, monétaire et productive

### 8.1. Balance commerciale et fuite par les importations

En octobre 2026, les données mensuelles corrigées de la Banque de France font ressortir les soldes suivants.

| Poste | Solde mensuel, Md€ |
|---|---:|
| Biens | −7,7 |
| Dont énergie | −5,3 |
| Dont biens hors énergie | −2,4 |
| Services | +6,2 |
| Biens et services | −1,5 |
| Transactions courantes | −3,4 |

Sources — [Banque de France, 2026, Stat Info, balance des paiements d’octobre](https://www.banque-france.fr/system/files/webstats/Balance_des_paiements_202610_20261207/FR_Stat_Info_Balance_des_paiements_de_la_France_202610.pdf#page=1) et [Banque de France, 2026, publication détaillée d’octobre](https://www.banque-france.fr/index.php/fr/statistiques/balance-des-paiements/balance-des-paiements-de-la-france-2026-10).

Ces observations mensuelles ne sont pas annualisées. Elles justifient néanmoins un suivi spécifique du contenu importé des politiques de relance et de souveraineté.

L’Insee estime à 18,7 % le contenu importé de la consommation effective des ménages en 2015. Les biens manufacturés présentent un contenu importé sensiblement supérieur à celui de nombreux services.

Sources — [Insee, 2019, Insee Première n° 1756, figure 1](https://www.insee.fr/fr/statistiques/4166056?sommaire=4167500) et [Insee, 2018, Note de conjoncture de juin, méthode de calcul des importations directes et indirectes](https://www.insee.fr/fr/statistiques/fichier/3567845/062018_ndc.pdf#page=56).

[Estimation ordre de grandeur] ΔM = μF × F* + μI × I* + μC × (1 − s) × (T* − R). La variation du solde extérieur vaut ΔX − ΔM.

La convention initiale fixe ΔX = 0. Elle pourra être révisée lorsqu’une production exportable additionnelle ou une substitution effective aux importations sera établie.

Un résultat négatif de ΔM traduit notamment une compression de la consommation provoquée par les prélèvements. Sa valeur économique dépend du coût supporté par les ménages et les entreprises.

Les contrôles prioritaires concernent les processeurs, véhicules, équipements électriques, combustibles, machines, matériaux de construction et prestations étrangères.

La provenance de l’assemblage final ne suffit pas à mesurer le contenu national. Le calcul doit également intégrer les composants et consommations intermédiaires importés.

Les 0,34 TWh supplémentaires de `kilometres-electrifies` ne réduiront la facture pétrolière qu’à hauteur des kilomètres thermiques effectivement remplacés.

Les substitutions industrielles de `souverainete-ue` et `transformation-proteines` ne deviennent des économies de devises qu’après qualification, production et vente.

Les transferts méditerranéens de 0,200 Md€ au centre sont intégralement exclus de la demande française tant qu’aucune commande nationale additionnelle n’est constatée.

### 8.2. Épargne et comportement des ménages

Les taux d’épargne moyens prévus de 17,6 % en 2026 et 17,4 % en 2027, rapportés par le HCFP, ne permettent pas de déterminer directement le comportement marginal des ménages bénéficiaires.

Le modèle retient une épargne marginale de 65 / 40 / 20 % dans les scénarios de transmission faible à forte.

**[Estimation ordre de grandeur]** Au centre, un transfert monétaire additionnel de 1 Md€ entraîne au premier tour :

> Consommation = 1 × (1 − 0,40) = 0,600

> Importations = 0,600 × 0,20 = 0,120

> Demande intérieure = 0,600 − 0,120 = 0,480

Les ménages contraints en liquidités peuvent consommer davantage. Une aide patrimoniale, un désendettement ou un transfert à un ménage disposant d’une épargne abondante peuvent produire une transmission plus faible.

Pour `fiscalite-dividende`, les pertes de revenu dues aux accises et les gains du dividende devront être simulés par décile, territoire et dépendance automobile.

Pour `pacte-retraite-branche`, les flux privés supplémentaires atteignent 0,540 Md€ en 2032 dans les pièces.

**[Estimation ordre de grandeur]**

| Part d’épargne réellement additionnelle | Réduction maximale de consommation contemporaine |
|---|---:|
| 0 % | 0 |
| 50 % | 0,270 Md€ |
| 100 % | 0,540 Md€ |

La substitution à une épargne déjà constituée réduit cet effet. Les cotisations privées et les actifs accumulés restent hors recettes publiques.

### 8.3. Offre disponible et inflation sectorielle

Le cadrage national combine croissance faible, recul de l’investissement et inflation sous-jacente prévue à 2,6 % en 2027.

Une capacité inutilisée dans l’économie générale peut coexister avec des pénuries localisées de personnel, d’électricité, de matériaux ou de créneaux de chantier.

**[Estimation ordre de grandeur]** Le volume exécutable d’un programme doit être borné par sa contrainte la plus restrictive.

> Volume exécutable = minimum des quatre capacités suivantes en unités de projet, volume financé, travail qualifié disponible / travail par unité, volume raccordable et volume de chantier réalisable.

Le multiplicateur doit être appliqué au volume effectivement réalisable.

À enveloppe nominale constante, une hausse sectorielle des prix réduit le volume achetable selon :

> Perte de volume = 1 − 1 / (1 + inflation sectorielle)

| Hausse du coût unitaire | Perte de volume à enveloppe constante |
|---|---:|
| 10 % | 9,1 % |
| 20 % | 16,7 % |
| 30 % | 23,1 % |

À volume obligatoire constant, le coût supplémentaire vaut :

> Surcoût = assiette exposée × inflation sectorielle

Les deux traitements sont alternatifs pour une même tranche. Les appliquer simultanément conduirait à compter deux fois le renchérissement.

### 8.4. Douze goulots de ressources

La matrice d’interdépendances identifie douze ressources dont l’allocation conditionne l’exécution des programmes.

| Ressource | Contrôle macroéconomique et opérationnel | Conditions principales |
|---|---|---|
| Puissance électrique ferme | Réservation par poste, date et régime de secours, notamment pour le calcul public | D001, D004, D077 |
| Eau nette en étiage | Bilan des prélèvements et restitutions utilisables par bassin et saison | D007, D072, D089 |
| Foncier et logements | Adresse, disponibilité, trajet et affectation unique par bénéficiaire | D011, D050, D099 |
| BTP et génie civil | Planification par bassin et trimestre des travaux ferroviaires, nucléaires, fonciers, pénitentiaires et de rénovation | D029, D049, D067 |
| Ingénieurs, techniciens et formateurs | Réservation des heures de formation, de production et de contrôle indépendant | D012, D039, D105 |
| Soignants et aides à domicile | Tableau des gardes, remplacements, qualifications et déplacements | D021, D043, D047, D060 |
| Magistrats, greffiers et insertion | Charge de travail par juridiction et étape procédurale | D053, D057, D097 |
| Maîtrise d’ouvrage locale | Propriétaire, instructeur, acheteur, exploitant et entretien financé | D006, D022, D067, D075 |
| Spécialistes des systèmes publics | Disponibilité des équipes de développement, de contrôle et d’astreinte | D054, D066, D068, D103 |
| Conducteurs et services de transport | Capacité réelle aux heures de prise et de fin de poste | D025, D098 |
| Assiettes fiscales et crédits récurrents | Microsimulation commune des prélèvements et des annulations de crédits | D018 à D023, D034, D043 à D048, D076, D081, D084 |
| Expertise européenne et internationale | Équipe, calendrier et fondement propres à chaque régime ou négociation | D002, D010, D014, D063, D070, D073, D079, D096 |

Le cas de `droit-tirage-domicile` illustre directement cette contrainte. Le ratio de 27 296 équivalents temps plein pour 36 millions d’heures de prestation inclut l’organisation et les déplacements ordinaires. Le test de planning du § 15 exige 40 672 postes avec les détours et la réserve. Le ratio calculé sur les heures payées ne suffit donc pas pour dimensionner les équipes.

**[Estimation ordre de grandeur]** Une disponibilité limitée à 80 % laisse :

> 36 millions × 20 % = 7,2 millions d’heures non couvertes

Une augmentation du prix de l’heure ou du salaire ne résout cette insuffisance que si elle permet effectivement de recruter et de fidéliser du personnel supplémentaire.

### 8.5. Contrainte monétaire

Le taux souverain français dépend du taux de référence européen, de la prime propre à la France et des caractéristiques de maturité et d’instrument.

> Taux français = taux allemand + écart de taux français + effet propre à l’instrument

Une hausse générale des taux européens et un élargissement de la prime française peuvent se produire simultanément.

Le modèle ne suppose aucune accommodation monétaire automatique des dépenses françaises. Il ne retient pas davantage de relation mécanique entre un milliard de déficit supplémentaire et une hausse déterminée du spread.

La crédibilité de la trajectoire, la nature des actifs financés, les engagements conditionnels et la capacité politique à respecter le financement annoncé constituent des facteurs de risque à suivre.

---

## 9. Dynamique de dette et stress obligataires

### 9.1. Équation de dette publique

Soient :

- d(t), la dette brute consolidée rapportée au PIB ;
- i(t), le taux d’intérêt apparent nominal sur la dette ;
- g(t), la croissance nominale du PIB ;
- p(t), l’excédent primaire rapporté au PIB, positif lorsque les recettes dépassent les dépenses hors intérêts ;
- a(t), les ajustements stock-flux rapportés au PIB.

La dynamique de dette s’écrit :

> d(t) = d(t−1) × (1 + i(t)) / (1 + g(t)) − p(t) + a(t)

La variation annuelle du ratio est donc :

> Δd(t) = d(t−1) × (i(t) − g(t)) / (1 + g(t)) − p(t) + a(t)

L’excédent primaire stabilisant vaut :

> Solde primaire stabilisant = d(t−1) × (i(t) − g(t)) / (1 + g(t)) + a(t)

La croissance nominale résulte de la croissance réelle et du déflateur du PIB.

> 1 + g(t) = (1 + croissance réelle) × (1 + hausse du déflateur du PIB)

Le taux apparent évolue progressivement au rythme des refinancements. Le remplacer directement par le TEC 10 courant surestimerait la transmission immédiate du choc de taux.

### 9.2. Solde primaire stabilisant

**[Estimation ordre de grandeur]** Le scénario illustratif retient une dette initiale de 122 % du PIB, une croissance réelle de 1 %, un déflateur de 2 % et des ajustements stock-flux nuls.

> g = (1,01 × 1,02) − 1 = 3,02 %

| Taux apparent nominal | Excédent primaire stabilisant | Effort par rapport au déficit primaire 2027 d’environ 2,1 points |
|---|---:|---:|
| 3,5 % | +0,57 point de PIB | 2,67 points de PIB |
| 4,5 % | +1,75 point de PIB | 3,85 points de PIB |

Exemple de calcul au taux apparent de 3,5 % :

> Solde primaire stabilisant = 122 × (0,035 − 0,0302) / 1,0302 ≈ 0,57

Ces résultats montrent la sensibilité de la stabilisation à l’écart entre taux et croissance.

Le HCFP, 2026, S02, paragraphes 113 à 115, signale également des ajustements stock-flux positifs liés notamment aux décotes et au financement nucléaire. Leur incorporation augmenterait le solde primaire requis à hypothèses inchangées.

### 9.3. Scénarios de spread

La photographie de marché du 21 décembre utilise le TEC 10 de 4,54 % et un écart indicatif de 129 points de base. Le compte civil de la section suivante applique les chocs à son taux d’émission prospectif de 4,80 %.

| Choc hypothétique | Référence allemande | Spread français | Taux français résultant |
|---|---:|---:|---:|
| Référence du 21 décembre 2026 | 3,25 % | 129 pb | 4,54 % |
| Élargissement de 50 pb | 3,25 % | 179 pb | 5,04 % |
| Élargissement de 100 pb | 3,25 % | 229 pb | 5,54 % |
| Élargissement de 200 pb | 3,25 % | 329 pb | 6,54 % |
| Taux allemand +50 pb et spread +100 pb | 3,75 % | 229 pb | 6,04 % |

**[Estimation ordre de grandeur]** Ces scénarios mesurent l’exposition à un mouvement des conditions de financement. Ils ne constituent pas une prévision de la réaction des marchés à l’un des quatre programmes.

### 9.4. Exposition des encours et des nouveaux emprunts

**[Estimation ordre de grandeur]** Le taux marginal central de 4,8 % reprend l’hypothèse gouvernementale pour l’OAT à dix ans fin 2027 [S02, § 16]. Il est maintenu pour les flux futurs à défaut d’une courbe à terme garantie. Les deux stress permanents, à 5,3 et 5,8 %, démarrent en 2028. Le taux de référence sur l’ancien stock est la charge 2027 divisée par la moyenne des stocks de fin 2026 et 2027. Les écarts de spread déjà inclus dans le taux français ne sont pas ajoutés une deuxième fois.

Le bulletin de l’AFT [N01] donne fin octobre 2026 une maturité moyenne de huit ans et 139 jours, 2 921 Md€ négociables et 216 Md€ de titres courts. Les tombées des obligations recensées en 2028–2032 sont 239,096 / 295,967 / 215,927 / 215,962 / 221,422 Md€. Le modèle les conserve comme échéancier observable. Les titres courts basculent une seule fois en 2028. Le reste de la dette des APU de fin 2027, y compris les émissions intervenues depuis la photographie, change de taux à raison de (dette 2027 − 2 921) / (8 + 139 / 365) par an. Ce prorata est une approximation appliquée au seul résidu. Il ne faut pas diviser une deuxième fois le portefeuille obligataire par la durée moyenne.

Les rachats, réouvertures, nouveaux emprunts locaux, titres indexés, dates exactes de coupon et l’écart de taux entre BTF et OAT restent des incertitudes. Le programme AFT 2027 de 340 Md€ à moyen et long terme nets des rachats [S05] porte sur l’État. Le besoin brut présenté ici inclut aussi d’autres administrations. Le stock révisé ne paie le choc qu’une fois, même si un bon court tourne plusieurs fois.

### 9.5. Identité de dette, coupon et emprunt

**[Estimation ordre de grandeur]** Soit B le stock à l’ouverture, P le solde primaire signé et A les opérations hors solde. L’ancien encours moyen V vaut la dette de 2027 diminuée des remboursements déjà intervenus et d’une demi-tombée de l’exercice. Avec i₀ le coût du stock ancien et i₁ le taux marginal, la charge est I = [i₀ × V + i₁ × (B − V + (A − P) / 2)] / (1 − i₁ / 2). Cette résolution intègre le financement des intérêts de l’exercice à mi-année. Le taux OAT ne s’applique jamais au stock entier dès la première année.

Solde = P − I. Dette en clôture = B − solde + A. Le besoin brut à moyen et long terme simulé additionne à la variation nette de dette les seules tombées obligataires et la fraction longue approximée du résidu. Les renouvellements de BTF se font séparément. Les flux d’intérêts des offices et de l’avance climatique sont retirés des dépenses primaires avant ce calcul. Les émissions n’entrent jamais dans les recettes et rembourser le principal n’alourdit pas le déficit.

Les opérations financières additionnelles comprennent les prises de participation et les variations d’avances et de créances admises. La variation de dépôt de P1 liée aux anciens loyers des offices est annulée. Les achats de titres sont des flux libellés aux prix de l’exercice. La variation nominale d’une avance de volume V et d’indice de prix p est p(t) × V(t) − p(t−1) × V(t−1). Le profil de référence en euros constants donne la variation de volume. Les différés fiscaux éventuels seraient remboursés en cinq parts nominales de la créance d’origine. Les hypothèses de P4 écartent cette créance.

**[Estimation ordre de grandeur]** Dans P2, le quart des droits carbone atteint 0,503532 Md€ 2026 en 2031 et 2032. L’indice de prix progresse de 1,10516324 à 1,12726650. Le décaissement supplémentaire de 2032 est de 0,503532 × (1,12726650 − 1,10516324) = 0,011130 Md€ courants. La somme des cinq flux correspond exactement à l’encours de clôture. Le tableau national distingue l’ajustement des comptes primaires.

Aucun placement de dette n’est assuré par le calcul. Avant une tranche, le Trésor rapproche adjudications réalisées, échéances à douze mois, liquidités des organismes et engagements hors bilan. Si la marge de financement manque, geler les nouveaux lots facultatifs et faire voter une rectification. Un appel de garantie, une recapitalisation non marchande ou une concession requalifiée déclenche une nouvelle consolidation.

| Année | Tombées OAT | Court terme revalorisé | Autres stocks repris | Nouveaux encours moyens P1 | P2 | P3 | P4 |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2028 | 239,096 | 216 | 107,043 | 362,93 | 361,33 | 359,91 | 359,05 |
| 2029 | 295,967 | 0 | 107,043 | 1015,10 | 1011,85 | 1006,42 | 1005,10 |
| 2030 | 215,927 | 0 | 107,043 | 1559,89 | 1555,17 | 1546,61 | 1545,20 |
| 2031 | 215,962 | 0 | 107,043 | 2077,78 | 2069,54 | 2059,95 | 2057,79 |
| 2032 | 221,422 | 0 | 107,043 | 2613,20 | 2599,00 | 2588,61 | 2587,32 |

## 10. Compatibilité avec les règles budgétaires européennes

### 10.1. Cadre applicable

Les références européennes retenues sont un déficit public de 3 % du PIB et une dette publique de 60 % du PIB.

Source — [Eurostat, 2026, National accounts — an overview](https://ec.europa.eu/eurostat/statistics-explained/index.php?title=National_accounts_-_an_overview).

La France relève de la procédure concernant les déficits excessifs, avec une échéance de correction en 2029 dans le cadre documenté par le modèle.

Source — [Commission européenne, 2025, communication COM(2025) 951](https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX%3A52025DC0951).

La recommandation du Conseil du 21 janvier 2025 approuvant le plan français fixe les plafonds suivants de progression nominale des dépenses nettes.

| Exercice | Progression annuelle maximale | Progression cumulée maximale depuis 2023 |
|---|---:|---:|
| 2025 | 0,8 % | 4,6 % |
| 2026 | 1,2 % | 5,8 % |
| 2027 | 1,2 % | 7,1 % |
| 2028 | 1,2 % | 8,4 % |
| 2029 | 1,1 % | 9,5 % |

Source — [Conseil de l’Union européenne, 2025, recommandation du 21 janvier, annexe I](https://eur-lex.europa.eu/legal-content/FR/TXT/PDF/?uri=OJ%3AC_202500659#page=16).

Le HCFP, 2026, S02, tableau 7, rapporte une progression révisée de 1,3 % en 2026 et de 0,3 % en 2027. Les progressions cumulées correspondantes atteignent 5,8 % et 6,1 %.

La comparaison annuelle et la comparaison cumulée doivent être effectuées séparément. La marge apparente dépend des mesures effectivement adoptées et de leur qualification.

### 10.2. Passage des budgets sectoriels à la dépense nette

La construction de l’indicateur européen part des dépenses nationales en comptabilité nationale et applique les corrections admissibles.

> Dépenses nettes = dépenses nationales − intérêts − dépenses couvertes par l’UE − cofinancements admissibles − chômage cyclique − mesures ponctuelles − ajustement au titre des recettes

La définition opérationnelle devra reprendre les modalités détaillées de la surveillance européenne, notamment les variations de mesures discrétionnaires de recettes décrites par le HCFP, 2026, S02, note 11.

Une baisse permanente d’impôt accroît l’effort de maîtrise des dépenses nécessaire à recettes compensatrices inchangées.

Les investissements publics nationaux ne bénéficient d’aucune exclusion générale du cadre retenu. Leur intérêt économique devra être justifié dans la trajectoire budgétaire ou dans une modification explicitement obtenue du cadre applicable.

Les prêts européens en principal, les garanties et les flexibilités éventuelles ne constituent aucune recette fiscale. Le contrôle des aides d’État demeure distinct du contrôle de la trajectoire budgétaire.

### 10.3. Ce que montrent les comptes révisés

L’ajustement ordinaire de quatre ans a été étendu à sept pour la France, sous engagement de réformes et d’investissements [N16, S07, annexes I et II]. Le Conseil a fixé les plafonds de l’annexe I jusqu’en 2029. Les valeurs de 1,1 % en 2030 et en 2031 figurent dans la présentation du plan [S07, tableau 2] et n’ont ici qu’un rôle indicatif. Aucun plafond supplémentaire n’est imputé à 2032. Le plan et la période d’ajustement sont deux horizons distincts.

**[Estimation ordre de grandeur]** La Commission, dans son tableau 10.5 de novembre [N13], part en 2027 de 1 816,4 de dépenses, moins 95,5 d’intérêts, 14,1 de chômage conjoncturel, 5,1 couverts par l’Union, 2,9 de cofinancement et zéro dépense ponctuelle. La somme donne environ 1 698,8 Md€ courants du fait des arrondis. Utiliser les 1 698,9 de la ligne 7 publiée. Après 13,3 de mesures discrétionnaires, elle prévoit une croissance nette de 1,1 % et un écart cumulé de −9,0 Md€. Le HCFP, en décembre [S02, tableau 7], relate une prévision gouvernementale de 0,3 % et un cumul de 6,1 % depuis 2023. La base détaillée de novembre est retenue pour le contrôle en euros, séparément des comptes du texte de décembre. Ne pas additionner leurs marges.

Prolonger cette base nationale au rythme du PIB nominal tendanciel et ajouter les dépenses primaires nouvelles. L’évolution nette est la variation de cette assiette, diminuée de l’effet incrémental des décisions de recettes, divisée par l’assiette de l’exercice précédent avant mesures. La différence de barèmes est valorisée au prix de l’exercice, sans crédit pour l’inflation d’un barème reconduit. N’accorder aucune exclusion générale aux investissements. Le test retient CSG et TVA nettes des achats publics, ainsi que toutes les pertes sectorielles. Les autres produits et les retours de croissance ne diminuent pas l’effort exigé dans le test prudent. N’accorder aucun crédit aux mesures de recettes de 2027 au-delà de celles présentes dans la base.

L’écart annuel vaut l’écart au plafond en fraction multiplié par la base de l’année précédente. Un montant positif représente un dépassement. Le cumul ajoute ces montants à la projection de départ de −9,0. Le contrôle annuel, le cumul en euros et les plafonds cumulés du Conseil en pourcentage ne sont pas interchangeables.

| Programme · année | Base avant mesures | Δ recettes discrétionnaires | Croissance nette | Tous produits¹ | Plafond | Écart annuel | Cumul |
|---|---:|---:|---:|---:|---:|---:|---:|
| P1 · 2028 | 1765,27 | 17,91 | 2,85 | 2,75 | 1,2 | 28,08 | 19,08 |
| P1 · 2029 | 1820,61 | 15,37 | 2,26 | 2,20 | 1,1 | 20,55 | 39,63 |
| P1 · 2030 | 1878,93 | 12,73 | 2,50 | 2,44 | indicatif 1,1 | — | — |
| P1 · 2031 | 1938,30 | 10,01 | 2,63 | 2,57 | indicatif 1,1 | — | — |
| P1 · 2032 | 1998,69 | 7,20 | 2,74 | 2,71 | — | — | — |
| P2 · 2028 | 1762,44 | 14,15 | 2,91 | 2,75 | 1,2 | 29,00 | 20,00 |
| P2 · 2029 | 1817,16 | 9,22 | 2,58 | 2,49 | 1,1 | 26,12 | 46,12 |
| P2 · 2030 | 1873,86 | 12,44 | 2,44 | 2,35 | indicatif 1,1 | — | — |
| P2 · 2031 | 1931,98 | 9,69 | 2,58 | 2,50 | indicatif 1,1 | — | — |
| P2 · 2032 | 1987,72 | 7,16 | 2,51 | 2,48 | — | — | — |
| P3 · 2028 | 1760,63 | 16,93 | 2,64 | 2,58 | 1,2 | 24,41 | 15,41 |
| P3 · 2029 | 1817,52 | 14,54 | 2,41 | 2,37 | 1,1 | 22,98 | 38,39 |
| P3 · 2030 | 1874,83 | 9,81 | 2,61 | 2,58 | indicatif 1,1 | — | — |
| P3 · 2031 | 1932,75 | 10,02 | 2,55 | 2,52 | indicatif 1,1 | — | — |
| P3 · 2032 | 1992,61 | 10,25 | 2,57 | 2,54 | — | — | — |
| P4 · 2028 | 1760,75 | 19,12 | 2,51 | 2,45 | 1,2 | 22,34 | 13,34 |
| P4 · 2029 | 1816,35 | 11,73 | 2,49 | 2,46 | 1,1 | 24,51 | 37,85 |
| P4 · 2030 | 1874,01 | 11,91 | 2,52 | 2,49 | indicatif 1,1 | — | — |
| P4 · 2031 | 1932,48 | 10,04 | 2,58 | 2,56 | indicatif 1,1 | — | — |
| P4 · 2032 | 1992,44 | 7,20 | 2,73 | 2,71 | — | — | — |

Montants en Md€ courants et progressions en %. ¹ Le second taux crédite par hypothèse la variation de tous les produits sectoriels positifs retenus, y compris les ressources qui pourraient ne pas être qualifiées de mesures discrétionnaires. Cette variante teste le périmètre, elle n’anticipe aucune acceptation de la Commission.

### 10.4. Décision européenne et séquence de repli

Les quatre trajectoires excèdent les limites de 2028 et de 2029. Elles manquent également l’échéance de correction du déficit excessif [N11]. Le dépassement persiste même en créditant les produits supplémentaires. Aucune trajectoire n’obtient un certificat de conformité. Le compte de contrôle officiel dépendra des données exécutées, des corrections méthodologiques et de l’appréciation de la Commission.

Avant le premier engagement, transmettre à la Commission la ventilation, les engagements pluriannuels et un plan révisé en application du règlement 2024/1263 [N16]. Demander un nouvel examen du rythme de réduction du déficit et des réformes justifiant la durée d’ajustement. Une prolongation ou un accord sur les aides d’État ne vaut pas suspension de la procédure de déficit excessif. Un vote national ne change pas les plafonds européens. Ces scénarios assument la négociation et le risque d’un refus.

En l’absence d’accord, appliquer les recommandations en vigueur. Geler les engagements facultatifs non signés, maintenir droits acquis et entretien, puis soumettre au Parlement une loi de finances et de financement rectificative retraçant les lignes à reprendre. L’écart en euros borne la correction mécanique à base inchangée. Annuler les seuls projets ne garantit pas de le combler. Si les fermetures de crédits légalement disponibles et les barèmes acceptés ne suffisent pas, l’extension du programme reste suspendue. La tension de taux est testée séparément, sans lui attribuer une probabilité ni la confondre avec une sanction.

## 11. Les quatre sélections contrôlées

Les scénarios de référence sont ceux de [l’assemblage politique](scenarios-globaux.md). L’annexe identifie chacune des 18 lignes par programme. Le fichier ventilation-programmes.json en donne les conventions de classement et les hypothèses annuelles. Les quatre trajectoires emploient la même base de prix et la même convention de charge d’intérêts.

**P1 · La République des capacités essentielles**. La France accepte de mobiliser son bilan public pour conserver la maîtrise des infrastructures et des savoir-faire dont la disparition compromettrait durablement son autonomie. L'État devient actionnaire industriel, propriétaire foncier, organisateur des filières scientifiques et garant de la disponibilité des services essentiels. La commande publique donne aux fournisseurs une visibilité suffisante pour former et investir. Les capacités civiles de secours peuvent être mutualisées en Europe sous réserve de droits d'accès opposables. Les gagnants sont les salariés qualifiés, les industries stratégiques, les locataires du parc coopératif et les territoires dépourvus de services accessibles. Les perdants sont les contribuables sollicités pour financer cette intervention, les bénéficiaires des aides courantes supprimées et les secteurs privés évincés des chantiers prioritaires. Le choix assumé consiste à concentrer le capital et les compétences sur un nombre limité de missions nationales.

**P2 · Libérer l'offre et assurer les transitions**. Le programme ouvre les marchés du travail, du foncier, de l'énergie et des services européens en réduisant les coûts fixes et les obstacles à l'entrée. Les prix de la congestion, du carbone et de l'utilisation des ressources orientent les décisions privées. La collectivité assure directement les risques qui empêchent la mobilité, grâce à la reconversion, au panier de soins essentiel et aux compensations fiscales versées avant les hausses de prélèvements. Une majorité parlementaire contractuelle rend publics les arbitrages financiers. Les gagnants sont les nouveaux entrants, les entreprises productives, les salariés mobiles et les ménages pouvant se rapprocher des emplois. Les perdants sont les détenteurs de rentes foncières, certains bénéficiaires des aides au logement, les consommateurs de biens fortement taxés et les entreprises dépendant d'aides sectorielles. Le programme accepte une forte redistribution entre professions et patrimoines en échange d'une économie plus accessible.

**P3 · Le travail et les services à l'échelle du bassin de vie**. L'unité d'action publique devient le territoire dans lequel une personne peut effectivement se loger, travailler, se former et accéder aux soins. Les bassins volontaires reçoivent des compétences accompagnées de moyens vérifiés. Les branches et les employeurs mutualisent les calendriers de travail, tandis que les collectivités organisent les transports, les parcours éducatifs et les services de proximité. L'État assure la péréquation, les contrôles financiers et la comparaison des résultats. Les gagnants sont les salariés exposés à la saisonnalité, les jeunes en rupture de parcours, les PME des pôles et les habitants éloignés des services. Les perdants sont les administrations qui cèdent des compétences, les bénéficiaires des aides d'apprentissage redéployées et les territoires dont les projets ne satisfont pas les conditions de viabilité. Le programme accepte des organisations locales différentes et impose la publication de leurs écarts de résultats.

**P4 · Habiter les territoires et préserver les ressources**. Le programme privilégie l'utilisation du patrimoine existant, la maîtrise des consommations rares et la continuité des services en situation de crise. Les collectivités proposent aux habitants des pactes fiscaux et des équipements facultatifs après publication de leur coût complet. Un socle national protège l'éducation primaire, l'autonomie, la justice et les droits individuels. L'industrie européenne et les accords de substitution diversifient les fournisseurs des infrastructures essentielles. La régulation publique des usages s'étend au logement touristique, aux pollutions agricoles et, sous condition internationale, au cannabis. Les gagnants sont les résidents permanents, les familles des territoires dispersés, les personnes souhaitant vivre à domicile et les salariés dont le travail est formalisé. Les perdants sont les détenteurs de logements sous-utilisés, les producteurs fortement polluants, les activités touristiques saturant les sites et les bénéficiaires de grandes transmissions. Le choix de société accepte des restrictions d'usage et une différenciation territoriale sous garantie nationale des droits.

## 12. Test de comparaison avant financement

Ces deux tableaux isolent la question posée lors du choix des variantes. Quel serait l’impact de leur cinquième annuité, au périmètre initial et avant qu’un calendrier budgétaire soit décidé ? Ils ne donnent aucune recette au compte civil. La réponse dynamique, les instruments de financement et les dates de fin figurent aux sections 13 et 14.

| Programme | D brutes | R brutes | ΔD = ΔR | F | I | T | G | Hors solde | Trésorerie avant couverture |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| P1 | 19,34595 | 7,236275 | 0 | 6,09755 | 5,469 | 7,7794 | 12,109675 | 2,527 | 14,636675 |
| P2 | 17,10605 | 11,628786 | −7,77 | 4,13905 | 1,231 | 3,966 | 5,477264 | 0 | 5,477264 |
| P3 | 14,4041 | 4,887225 | −0,326 | 5,8814 | 7,202 | 0,9947 | 9,516875 | 0 | 9,516875 |
| P4 | 11,915125 | 3,4907375 | −0,18 | 2,76055 | 3,1444 | 5,830175 | 8,4243875 | 0,02625 | 8,4506375 |

Md€ constants 2026 à cinq ans. F + I + T = D brutes + ΔD. G = D − R. Une acquisition d’actifs financiers ou de créances augmente la trésorerie à mobiliser sans détériorer le solde si la valeur est recouvrable. La colonne de trésorerie exclut le refinancement du principal de l’État. Les lignes détaillées et les trois sensibilités d’activité sont reproduites en annexe.

| Programme | Supplément requis à la borne basse du solde | Activité, faible / centrale / forte | Importations au centre | Solde avec retour théorique de 40 % |
|---|---:|---:|---:|---:|
| P1 | 10,637888 | 4,448 / 8,350 / 10,800 | 1,081 | −8,770 |
| P2 | 6,86153 | 2,629 / 5,045 / 6,789 | 0,670 | −3,459 |
| P3 | 7,295694 | 5,648 / 11,033 / 14,397 | 1,577 | −5,104 |
| P4 | 6,82045975 | 3,110 / 6,838 / 9,786 | 1,169 | −5,689 |

[Estimation ordre de grandeur] Md€ 2026. La première colonne mesure le besoin défavorable moins G. Les autres colonnes décrivent le choc à un an d’un portefeuille central avant financement. Le retour budgétaire mécanique est égal à 0,40 × ΔY. Il ne couvre aucun euro dans les trajectoires. Une hausse d’impôt, une réduction d’aides ou la contrainte de capacité peuvent annuler l’impulsion.

## 13. Du rendement statique au financement disponible

### 13.1. Trois votes et leur coût distributif

**[Estimation ordre de grandeur]** Le profil de taux constitue un choix politique. Le premier vote fixe la contribution sur les revenus d’activité, le deuxième modifie le taux normal de TVA et le troisième minore la revalorisation des pensions de base. Aucune économie générale sur les aides, les achats ou les effectifs de l’État ne complète ces lignes. Une annulation ou un droit de tirage local sans décision identifiée vaut zéro. Une recette attribuée aux politiques sectorielles ne peut pas financer une deuxième fois la dette héritée.

Chaque profil va de 2028 à 2032. Les points de CSG et de TVA s’ajoutent aux taux de référence, sans s’additionner d’une année sur l’autre. La minoration des pensions s’applique chaque année au flux revalorisé. Les trois dernières colonnes donnent les rendements nets directs 2032 bas, centraux et hauts en Md€ 2026. Aucune valeur n’est une recette votée.

| Programme | CSG activité, points cumulés | TVA normale, points cumulés | Décote annuelle, points | CSG nette 2032 | TVA nette 2032 | Pensions nettes 2032 |
|---|---:|---:|---:|---:|---:|---:|
| P1 | 1,25 / 2,25 / 3,00 / 3,50 / 3,75 | 0,50 / 1,00 / 1,50 / 2,00 / 2,50 | 0,50 / 0,50 / 0,50 / 0,50 / 0,50 | 31,70 / 40,25 / 45,12 | 17,16 / 17,54 / 17,92 | 3,55 / 4,64 / 5,87 |
| P2 | 0,75 / 1,00 / 1,50 / 1,75 / 2,00 | 1,00 / 2,00 / 3,00 / 4,00 / 4,50 | 0,80 / 0,80 / 0,80 / 0,80 / 0,80 | 17,16 / 21,56 / 24,08 | 30,89 / 31,58 / 32,26 | 5,68 / 7,42 / 9,40 |
| P3 | 1,00 / 1,75 / 2,25 / 2,75 / 3,25 | 0,75 / 1,50 / 2,00 / 2,50 / 3,00 | 0,60 / 0,60 / 0,60 / 0,60 / 0,60 | 27,59 / 34,93 / 39,11 | 20,59 / 21,05 / 21,51 | 4,26 / 5,57 / 7,05 |
| P4 | 1,00 / 1,50 / 2,00 / 2,50 / 2,75 | 1,00 / 1,75 / 2,50 / 3,00 / 3,50 | 0,45 / 0,45 / 0,45 / 0,45 / 0,45 | 23,45 / 29,59 / 33,10 | 24,03 / 24,56 / 25,09 | 3,20 / 4,18 / 5,29 |

**Revenus d’activité.** La Direction de la Sécurité sociale [N02] estime le point de CSG à 17,9 Md€ en 2025, avec une part d’activité de 67,1 %. L’indicateur réintègre les exonérations. [Estimation ordre de grandeur] 17,9 × 67,1 % × 1,017 = 12,215 Md€ 2026 par point avant réponse et recouvrement, soit une assiette approchée de 1 221,5 Md€. Le déflateur 2026 vient du HCFP [S02]. Le supplément est non déductible, assis sur l’activité au sens du régime correspondant [N17], hors pensions, capital et jeux. Aucune imposition de la cotisation employeur sur cette ligne. Faire voter la disposition en PLFSS et sa coordination en PLF.

Pour un supplément d, l’assiette conservée vaut B × a × (1 − d / (1 − τ))^ε. Le produit net direct est B × a × [(τ + d) × (1 − d / (1 − τ))^ε − τ]. L’évitement réduit donc aussi les prélèvements existants. τ = 40 % est un test de coin fiscal, proche d’une tranche d’IR à 30 % majorée de la CSG d’activité de 9,2 % [N17, N25], sans présumer du taux moyen. Les couples a et ε sont 90 % et 0,31, 95 % et 0,10, 100 % et 0,02. La réfaction centrale de 5 % pour exonérations et recouvrement est une réserve de décision, pas une statistique. Les estimations historiques sur le revenu imposable [N08] encadrent la sensibilité, avec de fortes différences selon le revenu. Leur transposition à la déclaration sociale est incertaine. L’Urssaf doit produire l’assiette par décile et par statut avant vote. Les actifs modestes restent exposés, y compris ceux qui ne paient pas l’IR.

**TVA au taux normal.** [Estimation ordre de grandeur] Pour chaque point de hausse, 8,9 Md€ bruts moins 1,4 d’achats publics donnent 7,5 Md€ 2025 selon la DG Trésor [N07], soit 7,6275 aux prix retenus. Le taux de départ du calcul est 20 %. La base des autres taux du modèle n’est pas à nouveau taxée ici. P2 et P3 présentent séparément le changement de catégorie de l’hébergement et des travaux. La surtaxe au-delà des dix points déjà étudiés pour ces opérations ne procure aucune recette supplémentaire imputée. Les prix de vente et la qualification des opérations doivent être repris par la DGFiP avant vote.

Le CPO [N04] et l’Insee [N22] documentent la transmission aux prix et les effets sur les prestations, salaires et prélèvements. Pour trois points, le test sur les ménages donne 11,7 de TVA payée et 9,9 de gain après interactions. Appliquer le seul écart de 1,8, avec 4,4 de dépenses induites et 2,6 de retours sociaux. La convention de transposition est un ajustement par point de (4,4 − 2,6) / 3 × 1,017, modulé par une répercussion de 100 / 80 / 60 % divisée par le repère de 80 %. Le centre donne 7,0173 Md€ par point. La microsimulation et le point Trésor ne couvrent pas les mêmes agents ni la même année. Ce raccord en valeur est un test, distinct d’une extrapolation de la totalité des recettes aux seules familles. Le recul de la demande réelle et l’érosion de recettes sur le stock d’impôts transitent ensuite par la réponse TVA de Mésange. Pas de deuxième soustraction des mêmes dépenses indexées. Au-delà d’un point la règle est extrapolée et les tarifs de P2 excèdent même le choc de trois points de la microsimulation. Vérifier marge des commerces, substitutions, régressivité et seuils sociaux avant chaque hausse.

**Branche vieillesse des régimes obligatoires de base.** La Cour des comptes [N03, tableau 7] mesure 3 Md€ 2026 pour un point annuel de sous-indexation à un et trois ans, 2,5 à six ans. Le stock de prestations de base de 297,8 Md€ en 2025 [N24] donne une vérification d’échelle, sans ajouter les complémentaires. Le précédent français de 2019 a limité la revalorisation à 0,3 %, suivi d’une différenciation en 2020 [N21]. Il confirme la possibilité d’exécution, sans établir l’acceptabilité de cinq années consécutives. Les perdants sont les titulaires de pensions liquidées. L’absence de rattrapage est un choix explicite.

[Estimation ordre de grandeur] Le PLFSS adopté [N20] projette des revalorisations de 2,5 / 1,8 / 1,8 % de 2028 à 2030. Prolongement à 2 % en 2031–2032. Minorer le taux de l’année dans la limite de la hausse, garder une pension nominale au moins constante. Les effets des cohortes s’additionnent au premier ordre sur cinq ans, à 3 / 3 / 3 / 2,833 / 2,667 Md€ par point, par interpolation du remplacement des pensionnés. Un calcul individuel lèverait l’approximation linéaire et celle des décès. L’indexation supplémentaire induite par la TVA est traitée au-dessus et reste servie.

La réserve compensatrice est une enveloppe fermée correspondant à 30 / 20 / 10 % du gain brut. La répartir entre les plus petites pensions par ordre croissant de pension totale, dans la limite de la perte constatée, au prorata à l’égalité de seuil. Les minima sociaux et les retraites complémentaires restent hors prélèvement. Le test retranche ensuite 30 / 20 / 10 % de la moindre dépense au titre des retenues sociales et de l’IR perdus. Les taux possibles de CSG de 3,8 à 8,3 %, la Casa et les tranches d’IR [N25, N26] donnent des repères. Ces taux de fuite sont des hypothèses, sans simulation individuelle des changements de tranche. Voter la dérogation en PLFSS et la traduction correspondante dans les crédits de pensions de l’État [N18]. Les compensations internes ne se cumulent pas avec les versements aux ménages.

### 13.2. Décisions abandonnées et mesures de remplacement

Les anciennes clés budgétaires appliquaient chaque année une proportion à un montant H calculé pour atteindre une cible. Elles ne démontraient aucune assiette. Dans P1, le partage par moitié entre contribution générale et réduction des charges courantes est annulé. P2 ne finance plus les trois quarts de son effort par une revue non chiffrée des dépenses. P3 ne partage plus H entre conventions à supprimer et avantages fiscaux à réduire. P4 renonce aux deux moitiés indéterminées, l’une sur les usages de ressources, l’autre sur les administrations et la solidarité. Les lignes ci-dessous remplacent ces promesses. Ni leur ancienne cible, ni la dimension des aides aux entreprises [S28], ni les achats des budgets locaux [S29] ne sont crédités comme ressources.

Le [registre](registre-financement.md) décompose les produits et les pertes, y compris les lignes abandonnées. Les barèmes de santé et les surtaxes sectorielles d’IR utilisent des assiettes communes mais des taux distincts. Aucune recette de surtaxe ne grossit sa propre base. Les effets sur l’IS des contributions patronales restent des pertes identifiables. Les tests de recettes et d’économies sont conditionnels au contrôle préalable des cumuls. Les prélèvements nouveaux plus concentrés sur les actifs peuvent affaiblir d’autres assiettes, notamment la consommation. La réponse agrégée en chiffre une partie, sans garantir l’indépendance des risques.

#### P1 · La République des capacités essentielles

La production nationale et la santé passent avant le revenu disponible des actifs. L’État reprend la charge des garanties. Les foyers en emploi supportent l’essentiel du prélèvement, y compris les salariés modestes.

[Estimation ordre de grandeur] Barèmes 2028 à 2032 en points. CSG additionnelle non déductible sur l’activité, 1,25 / 2,25 / 3,00 / 3,50 / 3,75. Hausse du taux normal de TVA, 0,50 / 1,00 / 1,50 / 2,00 / 2,50. Minoration annuelle de la revalorisation des pensions de base, 0,50 / 0,50 / 0,50 / 0,50 / 0,50. Les deux premiers profils sont des écarts au taux de départ. Le troisième s’applique à chaque revalorisation annuelle. Voir les hypothèses des comptes nationaux et les références N02 à N26 du registre.

[Estimation ordre de grandeur] Besoin de comparaison à cinq ans de 12,109675 Md€ 2026. Pour 2032, le besoin primaire du calendrier civil vaut 14,540 après contrôle des assiettes. Le rendement national direct de 62,433 laisse 47,894 contre un objectif historique H de 111,24. L’effet sur les prélèvements existants est de −16,948. Par rapport au témoin, l’amélioration finale du solde après intérêts vaut 35,216.

[Estimation ordre de grandeur] La majoration générale de 13,26 % de la cotisation d’IR, calibrée sur 90 Md€, est retirée. Le barème défense et le prélèvement culturel restent isolés par disposition, sans surtaxe de surtaxe. Le test antérieur écartait 0,368 d’IFI, 0,080 de zonage et 1,20 d’heures majorées. Le financement ne retient aucun produit des redevances de sol ni de la contribution sur les pensions au-delà de 36 000 €. Les pertes de cotisations sont maintenues. Les intérêts des offices quittent F pour rejoindre le portefeuille national. Les achats de sol n’ajoutent aucun gain de productivité.

La première dépense à geler est une acquisition industrielle supplémentaire de 0,50, dont 0,25 de transfert au centre. Si le prix, le rendement ou le titre de propriété échoue au contrôle, soumettre la requalification et la trésorerie à un nouveau vote. Ne pas interrompre la sûreté ou l’entretien courant.

| Année | CSG statique | CSG nette | TVA brute | TVA sur achats publics | TVA statique consolidée | TVA nette | Pensions brutes | Après protection | Pensions nettes |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2028 | 15,269 | 13,499 | 4,526 | 0,712 | 3,814 | 3,509 | 1,500 | 1,200 | 0,960 |
| 2029 | 27,484 | 24,239 | 9,051 | 1,424 | 7,628 | 7,017 | 3,000 | 2,400 | 1,920 |
| 2030 | 36,645 | 32,260 | 13,577 | 2,136 | 11,441 | 10,526 | 4,500 | 3,600 | 2,880 |
| 2031 | 42,753 | 37,590 | 18,103 | 2,848 | 15,255 | 14,035 | 5,917 | 4,733 | 3,787 |
| 2032 | 45,807 | 40,250 | 22,628 | 3,560 | 19,069 | 17,543 | 7,250 | 5,800 | 4,640 |

[Estimation ordre de grandeur] Le risque se concentre sur le bilan public. Si la tranche industrielle nécessite quatre ans d’aide plutôt que deux, le besoin se dégrade de 0,80. Un appel de 25 % limité aux 4 Md€ de tirages nucléaires de 2032 représente 1 Md€ avant recouvrement. Appliqué au stock de 12 Md€ fin 2032, le même choc représente 3 Md€ sous réserve du montant réellement exposé. Ces hypothèses sont alternatives. Une requalification des acquisitions financières détériore le solde de 2,50 sans augmenter le décaissement. Différer les nouvelles acquisitions avant les dépenses de sûreté, les soins ou l’entretien.

#### P2 · Libérer l'offre et assurer les transitions

Le désarmement de la C3S transfère la charge des entreprises en cascade vers les consommateurs et les retraités. Le dividende carbone ne compense pas la TVA générale.

[Estimation ordre de grandeur] Barèmes 2028 à 2032 en points. CSG additionnelle non déductible sur l’activité, 0,75 / 1,00 / 1,50 / 1,75 / 2,00. Hausse du taux normal de TVA, 1,00 / 2,00 / 3,00 / 4,00 / 4,50. Minoration annuelle de la revalorisation des pensions de base, 0,80 / 0,80 / 0,80 / 0,80 / 0,80. Les deux premiers profils sont des écarts au taux de départ. Le troisième s’applique à chaque revalorisation annuelle. Voir les hypothèses des comptes nationaux et les références N02 à N26 du registre.

[Estimation ordre de grandeur] Besoin de comparaison à cinq ans de 5,477264 Md€ 2026. Pour 2032, le besoin primaire du calendrier civil vaut 9,754 après contrôle des assiettes. Le rendement national direct de 60,561 laisse 50,807 contre un objectif historique H de 133,32. L’effet sur les prélèvements existants est de −16,128. Par rapport au témoin, l’amélioration finale du solde après intérêts vaut 39,553.

[Estimation ordre de grandeur] Le seuil de 7,140664 était trop faible sans les heures majorées. Le test homogène exigeait 8,340664 de couverture, soit 9,2674 d’aides brutes à 10 % de coût de sortie. Aucune ligne annulable n’a été prouvée. Le gage vaut zéro, les 1,20 d’heures aussi. Sur les 0,97 de CIR, seule la décote de groupe de 0,470 est retenue au centre, une fois en moindre dépense. La contribution sur le vin part de ventes documentées et la ligne de bière reste nulle. Maintenir le coût des soins et les moins-values. Le supplément carbone effectivement perçu est intégralement rendu aux ménages. Le supplément de TVA sur l’hébergement utilise uniquement l’assiette auparavant au taux réduit.

Le vote réaffecte d’abord la ressource supplémentaire à la compensation de la CNAV. À chaque exercice, après droits ouverts, autres mesures et réserve votée, la réduction cumulée de C3S est le minimum entre 1,35 / 2,70 / 4,05 / 5,40 / 5,40 et la marge vérifiée hors perte de C3S, bornée à zéro. Toute tranche non couverte est différée. Une tranche acquise reste une perte tant que le droit n’a pas changé. Retirer les autorisations nouvelles de robotisation avant les soins déjà engagés.

| Année | CSG statique | CSG nette | TVA brute | TVA sur achats publics | TVA statique consolidée | TVA nette | Pensions brutes | Après protection | Pensions nettes |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2028 | 9,161 | 8,109 | 9,051 | 1,424 | 7,628 | 7,017 | 2,400 | 1,920 | 1,536 |
| 2029 | 12,215 | 10,805 | 18,103 | 2,848 | 15,255 | 14,035 | 4,800 | 3,840 | 3,072 |
| 2030 | 18,323 | 16,189 | 27,154 | 4,271 | 22,883 | 21,052 | 7,200 | 5,760 | 4,608 |
| 2031 | 21,376 | 18,876 | 36,205 | 5,695 | 30,510 | 28,069 | 9,467 | 7,573 | 6,059 |
| 2032 | 24,430 | 21,559 | 40,731 | 6,407 | 34,324 | 31,578 | 11,600 | 9,280 | 7,424 |

[Estimation ordre de grandeur] Le programme fait payer les consommateurs avant d’observer le gain de concurrence. Une faible consommation des crédits de robotisation ne libère de marge qu’à clôture. L’économie MaPrimeRénov’ est déjà écartée. Si les ventes taxées baissent plus vite, protéger les droits ouverts et repousser la tranche de C3S non financée. La suppression des aides indéterminées ne procure aucun secours.

#### P3 · Le travail et les services à l'échelle du bassin de vie

La solidarité nationale porte le financement des bassins. Les actifs et les acheteurs nationaux acquittent la contribution même si leur territoire ne reçoit aucun pôle. Les concours internes sont neutralisés.

[Estimation ordre de grandeur] Barèmes 2028 à 2032 en points. CSG additionnelle non déductible sur l’activité, 1,00 / 1,75 / 2,25 / 2,75 / 3,25. Hausse du taux normal de TVA, 0,75 / 1,50 / 2,00 / 2,50 / 3,00. Minoration annuelle de la revalorisation des pensions de base, 0,60 / 0,60 / 0,60 / 0,60 / 0,60. Les deux premiers profils sont des écarts au taux de départ. Le troisième s’applique à chaque revalorisation annuelle. Voir les hypothèses des comptes nationaux et les références N02 à N26 du registre.

[Estimation ordre de grandeur] Besoin de comparaison à cinq ans de 9,516875 Md€ 2026. Pour 2032, le besoin primaire du calendrier civil vaut 11,876 après contrôle des assiettes. Le rendement national direct de 61,547 laisse 49,670 contre un objectif historique H de 115,36. L’effet sur les prélèvements existants est de −14,884. Par rapport au témoin, l’amélioration finale du solde après intérêts vaut 40,104.

[Estimation ordre de grandeur] Le partage 60/40 sur 10,616875 et la majoration de 7,08 % d’IR qui devait en couvrir 6,370125 sont abandonnés. Les 4,24675 de coupes locales, les loyers de 0,10, la baisse d’aide à l’apprentissage de 0,20 et la recette de TVA sur les travaux ne sont pas mobilisables. La perte possible sur les autres prélèvements est provisionnée. Aucun crédit de productivité sur les marchés. La solidarité nationale finance les dépenses finales une seule fois. La subvention du payeur national au bassin s’annule à la consolidation.

Signer les conventions des pôles uniquement si le maître d’ouvrage, les logements et les crédits de fonctionnement sont acquis. En cas de retrait d’un financeur, redimensionner le lot avant signature. Un crédit local manquant ne devient pas une dette de l’État par défaut.

| Année | CSG statique | CSG nette | TVA brute | TVA sur achats publics | TVA statique consolidée | TVA nette | Pensions brutes | Après protection | Pensions nettes |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2028 | 12,215 | 10,805 | 6,788 | 1,068 | 5,721 | 5,263 | 1,800 | 1,440 | 1,152 |
| 2029 | 21,376 | 18,876 | 13,577 | 2,136 | 11,441 | 10,526 | 3,600 | 2,880 | 2,304 |
| 2030 | 27,484 | 24,239 | 18,103 | 2,848 | 15,255 | 14,035 | 5,400 | 4,320 | 3,456 |
| 2031 | 33,591 | 29,590 | 22,628 | 3,560 | 19,069 | 17,543 | 7,100 | 5,680 | 4,544 |
| 2032 | 39,699 | 34,927 | 27,154 | 4,271 | 22,883 | 21,052 | 8,700 | 6,960 | 5,568 |

[Estimation ordre de grandeur] Les bassins les mieux équipés peuvent absorber les crédits des territoires qui en ont le plus besoin. Les dix pôles imposent un inventaire de logements desservis, d’enseignants et de raccordements. Si huit seulement sont prêts, ne financer que les contrats qualifiés. Le défaut de deux pôles réduit les travaux théoriques de 2 × 0,38 = 0,76 Md€ à maturité, avant recalcul des frais fixes, des loyers et de l’entretien. Il ne libère pas mécaniquement 20 % de tous les crédits.

#### P4 · Habiter les territoires et préserver les ressources

Le produit environnemental décroît avec les consommations. La charge de remplacement est portée par les revenus d’activité et les achats au taux normal. Les ménages captifs restent exposés même après les aides ciblées.

[Estimation ordre de grandeur] Barèmes 2028 à 2032 en points. CSG additionnelle non déductible sur l’activité, 1,00 / 1,50 / 2,00 / 2,50 / 2,75. Hausse du taux normal de TVA, 1,00 / 1,75 / 2,50 / 3,00 / 3,50. Minoration annuelle de la revalorisation des pensions de base, 0,45 / 0,45 / 0,45 / 0,45 / 0,45. Les deux premiers profils sont des écarts au taux de départ. Le troisième s’applique à chaque revalorisation annuelle. Voir les hypothèses des comptes nationaux et les références N02 à N26 du registre.

[Estimation ordre de grandeur] Besoin de comparaison à cinq ans de 8,4243875 Md€ 2026. Pour 2032, le besoin primaire du calendrier civil vaut 9,317 après contrôle des assiettes. Le rendement national direct de 58,326 laisse 49,010 contre un objectif historique H de 121,17. L’effet sur les prélèvements existants est de −16,267. Par rapport au témoin, l’amélioration finale du solde après intérêts vaut 38,115.

[Estimation ordre de grandeur] Les 10 % sur dividendes et intérêts après franchise de 1 000 € sont retirés. Ils laissaient encore 3,478 à couvrir même en borne haute, pour un besoin initial de 8,44565. Le prélèvement sur les transmissions, les cotisations sur l’emploi formalisé, les redevances hydriques et les ventes de cannabis n’apportent rien à la couverture centrale. Les pertes sur les droits déjà en vigueur subsistent. La redevance sur le gaz tient compte des réseaux livrés et de la contraction des volumes. Sans produit préalable de plus-values, la baisse de DMTO n’est pas ouverte. La perte possible sur des droits déjà liquidés sort du test prudent après 2031.

Les conventions de chaleur précèdent les engagements industriels facultatifs. Si la recette liée à l’usage baisse, la part non couverte vient du barème général voté. Sinon, reporter les lots non commandés. Les droits au domicile et les appels de garanties déjà engagés restent à payer.

| Année | CSG statique | CSG nette | TVA brute | TVA sur achats publics | TVA statique consolidée | TVA nette | Pensions brutes | Après protection | Pensions nettes |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2028 | 12,215 | 10,805 | 9,051 | 1,424 | 7,628 | 7,017 | 1,350 | 1,080 | 0,864 |
| 2029 | 18,323 | 16,189 | 15,840 | 2,492 | 13,348 | 12,280 | 2,700 | 2,160 | 1,728 |
| 2030 | 24,430 | 21,559 | 22,628 | 3,560 | 19,069 | 17,543 | 4,050 | 3,240 | 2,592 |
| 2031 | 30,538 | 26,916 | 27,154 | 4,271 | 22,883 | 21,052 | 5,325 | 4,260 | 3,408 |
| 2032 | 33,591 | 29,590 | 31,680 | 4,983 | 26,696 | 24,561 | 6,525 | 5,220 | 4,176 |

[Estimation ordre de grandeur] À pleine exposition, deux défaillances de filières porteraient les pertes à 6 × 80 % + 9 × 3,5 % × 60 % = 4,989. Remplacer les 0,315 déjà provisionnés donne 4,674 supplémentaires. Le test initial de 4,734 incluait en plus 0,060 de primes perdues, devenues nulles en base. Protéger les droits déjà ouverts, le primaire, les secours et la continuité numérique. Différer les nouveaux engagements industriels non couverts.

#### Application des trois conditions financières

**D003.** Le complément carbone net est entièrement rendu. La diminution du remboursement sur le gazole de fret finance en priorité les pertes d’accises antérieures, les frais courants de 0,072 et, en 2028, les 0,012 du pilote différé. Réserver en plus un an de portage sur le quart de la collecte carbone, à 5,8 %, soit le taux marginal soumis au choc de 100 points de base. La baisse de l’accise électrique vaut le minimum du plafond au palier concerné et du reliquat positif. La déterminer sur les TWh éligibles, régulariser après déclaration et contrôler les interactions avec la TVA.

[Estimation ordre de grandeur] Le besoin primaire P2-01 est égal aux charges de gestion et de pilote, aux pertes d’accises et à la baisse électrique, diminuées du fret net. La charge réservée au portage borne le tarif. Elle n’est pas passée en dépense primaire. La variation de l’avance entre dans l’ajustement stock-flux et son coût réel dans les intérêts consolidés. Le besoin de vote préalable vaut au moins le manque après réservation. Il est prioritaire sur les baisses de C3S. En son absence, différer le palier entier avant perception. Après ouverture, les droits sont dus même en cas d’échec de recouvrement.

[Estimation ordre de grandeur] Pour 2028, 8 × 0,045 × 25 % × 98,1 % procurent 88,290 M€. Avec six milliards de litres, il reste 66,218 M€. Le test ne modifie que le fret et maintient les autres pertes par prudence. Les charges de 84,000 M€, les 55,377 M€ de pertes antérieures et les 7,301 M€ réservés au portage conduisent à un manque de 58,388 ou 80,461 M€. Le budget général couvre le manque sur le prélèvement national net des autres affectations. Le chiffrage des dossiers, à trois points d’intérêt et avant érosion, ne fixe aucun tarif.

**D034.** Créer une ligne de crédits supplémentaires au programme 103 « Accompagnement des mutations économiques et développement de l’emploi » de la mission « Travail, emploi et administration des ministères sociaux » [S25, état B, p. 315 et objectifs p. 386]. Cette imputation est proposée. Aucun crédit existant n’est redéployé. Chaque année, la première part du barème général voté est affectée aux droits acquis puis à ces crédits, y compris si aucun employeur ne paie la contribution envisagée. Le ministère vérifie les crédits disponibles et les coûts avec France Travail. L’Urssaf et la DGFiP doivent reconstituer la tranche brute de deux à quatre SMIC, les exonérations et l’IS. Sous 96,46 Md€ d’assiette ou faute de preuve, renoncer à la contribution. Le Parlement doit alors autoriser expressément le financement sur ressources générales avant de poursuivre les admissions. Faute de crédit, les seuls droits ouverts sont servis.

[Estimation ordre de grandeur] L’hypothèse conditionnelle de 80 000 entrées en 2032 exige 800 € de suivi, plus 50 % × 300 heures × 20 € et 20 % × 2 100 € de complément, soit 4 220 € par entrée. Le crédit est de 0,3376 Md€. La perte d’IS réservée de 0,0512 est une précaution séparée, sans recette patronale en face, qui porte la couverture nationale à 0,3888. Si la contribution est abandonnée, libérer cette réserve uniquement à la clôture après contrôle fiscal. Ne la retrancher ni des places ni une seconde fois de la marge. Une perception effective remplace une part du financement national. Elle n’augmente pas la capacité d’admission.

[Estimation ordre de grandeur] Sans justification du complément de 2 100 €, retenir au moins 4 000 €, puis le montant constaté s’il est supérieur. À 4 600 € par entrée, 80 000 admissions exigeraient 0,368, soit 0,0304 de plus. **Aucune provision pour ce supplément**. Le modèle garde le crédit et réduit les ouvertures si nécessaire. Pour chaque exercice, les entrées maximales sont la partie entière de max(0, min(crédit de parcours voté, 0,350) − droits antérieurs restant à servir) × 10⁹ / coût complet en euros. L’amorçage de 0,020 est isolé. Le plafond de 0,350 ne crée pas de droits supplémentaires. Les colonnes de capacité supposent une structure des publics inchangée et aucun report de droits. Un écart de durée impose un nouveau contrôle de capacité, de ventilation et de coût unitaire.

**D066.** Le barème concerne uniquement le changement de catégorie de l’hébergement, hors hausse nationale de TVA déjà simulée. La compensation doit être versée avant la hausse et le recours assisté doit fonctionner. Avancer les paiements sur les crédits votés du programme et rapprocher les encaissements constatés en fin d’exercice. L’avance sur crédits ne produit ni seconde dépense ni créance. Sans D066, le versement déjà effectué reste dû et l’ouverture fiscale est reportée.

[Estimation ordre de grandeur] L’annuité du dossier comparait 1,050 de TVA, 0,650 de dépenses et 0,400 de CFE. La réestimation donne 0,772737 de TVA nette au centre. Les dépenses de 2028 sont de 0,700, dont 0,050 de préparation logicielle supplémentaire. Aucun dégrèvement avant 2029, aucun report du reliquat. Les années suivantes, la liquidation sur les rôles est limitée à la cotisation due et au moindre de 0,400 et du surplus positif du produit constaté sur les dépenses de 0,650. Elle atteint 0,122737 au centre si les cotisations dues suffisent. En borne basse, le budget national couvre les droits ouverts et la CFE reste intégralement exigible. Sans complément voté, suspendre toute nouvelle extension. Les transferts de compensation aux collectivités s’annulent.

#### D003 · Recettes disponibles pour la baisse électrique

**[Estimation ordre de grandeur]** Md€ 2026. La dernière colonne teste six milliards de litres, les autres huit. Un besoin primaire négatif est une ressource réservée au portage.

| Année | Fret net | Gestion et pilote | Pertes antérieures | Encours | Portage réservé | Baisse liquidable | Besoin primaire | Manque avec portage | Manque à 6 Md L |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2028 | 0,088290 | 0,084000 | 0,055377 | 0,125883 | 0,007301 | 0,000000 | 0,051087 | 0,058388 | 0,080461 |
| 2029 | 0,176580 | 0,072000 | 0,110754 | 0,251766 | 0,014602 | 0,000000 | 0,006174 | 0,020776 | 0,064921 |
| 2030 | 0,264870 | 0,072000 | 0,166131 | 0,377649 | 0,021904 | 0,004835 | −0,021904 | 0,000000 | 0,061382 |
| 2031 | 0,353160 | 0,072000 | 0,221508 | 0,503532 | 0,029205 | 0,030447 | −0,029205 | 0,000000 | 0,057843 |
| 2032 | 0,353160 | 0,072000 | 0,221508 | 0,503532 | 0,029205 | 0,030447 | −0,029205 | 0,000000 | 0,057843 |

Le stock de clôture est le quart des droits. La variation de volume est en Md€ 2026. La dernière colonne donne le montant additionnel à emprunter aux prix de l’année. L’avance n’est ni une prestation supplémentaire ni une charge d’intérêts.

| Année | Encours, Md€ 2026 | Variation de volume | Indice des prix | Encours, Md€ courants | Flux, Md€ courants |
|---|---:|---:|---:|---:|---:|
| 2028 | 0,125883 | 0,125883 | 1,041420 | 0,131097 | 0,131097 |
| 2029 | 0,251766 | 0,125883 | 1,062248 | 0,267438 | 0,136341 |
| 2030 | 0,377649 | 0,125883 | 1,083493 | 0,409180 | 0,141742 |
| 2031 | 0,503532 | 0,125883 | 1,105163 | 0,556485 | 0,147305 |
| 2032 | 0,503532 | 0,000000 | 1,127267 | 0,567615 | 0,011130 |

#### D034 · Moyens nationaux et capacité de reconversion

**[Estimation ordre de grandeur]** Md€ 2026. Les trois derniers plafonds sont en entrées, sans arriéré. Le contrôle déduit les engagements antérieurs avant de calculer les places.

| Année | Amorçage | Crédits de parcours | Perte d’IS réservée | Besoin du budget général | 4 220 € | 4 600 € | 6 720 € |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2028 | 0,02000 | 0,06752 | 0,01024 | 0,09776 | 16 000 | 14 678 | 10 047 |
| 2029 | 0,00000 | 0,13504 | 0,02048 | 0,15552 | 32 000 | 29 356 | 20 095 |
| 2030 | 0,00000 | 0,20256 | 0,03072 | 0,23328 | 48 000 | 44 034 | 30 142 |
| 2031 | 0,00000 | 0,27008 | 0,04096 | 0,31104 | 64 000 | 58 713 | 40 190 |
| 2032 | 0,00000 | 0,33760 | 0,05120 | 0,38880 | 80 000 | 73 391 | 50 238 |

#### D066 · Droit à dégrèvement de CFE

**[Estimation ordre de grandeur]** Md€ 2026. Pour chaque base de TVA, le dégrèvement liquidable est indiqué en positif. Le solde retranche cet allègement et les dépenses de compensation et de mise en œuvre.

| Année | Dépenses | TVA basse | CFE | Solde | TVA centrale | CFE | Solde | TVA haute | CFE | Solde |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2028 | 0,700 | 0,563934 | 0,000000 | −0,136066 | 0,772737 | 0,000000 | 0,072737 | 0,818773 | 0,000000 | 0,118773 |
| 2029 | 0,650 | 0,563934 | 0,000000 | −0,086066 | 0,772737 | 0,122737 | 0,000000 | 0,818773 | 0,168773 | 0,000000 |
| 2030 | 0,650 | 0,563934 | 0,000000 | −0,086066 | 0,772737 | 0,122737 | 0,000000 | 0,818773 | 0,168773 | 0,000000 |
| 2031 | 0,650 | 0,563934 | 0,000000 | −0,086066 | 0,772737 | 0,122737 | 0,000000 | 0,818773 | 0,168773 | 0,000000 |
| 2032 | 0,650 | 0,563934 | 0,000000 | −0,086066 | 0,772737 | 0,122737 | 0,000000 | 0,818773 | 0,168773 | 0,000000 |

## 14. Trajectoires civiles et écart aux objectifs antérieurs

**[Estimation ordre de grandeur]** Les tableaux donnent le PIB réel en Md€ 2026, les autres comptes en Md€ courants, les ratios et taux en %. Le solde est positif en excédent. Dans les comparaisons de taux, le déficit est au contraire le montant à couvrir, positif en déficit. Un point de base représente un centième de point de pourcentage.

Dans le détail des émissions, l’effet d’activité et le retour sur les prélèvements sont réels. ¹ Le besoin brut long exclut la rotation des bons courts. Les surcharges sont les différences de charge en euros courants contre le central, intérêts sur le supplément de dette compris.

Le dernier tableau de chaque programme rapproche la marge directe et l’ancien effort H, tous deux en Md€ 2026. La marge directe est le produit national net moins le besoin sectoriel primaire. H décrivait l’objectif antérieur avec ses propres hypothèses. L’écart à la cible recalculé mesure le déficit effectif simulé moins le déficit qu’autorisait l’ancienne cible, évaluée au nouveau PIB en ajoutant l’ancien plafond d’emprunt sectoriel, puis déflaté. Il inclut la rétroaction du PIB et les changements de taux. La plus-value de solde compare le compte complet à un témoin sans politique nouvelle. Les deux dernières colonnes sont en Md€ courants, à PIB donné. Elles mesurent le déficit au-delà de 3 % du PIB et la hausse de dette au-delà de ce qui garderait le ratio de l’année précédente. Corriger l’un de ces écarts peut modifier l’activité, ce qui empêche d’en garantir le résultat par une simple règle de trois.

### 14.1. La République des capacités essentielles

| Exercice | PIB réel | PIB courant | Recettes | Dépenses | Primaire | Intérêts | Solde | Solde / PIB | Dette | Dette / PIB |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2027 | 3065,23 | 3129,60 | 1630,52 | 1787,00 | −62,59 | 93,89 | −156,48 | −5,00 | 3818,11 | 122,00 |
| 2028 | 3104,68 | 3233,27 | 1704,60 | 1865,72 | −54,69 | 106,43 | −161,12 | −4,98 | 3981,84 | 123,15 |
| 2029 | 3124,45 | 3318,94 | 1767,23 | 1940,03 | −47,21 | 125,59 | −172,80 | −5,21 | 4157,29 | 125,26 |
| 2030 | 3146,26 | 3408,95 | 1829,75 | 2015,18 | −42,83 | 142,61 | −185,43 | −5,44 | 4345,44 | 127,47 |
| 2031 | 3170,23 | 3503,63 | 1892,19 | 2091,09 | −39,57 | 159,34 | −198,90 | −5,68 | 4547,10 | 129,78 |
| 2032 | 3196,17 | 3602,94 | 1953,92 | 2168,79 | −38,04 | 176,84 | −214,88 | −5,96 | 4764,80 | 132,25 |

| Année | Intérêts 0 | Int. +50 | Int. +100 | Déficit 0 | Déf. +50 | Déf. +100 | Dette 0 | Dette +50 | Dette +100 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2027 | 93,89 | 93,89 | 93,89 | 5,00 | 5,00 | 5,00 | 122,00 | 122,00 | 122,00 |
| 2028 | 106,43 | 108,30 | 110,17 | 4,98 | 5,04 | 5,10 | 123,15 | 123,21 | 123,27 |
| 2029 | 125,59 | 130,91 | 136,27 | 5,21 | 5,37 | 5,53 | 125,26 | 125,48 | 125,69 |
| 2030 | 142,61 | 151,01 | 159,53 | 5,44 | 5,69 | 5,94 | 127,47 | 127,93 | 128,39 |
| 2031 | 159,34 | 170,86 | 182,61 | 5,68 | 6,01 | 6,34 | 129,78 | 130,56 | 131,34 |
| 2032 | 176,84 | 191,74 | 207,02 | 5,96 | 6,38 | 6,80 | 132,25 | 133,41 | 134,60 |

[Estimation ordre de grandeur] Les achats de titres de 2,50 par an s’ajoutent au financement sans peser sur le solde tant que le test d’investisseur est satisfait. Les transferts de 2,50 sont déjà en T. La comparaison à cinq ans constituait un dépôt de 0,027 sur les loyers nets des offices, soit 0,045 − 0,018. Sans ces loyers, aucune réserve ne se constitue. Le flux de dépôt civil est nul, sans emprunt dédié. Un reclassement du titre en transfert aggrave le déficit du même montant qu’il enlève aux acquisitions nettes, à dette inchangée. Aucun second tirage de 2,00, ancien plafond d’emprunt productif.

[Estimation ordre de grandeur] Financement net de dette en 2032 de 217,69 Md€ courants, soit un déficit de 214,88 et un ajustement stock-flux de 2,82. La dette atteint 132,25 % du PIB au centre et 134,60 % sous +100 points de base. L’écart à l’ancienne cible de déficit, recalculé avec l’activité et les taux retenus, représente encore 100,72 Md€ 2026. Les émissions couvrent ce besoin en simulation. Un échec du placement impose l’arrêt des engagements discrétionnaires, puis une loi financière rectificative.

| Année | Émissions nettes | Besoin brut long¹ | Stock-flux | Effet d’activité réel | Retour sur PO réel | Taux apparent | Surcharge +50 | Surcharge +100 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 2028 | 163,73 | 509,87 | 2,60 | −3,47 | −1,54 | 2,79 | 1,86 | 3,74 |
| 2029 | 175,46 | 578,47 | 2,66 | −14,77 | −6,56 | 3,15 | 5,32 | 10,68 |
| 2030 | 188,14 | 511,11 | 2,71 | −24,35 | −10,81 | 3,43 | 8,40 | 16,93 |
| 2031 | 201,67 | 524,67 | 2,76 | −32,09 | −14,25 | 3,67 | 11,52 | 23,27 |
| 2032 | 217,69 | 546,16 | 2,82 | −38,17 | −16,95 | 3,89 | 14,90 | 30,17 |

| Année | Besoin civil | Marge directe | H initial | Marge moins H | Écart à la cible recalculé | Plus-value de solde | Écart à 3 % | Écart stabilisant |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 2028 | 6,78 | 11,19 | 37,07 | −25,89 | 27,02 | 9,82 | 64,13 | 37,25 |
| 2029 | 8,28 | 24,90 | 82,91 | −58,01 | 71,27 | 19,08 | 73,23 | 69,95 |
| 2030 | 10,97 | 34,70 | 92,27 | −57,58 | 80,28 | 25,56 | 83,17 | 75,39 |
| 2031 | 12,92 | 42,49 | 101,72 | −59,23 | 89,61 | 31,11 | 93,80 | 80,98 |
| 2032 | 14,54 | 47,89 | 111,24 | −63,35 | 100,72 | 35,22 | 106,79 | 88,81 |

### 14.2. Libérer l'offre et assurer les transitions

| Exercice | PIB réel | PIB courant | Recettes | Dépenses | Primaire | Intérêts | Solde | Solde / PIB | Dette | Dette / PIB |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2027 | 3065,23 | 3129,60 | 1630,52 | 1787,00 | −62,59 | 93,89 | −156,48 | −5,00 | 3818,11 | 122,00 |
| 2028 | 3105,30 | 3233,92 | 1702,41 | 1862,81 | −54,04 | 106,36 | −160,40 | −4,96 | 3978,64 | 123,03 |
| 2029 | 3128,50 | 3323,24 | 1761,22 | 1936,43 | −49,77 | 125,44 | −175,21 | −5,27 | 4153,98 | 125,00 |
| 2030 | 3151,58 | 3414,71 | 1824,72 | 2009,89 | −42,79 | 142,38 | −185,17 | −5,42 | 4339,30 | 127,08 |
| 2031 | 3174,60 | 3508,45 | 1887,07 | 2084,38 | −38,37 | 158,94 | −197,31 | −5,62 | 4536,76 | 129,31 |
| 2032 | 3198,02 | 3605,02 | 1947,15 | 2157,14 | −33,83 | 176,16 | −209,99 | −5,82 | 4746,75 | 131,67 |

| Année | Intérêts 0 | Int. +50 | Int. +100 | Déficit 0 | Déf. +50 | Déf. +100 | Dette 0 | Dette +50 | Dette +100 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2027 | 93,89 | 93,89 | 93,89 | 5,00 | 5,00 | 5,00 | 122,00 | 122,00 | 122,00 |
| 2028 | 106,36 | 108,21 | 110,08 | 4,96 | 5,02 | 5,07 | 123,03 | 123,09 | 123,14 |
| 2029 | 125,44 | 130,73 | 136,08 | 5,27 | 5,43 | 5,59 | 125,00 | 125,21 | 125,43 |
| 2030 | 142,38 | 150,76 | 159,25 | 5,42 | 5,67 | 5,92 | 127,08 | 127,53 | 127,99 |
| 2031 | 158,94 | 170,42 | 182,12 | 5,62 | 5,95 | 6,28 | 129,31 | 130,08 | 130,86 |
| 2032 | 176,16 | 190,98 | 206,18 | 5,82 | 6,24 | 6,66 | 131,67 | 132,83 | 134,01 |

[Estimation ordre de grandeur] L’encours de l’avance représente un quart des droits carbone calculés. Seule la variation des encours en euros courants affecte la dette. Les versements suivent la recette. En 2032, même avec des volumes stables, la hausse du niveau des prix nécessite encore 0,01113 Md€ courants. Le coût de portage de 0,01515 à régime de référence est retiré du fonctionnement avant calcul des intérêts nationaux. Le crédit robotisation est un coût de 1,70 jusqu’en 2031 et zéro ensuite. La compensation CNAV est un transfert entre administrations.

[Estimation ordre de grandeur] Financement net de dette en 2032 de 210,00 Md€ courants, soit un déficit de 209,99 et un ajustement stock-flux de 0,01. La dette atteint 131,67 % du PIB au centre et 134,01 % sous +100 points de base. L’écart à l’ancienne cible de déficit, recalculé avec l’activité et les taux retenus, représente encore 122,32 Md€ 2026. Les émissions couvrent ce besoin en simulation. Un échec du placement impose l’arrêt des engagements discrétionnaires, puis une loi financière rectificative.

| Année | Émissions nettes | Besoin brut long¹ | Stock-flux | Effet d’activité réel | Retour sur PO réel | Taux apparent | Surcharge +50 | Surcharge +100 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 2028 | 160,53 | 506,67 | 0,13 | −2,84 | −1,26 | 2,79 | 1,86 | 3,72 |
| 2029 | 175,35 | 578,36 | 0,14 | −10,73 | −4,76 | 3,15 | 5,30 | 10,64 |
| 2030 | 185,31 | 508,28 | 0,14 | −19,04 | −8,45 | 3,43 | 8,38 | 16,87 |
| 2031 | 197,46 | 520,46 | 0,15 | −27,72 | −12,31 | 3,66 | 11,47 | 23,18 |
| 2032 | 210,00 | 538,46 | 0,01 | −36,33 | −16,13 | 3,88 | 14,82 | 30,02 |

| Année | Besoin civil | Marge directe | H initial | Marge moins H | Écart à la cible recalculé | Plus-value de solde | Écart à 3 % | Écart stabilisant |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 2028 | 5,13 | 11,53 | 46,36 | −34,83 | 36,02 | 10,52 | 63,38 | 33,25 |
| 2029 | 7,22 | 20,69 | 88,82 | −68,13 | 80,47 | 16,82 | 75,51 | 65,46 |
| 2030 | 9,48 | 32,37 | 105,83 | −73,46 | 95,26 | 25,80 | 82,73 | 70,97 |
| 2031 | 11,37 | 41,63 | 119,60 | −77,97 | 108,69 | 32,55 | 92,06 | 78,33 |
| 2032 | 9,75 | 50,81 | 133,32 | −82,51 | 122,32 | 39,55 | 101,84 | 85,13 |

### 14.3. Le travail et les services à l'échelle du bassin de vie

| Exercice | PIB réel | PIB courant | Recettes | Dépenses | Primaire | Intérêts | Solde | Solde / PIB | Dette | Dette / PIB |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2027 | 3065,23 | 3129,60 | 1630,52 | 1787,00 | −62,59 | 93,89 | −156,48 | −5,00 | 3818,11 | 122,00 |
| 2028 | 3105,05 | 3233,67 | 1703,26 | 1860,93 | −51,39 | 106,29 | −157,68 | −4,88 | 3975,79 | 122,95 |
| 2029 | 3128,10 | 3322,82 | 1766,33 | 1936,53 | −45,02 | 125,18 | −170,20 | −5,12 | 4145,99 | 124,77 |
| 2030 | 3151,78 | 3414,94 | 1826,24 | 2010,45 | −42,23 | 141,97 | −184,20 | −5,39 | 4330,19 | 126,80 |
| 2031 | 3176,05 | 3510,05 | 1888,19 | 2084,68 | −38,01 | 158,48 | −196,49 | −5,60 | 4526,68 | 128,96 |
| 2032 | 3200,82 | 3608,18 | 1952,16 | 2161,52 | −33,71 | 175,66 | −209,37 | −5,80 | 4736,05 | 131,26 |

| Année | Intérêts 0 | Int. +50 | Int. +100 | Déficit 0 | Déf. +50 | Déf. +100 | Dette 0 | Dette +50 | Dette +100 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2027 | 93,89 | 93,89 | 93,89 | 5,00 | 5,00 | 5,00 | 122,00 | 122,00 | 122,00 |
| 2028 | 106,29 | 108,14 | 109,99 | 4,88 | 4,93 | 4,99 | 122,95 | 123,01 | 123,06 |
| 2029 | 125,18 | 130,45 | 135,76 | 5,12 | 5,28 | 5,44 | 124,77 | 124,99 | 125,20 |
| 2030 | 141,97 | 150,30 | 158,75 | 5,39 | 5,64 | 5,89 | 126,80 | 127,25 | 127,71 |
| 2031 | 158,48 | 169,90 | 181,55 | 5,60 | 5,92 | 6,26 | 128,96 | 129,73 | 130,51 |
| 2032 | 175,66 | 190,42 | 205,55 | 5,80 | 6,21 | 6,63 | 131,26 | 132,41 | 133,59 |

[Estimation ordre de grandeur] Aucune opération nouvelle sur actifs financiers n’est chiffrée hors solde. Les travaux publics restent des dépenses à mesure des livraisons. Rapprocher parcelle, marché, facture, bénéficiaire et exercice des friches industrielles de 0,760 et du logement de 0,200. Aucune facture commune établie. Vingt doubles de 1 M€ réduiraient l’investissement de 0,020 une seule fois, avant de recalculer la demande.

[Estimation ordre de grandeur] Financement net de dette en 2032 de 209,37 Md€ courants, soit un déficit de 209,37 et un ajustement stock-flux de 0,00. La dette atteint 131,26 % du PIB au centre et 133,59 % sous +100 points de base. L’écart à l’ancienne cible de déficit, recalculé avec l’activité et les taux retenus, représente encore 102,51 Md€ 2026. Les émissions couvrent ce besoin en simulation. Un échec du placement impose l’arrêt des engagements discrétionnaires, puis une loi financière rectificative.

| Année | Émissions nettes | Besoin brut long¹ | Stock-flux | Effet d’activité réel | Retour sur PO réel | Taux apparent | Surcharge +50 | Surcharge +100 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 2028 | 157,68 | 503,82 | 0,00 | −3,09 | −1,37 | 2,78 | 1,85 | 3,71 |
| 2029 | 170,20 | 573,21 | 0,00 | −11,12 | −4,94 | 3,15 | 5,27 | 10,59 |
| 2030 | 184,20 | 507,17 | 0,00 | −18,83 | −8,36 | 3,42 | 8,33 | 16,78 |
| 2031 | 196,49 | 519,50 | 0,00 | −26,27 | −11,67 | 3,66 | 11,42 | 23,07 |
| 2032 | 209,37 | 537,83 | 0,00 | −33,52 | −14,88 | 3,88 | 14,76 | 29,89 |

| Année | Besoin civil | Marge directe | H initial | Marge moins H | Écart à la cible recalculé | Plus-value de solde | Écart à 3 % | Écart stabilisant |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 2028 | 3,03 | 14,19 | 40,17 | −25,98 | 27,20 | 13,13 | 60,67 | 30,71 |
| 2029 | 6,37 | 25,34 | 82,74 | −57,41 | 69,51 | 21,53 | 70,52 | 60,58 |
| 2030 | 8,94 | 32,79 | 93,58 | −60,78 | 81,76 | 26,69 | 81,75 | 69,27 |
| 2031 | 10,36 | 41,32 | 104,46 | −63,14 | 92,04 | 33,30 | 91,19 | 75,89 |
| 2032 | 11,88 | 49,67 | 115,36 | −65,69 | 102,51 | 40,10 | 101,12 | 82,82 |

### 14.4. Habiter les territoires et préserver les ressources

| Exercice | PIB réel | PIB courant | Recettes | Dépenses | Primaire | Intérêts | Solde | Solde / PIB | Dette | Dette / PIB |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2027 | 3065,23 | 3129,60 | 1630,52 | 1787,00 | −62,59 | 93,89 | −156,48 | −5,00 | 3818,11 | 122,00 |
| 2028 | 3103,23 | 3231,76 | 1705,05 | 1861,01 | −49,71 | 106,25 | −155,96 | −4,83 | 3974,07 | 122,97 |
| 2029 | 3124,22 | 3318,70 | 1764,30 | 1935,30 | −45,89 | 125,11 | −171,00 | −5,15 | 4145,07 | 124,90 |
| 2030 | 3147,56 | 3410,36 | 1826,34 | 2009,56 | −41,32 | 141,90 | −183,22 | −5,37 | 4328,29 | 126,92 |
| 2031 | 3171,90 | 3505,47 | 1888,34 | 2084,32 | −37,60 | 158,38 | −195,98 | −5,59 | 4524,27 | 129,06 |
| 2032 | 3197,71 | 3604,67 | 1949,69 | 2161,30 | −36,01 | 175,60 | −211,61 | −5,87 | 4735,88 | 131,38 |

| Année | Intérêts 0 | Int. +50 | Int. +100 | Déficit 0 | Déf. +50 | Déf. +100 | Dette 0 | Dette +50 | Dette +100 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2027 | 93,89 | 93,89 | 93,89 | 5,00 | 5,00 | 5,00 | 122,00 | 122,00 | 122,00 |
| 2028 | 106,25 | 108,09 | 109,94 | 4,83 | 4,88 | 4,94 | 122,97 | 123,03 | 123,08 |
| 2029 | 125,11 | 130,38 | 135,68 | 5,15 | 5,31 | 5,47 | 124,90 | 125,11 | 125,33 |
| 2030 | 141,90 | 150,23 | 158,67 | 5,37 | 5,62 | 5,86 | 126,92 | 127,37 | 127,83 |
| 2031 | 158,38 | 169,79 | 181,42 | 5,59 | 5,92 | 6,25 | 129,06 | 129,83 | 130,61 |
| 2032 | 175,60 | 190,35 | 205,47 | 5,87 | 6,28 | 6,70 | 131,38 | 132,54 | 133,71 |

[Estimation ordre de grandeur] Le différé de 25 % des droits recouvrables se rembourse par cinquièmes. Le produit correspondant étant écarté, la créance additionnelle est nulle. Les 0,02625 de variation de la cinquième année restent un test sur l’ancienne assiette et sont absents de la dette simulée. La valeur faciale des garanties industrielles ne finance aucune dépense.

[Estimation ordre de grandeur] Financement net de dette en 2032 de 211,61 Md€ courants, soit un déficit de 211,61 et un ajustement stock-flux de 0,00. La dette atteint 131,38 % du PIB au centre et 133,71 % sous +100 points de base. L’écart à l’ancienne cible de déficit, recalculé avec l’activité et les taux retenus, représente encore 110,97 Md€ 2026. Les émissions couvrent ce besoin en simulation. Un échec du placement impose l’arrêt des engagements discrétionnaires, puis une loi financière rectificative.

| Année | Émissions nettes | Besoin brut long¹ | Stock-flux | Effet d’activité réel | Retour sur PO réel | Taux apparent | Surcharge +50 | Surcharge +100 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 2028 | 155,96 | 502,10 | 0,00 | −4,91 | −2,18 | 2,78 | 1,84 | 3,70 |
| 2029 | 171,00 | 574,01 | 0,00 | −15,00 | −6,66 | 3,15 | 5,26 | 10,57 |
| 2030 | 183,22 | 506,19 | 0,00 | −23,06 | −10,24 | 3,42 | 8,32 | 16,77 |
| 2031 | 195,98 | 518,99 | 0,00 | −30,42 | −13,51 | 3,66 | 11,41 | 23,05 |
| 2032 | 211,61 | 540,07 | 0,00 | −36,64 | −16,27 | 3,88 | 14,75 | 29,88 |

| Année | Besoin civil | Marge directe | H initial | Marge moins H | Écart à la cible recalculé | Plus-value de solde | Écart à 3 % | Écart stabilisant |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 2028 | 2,08 | 16,61 | 43,26 | −26,65 | 28,73 | 14,78 | 59,00 | 31,31 |
| 2029 | 3,95 | 26,25 | 85,78 | −59,54 | 73,50 | 20,78 | 71,44 | 64,10 |
| 2030 | 6,18 | 35,51 | 99,71 | −64,20 | 87,27 | 27,60 | 80,91 | 68,74 |
| 2031 | 7,85 | 43,53 | 110,44 | −66,91 | 98,03 | 33,76 | 90,82 | 75,27 |
| 2032 | 9,32 | 49,01 | 121,17 | −72,16 | 110,97 | 38,12 | 103,47 | 83,57 |

### 14.5. Risque conjoint et financement manquant

Dette fin 2032 en % du PIB. Le témoin prolonge la base sans politique nouvelle. Le cas sans couverture exécute les politiques sectorielles mais retire les trois barèmes nationaux. Les rendements hauts supposent les taux de marché centraux. Le test bas et +100 pb combine la borne de réalisation prudente de chaque ligne avec le choc de refinancement. Les deux dernières colonnes font varier de 25 % l’ensemble des réponses du PIB. Les bornes sont des expériences, sans interprétation probabiliste.

| Programme | Témoin | Sans couverture | Central | Rendements hauts | Bas et +100 pb | Aucun produit sectoriel¹ | Réponse 75 % | Réponse 125 % |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| P1 | 133,94 | 135,11 | 132,25 | 131,92 | 135,12 | 135,34 | 131,44 | 133,06 |
| P2 | 133,94 | 134,38 | 131,67 | 131,39 | 134,40 | 134,65 | 130,94 | 132,40 |
| P3 | 133,94 | 134,01 | 131,26 | 130,96 | 134,03 | 134,16 | 130,58 | 131,95 |
| P4 | 133,94 | 134,12 | 131,38 | 131,11 | 134,12 | 134,24 | 130,60 | 132,17 |

¹ Le test sans produits sectoriels annule simultanément toutes les nouvelles rentrées et toutes les économies sectorielles. Il conserve les pertes et les coûts programmés, y compris les dégrèvements déjà liquidés si le recouvrement échoue après leur attribution, à l’exception des transferts strictement liés à la recette carbone, de leur avance et des droits différés sans créance. Il retient les trois barèmes nationaux en borne basse et +100 pb. Il s’agit d’un test de financement des coûts centraux. La borne défavorable des coûts, les appels de garanties ou les désordres de chantier se testent séparément.

| Programme | Marge directe minimale 2028–2032 sans produits sectoriels | Solde 2032 sans couverture, % PIB | Dette 2032 sans couverture, % PIB | Écart au plafond initial, Md€ 2026 |
|---|---:|---:|---:|---:|
| P1 | 6,58 | −7,33 | 135,11 | 100,72 |
| P2 | 6,91 | −7,16 | 134,38 | 122,32 |
| P3 | 10,74 | −7,16 | 134,01 | 102,51 |
| P4 | 13,05 | −7,15 | 134,12 | 110,97 |

### 14.6. Surcoûts et défaut de recouvrement simultanés

**[Estimation ordre de grandeur]** Reprendre le test sans produits sectoriels, y compris les pertes déjà liquidées, le rendement national bas et +100 pb. Ajouter 10 % du fonctionnement et de l’investissement sectoriels avant économies, chaque année. C’est une hypothèse uniforme de dépassement réel après engagement. Les prestations, les transferts et les admissions n’augmentent pas. Le supplément de prix n’ajoute aucun volume livré ni aucune impulsion de demande réelle. Il s’agit d’un risque à provisionner par collectif, sans relèvement automatique des autorisations, des tarifs ou des plafonds d’admission.

Les cinq surcoûts et la plus petite marge primaire directe de la période sont en Md€ 2026. La dernière colonne, en Md€ courants, compare la charge d’intérêts à celle du même test sans surcoût. Le cas ne couvre ni les appels de garanties massifs ni la rupture du marché obligataire.

| Programme | Surcoût 2028 à 2032 | Marge directe minimale | Déficit 2032, % PIB | Dette 2032, % PIB | Coût d’intérêts additionnel en 2032 |
|---|---:|---:|---:|---:|---:|
| P1 | 0,319 / 0,499 / 0,791 / 1,012 / 1,155 | 6,258 | 7,19 | 135,47 | 0,224 |
| P2 | 0,206 / 0,285 / 0,404 / 0,493 / 0,536 | 6,708 | 6,97 | 134,72 | 0,117 |
| P3 | 0,309 / 0,670 / 0,955 / 1,130 / 1,317 | 10,428 | 6,96 | 134,31 | 0,261 |
| P4 | 0,190 / 0,302 / 0,436 / 0,529 / 0,590 | 12,863 | 6,97 | 134,31 | 0,123 |

Une marge directe positive teste la couverture des politiques sectorielles. Le service de la dette, la contraction des assiettes et le déficit de départ restent à financer. La trajectoire au taux central nécessite des emprunts croissants. Elle n’est pas soutenable à politique inchangée au-delà de l’horizon. Aucune des anciennes valeurs cibles n’est retenue comme prévision. Les scénarios ne doivent pas être engagés en bloc si la trajectoire de dette, l’accord européen ou la capacité de placement font défaut.

Dès la préparation de chaque budget, réserver la paie, les droits ouverts et les contrats signés, puis vérifier le coût des tranches nouvelles à la borne prudente. L’autorisation maximale est le moindre des crédits votés, de la marge de financement disponible et de la capacité physique. Si l’un est nul, aucune tranche nouvelle de la catégorie concernée. Les tableaux ne simulent ni une annulation sans coût des engagements passés ni des recettes correctrices improvisées.

## 15. Paiements et engagements au-delà de 2032

La cinquième annuité sectorielle n’est pas toujours l’année civile 2032. Les enveloppes temporaires s’éteignent à la date prévue. Une prolongation exige un nouveau vote. Les tableaux détaillés des sites de calcul, de la compensation CNAV, des contrats agricoles et des droits différés se trouvent aux sections 1.5 à 4.5 des scénarios.

### Électricité, climat et avances du Trésor

[Estimation ordre de grandeur] Même référence physique pour les quatre choix du thème 01, 359 × 0,98^(année − 2025) donne 311,66 puis 281,71 MtCO₂e hors utilisation des terres en 2032 et 2037. Cette convention de comparaison ne constitue pas un objectif national. Les gains additionnels ci-dessous sont exclusifs. Éliminer les kilomètres, bâtiments ou achats d’électricité déjà modifiés par une autre politique avant toute agrégation avec les thèmes 02, 04 ou 05.

| Choix | Émissions évitées en 2032 / 2037 en Mt | Condition de validité |
|---|---:|---|
| P1 | 0,185 / 0,370 | Disponibilité supplémentaire du parc existant, aucun apport de l’EPR2 avant 2038 |
| P2 | 0,915 / 1,720 | Substitutions nettes de l’électricité supplémentaire, complément national de 20 €/t |
| P3 | 0,226 / 0,304 | Effacement de 580 puis 780 sites, après déduction de la recharge |
| P4 | 0,444 / 1,047 | 70 puis 165 lots de chaleur, après appoint et auxiliaires |

Avant engagement, rapprocher les heures de production récupérée, l’effacement et la recharge d’une même chronique horaire. Distinguer gaz marginal évité, exportations et reports vers d’autres heures. Si la recharge de P3 utilise aussi du gaz, l’effet devient une hausse de 0,032 puis 0,043 Mt. En P4, l’arrêt prolongé de la source industrielle ajoute 0,010 Mt par lot affecté sur une année entière. Les tarifs et l’exposition financière sont recalculés dans le scénario 4.

[Estimation ordre de grandeur] Pour P1, la comparaison retenait 0,608 Md€ de gaz. Le registre passe au produit net de 0,5723, soit un besoin de 0,1177 pour 0,690 de charges. Les tirages garantis n’aggravent pas automatiquement le déficit. La bonification à 3 % sur 10 Md€ d’encours moyen atteint 0,300 en 2032 puis 0,900 sur 30 en 2037 si les tirages se poursuivent sans amortissement. À autres postes fixes, le besoin P1-01 passe à 0,7177. P3 et P4 appliquent des taux alternatifs à l’assiette du gaz. En P4, retirer les volumes remplacés nets du secours avant la réaction au prix, puis l’érosion d’accise antérieure.

La baisse électrique de P2 est recalculée au § 13.2 sur le fret net, après pertes d’accises, gestion, pilote et réservation du portage. À terme, l’encours de l’avance est le quart des droits carbone effectivement dus. Les quatre renouvellements trimestriels ne s’ajoutent jamais à l’encours. Une poursuite après 2032 exige un nouveau chiffrage sur les volumes résiduels et les conditions du marché.

### Engagements de recherche et personnels de l’éducation

[Estimation ordre de grandeur] Les quatre options du thème 07 commencent par une tranche préparatoire en 2027. Une enveloppe de recherche est inscrite en investissement pour la seule part capitalisable de la production. Vérifier le propriétaire et les droits d’usage, retirer les transferts entre administrations et compter chaque rémunération une fois.

- **P1.** Les 90 plateformes actives emploient 90 × 4 = 360 équivalents temps plein et consomment 90 × 1 000 MWh = 90 GWh par an. Avec 30 acquisitions à 6,5 M€ et 90 sites exploités à 0,75 M€, la charge 2032 vaut 0,2625 Md€. En 2033, 120 sites coûteraient 0,090 Md€ à exploiter. Pour les consortiums, 55 signatures × 50 M€ − 2 Md€ payés laissent 0,750 à décaisser en 2033–2036, soit 0,400 / 0,250 / 0,050 / 0,050. Ces obligations préemptent toute reconduction de la ligne.
- **P2.** Les contrats de décharge laissent 0,8 × 0,100 = 0,080 Md€ à payer après 2032. Une réduction des places privées impose une nouvelle simulation des admissions et des temps de trajet avant extension.
- **P3.** Les crédits de l’État et des collectivités atteignent 0,4650 et 0,2094 Md€ après élimination des concours internes. L’exploitation du stock de matériel mobilise encore 0,020 en 2033. Les 4 000 postes et les circuits de desserte nécessitent des crédits annuels distincts.
- **P4.** Les primes déjà engagées représentent 0,8 × 0,200 = 0,160 Md€ au-delà de 2032. L’exploitation des équipements coûte 0,030 en 2033. Le plafond de 500 000 places de tutorat exige 500 000 / 3,5 ≈ 142 857 missions de groupe. À 32 798 missions, il manque environ 110 059 missions équivalentes. À 65 €/h, les heures de 11 006 intervenants contractuels coûtent 343,38 M€ déjà inclus dans le plafond. À 75 €, la dépense totale de l’option devrait atteindre 1,0660 Md€. À autres dépenses constantes, 114 793 places limiteraient la dépense annuelle de l’option à 0,6583 au lieu de 1,0132. Les crédits conditionnels non consommés restent sans emploi jusqu’à la vérification des recrutements.

**P4, passage des rentrées aux exercices civils.** [Estimation ordre de grandeur] Le cumul de 3,1823 Md€ du thème 07 comprend les 32 semaines de tutorat de la rentrée 2032. Si 12 sont réalisées avant le 31 décembre et si la gestion suit les heures, il faut retrancher 20 / 32 × 0,46071 = 0,28794 et inscrire ce même montant en 2033 au titre de cette rentrée. Le cumul payé à fin 2032 serait de 2,8944 Md€ après arrondi, en maintenant toutes les autres lignes. Compter l’exercice 2032 comme 20 / 32 de la tranche 2031 à 30 % et 12 / 32 de la tranche 2032 à 100 %, soit 0,25915 Md€ de tutorat. En présence de 2 000 intervenants supplémentaires attestés, le plafond annualisé tombe à 114 793 + 2 000 × 10 × 3,5 = 184 793 élèves. À 65 € de l’heure et 30 € de frais par place, l’option coûte alors 0,7228 Md€ annualisé, toutes lignes incluses. Actualiser le reliquat de 2033 selon les inscriptions réelles. Le redéploiement d’un enseignant affecté au remplacement ne compte pas comme un recrutement net.

**P2, admissions et soutien.** [Estimation ordre de grandeur] Avec 80 % de participation dans les bassins fictifs du § 5.5 du thème 07, les 229 730 boursiers donnent 183 784 demandes. Le public dispose de places pour 0,8 × (50 × 2 512 + 30 × 2 041 + 20 × 1 570) = 174 584 élèves. Les établissements conventionnés ajoutent, après le plafond par bassin, 50 × 80 + 30 × 100 + 20 × 60 = 8 200 places. À 700 € par bénéficiaire, la dépense de soutien est de 127,949 M€ sur 182 784 places contre 122,209 M€ sans convention. Le coût total du choix scolaire devient respectivement 0,407949 et 0,402209 Md€. Ces hypothèses ne changent pas les admissions par elles-mêmes. Dans la cohorte distincte de 2 000 résidents, pour 100 admissions privées dont b boursiers venus du collège Q, l’indice vaut |b / 600 − (100 − b) / 1 400|. Il atteint 0,0476 avec 10, 0,0190 avec 22 et 0,0119 avec 25, contre zéro sans transfert. Tester les chiffres des vœux et des offres acceptées chaque année. La convention de soutien seule ne garantit aucun recrutement social particulier. Sans engagement d’admission réalisable et légal, retenir le recrutement autonome pour le contrôle de ségrégation et le seul public pour les crédits non signés. Suspendre l’expansion en cas de détérioration d’au moins 0,02 deux années de suite.

### Santé, salaires et renouvellements

[Estimation ordre de grandeur] Le thème 08 retient une assiette privée de 754 Md€ constants. Au centre, la recette consolidée vaut 754 × taux × (1 − 50 % × 25 %), moins la taxe de solidarité additionnelle (TSA) perdue sur les primes dans P2. Les cumuls en Md€ 2026 ci-dessous reprennent les montants sectoriels avant régularisation des cotisations. Ils incluent l’entretien du stock et les renouvellements à échéance selon l’option. Ces montants sont déjà compris dans les choix de secteur pour l’exercice de référence.

| Choix | Taux en 2032 | Recettes nettes 2032 | Dépenses / recettes 2028–2032 | Taux annuels 2033 à 2037 en % | Dépenses / recettes 2033–2037 |
|---|---:|---:|---:|---|---:|
| P1 | 0,370 % | 2,441075 | 7,110 / 7,323225 | 0,37 / 0,38 / 0,38 / 0,39 / 0,39 | 12,400 / 12,601225 |
| P2 | 0,385 % | 2,414636 | 7,125 / 7,243908 | 0,370 / 0,375 / 0,375 / 0,380 / 0,385 | 11,675 / 11,809280 |
| P3 | 0,310 % | 2,045225 | 6,108 / 6,135675 | 0,215 chaque année | 7,0275 / 7,092313 |
| P4 | 0,250 % | 1,649375 | 4,89855 / 4,948125 | 0,236 / 0,239 / 0,242 / 0,246 / 0,250 | 7,96425 / 8,002768 |

- **P1.** Les 450 sites en entretien en 2032 deviennent 1 200 en 2037. Ne pas traiter les 150 sites supplémentaires de chaque exercice comme une dépense limitée à la première année.
- **P2.** Pour les consultations, 100 millions × 11 € + 5 millions × 9 € + 20 millions × 2 € + 5 millions × 30 € = 1,335 Md€ de supplément après retrait des remboursements antérieurs. Perte de TSA sur une partie des primes de 105 millions × 9 € × 13,27 % = 0,1254015 Md€. Un calendrier par cinquièmes suppose des dates d’ouverture opposables. Tester des droits nationaux au tarif proportionnel de 20 / 40 / 60 / 80 / 100 % du supplément pour les actes réalisés en 2028–2032, sous réserve d’une base légale et d’une nouvelle estimation du recours. Rapprocher les primes des dates de renouvellement. À volumes inchangés, couvrir intégralement dès 2028 ajouterait 1,335 × 80 % = 1,068 Md€ de dépenses. En cas de répercussion immédiate des primes, ajouter aussi 0,1254015 × 80 % = 0,1003212 de pertes de recettes. Sans crédit dédié, différer l’ouverture complète. Le répit représente 15 millions d’heures. Avec le coefficient de 1,38 et 151,67 heures payées par mois, l’équivalent de 11 373 temps pleins doit être réservé hors prestations déjà financées.
- **P3.** L’assiette qui équilibre 2,040 de dépenses est de 2,040 / (0,00310 × 0,875) = 752,074 Md€. À 716,3 Md€ et incidence fiscale centrale, le taux requis est de 2,040 / (716,3 × 0,875) ≈ 0,3255 %. À taux inchangé, le besoin vaut 2,040 − 716,3 × 0,00310 × 0,875 ≈ 0,097 Md€. Décider de la compensation avant tout achat irréversible. L’entretien supplémentaire atteint 0,015 en 2032 puis 0,018 par an. À partir de 2033, le fonctionnement de 1,4055 inclut déjà ces 18 M€.
- **P4.** Distinguer les 40 672 postes opérationnels du test à domicile des 450 postes de relais en établissement et des 1 500 de conseil. Confronter les heures aux offres salariales bassin par bassin. À 21 € chargés contre 19 € dans le test de coût, 36 millions × 1,38 × 2 € = 99,36 M€ de plus. Après la marge de 16,525 M€, il faut financer 82,835 M€ ou reporter les ouvertures correspondantes. Les 600 places institutionnelles forment un stock. Seuls les logiciels sont ici renouvelés par tranches de 0,020 à 0,100 Md€ sur cinq ans.

Les excédents sectoriels positifs restent provisoires. Réconcilier chaque année l’emploi effectif, le coût des heures, les rémunérations assujetties et l’impôt réellement payé. Les tests de rupture ci-dessus ne s’additionnent pas aux extrêmes croisés de l’annexe.

### Prix d’achat du thème 03 et décisions avant appel d’offres

**Faits observés.** Les données essentielles de la commande publique [S37–S42] ont été interrogées par acheteur et identifiant de marché le 23 décembre 2026. Elles indiquent le montant déclaré à la notification, en euros de l’année du contrat. Pour les accords-cadres, on ignore le montant réellement commandé. Les prestations sont civiles ou industrielles. Elles n’offrent aucune garantie de prix pour des droits de propriété, des habilitations ou des performances spécifiques.

| Poste du thème 03 | Prix ou périmètre observé | Critère de décision |
|---|---|---|
| Rénovation d’un atelier | Quatre lots de travaux d’un ensemble de maintenance de 8 308 m² notifiés en 2024 et 2025, structure 11,751 M€, voirie et aires extérieures 3,192 M€, plomberie et ventilation 1,653 M€, second œuvre 1,542 M€ [S37] | Refaire le métré et les prix de chaque lot, isoler les réseaux et équipements supplémentaires |
| Formation | Un lot de formation à la maintenance industrielle de 12 mois en Auvergne-Rhône-Alpes vaut 1,662 M€ en 2026 [S38] | Obtenir le nombre de stagiaires distincts, de certifications et d’heures fournies |
| Vérifications | Accords-cadres de 0,140 M€ sur six mois pour des contrôles de conformité en laboratoire en 2025 [S39] et de 4,500 M€ sur 48 mois pour la métrologie des enceintes thermiques en 2024 [S42] | Demander le nombre de campagnes, les heures de banc, la nature des validations et les dépenses de sous-traitance |
| Reprise de données | Accord-cadre de 6,617 M€ sur 48 mois pour la branche recouvrement en 2025 [S40] | Séparer la migration, les annuités de service et la conservation des archives |
| Équipements durables | Installation d’un banc mécanique, commande hydraulique et formation pour 0,531 M€ en 2025 [S41] | Écarter les services déjà inclus dans le prix du banc avant de financer séparément la formation et la maintenance |

**[Estimation ordre de grandeur]** Sur le premier ensemble, 18 137 929 / 8 308 ≈ 2 183 € par m² de surface intérieure, aire extérieure comprise au numérateur. Les trois lots hors voirie représentent 14 945 967 / 8 308 ≈ 1 799 €/m². Le prix de 3 000 € par m² du thème 03 représente donc 1,37 à 1,67 fois ces ratios nominaux partiels. Le programme prévoit une rénovation lourde et les marchés portent sur une construction. Réconcilier état initial, reprise des installations, équipements, indexation et travaux manquants avant tout engagement. Par tranche de 10 000 m², un dépassement de 300 €/m² représente 3 M€, soit 0,060 Md€ pour les 20 tranches annuelles de P1.

Pour la formation, il faudrait au moins 167 parcours équivalents de 500 h par lot de 1,662 M€ pour passer sous 10 000 € par parcours. Pour la migration de P2, le plafond de comparaison de 6,617 M€ correspond à environ 6,6 lots budgétés à 1 M€ pour la seule reprise des données. Les quantités associées à ces marchés restent inconnues. Interdire l’ouverture de la tranche en l’absence de deux offres comparables par poste ou d’une justification indépendante des écarts. Conserver les dépenses déjà engagées, sans convertir les différences observées en économies disponibles.

### Renouvellement des équipements de défense

[Estimation ordre de grandeur] Le thème 03 distingue le coût du parc plafonné de la reconduction pure et simple des crédits d’investissement de 2032. Les données suivantes sont des hypothèses alternatives. Les dépenses connexes ne sont retenues qu’une fois et restent soumises à la vérification des catégories de l’OTAN.

| Programme | 2033 | 2034 | 2035 | 2036 | 2037 | Plafond sur cinq ans moins crédits nécessaires |
|---|---:|---:|---:|---:|---:|---:|
| P1 | 1,065 | 1,0875 | 1,125 | 1,1625 | 1,200 | 3,360 |
| P2 | 0,360 | 0,360 | 0,360 | 0,360 | 0,360 | 1,800 |
| P3 | 0,1875 | 0,1875 | 0,1875 | 0,1875 | 0,1875 | 0,1875 |
| P4 | 0,150 | 0,150 | 0,156 | 0,165 | 0,180 | 1,449 |

Une autorisation d’entretien ne devient une dépense effective qu’au service fait. Pour P1, le stock de fin 2031 vaut 2,6 tranches. Avec livraison en fin d’année et entretien au prorata du stock, 2,6 × (0,60 × 3 % + 0,15 × 6,52 %) = 0,072228 Md€ sont dus au lieu des 0,100 prévus au rythme plein. Inscrire 1,772228 de dépense en 2031 sous cette convention, contre 1,800 de recettes si la majoration de 2 % sur 90 Md€ est intégralement recouvrée. Ne pas engager la différence de 0,027772. En 2032, le parc de 3,6 tranches retrouve 0,100 à l’arrondi du dossier. Les 3,6 tranches de ce calcul ne comprennent pas les actifs militaires déjà payés sur d’autres crédits.

Les prix des lots militaires n’ont pas d’équivalent public strictement comparable dans le dossier. Pour P1, 30 lots à 6 000 journées × 1 000 € et 4 M€ de licences et d’essais représentent 180 000 journées et 120 M€ de droits et d’essais. Pour P2, 90 campagnes à 1 500 journées × 1 000 € et 0,5 M€ d’accès exigent 135 000 journées et 45 M€ de moyens d’essai. À prix de journée supérieur de 20 % et dépenses fixes constantes, les besoins augmentent de 0,036 et 0,027 Md€. Ces scénarios alternatifs remplacent la ligne concernée. Exiger un prix par journée, le périmètre des licences, les heures de banc et les droits de sortie dans l’offre avant de valider les volumes.

Au régime de 2032, les quatre enveloppes annuelles alternatives sont de 1,800 / 0,720 / 0,225 / 0,450. La dernière colonne vaut cinq fois ce plafond moins les cinq paiements simulés. Aucune somme n’est réaffectée à G ou H avant inventaire des marchés engagés. Pour la spécialisation alliée, voter en plus 0,180 de migration et une majoration correspondante de 0,2 % de la cotisation d’impôt positive sur 90 Md€ chaque année de 2028 à 2031. Ces quatre engagements de coexistence cessent avant 2032.

### 15.1. La République des capacités essentielles

[Estimation ordre de grandeur] Les achats de titres de 2,50 par an s’ajoutent au financement sans peser sur le solde tant que le test d’investisseur est satisfait. Les transferts de 2,50 sont déjà en T. La comparaison à cinq ans constituait un dépôt de 0,027 sur les loyers nets des offices, soit 0,045 − 0,018. Sans ces loyers, aucune réserve ne se constitue. Le flux de dépôt civil est nul, sans emprunt dédié. Un reclassement du titre en transfert aggrave le déficit du même montant qu’il enlève aux acquisitions nettes, à dette inchangée. Aucun second tirage de 2,00, ancien plafond d’emprunt productif.

[Estimation ordre de grandeur] Financement net de dette en 2032 de 217,69 Md€ courants, soit un déficit de 214,88 et un ajustement stock-flux de 2,82. La dette atteint 132,25 % du PIB au centre et 134,60 % sous +100 points de base. L’écart à l’ancienne cible de déficit, recalculé avec l’activité et les taux retenus, représente encore 100,72 Md€ 2026. Les émissions couvrent ce besoin en simulation. Un échec du placement impose l’arrêt des engagements discrétionnaires, puis une loi financière rectificative.

### 15.2. Libérer l'offre et assurer les transitions

[Estimation ordre de grandeur] L’encours de l’avance représente un quart des droits carbone calculés. Seule la variation des encours en euros courants affecte la dette. Les versements suivent la recette. En 2032, même avec des volumes stables, la hausse du niveau des prix nécessite encore 0,01113 Md€ courants. Le coût de portage de 0,01515 à régime de référence est retiré du fonctionnement avant calcul des intérêts nationaux. Le crédit robotisation est un coût de 1,70 jusqu’en 2031 et zéro ensuite. La compensation CNAV est un transfert entre administrations.

[Estimation ordre de grandeur] Financement net de dette en 2032 de 210,00 Md€ courants, soit un déficit de 209,99 et un ajustement stock-flux de 0,01. La dette atteint 131,67 % du PIB au centre et 134,01 % sous +100 points de base. L’écart à l’ancienne cible de déficit, recalculé avec l’activité et les taux retenus, représente encore 122,32 Md€ 2026. Les émissions couvrent ce besoin en simulation. Un échec du placement impose l’arrêt des engagements discrétionnaires, puis une loi financière rectificative.

### 15.3. Le travail et les services à l'échelle du bassin de vie

[Estimation ordre de grandeur] Aucune opération nouvelle sur actifs financiers n’est chiffrée hors solde. Les travaux publics restent des dépenses à mesure des livraisons. Rapprocher parcelle, marché, facture, bénéficiaire et exercice des friches industrielles de 0,760 et du logement de 0,200. Aucune facture commune établie. Vingt doubles de 1 M€ réduiraient l’investissement de 0,020 une seule fois, avant de recalculer la demande.

[Estimation ordre de grandeur] Financement net de dette en 2032 de 209,37 Md€ courants, soit un déficit de 209,37 et un ajustement stock-flux de 0,00. La dette atteint 131,26 % du PIB au centre et 133,59 % sous +100 points de base. L’écart à l’ancienne cible de déficit, recalculé avec l’activité et les taux retenus, représente encore 102,51 Md€ 2026. Les émissions couvrent ce besoin en simulation. Un échec du placement impose l’arrêt des engagements discrétionnaires, puis une loi financière rectificative.

### 15.4. Habiter les territoires et préserver les ressources

[Estimation ordre de grandeur] Le différé de 25 % des droits recouvrables se rembourse par cinquièmes. Le produit correspondant étant écarté, la créance additionnelle est nulle. Les 0,02625 de variation de la cinquième année restent un test sur l’ancienne assiette et sont absents de la dette simulée. La valeur faciale des garanties industrielles ne finance aucune dépense.

[Estimation ordre de grandeur] Financement net de dette en 2032 de 211,61 Md€ courants, soit un déficit de 211,61 et un ajustement stock-flux de 0,00. La dette atteint 131,38 % du PIB au centre et 133,71 % sous +100 points de base. L’écart à l’ancienne cible de déficit, recalculé avec l’activité et les taux retenus, représente encore 110,97 Md€ 2026. Les émissions couvrent ce besoin en simulation. Un échec du placement impose l’arrêt des engagements discrétionnaires, puis une loi financière rectificative.

## 16. Ce que le rapprochement établit

**Comptes vérifiés.** Le total de chaque programme correspond à dix-huit soldes de dossiers après reclassements. Les bornes de chaque solde sont croisées. Le passage de l’annuité au besoin de financement sépare explicitement actifs, trésorerie et pertes certaines.

**Incertitudes.** Le redressement H a été retiré du financement. L’écart qui subsiste avec cette ancienne cible est publié. Le rendement simultané des prélèvements, le classement des actifs, les volumes réellement livrables et les plafonds futurs de dépenses demandent des vérifications distinctes. Les obligations futures sont à constater par contrat et par cohorte.

**Choix soumis au vote.** Les cibles de déficit, le partage de l’effort, les services à protéger et le périmètre des opérations différées relèvent de la décision politique. Les priorités de chaque programme ne dispensent pas de financer les engagements déjà pris.

### Sources du modèle

Les renvois dans les tableaux reprennent les identifiants en début de ligne. Pour chaque base, consulter aussi le [registre des hypothèses et des conditions](registre-financement.md).

- [S01 — Assemblée nationale, projet de loi de finances pour 2027, texte adopté en nouvelle lecture n° 410 du 16 décembre, article liminaire, pages 3 et 4, 2026](https://www.assemblee-nationale.fr/dyn/17/textes/l17t0410_texte-adopte-provisoire.pdf#page=3)
- [S02 — Haut Conseil des finances publiques, avis 2026-7 du 17 décembre sur les prévisions révisées, tableaux 6 et 7, annexes 1 et 2, 2026](https://www.hcfp.fr/sites/default/files/2026-12/Avis%20HCFP%202026-7%20-%20R%C3%A9v.%20PLF-PLFSS%202027_0.pdf#page=1)
- [S03 — Agence France Trésor, indice TEC 10 et historique quotidien de décembre, 2026](https://www.aft.gouv.fr/fr/tec-10-du-jour)
- [S04 — Deutsche Bundesbank, courbe quotidienne zéro coupon des emprunts fédéraux, observation du 21 décembre et contrôle au 22, page 1, 2026](https://www.bundesbank.de/resource/blob/650724/5eb3fb4ed6837c1461e9fb041d97a02b/472B63F073F071307366337C94F8C870/zsbwp-data.pdf#page=1)
- [S05 — Agence France Trésor, programme indicatif de financement 2027, rappel des émissions 2026, 2026](https://www.aft.gouv.fr/fr/programme-indicatif-financement-letat)
- [S06 — Agence France Trésor, budget de l’État, présentation initiale du financement 2027, 2026](https://www.aft.gouv.fr/fr/budget-etat?trk=article-ssr-frontend-pulse_little-text-block)
- [S07 — Conseil de l’Union européenne, recommandation du 21 janvier approuvant le plan français, annexe I, 2025](https://eur-lex.europa.eu/legal-content/FR/TXT/PDF/?uri=OJ%3AC_202500659#page=16)
- [S08 — Commission européenne, communication COM(2025) 951, suivi de la procédure de déficit excessif française, 2025](https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX%3A52025DC0951)
- [S09 — Eurostat, National accounts — an overview, critères de déficit et de dette, consultation 2026, 2026](https://ec.europa.eu/eurostat/statistics-explained/index.php?title=National_accounts_-_an_overview)
- [S10 — Eurostat, procédure concernant les déficits excessifs, définitions du B.9 et de la dette consolidée, notification d’octobre, 2026](https://ec.europa.eu/eurostat/web/government-finance-statistics/excessive-deficit-procedure)
- [S11 — Eurostat, Manual on Government Deficit and Debt, édition 2022, chapitre 3.2 sur les injections de capital, 2022](https://ec.europa.eu/eurostat/documents/3859598/16029761/KS-GQ-23-002-EN-N.pdf#page=167)
- [S12 — Eurostat, SEC 2010, chapitre 20, comptes des administrations publiques, notamment paragraphes 20.255 à 20.257, consultation 2026, 2026](https://ec.europa.eu/eurostat/esa2010/chapter/view/20/)
- [S13 — Direction générale du Trésor et Insee, modèle Mésange réestimé, document de travail 2017/04, variante investissement public, 2017](https://www.tresor.economie.gouv.fr/Articles/6a2dad15-9ce3-4cdd-986d-857cb6dfb75c/files/1905c60b-391d-4389-a1b5-ee103895cb73#page=104)
- [S14 — Direction générale du Trésor et Insee, modèle Mésange réestimé, document de travail 2017/04, variante composite de dépense publique, 2017](https://www.tresor.economie.gouv.fr/Articles/6a2dad15-9ce3-4cdd-986d-857cb6dfb75c/files/1905c60b-391d-4389-a1b5-ee103895cb73#page=107)
- [S15 — Direction générale du Trésor, présentation du module Mésange Vert, investissement générique et émissions induites, 2024](https://www.tresor.economie.gouv.fr/Articles/7b1004b8-1182-4ec9-b01d-3c386e6be026/files/a1ce02b3-f58e-470b-8506-e55ae6616647#page=27)
- [S16 — Insee, Insee Première n° 1756, contenu en valeur ajoutée française et importée de la consommation des ménages, figure 1, 2019](https://www.insee.fr/fr/statistiques/4166056?sommaire=4167500)
- [S17 — Insee, Note de conjoncture de juin, décomposition du contenu direct et indirect en importations, annexe méthodologique, 2018](https://www.insee.fr/fr/statistiques/fichier/3567845/062018_ndc.pdf#page=56)
- [S18 — Banque de France, Stat Info, balance des paiements française d’octobre, publication de décembre, 2026](https://www.banque-france.fr/system/files/webstats/Balance_des_paiements_202610_20261207/FR_Stat_Info_Balance_des_paiements_de_la_France_202610.pdf#page=1)
- [S19 — Banque de France, balance des paiements de la France, octobre, 2026](https://www.banque-france.fr/index.php/fr/statistiques/balance-des-paiements/balance-des-paiements-de-la-france-2026-10)
- [S20 — Légifrance, loi n° 2024-1039 du 19 novembre, article 7 sur les meublés de tourisme, 2024](https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000050613957/)
- [S21 — Légifrance, CGI, article 1406 bis créé par l’article 108 de la loi de finances pour 2026, taxe sur la vacance des locaux d’habitation, 2026](https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000053536221/2026-03-08)
- [S22 — Légifrance, décret n° 2024-304 du 2 avril, notice sur la prorogation du prêt à taux zéro, 2024](https://www.legifrance.gouv.fr/eli/decret/2024/4/2/TREL2403702D/jo/texte)
- [S23 — Légifrance, décret n° 2025-299 du 29 mars, extension du prêt à taux zéro et échéance des conditions élargies, 2025](https://www.legifrance.gouv.fr/eli/decret/2025/3/29/ATDL2504489D/jo/texte)
- [S24 — Légifrance, code de la construction et de l’habitation, article L441-3, bénéficiaire du supplément de loyer de solidarité, version applicable depuis juillet 2024, 2024](https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000048853505)
- [S25 — Assemblée nationale, projet de loi de finances pour 2027, texte adopté en lecture définitive n° 413 du 18 décembre, article liminaire, p. 3–4, 2026](https://www.assemblee-nationale.fr/dyn/17/textes/l17t0413_texte-adopte-provisoire.pdf#page=3)
- [S26 — DGFiP Statistiques n° 53, impôt sur les revenus 2025, novembre, p. 1 et tableau 1 p. 3, 2026](https://www.impots.gouv.fr/sites/default/files/media/9_statistiques/0_etudes_et_stats/0_publications/dgfip_statistiques/2026/num53_11/dgfip_stat_53_ir_2025.pdf#page=3)
- [S27 — DGFiP, déclarations nationales 2042, millésime des revenus 2024, cases 2DC et 2TR, extraction du 23 décembre 2026, 2026](https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/ir-declarations-2042-nat/records?where=nom%20in%20%28%272DC%27%2C%272TR%27%2C%272TS%27%2C%272FU%27%29%20AND%20annee%20%3E%3D%20%272024%27&limit=20)
- [S28 — Haut-commissariat à la stratégie et au plan, Les aides aux entreprises en France, note d’analyse 157, subventions 2023, p. 1 et 10, 2025](https://www.strategie-plan.gouv.fr/files/files/Publications/2025/2025-07-17%20-%20NA%20157%20-%20Aides%20aux%20entreprises/HCSP-2025-NA157-Aides-entreprises-18juillet12h.pdf#page=10)
- [S29 — DGCL, Chiffres clés des collectivités locales, p. 8, comptes de gestion DGFiP, budgets principaux 2025, 2026](https://www.collectivites-locales.gouv.fr/files/files/Etudes-et-statistiques/DESL/2026/Chiffres-cle%CC%81s%20des%20CL%202026.pdf#page=8)
- [S30 — Commission européenne, révision du règlement général d’exemption par catégorie et calendrier du règlement (UE) 2026/2814, 2026](https://competition-policy.ec.europa.eu/state-aid/gber-review_en)
- [S31 — Service des données et études statistiques, prix du gaz et de l’électricité au premier semestre 2026, prix des entreprises hors TVA par tranche, 2026](https://www.statistiques.developpement-durable.gouv.fr/prix-du-gaz-et-de-lelectricite-au-premier-semestre-2026)
- [S32 — Insee, comptes nationaux base 2020, fiche méthodologique n° 8, enregistrement des crédits d’impôt, p. 1–3, 2024](https://www.insee.fr/fr/metadonnees/source/fichier/fichemethodo8_B2020_credit_impots.pdf#page=2)
- [S33 — DGFiP, BOI-BIC-RICI-10-180-40 du 3 juillet, utilisation du crédit d’impôt au titre des investissements dans l’industrie verte, 2024](https://bofip.impots.gouv.fr/export/pdf/356943#page=4)
- [S34 — DREES, Les retraités et les retraites, fiche 05, tableau 3 et graphique 4a, échantillon interrégimes fin 2020, pages imprimées 59 et 63, 2026](https://www.drees.solidarites-sante.gouv.fr/sites/default/files/2026-10/Les%20retrait%C3%A9s%20et%20les%20retraites%20-%20%C3%89dition%202026.pdf#page=60)
- [S35 — France Travail, Statistiques et indicateurs n° 26.017, durée des formations selon le financement et l’obligation d’emploi, tableau 2, 2026](https://www.francetravail.org/files/live/sites/peorg/files/documents/Statistiques-et-analyses/S%26I/si_26.017_de_beneficiaires_reconnaissance_handicap_en_2025.pdf#page=7)
- [S36 — Unédic, allocation de retour à l’emploi pendant une formation, durée des droits et complément de fin de formation, actualisation du 5 octobre, 2026](https://factuel.unedic.org/la-reglementation/fiches-thematiques/allocation-daide-au-retour-lemploi-formation-are-f)
- [S37 — Ministère de l’Économie, données essentielles de la commande publique, ensemble de maintenance HM430, lots de travaux 2621364, 2617799, 2617789 et 2617784, 2024–2025](https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/decp-2022-marches-valides/records?select=id%2Cacheteur_id%2Cdatenotification%2Cobjet%2Cmontant%2Cdureemois%2Ctechniques&where=acheteur_id%3D%2213000457500010%22+and+id+in+%28%222621364%22%2C%222617799%22%2C%222617789%22%2C%222617784%22%29)
- [S38 — Ministère de l’Économie, données essentielles de la commande publique, formation à la maintenance industrielle, lot 4, Auvergne-Rhône-Alpes, 2026](https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/decp-2022-marches-valides/records?select=id%2Cacheteur_id%2Cdatenotification%2Cobjet%2Cmontant%2Cdureemois%2Ctechniques&where=acheteur_id%3D%2282422814200017%22+and+id%3D%2226-1152835-4%22)
- [S39 — Ministère de l’Économie, données essentielles de la commande publique, contrôle de conformité en laboratoire, équipements de recharge, marché 2853807, 2025](https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/decp-2022-marches-valides/records?select=id%2Cacheteur_id%2Cdatenotification%2Cobjet%2Cmontant%2Cdureemois%2Ctechniques&where=acheteur_id%3D%2213000207400016%22+and+id%3D%222853807%22)
- [S40 — Ministère de l’Économie, données essentielles de la commande publique, migration de données de la branche recouvrement, marché 2856587, 2025](https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/decp-2022-marches-valides/records?select=id%2Cacheteur_id%2Cdatenotification%2Cobjet%2Cmontant%2Cdureemois%2Ctechniques&where=acheteur_id%3D%2218003501600054%22+and+id%3D%222856587%22)
- [S41 — Ministère de l’Économie, données essentielles de la commande publique, banc d’essais mécaniques, installation, pilotage et formation, marché 2959658, 2025](https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/decp-2022-marches-valides/records?select=id%2Cacheteur_id%2Cdatenotification%2Cobjet%2Cmontant%2Cdureemois%2Ctechniques&where=acheteur_id%3D%2213001342800011%22+and+id%3D%222959658%22)
- [S42 — Ministère de l’Économie, données essentielles de la commande publique, métrologie et cartographie des enceintes thermiques, marché 2024S03627, 2024](https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/decp-2022-marches-valides/records?select=id%2Cacheteur_id%2Cdatenotification%2Cobjet%2Cmontant%2Cdureemois%2Ctechniques&where=acheteur_id%3D%2213000501000033%22+and+id%3D%222024S03627%22)
- [N01 — Agence France Trésor, Bulletin mensuel 438, novembre, p. 3, 5 et 6. Fin octobre, 2 921 Md€ négociables dont 216 de court terme, durée de vie moyenne de 8 ans et 139 jours. Échéances 2028 à 2032 reprises au milliard près dans le texte et à l’euro dans le calcul., 2026](https://www.aft.gouv.fr/files/medias-aft/7_Publications/7.2_BM/438_Bulletin_mensuel_novembre_2026.pdf)
- [N02 — Direction de la Sécurité sociale, Rapport d’évaluation du financement, indicateur 1.4.1. Valeur du point de CSG en 2025 de 17,9 Md€, dont 67,1 % au titre de l’activité. Les exonérations sont rajoutées pour construire l’indicateur., 2026](https://evaluation.securite-sociale.fr/home/financement/1-4-1-valeur-du-point-de-csg-et.html)
- [N03 — Cour des comptes, Les retraites, 24 novembre, tableau 7 p. 31. Sous-indexer les pensions de base d’un point une année représente environ 3 Md€ 2026 à un et trois ans, 2,5 à six ans. Le tableau est une sensibilité du système de retraite., 2026](https://www.ccomptes.fr/sites/default/files/2026-11/20261124-note-thematique-Retraites.pdf)
- [N04 — Conseil des prélèvements obligatoires, La place de la TVA dans les finances publiques, rapport particulier 2, tableau 14 p. 25. Pour trois points au taux normal, simulation sur ménages avec transmission de 80 %. Surcoût fiscal direct de 11,7 Md€, gain des APU de 9,9 après interactions. Dépenses induites de 0,8 + 2,5 + 1,1 et rentrées de 1,9 + 0,7., 2023](https://www.ccomptes.fr/system/files/2023-02/20230209-TVA-rapport-particulier-2.pdf)
- [N07 — Direction générale du Trésor, Trésor-Éco 371, Analyse de la composition des recettes de TVA, tableaux 1 et 2 p. 4–5. Comptes 2022 actualisés à 2025. Un point au taux normal de 20 % apporte 8,9 Md€ bruts et 7,5 nets de la TVA supportée par les administrations, avant réaction des agents., 2025](https://www.tresor.economie.gouv.fr/Articles/c462ac7f-76db-4c33-9bb3-dcc6886ed898/files/f4d0d1ac-fc61-4cf3-ab3f-094385b218bd)
- [N08 — Insee, Cabannes, Houdré et Landais, Réaction du revenu imposable à la taxation, Économie et Statistique 467–468. Données françaises 1997–2004. Élasticité au taux marginal de rétention de 0,02 en moyenne, 0,31 pour le dernier décile. Pas d’identification propre à la CSG., 2014](https://www.insee.fr/fr/statistiques/2122577?sommaire=1377956)
- [N11 — Conseil de l’Union européenne, Recommandation du 21 janvier sur les déficits excessifs. Pour la France, correction attendue en 2029. Les plafonds annuels sont distincts du seuil de déficit., 2025](https://www.consilium.europa.eu/fr/press/press-releases/2025/01/21/stability-and-growth-pact-council-adopts-recommendations-to-countries-under-excessive-deficit-procedure/)
- [N12 — Commission européenne, Avis C(2026) 9506 sur le projet de budget français, § 21. Avant la lecture définitive, déficit prévu de 5,4 % et dette de 122,1 % du PIB en 2027. L’évaluation portait sur le projet et demeure entourée d’incertitudes., 2026](https://economy-finance.ec.europa.eu/document/download/d9859437-3474-40c0-a9a9-3c4924ee7601_en?filename=C_2026_9506_1_EN_France_v2.pdf)
- [N13 — Commission européenne, SWD(2026) 1050, statistiques budgétaires d’automne, France, tableau 10.5 p. 42. 2027, base primaire nationale avant recettes discrétionnaires de 1 698,9 Md€, variation des mesures de recettes de 13,3, progression nette de 1,1 % et compte cumulé projeté de −9,0 Md€., 2026](https://economy-finance.ec.europa.eu/document/download/4ede7294-2ec4-480b-86d6-66929aa55626_en?filename=SWD_2026_1050_1_EN_Fiscal-tables_v1.pdf)
- [N15 — Commission européenne, Prévisions économiques d’automne pour la France. Croissance en volume de 0,4 / 0,6 / 1,4 % pour 2026–2028. 2028 est une projection à politique inchangée., 2026](https://economy-finance.ec.europa.eu/economic-surveillance-eu-member-states/country-pages-including-country-reports/france/economic-forecast-france_en)
- [N16 — Union européenne, Règlement 2024/1263, art. 2, 14 et 15. La période ordinaire d’ajustement de quatre ans peut être prolongée de trois ans sous conditions. Un nouveau gouvernement peut présenter un plan révisé. Un nouveau plafond ne résulte pas de sa seule présentation., 2024](https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX%3A32024R1263)
- [N17 — Légifrance, Code de la sécurité sociale, chapitre 6, article L. 136-8, version au 1er octobre. Taux de référence de 9,2 % pour la contribution d’activité visée au L. 136-1. Le supplément proposé exigerait un texte spécifique., 2026](https://www.legifrance.gouv.fr/codes/section_lc/LEGITEXT000006073189/LEGISCTA000006156362/2026-10-01/)
- [N18 — Légifrance, Code de la sécurité sociale, article L. 161-23-1. Revalorisation au 1er janvier des pensions des régimes visés par renvoi à L. 161-25. Dérogation à voter, régime par régime., 2026](https://www.legifrance.gouv.fr/codes/section_lc/LEGITEXT000006073189/LEGISCTA000006194417/2026-06-27)
- [N20 — Assemblée nationale, PLFSS 2027, texte adopté n° 412 du 18 décembre, p. 127. Hypothèses de progression moyenne des pensions de 1,8 % en 2027, 2,5 % en 2028 puis 1,8 % en 2029 et 2030. Ni exécution ni promesse de rendement., 2026](https://www.assemblee-nationale.fr/dyn/17/textes/l17t0412_texte-adopte-provisoire.pdf)
- [N21 — Commission des comptes de la Sécurité sociale, Comptes de juin, p. 25. Revalorisation de 0,3 % en 2019, puis différenciation en 2020 selon le montant perçu. Le précédent confirme l’instrument, sans prouver sa reconduction sur cinq ans., 2020](https://www.securite-sociale.fr/files/live/sites/SSFR/files/medias/CCSS/2020/RAPPORT%20CCSS%20JUIN%202020.pdf)
- [N22 — Insee, André et Biotteau, Effets de moyen terme d’une hausse de TVA, annexes méthodologiques, p. 3–4. Transmission centrale de 0,8 des hausses aux prix. Les transferts et les pensions de base suivent les mécanismes d’indexation modélisés., 2021](https://www.insee.fr/fr/statistiques/fichier/5347200/ES-522-523_Andre-Biotteau_Annexes_en_ligne.pdf)
- [N24 — Direction de la Sécurité sociale, Rapport d’évaluation des retraites, indicateur 1.3. Les régimes de base servent 297,8 Md€ en 2025. Point de comparaison pour la simulation de la Cour, hors retraites complémentaires., 2026](https://evaluation.securite-sociale.fr/home/retraite/1-2-depenses-de-retraite-par-reg.html)
- [N25 — DGFiP, Détermination du taux d’imposition au barème progressif. Exemple de tranches d’IR à 11 et 30 %. Il ne donne pas les taux marginaux moyens des retraités ou des actifs., 2025](https://www.impots.gouv.fr/particulier/questions/comment-calculer-mon-taux-dimposition-dapres-le-bareme-progressif-de-limpot)
- [N26 — Assurance retraite, Prélèvements sociaux sur les pensions, consultation de décembre. CSG de 3,8 à 8,3 % hors exonération, Casa de 0,3 % aux deux taux de CSG les plus élevés. Vérifier les changements de seuil et le décalage sur le revenu fiscal de référence., 2026](https://www.lassuranceretraite.fr/portail-info/portail-info/home/retraite/paiements-retraite/prelevements-sociaux-retraite.html)
- [A01 — DGFiP, Accise sur les gaz naturels, déclarations 2040-TIC. Onglets 2024 et 2025, cellule C12. Les volumes à tarif normal passent de 225,8 à 212,3 TWh. En 2025, D12 indique 3 457,4 M€ dus, G12 et K12 isolent 59,4 TWh à tarif réduit et 76,5 exonérés., 2026](https://www.impots.gouv.fr/sites/default/files/media/9_statistiques/0_etudes_et_stats/1_statistiques/2_impots_professionnels/tic_tgap/ticgn.xlsx)
- [A02 — DGFiP, Accise sur l’électricité, déclarations 2040-TIC. Onglet 2025, C12, J12 et N12. Les déclarations au 30 juin 2026 portent sur 345 TWh aux tarifs normaux, 53,1 à taux réduit et 36,2 exonérés., 2026](https://www.impots.gouv.fr/sites/default/files/media/9_statistiques/0_etudes_et_stats/1_statistiques/2_impots_professionnels/tic_tgap/ticfe.xlsx)
- [A03 — Direction générale du Trésor, Les enjeux économiques de la transition vers la neutralité carbone, rapport intermédiaire. Page 119, études citées en notes 111 et 112. La demande française d’énergie du logement présente une élasticité de −0,20 à −0,35 à court terme. La méta-analyse internationale donne −0,60 à long terme pour les ménages., 2023](https://www.vie-publique.fr/files/rapport/pdf/292561.pdf)
- [A04 — SDES, Prix du gaz naturel en France et dans l’Union européenne en 2025. Synthèse. En 2025, le gaz coûte 141,4 €/MWh PCS TTC aux ménages et 65,7 €/MWh PCS hors TVA aux entreprises., 2026](https://www.statistiques.developpement-durable.gouv.fr/prix-du-gaz-naturel-en-france-et-dans-lunion-europeenne-en-2025)
- [A05 — SDES et Citepa, Chiffres clés du climat, panorama français des gaz à effet de serre. Tableau par secteur et gaz. En 2025, les bâtiments résidentiels et tertiaires émettent 45,4 Mt de CO₂, tous gaz confondus 54,9 Mt éq. CO₂. Les transports représentent 123 Mt éq. CO₂., 2026](https://www.statistiques.developpement-durable.gouv.fr/edition-numerique/chiffres-cles-du-climat/fr/10-panorama-francais-des-gaz-a)
- [A06 — SDES et Citepa, Chiffres clés du climat, émissions de GES des transports. Répartition par mode. La route représente 94 % des émissions des transports intérieurs en 2025, avec un recul de 2,1 % sur un an., 2026](https://www.statistiques.developpement-durable.gouv.fr/edition-numerique/chiffres-cles-du-climat/fr/12-emissions-de-ges-des-transports)
- [A07 — Conseil des prélèvements obligatoires, Quel avenir pour la fiscalité de l’énergie ?. Développement précédant les notes 42 à 44. Élasticité française de la consommation de carburant au prix TTC de −0,2 à −0,4. Le CPO teste −0,3 sur un gazole à 1,62 €/L en 2025., 2026](https://www.ccomptes.fr/sites/default/files/2026-06/20260603-Quel-avenir-pour-la-fiscalite-de-l-energie.pdf)
- [A08 — DGFiP, Remboursements d’accise des taxis et transporteurs. Tableau du transport de marchandises, ligne du 1er janvier 2026. Le remboursement sur le gazole est de 15,56 €/hl dans le cas général et de 14,21 €/hl en Corse., 2026](https://www.impots.gouv.fr/accise-sur-les-produits-petroliers-ex-ticpe-remboursements-des-taxis-et-transporteurs)
- [A09 — Sénat, commission des finances, PLF 2027, conditions générales de l’équilibre financier, tome II. Tarif réduit des véhicules routiers de transport de marchandises, commentaire de l’article L. 312-53 du CIBS et note 863. Coût prévisionnel de 1 306 M€ en 2027, pour 33 271 entreprises., 2026](https://www.senat.fr/rap/l26-156-21/l26-156-21_mono.html)
- [A10 — SDES, L’eau en France, ressource et utilisation. Section « Eau prélevée et eau consommée ». De 2010 à 2020, moyenne annuelle nette de 4,1 milliards de m³ en métropole, dont 58 % en agriculture, 12 % pour le refroidissement et 4 % dans l’industrie., 2023](https://www.statistiques.developpement-durable.gouv.fr/leau-en-france-ressource-et-utilisation-synthese-des-connaissances-en-2023)
- [A11 — Ministère de la Transition écologique, Marchés du carbone, SEQE-UE 2. Présentation du périmètre. Démarrage en 2028 pour le CO₂ fossile de la route, du bâtiment, de la construction et de la petite industrie., 2026](https://www.ecologie.gouv.fr/politiques-publiques/marches-du-carbone-seqe-ue-2)
- [A12 — Conseil des prélèvements obligatoires, Tracer un cadre fiscal et social pluriannuel pour l’industrie française. Pages 89, 108 et 143 du PDF. Exonération salariale des heures supplémentaires estimée à 2,48 Md€ en 2025. CIR des filiales à 95 % ou plus, simulation de 470 M€ en 2019 actualisée à 569 M€ en 2025., 2025](https://www.ccomptes.fr/sites/default/files/2025-09/20250922-Tracer-cadre-fiscal-et-social-pluriannuel-pour-industrie-francaise.pdf)
- [A13 — EDF, Extension des contrats d’allocation de production nucléaire. Communiqué sur les livraisons à partir de 2027. Offre de 1 800 MW, correspondant à 10,6 TWh par an si le parc produit 360 TWh. Les contrats comportent une avance initiale., 2025](https://www.edf.fr/groupe-edf/espaces-dedies/journalistes/tous-les-communiques-de-presse/edf-elargit-le-perimetre-des-acteurs-eligibles-aux-contrats-d-allocation-de-production-nucleaire-capn)
- [A14 — Direction du Budget, PLF 2027, bilan des relations financières entre l’État et la protection sociale. Page 47 du PDF, ligne C3S affectée à la CNAV. Exécution de 5 337 M€ en 2025, puis prévisions nominales de 5 364 et 5 466 M€ pour 2026 et 2027., 2026](https://www.budget.gouv.fr/documentation/file-download/34477)
- [A15 — Banque de France, Plan d’épargne en actions en 2025. Tableau de composition au 31 décembre 2025. Versements annuels de 9 959 M€ sur les PEA et de 422 M€ sur les PEA-PME, dont le nombre atteint 298 916 en fin d’année., 2026](https://www.banque-france.fr/fr/statistiques/epargne/plan-depargne-en-actions-2025)
- [A16 — MESRE, DGRI, Le crédit d’impôt recherche en 2023, données provisoires. Pages 2 et 3. Recherche seule, 25 153 M€ de dépenses et 7 318 M€ de créances. Au-delà de 100 M€, 21 déclarants individuels. Après intégration fiscale, 33 bénéficiaires atteignent le seuil et représentent 27 % des dépenses., 2025](https://www.enseignementsup-recherche.gouv.fr/sites/default/files/2025-12/le-cr-dit-d-imp-t-recherche-en-2023---provisoire-38761.pdf)
- [A17 — Sénat, auteurs de l’amendement I-2014, PLF 2027, suppression de la tranche à 5 % du CIR. Exposé des motifs. Les auteurs avancent un coût annuel de 400 M€ au-dessus de 100 M€ pour une vingtaine de groupes. Ce chiffrage parlementaire est contesté dans le calcul., 2026](https://www.senat.fr/enseance/2026-2027/155/Amdt_I-2014.html)
- [A18 — DARES, L’apprentissage en 2024. Graphiques 1 et 3. Sur 889 400 contrats entrés en 2024, 21 % préparent une certification de niveau bac + 5 ou plus, niveaux 7 et 8 réunis., 2026](https://dares.travail-emploi.gouv.fr/sites/default/files/d724dea796477dfd0273350e9c9c0d64/DR_Apprentissage_2024.pdf)
- [A19 — France compétences, Rapport sur l’usage des fonds de la formation professionnelle, édition 2025. Figure 5 sur les coûts par niveau de formation. Le coût de revient d’un apprenti de niveau 7 en 2024 atteint 9 439 €, toutes spécialités confondues., 2026](https://www.francecompetences.fr/app/uploads/2026/02/RUF25_VF.pdf)
- [A20 — ANCT et Direction générale des entreprises, Territoires d’industrie, bilan à un an de la deuxième phase. Témoignage de la Banque des Territoires. Plus de 6 000 ha identifiés par France Foncier +. Les sites clés en main visent 3 000 nouveaux hectares., 2024](https://www.entreprises.gouv.fr/files/files/presse/2025/territoires-industrie-bilan-1-an-temps-2.pdf)
- [A21 — Bpifrance, Bilan d’activité 2025. Synthèse de l’activité de garantie. Environ 10 Md€ de prêts ou investissements garantis en 2025 pour plus de 71 000 entreprises, soit une progression de 9,5 %., 2026](https://presse.bpifrance.fr/bilan-dactivite-2025-activite-record-72-milliards-deuros-injectes-dans-leconomie-creation-de-valeur-13-milliard-deuros/?lang=fra)
- [A22 — DGFiP, DGFiP Statistiques n° 53, impôt sur le revenu de 2025. Page 1 et tableaux 3 et 4. Impôt net provisoire de 92,6 Md€, dont 1,4 de CEHR et 0,6 de CDHR. L’impôt hors barème baisse de 1,8 Md€ et les non-imposés bénéficient de 4,2 Md€ de crédits., 2026](https://www.impots.gouv.fr/sites/default/files/media/9_statistiques/0_etudes_et_stats/0_publications/dgfip_statistiques/2026/num53_11/dgfip_stat_53_ir_2025.pdf)
- [A23 — Direction du Budget et DGFiP, Rapport annuel de performances 2024, programme 156. Page 13 du PDF, indicateurs de recouvrement. En 2024, 99,39 % pour le prélèvement à la source, 98,55 % pour les impôts des particuliers hors PAS et 99,28 % pour les professionnels hors contrôle., 2025](https://www.budget.gouv.fr/documentation/file-download/29411)
- [A24 — SDES, Bilan annuel des transports en 2025. Section 7.1, parcours moyens et circulation routière. Les poids lourds français parcourent 25,2 milliards de km en métropole et les étrangers 10,8. Moyennes annuelles des voitures et utilitaires légers français de 11 623 et 12 878 km., 2026](https://www.statistiques.developpement-durable.gouv.fr/media/9883/download?inline=)
- [A25 — Ville de Paris, Comment se sont déplacés les Parisiens en 2025 ?. Rubrique « Boulevard périphérique ». La circulation diminue de 4,3 % en 2025 sur un an et de 20 % depuis 2002. Le comptage sur axe ne mesure pas les entrées payantes., 2026](https://www.paris.fr/pages/comment-se-sont-deplaces-les-parisiens-en-2025-35425)
- [A26 — DGFiP, DGFiP Statistiques n° 45, impôt sur la fortune immobilière en 2025. Page 1 et tableau 1. Les 193 600 foyers imposables en 2025 acquittent 2,3 Md€ sur un patrimoine net déclaré de 493 Md€, après règles propres à l’IFI., 2026](https://www.impots.gouv.fr/sites/default/files/media/9_statistiques/0_etudes_et_stats/0_publications/dgfip_statistiques/2026/num45_04/dgfip_stat_45_ifi_2025.pdf)
- [A27 — SDES, Enquête sur le prix des terrains à bâtir en 2025. Page 1, terrains achetés pour une maison individuelle. Le prix moyen atteint 93 400 €, soit 106 €/m², en recul de 2,7 % par terrain sur un an., 2026](https://www.statistiques.developpement-durable.gouv.fr/media/9952/download?inline=)
- [A28 — Ministère chargé du logement, Bail réel solidaire, foncier et bâti. Bilan au 1er janvier 2026. Les 219 agréments d’organismes fonciers solidaires concernent 189 structures. La redevance dépend des conditions d’acquisition et du montage économique., 2026](https://amenagement-durable.ecologie.gouv.fr/bail-reel-solidaire)
- [A29 — Sénat, commission des finances, PLF 2027, logement et ville, programme 109. Section C. Les aides personnelles couvriraient 5,6 millions de ménages en 2027. Le nouveau gel envisagé économiserait 101 M€ cette année-là puis 404 M€ en 2028. En 2024, 83,5 % des ménages locataires concernés ont un revenu imposable sous le SMIC., 2026](https://www.senat.fr/rap/l26-156-35-1/l26-156-35-112.html)
- [A30 — Anah, Les chiffres clés de 2025 au service des ménages. Tableaux de la section « Rénovation énergétique ». En 2025, 307 731 logements rénovés, 3,81 Md€ d’aides et 120 306 rénovations d’ampleur. Aides moyennes de 3 203 € par geste, 40 429 € en parcours accompagné et 12 001 € en copropriété., 2026](https://www.anah.gouv.fr/action/chiffres-cles-2025-menages)
- [A31 — Direction du Budget, PLF 2027, efficacité des dépenses fiscales en faveur du logement. Page 11, mesure 730502, ex-730213, et notes 2 et 3. Le taux de 10 % sur les travaux légers coûte à l’État 2 250 M€ en 2025 après transferts et 2 300 M€ prévus en 2026. Les travaux énergétiques à 5,5 % en sont exclus., 2026](https://www.budget.gouv.fr/documentation/file-download/34447)
- [A32 — Direction de l’information légale et administrative, Investissement locatif Relance logement, dispositif Jeanbrun. Rubriques « Conditions » et « Amortissement ». Investissement jusqu’au 31 décembre 2028 et engagement sur neuf ans. Pour le neuf intermédiaire, amortissement de 3,5 % hors les 20 % de terrain forfaitaires., 2026](https://www.service-public.gouv.fr/particuliers/vosdroits/F39735)
- [A33 — DGFiP, Fiscalité des plus-values immobilières en cas de vente. Fiche actualisée le 7 juillet 2026. Le taux d’impôt sur le revenu est de 19 % sur les plus-values imposables. Une résidence secondaire peut être exonérée sous conditions., 2026](https://www.impots.gouv.fr/particulier/questions/je-vends-mon-bien-immobilier-vais-je-payer-de-la-plus-value-immobiliere)
- [A34 — DGFiP, Délibérations communales de majoration de taxe d’habitation sur les résidences secondaires. Tableau de répartition des taux. Sur 3 690 communes éligibles, 1 628 appliquent la majoration en 2025, au taux moyen de 41,4 %., 2025](https://www.impots.gouv.fr/sites/default/files/media/9_statistiques/data_colloc/analyse_fdl/2025/dgfip_deliberations_2025_thrs_com.pdf)
- [A35 — DGFiP, DGFiP Statistiques n° 52, taxe d’habitation sur les résidences secondaires en 2025. Résultats au titre de 2025. Les montants avant dégrèvement reculent de 9,7 % et les dégrèvements passent de 0,7 à 0,3 Md€ grâce notamment à la fiabilisation des rôles., 2026](https://www.impots.gouv.fr/dgfip-statistiques-la-taxe-dhabitation-sur-les-residences-secondaires-en-2025-baisse-de-97-avant)
- [A36 — Observatoire des finances et de la gestion publique locales, Pré-rapport sur les finances des collectivités locales. Page 47 du PDF, recettes des départements. Les droits de mutation à titre onéreux atteignent 11,9 Md€ en 2025 sur l’ensemble des opérations., 2026](https://www.collectivites-locales.gouv.fr/files/files/Etudes-et-statistiques/OFGL/rapport%202026/Pr%C3%A9-Rapport%20OFGL%202026%20def.pdf)
- [A37 — DREES, Les retraités et les retraites, édition 2026. Fiches 05, graphique 4a, et 11, tableau 2, EIR fin 2020. Les régimes de base couvrent 15,6 millions de retraités de droit direct résidant en France. Pour les droits directs bruts des résidents, 8 % dépassent 3 000 € par mois. Le centile supérieur dépasse 5 150 € et reçoit en moyenne 6 470 €., 2026](https://www.drees.solidarites-sante.gouv.fr/sites/default/files/2026-10/Les%20retrait%C3%A9s%20et%20les%20retraites%20-%20%C3%89dition%202026.pdf)
- [A38 — Insee, Les salaires dans le secteur privé en 2025. Figure 4 et texte. Les seuils D7, D8, D9 et P95 nets mensuels en équivalent temps plein valent 2 850, 3 386, 4 441 et 5 730 €. Le SMIC net vaut 1 426 € et les salaires moyens brut et net 3 693 € et 2 797 €., 2026](https://www.insee.fr/fr/statistiques/9087193)
- [A39 — Insee, Salaire minimum interprofessionnel de croissance. Tableau des revalorisations de 2026. Le SMIC mensuel brut passe de 1 823,03 € en janvier à 1 897,35 € en décembre., 2026](https://www.insee.fr/fr/statistiques/1375188)
- [A40 — Direction de l’information légale et administrative, Contribution sociale de solidarité des sociétés. Formule de la C3S vérifiée le 1er janvier 2026. Le taux de 0,16 % s’applique après un abattement de 19 M€ sur le chiffre d’affaires hors taxe., 2026](https://entreprendre.service-public.gouv.fr/vosdroits/F22726)
- [A41 — Ministère de la Transition écologique, Guide de la fiscalité des énergies. Annexe des tarifs 2026, tableaux des carburants classiques et du transport. Gazole B7 à 60,75 €/MWh et transport routier de marchandises à 45,19 €/MWh en régime réduit., 2026](https://www.ecologie.gouv.fr/sites/default/files/documents/Guide%202026%20sur%20fiscalit%C3%A9%20des%20%C3%A9nergies%202026.pdf)
- [A42 — Direction de l’information légale et administrative, Impôt sur les sociétés, taux, déclaration et paiement. Rubrique sur le taux, mise à jour le 17 février 2026. Le taux normal atteint 25 %. Un taux réduit de 15 % peut s’appliquer sur les 42 500 premiers euros de bénéfice., 2026](https://entreprendre.service-public.gouv.fr/vosdroits/F23575)
- [B01 — Commission des comptes de la Sécurité sociale, Les comptes de la Sécurité sociale, mai 2026. Fiche 1.2, p. 48 et 50. Un point déplafonné vaut 7,4 Md€ pour les employeurs privés du régime général en 2025. Prévision de masse salariale privée à +1,9 % en 2026., 2026](https://www.securite-sociale.fr/files/live/sites/SSFR/files/medias/CCSS/2026/CCSS%20mai%202026_assembl%C3%A9_V2.pdf#page=48)
- [B02 — Direction de la Sécurité sociale et Urssaf, Rapport d’évaluation des politiques de sécurité sociale, financement. Indicateur 2.13, tableau 1 et commentaire. Restes à recouvrer du privé 2025 à quinze mois de 0,62 % en métropole, 1,83 % sous dix salariés et 6,06 % dans les DOM., 2026](https://evaluation.securite-sociale.fr/home/financement/213-reduire-le-reste-a-recouvrer.html)
- [B03 — Direction de l’information légale et administrative, Impôt sur les sociétés. Rubrique sur le taux normal, vérifiée le 17 février. L’IS au taux normal représente 25 % des bénéfices imposables., 2026](https://entreprendre.service-public.gouv.fr/vosdroits/F23575)
- [B04 — DREES, La situation financière des organismes complémentaires assurant une couverture santé. p. 9 et 42. Le taux de taxe de solidarité additionnelle appliqué aux cotisations des contrats responsables classiques vaut 13,27 %., 2025](https://drees.solidarites-sante.gouv.fr/sites/default/files/2025-12/Rapport_OC_2025.pdf)
- [B05 — DREES, Les dépenses de santé en 2025. Tableau 5, p. 95. Les organismes complémentaires financent 1 788 M€ de soins de généralistes, soit 14,8 %., 2026](https://drees.solidarites-sante.gouv.fr/sites/default/files/2026-09/Les%20d%C3%A9penses%20de%20sant%C3%A9%20en%202025_0.pdf)
- [B06 — ANTAI, Rapport d’activité 2025. p. 32. Quelque 218 000 délits d’usage de stupéfiants ont fait l’objet d’une forfaitisation, en hausse de 10,8 %., 2026](https://www.antai.gouv.fr/sites/default/files/2026-12/ANTAI-Rapport%20annuel%202025.pdf)
- [B07 — Cour des comptes, Bilan des amendes forfaitaires délictuelles. p. 41 et 54. Pour l’usage illicite, le forfait étudié de 200 € donne un taux de paiement de 34,6 % au stade forfaitaire., 2026](https://www.ccomptes.fr/sites/default/files/2026-04/20260415-Bilan-des-amendes-forfaitaires-delictuelles.pdf)
- [B08 — Direction de l’information légale et administrative, Que risque-t-on pour usage de drogues ?. Fiche vérifiée le 21 août, rubrique sur l’amende forfaitaire. Montant normal de 500 €, minoré à 400 € et majoré à 1 000 €., 2026](https://www.service-public.gouv.fr/particuliers/vosdroits/F33341)
- [B09 — Ministère de la Justice, Bilan 2025 de l’AGRASC. Chiffres clés du 29 janvier. En 2025, 1,44 Md€ saisis, 212 M€ confisqués et 145 M€ versés au budget général. Ces flux ne relèvent pas tous des mêmes affaires., 2026](https://www.justice.gouv.fr/actualites/espace-presse/saisies-confiscations-biens-criminels-gerald-darmanin-dresse-bilan-2025-lagrasc)
- [B10 — Autorité nationale des jeux, Bilan économique du marché français des jeux d’argent en 2025. p. 3 et graphique p. 4. Produit brut des jeux de 13,7 puis 14,1 Md€ en 2024 et 2025. L’activité du PMU sous droits exclusifs recule de 11,3 % en 2025., 2026](https://anj.fr/sites/default/files/2026-04/Bilan%20%C3%A9conomique%202025.pdf)
- [B11 — Direction du budget et DGFiP, Rapport annuel de performances 2025, Gestion des finances publiques. Programme 156, p. 13. Recouvrement brut hors contrôle de 99,37 % pour les professionnels et de 98,69 % pour les impôts des particuliers hors prélèvement à la source, essentiellement fonciers., 2026](https://www.budget.gouv.fr/documentation/file-download/32512)
- [B12 — Direction générale des douanes et droits indirects, Droits des alcools et boissons alcooliques. Tableaux 2026 et 2025. Vins tranquilles à 4,19 €/hl en 2026. Bière au taux normal de 8,24 €/hl/degré, contre 8,10 en 2025. Les petites brasseries ont un tarif distinct., 2026](https://www.douane.gouv.fr/fiche/droits-des-alcools-et-boissons-alcooliques)
- [B13 — Observatoire français des drogues et des tendances addictives, Alcool, bilan 2025. p. 3 et tableau 3 p. 4. Environ 5,4 millions d’hl d’alcool pur en vente, dont 51 % de vins et 25 % de bières. Par habitant de 15 ans ou plus, 4,81 et 2,46 litres respectivement., 2026](https://www.ofdt.fr/sites/ofdt/files/2026-11/note-bilan-alcool_2025_0.pdf)
- [B14 — FranceAgriMer, Conseil spécialisé vin du 14 janvier, ventes en grande distribution. p. 4. Du 6 janvier au 7 décembre 2025, 7,1 millions d’hl de vins tranquilles pour 3,9 Md€, en recul de 4 % en volume sur un an., 2026](https://www.franceagrimer.fr/sites/default/files/2026-01/NCO-VIN-CS-14012026_VF.pdf#page=4)
- [B15 — Guindon et al., Addiction, Prices, taxes and alcohol use, a systematic umbrella review. Résultats de la revue de synthèses. Élasticités-prix voisines de −0,6 pour le vin et de −0,3 pour la bière. Les spécifications de Nelson donnent −0,34 à −0,63 pour le vin., 2022](https://pmc.ncbi.nlm.nih.gov/articles/PMC9796894/)
- [B16 — Direction de la Sécurité sociale, Concilier financement de la sécurité sociale et objectifs de politique de santé publique. Indicateur 2.9, commentaire du graphique 2. Fiscalité propre au tabac de 12,6 Md€ en 2025. Sur 2018–2020, l’estimation citée associe 1 % de hausse du prix à 0,75 % de baisse des volumes., 2026](https://evaluation.securite-sociale.fr/home/financement/2-9-concilier-financement-de-la.html)
- [B17 — Direction générale des douanes et droits indirects, Étude TAFE 2025 sur la fiscalité nationale du tabac. Résultats pour 2023. Les circuits hors fiscalité nationale représentent 17,7 % du tabac consommé, soit environ 8 081 tonnes., 2025](https://www.douane.gouv.fr/actualites/etude-tafe-2025-177-du-tabac-echappe-la-fiscalite-nationale)
- [B18 — Direction du budget, Effort financier de l’État en faveur des associations, annexe au PLF 2026. p. 8. Plus de 114 700 versements pour 9,5 Md€, de 83 000 € en moyenne et 4 900 € en médiane, prestations de services comprises., 2025](https://www.budget.gouv.fr/documentation/file-download/31474)
- [B19 — Direction des achats de l’État, Rapport d’activité 2025. p. 12 et 74. Objectif de 800 M€ de gains achats en 2025 puis 850 M€ en 2026. Un cas de 2,2 M€ en base douze mois pour 3,5 M€ d’objectif inclut du reliquat de 2024., 2026](https://www.economie.gouv.fr/files/files/directions_services/dae/media-document/Rapport_activite_2025_en_telechargement.pdf)
- [B20 — Direction du budget, Voies et moyens du PLF 2027, tome II. p. 31 et 158. La dépense fiscale 730601 au taux de 10 % vaut 900 M€ en 2025 et 910 M€ en prévision 2026, part de l’État après transferts. Le champ inclut les campings classés., 2026](https://www.budget.gouv.fr/documentation/file-download/34342)
- [B21 — Gouvernement écossais, Elasticities relevant to tourism in Scotland, evidence review. Section 3.1.1, France. Pour le tourisme entrant, élasticités-prix estimées de −2,07 à −0,11, médiane −0,52 et moyenne −0,80., 2021](https://www.gov.scot/publications/elasticities-relevant-tourism-scotland-evidence-review/pages/4/)
- [B22 — DGCL, Analyse de l’évolution des produits 2025 de la fiscalité directe locale. p. 9. Produit de CFE au profit des collectivités de 8 381 M€ en 2025 contre 8 031 M€ en 2024., 2026](https://www.collectivites-locales.gouv.fr/files/files/Etudes-et-statistiques/Taux%20de%20fiscalit%C3%A9%20directe%20locale%20vot%C3%A9s%20par%20les%20collectivit%C3%A9s/2025/Note%20analyse%20REI_2025.pdf)
- [B23 — Conseil des prélèvements obligatoires, Imposition du patrimoine, rapport particulier nº 4. p. 66. Les prélèvements sur les transmissions atteignent 20,8 Md€ en 2024, dont 15,9 Md€ de successions et 4,9 Md€ de donations., 2025](https://www.ccomptes.fr/sites/default/files/2025-11/20251201-rapport-particulier-4-Corriger-les-principales-distorsions-de-l-imposition-du-patrimoine.pdf)
- [B24 — Insee, Caractéristiques de l’industrie agroalimentaire selon le secteur d’activité. Tableau annuel 2024. Investissements corporels bruts hors apports de 10 629 M€ hors tabac, dont 320 M€ pour le travail des grains et les produits amylacés., 2026](https://www.insee.fr/fr/statistiques/2015380)
- [B25 — Service des données et études statistiques, Les prélèvements d’eau douce par usage en France en 2023. Rubrique agriculture. La métropole prélève 2,8 milliards de m³ agricoles en 2023, soit 0,7 milliard de moins qu’en 2022., 2026](https://www.statistiques.developpement-durable.gouv.fr/les-prelevements-deau-douce-par-usage-en-france-en-2023?dossier=1028185&rubrique=)
- [B26 — Centre national des œuvres universitaires et scolaires, Restauration universitaire. Chiffres 2025. Près de 48 millions de repas servis dans 966 points de vente, dont plus de 23 millions à 1 €., 2026](https://www.lescrous.fr/le-reseau/restauration-universitaire/)
- [B27 — DGFiP, L’impôt sur les revenus 2025, Statistiques nº 53. p. 1, 4 et 6, tableaux 2 et 4. 42,1 millions de foyers. Le dernier dixième acquitte 16 146 € nets en moyenne, en baisse de 1,4 %. Dans le centième supérieur, le RFR par part moyen est de 193 085 € (−9,5 %) et l’IR net moyen diminue de 5,1 %. Dans le millième supérieur, les deux évolutions sont de −20,5 % et −9,4 %., 2026](https://www.impots.gouv.fr/sites/default/files/media/9_statistiques/0_etudes_et_stats/0_publications/dgfip_statistiques/2026/num53_11/dgfip_stat_53_ir_2025.pdf#page=6)
- [B28 — Service des données et études statistiques, Ventes de produits phytosanitaires en 2024. Infographie, ventilation des 70 100 tonnes de substances vendues en 2024. Les substances CMR pèsent 16 % et celles utilisables en agriculture biologique ou en biocontrôle 38 %. Les ventes de CMR ont baissé de 14 %., 2026](https://www.statistiques.developpement-durable.gouv.fr/ventes-de-produits-phytosanitaires-en-2024-un-rebond-du-fait-dun-recours-accru-aux-fongicides?list-actu=true)
- [B29 — Cour des comptes, Premier bilan du pass Culture. p. 65. Après consommation ou expiration du crédit, 38 % des jeunes interrogés poursuivent les activités découvertes. L’enquête ne mesure pas l’éviction de billetterie., 2024](https://www.ccomptes.fr/sites/default/files/2024-12/20241217-Premier-bilan-pass-Culture.pdf)
- [B30 — Centre national du cinéma et de l’image animée, Bilan 2025 du CNC. Rubrique cinéma. Fréquentation de 156,2 millions d’entrées en 2025, en recul de 14 % sur un an., 2026](https://www.cnc.fr/professionnels/etudes-et-rapports/bilans/bilan-2025-du-cnc_2589800)
- [B31 — Sénat, commission des finances, Projet de loi de finances pour 2027, ressources du CNC. Tableau des taxes affectées. En 2024 puis 2025, la taxe cinéma rapporte 141,7 puis 123,6 M€, celle sur la vidéo 175,5 puis 213,4 M€., 2026](https://www.senat.fr/rap/l26-156-319/l26-156-3197.html)
- [B32 — Centre national du cinéma et de l’image animée, Baromètre trimestriel de la vidéo. Premier semestre 2026. Le chiffre d’affaires de la vidéo sur abonnement atteint 1 388,4 M€, soit 89,3 % du marché vidéo., 2026](https://www.cnc.fr/professionnels/etudes-et-rapports/statistiques/barometre-trimestriel-de-la-video--annee-2026_2611492)
- [B33 — Insee, Parc et fréquentation des hébergements collectifs. Tableau 2025, total de 465,4 millions de nuitées dont 220,2 millions à l’hôtel., 2026](https://www.insee.fr/fr/statistiques/2015395)
- [B34 — Direction générale des étrangers en France, Les titres de séjour en 2025. Figures 1, 3 et 15, provisoires. Environ 377 000 premiers titres, dont 50 848 au titre de l’économie. L’admission exceptionnelle au séjour pour travail salarié concerne 9 144 personnes., 2026](https://www.immigration.interieur.gouv.fr/documentation/etudes-et-statistiques/titres-de-sejour-en-2025-protections-subsidiaires-ont-plus-que-double.html)
- [B35 — Direction de l’information légale et administrative, Travail d’un étranger en France, carte de séjour salarié ou travailleur temporaire. Coût de la première délivrance. Sur 350 € au tarif normal, la taxe représente 300 € et le droit de timbre 50 €., 2026](https://www.service-public.gouv.fr/particuliers/vosdroits/F15898)
- [B36 — DGFiP, Taxe due par les employeurs de main-d’œuvre étrangère, BOI-TPS-EMOE. Exemple 1 du barème des contrats d’au moins douze mois. Sur 2 000 € de salaire mensuel, la taxe de 55 % atteint 1 100 € sous plafond., 2023](https://bofip.impots.gouv.fr/bofip/13996-PGP.html/identifiant%3DBOI-TPS-EMOE-20230705)
- [B37 — Légifrance, Code des impositions sur les biens et services, spectacles cinématographiques. Article L. 452-5. Le taux de référence est de 10,72 % sous réserve des adaptations du barème., 2026](https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000051200730)
- [B38 — Gouvernement, projet déposé à l’Assemblée nationale, Projet de loi de financement de la Sécurité sociale pour 2027. Exposé des motifs p. 3 et tableau p. 127. La prévision de croissance de la masse salariale du secteur privé est de 1,6 % pour 2026 après 1,8 % en 2025., 2026](https://www.securite-sociale.fr/files/live/sites/SSFR/files/medias/PLFSS/2027/PLFSS-pour-2027_depot-AN.pdf#page=127)

## Annexe de rapprochement des quatre programmes

**Référence des sélections et anciens objectifs H.** Les tableaux de dette ci-dessous reproduisent le test initial à croissance commune. Les taux de refinancement et le solde primaire de cette expérience ne pilotent pas la trajectoire civile révisée.

**[Estimation ordre de grandeur]** Md€ constants 2026 par an, à cinq ans. La ventilation reprend chaque hypothèse sectorielle au centre. Les montants négatifs désignent des économies ou des pertes de recettes. Le classement économique reste soumis à l’examen des contrats, du détenteur de l’actif et du bénéficiaire final.

F désigne le fonctionnement, I les investissements publics et T les transferts. Les corrections apparaissent après les 18 lignes brutes. Les colonnes D et R donnent les dépenses et les recettes. Le besoin avant couverture est D − R.

### La République des capacités essentielles

| Thème ou correction | F | I | T | D | R | Justification |
|---|---:|---:|---:|---:|---:|---|
| 01 · Parc pilotable sous conditions | 0,24 | 0 | 0,45 | 0,69 | 0,608 | Personnels et qualifications. Soutien des lots et bonification sur le stock moyen, hors tirages garantis. |
| 02 · Maîtrise nationale des capacités essentielles | 0,17 | 0,15 | 4,43 | 4,75 | 1,25 | Conduite, investissement et interventions. Les 2,5 d’achats d’actifs sont suivis hors solde. |
| 03 · Autonomie nationale et maîtrise publique des capacités | 1,05 | 0,75 | 0 | 1,8 | 1,8 | Soutien national, personnels et actifs supplémentaires hors engagements existants. |
| 04 · Fiabiliser le rail existant avant d’étendre le réseau | 0,36 | 1,05 | 0,06 | 1,47 | 0 | Trains, cars et équipes, voies et tranches de travaux, terminaux hors APU. |
| 05 · Service public foncier et coopératif unifié | 0,258 | 1,5 | 2,224 | 3,982 | 0,493 | Offices consolidés. Le fonctionnement inclut 0,018 d’intérêts, les transferts 0,784 d’APL. |
| 06 · Droit national à une fin de carrière aménagée | 0,09 | 0,05 | 0,192 | 0,332 | 0,435 | Diagnostic et accompagnement, systèmes et transitions de fin de carrière. |
| 07 · Des filières scientifiques nationales | 0,2535 | 0,735 | 0,12 | 1,1085 | 0 | Ateliers et exploitation des plateformes, équipements et R&D capitalisable. Transferts de bourses de mobilité. |
| 08 · Service national de disponibilité des soins | 2,09 | 0,3 | 0 | 2,39 | 2,441075 | Personnel, permanences et fonctionnement. Actifs hospitaliers sous contrôle public. |
| 09 · Exécuter les décisions pénales et garantir des places utilisables | 0,186 | 0,225 | 0 | 0,411 | 0 | Exploitation et formation, travaux de 600 équivalents-places. |
| 10 · Enquêtes patrimoniales nationales | 0,134 | 0,004 | 0 | 0,138 | 0 | Équipes et exploitation, quatre lots. Installation des cohortes suivie à part. |
| 11 · Dissuasion patrimoniale ciblée | 0,433 | 0,14 | 0 | 0,573 | −0,015 | Effectifs et équipements. Aucune vente de cannabis. |
| 12 · Convertir des aides courantes en actifs publics entretenus | 0,004 | 0,02 | −0,024 | 0 | 0 | Expertise et exploitation, deux chantiers, extinction de 48 conventions sans réemploi. |
| 13 · Reconstruire les capacités de transformation et les débouchés protéiques | 0,06 | 0,12 | 0,255 | 0,435 | −0,03 | Équipes, six plateformes, aides aux industriels et repreneurs. |
| 14 · Calcul stratégique public | 0,258 | 0,22 | 0 | 0,478 | 0 | Six sites en service, renouvellement de deux sites livrés en 2028. |
| 15 · Garantir un accès effectif aux œuvres et aux services | 0,1248 | 0,105 | 0,03 | 0,2598 | 0,2582 | Accès et ingénierie, 175 opérations, 600 conventions de diffusion. |
| 16 · Garantie nationale de service | 0,20625 | 0,04 | 0 | 0,24625 | 0 | Sites et instruction, 800 équipements hors interfaces initiales. |
| 17 · Garantie nationale de formation linguistique et civique | 0,16 | 0,01 | 0,01 | 0,18 | −0,004 | Parcours et garde, salles, aides à la mobilité. |
| 18 · Réserve civile européenne | 0,02 | 0,05 | 0,0324 | 0,1024 | 0 | Équipes, moyens de réserve, participation européenne. Aucune activation exceptionnelle imputée. |
| **Total consolidé** | 6,09755 | 5,469 | 7,7794 | 19,34595 | 7,236275 | Après corrections |

Besoin sectoriel de 12,109675 et besoin de trésorerie de 14,636675 avant couverture. Le passage à la borne défavorable augmente le besoin de 10,637888. Le stress de taux porte séparément sur le refinancement national.

| Année | PIB réel | Déficit cible hors emprunt sectoriel (% PIB) | Effort national H | Emprunt sectoriel | Hors solde | Dette cible (% PIB) | Dette sans H (% PIB) | Surcoût de taux |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 2028 | 3095,88 | 4,10 | 37,07 | 0,4 | 2,5 | 122,62 | 123,81 | 1,49 |
| 2029 | 3126,84 | 2,90 | 82,91 | 0,8 | 2,5027 | 122,03 | 125,88 | 4,38 |
| 2030 | 3158,11 | 2,85 | 92,27 | 1,2 | 2,5081 | 121,42 | 128,19 | 7,15 |
| 2031 | 3189,69 | 2,80 | 101,72 | 1,6 | 2,5162 | 120,79 | 130,77 | 9,82 |
| 2032 | 3221,58 | 2,75 | 111,24 | 2 | 2,527 | 120,14 | 133,62 | 12,38 |

Montants F / I / T exclus de l’impulsion intérieure de première année, 0,018 / 1,5 / 3,2124. Exclusion des intérêts des offices, des achats de sol existant et de 2,50 d’apports sans commande identifiée, 0,20 de recapitalisations, 0,18 de perte CAPN, 0,30 de bonification et 0,0324 de financement européen. L’effet sur l’activité est de 4,448 / 8,350 / 10,800 Md€ selon les trois calibrages. La variation centrale des importations atteint 1,081 Md€. Ces sensibilités précèdent les mesures de couverture et ne sont pas des recettes acquises.

### Libérer l'offre et assurer les transitions

| Thème ou correction | F | I | T | D | R | Justification |
|---|---:|---:|---:|---:|---:|---|
| 01 · Accises carbone et dividende climatique | 0,08715 | 0 | 2,02 | 2,10715 | 2,10715 | Traitement des dossiers, système de paiement et intérêts. Dividende aux ménages distinct de l’avance recouvrable. |
| 02 · Compétitivité horizontale et capital productif | 0,1 | 0 | 6 | 6,1 | 2,17 | Coûts de gestion et enveloppe brute avant reclassement de la C3S. |
| 03 · Spécialisation alliée et mutualisation réciproque | 0,36 | 0,36 | 0 | 0,72 | 0,72 | Service spécialisé et actifs après transfert. Coût transitoire suivi séparément. |
| 04 · Faire payer l’usage routier aux lieux et heures de saturation | 0,3409 | 0,01 | 0,2 | 0,5509 | 0,66 | Perception, contrôle et bus, 50 sites, 500 000 aides de mobilité. |
| 05 · Choc d'offre libéral-géorgiste | 0,34 | 0,3 | 0,3 | 0,94 | 0,8 | Gestion, travaux et transferts bruts avant reclassement des économies. |
| 06 · Assurance nationale de reconversion | 0,304 | 0 | 0,0336 | 0,3376 | 0,3582 | Reconversion et compensation. Recettes après incidence sur l’IS. |
| 07 · Un choix régulé et des contrats locaux | 0,31 | 0,09 | 0,02 | 0,42 | 0 | Contrats et gestion de l’affectation, recherche capitalisable et appui à la mobilité. |
| 08 · Panier essentiel à payeur public unique | 0,31 | 0,1 | 1,965 | 2,375 | 2,414636 | Frais du payeur et relais psychiatrique, équipements et nouvelles prestations après neutralisation des flux existants. |
| 09 · Traiter les affaires anciennes en préservant le recours de proximité | 0,045 | 0,006 | 0,003 | 0,054 | 0 | Équipes, aménagements, prise en charge des trajets. |
| 10 · Présence nationale ciblée | 0,212 | 0,016 | 0 | 0,228 | 0 | Présence, relève et exploitation, 400 véhicules. |
| 11 · Dépénalisation sanitaire intégrale | 1,096 | 0,15 | 0,2 | 1,446 | 1,549 | Soins, infrastructure et transferts sanitaires. |
| 12 · Déplacer une part de la CFE vers la consommation d'hébergement | 0,1 | 0,05 | 0,5 | 0,65 | 0,65 | Accompagnement, logiciels, ménages. Dégrèvement de CFE déduit des recettes. |
| 13 · Acheter des services écologiques sous plafond de bassin | 0,06 | 0,075 | 0,45 | 0,585 | 0,012 | Suivi, 1 500 installations, 30 000 contrats actifs si les cinq cohortes sont lancées. |
| 14 · État acheteur de services accessibles | 0,3 | 0,036 | 0 | 0,336 | 0,156 | Accueil et exploitation, six chaînes nouvelles. |
| 15 · Financer la création et le travail jusqu'à la diffusion | 0,003 | 0,004 | 0,0262 | 0,0332 | 0,0332 | Services, lots techniques, 121 projets audiovisuels et dix autres projets. |
| 16 · Parlement de coalition | 0,045 | 0,004 | 0 | 0,049 | 0 | Moyens parlementaires et scrutin de 2032, quatre modules techniques. |
| 17 · Plafond professionnel et décisions exécutables | 0,096 | 0,02 | 0,002 | 0,118 | −0,0014 | Personnel, instruction et transports, sites, aides individuelles. |
| 18 · Marché européen des services | 0,03 | 0,01 | 0,0162 | 0,0562 | 0 | Instruction, adaptations et contribution commune. Aucun rendement de croissance. |
| C001 | 0 | 0 | −5,4 | −5,4 | −5,4 | C3S en moindres recettes. La compensation interne à la CNAV a déjà été supprimée. |
| C004 | 0 | 0 | −0,8 | −0,8 | −0,8 | Moindres transferts d’APL et de MaPrimeRénov’, sans ressource nouvelle. |
| C016 | 0 | 0 | −0,6 | −0,6 | −0,6 | Réduction à la souscription du PEA limitée à l’impôt dû. |
| C017 | 0 | 0 | −0,97 | −0,97 | −0,97 | Réduction du CIR restituable. Les 0,57 et 0,40 sont déjà compris dans le crédit du secteur. |
| **Total consolidé** | 4,13905 | 1,231 | 3,966 | 9,33605 | 3,858786 | Après corrections |

Besoin sectoriel de 5,477264 et besoin de trésorerie de 5,477264 avant couverture. Le passage à la borne défavorable augmente le besoin de 6,86153. Le stress de taux porte séparément sur le refinancement national.

| Année | PIB réel | Déficit cible hors emprunt sectoriel (% PIB) | Effort national H | Emprunt sectoriel | Hors solde | Dette cible (% PIB) | Dette sans H (% PIB) | Surcoût de taux |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 2028 | 3095,88 | 3,80 | 46,36 | 0 | 0,12625 | 122,23 | 123,73 | 1,49 |
| 2029 | 3126,84 | 2,70 | 88,82 | 0 | 0,12625 | 121,35 | 125,68 | 4,38 |
| 2030 | 3158,11 | 2,40 | 105,83 | 0 | 0,12625 | 120,20 | 127,89 | 7,15 |
| 2031 | 3189,69 | 2,20 | 119,60 | 0 | 0,12625 | 118,88 | 130,34 | 9,82 |
| 2032 | 3221,58 | 2,00 | 133,32 | 0 | 0 | 117,39 | 133,04 | 12,38 |

Montants F / I / T exclus de l’impulsion intérieure de première année, 0,01515 / 0 / 0,0162. Exclusion des intérêts de l’avance et du financement européen. L’effet sur l’activité est de 2,629 / 5,045 / 6,789 Md€ selon les trois calibrages. La variation centrale des importations atteint 0,670 Md€. Ces sensibilités précèdent les mesures de couverture et ne sont pas des recettes acquises.

### Le travail et les services à l'échelle du bassin de vie

| Thème ou correction | F | I | T | D | R | Justification |
|---|---:|---:|---:|---:|---:|---|
| 01 · Électricité sous contrat et flexibilité de bassin | 0,075 | 0 | 0,2 | 0,275 | 0,306 | Instruction des projets, contrôles et concours. Le stockage à risque privé ne crée pas d’actif public. |
| 02 · Pôles industriels, transfert et compétences | 0,8405 | 5,1875 | 0 | 6,028 | 0,3 | Ingénierie et équipements des pôles. Le gage sur l’apprentissage est rapproché séparément. |
| 03 · Réserve territoriale et disponibilité opérationnelle | 0,1625 | 0,0375 | 0,025 | 0,225 | 0,225 | Journées de réserve supplémentaires, matériel et compensations. |
| 04 · Garantir l’accès aux services essentiels par bassin de vie | 0,975 | 0,12 | 0,16 | 1,255 | 0 | Cars, courses et centrales, 400 pôles, droits consommés. |
| 05 · Subsidiarité incitative et stabilité réglementaire | 0,14 | 0,825 | 0,526 | 1,491 | 0,8 | Service, travaux, concours bruts incluant la moindre recette fiscale de 0,126. |
| 06 · Continuité d'emploi entre entreprises | 0,003 | 0 | 0,0012 | 0,0042 | 0 | Instruction, aide aux groupements. Réserves privées hors APU sous conditions. |
| 07 · Une garantie territoriale de parcours | 0,5744 | 0,1 | 0 | 0,6744 | 0 | Encadrement, accès aux sites et équipements des parcours territoriaux. |
| 08 · Budget territorial de soins et d'autonomie | 1,44 | 0,6 | 0 | 2,04 | 2,045225 | Équipes, maintenance et coordination hors actes déjà rémunérés. Propriété publique des infrastructures des bassins. |
| 09 · Assurer la continuité éducative et le relais après la détention | 0,078 | 0 | 0,006 | 0,084 | 0 | Prestations éducatives, référents et permanences, aides monétaires. |
| 10 · Prévention par bassin de vie | 0,096 | 0,02 | 0,01 | 0,126 | 0 | Équipes, aménagements, projets associatifs hors APU. Concours de l’État neutralisé. |
| 11 · Voie associative, subsidiarité et fiscalité pigouvienne | 0,45 | 0,06 | 0,1 | 0,61 | 0,816 | Suivi, équipements et transferts, hors produit des clubs. |
| 12 · Plafonner la dépense et soumettre les écarts au Parlement | 0,01 | 0,05 | −0,1 | −0,04 | 0 | ETP nets des gains sur achats, logiciels, réduction des conventions externes. |
| 13 · Garantir un repas accessible par un service territorial | 0,8 | 0,1 | 0 | 0,9 | 0,35 | Repas en régie, 200 sites. Les ventes figurent en recettes. |
| 14 · Diffusion de l'IA par les métiers | 0,12 | 0,012 | 0,175 | 0,307 | 0 | Conseil et exploitation, 12 équipements, 70 000 projets cofinancés. |
| 15 · Construire des débouchés qui prolongent le travail à l'année | 0,02 | 0,02 | 0,015 | 0,055 | 0,045 | 80 bassins, dont 60 pour les aides de lancement hors APU. |
| 16 · Bassins de vie responsables | 0,068 | 0,04 | 0 | 0,108 | 0 | Service et harmonisation, 200 bassins. Salaires transférés à périmètre constant. |
| 17 · Recrutement sur engagement territorial | 0,009 | 0,02 | 0,0025 | 0,0315 | 0 | Instruction et suivi, logements publics, installation des ménages. |
| 18 · Partenariats méditerranéens de services publics | 0,02 | 0,01 | 0,2 | 0,23 | 0 | Services, équipements, conventions à l’étranger sur le service fait. Les échéances ultérieures restent séparées. |
| C002 | 0 | 0 | −0,2 | −0,2 | −0,2 | Économie sur les aides à l’apprentissage, nette des baisses déjà votées. |
| C015 | 0 | 0 | −0,126 | −0,126 | −0,126 | Moindre impôt sur le revenu de trois cohortes nouvelles, sans transfert monétaire. |
| **Total consolidé** | 5,8814 | 7,202 | 0,9947 | 14,0781 | 4,561225 | Après corrections |

Besoin sectoriel de 9,516875 et besoin de trésorerie de 9,516875 avant couverture. Le passage à la borne défavorable augmente le besoin de 7,295694. Le stress de taux porte séparément sur le refinancement national.

| Année | PIB réel | Déficit cible hors emprunt sectoriel (% PIB) | Effort national H | Emprunt sectoriel | Hors solde | Dette cible (% PIB) | Dette sans H (% PIB) | Surcoût de taux |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 2028 | 3095,88 | 4,00 | 40,17 | 0 | 0 | 122,42 | 123,72 | 1,49 |
| 2029 | 3126,84 | 2,90 | 82,74 | 0 | 0 | 121,73 | 125,68 | 4,38 |
| 2030 | 3158,11 | 2,80 | 93,58 | 0 | 0 | 120,97 | 127,87 | 7,15 |
| 2031 | 3189,69 | 2,70 | 104,46 | 0 | 0 | 120,12 | 130,32 | 9,82 |
| 2032 | 3221,58 | 2,60 | 115,36 | 0 | 0 | 119,20 | 133,03 | 12,38 |

Montants F / I / T exclus de l’impulsion intérieure de première année, 0 / 0 / 0,2. Exclusion des paiements aux partenaires méditerranéens. L’effet sur l’activité est de 5,648 / 11,033 / 14,397 Md€ selon les trois calibrages. La variation centrale des importations atteint 1,577 Md€. Ces sensibilités précèdent les mesures de couverture et ne sont pas des recettes acquises.

### Habiter les territoires et préserver les ressources

| Thème ou correction | F | I | T | D | R | Justification |
|---|---:|---:|---:|---:|---:|---|
| 01 · Chaleur collective et partage de l'eau par bassin | 0,03 | 0,06 | 0,5 | 0,59 | 0,615 | Suivi des bassins, équipements publics et subventions de chaleur. La dépense des opérateurs est séparée. |
| 02 · Souveraineté industrielle européenne | 0,205 | 2,025 | 1,415 | 3,645 | 0,15 | Exploitation, actifs publics et soutiens. Aucun encours de garantie en recette. |
| 03 · Continuité civile et militaire des infrastructures essentielles | 0,15 | 0,3 | 0 | 0,45 | 0,45 | Continuité civile et militaire, personnel et équipements réservés. |
| 04 · Électrifier les kilomètres automobiles contraints | 0,035 | 0,1 | 0,44 | 0,575 | −0,0549 | Exploitation et instruction, 2 000 points de recharge, aides aux véhicules et bornes privées. |
| 05 · Sobriété foncière et réallocation du stock existant | 0,22 | 0 | 1,62 | 1,84 | 0,365 | Gestion et crédits bruts incluant la compensation aux départements. |
| 06 · Pacte de carrière et retraite professionnelle de branche | 0,01 | 0 | 0 | 0,01 | 0 | Contrôle public du pacte de branche. Classement des cotisations à confirmer. |
| 07 · Un socle garanti dès le primaire | 0,7632 | 0,25 | 0 | 1,0132 | 0 | Accompagnement, primes et tutorat, locaux du premier degré et équipements des petites unités de recherche. |
| 08 · Droit de tirage local pour vivre à domicile | 0,24285 | 0,1 | 1,29 | 1,63285 | 1,649375 | Conseil, remplacement et hébergement relais. Logiciels renouvelables. Heures de service et supplément de desserte par usager. |
| 09 · Présenter au juge une sanction immédiatement réalisable | 0,108 | 0 | 0 | 0,108 | 0 | Enquêtes, accompagnement, locations et hébergement individualisable, sans transfert monétaire. |
| 10 · Recours de proximité et contrôle indépendant | 0,072 | 0,0024 | 0 | 0,0744 | 0 | Instructions, permanences et suivi, 40 lots d’équipement. |
| 11 · Monopole public du cannabis régulé | 0,405 | 0,06 | 0 | 0,465 | 0,036 | Prévention et préparation licite. Aucune ouverture commerciale en 2032. |
| 12 · Faire contribuer les grandes transmissions reçues par un même bénéficiaire | 0,08 | 0,02 | 0 | 0,1 | 0,125 | 800 ETP et quatre lots logiciels. Le différé de recouvrement relève du tableau de trésorerie. |
| 13 · Faire payer les dommages et protéger les achats alimentaires | 0,075 | 0,075 | 0,69 | 0,84 | 0,08 | Contrôles et paiement, métrologie, remises alimentaires et contrats de conversion. |
| 14 · Coopérations publiques de continuité numérique | 0,225 | 0,06 | 0,03 | 0,315 | 0 | Exploitation, équipement, associations hors APU. Dotations internes éliminées. |
| 15 · Protéger le logement permanent et les usages quotidiens | 0,03 | 0,024 | 0,006 | 0,06 | 0,054 | Gestion de destination et missions générales, investissement et aides de 60 bassins. |
| 16 · Pactes territoriaux soumis au vote | 0,0135 | 0,004 | 0,005 | 0,0225 | 0 | 20 pactes, instruction, investissement et 20 000 aides, hors équipements sectoriels. |
| 17 · Formalisation du travail résident | 0,036 | 0,004 | 0,014175 | 0,054175 | 0,0212625 | Dossiers et contrôles, guichets, droits après dédoublonnage des ménages. |
| 18 · Substitution civile avec alliés | 0,06 | 0,06 | 0 | 0,12 | 0 | Personnel, opérations collectives et matériels de substitution. |
| C013 | 0 | 0 | −0,18 | −0,18 | −0,18 | DMTO perdus, hors compensation aux départements. |
| **Total consolidé** | 2,76055 | 3,1444 | 5,830175 | 11,735125 | 3,3107375 | Après corrections |

Besoin sectoriel de 8,4243875 et besoin de trésorerie de 8,4506375 avant couverture. Le passage à la borne défavorable augmente le besoin de 6,82045975. Le stress de taux porte séparément sur le refinancement national.

| Année | PIB réel | Déficit cible hors emprunt sectoriel (% PIB) | Effort national H | Emprunt sectoriel | Hors solde | Dette cible (% PIB) | Dette sans H (% PIB) | Surcoût de taux |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 2028 | 3095,88 | 3,90 | 43,26 | 0 | 0,00875 | 122,32 | 123,72 | 1,49 |
| 2029 | 3126,84 | 2,80 | 85,78 | 0 | 0,01575 | 121,54 | 125,68 | 4,38 |
| 2030 | 3158,11 | 2,60 | 99,71 | 0 | 0,021 | 120,58 | 127,88 | 7,15 |
| 2031 | 3189,69 | 2,50 | 110,44 | 0 | 0,0245 | 119,54 | 130,32 | 9,82 |
| 2032 | 3221,58 | 2,40 | 121,17 | 0 | 0,02625 | 118,44 | 133,03 | 12,38 |

Montants F / I / T exclus de l’impulsion intérieure de première année, 0 / 0 / 0,315. Exclusion de la perte attendue sur les garanties industrielles. L’effet sur l’activité est de 3,110 / 6,838 / 9,786 Md€ selon les trois calibrages. La variation centrale des importations atteint 1,169 Md€. Ces sensibilités précèdent les mesures de couverture et ne sont pas des recettes acquises.
