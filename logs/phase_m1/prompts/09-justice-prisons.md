Tu es un auditeur indépendant de la Phase -1 du projet **Vision France 2027** (mission de recadrage éditorial et de rééquilibrage vision / finances).

## Posture obligatoire
- **Zéro militantisme, zéro consensus mou.** Ne cherche pas un juste milieu confortable.
- **Raisonnement par principes premiers** (incitations, physique/énergie, démographie, droit, capacités administratives, choix de société).
- **Règle d'or Phase -1** : le but de Vision France n'est PAS de faire des plans de finances, mais d'**explorer des visions contrastées du futur de la France** et la façon dont elles s'articulent ou s'excluent. Les finances publiques sont **un indicateur précieux parmi d'autres** (arithmétiquement vérifiable et modulable par la fiscalité/les recettes), **jamais le filtre censeur des idées**.
- **On ne supprime rien** du travail financier existant : tu dois lister ce qui est précieux et doit être préservé.

## Ta mission sur le thème `09-justice-prisons`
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

Réponds **exclusivement** en JSON valide respectant strictement le schéma fourni (avec `"theme_id": "09-justice-prisons"`).

---

# Paquet d'audit Phase -1 · 09-justice-prisons — Justice et prisons
- **Pôle** : Regalien et affaires etrangeres
- **Périmètre taxonomie** : Justice civile, pénale et administrative, délais et moyens humains, politique pénale et peines, prisons et alternatives à l'incarcération, prévention de la récidive, justice des mineurs, indépendance du parquet.
- **Brief** : # Brief — 09-justice-prisons | ## Périmètre exact | Juridictions civiles, pénales et administratives, délais et effectifs, politique pénale et peines, prisons et alternatives, prévention de la récidive, justice des mineurs, indépendance du parquet. Sont exclus la police (`10-securite-maintien-ordre`) et le statut légal des drogues (`11-drogues-addictions`). | ## Questions de r…

## 1. Diagnostic & indicateurs
**Constat synthétique** : La justice française cumule trois contraintes structurelles : une accumulation des affaires civiles et administratives, une capacité opérationnelle limitée par les complémentarités entre métiers judiciaires et une saturation majeure des établissements pénitentiaires. En novembre 2026, 91 511 détenus occupent 63 434 places opérationnelles…

**Chiffres clés** :
- Crédits de paiement initiaux de la mission Justice, pensions comprises : 12,7 Md€ courants (2025)
- Crédits de paiement initiaux du Conseil d'État et des autres juridictions… : 599 M€ courants (2025)
- Écart entre plafond et consommation d'emplois de la mission Justice : 2 543 ETPT (2025)
- Juges professionnels pour 100 000 habitants : 11,8 (2025)
- Procureurs pour 100 000 habitants : 3,4 (2025)
- Affaires civiles nouvelles et terminées devant les tribunaux judiciaires,… : 1 435 889 nouvelles et 1 380 333 terminées, soit un écart brut de 55 556 affaires (2024)
- Stock d'affaires civiles devant les tribunaux judiciaires : Environ 1 076 500 affaires (Fin 2024)
- Durée moyenne des affaires civiles terminées devant les tribunaux judiciai… : 7,9 mois (2024)
- Durée moyenne en appel civil : 13,5 mois (2025)
- Affaires enregistrées et jugées devant les tribunaux administratifs : 334 706 enregistrées et 283 136 jugées, soit un écart de 51 570 affaires (2025)
- Durée moyenne devant les tribunaux administratifs : 9 mois et 19 jours (2025)
- Mise à exécution des peines correctionnelles fermes des majeurs, cohortes… : 57 % immédiatement et 79 % dans l'année (2024)
- Mise à exécution immédiate des peines fermes de six mois ou moins : 45 % (2024)
- Détenus hébergés et places pénitentiaires opérationnelles : 91 511 détenus pour 63 434 places (2026-11-01)
- Densité carcérale nationale et densité dans les maisons d'arrêt et quartie… : 144,3 % et 179,5 % (2026-11-01)
- Détenus en surnombre dans les structures surchargées et places libres aill… : 29 656 détenus en surnombre et 1 579 places libres (2026-11-01)
- Matelas au sol en détention : 9 297 (2026-11-01)
- Prévenus parmi les personnes détenues : 24 853 (2026-11-01)
- Personnes écrouées en détention à domicile sous surveillance électronique : 16 778 (2026-11-01)
- Nouvelle infraction à un an selon le protocole de suivi au casier des sort… : 34,2 % (Cohorte des sortants de 2021)
- Bénéficiaires et dépense effective de l'aide juridictionnelle : Environ 718 200 bénéficiaires et 704 M€ courants (2025)
- Mineurs détenus : 811 (2026-11-01)

