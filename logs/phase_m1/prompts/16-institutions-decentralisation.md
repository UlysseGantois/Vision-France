Tu es un auditeur indépendant de la Phase -1 du projet **Vision France 2027** (mission de recadrage éditorial et de rééquilibrage vision / finances).

## Posture obligatoire
- **Zéro militantisme, zéro consensus mou.** Ne cherche pas un juste milieu confortable.
- **Raisonnement par principes premiers** (incitations, physique/énergie, démographie, droit, capacités administratives, choix de société).
- **Règle d'or Phase -1** : le but de Vision France n'est PAS de faire des plans de finances, mais d'**explorer des visions contrastées du futur de la France** et la façon dont elles s'articulent ou s'excluent. Les finances publiques sont **un indicateur précieux parmi d'autres** (arithmétiquement vérifiable et modulable par la fiscalité/les recettes), **jamais le filtre censeur des idées**.
- **On ne supprime rien** du travail financier existant : tu dois lister ce qui est précieux et doit être préservé.

## Ta mission sur le thème `16-institutions-decentralisation`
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

Réponds **exclusivement** en JSON valide respectant strictement le schéma fourni (avec `"theme_id": "16-institutions-decentralisation"`).

---

# Paquet d'audit Phase -1 · 16-institutions-decentralisation — Institutions et décentralisation
- **Pôle** : Regalien et affaires etrangeres
- **Périmètre taxonomie** : Ve République (régime, mode de scrutin, 49.3, référendum, rôle du Parlement), millefeuille territorial, autonomie fiscale locale, différenciation et Outre-mer, fonction publique, simplification normative.
- **Brief** : # Brief — 16-institutions-decentralisation | ## Périmètre exact | Architecture de la Ve République (exécutif-Parlement, mode de scrutin, 49.3, référendum), millefeuille territorial, autonomie fiscale locale, différenciation et Outre-mer, fonction publique, simplification normative. Sont exclus la justice judiciaire (`09-justice-prisons`) et les traités européens (`18-europe-po…

## 1. Diagnostic & indicateurs
**Constat synthétique** : La France cumule trois difficultés institutionnelles distinctes : la formation de majorités capables de gouverner et d'adopter un budget, la dispersion des responsabilités administratives entre autorités juridiquement autonomes et les inégalités territoriales de capacité d'exécution. La censure gouvernementale de décembre 2024 démontre l…

**Chiffres clés** :
- Voix favorables à la motion de censure du 4 décembre : 331 voix (2024)
- Nombre de communes au 1er janvier : 34 875 (2026)
- Nombre d'EPCI à fiscalité propre au 1er janvier : 1 252 (2026)
- Dépenses des administrations publiques locales : 335,5 Md€ courants (2025)
- Rémunérations des salariés des administrations publiques locales, cotisati… : 97,0 Md€ courants (2025)
- Formation brute de capital fixe des administrations publiques locales : 70,7 Md€ sur 132,2 Md€ pour l'ensemble des APU, soit environ 53,5 % (2025)
- Besoin de financement des administrations publiques locales en comptabilit… : 15,6 Md€, après 17,8 Md€ en 2024 (2025)
- Dépenses des collectivités et groupements sur le périmètre budgétaire DGCL : 281 Md€ courants, dont 78,1 Md€ de frais de personnel (2025)
- Épargne brute des collectivités et groupements sur le périmètre DGCL : 34,9 Md€, différence entre 244,4 Md€ de recettes et 209,5 Md€ de dépenses de fonctio… (2025)
- Impôts et taxes perçus par les administrations publiques locales : 190,2 Md€ courants (2025)
- Bases nettes de taxe foncière sur les propriétés bâties : 108,340 Md€ pour les communes et 73,587 Md€ pour les intercommunalités, assiettes se… (2025)
- Effectifs de la fonction publique en fin d'année : 5,877 millions d'agents, hors Mayotte et contrats aidés inclus (2024)
- Part des agents contractuels dans la fonction publique : 24 %, contre 17 % en 2011, et 27 % dans la fonction publique territoriale en 2024, h… (2024)
- Sélectivité des concours externes de catégorie A de l'État : 4,5 candidats présents pour un admis (2024)
- Volume du droit consolidé : Environ 367 000 articles et 48,8 millions de mots (2026)
- Coût net prévisionnel en année pleine des normes réglementaires examinées… : 2,5 Md€ pour la promotion 2022 et 1,6 Md€ pour la promotion 2023 (2022-2023)
- Démarches difficiles sans issue favorable achevée : 39 % parmi les ménages ayant rencontré des difficultés administratives (2023)
- Demandes accompagnées par France services et proportion traitée sur place : Environ 9 millions de demandes, dont environ 82 % traitées sur place (2023)
- Écart général de prix entre les territoires ultramarins et la métropole : Environ +9 % à La Réunion et +16 % en Guadeloupe (2022)
- Écart de prix des produits alimentaires entre la Martinique et la métropole : +40,2 % (2022)
- Bénéficiaires des dispositifs du fonds de continuité territoriale : 92 024 bénéficiaires en 2024, pour des crédits de paiement initiaux de 76,8 M€ en 20… (2024-2026)

