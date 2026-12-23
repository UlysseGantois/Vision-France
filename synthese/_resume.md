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
