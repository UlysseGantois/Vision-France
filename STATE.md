# Vision France · État du projet au 25 décembre 2026

**L’application V2 permet de comparer quatre scénarios analytiques, d’explorer les positions sourcées de dix acteurs politiques sur 18 thèmes et de composer ou mixer une sélection libre.** Le corpus analytique de référence (`7a1bfa9`) et ses comptes 2027–2032 restent intacts et reproductibles ; la couche politique (`politique/`) et l’interface V2 (Phases −1 à 3) sont achevées et commitées (`b02167b`) sur la branche `feat/v2-recadrage-ux-politique`, en attente de test humain avant fusion sur `main`. Le cadrage V3 est préparé dans [ROADMAP.md](ROADMAP.md) (aucune implémentation V3 engagée).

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

### Couche politique et interface V2 (Phases 1 à 3)

- **Couche `politique/` complète** — 10 acteurs × 18 thèmes = **180 fiches** validées contre [alignement_politique.schema.json](schemas/alignement_politique.schema.json), **551 mesures** sourcées et **207 URL distinctes** (HTTP 200 vérifié en clôture de Phase 2B, zéro lien bloqué ou mort). Aucune fiche `non_documente`, aucun repli sur 2022 ; Debout la France (DLF) retenu et maintenu. Aucun acteur ne reçoit de note `/5` ni d’étiquette idéologique.
- **Interface V2 complète (`web/`)** — Accueil `#accueil`, navigation 4+1 (*Accueil*, *Thèmes*, *Comparer*, *Mon programme*, *Méthode & Audit*), trois profondeurs de lecture, sélecteur d’unités (défaut `Md€/an`), glossaire inline et séparation stricte entre solde des mesures et déficit national. En Phase 3 : étiquettes partisanes masquées par défaut dans *Thèmes* et *Mon programme* (révélation locale ou globale indépendante par vue), *Panorama 18×10* (matrice filtrable, tiroir de détail et face-à-face mobile à 390 px), *Carte de proximité 2D* (ACP déterministe, distance euclidienne, poids non renormalisés, liste accessible équivalente), mixage multi-programmes avec annulation (chargement strict `unique` à 100 %, interpolation hybride strictement > 50 %, 138 faux prérequis supprimés) et *Boussole* sans renormalisation.

### Reproductibilité technique

- **Contrôles relancés en clôture V2 (`b02167b`)** — `validate_politique.py --full` PASS (10 acteurs, 180 fiches, 207 URL sans contrôle HTTP), `pytest -q` suite complète **189 tests** PASS, `npm run data` PASS (18 thèmes, 4 scénarios, 983 relations), `tsc --noEmit` + `vite build` PASS, 29 tests web (`node --test`) PASS ; recette Playwright Phase 3 (`npm run qa`, 20 captures bureau/mobile, clair/sombre, clavier/focus, zoom 200 % Edge validé séparément) PASS sans erreur ni débordement. Relecture indépendante (`jury-editorial`) : `SOLID` ; `qa-visuelle` : `PASS` avec réserve mineure (centre de la carte 2D encore dense, compensé par la liste accessible équivalente).
- **Contrôles vérifiés antérieurement (non relancés en Phase 3)** — 207 URL politiques HTTP 200 vérifiées en clôture Phase 2B ; audit HTTP global du corpus (1 474 URL) daté du 23 décembre 2026.
- **Écart local identifié** — `check_synthese.py` réussit sur une copie de `7a1bfa9`. Dans le répertoire de travail, il s’arrête sur « Audit périmé ou altéré » en raison de l’empreinte de `AGENTS.md` modifiée localement. L’inventaire publié a été conservé.

## Priorités proposées

1. **Valider la V2 en test humain et fusionner sur `main`.** Vérifier les parcours citoyens (masquage par défaut, Panorama 18×10, mixage, Boussole, carte 2D et liste accessible) avant d’engager toute V3.
2. **Tester les hypothèses qui changent une décision.** Commencer par les 32 conditions prioritaires du [registre](synthese/registre-financement.md). Pour chacune, identifier le responsable, la pièce attendue, l’échéance et la mesure de repli. Faire vérifier les recettes les plus sensibles et la charge par catégorie de ménage.
3. **Préparer la V3 (hors périmètre V2).** Intégrer les grandes propositions hors-spectre dans de nouvelles variantes sectorielles (et actualiser la matrice d’interdépendances), suivre l’actualisation des programmes 2027, et distinguer les règles d’organisation des hypothèses de calcul dans les empreintes.
