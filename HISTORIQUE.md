# Comment Vision France a été construit

Du 20 au 23 décembre 2026, le projet est passé de 18 sujets à quatre programmes comparables. Deux étapes ont changé la portée du résultat. Le premier audit a permis de cibler les dossiers fragiles. Le passage aux comptes annuels a ensuite montré qui financerait les mesures et quelle dette resterait à lever.

Cette chronologie croise les 53 commits jusqu’à `7a1bfa9`, les [synthèses de clôture](synthese/_resume.md), les demandes de l’utilisateur et les réponses finales disponibles dans les journaux du projet. Les pistes d’amélioration sont rétrospectives. Les dates suivent les jalons Git, qui peuvent être postérieurs aux travaux.

## 20 et 21 décembre · Construire des options comparables

**Cadrage et premiers dossiers** (`def776c` à `fc45d43`). La [charte du projet](AGENTS.md), les 18 thèmes, un format commun et un validateur précèdent l’interface. Logement et addictions ouvrent la série. Une interruption liée au quota conduit à reprendre les thèmes bloqués. L’industrie sert ensuite à tester une seconde méthode de production.

La charte autorise deux à quatre variantes. Les 18 dossiers en proposent finalement quatre chacun. Une variante associe une vision, des mécanismes, des gagnants et perdants, des objections et un budget. Le texte explique le raisonnement. La fiche structurée permet de faire des calculs et de retrouver les dépendances entre thèmes.

**Production assistée** (`4e6b8cf`, `f3b792f`, `0dd3602`, `e6a6484`, `06bdd81`). L’orchestrateur répartit le travail entre Gemini et Codex. Les contrôles deviennent séquentiels, les reprises sont plafonnées et la seconde lecture cible les corrections. Codex reprend ensuite la rédaction des dossiers. Le dernier thème, Europe et politique étrangère, est livré dans `49f0aaf`. Le compteur historique de `logs/progress.md` est resté à 17.

**Exemple industriel.** La variante « Compétitivité horizontale et capital productif » garde son identifiant. Dans `fc45d43`, elle retient 8,10 milliards de dépenses et aucune recette en 2031. Dans `0dd3602`, elle retient 6,10 de dépenses et 2,17 de recettes en 2032, après extinction du crédit temporaire de robotisation. Le solde passe ainsi de −8,10 à −3,93. L’exercice et les mesures comptabilisées ont changé. Interpréter la différence comme une économie aurait été trompeur.

*Source du calcul* — [Manifeste industrie](themes/02-industrie-souverainete/manifest.json), rubrique `comp-horizontale` aux deux commits. [Estimation ordre de grandeur] Recettes moins dépenses, en milliards d’euros constants 2026 par an.

**À refaire autrement.** Tester dès le premier dossier une mesure temporaire, une recette partagée et un engagement au-delà de cinq ans. Fixer la même année de comparaison avant de rédiger les 17 autres dossiers.

## 21 et 22 décembre · Assembler les programmes et ouvrir la lecture

**Première synthèse.** Les demandes conservées signalent des tableaux vides, des fichiers inaccessibles aux agents et une matrice qui ne permettait aucune sélection. Les corrections introduisent des contrôles de contenu, un essai hors ligne et une distinction entre incompatibilité et condition à lever. Une autorisation peut par exemple bloquer la commercialisation d’un produit tout en laissant commencer la prévention.

La demande impose quatre programmes distincts et un point faible explicite pour chacun. Python fournit des exemples de combinaisons compatibles. L’agent chargé de l’assemblage choisit librement les variantes selon la vision de chaque programme, sous ces contraintes. Le résultat ne constitue donc pas un classement des meilleures combinaisons.

Le premier traitement automatisé s’arrête avec 14 objections majeures et 22 avertissements. La correction proposée comporte 69 changements et conserve 12 limites de preuve. Le statut d’échec de [cette exécution](synthese/_run_summary.json) reste archivé. L’équipe reprend ensuite les corrections sur une copie de travail. Le [suivi des objections](synthese/_resume.md) indique ce qui reste à démontrer.

**Première application** (`3290840`). Streamlit réunit la lecture par thème, la sélection libre, le comparateur et la carte. La consigne protège les sources existantes. Un moteur Python distinct de l’interface consolide les budgets. Cette séparation permettra de réutiliser les calculs lors du changement de site.

**À refaire autrement.** Faire passer un cas miniature de bout en bout avant la synthèse complète. Vérifier qu’une sélection existe et qu’une vraie contradiction la bloque. Garder la mention « provisoire » visible tant que les objections restent ouvertes.

## 22 et 23 décembre · Changer d’interface et mesurer la qualité

Les profils spécialisés (`f467d40`) séparent conception, développement, examen éditorial et contrôle visuel. L’audit (`f6a3c7e`) confronte les notes de 18 lectures isolées aux contrôles de liens. Le site React et TypeScript (`9442cee`) ajoute le tableau de qualité aux quatre parcours existants. Python prépare les fichiers, puis le navigateur recalcule les sélections libres.

La mesure réseau du 22 décembre est intégrée le 23 dans `82928c8`. C’est la [référence V1 de l’audit](synthese/instantane-audit/README.md), distincte de la première application Streamlit. Les 18 fiches passent le validateur, mais le jury demande de renforcer neuf dossiers. Il reste 29 liens classés morts. La conformité du format ne suffisait donc pas à établir la qualité des preuves.

## 23 décembre · Revoir les variantes sans changer les programmes

