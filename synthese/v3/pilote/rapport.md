# V3-0.1 · Première décision du 25 décembre 2026

**Dernier état du pilote** · [Reprise intégrale V3-0.2 et arbitrages en cours](reprise02/rapport.md). Ce rapport conserve la première lecture et les contre-audits exploratoires. Le [guide de reprise](guide-reprise-propose.md) décrit la convention retenue pour la deuxième lecture.

**Porte R4 en échec (FAIL).** La [décision formelle](decision.json) remplace le [constat initial d’indisponibilité](decision-initiale.json). Les 18 fiches et les 60 mesures ont désormais une double lecture Codex et Gemini Neon High. Le [plan des trois thèmes](../plan-pilote-v3-1.json) reste provisoire. Aucune variante supplémentaire n’est autorisée. V3-1 exige un nouveau GO humain.

## Contre-audit après installation du CLI

| Avant arbitrage | [Codex et Neon, officiel](accord-neon.json) | [Codex et Sonnet, exploratoire](accord-sonnet.json) | Seuil officiel |
|---|---:|---:|---:|
| Étiquettes concordantes | 48/60 · 80 % | 44/60 · 73,33 % | ≥ 85 % |
| Kappa des étiquettes | 0,624 | 0,471 | ≥ 0,75 |
| R1 concordants | 17/18 · 94,44 % | 3/18 · 16,67 % | ≥ 85 % |
| Kappa R1 | 0,769 | 0 | ≥ 0,75 |
| Écart des masses, demi-distance L1 | 19,83 pts | 23,72 pts | ≤ 10 pts |
| Biais absolu maximal, strates de 10 fiches ou plus | 10,36 pts | 17,69 pts | ≤ 8 pts |
| Désaccords F3 | 0 | 0 | 0 |
| Désaccords R1 | 1 | 15 | 0 |

Le calcul officiel compare la première lecture Codex A, scellée à `d0556cb`, aux trois réponses `gemini-4-neon-high`. Un contrôleur indépendant a retrouvé ces indicateurs, les ventilations et les empreintes. Aucune réponse Sonnet, GPT B ou du tiers ne participe au résultat officiel. Sonnet classe tous les transferts comme indéterminés et ne propose aucune réorientation. Sur les 60 mesures, les deux lecteurs GPT du premier essai s’accordaient sur 57 étiquettes. Cet accord interne surestimait la reproductibilité entre familles.

**Le résultat résiste au filtre 2027.** Sur 16 fiches et 52 mesures, 41 étiquettes concordent (78,85 %, κ de 0,621), 15 statuts R1 concordent et l’écart moyen de masses atteint 20,38 points. Les écarts par thème atteignent 20,67 points en énergie, 16,50 au travail et 25,25 en Europe. Le pôle Économie, travail et finances réunit 14 fiches. Codex y attribue 10,36 points supplémentaires à la couverture et 10 de moins au hors spectre établi. Les maxima du millésime 2027 (7,875 points) et du mode unique (7,083 points) restent sous le seuil. Aucun acteur n’atteint dix fiches. Les biais par acteur et millésime figurent dans `par_strate` des deux rapports et les [masses comparables](comparables-agy.json) sont calculées séparément.

### Arbitrages à valider avant la reprise

Le [registre complet](arbitrages-agy.json) couvre les 18 fiches, y compris les différences d’instruments et de contraintes R5. Sur les variables officielles, 13 fiches diffèrent. Huit ont déclenché la règle conservatrice de revue des candidatures. Trois nouveaux tiers Codex isolés ont motivé un avis sur la totalité des 60 mesures, sans connaître les désaccords. Toutes les validations humaines restent ouvertes.

| Cas | Point à trancher | Avis du tiers, sans décision automatique |
|---|---|---|
| `P71688e9ef1` · R1 | Une suspension parlementaire de règles européennes indéfinies suffit-elle à prouver une incompatibilité budgétaire ? | Indéterminé. Les versements affectés ne sont pas identifiés. Aucun montant transféré dans les deux lectures. |
| `P7a510b2295` · Niveau 2 | La priorité donnée au parc existant constitue-t-elle une règle commune d’attribution des capacités ? | Candidature écartée par le tiers. La reconduction des exploitants hydrauliques ne définit pas la règle pour les autres capacités. |
| `Peda1e0a9cb` · Niveau 2 | La baisse des taxes et la suppression de l’ordre de mérite déterminent-elles un nouveau système de prix ? | Candidature écartée par le tiers. La formation du prix de remplacement reste inconnue. |

