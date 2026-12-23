# Audit de qualité · Vision France

Contrôle du 2026-12-23 · 18 dossiers · 72 variantes · moyenne de 4,1/5.

Solide — 18 · À renforcer — 0 · À refaire — 0

## Financement global · Avant / Après

Le verdict passe de **A_RENFORCER** dans la [revue du commit `4caaa7a`](instantane-audit/financement-4caaa7a.json) à **SOLID** dans la [revue indépendante](jury/global.json). Il évalue la démonstration du financement. L’adoption des barèmes et le placement de la dette restent des hypothèses.

**[Estimation ordre de grandeur]** Les six colonnes chiffrées sont en Md€ 2026 pour 2032. Avant, H était le redressement demandé pour atteindre une cible. Après, le rendement national direct finance le besoin primaire des secteurs et laisse une marge. Le gain de solde compare au témoin après activité et intérêts. L’écart à la cible antérieure est recalculé dans le modèle civil.

| Choix | H avant | Besoin après | Rendement après | Marge directe | Gain de solde | Écart à la cible |
|---|---:|---:|---:|---:|---:|---:|
| P1 | 111,24 | 14,54 | 62,43 | 47,89 | 35,22 | 100,72 |
| P2 | 133,32 | 9,75 | 60,56 | 50,81 | 39,55 | 122,32 |
| P3 | 115,36 | 11,88 | 61,55 | 49,67 | 40,10 | 102,51 |
| P4 | 121,17 | 9,32 | 58,33 | 49,01 | 38,12 | 110,97 |

En % du PIB. L’ancienne dette cible incorporait l’effort intégral. La dette simulée après révision comprend le déficit effectivement calculé et les opérations hors solde. Les colonnes de taux portent sur la dette en 2032.

| Choix | Dette cible avant | Dette sans H avant | Déficit 2029 après | Déficit 2032 après | Dette centrale après | +50 pb | +100 pb |
|---|---:|---:|---:|---:|---:|---:|---:|
| P1 | 120,14 | 133,62 | 5,21 | 5,96 | 132,25 | 133,41 | 134,60 |
| P2 | 117,39 | 133,04 | 5,27 | 5,82 | 131,67 | 132,83 | 134,01 |
| P3 | 119,20 | 133,03 | 5,12 | 5,80 | 131,26 | 132,41 | 133,59 |
| P4 | 118,44 | 133,03 | 5,15 | 5,87 | 131,38 | 132,54 | 133,71 |

Les quatre programmes dépassent le seuil de 3 % en 2029. Les [comptes](coherence-budgetaire.md) quantifient l’écart européen, les conditions d’emprunt et la décision à prendre en cas de refus. Aucun scénario ne stabilise la dette au terme du calcul.

Le [registre](registre-financement.md) rapproche les 72 choix des manifestes et classe 105 conditions, dont 32 critiques en an 1, 54 structurelles en années 2 et 3 et 19 d’accompagnement. Toutes restent suspensives. Les [quatre programmes](scenarios-globaux.md) détaillent le calendrier, les perdants et les replis.

## Contrôle HTTP des publications actives

Les mesures avant et après portent sur les ressources distinctes hors fragments. Les thèmes et la synthèse partagent 42 ressources. Le total dédupliqué les compte une seule fois. La mesure précédente couvrait les thèmes. Aucune valeur globale rétrospective n’a été imputée.

| État et corpus | URL | 2xx/3xx | Part | 401/403/429 | Dont 403 | 404 | 410 | DNS | Autres |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Avant · thèmes (4caaa7a) | 1379 | 1078 | 78,2 % | 245 | 245 | 0 | 0 | 0 | 56 |
| Après · thèmes | 1379 | 1082 | 78,5 % | 246 | 246 | 0 | 0 | 0 | 51 |
| Après · synthèse | 137 | 111 | 81,0 % | 15 | 15 | 0 | 0 | 0 | 11 |
| Après · ensemble | 1474 | 1154 | 78,3 % | 259 | 259 | 0 | 0 | 0 | 61 |

Le calcul parcourt les dossiers et les manifestes, puis les pièces actives de la synthèse et l’avis global. Il exclut les anciennes cibles des archives et les comptes rendus du contrôle. Le [relevé complet](audit-deterministe.json) donne la méthode, la réponse initiale et les pièces citant chaque ressource de synthèse. Les erreurs techniques ne sont pas classées en liens morts.

Ensemble dédupliqué · 2xx 1098 · 3xx 56 · acces_bloque 259 · connexion 27 · erreur_http 2 · timeout 23 · tls 9.

Aucune erreur 404, 410 ou DNS observée dans la synthèse.

Les axes sont notés indépendamment. Moyennes sur cinq pour les 18 dossiers.

Rigueur 4,0 · Différenciation 4,5 · Transposition 4,0 · Traitement des objections 4,4 · Chiffrage 3,6

## Ordre de reprise

Les notes mesurent la solidité de l’argumentation. Elles ne départagent pas les choix politiques. À moyenne égale, les numéros des thèmes fixent l’ordre de lecture.