**Idées reçues débunkées** :
- « La justice est lente parce que ses moyens diminuent. » → Les crédits initiaux de la mission augmentent nominalement de 12,2 à 12,7 Md€ entre 2024 et 2025, tandis que des p…
- « La densité carcérale mesure directement la sévérité des juges. » → La densité dépend également des durées de séjour, de la détention provisoire, des sorties et des places effectivem…
- « La majorité des peines fermes ne sont jamais exécutées. » → Sur le périmètre correctionnel adulte suivi, 79 % des peines sont mises à exécution dans l'année et 90 % à cinq an…
- « Une peine de prison plus longue prévient toujours davantage la récidive. » → Une méta-analyse de 116 études situe l'effet moyen des sanctions carcérales sur la récidive près de zéro ou légère…
- « Chaque bracelet électronique supplémentaire économise une place de prison. » → La substitution dépend de la peine qui aurait été exécutée autrement.
- « La justice des mineurs laisse systématiquement les faits graves sans réponse. » → La justice spécialisée recourt effectivement aux mesures coercitives et à la détention.
- « Le ministre de la Justice peut ordonner au parquet d'abandonner une affaire particulière. » → L'article 30 du Code de procédure pénale interdit les instructions individuelles depuis 2013.

## 2. Les 4 variantes actuelles
### `execution-penale` — Exécuter les décisions pénales et garantir des places utilisables
- **Axe** : Programmation nationale des capacités judiciaires et pénitentiaires
- **Vision** : Donner la priorité à l'exécution effective et rapide des décisions pénales, dans la modalité déterminée par le juge. Financer des équipes complètes, renforcer les notificatio…
- **Mécanismes** : Équipes d'audience et dossiers en détention provisoire ; Renforcement des bureaux d'exécution des peines ; Extensions pénitentiaires nettes ; Financement de l'exploitation des places supplémentaires ; Formation qualifiante en détention avec relais extérieur
- **Budget central (Md€/an)** : dép. `0.411` | rec. `0` | solde `-0.411` | type `mixte`
- **Arbitrages & perdants** : Gagnants prioritaires : victimes et parties attendant une notification ou une mise à exéc… ; Perdants : condamnés soumis plus rapidement à leurs obligations, juridictions civiles con… ; Le risque politique majeur est d'accélérer les entrées en détention alors que les nouvell…
### `courtes-peines-milieu-ouvert` — Présenter au juge une sanction immédiatement réalisable
- **Axe** : Programmation nationale d'alternatives opérationnelles aux courtes incarcérations
- **Vision** : Rendre disponibles au moment du jugement des sanctions en milieu ouvert effectivement exécutables, notamment pour les personnes dont le logement ou les horaires constituent u…
- **Mécanismes** : Enquête contradictoire de faisabilité ; Référent public et permanence SPIP ; Achat de capacité de tutorat TIG ; Location des dispositifs de surveillance électronique ; Hébergement temporaire compatible avec la sanction
- **Budget central (Md€/an)** : dép. `0.108` | rec. `0` | solde `-0.108` | type `fonctionnement`
- **Arbitrages & perdants** : Gagnants : condamnés dont l'activité, les liens familiaux ou le logement peuvent être pré… ; Perdants potentiels : cohabitants soumis à des contraintes quotidiennes, victimes exposée… ; Le risque politique assumé est celui d'une infraction grave commise pendant une mesure en…
### `stocks-anciens-acces-local` — Traiter les affaires anciennes en préservant le recours de proximité
- **Axe** : Spécialisation territorialisée des capacités de jugement et garantie matérielle d'accès au droit
- **Vision** : Concentrer les moyens supplémentaires sur les stocks civils et administratifs anciens dont l'attente compromet des droits ou des décisions économiques. Confier aux ressorts l…
- **Mécanismes** : Équipes spécialisées sur des stocks sélectionnés ; Guichets physiques de proximité ; Audiences judiciaires foraines et permanences administratives ; Aide au déplacement sous condition de ressources ; Mesure territoriale de l'accès et comparaison des résultats
- **Budget central (Md€/an)** : dép. `0.054` | rec. `0` | solde `-0.054` | type `mixte`
- **Arbitrages & perdants** : Gagnants : familles, entreprises et requérants administratifs dont les dossiers anciens a… ; Perdants : petits barreaux, personnels et territoires perdant une activité juridictionnel… ; Le risque politique réside dans une réduction de l'accès au juge dans les territoires élo…
### `continuite-educative-sortie` — Assurer la continuité éducative et le relais après la détention
- **Axe** : Responsabilité territoriale des parcours individualisés et prévention des ruptures
- **Vision** : Concentrer les moyens sur les transitions où la responsabilité institutionnelle change et où les personnes risquent de perdre leur accès à l'éducation, à l'emploi, aux soins…
- **Mécanismes** : Référents publics de continuité ; Accueil éducatif intensif individualisé ; Qualification commencée en détention et poursuivie après libérat… ; Aide individuelle complémentaire de transition ; Permanences indépendantes d'accueil des victimes
- **Budget central (Md€/an)** : dép. `0.084` | rec. `0` | solde `-0.084` | type `mixte`
- **Arbitrages & perdants** : Gagnants : mineurs déscolarisés ou risquant une rupture éducative, adultes libérés sans r… ; Perdants potentiels : territoires dépourvus de structures disponibles lors du premier dép… ; La variante concentre les moyens sur des cohortes plafonnées et renonce à une généralisat…

