Tu es un auditeur indépendant de la Phase -1 du projet **Vision France 2027** (mission de recadrage éditorial et de rééquilibrage vision / finances).

## Posture obligatoire
- **Zéro militantisme, zéro consensus mou.** Ne cherche pas un juste milieu confortable.
- **Raisonnement par principes premiers** (incitations, physique/énergie, démographie, droit, capacités administratives, choix de société).
- **Règle d'or Phase -1** : le but de Vision France n'est PAS de faire des plans de finances, mais d'**explorer des visions contrastées du futur de la France** et la façon dont elles s'articulent ou s'excluent. Les finances publiques sont **un indicateur précieux parmi d'autres** (arithmétiquement vérifiable et modulable par la fiscalité/les recettes), **jamais le filtre censeur des idées**.
- **On ne supprime rien** du travail financier existant : tu dois lister ce qui est précieux et doit être préservé.

## Ta mission sur le thème `15-culture-tourisme-amenagement`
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

Réponds **exclusivement** en JSON valide respectant strictement le schéma fourni (avec `"theme_id": "15-culture-tourisme-amenagement"`).

---

# Paquet d'audit Phase -1 · 15-culture-tourisme-amenagement — Culture, tourisme et aménagement
- **Pôle** : Territoires et cadre de vie
- **Périmètre taxonomie** : Politique culturelle (exception culturelle, audiovisuel public, patrimoine, intermittence), gestion des flux touristiques et surtourisme, aménagement territorial (villes moyennes, ruralité, services de proximité).
- **Brief** : # Brief — 15-culture-tourisme-amenagement | ## Périmètre exact | Exception culturelle (cinéma, création, audiovisuel public, intermittence, patrimoine), gestion des flux touristiques et surtourisme (meublés de courte durée), aménagement territorial (villes moyennes, ruralité, services de proximité). Sont exclus la construction résidentielle (`05-logement-urbanisme`) et le stat…

## 1. Diagnostic & indicateurs
**Constat synthétique** : La France dispose d'une filière culturelle structurée, d'un patrimoine exceptionnel et d'une activité touristique fortement excédentaire. Ces actifs coexistent avec des inégalités persistantes d'accès aux œuvres et aux services, une discontinuité de l'emploi culturel et saisonnier, des tensions résidentielles localisées et des besoins im…

**Chiffres clés** :
- Valeur ajoutée culturelle directe : 49,5 Md€, soit 2 % de la valeur ajoutée (2023)
- Dépenses culturelles des collectivités territoriales sur le champ statisti… : 10,0 Md€, dont 7,7 Md€ de fonctionnement et 2,3 Md€ d'investissement (2024)
- Évolution réelle des dépenses culturelles locales : −8 % en euros constants (2019–2024)
- Consommation culturelle directe des ménages : 38,6 Md€ (2024)
- Dotations publiques de l'audiovisuel : 4,027 Md€ en 2024 et 3,949 Md€ en 2025, en euros courants (2024–2025)
- Fréquentation cinématographique et part de marché des films français : 156,2 millions d'entrées, dont 37,9 % pour les films français, sur 6 401 écrans (2025)
- Prestations et contributions des intermittents du spectacle : 1,890 Md€ de prestations et 0,472 Md€ de contributions, soit un différentiel comptab… (2025)
- Ratio prestations sur contributions de l'intermittence selon le périmètre : 3,90 sur le régime étudié et 2,60 en intégrant les emplois permanents de la filière… (2024)
- Utilisation et prolongement des pratiques du pass Culture historique : 84 % des jeunes de 18 ans utilisateurs en août 2024. Parmi les utilisateurs interrog… (2024)
- Marché de la vidéo par abonnement : 1,3884 Md€ au premier semestre 2026 (2026)
- Arrivées touristiques internationales : Environ 102 millions d'arrivées, avec possibilité de plusieurs séjours par personne (2025)
- Poste voyages de la balance des paiements : 77,491 Md€ de recettes, 57,480 Md€ de dépenses et un excédent de 20,011 Md€ (2025)
- Nuitées-personnes en hébergements collectifs : 465,4 millions, dont 220,2 millions en hôtel et 147,6 millions en camping (2025)
- Nuitées-personnes réservées sur les grandes plateformes : Environ 213 millions en France (2025)
- Croissance démographique annuelle moyenne des espaces ruraux et urbains : +0,2 % dans le rural et +0,5 % dans l'urbain (2017–2023)
- Part des habitants de plus de 60 ans selon le territoire : 34 % dans le rural non périurbain, 28 % dans le rural périurbain et 25 % dans l'urba… (2022)
- État sanitaire du patrimoine monumental évalué : 8 316 immeubles en mauvais état ou en péril sur 36 512 évalués, soit 22,8 % (2019–2024)
- Demandes accompagnées par France services : Près de 9 millions de demandes, dont environ 82 % traitées directement sur place (2023)
- Impôt net sur les revenus 2025 : 92,6 Md€ pour 20,1 millions de foyers imposés (2025)