| Thème | Rigueur | Différenciation | Transposition | Critique | Chiffrage | Moyenne /5 | Verdict | 2xx/3xx | Accès limité | 404/410/DNS | Autres |
|---|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|---:|
| 03 · Défense et armées | 4 | 5 | 4 | 4 | 3 | 4,0 | Solide | 81,4 % | 13 | 0 | 3 |
| 04 · Transports et mobilités | 4 | 5 | 4 | 4 | 3 | 4,0 | Solide | 65,7 % | 28 | 0 | 6 |
| 06 · Travail et retraites | 4 | 5 | 4 | 4 | 3 | 4,0 | Solide | 65,0 % | 27 | 0 | 14 |
| 07 · Éducation et recherche | 4 | 5 | 4 | 4 | 3 | 4,0 | Solide | 64,9 % | 26 | 0 | 1 |
| 08 · Santé et autonomie | 4 | 4 | 4 | 5 | 3 | 4,0 | Solide | 76,2 % | 14 | 0 | 5 |
| 12 · Fiscalité et finances publiques | 4 | 4 | 4 | 5 | 3 | 4,0 | Solide | 86,1 % | 6 | 0 | 4 |
| 13 · Agriculture et alimentation | 4 | 5 | 4 | 4 | 3 | 4,0 | Solide | 84,7 % | 8 | 0 | 3 |
| 14 · Numérique et intelligence artificielle | 4 | 4 | 4 | 4 | 4 | 4,0 | Solide | 94,8 % | 3 | 0 | 1 |
| 15 · Culture, tourisme et aménagement | 4 | 4 | 4 | 5 | 3 | 4,0 | Solide | 86,4 % | 10 | 0 | 1 |
| 16 · Institutions et décentralisation | 4 | 4 | 4 | 4 | 4 | 4,0 | Solide | 81,2 % | 10 | 0 | 2 |
| 17 · Immigration et intégration | 4 | 4 | 4 | 4 | 4 | 4,0 | Solide | 79,4 % | 9 | 0 | 4 |
| 01 · Énergie et climat | 4 | 5 | 4 | 4 | 4 | 4,2 | Solide | 87,1 % | 13 | 0 | 0 |
| 02 · Industrie et souveraineté économique | 4 | 5 | 4 | 4 | 4 | 4,2 | Solide | 98,5 % | 1 | 0 | 0 |
| 05 · Logement et urbanisme | 4 | 4 | 4 | 5 | 4 | 4,2 | Solide | 76,8 % | 18 | 0 | 1 |
| 09 · Justice et prisons | 4 | 4 | 4 | 5 | 4 | 4,2 | Solide | 70,1 % | 16 | 0 | 4 |
| 10 · Sécurité et maintien de l'ordre | 4 | 5 | 4 | 4 | 4 | 4,2 | Solide | 75,0 % | 17 | 0 | 2 |
| 18 · Europe et politique étrangère | 4 | 4 | 4 | 5 | 4 | 4,2 | Solide | 78,3 % | 18 | 0 | 0 |
| 11 · Drogues et addictions | 4 | 5 | 4 | 5 | 4 | 4,4 | Solide | 82,4 % | 12 | 0 | 0 |

## Avant / Après par thème

La référence du 2026-12-22 est le [bilan V1](instantane-audit/bilan-v1.json) du commit `82928c8`. Neuf thèmes ont fait l’objet d’une nouvelle lecture. Sur les neuf thèmes déjà solides, seuls les liens morts pouvaient être remplacés. Les [URL écartées par thème](instantane-audit/liens-v1.md) conservent le diagnostic d’origine.

| Thème | Note avant | Note après | Verdict avant | Verdict après | Morts avant | Morts après | 2xx/3xx avant | 2xx/3xx après |
|---|---:|---:|---|---|---:|---:|---:|---:|
| 05 · Logement et urbanisme | 3,0 | 4,2 | À renforcer | Solide | 7 | 0 | 73,7 % | 76,8 % |
| 11 · Drogues et addictions | 3,0 | 4,4 | À renforcer | Solide | 13 | 0 | 72,0 % | 82,4 % |
| 02 · Industrie et souveraineté économique | 3,4 | 4,2 | À renforcer | Solide | 0 | 0 | 85,9 % | 98,5 % |
| 03 · Défense et armées | 3,4 | 4,0 | À renforcer | Solide | 0 | 0 | 76,7 % | 81,4 % |
| 06 · Travail et retraites | 3,6 | 4,0 | À renforcer | Solide | 0 | 0 | 61,5 % | 65,0 % |
| 18 · Europe et politique étrangère | 3,6 | 4,2 | À renforcer | Solide | 0 | 0 | 73,1 % | 78,3 % |
| 01 · Énergie et climat | 3,8 | 4,2 | À renforcer | Solide | 0 | 0 | 83,5 % | 87,1 % |
| 07 · Éducation et recherche | 3,8 | 4,0 | À renforcer | Solide | 2 | 0 | 49,4 % | 64,9 % |
| 08 · Santé et autonomie | 3,8 | 4,0 | À renforcer | Solide | 1 | 0 | 63,5 % | 76,2 % |
| 04 · Transports et mobilités | 4,0 | 4,0 | Solide | Solide | 1 | 0 | 64,6 % | 65,7 % |
| 12 · Fiscalité et finances publiques | 4,0 | 4,0 | Solide | Solide | 0 | 0 | 68,1 % | 86,1 % |
| 13 · Agriculture et alimentation | 4,0 | 4,0 | Solide | Solide | 1 | 0 | 77,8 % | 84,7 % |
| 14 · Numérique et intelligence artificielle | 4,0 | 4,0 | Solide | Solide | 1 | 0 | 85,7 % | 94,8 % |
| 15 · Culture, tourisme et aménagement | 4,0 | 4,0 | Solide | Solide | 0 | 0 | 81,5 % | 86,4 % |
| 16 · Institutions et décentralisation | 4,0 | 4,0 | Solide | Solide | 1 | 0 | 70,3 % | 81,2 % |
| 17 · Immigration et intégration | 4,0 | 4,0 | Solide | Solide | 1 | 0 | 74,6 % | 79,4 % |
| 09 · Justice et prisons | 4,2 | 4,2 | Solide | Solide | 0 | 0 | 65,7 % | 70,1 % |
| 10 · Sécurité et maintien de l'ordre | 4,2 | 4,2 | Solide | Solide | 1 | 0 | 64,5 % | 75,0 % |

Les deux mesures portent sur 1291 puis 1379 ressources distinctes. Les changements de sources et les réponses variables des serveurs modifient les taux. Un lien mort est une réponse 404 ou 410 ou un échec DNS observé.