**Idées reçues débunkées** :
- « Le scrutin majoritaire garantit une majorité stable. » → La France a connu une Assemblée fragmentée sous le scrutin majoritaire à deux tours et une censure effective en dé…
- « Le recours à l'article 49.3 soustrait entièrement le Gouvernement au contrôle parlementaire. » → La censure de décembre 2024 a entraîné le rejet du texte concerné et la démission du Gouvernement.
- « Supprimer un échelon administratif permet d'économiser son budget. » → Les administrations publiques locales ont assuré 31,4 Md€ de prestations sociales et 70,7 Md€ d'investissement fix…
- « L'autonomie financière d'une collectivité implique qu'elle puisse fixer le coût fiscal de ses services. » → Les ressources propres peuvent inclure des fractions de prélèvements nationaux dont la collectivité ne maîtrise ni…
- « Le statut de fonctionnaire explique à lui seul les difficultés de recrutement public. » → En 2024, les contractuels représentent déjà 24 % des agents publics du champ étudié.
- « La dématérialisation ou l'abrogation d'une norme réduit nécessairement la charge administrative. » → En 2024, 31 % des personnes âgées de 60 à 74 ans et 21 % des 30 à 44 ans déclaraient avoir renoncé à certaines dém…
- « La vie chère outre-mer s'explique entièrement par les marges des distributeurs. » → L'étude de la Martinique identifie plusieurs déterminants concomitants, dont l'étroitesse des marchés, la logistiq…