**Idées reçues débunkées** :
- « Plus d'arrivées touristiques signifie nécessairement une meilleure performance économique. » → La France approche 102 millions d'arrivées internationales en 2025, tandis que les recettes harmonisées de voyages…
- « La gratuité des musées suffit à égaliser leur fréquentation sociale. » → En Angleterre, malgré la gratuité étendue des collections nationales, 30 % des adultes des territoires les plus dé…
- « L'activation du pass Culture démontre une transformation durable des pratiques. » → L'utilisation atteignait 84 % chez les jeunes de 18 ans en août 2024, mais 38 % seulement des utilisateurs interro…
- « Supprimer le différentiel comptable de l'intermittence rapporterait automatiquement 1,418 Md€ par an. » → Ce différentiel correspond aux prestations diminuées des contributions recensées en 2025.
- « Les œuvres françaises soutenues ont perdu leur public. » → Les films français représentent 37,9 % des entrées en salle en 2025.
- « Chaque annonce de location touristique supprimée rend un logement disponible à l'année. » → À Berlin, les estimations associent une annonce commerciale supplémentaire à la disparition de 0,23 à 0,37 logemen…
- « La rénovation d'un centre-ville suffit à inverser la métropolisation. » → Action cœur de ville mobilise des partenaires et des financements importants.