| Ressources distinctes | Avant | Après |
|---|---:|---:|
| 2xx/3xx | 910 (70,5 %) | 1082 (78,5 %) |
| 403 | 262 (20,3 %) | 246 (17,8 %) |
| 404 | 27 (2,1 %) | 0 (0,0 %) |
| 410 | 0 (0,0 %) | 0 (0,0 %) |
| DNS | 2 (0,2 %) | 0 (0,0 %) |
| Autres incidents | 90 (7,0 %) | 51 (3,7 %) |
| **Total** | **1291** | **1379** |

Le [contrôle complémentaire](controle-http-complementaire.md) détaille les changements de corpus et le second passage sur les redirections et les incidents. Les taux ci-dessus utilisent uniquement les relevés initiaux.

## Contrôle des liens des 18 thèmes

Sur 1 379 ressources distinctes, 1 330 ont renvoyé un code HTTP.

| Résultat | Ressources | Part du corpus |
|---|---:|---:|
| Réponse 2xx ou redirection 3xx | 1082 | 78,5 % |
| Accès limité (401, 403, 429) | 246 | 17,8 % |
| Introuvables (404, 410) ou DNS | 0 | 0,0 % |
| Autres erreurs ou contrôles sans réponse | 51 | 3,7 % |

HTTP 200 × 823 · HTTP 202 × 137 · HTTP 203 × 10 · HTTP 206 × 61 · HTTP 301 × 11 · HTTP 302 × 24 · HTTP 303 × 16 · HTTP 403 × 246 · HTTP 500 × 2.

Les refus d’accès peuvent provenir d’une protection contre les robots. Un délai dépassé, un échec TLS et une erreur serveur restent à vérifier. Une erreur DNS indique que le nom ne se résolvait pas lors du contrôle.

### Liens à remplacer par thème

Chaque URL apparaît une fois par thème concerné et une fois dans le total global. Les fragments de page sont ignorés.

Aucune erreur 404, 410 ou DNS observée.

## Méthode et limites

Chaque juré a examiné séparément le dossier, le manifeste et la quatrième note de critique. La moyenne arithmétique donne le même poids aux cinq axes. Un axe à 1 ou moins ou une moyenne sous 2,5 impose une refonte. Une moyenne d’au moins 4 sans note inférieure à 3 donne le verdict solide. Les autres dossiers sont à renforcer. Un avis retenu par thème et par état, sans mesure d’accord entre jurés. Le [protocole](../scripts/jury_editorial.md) précise les repères de notation.

Le contrôle `validate_manifests.py --strict-all` a accepté les 18 thèmes. 0 références structurées sans URL. Les sources uniques sont les URL des dossiers et des manifestes, dédupliquées hors fragment. Le taux rapporte les premières réponses HTTP 2xx et 3xx à toutes les ressources citées, échecs DNS et délais dépassés compris. Une redirection ne certifie ni la destination ni le contenu. Un refus d’accès ne prouve pas qu’une page a disparu. Le contrôle ne valide pas les affirmations.

Sur 1379 ressources sectorielles, 1330 réponses HTTP, dont 1082 en 2xx ou 3xx. 2xx 1031 · 3xx 51 · acces_bloque 246 · connexion 26 · erreur_http 2 · timeout 20 · tls 3.


## Cohérence des scénarios

Source publiée — `synthese`. La matrice recense 0 conflit(s) de sévérité bloquante et 105 dépendances bloquantes. Le contrôle structurel et arithmétique recalcule les budgets, applique les corrections et vérifie la compatibilité des dépendances. Il ne valide pas les hypothèses macroéconomiques. Une condition suspensive exige encore une action avant engagement.

| Méta-programme | Thèmes | Conflits bloquants | Conditions | Solde ajusté¹ |
|---|---:|---:|---:|---:|
| La République des capacités essentielles | 18 | 0 | 26 | -12,109675 |
| Libérer l'offre et assurer les transitions | 18 | 0 | 25 | -5,477264 |
| Le travail et les services à l'échelle du bassin de vie | 18 | 0 | 24 | -9,516875 |
| Habiter les territoires et préserver les ressources | 18 | 0 | 30 | -8,4243875 |

¹ Md€ constants 2026 par an à cinq ans. Central hors financement complémentaire. Le passage du solde SEC 2010 à la trésorerie est propre à chaque scénario.

### Les quatre portefeuilles couvrent leurs mesures nouvelles sous condition de vote

Le recalcul des 72 choix de _input_audit.json et de ventilation-programmes.json retrouve les trois bornes des dépenses et des recettes. Les corrections centrales de 0 / −7,770 / −0,326 / −0,180 Md€ affectent également les deux côtés du compte. Le registre de financement rapproche chaque annuité des flux civils. [Estimation ordre de grandeur] En 2032, les besoins de P1 à P4 atteignent 14,54 / 9,75 / 11,88 / 9,32 Md€ 2026. Les trois votes rapportent 62,43 / 60,56 / 61,55 / 58,33. Après retour de l’activité, le gain primaire sur le témoin reste de 30,95 / 34,68 / 34,79 / 32,74. Voir coherence-budgetaire.md §§ 1, 4, 13–14 et critique-finale.json, résolution B01.

La couverture reste conditionnelle. Dans scenarios-globaux.json, simulation.chemins.central, le solde primaire national 2032 demeure négatif de 33,71 à 38,04 Md€ courants. La trajectoire retire les anciennes cibles H. Aucune recette d’emprunt ni économie non identifiée ne les rétablit.

### Les assiettes nettes et les dépenses supprimées sont identifiables

Dans modele-macro.json, simulation.assiettes, les 98 lignes comprennent huit économies sectorielles. Une seule vaut davantage que zéro au centre. Le plafond de CIR commun aux filiales réduit les transferts de 0,470 Md€ sans second gain d’IS. La suppression du taux de 5 %, les APL, la rénovation, l’apprentissage et les conventions ou achats non démontrés rapportent zéro. Le CPO [A12, p. 108 et 143] confirme les deux repères de 470 et 569 M€. Les références [N02, N07, N04, N03] vérifient les points de départ de la CSG d’activité, de la TVA hors achats publics et de la sous-indexation. Voir registre-financement.md, P2.14–15, et coherence-budgetaire.md § 13.1.

