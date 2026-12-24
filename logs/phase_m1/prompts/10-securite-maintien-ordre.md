Tu es un auditeur indépendant de la Phase -1 du projet **Vision France 2027** (mission de recadrage éditorial et de rééquilibrage vision / finances).

## Posture obligatoire
- **Zéro militantisme, zéro consensus mou.** Ne cherche pas un juste milieu confortable.
- **Raisonnement par principes premiers** (incitations, physique/énergie, démographie, droit, capacités administratives, choix de société).
- **Règle d'or Phase -1** : le but de Vision France n'est PAS de faire des plans de finances, mais d'**explorer des visions contrastées du futur de la France** et la façon dont elles s'articulent ou s'excluent. Les finances publiques sont **un indicateur précieux parmi d'autres** (arithmétiquement vérifiable et modulable par la fiscalité/les recettes), **jamais le filtre censeur des idées**.
- **On ne supprime rien** du travail financier existant : tu dois lister ce qui est précieux et doit être préservé.

## Ta mission sur le thème `10-securite-maintien-ordre`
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

Réponds **exclusivement** en JSON valide respectant strictement le schéma fourni (avec `"theme_id": "10-securite-maintien-ordre"`).

---

# Paquet d'audit Phase -1 · 10-securite-maintien-ordre — Sécurité et maintien de l'ordre
- **Pôle** : Regalien et affaires etrangeres
- **Périmètre taxonomie** : Police nationale, gendarmerie, polices municipales et sécurité privée, prévention et répression de la délinquance, crime organisé, maintien de l'ordre, déontologie et contrôle, outils technologiques et vidéo.
- **Brief** : # Brief — 10-securite-maintien-ordre | ## Périmètre exact | Police nationale, gendarmerie, polices municipales et sécurité privée, délinquance et criminalité organisée, maintien de l'ordre, déontologie et contrôle, outils technologiques et vidéoprotection. Sont exclus jugement et prisons (`09-justice-prisons`), régime des drogues (`11-drogues-addictions`) et frontières migrato…

## 1. Diagnostic & indicateurs
**Constat synthétique** : La sécurité française repose sur deux forces nationales dont les dépenses sont principalement constituées de charges de personnel, complétées par des services municipaux inégalement répartis et des prestataires privés aux compétences limitées. Les principaux verrous structurels sont la conversion des effectifs budgétaires en heures de se…

**Chiffres clés** :
- Personnels de la police nationale et de la gendarmerie nationale : 252 300, dont 151 400 policiers et 100 900 gendarmes (2024)
- Dépenses des deux forces nationales : 24,4 Md€, dont environ 86 % de dépenses de personnel (2024)
- Part de l'activité consacrée à la voie publique : Police nationale : 32,4 % contre 29,7 % en 2023 ; gendarmerie : 44 % contre 41 %, se… (2024)
- Présence policière sur la voie publique à Marseille : 31,6 % du temps de sécurité publique, contre 30,3 % en 2020 ; patrouilles pédestres… (2023)
- Dépenses de fonctionnement des polices municipales et intercommunales : 2,28 Md€, dont environ 90 % de dépenses de personnel (2024)
- Disparités d'équipement en police municipale parmi les communes métropolit… : 55 % des communes dont le potentiel financier est inférieur à 1 000 € par habitant,… (2026 (publication))
- Victimes d'homicide : 975, stable sur un an (2025)
- Victimes de tentatives d'homicide : 4 477, +4 % sur un an et +8 % par an en moyenne depuis 2016 (2025)
- Victimes de violences physiques enregistrées : 472 400, +5 % sur un an (2025)
- Victimes de violences sexuelles enregistrées : 132 100, +8 % sur un an (2025)
- Vols violents sans arme enregistrés : 49 200 infractions, +2 % sur un an, −7 % par an en moyenne depuis 2016 (2025)
- Vols de véhicules : 124 800 véhicules, −9 % sur un an (2025)
- Satisfaction envers l'action nationale des forces de sécurité : 56 % de satisfaits, 30 % d'insatisfaits, 14 % sans opinion (2024)
- Déclarations de soupçon reçues par Tracfin : 278 484, +32 % sur un an, dont 258 470 provenant du secteur financier (2025)
- Saisies, confiscations et versements au budget général : 1,44 Md€ saisis, 212 M€ confisqués et 145 M€ versés au budget général, correspondant… (2025)
- Enquêtes judiciaires confiées à l'IGPN : 914, contre 943 en 2023 (2024)
- Agressions verbales ou physiques signalées contre les gendarmes : 9 475, +55 % depuis 2015 (2024)
- Sentiment de confiance ou de sécurité en présence des forces, selon l'expé… : 50 % des personnes interrogées, contre 17 % de celles déclarant une discrimination l… (2025 (publication))
- Crédits de paiement exécutés de la mission Sécurités : 25,8 Md€, sur un périmètre plus large que les seules forces nationales (2025)
- Crédits proposés pour les deux forces nationales dans le PLF 2027 : 25,46 Md€, soit +567 M€ sur 2026 ; 700 emplois supplémentaires annoncés dans la fili… (2027 (projet))