Les [preuves F2 complémentaires](../../../politique/v3/coffre/justificatifs-f2-agy.json) distinguent les extraits primaires et les intitulés R2. Sur les quatre [nouveaux contrôles documentaires](../../../politique/v3/coffre/controle-f2-agy.json), la source comble une lacune sur le partage des cotisations, en précise partiellement deux autres et laisse ouverte la règle de réciprocité industrielle. Les notes scellées restent inchangées. Aucun F3 ni transfert de budget dans les lectures formelles. Les niveaux R5 restent à instruire et les flux des trois scénarios demeurent indéterminés.

**Reprise intégrale requise.** Valider les arbitrages et la [révision proposée du guide](guide-reprise-propose.md). Figer ensuite de nouveaux paquets, enrichis selon un critère uniforme de recherche de pièces primaires. Refaire intégralement les deux lectures en aveugle, y compris sur les cas concordants, et mesurer à nouveau l’accord avant arbitrage. Les 45 cas externes restent fermés. Aucun seuil n’a changé, aucune réévaluation payante lancée.

### Ressources et traçabilité

Le CLI WinGet `agy` 1.6.4 a exécuté un appel par famille et par thème, chaque fois depuis un répertoire vide, sans reprise de conversation. Chaque requête contenait le guide et le seul paquet anonymisé du thème. Les [six scellés](../../../politique/v3/contre-audit/) conservent les textes reçus, les empreintes, les heures et la consommation déclarée. Sonnet 5.5 Low totalise 90 551 jetons dont 19 442 en sortie. Neon High totalise 185 408 jetons dont 120 837 en sortie, réflexion comprise. Ces décomptes du CLI incluent du contexte et du cache et ne constituent pas une estimation du coût facturé. Aucun appel Opus, aucune relance pour quota. Pour Sonnet 01, cinq identifiants de fiche ont été remontés en clés JSON par le décodeur. Le texte brut et les valeurs des notes ont été conservés.

Le rejeu hors ligne utilise `uv run --no-sync python -m scripts.v30_contre_audit`. Les 318 tests Python passent. Le bundle cumulatif `Visions-France-V3-0-contre-audit.bundle` ajoute la reprise au jalon `68a5102`. Les développements ci-dessous conservent le diagnostic antérieur à la disponibilité du CLI. Les décisions de reprise ci-dessus prévalent.

## Historique du premier exercice entre deux lectures GPT

Les agents A et B ont reçu le même [guide](../../../politique/v3/aveugle/guide.md) et les mêmes paquets, dans six contextes distincts. A est la première lecture Codex. B est l’exercice à blanc. Les trois lecteurs T ont ensuite fourni un avis aveugle sur tout le périmètre, sans accès aux deux réponses. Le [résultat exploratoire](accord-exploratoire.json) compare uniquement A et B avant arbitrage. Le partage d’une famille de modèles expose les deux séries aux mêmes erreurs.

| Indicateur | Ensemble | Millésime 2027 seul | Seuil R4 de référence |
|---|---:|---:|---:|
| Fiches et mesures | 18 et 60 | 16 et 52 | — |
| Étiquettes concordantes | 57/60 · 95,00 % | 49/52 · 94,23 % | ≥ 85 % |
| Kappa des étiquettes | 0,911 | 0,901 | ≥ 0,75 |
| Statuts R1 concordants | 18/18 | 16/16 | ≥ 85 % |
| Kappa R1 | 1 | 1 | ≥ 0,75 |
| Écart moyen des masses, demi-distance L1 | 7,22 pts | 6,63 pts | ≤ 10 pts |
| Désaccords F3 ou R1 | 0 | 0 | 0 |

Chaque mesure vaut une unité, divisée en quatre quarts. L’étiquette dominante agrège les variantes couvertes avant départage. Chaque fiche pèse autant dans la moyenne des masses. Hamilton distribue les points restant après troncature, à égalité dans l’ordre couvert, HS établi, U, T. Les F3 sont exclus du dénominateur, qui donne quatre zéros si aucune mesure ne reste. Aucun F3 n’a été invoqué. Les [tests synthétiques](../../../tests/test_v30_masses.py) exercent ces cas limites.

| Série et base | Couvert | HS établi | U indéterminé | T réorienté |
|---|---:|---:|---:|---:|
| A · 18 fiches | 17,83 % | 63,67 % | 3,22 % | 15,28 % |
| B · 18 fiches | 13,17 % | 65,11 % | 4,56 % | 17,17 % |
| A · 2027 | 17,69 % | 61,50 % | 3,63 % | 17,19 % |
| B · 2027 | 13,19 % | 63,88 % | 3,63 % | 19,31 % |

