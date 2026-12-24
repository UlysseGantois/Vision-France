Tu es un auditeur indépendant de la Phase -1 du projet **Vision France 2027** (mission de recadrage éditorial et de rééquilibrage vision / finances).

## Posture obligatoire
- **Zéro militantisme, zéro consensus mou.** Ne cherche pas un juste milieu confortable.
- **Raisonnement par principes premiers** (incitations, physique/énergie, démographie, droit, capacités administratives, choix de société).
- **Règle d'or Phase -1** : le but de Vision France n'est PAS de faire des plans de finances, mais d'**explorer des visions contrastées du futur de la France** et la façon dont elles s'articulent ou s'excluent. Les finances publiques sont **un indicateur précieux parmi d'autres** (arithmétiquement vérifiable et modulable par la fiscalité/les recettes), **jamais le filtre censeur des idées**.
- **On ne supprime rien** du travail financier existant : tu dois lister ce qui est précieux et doit être préservé.

## Ta mission sur le thème `03-defense-armee`
En te basant UNIQUEMENT sur le paquet compact ci-dessous (sans lire d'autres fichiers et sans recherche web), évalue rigoureusement deux axes distincts :

1. **Axe A — Censure / rétrécissement financier des variantes (`axe_a_censure_financiere`)** :
   - Des visions structurantes, sérieuses et présentes dans le débat public français ou européen (méritant mieux qu'un renvoi en « idée reçue ») ont-elles été écartées, édulcorées ou amputées de leurs mécanismes majeurs pour des motifs budgétaires/comptables ou par prudence financière excessive ?
   - Note `score_ouverture` de 1 (fortement censuré) à 5 (spectre réellement ouvert et contrasté).
   - Sois exigeant mais **évite les faux positifs** : ne demande une refonte (`REFONTE_PARTIELLE` ou `REFONTE_COMPLETE`) que si une vision majeure du débat public est réellement absente, censurée ou redondante — pas pour un simple détail cosmétique.

2. **Axe B — Surpoids financier du cadrage et des indicateurs (`axe_b_surpoids_financier_indicateurs`)** :
   - Même si les 4 variantes sont solides sur le fond, le diagnostic, les `chiffres_cles` ou l'angle d'analyse écrasent-ils les enjeux non financiers (physiques, sociaux, qualité de vie, souveraineté, démocratie, capacité administrative, écologie) sous une lecture excessivement comptable ?
   - Note `score_equilibre` de 1 (tout est vu sous l'angle comptable) à 5 (très bon équilibre entre enjeux de société et indicateurs financiers).

## Règle stricte de cohérence `verdict` ↔ `boucle_recommandee`
- `OK` → `type: "AUCUNE"`, `agents_a_declencher: []`, `impact_potentiel_etape_2: false`, `effort_recommande_par_agent: {}`
- `REEQUILIBRAGE_LEGER` → `type: "REEQUILIBRAGE_LEGER"`, `agents_a_declencher: ["redacteur-schema", "redacteur-schema-json"]`, `impact_potentiel_etape_2: false`, efforts `medium` / `low` uniquement
- `REFONTE_PARTIELLE` → `type: "ETAPE_1_PARTIELLE"`, `agents_a_declencher: ["benchmark-voisins", "architecte-variantes", "avocat-du-diable", "redacteur-schema", "redacteur-schema-json"]`, `impact_potentiel_etape_2: true`
- `REFONTE_COMPLETE` → `type: "ETAPE_1_COMPLETE"`, `agents_a_declencher: ["etat-des-lieux", "benchmark-voisins", "architecte-variantes", "avocat-du-diable", "redacteur-schema", "redacteur-schema-json"]`, `impact_potentiel_etape_2: true`

Réponds **exclusivement** en JSON valide respectant strictement le schéma fourni (avec `"theme_id": "03-defense-armee"`).

---

# Paquet d'audit Phase -1 · 03-defense-armee — Défense et armées
- **Pôle** : Regalien et affaires etrangeres
- **Périmètre taxonomie** : Format des armées, dissuasion nucléaire, haute intensité, stocks et BITD, réserve, espace et cyberdéfense militaire, LPM, OTAN et défense européenne.
- **Brief** : # Brief — 03-defense-armee | ## Périmètre exact | Format des armées, dissuasion nucléaire, haute intensité, stocks et BITD, réserve opérationnelle, espace et cyberdéfense militaire, exécution de la LPM, OTAN et défense européenne. Sont exclus la sécurité intérieure (`10-securite-maintien-ordre`) et la diplomatie générale (`18-europe-politique-etrangere`). | ## Questions de rec…

## 1. Diagnostic & indicateurs
**Constat synthétique** : La France possède une armée professionnelle à spectre complet, une dissuasion nucléaire indépendante et une base industrielle et technologique de défense compétitive. La LPM actualisée par la loi n° 2026-791 porte les crédits de la mission Défense hors pensions à 75,7 Md€ courants en 2030, mais les reports de charges, les difficultés de…

**Chiffres clés** :
- Crédits de paiement de la mission Défense hors pensions : 50,5 Md€ hors pensions, 59,95 Md€ pensions comprises en crédits initiaux (2025)
- Effort militaire harmonisé au sens de l'OTAN : 2023 / 2024 / 2025 estimé aux prix 2021, 1,88 / 2,04 / 2,05 % du PIB. Hausse réelle… (2025)
- Dépenses consacrées à la dissuasion nucléaire : 6,89 Md€, soit environ 13,6 % du budget de la mission Défense hors pensions (2025)
- Crédits prévus pour la dissuasion nucléaire : Environ 7,92 Md€ (2027)
- Effectifs permanents et recrutements : Environ 200 000 militaires, 64 000 civils et 27 000 recrutements annuels, civils com… (2025)
- Activité de la réserve opérationnelle de premier niveau : 1 577 696 jours sous contrat dont 20 518 de gendarmes employés par les Armées, soit… (2024)
- Évolution des crédits de la réserve opérationnelle : 318,8 M€ de crédits 2026 et 277,4 M€ au PLF 2027 pour une hypothèse de 36 jours moye… (2026-2027)
- Crédits annoncés pour les munitions : 2,4 Md€ en 2026, plus de 4 Md€ envisagés en 2027. (2026-2027)
- Emplois de la base industrielle et technologique de défense : Environ 220 000 emplois directs et indirects (2025)
- Concentration du chiffre d'affaires militaire chez les intégrateurs : 44,7 % du chiffre d’affaires militaire de l’échantillon en 2021 (publication 2026). (2021)
- Part française des transferts internationaux d'armement : 9,8 %, deuxième rang mondial, avec une hausse de 21 % en volume par rapport à 2016-2… (2021-2025)
- État des programmes SCAF et MGCS : Après l’annonce du retrait allemand en juin 2026, réorientation du SCAF et 557,8 M€… (2026-2027)
- Grand programme aéronaval : Mise en service du futur porte-avions visée en 2038. (2026)
- Crédits prévus pour l'espace militaire et la cyberdéfense : Plus de 1 Md€ pour l'espace et l'alerte avancée, plus de 0,5 Md€ pour le cyber (2027)
- Report de charges de la mission Défense : 8,08 Md€ fin 2025 contre 3,88 Md€ fin 2022, avec 64,2 M€ d'intérêts moratoires (2025)
- Produit intérieur brut français : 2 991,1 Md€ (2025)
- Déficit et dette publics : Déficit de 5,1 % du PIB et dette de 115,7 % du PIB (2025)
- Impôt net déclaré, distinct de la base positive simulée : 20,1 millions de foyers imposés et 92,6 Md€ d'impôt net sur les revenus 2025 CEHR de… (2026)
- Trajectoire légale actualisée de la mission Défense hors pensions : 57,1 Md€ en 2026, 63,3 en 2027, 69,5 en 2028, 72,6 en 2029 et 75,7 en 2030, en euros… (2026-2030)
- Engagement de dépenses de défense de l'OTAN à horizon 2035 : Engagement politique de 5 % du PIB dont au moins 3,5 % de dépenses de défense au sen… (2025-2035)
- Montant maximal du prêt européen SAFE approuvé pour la France : Environ 15,09 Md€, dont 2,26 Md€ de préfinancement. Le principal constitue un financ… (2026)
- Journées de réserve retenues dans le périmètre Défense : 1 557 178 jours effectivement réalisés, 35 jours en moyenne. (2024)
- Conventions de la Garde nationale en vigueur : 879 sur 1 460 conventions cumulées depuis 2016, Défense et Intérieur réunis. Elles n… (2025)
- Métrologie des instruments de mesure : L’atelier industriel de l’aéronautique d’Ambérieu exerce une fonction d’étalonnage e… (2025)
- Situation professionnelle civile des réservistes du ministère des Armées : 38,4 % d’actifs déclarés, 15 % d’étudiants, 11,1 % de retraités et 35,5 % sans infor… (2023)
- Engagements restant à payer hors titre 2 : 117,4 Md€ fin 2025, distincts des reports de charges. Les stocks ne sont pas cumulés. (2025)
- Prévisions ministérielles de restes à payer : 141 Md€ fin 2026, 144 fin 2027 et fourchette de 140 à 150 en fin de programmation. A… (2026-2030)

**Idées reçues débunkées** :
- « La France dépense déjà trop pour ses armées. » → Une seule édition, arrêtée au 16 mars 2026, donne pour 2025 un effort OTAN estimé de 2,05 % du PIB en France.
- « Supprimer la dissuasion financerait une armée conventionnelle de masse. » → La dissuasion représente 6,89 Md€ en 2025, soit environ 13,6 % du budget hors pensions.
- « Le deuxième rang mondial des exportations françaises d'armement démontre la capacité à soutenir une guerre lo… » → La France représente 9,8 % des transferts internationaux d'armement en 2021-2025, en hausse de 21 % en volume.
- « Le réarmement s'autofinance systématiquement grâce aux emplois et aux exportations. » → Le FMI observe en moyenne une augmentation du déficit de 2,6 points de PIB et de la dette de 7 points sur les troi…
- « Les drones bon marché rendent obsolètes les chars, les avions et les navires. » → Les enseignements ukrainiens confirment l'importance des drones et de la guerre électronique.
- « Doubler le nombre de contrats de réserve double la force militaire disponible. » → La disponibilité opérationnelle dépend des journées effectivement réalisées, de l'entraînement, de l'encadrement e…
- « L'appartenance à l'OTAN dispense la France de maintenir des capacités militaires nationales. » → Engagement politique de 5 % du PIB dont au moins 3,5 % de dépenses de défense au sens OTAN et jusqu’à 1,5 % de dép…

## 2. Les 4 variantes actuelles
### `autonomie-nationale` — Autonomie nationale et maîtrise publique des capacités
- **Axe** : Décision nationale, actifs productifs durables et compétences techniques souveraines
- **Vision** : Investir dans la capacité de l'État à choisir, évaluer, maintenir et faire évoluer ses équipements indépendamment de leurs fournisseurs historiques. La souveraineté conventio…
- **Mécanismes** : Gouvernance parlementaire du coût complet ; Renforcement de l'ingénierie publique ; Qualifications professionnelles certifiées ; Ateliers publics, équipements durables et maintenance ; Réversibilité contractuelle et documentation testée
- **Budget central (Md€/an)** : dép. `1.8` | rec. `1.8` | solde `0` | type `mixte`
- **Arbitrages & perdants** : Gagnants. Les PME capables de reprendre des activités de maintenance, les bassins d'emplo… ; Perdants. Les fournisseurs historiques subissent une diminution potentielle de leurs rent… ; Perdants. Les foyers fiscalement imposés supportent une majoration de 2 % de leur cotisat…
### `specialisation-alliee` — Spécialisation alliée et mutualisation réciproque
- **Axe** : Engagements réciproques européens, actifs de soutien mutualisés et spécialisation fonctionnelle
- **Vision** : Concentrer les moyens français sur les fonctions militaires stratégiques indispensables et partager certains services conventionnels de soutien, d'entraînement et de certific…
- **Mécanismes** : Accords intergouvernementaux opposables ; Qualification commune des instruments de mesure courants ; Administration conjointe de programme ; Installations durables partagées ; Certification commune indépendante
- **Budget central (Md€/an)** : dép. `0.72` | rec. `0.72` | solde `0` | type `mixte`
- **Arbitrages & perdants** : Gagnants. Les fournisseurs européens compétitifs accèdent à un marché de soutien et de ce… ; Gagnants. Les forces françaises bénéficient potentiellement de capacités partagées et d'u… ; Perdants. Les sites français dépendants de commandes nationales garanties peuvent perdre…
### `reserve-territoriale` — Réserve territoriale et disponibilité opérationnelle
- **Axe** : Décision nationale, disponibilité humaine effective et fidélisation des volontaires
- **Vision** : Renforcer la capacité de mobilisation militaire en achetant des journées de réserve effectivement réalisées, encadrées et compatibles avec les contraintes des employeurs civi…
- **Mécanismes** : Contrats pluriannuels de disponibilité ; Rémunération des journées additionnelles ; Remboursement des remplacements dans les PME ; Encadrement, instruction et aptitude médicale ; Locaux territoriaux mutualisables
- **Budget central (Md€/an)** : dép. `0.225` | rec. `0.225` | solde `0` | type `mixte`
- **Arbitrages & perdants** : Gagnants. Les réservistes volontaires bénéficient d'une rémunération supplémentaire, d'un… ; Gagnants. Les PME éligibles disposent d'une indemnisation des coûts effectifs de remplace… ; Perdants. Les services civils et les entreprises absorbant des absences sans remplacement…
### `continuite-civile-militaire` — Continuité civile et militaire des infrastructures essentielles
- **Axe** : Engagements territoriaux réciproques, résilience duale et continuité des services essentiels
- **Vision** : Renforcer conjointement les capacités civiles et militaires de continuité des réseaux énergétiques, numériques et logistiques, notamment dans les territoires exposés et ultra…
- **Mécanismes** : Contrats territoriaux de responsabilité ; Investissements duals par corridor ; Marchés de continuité et de rétablissement ; Ingénierie territoriale et évaluation indépendante ; Extension conditionnée à des économies certifiées
- **Budget central (Md€/an)** : dép. `0.45` | rec. `0.45` | solde `0` | type `mixte`
- **Arbitrages & perdants** : Gagnants. Les habitants des territoires exposés aux interruptions de réseaux, notamment u… ; Gagnants. Les petites collectivités disposent de moyens d'ingénierie supplémentaires pour… ; Perdants. Les foyers imposés supportent une majoration de 0,5 % de leur cotisation positi…

## 3. Extraits critique (`notes/04_critique.md`)
Titres H2/H3 : 1. Verdict général et corrections transversales ; 1.1. Programmation militaire et phasage ; 1.2. L'équilibre fiscal est construit par hypothèse ; 1.3. Déficit public, emprunts européens et engagements alliés ; 2. Variante A — Autonomie de décision nationale ; 2.1. Effets pervers et captation ; 2.2. Audit budgétaire ; 2.3. Transposition étrangère ; 2.4. Droit national et européen ; 2.5. Exécution et acceptabilité Extraits financiers : **Les quatre variantes présentent des philosophies défendables, mais aucune ne constitue encore une programmation militaire entièrement financée e…

## 4. Verdict jury V1
- **Moyenne** : `4.0/5` | **Verdict** : `SOLID`
- Défaut 1 : Établir au § 5.1 une comparaison de marchés attribués couvrant des prestations de même ampleur que les lots militaires. Documente…
- Défaut 2 : Vérifier dès la première cohorte de V3 les effectifs par profession, taille d’employeur, jours déjà consommés et accord signé. Re…
- Défaut 3 : Rapprocher chaque année les crédits ouverts et les charges d’entretien dues sur les actifs livrés. En V1, le parc de fin 2031 don…