La fraction de CSG recouvrée, les réactions déclaratives et la compensation des petites pensions restent hypothétiques. La juxtaposition des prélèvements sur les salaires, des effets sur l’IS et de la TVA exige des données individuelles. La répartition de la charge entre actifs, consommateurs et retraités relève d’un choix politique.

### Les trois décisions critiques de P2 ont des limites de dépense vérifiables

[Estimation ordre de grandeur] Dans scenarios-globaux.md § 2.5 et registre-financement.md, D003 réserve le portage à 5,8 % sans seconde charge primaire. En 2028, 84,000 + 55,377 + 7,301 − 88,290 = 58,388 M€ à financer, ou 80,461 M€ à six milliards de litres [A08, A09]. D034 inscrit 337,6 M€ de parcours et 51,2 M€ de perte d’IS en 2032, sans cotisation employeur comptée. À droits antérieurs nuls, la capacité passe de 80 000 à 73 391 puis 50 238 entrées selon le coût complet. D066 ne permet aucun dégrèvement de CFE en 2028, puis au plus 0,772737 − 0,650 = 0,122737 Md€ au centre et zéro en borne basse [B20, B21].

Les 8 milliards de litres, la durée de formation et le complément de 2 100 € sont à vérifier. Les déciles nets [A38] ne prouvent pas la tranche brute de 96,46 Md€. L’élasticité du tourisme entrant [B21] ne décrit pas toutes les nuitées. Le paiement préalable, les crédits du programme 103 [S25] et la CFE réellement due conditionnent les ouvertures.

### La réponse de l’activité distingue la TVA initiale des effets d’indexation

J’ai recalculé les cinq contributions à partir des variations annuelles de flux. Mésange [S13, § 4.1.5, p. 114] normalise le choc de TVA hors achats publics. [Estimation ordre de grandeur] Dans P2, 4,5 × 7,5 × 1,017 donne 34,32375 Md€ 2026 d’impulsion fiscale en 2032. Le rendement après interactions vaut 31,57785. La contribution de la TVA au PIB atteint −23,760 Md€. Avec tous les postes, le PIB s’écarte de −36,325 Md€ de la tendance et le retour fiscal vaut −16,128 à 44,4 % [S25]. L’autre convention donne −34,424 et −15,284. Voir coherence-budgetaire.md §§ 7.2–7.4 bis et simulation.sensibilite_tva_2032.

Mésange couvre tous les emplois taxables. Le CPO [N04, tableau 14] étudie trois points sur les ménages à moyen terme. Leur transposition à une hausse de 4,5 points du seul taux normal est incertaine. Les effets sur prix, salaires et bases nouvelles ne sont pas estimés conjointement. La sensibilité commune de ±25 % reste un test.

### La dette incorpore les flux financiers et les refinancements sans doubler les intérêts

Le contrôle de scripts/simulate_macro_trajectories.py et un second calcul indépendant retrouvent les vingt exercices centraux et les quarante exercices à +50 et +100 pb. [Estimation ordre de grandeur] En 2032, P1 garde 2,500 Md€ 2026 d’achats d’actifs et zéro dépôt civil après retrait des loyers P1.10. Dans P2, 0,503532 × (1,12726650 − 1,10516324) donne 0,011130 Md€ courants à emprunter malgré le volume stable de l’avance. Les cinq flux totalisent 0,567615. La dette de clôture égale la dette initiale moins le solde plus les ajustements. Les ratios 2032 de P1 à P4 sont de 132,25 / 131,67 / 131,26 / 131,38 % au centre, 133,41 / 132,83 / 132,41 / 132,54 % à +50 pb et 134,60 / 134,01 / 133,59 / 133,71 % à +100 pb. Voir coherence-budgetaire.md §§ 9 et 14 [N01, S02, S25].

La durée moyenne du reliquat, le demi-coupon et le taux marginal de 4,8 % reconduit sont conventionnels. Les tombées AFT [N01] ne décrivent pas tous les emprunteurs publics. Le besoin brut à moyen et long terme de 537,83 à 546,16 Md€ courants en 2032, hors renouvellement des BTF, suppose un marché accessible. Les garanties appelées ou les apports requalifiés imposeraient un nouveau calcul.

### Le test de coût maintient les engagements déjà liquidés

[Estimation ordre de grandeur] J’ai recomposé les vingt exercices du § 14.6 de coherence-budgetaire.md avec les barèmes nationaux bas, aucun produit ni économie sectoriels, les pertes déjà liquidées, +100 pb et 10 % de surcoût sur le fonctionnement et l’investissement avant économies. Le dividende sans collecte et l’avance associée disparaissent. Les marges directes minimales 2028–2032 restent positives à 6,258 / 6,708 / 10,428 / 12,863 Md€ 2026. La dette atteint 135,47 / 134,72 / 134,31 / 134,31 % du PIB. Le seul dépassement ajoute 0,224 / 0,117 / 0,261 / 0,123 Md€ courants d’intérêts en 2032. Voir scenarios-globaux.json, simulation.choc_combine et sans_produits_sectoriels.

Ce test ne fixe aucune borne maximale. Il suppose des volumes livrés constants et aucune impulsion réelle du surcoût. Il laisse hors champ un choc massif de garanties, une rupture de placement ou le rejet des trois barèmes. Sans ces votes, le déficit 2032 simulé au § 14.5 atteint 7,15 à 7,33 % du PIB.

### La tension européenne est chiffrée et appelle un arbitrage préalable