Les moyennes affichées sont arrondies séparément. Chaque vecteur individuel totalise exactement 100. Les [projections](../../../politique/v3/projections/) détaillent quarts, poids, réorientations et conditions. A et B retiennent respectivement 8 et 9 réorientations F1. Chaque occurrence a un propriétaire unique, sans écriture comptable à destination. Aucun budget n’a été importé. Les deux séries donnent 15 statuts non transférables et 3 indéterminés. Les paquets ne comportent aucune preuve de transfert actif, ce qui limite la portée du kappa R1. Les 27 [témoins](../../../politique/v3/coffre/etalonnage.json) gardent un budget nul au sens JSON `null`, y compris les trois contrôles imposés.

## Où les lectures divergent

Le biais est la différence moyenne A moins B en points par masse. Les chiffres par acteur décrivent les lectures d’un petit échantillon de documents, sans permettre de classer les acteurs. Pour chaque acteur, au plus trois fiches sont disponibles.

| Acteur | Fiches | Mesures | Couvert | HS | U | T |
|---|---:|---:|---:|---:|---:|---:|
| DLF | 3 | 11 | 0 | 0 | 0 | 0 |
| Horizons | 2 | 6 | 0 | 0 | 0 | 0 |
| LFI | 3 | 11 | +2 | −2 | 0 | 0 |
| LR | 1 | 3 | +33 | −33 | 0 | 0 |
| Nouvelle Énergie | 3 | 9 | +11 | +0,33 | 0 | −11,33 |
| PCF | 2 | 7 | +6 | 0 | −6 | 0 |
| PS | 1 | 4 | 0 | +12 | −12 | 0 |
| Reconquête | 2 | 6 | 0 | 0 | 0 | 0 |
| Renaissance | 1 | 3 | 0 | 0 | 0 | 0 |
| RN | 0 | 0 | — | — | — | — |
| 2027 | 16 | 52 | +4,50 | −2,38 | 0 | −2,13 |
| Votes et déclarations | 2 | 8 | +6 | +6 | −12 | 0 |
| Législatives 2024 | 0 | 0 | — | — | — | — |

Sur 16 modalités observées, seules trois atteignent les 10 fiches nécessaires au contrôle du biais. Le maximum absolu est de 6 points pour le pôle Économie, travail et finances (14 fiches), 4,50 pour 2027 et 4,25 pour le mode unique (12 fiches), sous le seuil de 8. Deux des quatre pôles sont représentés. Les deux documents hors 2027 portent sur le travail. On ne peut donc pas isoler un effet du millésime de celui du thème ou de l’acteur. Le filtre 2027 retire deux divergences de fraction sans modifier le nombre de divergences d’étiquette.

Les trois changements d’étiquette concentrent des écarts de 33, 33 et 34 points. Sur l’énergie, le tiers distingue la maintenance d’un engagement de prolongation à 60 ou 80 ans. Sur l’Europe, il privilégie la réorientation vers le thème 17 pour la dérogation en matière d’asile. Ces avis restent soumis à décision. Les écarts moyens par thème valent 12 points sur 01, 3 sur 06 et 8,5 sur 18. Le seuil global ne permet pas de conclure à l’uniformité des lectures.

Les [comparaisons sur positions couvertes](comparables.json) utilisent le minimum des poids par variante, sans renormalisation. **Comparaison fragile** au global avec au plus 3 thèmes sur les 6 requis. Sur 18, aucune paire n’est comparable, le recouvrement reste indéfini. Sur 06, le filtre 2027 ramène les deux séries à 6 paires sur les 10 requises. Sur 01, il reste 15 paires en A et 10 en B. Ces dénominateurs diffèrent de celui de l’accord entre lecteurs.

## Sources et décisions à instruire

La [vérification primaire](../../../politique/v3/coffre/verification.json) documente 30 URL accessibles pour 60 mesures, avec dates, localisateurs et empreintes. Elle confirme 58 libellés et en étaye deux partiellement. Sur 18, les contrôles frontaliers sont précisés dans une autre pièce DLF. Le maintien dans le commandement intégré est une inférence à partir d’un entretien de Nouvelle Énergie. Les deux lectures réorientent ces deux mesures. La portée des engagements reste à confirmer.

Les lecteurs ont reçu les intitulés reformulés R2, sans le contexte nominatif. Deux étiquettes F2 dominent dans chaque série, mais A affecte une fraction F2 à deux mesures et B à quatre. Les [justificatifs](../../../politique/v3/coffre/justificatifs-f2.json) relient la phrase lue au passage primaire. Le [contrôle documentaire indépendant](../../../politique/v3/coffre/controle-f2.json) couvre les cinq occurrences distinctes, tiers compris.