## 3. Extraits critique (`notes/04_critique.md`)
Titres H2/H3 : 1. Verdict général ; 2. Contrôles transversaux préalables ; 2.1. La référence budgétaire doit intégrer les recrutements déjà engagés ; 2.2. Assiettes sociales et coût complet des emplois ; 2.3. SEC 2010, crédits budgétaires et besoin de financement ; 2.4. Commande publique, aides d'État et libre prestation ; 2.5. Le parquet reste un arbitrage constitutionnel distinct ; 3. Variante A — Exécuter les décisions pénales ; 3.1. Effets pervers et comportements stratégiques ; 3.2. Audit immobilier et budgétaire Extraits financiers : Les quatre variantes présentent des philosophies défe…

## 4. Verdict jury V1
- **Moyenne** : `4.2/5` | **Verdict** : `SOLID`
- Défaut 1 : A, §§5.2 et 6.1. Distinguer les 1 800 ETPT moyens de 2032 des postes à pourvoir dès la dernière ouverture. Avec les coûts retenus…
- Défaut 2 : B, §5.3 et critique 04, §§4.1–4.2. Relier par ressort les 30 000 enquêtes, les sanctions déjà aménagées et les besoins réels de l…
- Défaut 3 : Manifeste, impacts_macro.croissance_pib de B, C et D. Coder la tendance comme incertaine tant que les gains locaux d’emploi ou de…

