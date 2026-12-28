# V3-0 · Revue des réponses humaines du 26 décembre 2026

**R4 reste en échec. La campagne et V3-1 restent fermées.** La dernière mesure officielle est celle de V3-0.2. V3-0.3 a préparé un guide et des pièces. Cette revue leur ajoute un dossier de décisions séparé. Aucune nouvelle notation, aucune modification du guide, des paquets, des scellés ou du plan.

## Ce qui a été décidé

Les [réponses originales](reponses.md) sont reliées aux [neuf questions](../reprise03/arbitrages.md) dans les [arbitrages datés](arbitrages.json). Le [registre des deux éditions](registre.json) conserve les différences et renvoie à leurs preuves.

| Points | Décision humaine et portée |
|---|---|
| 1 et 4 | **Indéterminé à titre provisoire, sans montant repris.** Le tarif de vente de 110 €/MWh ne tranche pas le sort du prêt de construction. Le refus d’une obligation européenne n’établit pas à lui seul la perte d’une aide. Ce traitement règle la présentation actuelle des deux désaccords R1, sans modifier les lectures historiques. |
| 2, 3 et 5 | Le porteur demande d’évaluer la distance aux quatre variantes et accepte sous condition une future reprise de la méthode V1/V2. Le [contre-examen](traitements.md) propose de garder à l’étude le titre d’exploitation des barrages et le minimum de pension, puis de différer le veto sur les 32 heures et la règle de prix de remplacement. L’accord de principe sur la méthode ne tranche pas chacun de ces cas. |
| 6 et 7 | À laisser en attente. Il manque la ventilation des versements et retours européens et les conditions du versement individuel au premier emploi. La [recherche européenne](europe.md) distingue les sanctions, les crédits suspendus et les obligations restant dues. |
| 8 et 9 | À laisser en attente. Le traitement commun des 256 différences de champs hors litiges directs reste à valider avec ses exceptions. Le partage égal et la priorité au couvert à reste égal demeurent des choix de méthode. Aucune recherche ne peut les approuver à la place du porteur. |

Les points encore ouverts interdisent de clore humainement le registre. Aucun appel de notation, aucun import, aucun nouveau gel formel. Les 45 fiches de validation externe restent réservées. Les 72 variantes historiques demeurent intactes.

## Mesure conservée avant arbitrage

| Périmètre .02 | Fiches | Étiquettes communes | κ | R1 commun | κ R1 | Écart moyen des masses |
|---|---:|---:|---:|---:|---:|---:|
| Ensemble | 18 | 53/60 | 0,811 | 17/18 | 0,852 | 15,17 points |
| Millésime 2027 seul | 16 | 47/52 | 0,848 | 15/16 | 0,846 | 14,69 points |

Le plafond préenregistré reste de 10 points. Les [ventilations, biais et calculs](../reprise03/rapport.md) demeurent ceux du [diagnostic rejoué](../reprise03/diagnostic.json). La réponse sur R1 n’efface ni la divergence initiale ni l’écart moyen. Aucune extrapolation au corpus complet.

## Vérifications et reprise

Le bundle précédent `Visions-France-V3-0-3.bundle` a été vérifié sur `8df777d`, puis extrait en dépôt isolé. Sa tête `8aadb2b` descend de `016d226`. Les 676 fichiers suivis correspondent au contenu local initial après normalisation des fins de ligne, 75 étant différents à l’octet sur ce seul point. Les sept bundles déjà présents restent séparés. Le dépôt principal protège son répertoire Git. Livraison cumulative locale dans `Visions-France-V3-0-revue.bundle`, sans publication.

Depuis la racine, les trois commandes suivantes relisent les preuves sans lancer de lecteur. La troisième contrôle aussi les deux registres historiques, les références des neuf questions et les pertes d’arrondi.

```powershell
uv run --no-sync python -m scripts.v30_diagnostic03
uv run --no-sync python -m scripts.v30_gel03
uv run --no-sync python -m scripts.v30_revue
```

Les contrôles des manifestes avec options strictes, des alignements complets sans balayage HTTP, de la synthèse, du passage budgétaire, des trajectoires et de l’agrégat ont réussi. **407 tests Python et 30 tests web réussis**, builds Vite et Cloudflare locaux réussis. Voir le [contre-audit indépendant](contre-audit.md). Les commandes administratives agy ont confirmé la présence de `gemini-4-neon-high` et indiqué 45 % de quota Gemini hebdomadaire et 100 % sur cinq heures au moment du contrôle. Aucun appel agy de génération. Vérifier à nouveau avant toute campagne.

Pour reprendre, conserver cet instantané. Relier les nouvelles réponses aux points encore ouverts dans un dossier distinct. Si un document transmis aux lecteurs ou le guide change, créer une nouvelle édition et refaire essais et jury. Sinon, après clôture effective et autorisation humaine de campagne, établir un gel formel distinct lié à l’empreinte du gel préparatoire et aux décisions. Conserver les conditions d’isolement, les six scellés, les traces, la règle d’arrêt au premier refus de quota et les seuils R4 du [mandat de reprise](../reprise03/prompt.md). Aucun GO implicite.