Les plafonds de progression de la dépense nette de 1,2 % en 2028 et 1,1 % en 2029 et l’échéance de correction figurent dans la recommandation [N11]. Le tableau 10.5 de la Commission [N13] confirme la base 2027 de 1 698,9 Md€ et le cumul projeté de −9,0. [Estimation ordre de grandeur] Le recalcul des écarts de coherence-budgetaire.md §§ 10.3–10.4 donne en 2029 des dépassements cumulés de 39,63 / 46,12 / 38,39 / 37,85 Md€ courants et des déficits de 5,21 / 5,27 / 5,12 / 5,15 % du PIB. Le dépassement subsiste en créditant les produits sectoriels.

L’exercice rapproche deux bases de dates différentes sans additionner leurs marges. La Commission conserve son propre compte de contrôle. Aucun accord n’est acquis. Un refus suspend les extensions facultatives et exige un collectif. L’arrêt des seuls projets ne garantit pas la correction. Les déficits de 2032 restent de 5,80 à 5,96 % du PIB au centre.

### Les 105 conditions sont traçables jusqu’à la décision de repli

Le croisement de _input_audit.json, matrice-dependances.json, modele-macro.json (simulation.priorites) et scenarios-globaux.json retrouve chaque identifiant une seule fois, avec la bonne variante cible, l’acte préalable et le repli. La répartition est de 26 / 25 / 24 / 30 conditions par programme, dont huit critiques chacun. Les 32 priorités initiales, 54 conditions structurelles et 19 contrôles d’accompagnement concordent avec registre-financement.md, « Ordre de décision ». Aucune des 21 paires en conflit ne figure ensemble dans une sélection.

Le contrôle porte sur les pièces actives et les sources primaires vérifiées par sondage. La présence d’une condition ne vaut ni capacité disponible, ni accord juridique, ni crédit ouvert. Les principales réserves concernent les assiettes communes, le placement de la dette et la décision européenne. Aucun défaut bloquant relevé pour la démonstration conditionnelle du financement.

## Défauts à traiter par thème

### 03 · Défense et armées — 4,0/5

14990 mots · 86 sources · 4/4 notes intermédiaires · [Justifications des cinq notes](jury/03-defense-armee.json)

1. Établir au § 5.1 une comparaison de marchés attribués couvrant des prestations de même ampleur que les lots militaires. Documenter les jours d’expertise, les droits et les surfaces pour justifier notamment les 10 M€ par marché de reprise en V1 et les 2 M€ par campagne en V2.
2. Vérifier dès la première cohorte de V3 les effectifs par profession, taille d’employeur, jours déjà consommés et accord signé. Recalculer les 375 000 journées et les 125 000 remplacements à partir de ces observations, compte tenu des 35,5 % de situations civiles inconnues au § 5.4.
3. Rapprocher chaque année les crédits ouverts et les charges d’entretien dues sur les actifs livrés. En V1, le parc de fin 2031 donne 2,6 × (0,60 × 3 % + 0,15 × 6,52 %) = 72,23 M€ d’entretien, contre 100 M€ si le phasage uniforme du § 5.1 s’applique à cette ligne. Préciser l’affectation des 27,77 M€ d’écart ou corriger la dépense SEC et le solde de l’année.

### 04 · Transports et mobilités — 4,0/5

9590 mots · 99 sources · 4/4 notes intermédiaires · [Justifications des cinq notes](jury/04-transports-mobilites.json)

1. V1 A4 et critique §8.1. Rapprocher sur un contrat régional la compensation brute, les péages supplémentaires reçus par SNCF Réseau, la maintenance et les loyers. Préciser dans quel cas ajouter les 0,400 Md€ ponctuels de rames et vérifier que les cars de substitution ne sont facturés qu’une fois.
2. V2 B1–B5. Tester un tronçon et un cordon pilotes avec comptages par catégorie, exclusions locales et hypothèses de détour distinctes. La facturation à blanc ne mesure pas à elle seule la réaction au prix. Prévoir un suivi après mise en paiement, un seuil public de suspension et un échéancier de trésorerie pour le démarrage.
3. V3 C1–C2 et critique C.5. Chiffrer par bassin les moyens du transport à la demande en plus des 2 250 conducteurs de cars. La critique estime déjà la charge à environ 5 700 équivalents temps plein avant les trajets d’approche. Fixer les destinations et créneaux garantis, le délai de secours et le coût par aller-retour réussi.

### 06 · Travail et retraites — 4,0/5

15599 mots · 117 sources · 4/4 notes intermédiaires · [Justifications des cinq notes](jury/06-travail-retraites.json)

1. V1, § 5.2 et critique A2.3. Apparier les mois de formation aux droits France Travail effectivement servis et publier la distribution des durées et des compléments. À recettes centrales, passer de 2 100 à 4 000 € par stagiaire fait basculer le solde de +0,0206 à −0,0098 Md€. Fixer le plafond d’admissions à partir du coût résiduel observé.
2. V2, § 5.3 et critique B2.1 à B2.2. Remplacer les clés conventionnelles de répartition par les effectifs uniques et dépassements par centile après appariement fiscal interrégimes. Vérifier le franchissement du seuil de 18,85 Md€ et simuler séparément le barème de repli au niveau du foyer.
3. V2, § 5.3, calendrier et cohortes. Chiffrer la sortie sans généralisation après 2031. Avec les entrées de janvier et les droits de trois ans retenus, il reste 24 000 équivalents année pleine à servir en 2032 puis 16 000 en 2033, soit 0,192 Md€ de prestations cumulées à 4 800 €, hors suivi et pertes sociales. Préciser les crédits et le devenir du prélèvement dans ce scénario.

### 07 · Éducation et recherche — 4,0/5

14848 mots · 77 sources · 4/4 notes intermédiaires · [Justifications des cinq notes](jury/07-education-recherche.json)

