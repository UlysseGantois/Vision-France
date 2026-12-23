# Synthèse des quatre programmes · 23 décembre 2026

**Édition de travail révisée.** Les [scénarios](scenarios-globaux.md) et les [comptes](coherence-budgetaire.md) reposent sur 18 manifestes, 72 variantes et 105 conditions. Les quatre choix satisfont les règles de compatibilité de la [matrice](matrice-dependances.json). Aucun n’active de conflit bloquant. Les conditions suspensives limitent leur exécution. Le verdict documentaire des jurys ne valide ni le rendement d’un impôt ni le financement de l’ensemble du programme.

## Lire les changements

- Le [rapport d’audit](rapport-audit.md) met en regard les mesures HTTP et les notes avant et après correction. L’[archive des liens](instantane-audit/liens-v1.md) identifie les anciennes cibles par thème. Un [second passage](controle-http-complementaire.md) permet de retrouver les refus et les incidents persistants.
- Le [rapport d’interdépendances](rapport-interdependances.md) rapproche les anciennes et les nouvelles conditions par couple variante et thème cible. Les numéros dépendent de la position de chaque relation dans le registre.
- Le [passage budgétaire](coherence-budgetaire.md) compare les 72 variantes à la V1 du commit `82928c8`. Les sept reclassements actifs sont inscrits au [modèle](modele-macro.json). La [ventilation](ventilation-programmes.json) donne la répartition des dépenses, les exclusions du calcul d’activité et les hypothèses de dette. Les calculs distinguent le besoin des mesures nouvelles G de l’effort H sur la trajectoire héritée.
- Les [conclusions de la critique initiale](critique-finale.json) sont conservées comme historique avec les réponses par identifiant. Le [jury global](jury/global.json) examine la version révisée. Les [empreintes actives](empreintes-audit.json) relient les pièces contrôlées à la notation et à la comparaison.

## Ce qui reste à établir avant exécution

Le premier traitement automatisé a produit 14 objections majeures et 22 avertissements. La correction différentielle proposait 69 changements et conservait 12 limites de preuve. Le processus s’est arrêté avant publication. Son état historique est conservé dans `_run_summary.json`. La présente révision reprend ces changements sur une copie de travail, intègre les nouveaux dossiers et recalcule les conditions et les budgets. Le contrôle automatique de clôture de la session initiale n’a pas été forcé.

| Réserve initiale | Traitement dans la révision | Justificatif ou décision encore nécessaire |
|---|---|---|
| B01 | Dette calculée avec et sans effort hérité | Inventaire annuel, vote des recettes et des annulations |
| B02 | Commandes, réceptions et renouvellements des sites de calcul séparés | Marchés, prix par site et puissance disponible |
| B03 | Les trois ressources contestées sont exclues du financement prudent | Déclarations fiscales et rendement par population |
| B04 | La baisse de C3S est conditionnée aux crédits effectivement libérés | Décisions de retrait nettes des coûts de sortie |
| B05 | Calendrier de compensation et du crédit de robotisation | Rapprochement par exercice des droits constatés et des paiements |
| B08 | Assiettes avant et après réaction distinguées, recettes à risque isolées | Volumes par tarif et réaction des ventes aux nouvelles taxes |
| B09 | Seuil de redéploiement local explicité | Délibérations et coût net du maintien des services |
| B10 | Recettes des clubs exclues et perte d’amendes isolée | Recouvrement constaté et coûts évitables par ressort |
| B11 | Culture et remise suspendues à l’autorisation des régimes concernés | Fondements nationaux, européens et internationaux |
| B12 | Phase préparatoire isolée, sans recette de vente | Autorisation et budget séparés avant toute activité marchande |
| B13 | Rendements simulés après franchise et arbitrages | Données par foyer et incidence sur les autres prélèvements |
| B14 | Lots, tarifs, retards et défaillance du client ou du fournisseur chiffrés | Souscriptions, devis de secours et mesures d’eau nette par bassin |

Les calculs donnent des seuils et des scénarios conditionnels. La comptabilité consolidée n’autorise pas à considérer une assiette non vérifiée, une économie à voter ou un crédit déjà affecté comme une recette disponible.

## Reproduire les contrôles

Depuis la racine, dans l’environnement Python du projet, les commandes suivantes vérifient les comptes et les empreintes avec les mesures HTTP archivées.

```powershell
uv run --no-sync python scripts/check_synthese.py
uv run --no-sync python scripts/passage_budgetaire.py
uv run --no-sync python scripts/aggregate_audit.py
```

Le [guide du dépôt](../README.md) détaille le nouveau contrôle réseau, la compilation et les tests. Les empreintes de l’édition de référence restent dans [instantane-audit](instantane-audit/README.md).