**Idées reçues débunkées** :
- « La délinquance augmente partout de la même façon. » → En 2025, les tentatives d'homicide progressent de 4 %, les homicides consommés sont stables et les vols de véhicul…
- « La hausse des violences enregistrées mesure directement la hausse des violences subies. » → Les violences sexuelles enregistrées augmentent de 8 % en 2025.
- « Recruter suffit à augmenter la présence visible. » → À Marseille, la part du temps consacrée à la voie publique passe de 30,3 % en 2020 à 31,6 % en 2023.
- « Une police municipale remplace un service national à due concurrence. » → Les compétences légales diffèrent et la Cour des comptes ne relève pas de relation communale simple entre les évol…
- « Une caméra supplémentaire évite une proportion connue de délits. » → La recherche établit des effets préventifs moyens modestes et dépendants des configurations, notamment pour certai…
- « Moins de plaintes contre les agents signifie moins de violences. » → La revue systématique de Lum et collaborateurs trouve une diminution relative moyenne d'environ 17 % des plaintes…
- « Plus d'arrestations et de saisies implique moins de criminalité organisée et davantage de recettes publiques. » → Les arrestations, saisies, confiscations définitives et versements budgétaires décrivent des opérations et des coh…

## 2. Les 4 variantes actuelles
### `presence-nationale-ciblee` — Présence nationale ciblée
- **Axe** : Allocation nationale des moyens en amont des incidents, concentration territoriale fondée sur l'exp…
- **Vision** : Garantir une présence policière et gendarmique effective dans les secteurs les plus exposés, indépendamment de la richesse des collectivités. La progression recherchée porte…
- **Mécanismes** : Allocation territoriale fondée sur les besoins ; Substitution civile des tâches transférables ; Relève permanente des vacations protégées ; Renforcement du parc mobile ; Évaluation extérieure et protection de la qualité du service
- **Budget central (Md€/an)** : dép. `0.228` | rec. `0` | solde `-0.228` | type `mixte`
- **Arbitrages & perdants** : Gagnants : victimes d'atteintes répétées, habitants des secteurs fortement exposés, comme… ; Perdants : directions territoriales dont la liberté de réaffectation est réduite et servi… ; Les habitants soumis aux contrôles les plus fréquents supportent un risque accru d'interv…
### `prevention-par-bassin` — Prévention par bassin de vie
- **Axe** : Autonomie territoriale et résolution préventive des problèmes locaux, soutenues par la péréquation…
- **Vision** : Permettre aux communes volontaires, aux habitants et aux gestionnaires d'espaces publics de résoudre les problèmes récurrents à l'échelle de leur bassin de vie. L'État conser…
- **Mécanismes** : Conventions de responsabilité territoriale ; Péréquation des ressources et recrutement net ; Aménagement préventif des espaces publics ; Médiation locale et orientation des usagers ; Évaluation indépendante et compte rendu territorial
- **Budget central (Md€/an)** : dép. `0.126` | rec. `0` | solde `-0.126` | type `mixte`
- **Arbitrages & perdants** : Gagnants : petites communes volontaires, collectivités disposant d'un faible potentiel fi… ; Les collectivités participantes supportent un reste à charge consolidé de 60,4 M€ annuels… ; Les élus acceptent une obligation accrue de justification publique et une comparaison des…
### `enquetes-patrimoniales-nationales` — Enquêtes patrimoniales nationales
- **Axe** : Concentration nationale de l'expertise d'investigation après signalement, ciblant les fonctions éco…
- **Vision** : Consacrer les moyens supplémentaires aux affaires graves dont les dimensions comptables, financières, documentaires ou internationales dépassent la capacité d'un ressort ordi…
- **Mécanismes** : Vivier national de spécialistes ; Liaisons opérationnelles territoriales ; Entraide judiciaire et expertise transfrontière ; Espaces documentaires sécurisés par affaire ; Suivi des issues judiciaires, des restitutions et des tiers
- **Budget central (Md€/an)** : dép. `0.138` | rec. `0` | solde `-0.138` | type `mixte`
- **Arbitrages & perdants** : Gagnants : victimes d'intimidation, entreprises exposées à la criminalité organisée et pe… ; Les responsables des réseaux criminels et leurs intermédiaires économiques sont exposés à… ; Les tiers de bonne foi peuvent subir des immobilisations prolongées, même lorsqu'une déci…
### `recours-et-controle-independant` — Recours de proximité et contrôle indépendant
- **Axe** : Accessibilité territoriale du recours après intervention, sous garantie nationale d'instruction ind…
- **Vision** : Garantir à toute personne qui conteste une intervention des forces de sécurité un accès effectif à un interlocuteur extérieur, une transmission rapide des demandes relatives…
- **Mécanismes** : Permanences indépendantes de proximité ; Renforcement de l'instruction indépendante ; Préservation juridiquement encadrée des pièces ; Retours d'expérience sous présidence extérieure ; Formation corrective et observation en service
- **Budget central (Md€/an)** : dép. `0.0744` | rec. `0` | solde `-0.074` | type `mixte`
- **Arbitrages & perdants** : Gagnants : personnes contestant une intervention, victimes de pratiques irrégulières et a… ; Les directions des services perdent une partie de leur maîtrise de l'examen administratif… ; Les équipes opérationnelles consacrent du temps à la formation et aux retours d'expérienc…