1. Réconcilier au § 5.2 et dans le manifeste V1 les crédits annualisés par rentrée et les dépenses en exercice civil. À titre de sensibilité, avec 12 des 32 semaines réalisées avant janvier et une gestion répartie au même prorata, le cumul conditionnel 2027–2032 serait de 2,8944 Md€ au lieu de 3,1823 Md€. Isoler le reliquat de la rentrée 2032 payable en 2033.
2. Établir pour A1 un plan de recrutement par bassin à partir des créneaux compatibles et des intervenants habilités disponibles. Chiffrer une montée en charge réalisable entre les 503 contrats complémentaires de 2031 et les 11 006 visés en 2032, puis retenir cette capacité pour le scénario d’exécution.
3. Tester conjointement en V4 le recours au soutien et les engagements d’admission du privé. Les bassins fictifs du § 5.5 comptent 229 730 boursiers. Une participation de 80 % limiterait déjà la demande à 183 784 élèves avant contraintes locales. Recalculer D2 et l’indice de mixité à partir de demandes observées et de places conventionnées par option, en conservant le scénario de retrait.

### 08 · Santé et autonomie — 4,0/5

14711 mots · 80 sources · 4/4 notes intermédiaires · [Justifications des cinq notes](jury/08-sante-autonomie.json)

1. Définir en B1 les cohortes ou dates d’ouverture du droit national et aligner la prévision de TSA sur les renouvellements effectifs des contrats. Si toutes les consultations visées étaient couvertes dès 2028 aux volumes centraux, le seul B1 coûterait 1,068 Md€ de plus que la tranche de 20 % prévue, avant correction de TSA.
2. Réconcilier l’assiette du §5.1 avec les rémunérations réellement assujetties et estimer la déductibilité par catégorie d’employeur. En V3, à incidence centrale, une assiette inférieure à 752,074 Md€ suffit à effacer la marge. Publier le taux requis et le besoin de trésorerie correspondant avant chaque vague.
3. Établir pour B3 et D1–D2 un plan de recrutement par bassin, métier et créneau, déduction faite des départs voisins et des remplacements tendanciels. Rapprocher les offres des prestataires du coût horaire testé au §6.1. À 21 € chargés, le supplément de 99,36 M€ en D1 dépasse de 82,835 M€ la marge de V4 avant régularisation.

### 12 · Fiscalité et finances publiques — 4,0/5

14938 mots · 72 sources · 4/4 notes intermédiaires · [Justifications des cinq notes](jury/12-fiscalite-finances-publiques.json)

1. Aux § 5.2 et 5.4, établir un inventaire commun des conventions par bénéficiaire, échéance, obligation résiduelle et montant externe net. Isoler les conventions communes aux deux options et publier le solde de la variante 1 sans extinction, soit −60 M€ en 2032 à achats et coûts centraux inchangés.
2. Au § 5.3 et dans l’hypothèse budgétaire du manifeste, simuler le décalage d’un an de la CFE. Si la TVA supplémentaire passe de 1,050 à 0,700 Md€, le dégrèvement déjà fixé à 0,400 Md€ et les dépenses de 0,650 Md€ créent un déficit de 0,350 Md€ cette année-là. Afficher la correction de l’exercice suivant.
3. Au § 5.5, simuler conjointement les droits ordinaires et la contribution par bénéficiaire. Ventiler les pertes dues au plafond, aux imputations, aux comportements et aux irrécouvrables. À effectif et coûts centraux, conserver 60 % des 250 M€ théoriques au lieu de 70 % suffit à annuler le gain de 25 M€.

### 13 · Agriculture et alimentation — 4,0/5

14685 mots · 72 sources · 4/4 notes intermédiaires · [Justifications des cinq notes](jury/13-agriculture-alimentation.json)

1. V4 (§ 5.1 et 5.5). À 20 % du déploiement, 20 millions de repas sur 200 jours exigeraient 2 500 repas par jour et par site si seuls les 40 sites aménagés en 2028 contribuaient, contre 833 en 2032. Ventiler chaque année la capacité déjà disponible, les cuisines mises en service et les points de retrait, puis ajuster volumes, ventes et coûts fixes.
2. V2 (§ 5.3 et 04, § 7.2). Les 30 projets annuels et les 18 plateformes cumulées ne mesurent pas la capacité manquante. Chiffrer par bassin les tonnes de protéines digestibles demandées, les capacités voisines mobilisables et le déficit résiduel qui commande la fermeture des appels.
3. Financement (§ 5.1, 6.1 et 6.2). Les besoins centraux de 465 à 760 M€ en 2032 restent à couvrir. Pour chaque option prise isolément, proposer au thème 12-fiscalite-finances-publiques une ressource ou un redéploiement chiffré et distinguer, de 2033 à 2037, les charges permanentes, les engagements déjà signés et les renouvellements d’actifs.

### 14 · Numérique et intelligence artificielle — 4,0/5

15797 mots · 77 sources · 4/4 notes intermédiaires · [Justifications des cinq notes](jury/14-numerique-ia.json)

1. En A (§ 5.2 et critique 04, § 10.1), chiffrer la première paire de sites à partir de charges à reprendre, des délais exigés et des heures de calcul réservées. Relier ces besoins au nombre d’accélérateurs, aux licences, à la puissance disponible et à un devis comparable.
2. En C (§ 5.4 et critique 04, § 5.6 et § 9), désigner l’autorité qui tranche un refus de correction, fixer le délai de réponse et publier avant déploiement les seuils de suspension et la taille de l’échantillon d’abandons par canal.
3. Dans le manifeste, revoir les tendances de PIB de B, C et D et d’emploi de C à la lumière du § 6.3. Coder les effets nets incertains comme tels et distinguer les 2 679 ETP nécessaires à l’accueil des créations nettes d’emploi.

### 15 · Culture, tourisme et aménagement — 4,0/5

15709 mots · 81 sources · 4/4 notes intermédiaires · [Justifications des cinq notes](jury/15-culture-tourisme-amenagement.json)

