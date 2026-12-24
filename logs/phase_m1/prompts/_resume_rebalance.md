INSTRUCTION D'EXÉCUTION (PRIORITAIRE — RÉÉQUILIBRAGE ÉDITORIAL COUCHE 1 DE `synthese/_resume.md`) :
Environnement read-only sans recherche web. Retourne UNIQUEMENT le contenu Markdown complet de `synthese/_resume.md`.

## Consignes Phase -1
1. **Couche 1 en tête** : ouvre `_resume.md` par les **4 portraits de la France en 2037** issus des 4 nouveaux méta-programmes ci-dessous (promesse collective, arbitrages de valeurs, gagnants/perdants, renoncements majeurs et vulnérabilité sociétale du talon d'Achille), suivis d'une grille comparative multicritères (pouvoir de décision, libertés, solidarité, travail, ressources/écologie, souveraineté, et finances publiques comme 1 dimension parmi d'autres).
2. **Couche 2 préservée intacte** : conserve en seconde partie le cadrage macro-budgétaire 2027–2032, la distinction solde sectoriel vs trajectoire de dette/PIB, les conditions suspensives, les liens vers `coherence-budgetaire.md` / `scenarios-globaux.md` et la section technique de reproduction des contrôles (`validate_manifests.py`, `check_synthese.py`, `passage_budgetaire.py`, `simulate_macro_trajectories.py`, `pytest`).
3. Zéro jargon non expliqué en Couche 1, zéro classement implicite par déficit croissant, zéro chiffre inventé.

## Recommandations de `synthese/phase-m1/_synthese.json`
{
  "score_equilibre_editorial": 2,
  "sections_resume_a_reequilibrer": [
    "Chapeau « Comptes nationaux et conditions de vote, 2027–2032 » et intégralité de l'ouverture avant « Lire les changements ».",
    "« Lire les changements », actuellement centré sur les audits, les contrôles et la traçabilité technique.",
    "« Ce qui reste à établir avant exécution », à organiser autour des arbitrages politiques, des incertitudes et des conditions opérationnelles.",
    "« Reproduire les contrôles », à conserver en fin de parcours dans la documentation technique."
  ],
  "sections_scenarios_globaux_a_reequilibrer": [
    "Ouverture comparative des quatre programmes, à créer ou renforcer selon la structure existante.",
    "Présentation initiale de chaque vision et justification de la cohérence de ses 18 choix.",
    "« Talon d'Achille » des quatre programmes, avec priorité à P1 et P4.",
    "Comparaison des gagnants, perdants, renoncements et risques sociaux, à rendre systématique.",
    "Présentation des soldes, des conditions suspensives, des tests de résistance et des trajectoires macroéconomiques, à identifier clairement comme Couche 2."
  ],
  "actions_concretes": [
    "Ouvrir _resume.md par quatre portraits de la France en 2037, chacun présentant une promesse collective, trois à cinq mécanismes structurants et un renoncement majeur.",
    "Insérer une grille comparative commune portant sur le pouvoir de décision, les libertés, la solidarité, le travail, les ressources, les territoires et la souveraineté. Présenter les finances publiques comme une dimension distincte de cette grille.",
    "Illustrer chaque programme par les conséquences attendues pour des profils comparables de ménages, de travailleurs, d'entreprises et de collectivités, en distinguant les effets attendus des résultats établis.",
    "Expliciter pour chaque programme les gagnants, les perdants, les oppositions prévisibles et les valeurs sacrifiées. Éviter tout classement implicite par déficit croissant.",
    "Scinder chaque talon d'Achille en une vulnérabilité sociétale et institutionnelle immédiatement visible et un test de résistance financier conservé intégralement en Couche 2.",
    "Faire apparaître les contradictions internes éventuelles des assemblages sectoriels, notamment entre autonomie locale et égalité nationale, liberté économique et protection collective, sobriété et liberté d'usage.",
    "Regrouper les historiques de correction, contrôles HTTP et procédures de reproduction dans une partie technique accessible séparément.",
    "Maintenir un accès direct aux comptes complets depuis chaque programme, avec un résumé transparent des contraintes de financement et des incertitudes sans leur donner la primauté narrative.",
    "Présenter explicitement les barèmes de financement comme des arbitrages de simulation soumis au débat et distinguer leur incidence distributive de la philosophie propre à chaque programme."
  ]
}

## Les 4 nouveaux méta-programmes publiés (`synthese/scenarios-globaux.json`)
### P1 · `solidarites-et-puissance-europeennes` — Investir et protéger ensemble en Europe
- Vision : Couche 1 — Le choix de société. La France propose de partager avec ses partenaires européens les capacités industrielles, scientifiques et militaires qu’aucun pays ne peut garantir seul à un coût acceptable. En contrepartie, elle étend la protection collective contre la maladie, le vieillissement et les difficultés de logement. Une majorité parlementaire élue à la proportionnelle doit assumer publiquement le financement de ces engagements. Les investissements sont sélectionnés selon leur utilité collective, leur capacité de livraison et leur entretien futur. Les gagnants sont les ménages exposés aux dépenses de santé, les nouveaux retraités, les locataires modestes, les chercheurs et les entreprises intégrées aux filières européennes. Les perdants sont les organismes complémentaires, les contribuables sollicités pour financer les droits nouveaux et les secteurs industriels privés de commandes nationales exclusives. La France accepte de partager certaines décisions stratégiques et de dépendre de partenaires dont elle doit vérifier la disponibilité réelle.
- Talon d'Achille : La mutualisation européenne et sociale nécessite plusieurs décisions souveraines, des systèmes de paiement fiables et une capacité d’emprunt simultanément disponibles. Un désaccord européen ou une migration sanitaire défaillante peut laisser la France avec des engagements financiers nationaux durables et des capacités communes indisponibles. Le programme accepte alors de ralentir les investissements et l’extension des droits, au risque de rompre la coalition qui les a portés.
- Budget sectoriel central (Md€/an) : dép. 90.6989 | rec. 35.3696 | solde -55.3293
- Trajectoire dette/PIB (2028→2032) : 124.4 % → 135.43 %
- Conditions suspensives : 27

### P2 · `liberte-de-produire-etat-regalien` — Liberté de produire, autorité de l’État
- Vision : Couche 1 — Le choix de société. Les entreprises choisissent leurs investissements, les ménages leurs parcours professionnels et scolaires, tandis que l’État concentre ses moyens sur la sécurité, l’énergie, la justice et les services dont l’interruption serait intolérable. La fiscalité du sol et des nuisances doit rendre coûteuse la rétention de ressources rares. Les économies budgétaires passent par la suppression explicite de prestations, de conventions et de fonctions administratives. La vie active s’allonge progressivement avec des dérogations liées aux expositions professionnelles. Les gagnants sont les entreprises investissant en France, les actifs mobiles, les ménages pouvant se loger près des gares et les usagers des services régaliens renforcés. Les perdants sont les bénéficiaires des interventions supprimées, les propriétaires de terrains constructibles sous-utilisés, les automobilistes des axes saturés et les travailleurs dont le départ en retraite est retardé. Le programme privilégie la capacité nationale d’intervention et la concurrence économique, y compris lorsque cela accentue les écarts de revenu ou de services entre ménages.
- Talon d'Achille : La crédibilité du programme dépend de la capacité à retirer des prestations et des financements à des bénéficiaires identifiables. Des économies retardées, une consommation affaiblie et des avantages industriels captés par les marges peuvent se cumuler. Le gouvernement devra alors renoncer à une partie des baisses de prélèvements promises ou assumer des suppressions de missions supplémentaires, avec un risque élevé de conflit social.
- Budget sectoriel central (Md€/an) : dép. -8.83585 | rec. 5.217 | solde 14.05285
- Trajectoire dette/PIB (2028→2032) : 123.38 % → 127.96 %
- Conditions suspensives : 28

### P3 · `bassins-emploi-et-securite-des-parcours` — Changer de métier sans quitter son territoire
- Vision : Couche 1 — Le choix de société. Un travailleur doit pouvoir changer d’employeur, reprendre une formation et accéder aux soins sans devoir abandonner son lieu de vie. Les bassins de vie reçoivent des compétences de décision et des moyens mutualisés. L’État garantit les droits, la péréquation et la correction des erreurs. Les entreprises participent au financement des transitions professionnelles et bénéficient d’une baisse des coûts fixes. La politique industrielle concentre les formations, les logements accessibles et les infrastructures dans un nombre limité de pôles. Les gagnants sont les salariés en reconversion, les apprentis, les habitants éloignés des services, les producteurs agricoles autonomes et les entreprises dont les besoins de qualification trouvent une réponse locale. Les perdants sont les employeurs qui multiplient les ruptures, les consommateurs insuffisamment compensés, les territoires écartés des pôles et les administrations qui cèdent une part de leur pouvoir de décision. Le programme accepte une diversité territoriale des moyens et des résultats, sous réserve de recours accessibles et de droits minimaux garantis.
- Talon d'Achille : Les collectivités qui disposent du moins d’ingénierie administrative sont souvent celles auxquelles le programme promet le plus de services. Si les formateurs, les soignants et les agents habilités restent concentrés dans les bassins les mieux équipés, la décentralisation peut amplifier les écarts territoriaux. La hausse des prix à la consommation devient alors immédiatement visible tandis que les garanties de mobilité et de reconversion arrivent trop tard.
- Budget sectoriel central (Md€/an) : dép. 42.4672 | rec. 24.9498 | solde -17.5174
- Trajectoire dette/PIB (2028→2032) : 123.54 % → 130.4 %
- Conditions suspensives : 29

### P4 · `temps-partage-et-resilience-territoriale` — Partager le temps et préserver les lieux de vie
- Vision : Couche 1 — Le choix de société. Le programme donne la priorité au temps disponible, au logement permanent, à l’autonomie des personnes et à la préservation des ressources locales. La semaine de 32 heures avance lorsque les relèves sont organisées. Les communes peuvent soumettre leurs choix facultatifs au vote, tandis que les droits essentiels restent financés nationalement. L’État conserve des capacités industrielles critiques et organise une mobilisation territoriale sélective, avec une réduction assumée des engagements militaires lointains. Les gagnants sont les salariés bénéficiant d’horaires maîtrisés, les aidants, les habitants des zones touristiques tendues et les ménages ayant besoin d’un logement adapté. Les perdants sont les grands bénéficiaires de transmissions patrimoniales, les propriétaires de logements durablement soustraits à l’habitation, les exploitations dépendantes d’importants prélèvements d’eau et les entreprises dont les horaires sont difficiles à réorganiser. Les personnes appelées au service territorial supportent une obligation nouvelle. Le programme accepte de limiter certains usages marchands et certaines libertés d’organisation du travail pour protéger les conditions matérielles de la vie quotidienne.
- Talon d'Achille : Les mêmes travailleurs expérimentés doivent assurer les relèves, accompagner les personnes dépendantes, former les nouveaux arrivants et parfois participer à la mobilisation territoriale. Une pénurie de personnel peut transformer le temps libéré des uns en surcharge pour les autres, particulièrement pour les aidants. Le programme assume des calendriers différenciés et des reports locaux, avec le risque de créer une inégalité durable d’accès aux 32 heures et de fragiliser le consentement aux prélèvements patrimoniaux.
- Budget sectoriel central (Md€/an) : dép. 38.5527 | rec. 33.604 | solde -4.9487
- Trajectoire dette/PIB (2028→2032) : 123.47 % → 129.44 %
- Conditions suspensives : 25


## Ancien `synthese/_resume.md` (pour conserver la couche technique et les liens)
# Synthèse des quatre programmes · 23 décembre 2026

**Comptes nationaux et conditions de vote, 2027–2032.** Les [scénarios](scenarios-globaux.md) et les [comptes](coherence-budgetaire.md) reposent sur 18 manifestes, 72 variantes et 105 conditions. Les quatre choix satisfont les règles de compatibilité de la [matrice](matrice-dependances.json). Aucun n’active de conflit bloquant. Les conditions suspensives limitent leur exécution. Les barèmes nationaux proposés couvrent les nouvelles dépenses au centre. Les quatre trajectoires exigent encore de l’emprunt et un dialogue avec la Commission. Le déficit dépasse 3 % du PIB en 2029 et la dette continue d’augmenter en 2032.

Le [registre de financement](registre-financement.md) rapproche les 72 choix de leur manifeste. Il distingue les dépenses de calendrier, les assiettes statiques et les rendements nets, et associe chaque condition à sa décision. Huit conditions par programme doivent être instruites au premier exercice, soit 32 au total. Les 54 conditions structurelles et les 19 contrôles d’accompagnement restent obligatoires pour les actes concernés.

[Avant la révision](instantane-audit/financement-4caaa7a.json), l’effort national H était déduit de cibles de dette. Le compte civil le remplace par des barèmes explicites de CSG d’activité, de TVA et de revalorisation des pensions. Leurs taux et leur combinaison constituent des arbitrages de simulation. Le rendement des barèmes, la levée de dette et les droits des opérateurs requièrent un vote. Les chocs OAT portent uniquement sur les émissions nouvelles et les encours progressivement refinancés.

## Lire les changements

- Le [rapport d’audit](rapport-audit.md) met en regard les mesures HTTP et les notes avant et après correction. L’[archive des liens](instantane-audit/liens-v1.md) identifie les anciennes cibles par thème. La [contre-vérification de la mesure de 12 h 23 UTC](controle-http-complementaire.md) conserve le diagnostic historique des refus et des incidents du premier corpus corrigé.
- Le [rapport d’interdépendances](rapport-interdependances.md) rapproche les anciennes et les nouvelles conditions par couple variante et thème cible. Les numéros dépendent de la position de chaque relation dans le registre.
- Le [passage budgétaire](coherence-budgetaire.md) compare les 72 variantes à la V1 du commit `82928c8`. Les sept reclassements actifs sont inscrits au [modèle](modele-macro.json). La [ventilation](ventilation-programmes.json) donne la répartition des dépenses, les exclusions du calcul d’activité et les hypothèses de dette. Ces calculs restent la référence de comparaison à cinq ans. Le [simulateur](../scripts/simulate_macro_trajectories.py) produit séparément les comptes par année civile et par hypothèse de taux.
- Les [conclusions de la critique initiale](critique-finale.json) sont conservées comme historique avec les réponses par identifiant. Le [jury global](jury/global.json) examine la version révisée. Les [empreintes actives](empreintes-audit.json) relient les pièces contrôlées à la notation et à la comparaison.

## Ce qui reste à établir avant exécution

Le premier traitement automatisé a produit 14 objections majeures et 22 avertissements. La correction différentielle proposait 69 changements et conservait 12 limites de preuve. Le processus s’est arrêté avant publication. Son état historique est conservé dans `_run_summary.json`. La présente révision reprend ces changements sur une copie de travail, intègre les nouveaux dossiers et recalcule les conditions et les budgets. Le contrôle automatique de clôture de la session initiale n’a pas été forcé.

| Réserve initiale | Traitement dans la révision | Justificatif ou décision encore nécessaire |
|---|---|---|
| B01 | Retrait des enveloppes H, barèmes nets et émissions sur chaque exercice | Vote des barèmes et du besoin de dette, capacité de placement, calendrier européen |
| B02 | Commandes, réceptions et renouvellements des sites de calcul séparés | Marchés, prix par site et puissance disponible |
| B03 | Les trois ressources contestées sont exclues du financement prudent | Déclarations fiscales et rendement par population |
| B04 | La baisse de C3S est bornée par les ressources nettes disponibles après les dépenses prioritaires | Compensation de la CNAV et contrôle par tranche |
| B05 | Calendrier de compensation et du crédit de robotisation | Rapprochement par exercice des droits constatés et des paiements |
| B06 | Les 6 000 entrées annuelles sont suivies par cohorte agricole | Contrats exécutables et paiements restant dus après 2032 |
| B07 | Le compte civil retire le filet locatif et l’aide viticole à leur échéance | Vérification des derniers droits ouverts |
| B08 | Assiettes avant et après réaction distinguées, recettes à risque isolées | Volumes par tarif et réaction des ventes aux nouvelles taxes |
| B09 | Aucun prélèvement forfaitaire sur les marges locales, financement national sous convention | Délibérations et coût net du maintien des services |
| B10 | Recettes des clubs exclues et perte d’amendes isolée | Recouvrement constaté et coûts évitables par ressort |
| B11 | Culture et remise suspendues à l’autorisation des régimes concernés | Fondements nationaux, européens et internationaux |
| B12 | Phase préparatoire isolée, sans recette de vente | Autorisation et budget séparés avant toute activité marchande |
| B13 | Retrait de la taxe sur le capital après franchise, aucun gain attribué à cette base | Incidence cumulée des prélèvements de remplacement |
| B14 | Lots, tarifs, retards et défaillance du client ou du fournisseur chiffrés | Souscriptions, devis de secours et mesures d’eau nette par bassin |

La revue du premier bouclage a identifié trois contradictions de financement dans le programme 2. Les plafonds D003, D034 et D066 sont maintenant calculés sur l’encaissement après pertes et portage, les crédits de reconversion effectivement votés et le reliquat de TVA après compensation. Le § 2.5 des scénarios montre les calculs annuels et les solutions de repli. La réponse de TVA de Mésange est appliquée au choc hors achats publics, avant indexation. La convention après indexation figure en sensibilité au § 7.4 bis des comptes.

La vérification suivante a conduit à retirer le dépôt des offices de P1 après exclusion des loyers. Pour P2, le flux d’avance retranche désormais les encours aux prix de deux années successives. Même sans variation de volume, il faut ainsi lever 11,13 M€ courants en 2032. Le § 14.6 combine les rendements nationaux bas, l’absence de gains sectoriels, le choc de taux de 100 points de base et un surcoût de 10 % du fonctionnement et des investissements. Le déficit national reste à financer dans tous les cas.

Les calculs donnent des seuils et des scénarios conditionnels. La comptabilité consolidée n’autorise pas à considérer une assiette non vérifiée, une économie à voter ou un crédit déjà affecté comme une recette disponible.

## Reproduire les contrôles

Depuis la racine, dans l’environnement Python du projet, les commandes suivantes vérifient les comptes et les empreintes avec les mesures HTTP archivées.

```powershell
uv run --no-sync python scripts/simulate_macro_trajectories.py
uv run --no-sync python scripts/check_synthese.py
uv run --no-sync python scripts/passage_budgetaire.py
uv run --no-sync python scripts/aggregate_audit.py
```

Pour exporter les résultats sans modifier la publication, ajouter `--export` et le chemin d’un nouveau fichier JSON à la commande du simulateur. La vérification hors export refuse une trajectoire ou un rapprochement périmé.

Le [guide du dépôt](../README.md) détaille le nouveau contrôle réseau, la compilation et les tests. Les empreintes de l’édition de référence restent dans [instantane-audit](instantane-audit/README.md).