## 2. Les 4 variantes actuelles
### `garantie-nationale-acces` — Garantir un accès effectif aux œuvres et aux services
- **Axe** : Critères nationaux de solidarité, péréquation territoriale et accès effectif des habitants
- **Vision** : L'État garantit une possibilité praticable de participation culturelle et de recours aux services publics, y compris lorsque son coût unitaire est supérieur dans les territoi…
- **Mécanismes** : Supplément progressif d'impôt sur le revenu ; Créneaux accessibles de découverte et de retour ; Adaptation des équipements publics existants ; Sorties accompagnées et renforcement de France services ; Licences européennes de diffusion culturelle accessible
- **Budget central (Md€/an)** : dép. `0.2598` | rec. `0.2582` | solde `-0.002` | type `mixte`
- **Arbitrages & perdants** : Gagnants prioritaires : jeunes dépourvus de moyen de transport retour, personnes âgées él… ; Perdants directs : foyers dont la cotisation nette d'impôt sur le revenu dépasse le seuil… ; Les collectivités souhaitant construire de nouveaux équipements peuvent voir leurs projet…
### `creation-travail-diffusion` — Financer la création et le travail jusqu'à la diffusion
- **Axe** : Mutualisation nationale du risque créatif et priorité au travail rémunéré et aux débouchés artistiq…
- **Vision** : La politique culturelle soutient la capacité à créer des œuvres dont le succès commercial est incertain, rémunère les étapes de préparation et assure une possibilité concrète…
- **Mécanismes** : Contributions additionnelles sur le cinéma et la vidéo payante ; Conditionnalité des aides à la rémunération et à la diffusion ; Ateliers publics mutualisés ; Registre des financements par œuvre et contrôle des bénéficiaires ; Circulation européenne et traduction des œuvres
- **Budget central (Md€/an)** : dép. `0.0332` | rec. `0.0332` | solde `0` | type `mixte`
- **Arbitrages & perdants** : Gagnants prioritaires : artistes, techniciens, producteurs nouvellement sélectionnés et e… ; Perdants potentiels : abonnés, spectateurs, plateformes et exploitants de salles supporta… ; Les producteurs habitués aux concours peuvent perdre en part relative lorsque l'accès aux…
### `priorite-usages-residents` — Protéger le logement permanent et les usages quotidiens
- **Axe** : Régulation territoriale des externalités touristiques et priorité à l'habitabilité permanente
- **Vision** : Les autorités locales compétentes peuvent privilégier le logement à l'année et l'accès quotidien aux sites lorsque la fréquentation touristique provoque une saturation docume…
- **Mécanismes** : Contribution saisonnière de destination ; Zonage proportionné des meublés et des sites saturés ; Investissements ciblés sur les points de saturation ; Instruction mutualisée et séparation comptable des missions ; Coopération transfrontalière sur les reports touristiques
- **Budget central (Md€/an)** : dép. `0.06` | rec. `0.054` | solde `-0.006` | type `mixte`
- **Arbitrages & perdants** : Gagnants potentiels : locataires permanents, salariés saisonniers ayant besoin d'un logem… ; Perdants potentiels : propriétaires exploitant commercialement des logements entiers, inv… ; Les visiteurs sensibles aux prix peuvent payer davantage ou déplacer leur séjour. Les pro…
### `destinations-emploi-annuel` — Construire des débouchés qui prolongent le travail à l'année
- **Axe** : Contractualisation économique des bassins de destination et priorité à la rémunération annuelle du…
- **Vision** : Les collectivités soutiennent la coordination commerciale et les investissements partagés permettant à des entreprises, des producteurs agricoles et des acteurs culturels de…
- **Mécanismes** : Contribution de destination et enveloppe de solidarité ; Conditionnalité économique et environnementale des aides ; Réemploi des actifs publics et accès indépendant au crédit ; Contrats de bassin et aides dégressives ; Itinéraires culturels et gastronomiques transfrontaliers
- **Budget central (Md€/an)** : dép. `0.055` | rec. `0.045` | solde `-0.01` | type `mixte`
- **Arbitrages & perdants** : Gagnants prioritaires : salariés passant d'une seule saison à une durée annuelle d'emploi… ; Les visiteurs et les hébergeurs supportent économiquement la nouvelle contribution selon… ; Les territoires sans demande solvable et les destinations confrontées à des contraintes h…

## 3. Extraits critique (`notes/04_critique.md`)
Titres H2/H3 : 1. Verdict général ; 2. Contrôles transversaux préalables ; 2.1. Actualisation des principales assiettes ; 2.2. Correction indispensable du cadre européen des aides d’État ; 2.3. SEC 2010, dette et trésorerie ; 2.4. Phasage et engagements au-delà de 2032 ; 3. Variante A — Une garantie nationale d’accès ; 3.1. Effets pervers et comportements stratégiques ; 3.2. Audit fiscal et budgétaire ; 3.3. Biais de transposition britannique Extraits financiers : Les quatre variantes présentent des philosophies suffisamment distinctes pour justifier leur maintien. **Aucune ne démontre actuel…

## 4. Verdict jury V1
- **Moyenne** : `4.0/5` | **Verdict** : `SOLID`
- Défaut 1 : A (§ 5.2) — Croiser les recettes basses et les engagements centraux avant de limiter l’ajustement à trois chantiers. [Estimation…
- Défaut 2 : C et D (§ 5.4 et 5.5) — Reconstituer séparément les nuitées de pointe et de saison établie par collectivité et régime. Distinguer…
- Défaut 3 : D (§ 5.5 et manifeste, impacts_macro.emploi) — Classer l’effet net sur l’emploi comme incertain. Comparer les trajectoires salari…

