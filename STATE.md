# Vision France · État du projet au 23 décembre 2026

**L’application permet de comparer quatre programmes et de composer une sélection libre.** La version de référence est `7a1bfa9`. Les calculs publiés sont reproductibles sur cette version. Les votes, le rendement des mesures et la capacité à les mettre en œuvre restent à établir.

[Guide de lecture](README.md) · [Reproduire les contrôles](TECHNICAL.md) · [Comprendre les versions](HISTORIQUE.md)

## Ce que l’on peut conclure

### Les dossiers sont mieux étayés, les coûts restent incertains

L’[audit éditorial](synthese/rapport-audit.md) examine les preuves, la différence entre les variantes, leur transposition en France, le traitement des objections et la crédibilité des coûts. Des agents d’IA ont réalisé ces évaluations. La note mesure leur appréciation de la documentation. Elle ne donne aucune probabilité de réussite.

| Indicateur | Audit initial `82928c8` | Édition de référence |
|---|---:|---:|
| Thèmes valides au contrôle strict | 18/18 | 18/18 |
| Dossiers jugés solides | 9/18 | 18/18 |
| Moyenne des notes sur 5 | 3,77 | 4,09 |
| Chiffrages classés comme ordres de grandeur | 60/72 | 71/72 |
| Conditions suspensives | 100 | 105 |

La meilleure note s’accompagne d’une appréciation plus prudente des coûts. Dans l’[audit détaillé](synthese/audit-qualite.json), le seul autre chiffrage est une extrapolation en agriculture. Aucun des 72 budgets complets ne relève de la catégorie de confiance la plus élevée. Chaque dossier conserve trois réserves majeures. En énergie, par exemple, les émissions évitées dépendent de la façon dont les batteries sont rechargées.

### Les choix sont compatibles sous conditions

Les quatre programmes n’activent aucun conflit bloquant dans la [matrice](synthese/rapport-interdependances.md). Parmi les 105 conditions, **32 sont à instruire en 2028**, 54 concernent la suite de la mise en œuvre et 19 l’accompagnement. Une autorisation manquante peut suspendre une mesure précise, même si les travaux préparatoires peuvent commencer.

Le [jury global](synthese/jury/global.json) juge la démonstration du financement `SOLID`. Elle suppose que les barèmes proposés sont votés, que les recettes se matérialisent et que l’État peut emprunter. Le modèle finance les besoins restants par l’emprunt.

**[Estimation ordre de grandeur]** Résultats des [comptes annuels](synthese/coherence-budgetaire.md), en pourcentage du produit intérieur brut (PIB).

| Programme | Déficit 2029 | Déficit 2032 | Dette 2032 | Dette 2032 si les taux augmentent de 1 point |
|---|---:|---:|---:|---:|
| P1 · Capacités essentielles | 5,21 | 5,96 | 132,25 | 134,60 |
| P2 · Offre et transitions | 5,27 | 5,82 | 131,67 | 134,01 |
| P3 · Bassins de vie | 5,12 | 5,80 | 131,26 | 133,59 |
| P4 · Sobriété et résilience | 5,15 | 5,87 | 131,38 | 133,71 |

Le choc de taux touche les nouveaux emprunts de l’État et la dette renouvelée à échéance. Dans les quatre trajectoires centrales, le déficit dépasse 3 % du PIB en 2029 et la dette continue de progresser en 2032. Le projet identifie un arbitrage européen à mener. Aucun accord n’est acquis.

## Ce qui a été vérifié

### Accessibilité des sources

Au 23 décembre à 14 h 11 UTC, l’audit compte **1 474 adresses distinctes** après dédoublonnage des thèmes et de la synthèse. La répartition suivante permet de retrouver le total sans compter deux fois les incidents.

| Résultat de la requête | Adresses |
|---|---:|
| Succès ou redirection | 1 154 (78,3 %) |
| Accès refusé au robot (403) | 259 |
| Erreur du serveur (500) | 2 |
| Aucune réponse HTTP exploitable | 59 |

Les **61 incidents** regroupent les deux dernières lignes. Aucun lien n’a été classé mort (404, 410 ou échec DNS). Une redirection peut mener à une page générale. Pour juger de la preuve, il faut retrouver la publication et le passage cité. La [contre-vérification réseau](synthese/controle-http-complementaire.md) documente une mesure antérieure.

### Reproductibilité technique

- **Relancés lors de la révision documentaire** — 18 manifestes valides, simulation et rapprochement budgétaire réussis, 93 tests Python et 12 tests web réussis, compilation Vite réussie.
- **Écart local identifié** — `check_synthese.py` réussit sur une copie de `7a1bfa9`. Dans le répertoire de travail, il s’arrête sur « Audit périmé ou altéré ». La comparaison des inventaires montre une seule différence, l’empreinte de la charte `AGENTS.md` modifiée localement. L’inventaire publié a été conservé.
- **Dernière recette enregistrée** — 41 captures sur ordinateur et mobile, sans erreur de console, de page, de ressource ou de débordement signalée. La recette Playwright et l’audit réseau n’ont pas été relancés pendant cette révision.

## Priorités proposées

1. **Tester les hypothèses qui changent une décision.** Commencer par les 32 conditions prioritaires du [registre](synthese/registre-financement.md). Pour chacune, identifier le responsable, la pièce attendue, l’échéance et la mesure de repli. Faire vérifier les recettes les plus sensibles et la charge par catégorie de ménage.
2. **Éviter les contresens à l’écran.** Expliquer les unités et les notes à côté des chiffres. Signaler quand une sélection s’écarte des scénarios simulés. Vérifier en test utilisateur que le lecteur distingue solde des mesures et déficit national.
3. **Sécuriser les prochaines éditions.** Distinguer les règles d’organisation des hypothèses de calcul dans les empreintes. Rattacher chaque recette au commit testé. Recontrôler les sources décisives parmi les refus et incidents, puis vérifier leur contenu.