La demande cible les critères faibles des neuf dossiers concernés. Trois vagues traitent logement, addictions et industrie, puis défense, travail et Europe, enfin énergie, éducation et santé. Six autres thèmes reçoivent uniquement des corrections de liens. Le commit `4caaa7a` réunit les résultats et recalcule les programmes.

Les **72 identifiants et les 18 choix de chaque programme sont conservés**. Les quatre programmes utilisent ensemble chaque variante une fois. Le [tableau des changements](synthese/coherence-budgetaire.md#changements-depuis-la-v1) recense 36 variantes dont la description des mécanismes évolue et 25 dont au moins un montant change. Les conditions passent de 100 à 105. Pour les suivre, il faut rapprocher la variante et le thème cible, car les numéros ont changé.

| Solde sectoriel central à cinq ans | Avant | Après |
|---|---:|---:|
| P1 · Capacités essentielles | −15,45 | −12,11 |
| P2 · Offre et transitions | −3,61 | −5,48 |
| P3 · Bassins de vie | −8,57 | −9,52 |
| P4 · Sobriété et résilience | −8,90 | −8,42 |

[Estimation ordre de grandeur] Recettes moins dépenses après corrections, en milliards d’euros constants 2026 par an. Pour le logement, les quatre budgets changent. Certaines recettes déjà votées ont été retirées directement des fiches. Maintenir leur ancienne déduction dans la synthèse les aurait retirées deux fois.

Les [notes éditoriales](synthese/rapport-audit.md) progressent, tandis que le nombre de chiffrages classés comme ordres de grandeur passe de 60 à 71. La consigne visait explicitement le verdict `SOLID`. Pour limiter le risque de privilégier la note, une prochaine revue pourrait confier à un lecteur extérieur un échantillon de calculs à reproduire sans connaître le verdict.

## 23 décembre · Dire qui finance et quand

Dans `4caaa7a`, l’effort national « H » était déduit d’une cible de dette. La [revue du financement](synthese/instantane-audit/financement-4caaa7a.json) le juge insuffisamment étayé. Le commit `363cbb6` introduit les comptes 2027–2032 sans nouvelle réécriture des dossiers. Chaque recette part désormais d’une base de calcul et d’un taux, avec des corrections pour les réactions attendues.

Le choix politique devient lisible. En 2032, P1 simule une hausse de 3,75 points de CSG sur l’activité et de 2,5 points de TVA normale. P2 retient 2 et 4,5 points respectivement. La revalorisation annuelle des pensions est réduite de 0,5 point dans P1 et de 0,8 dans P2. Ce sont des [hypothèses de simulation](synthese/coherence-budgetaire.md), soumises au vote.

Deux reprises corrigent notamment les plafonds de financement de P2 et le traitement des avances. Le comparateur (`7a1bfa9`) affiche désormais les trajectoires, les conditions critiques et deux hausses de taux, de 0,5 et 1 point. Le [verdict final](STATE.md) laisse entière la question de la dette après 2032.

## Où les tokens ont été consommés

Les compteurs Codex mesurent le volume de texte traité, y compris les passages réutilisés. **Ces volumes ne suffisent pas à calculer la facture.** Le tableau présente des volumes en millions, arrondis indépendamment.

| Phase des sessions retrouvées | Entrées en cache | Autres entrées | Sorties | Total |
|---|---:|---:|---:|---:|
| Préparation de la synthèse | 13,01 | 0,45 | 0,07 | 13,53 |
| Streamlit | 5,01 | 0,10 | 0,04 | 5,14 |
| Audit initial et site React | 60,35 | 1,91 | 0,22 | 62,47 |
| Contrôle réseau et révisions sectorielles | 264,85 | 4,76 | 0,77 | 270,38 |
| Financement et comparaison | 82,02 | 1,47 | 0,29 | 83,78 |
| **Total observé** | **425,24** | **8,68** | **1,38** | **435,30** |

**Méthode et limites.** Dans `~/.codex/sessions`, 66 journaux du projet du 21 au 23 décembre précèdent cette révision documentaire, soit 3 fils principaux et 63 sous-agents. Chaque fil compte une fois, par différence entre compteurs cumulés `total_token_usage` aux changements de tâche. Le cache est inclus dans les entrées. Les tokens de raisonnement sont inclus dans les sorties. Les phases commencent le 21 à 22 h 34, le 22 à 13 h 07, 18 h 44 et 22 h 06, puis le 23 à 12 h 50 (UTC). Le découpage suit les demandes, avec une part d’approximation pour les travaux simultanés.

Les relevés locaux de `logs/codex/state.json` indiquent aussi 59,56 millions de tokens le 21 et 7,05 le 22 pour les tâches renseignées hors essais à blanc. Ils sont partiels et leur recouvrement avec les sessions est incertain. Ils restent séparés du tableau. Les usages Gemini et les éventuelles sessions absentes empêchent d’établir un total exhaustif.

**Où économiser en premier.** Les neuf agents de réécriture cumulent 139,68 millions de tokens, contre 14,60 pour les 18 premiers jurés. Les missions diffèrent. Pour la prochaine passe, transmettre à chaque rédacteur les objections et les seuls passages concernés, réserver la relecture complète au contrôle final, puis comparer les entrées hors cache, les sorties et les défauts restants sur un thème pilote.

**[À COMPLÉTER]** Quels critères ont conduit à retenir ces quatre familles de programmes parmi les combinaisons possibles ? Les archives décrivent les choix retenus et leurs contraintes, sans établir comment les alternatives ont été départagées.