1. A (§ 5.2) — Croiser les recettes basses et les engagements centraux avant de limiter l’ajustement à trois chantiers. [Estimation ordre de grandeur] En Md€ constants 2026 par an, 0,200 d’impôt brut − 0,0018 de ventes évincées − 0,2598 de dépenses donnent un solde de −0,0616. Publier la distribution fiscale simulée et les tranches encore révocables à ce niveau de recettes.
2. C et D (§ 5.4 et 5.5) — Reconstituer séparément les nuitées de pointe et de saison établie par collectivité et régime. Distinguer exemptions, reports et impayés, puis chiffrer les travaux à différer si la contribution votée reste sous le plafond.
3. D (§ 5.5 et manifeste, impacts_macro.emploi) — Classer l’effet net sur l’emploi comme incertain. Comparer les trajectoires salariales des résidents avec celles de bassins semblables non aidés avant et après le programme, en isolant les reports entre vallées et entre saisons.

### 16 · Institutions et décentralisation — 4,0/5

15550 mots · 64 sources · 4/4 notes intermédiaires · [Justifications des cinq notes](jury/16-institutions-decentralisation.json)

1. Au § 5.3, fixer la règle de classement des élus territoriaux et le traitement des indépendants et des sièges ultramarins. Publier un calcul complet des 577 sièges avec listes sous le seuil de 4 % et victoires excédentaires.
2. Au § 5.5, préciser le sort d’un projet dépassant 5 % des recettes réelles de fonctionnement lorsque l’exécutif écarte la saisine ou que le quorum manque. Publier ces deux cas séparément et mesurer aussi les projets fractionnés ou retirés avant le vote.
3. Aux § 5.1 et 5.5, répartir entre financeurs le besoin annuel des pactes de 0,0225 Md€ sans hausse fiscale et le reliquat de 0,0125 Md€ en cas de vote sur la demi-assiette. Désigner les crédits à ouvrir ou à redéployer et les dépenses facultatives à reporter si la couverture manque.

### 17 · Immigration et intégration — 4,0/5

14566 mots · 63 sources · 4/4 notes intermédiaires · [Justifications des cinq notes](jury/17-immigration-integration.json)

1. Variante 1, § 5.2. Relier la perte fiscale à une demande sans réforme par catégorie de titre. Sur le périmètre indicatif et si chaque admission évitée est taxable, il faudrait 17 935 admissions potentielles pour en écarter 1 000 avec un plafond de 16 935, contre 15 791 visas observés en 2025. Tester aussi les exemptions et reports entre statuts.
2. Variante 2, § 5.3. Établir pour un bassin pilote un bilan annuel des ménages déjà logés, des logements réellement libres, des rotations et des trajets compatibles. En déduire le volume de priorités réalisable et la règle de suspension si les disponibilités baissent.
3. Variante 4, § 5.5 et critique § 6.2. Chiffrer séparément les dossiers relevant de la poursuite du régime temporaire, ceux ajoutés par l’élargissement et les coûts d’inspection. Pour chaque groupe, déduire les décisions et frais d’instruction qui auraient déjà relevé des autres voies d’admission.

### 01 · Énergie et climat — 4,2/5

16857 mots · 101 sources · 4/4 notes intermédiaires · [Justifications des cinq notes](jury/01-energie-climat.json)

1. Au § 6.1, confronter les heures de disponibilité récupérées en V1 et les effacements et recharges de V3 à des chroniques horaires françaises communes. Publier les résultats par année météorologique et distinguer gaz évincé, exportations et recharge fossile. En V3, le dossier lui-même fait passer le gain de 0,226 Mt à une hausse de 0,032 Mt si le gaz assure la recharge.
2. Au § 5.3, tester le plancher de la baisse électrique dès 2028. Avec 6 milliards de litres à titre de stress, le premier palier rapporte 0,0675 Md€ pour 0,072 Md€ de gestion et 0,0037875 Md€ d’intérêts centraux. Même sans baisse électrique, il manque 8,29 M€. Préciser le crédit de couverture ou la règle de report et reprendre ce cas dans le manifeste V2.
3. Au § 5.5, établir par sous-bassin les volumes agricoles dont les restitutions sont vérifiables et isoler le scénario où seule l’assiette industrielle centrale de 200 millions de m³ est certifiée. La recette hydrique tombe alors à 20 M€ et le solde public à −45 M€ avant report. Identifier les lots reportables en préservant les équipements indispensables au comptage.

### 02 · Industrie et souveraineté économique — 4,2/5

14677 mots · 67 sources · 4/4 notes intermédiaires · [Justifications des cinq notes](jury/02-industrie-souverainete.json)

1. V1, § 5.2 et manifeste, hypothèse de chiffrage. La chronique centrale retient 1,70 Md€ de crédit robotisation à saturation, alors que la simulation fondée sur les fabricants français aboutit à 0,383 Md€. Distinguer dans la synthèse le plafond voté et la consommation attendue, puis recalculer la chronique sur les demandes admissibles par taille et par groupe.
2. V2, § 5.3. Les quatre tranches équivalentes de dix pôles impliquent au centre 180 000 logements à desservir, sans inventaire des programmes privés ni calendrier de raccordement par bassin. Rapprocher ces volumes des opérations effectivement finançables et chiffrer une sélection réduite si les livraisons ne suivent pas.
3. V3, § 5.4 et manifeste, garanties de dette. L’encours de 15 Md€ en 2032 suppose cinq tirages annuels au plafond sans défaut antérieur. Avec 3,5 % de défaut annuel et sortie des prêts défaillants, les cinq cohortes représenteraient environ 13,99 Md€ en début de 2032. Publier l’évolution des encours survivants, des primes et des appels par cohorte, en conservant séparément le test au plafond.

### 05 · Logement et urbanisme — 4,2/5

13010 mots · 82 sources · 4/4 notes intermédiaires · [Justifications des cinq notes](jury/05-logement-urbanisme.json)

