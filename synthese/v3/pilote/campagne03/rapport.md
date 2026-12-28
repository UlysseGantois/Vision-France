# V3-0 · Campagne unique sur les pièces V3-0.3

26 décembre 2026 · [Validation humaine](validation.json) · [Gel formel](../../../../politique/v3/campagne03/gel-formel.json) · [État vérifiable](etat.json) · [Revues par occurrence](revues.json) · [Contre-audit](contre-audit.md)

**Les deux familles ont terminé. La comparaison est suspendue avant calcul.** Onze des douze revues restent ouvertes. Les réponses et les traces sont conservées en l’état. Le dernier résultat officiel demeure le [FAIL de V3-0.2](../reprise02/accord.json), avec un écart moyen de 15,17 points pour une limite de 10. Les [ventilations et la sensibilité 2027 précédentes](../reprise03/rapport.md) restent historiques. Aucun score, même partiel, n’a été calculé pour la nouvelle campagne. Aucun passage à V3-1.

## Ce qui a été résolu

La confirmation humaine porte sur les cinq traitements proposés et une seule campagne V3-0. Elle clôt le traitement des **262 différences de champs** du [registre antérieur](../revue-humaine/registre.json), soit 110 puis 152. La décision par numéro complète les motifs, les pièces, les objections et les réponses antérieures sans modifier cet instantané. Le titre d’exploitation des barrages et le minimum de pension restent à instruire sous condition d’irréductibilité. Le veto sur l’extension des 32 heures et le remplacement de la règle de prix sont différés. Les incertitudes sur les financements et le premier emploi sont conservées. Aucun transfert, ajout ou changement de seuil.

Le bundle précédent a été vérifié sur la base protégée `8df777d`, avec tête `6995d58` et sans écart local de contenu Git. Le diagnostic, le gel préparatoire et la revue humaine ont été rejoués. Le nouveau gel formel `c676fd1f` lie les empreintes du gel préparatoire, du registre et de la confirmation. Aucune modification du guide ou des trois paquets. Les 45 fiches de validation externe restent fermées.

## Livraison des lectures

Trois contextes Codex isolés `gpt-6.3-astra/high` sans historique et trois conversations `gemini-4-neon-high` distinctes. Les lecteurs ont reçu les deux mêmes contenus pour chaque thème. Codex a lu deux fichiers et déposé son JSON. Gemini a reçu deux blocs UTF-8 dans un seul message par conversation, en répertoire vide, sans reprise de session. Les traces Gemini attestent un seul tour et uniquement des événements d’entrée et de réponse. Les quotas Gemini affichaient 45 % sur la semaine et 100 % sur cinq heures avant le lancement. Aucun refus ni remplacement. Les trois compteurs Gemini totalisent 293 588 jetons. Aucun compteur consolidé Codex disponible.

| Thème | Fiches par famille | Mesures par famille | Lots reçus |
|---|---:|---:|---|
| Europe et politique étrangère | 4 | 13 | A18, G18 |
| Énergie et climat | 6 | 20 | A01, G01 |
| Travail et retraites | 8 | 27 | A06, G06 |

Les [six textes bruts](../../../../politique/v3/campagne03/bruts/), [traces d’exécution](../../../../politique/v3/campagne03/traces/) et [journaux de calcul](../../../../politique/v3/campagne03/controle/) sont séparés. Le texte de réponse de Gemini est extrait sans réécriture du champ de réponse. Les fichiers de contrôle couvrent les 120 occurrences et les deux départages. Aucun écart entre les quarts déclarés et les décisions consignées. La cohérence du calcul ne démontre ni l’autonomie des décisions ni la preuve d’une procédure.

## Pourquoi la comparaison s’arrête

- **Neuf occurrences juridiques mixtes.** Une clôture limitée au chemin documenté et au refus sur A01/P7a510b2295-3. Huit autres restent sans preuve suffisante. Le retrait du commandement de l’OTAN illustre la difficulté. Des éléments historiquement vérifiables ont été ajoutés de mémoire à une lecture censée se limiter au paquet. La [vérification extérieure](verification-otan.md) ne répare pas cette asymétrie. Sur les horaires, l’annonce d’une négociation ne garantit pas une durée déterminée en cas de refus.
- **Trois compressions.** A01/P6854b3ed6a-1 perd 1/5 de quart hors spectre. G01/P05a0fa53dc-2 et G01/P6854b3ed6a-1 perdent chacune 1/3 de quart couvert. Inverser le départage ne modifie aucune des trois répartitions. Aucune décision ni destination ne disparaît. Les trois réserves de fond concernent la nature du secours, l’autonomie d’une économie affectée et le périmètre d’un objectif énergétique. Le contrôle arithmétique est clos.
- **Aucun rapprochement autorisé.** En vertu du [mandat](../reprise03/prompt.md), tant qu’une revue reste ouverte, les six bruts ne suffisent pas pour produire des projections et comparer. Aucun désaccord nouveau F3, R1 ou Niveau 2 n’a donc pu être établi ou écarté par comparaison. Aucun tiers de notation sollicité. Les contrôleurs documentaires ne remplacent pas ce tiers.

## Résolution possible dans un prochain travail V3-0

Le problème ne demande pas au porteur de préciser le programme d’un parti. Il faut d’abord distinguer ce qu’une pièce annonce de ce qu’une expertise juridique extérieure pourrait ajouter. Pour chaque réserve du [registre de contrôle](revues.json), la seule levée possible à pièces constantes serait de montrer, texte à l’appui, que l’objection est infondée sans réécrire la réponse. Les contrôles indépendants n’ont pas permis cette levée globale.

Si de nouvelles pièces ou consignes sont nécessaires, préparer une édition distincte avec essais et jury avant toute autre campagne. Trois tests prioritaires découlent du contre-audit.

1. Vérifier si une voie, une autorité et un délai sont effectivement écrits. Sur une fiction avec deux actes autonomes, retirer le premier et contrôler que le lecteur indique ce qui subsiste du second, ou que cette conséquence est inconnue.
2. Montrer si la recette reste applicable quand la dépense disparaît. Une économie réaffectée ne démontre pas à elle seule une suppression autonome. Tester les deux sens avant de choisir le nombre de décisions.
3. Distinguer une cible électrique d’une cible portant sur toutes les énergies. Exiger une justification du domaine commun avant d’examiner l’arrondi. Conserver les inconnues si le dossier ne permet pas de trancher.

Ces pistes ne modifient aucun document transmis. L’autorisation de campagne est consommée. Aucune correction des réponses, aucune nouvelle tentative et aucune publication.

## Reproduction locale

```powershell
uv run --no-sync python -m scripts.v30_diagnostic03
uv run --no-sync python -m scripts.v30_gel03
uv run --no-sync python -m scripts.v30_revue
uv run --no-sync python -m scripts.v30_campagne03
```

La troisième commande reproduit l’instantané antérieur encore ouvert. La quatrième contrôle la validation ultérieure et les nouveaux scellés. Un code de sortie nul atteste la reproduction de la suspension. Les contrôles des manifestes, des alignements sans balayage HTTP, de la synthèse, du passage budgétaire, des trajectoires et de l’agrégat passent. 417 tests Python, 30 tests web et deux builds locaux réussis. Livraison cumulative locale dans `Visions-France-V3-0-campagne03.bundle`.