## 2. Les 4 variantes actuelles
### `garantie-nationale-de-service` — Garantie nationale de service
- **Axe** : Pilotage national de l'exécution administrative et égalité effective d'accès aux droits
- **Vision** : Confier à un ministre la responsabilité politique de parcours administratifs complets, depuis le premier contact jusqu'à une décision intelligible et contestable. Renforcer l…
- **Mécanismes** : Dotation d'accessibilité territoriale ; Garanties de parcours et reprise des dossiers ; Interfaces administratives communes ; Responsabilité ministérielle et capacité d'instruction ; Échanges transfrontaliers de justificatifs
- **Budget central (Md€/an)** : dép. `0.24625` | rec. `0` | solde `-0.246` | type `mixte`
- **Arbitrages & perdants** : Gagnants : ménages éloignés des administrations, personnes confrontées à plusieurs opérat… ; Perdants : opérateurs dont la maîtrise des files d'attente et des priorités diminue, ains… ; Le renforcement de l'instruction spécialisée crée une dépense de fonctionnement durable e…
### `parlement-de-coalition` — Parlement de coalition
- **Axe** : Représentation proportionnelle, investiture parlementaire et contractualisation politique des major…
- **Vision** : Faire de la composition de l'Assemblée nationale le fondement explicite de la désignation du Premier ministre, avec une représentation électorale à deux voix et des compromis…
- **Mécanismes** : Accord de coalition financièrement explicite ; Révision constitutionnelle et scrutin compensatoire ; Outils pluralistes de simulation ; Contre-expertise parlementaire et contrôle des engagements ; Information parlementaire sur les engagements européens
- **Budget central (Md€/an)** : dép. `0.049` | rec. `0` | solde `-0.049` | type `mixte`
- **Arbitrages & perdants** : Gagnants : électeurs aujourd'hui sous-représentés, groupes parlementaires capables de con… ; Perdants : présidence bénéficiant de la prééminence politique actuelle et formations prof… ; Les listes situées sous le seuil électoral et les candidats arrivés localement en tête ma…
### `bassins-de-vie-responsables` — Bassins de vie responsables
- **Axe** : Décentralisation fonctionnelle volontaire et responsabilité territoriale de l'exécution
- **Vision** : Conserver la commune comme lieu de proximité et de dépôt des demandes, tout en attribuant à un bassin de vie volontaire les capacités techniques nécessaires et, lorsque le ca…
- **Mécanismes** : Évaluation des charges et financement local distinct ; Délégation encadrée de signature en urbanisme ; Infrastructure documentaire et informatique mutualisée ; Inventaire opérationnel et transfert des moyens ; Coordination des bassins transfrontaliers
- **Budget central (Md€/an)** : dép. `0.108` | rec. `0` | solde `-0.108` | type `mixte`
- **Arbitrages & perdants** : Gagnants : petites communes dépourvues d'instructeurs spécialisés, usagers confrontés à d… ; Perdants : maires abandonnant la signature dans le périmètre délégué, services perdant ce… ; Les propriétaires peuvent supporter une fiscalité locale supplémentaire lorsque le territ…
### `pactes-territoriaux-soumis-au-vote` — Pactes territoriaux soumis au vote
- **Axe** : Différenciation territoriale volontaire, responsabilité fiscale et consentement démocratique local
- **Vision** : Autoriser les collectivités volontaires à négocier avec l'État des pactes juridiquement délimités et à soumettre aux habitants des actes facultatifs relevant de leurs compéte…
- **Mécanismes** : Modulation fiscale et péréquation standardisée ; Pactes juridiquement délimités et référendums locaux ; Évaluation et publication des grands équipements facultatifs ; Ingénierie des pactes et continuité territoriale ; Qualification et autorisation européenne des aides
- **Budget central (Md€/an)** : dép. `0.0225` | rec. `0` | solde `-0.022` | type `mixte`
- **Arbitrages & perdants** : Gagnants : collectivités volontaires capables de préparer des pactes, habitants souhaitan… ; Perdants : propriétaires soumis à une hausse de taux, administrations locales dont les in… ; Les usagers minoritaires d'un équipement facultatif peuvent subir le rejet majoritaire d'…

## 3. Extraits critique (`notes/04_critique.md`)
Titres H2/H3 : 1. Verdict général ; Convention de lecture ; 2. Contrôles transversaux des assiettes et de la comptabilité publique ; 2.1. Les agrégats disponibles ne constituent pas des économies mobilisables ; 2.2. Assiette foncière réellement disponible ; 2.3. Emploi public et assiette sociale ; 2.4. SEC 2010, trésorerie et financement permanent ; 3. Variante A — Garantie nationale de service ; 3.1. Effets pervers et comportements stratégiques ; 3.2. Audit budgétaire Extraits financiers : Les quatre variantes reposent sur des philosophies institutionnelles suffisamment distinctes pour justi…

## 4. Verdict jury V1
- **Moyenne** : `4.0/5` | **Verdict** : `SOLID`
- Défaut 1 : Au § 5.3, fixer la règle de classement des élus territoriaux et le traitement des indépendants et des sièges ultramarins. Publier…
- Défaut 2 : Au § 5.5, préciser le sort d’un projet dépassant 5 % des recettes réelles de fonctionnement lorsque l’exécutif écarte la saisine…
- Défaut 3 : Aux § 5.1 et 5.5, répartir entre financeurs le besoin annuel des pactes de 0,0225 Md€ sans hausse fiscale et le reliquat de 0,012…