1. En B, compléter le § 5.3 et les perdants du manifeste par l’incidence de la suppression de la RLS. Sur 0,900 Md€ de réduction supprimée et 0,784 Md€ d’APL rétablie, le reste à charge mécanique atteint 0,116 Md€ avant autres ajustements. Ventiler les 0,100 Md€ sans APL associée et les 0,016 Md€ non compensés sur la fraction associée, puis chiffrer une éventuelle protection.
2. Aux § 5.2, 5.4 et 6.1, documenter par bassin les secteurs de gare équipés, les communes volontaires et leur production antérieure. Comparer A et C en livraisons réellement induites après abandons, déplacements et effets d’aubaine. Les 20 000 livraisons additionnelles de A et les 50 000 paiements de C ne mesurent actuellement pas le même résultat.
3. En D, préciser au § 5.5 le nouveau barème d’abattement des plus-values et sa montée en charge par durée de détention, compte tenu des droits passés préservés. Reconstituer les 25 000 € de gain imposable supplémentaire par vente et publier les recettes annuelles dès 2028 pour vérifier le plafond de la baisse de DMTO de l’exercice suivant.

### 09 · Justice et prisons — 4,2/5

15393 mots · 67 sources · 4/4 notes intermédiaires · [Justifications des cinq notes](jury/09-justice-prisons.json)

1. A, §§5.2 et 6.1. Distinguer les 1 800 ETPT moyens de 2032 des postes à pourvoir dès la dernière ouverture. Avec les coûts retenus, 2 400 × 40 000 / 80 000 + 900 donnent 2 100 ETPT en année pleine. Dater les recrutements par site, déduire les promotions déjà financées et chiffrer l’installation et la formation avant prise de poste.
2. B, §5.3 et critique 04, §§4.1–4.2. Relier par ressort les 30 000 enquêtes, les sanctions déjà aménagées et les besoins réels de logement aux 1 149 séjours possibles de 135 jours. Définir les ressorts témoins, la période de suivi et le seuil de suspension en fonction des journées de prison évitées, révocations comprises.
3. Manifeste, impacts_macro.croissance_pib de B, C et D. Coder la tendance comme incertaine tant que les gains locaux d’emploi ou de recouvrement ne sont pas rapprochés des déplacements d’activité et du coût de financement. Conserver les bénéfices possibles dans l’explication, conformément aux §§3.1 et 6.3.

### 10 · Sécurité et maintien de l'ordre — 4,2/5

15694 mots · 76 sources · 4/4 notes intermédiaires · [Justifications des cinq notes](jury/10-securite-maintien-ordre.json)

1. Au §4, idée reçue 2, comparer sur deux millésimes communs la même atteinte, la même population et les taux de plainte VRS révisés. Si les séries ne le permettent pas, préciser quelle comparaison manque.
2. En B2 (§5.3), publier le barème de péréquation et tester le reste à charge selon le potentiel financier. [Estimation ordre de grandeur] Même avec les salaires intégralement couverts, un bassin prioritaire de cinq agents et trois sites conserverait 0,000154 Md€ 2026 par an à payer, soit 20 % × (120 000 + 100 000) + 5 × 5 000 + 3 × 5 000 + 50 000 + 20 000 €.
3. En D2 à D4 (§5.5), préciser les incidents graves à transmettre, désigner un contrôleur extérieur habilité et prévoir un rapprochement entre incidents consignés et saisines reçues. Fixer un délai de relance compatible avec l’effacement des images et publier les écarts inexpliqués.

### 18 · Europe et politique étrangère — 4,2/5

20300 mots · 83 sources · 4/4 notes intermédiaires · [Justifications des cinq notes](jury/18-europe-politique-etrangere.json)

1. En A, établir avant le dimensionnement du pilote un tableau par profession et sens de circulation recensant demandes, refus liés aux qualifications, abandons, délais et premières prestations achevées. Le rapprocher des 6 000 dossiers de capacité théorique du § 5.2 et fixer le seuil de résultat qui justifie une extension.
2. Pour comparer B et D à service identique, documenter sur chaque site pilote le propriétaire, le financement et la disponibilité des interfaces de réception. B prévoit 25 M€ par moyen livré, tandis que D suppose le même délai de raccordement sans établir la disponibilité de moyens équivalents. Chronométrer ensuite les deux parcours à rôles inversés.
3. Compléter les §§ 5.1 et 6.1 par un arbitrage financier chiffré pour chaque mandat. Identifier la marge nationale mobilisable par exercice et, pour A et B à enveloppe européenne constante, les crédits non engagés susceptibles d’être déplacés, leurs bénéficiaires et le volume de pilote encore finançable si cette marge manque.

### 11 · Drogues et addictions — 4,4/5

15895 mots · 68 sources · 4/4 notes intermédiaires · [Justifications des cinq notes](jury/11-drogues-addictions.json)

1. Au § 5.3, relier la borne basse de 600 ETP des commissions à un volume explicite. Avec 20 ETP de coordination et même 50 renforts, il reste 756 000 heures pour 774 500 requises, soit 7 400 signalements sans capacité. Prévoir au moins 666 ETP au total pour le flux central ou recalculer la borne favorable avec une hypothèse de demande réduite.
2. Au § 5.3, compléter le calcul des heures des commissions par celui des soins en aval. Pour chaque bassin, rapprocher la file initiale, les orientations attendues, les créneaux par métier, les postes effectivement pourvus et les places livrées. Tester la date de bascule si un bassin reste au-dessus de 21 jours.
3. Au § 3.2 et dans les références comparatives du manifeste, distinguer les bilans de déploiement des évaluations de résultats. Pour le Portugal et les Pays-Bas, ajouter lorsque disponibles des séries pluriannuelles sur le maintien en soin ou la substitution à l’offre clandestine, avec dénominateurs et comparaison, et signaler explicitement les résultats encore indisponibles.
