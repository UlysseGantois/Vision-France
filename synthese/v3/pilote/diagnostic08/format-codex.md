# Format de consignation sectorielle

Applique le guide c.md et ajoute le test de chaque paire et de chaque retrait. Un objet JSON par lot, clés de premier niveau = titres exacts du catalogue. Valeur par thème selon cet exemple de structure (tous les textes en français naturel).

```json
{
 "paires":[["code1",1,"code2",2,"Cas précis. Décisions divergentes à circonstances identiques.","Principe en jeu"]],
 "retraits":{"code1":"Ce qui disparaîtrait même en combinant les trois autres et pourquoi."},
 "lecture":"Réponse aux dilemmes, chevauchements, limites. Nomme les codes concernés.",
 "pistes":[{"idee":"Règle manquante possible","cas":"Qui perd quoi dans le cas hypothétique","objection":"Meilleure combinaison compatible par codes, limites et refus","variation":"Variation, frontière et contre-exemple","cloture":"Preuve de clôture","portee":"Priorité, axe ou instrument, mécanismes possibles et inconnues"}]
}
```

Six paires non orientées uniques et quatre retraits par thème. Les entiers désignent le numéro du mécanisme probant pour chaque membre (base 1). « séparation non démontrée » si besoin. Distingue une différence de priorité sous contrainte et une interdiction. Ne déduis aucun droit d'un silence. Pistes libres, liste vide admise. Reste concis, une phrase par champ si possible. N’ajoute rien d’extérieur au paquet. Pour lire tout le paquet de ton lot sans troncature utilise par exemple Get-Content -Raw -Encoding UTF8 via functions.exec avec max_output_tokens 24000 et pragma // @exec: {"max_output_tokens":24000}. Valide ton JSON temporaire puis renomme-le. Aucun autre fichier à modifier.
