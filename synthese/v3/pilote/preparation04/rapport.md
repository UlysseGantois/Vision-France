# V3-0 · Préparation de la quatrième lecture

**Le prochain choix porte sur la méthode et sur l’autorisation d’une nouvelle campagne.** Les [deux décisions](arbitrage.md) tiennent sur une page. Aucun arbitrage n’a été enregistré. La dernière mesure officielle reste celle de [V3-0.2](../reprise02/accord.json), en échec avec un écart moyen de 15,17 points pour une limite de 10 et un désaccord sur la reprise budgétaire. Aucun résultat de comparaison pour la campagne 03.

## Pourquoi conserver la suspension

Les six lots sont intacts. Sur les douze cas signalés, la seule clôture acquise concerne le gel des appels d’offres et le droit applicable après promulgation dans les limites déjà documentées. Les onze autres objections tiennent à pièces constantes. Les résoudre en complétant les réponses de mémoire détruirait les conditions de la lecture indépendante.

Le [registre d’examen](examen.json) fournit pour chaque occurrence une citation du paquet, une citation du motif, le contre-exemple et le complément nécessaire. Leur présence a été contrôlée dans le fichier du lot concerné. Dans le [gel préparatoire](../../../../politique/v3/preparation04/gel.json), les pointeurs de `examen` visent respectivement `politique/v3/reprise03/aveugle/<thème>.json` et `politique/v3/campagne03/bruts/<lot>.txt` décodé en JSON. Le registre historique comporte des caractères dégradés. Les nouvelles observations sont rédigées séparément à partir des passages intacts.

| Réserves ouvertes | Ce que la pièce ne prouve pas | Contrôle ajouté |
|---|---|---|
| 8 sur les procédures | Une annonce ou un calendrier n’identifie pas nécessairement l’acte, l’autorité ni la règle de repli. | Citer chaque voie, décrire son refus et les effets sur les autres décisions. Maintenir les conditions non classables. |
| 1 sur une réaffectation | La baisse reste-t-elle exigible si toutes les commandes tombent ? | Retirer ensemble les dépenses puis retirer la ressource. Distinguer prescription et exécution. |
| 2 sur le domaine énergétique | La publication des émissions ne prouve pas le combustible. Une cible électrique ne détermine pas tous les usages. | Vérifier le périmètre, la date et le sacrifice avant les quarts, avec un cas où une cible est atteinte et l’autre échoue. |

Le calcul des trois arrondis est documenté. La question restante porte sur les décisions qui entrent dans le calcul. La règle des quarts, la priorité de départage et les seuils R4 restent inchangés.

## Ce qui est prêt

La [grille V3-0.4](../../../../politique/v3/preparation04/aveugle/guide.md) et les trois paquets sont isolés dans une édition préparatoire non diffusable. Dans les paquets, seule la version change. Le [contrôle de trace](../../../../scripts/v30_trace04.py) vérifie les citations, les décisions avant arrondi, les branches, les effets croisés, les appuis historiques et le départage inverse. Il ne valide pas le sens des citations. Le [contre-audit](contre-audit.md) précise les essais fictifs, les défauts et les corrections. Le [jury](jury.md) se prononce sur la préparation seule.

L’[instruction contradictoire](instruction.md) teste la meilleure combinaison des quatre historiques pour la sortie d’un engagement, le titre d’exploitation des barrages et le minimum de pension. Elle indique ce qui ferait écarter chaque piste. Aucune variante, aucune décision de niveau, aucune modification du [plan provisoire](../../plan-pilote-v3-1.json).

## Reprise technique

Depuis la racine, ces commandes rejouent les deux jalons en lecture seule.

```powershell
$env:UV_CACHE_DIR = Join-Path (Get-Location) '.uv-cache'
uv run --no-sync python -m scripts.v30_campagne03
uv run --no-sync python -m scripts.v30_preparation04
uv run --no-sync pytest -q -p no:cacheprovider tests/test_v30_trace04.py tests/test_v30_preparation04.py
```

Le premier succès reproduit la suspension. Le second contrôle l’empreinte de l’état antérieur, les douze examens, les essais, les pièces, le guide et les interdictions du jalon. Le gel préparatoire ne vaut jamais autorisation. La base du bundle cumulatif reste `8df777d`, sa reprise est `6c91f1c`. Livraison locale `Visions-France-V3-0-preparation04.bundle`.

Après décisions explicites seulement, créer un gel formel distinct lié à l’empreinte du gel préparatoire et à la réponse du porteur. Préparer l’import dans un espace distinct et tester son arrêt sur lot incomplet, trace incohérente, réponse tronquée, doublon de contexte ou revue encore ouverte. Vérifier la capacité de réponse du plus grand lot et les quotas. Ne transmettre aux lecteurs que le guide et le seul paquet correspondant, dans des contextes neufs. Conserver chaque brut et sa trace séparément. Ne jamais présenter les essais, les motifs antérieurs ou les arbitrages aux lecteurs. Les 45 fiches de validation externe restent fermées. Aucun lancement de V3-1.