- **Lacune du paquet établie** pour la trajectoire énergétique de LFI. Le chapitre source donne des instruments absents de l’intitulé. Ne pas imputer cette lacune au programme. Avant toute publication, instruire une version enrichie symétriquement pour tous, sceller ses entrées et renouveler les deux lectures sur cette version.
- Les pièces du PS et de Renaissance apportent une précision partielle sur l’aide et la priorité de placement. Celles d’Horizons et du PCF ne précisent pas respectivement le dispositif de réalisation et la règle de pénibilité. Une absence dans une pièce ne démontre pas une absence dans le programme entier.

Le [registre d’arbitrage](arbitrages.json) conserve les six divergences de masses et les autres écarts structurés. Douze fiches divergent entre A et B si l’on inclut instruments et qualifications juridiques. Treize mesures diffèrent sur les niveaux R5. Il s’agit d’hypothèses à vérifier. Faute de flux décomposables, les trois scénarios demeurent indéterminés. Les tests R5 vérifient la suspension symétrique et la conservation des coûts inconditionnels.

Les deux premières lectures signalent les mêmes dix candidatures. Trois fiches candidates présentent des divergences de masses et ont été signalées par prudence. Le tiers signale deux candidatures supplémentaires sur le maintien des exploitants en place et la suppression de la décote. Le registre élargi comporte ainsi treize fiches. Aucun vote majoritaire automatique. La validation humaine reste vide.

## Traçabilité et reprise

1. Les journaux du 25 décembre attestent la clôture R1–R7 à `8df777d`. Les jurys [01](../../jury/01-energie-climat.json) et [12](../../jury/12-fiscalite-finances-publiques.json) donnent chacun 4/5. La [synthèse](../../jury/synthese.json) et le [contre-audit](../contre-audit-consolidation.json) concluent à `SOLID` après consolidation GPT isolée à `2a0a1a0`. Sept empreintes concordent. Les besoins horaires, assiettes fiscales, économies de P2 et effets distributifs restent incertains. Seul P1 stabilise la dette en 2037 après décision complémentaire. La référence historique conserve son état antérieur.
2. Le [gel](../../../politique/v3/partition_gelee_v3.json) à `6166421` est reproductible en ordre inverse. Ses 176 groupes sont entiers. Les 108 fiches de découverte incluent les 18 du pilote. Les 90 autres restent hors qualification. Les 27 témoins servent à l’étalonnage. Les 45 externes restent scellées jusqu’après conception, même après un futur GO.
3. Le [tirage](../../../politique/v3/coffre/tirage.json) à `f3fab63` précède la notation. Les quatre premiers rangs globaux sur 18 dépassent 20 %. L’union des tirages par marge et global sélectionne 15 fiches. L’extension à 18 couvre toutes les modalités rares, les intersections et les candidatures. Les [traces](executions.json) relient les neuf réponses aux trois empreintes. Le contrôle indépendant a reproduit rangs, effectifs et métriques. Les contextes étaient isolés par consigne et sans historique partagé. Les identifiants sont pseudonymes et les formulations peuvent être reconnues. Le dépôt commun ne constitue pas un cloisonnement matériel.
4. Pour la lecture Gemini Neon high, fournir dans un environnement isolé uniquement le guide et le JSON du thème dans [aveugle](../../../politique/v3/aveugle/). Exclure le reste du dépôt, y compris le coffre, le code de dérivation des identifiants et les présents résultats. Contrôler les empreintes, sceller chaque réponse avant rapprochement, comparer à A sur les mêmes octets. Garder B et T hors calcul officiel. Toute nouvelle version documentaire constitue une nouvelle série complète.
5. Si un seuil formel échoue, inscrire `FAIL`, arbitrer tous les désaccords, réviser le guide sous nouvelle version et recommencer intégralement. Tout différend F3, R1 ou de candidature exige un nouveau tiers aveugle et une validation humaine. Le jury indépendant a recommandé de conserver le plan provisoire. Les réserves sur la réciprocité du retrait, le retour possible de 01 au niveau 0 et les droits des héritiers ont été intégrées. Aucun test externe, aucun plan global et aucun démarrage V3-1.

Le rejeu local utilise `uv run --no-sync python -m scripts.v30_paquets`, `uv run --no-sync python scripts/v30_temoins.py` puis `uv run --no-sync python -m scripts.v30_pilote`. Les scripts vérifient les scellés existants. Le rapport d’accord du commit `d0556cb` peut être recalculé indépendamment du tiers.

Les [validations locales](validations.json) couvrent les six contrôles du corpus et de la synthèse, les 313 tests Python, les 30 tests web et les builds Vite et Cloudflare. Les deux sorties de l’agrégation restent identiques aux fichiers consolidés. Le bundle cumulatif `Visions-France-V3-0.bundle` reprend la consolidation depuis `8df777d`, puis les jalons V3-0. Aucun push ni déploiement.