## 3. Extraits critique (`notes/04_critique.md`)
Titres H2/H3 : 1. Audit transversal — Les erreurs qui fausseraient la comparaison ; 1.1. Actualiser le point de départ budgétaire ; 1.2. Les coûts chargés ne suffisent pas à calculer le déficit public ; 1.3. Les assiettes sociales doivent être décomposées ; 1.4. Réconcilier montée en charge, année pleine et cumul ; 2. Variante A — Garantir les heures de présence dans les secteurs exposés ; 2.1. Effets pervers et comportements stratégiques ; 2.2. Audit financier et physique des heures ; 2.3. Biais d’importation britannique ; 2.4. Droit constitutionnel, européen et conventionnel Extraits financ…

## 4. Verdict jury V1
- **Moyenne** : `4.2/5` | **Verdict** : `SOLID`
- Défaut 1 : Au §4, idée reçue 2, comparer sur deux millésimes communs la même atteinte, la même population et les taux de plainte VRS révisés…
- Défaut 2 : En B2 (§5.3), publier le barème de péréquation et tester le reste à charge selon le potentiel financier. [Estimation ordre de gra…
- Défaut 3 : En D2 à D4 (§5.5), préciser les incidents graves à transmettre, désigner un contrôleur extérieur habilité et prévoir un rapproche…

