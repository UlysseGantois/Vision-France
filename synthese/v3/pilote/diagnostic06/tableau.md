# Comparaison avant arbitrage

Le [calcul structuré](statistiques.json) contient les données par fiche, deux périmètres et les matrices complètes. A désigne Codex et G Gemini. Les nombres décrivent leurs réponses sur les mêmes pièces de découverte. Le seul verdict officiel est l’échec .02. Les contrôles gelés interdisent toujours la publication des trois éditions suivantes.

| Édition | Étiquettes /60 | Accord | κ | R1 /18 | Accord | κ R1 | MAE calculable (n) | MAE commune (17) | Δ F3 / R1 / N2 binaire |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| .02 officiel | 53 | 88,33 % | 0,811 | 17 | 94,44 % | 0,852 | 15,17 (18) | 15,29 | 0 / 1 / 2 |
| .03 diagnostic | 53 | 88,33 % | 0,746 | 15 | 83,33 % | −0,080 | 10,67 (18) | 10,53 | 0 / 3 / 1 |
| .04 diagnostic | 54 | 90,00 % | 0,769 | 16 | 88,89 % | −0,059 | **9,71 (17, partiel)** | 9,71 | 0 / 2 / 1 |
| .05 diagnostic | 54 | 90,00 % | 0,745 | 16 | 88,89 % | 0,000 | 11,83 (18) | 11,76 | 0 / 2 / 1 |

**Repères R4.** Pour les étiquettes et R1, au moins 85 % et κ ≥ 0,75. Pour les masses, MAE ≤ 10 points. Pour chaque composante, biais absolu ≤ 8 points sur les strates R4 d’au moins dix fiches calculables. Aucun désaccord F3 ou R1 toléré. Le protocole exige un tiers sur les candidatures en litige. Aucune exclusion F3 dans les 240 paires de mesures, aucune possibilité d’apprécier la détection d’un F3. Le κ d’une variable constante identique des deux côtés est indéfini (`null`).

**Dénominateurs.** À chaque édition, 60/60 paires pour étiquette et F3, 18/18 pour R1 et déclaration N2. Aucun retrait pour réserve de fond. Pour les masses et biais, une seule fiche exclue en .04, `P6854b3ed6a` (2027, énergie). Les quatre preuves de sa première mesure et les trois décisions de calcul ne coïncident pas. L’étiquette reste lisible. Les trois autres incidents ne touchent ni les décisions ni les quarts vérifiés. L’intersection écarte cette fiche des masses aux quatre dates. Les autres indicateurs gardent leur propre intersection complète. Les sous-groupes par texte et les résultats communs sur 17 sont descriptifs et partiels.

### Ce que cachent les taux bruts

Matrice des étiquettes au format compact, lignes A et colonnes G. C désigne couvert, H hors spectre établi. Toutes les cellules omises, dont F3, valent zéro.

| Édition | C→C | C→H | C→F2 | H→C | H→H | H→F2 | F1→F1 | F1→H | F2→F1 | F2→H | F2→F2 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| .02 | 16 | 4 | 1 | 1 | 28 | 0 | 7 | 1 | 0 | 0 | 2 |
| .03 | 4 | 2 | 0 | 1 | 40 | 0 | 6 | 2 | 1 | 1 | 3 |
| .04 | 1 | 0 | 0 | 3 | 41 | 0 | 8 | 2 | 0 | 1 | 4 |
| .05 | 0 | 0 | 0 | 4 | 43 | 1 | 7 | 1 | 0 | 0 | 4 |

En .05, A ne donne aucune dominante couverte. G en donne quatre. Les 43 doubles H portent l’essentiel de l’accord. Le κ corrige l’accord attendu d’après les fréquences marginales, ce qui explique sa baisse malgré une étiquette commune de plus qu’en .02. Il ne teste pas la justesse des motifs.

| Édition | R1 I/I | I/N | N/I | N/N | N2 oui A / G | Deux oui |
|---|---:|---:|---:|---:|---:|---:|
| .02 | 4 | 1 | 0 | 13 | 12 / 10 | 10 |
| .03 | 15 | 1 | 2 | 0 | 16 / 17 | 16 |
| .04 | 16 | 1 | 1 | 0 | 16 / 17 | 16 |
| .05 | 16 | 2 | 0 | 0 | 16 / 17 | 16 |

I signifie « indéterminé » et N « non transférable ». Les deux statuts actifs restent absents. En .05, A répond I partout. L’accord attendu est exactement 16/18, égal à l’accord observé. Les κ légèrement négatifs de .03 et .04 portent sur très peu de réponses minoritaires. Ils ne démontrent aucune opposition systématique.

**Niveau 2.** En .02, divergence sur barrages et retraites. En .03–.05, divergence récurrente sur la fiscalité énergétique. Les doubles oui ne certifient jamais la même liste de règles. En .05, la fiche `Pd4405f2b56` rapproche les deux familles sur le plancher, tandis que G ajoute âge et décote comme motifs autonomes. Sur `P6043c6b555`, la dérogation commune et le mandat commercial ajouté par A sont distincts. L’[inventaire](obligations.json) renvoie aux deux textes complets par fiche. Noyaux minimaux et différences saillantes sont une lecture éditoriale. Aucun κ de l’identité des règles n’est calculable à partir d’un seul booléen par fiche.

### Où les écarts se forment

| Thème | .02 | .03 | .04 | .05 |
|---|---:|---:|---:|---:|
| 01 · 20 mesures, 6 fiches | 19 · 10,50 | 15 · 18,67 | 15 · 23,20 (5) | 18 · 11,83 |
| 06 · 27 mesures, 8 fiches | 23 · 16,00 | 27 · 1,50 | 27 · 2,00 | 25 · 9,38 |
| 18 · 13 mesures, 4 fiches | 11 · 20,50 | 11 · 17,00 | 12 · 8,25 | 11 · 16,75 |

Chaque cellule indique les étiquettes communes puis la MAE. Retirer tout le lot 01 à cause de l’homonymie laisse en .05 36/40 accords, κ 0,751 et 11,83 points sur 12 fiches. Le constat sur les masses résiste. Le franchissement marginal du seuil κ est sensible au périmètre.

| Millésime 2027 seul | Étiquettes /52 | κ | R1 /16 | κ R1 | MAE (n) |
|---|---:|---:|---:|---:|---:|
| .02 | 47 | 0,848 | 15 | 0,846 | 14,69 (16) |
| .03 | 45 | 0,724 | 13 | −0,091 | 11,25 (16) |
| .04 | 46 | 0,747 | 14 | −0,067 | 11,00 (15) |
| .05 | 47 | 0,774 | 14 | 0,000 | 11,00 (16) |

Les deux fiches de votes et déclarations ont des MAE de 19, 6, 0 et 18,5 points. Aucun millésime législatif 2024 ici. Neuf acteurs ont une à trois fiches chacun. Aucun classement ou biais propre à un acteur ne peut en être déduit. Les ventilations et biais signés sont sous `donnees.calculable.<édition>.strates` et `donnees.commun`, pour thème, acteur, millésime, pôle et mode.

| A moins G, points | Couvert | H | F2 | F1 | Maximum absolu sur strates éligibles |
|---|---:|---:|---:|---:|---:|
| .02 | +6,28 | −2,72 | −5,44 | +1,89 | 6,43 |
| .03 | +2,50 | −6,06 | +2,11 | +1,44 | 7,56 |
| .04 (17) | −2,47 | −2,88 | +1,47 | +3,88 | 5,08 |
| .05 | −4,67 | +2,50 | −0,67 | +2,83 | 6,00 |

Les strates éligibles sont 2027, le pôle Économie, travail et finances et le mode unique. Des différences de signes contraires s’annulent dans ces moyennes.

### À pièces constantes et après enrichissement

Les comparaisons portent sur les intitulés et précisions réels par identifiant. Les groupes de mesures sont distincts des groupes de fiches entières. `donnees.evolution` précise chaque champ modifié et chaque variation de distance. Une fiche est enrichie dès qu’une de ses mesures l’est.

| Transition | Mesures constantes, accords | Mesures modifiées, accords | MAE fiches constantes | MAE fiches modifiées |
|---|---|---|---|---|
| .02 → .03 | 44 → 43 sur 50 | 9 → 10 sur 10 | 14,50 → 8,70 (10) | 16,43 → 13,14 (7) |
| .03 → .04 | 53 → 54 sur 60 | aucune | 10,53 → 9,71 (17) | aucune |
| .04 → .05 | 42 → 44 sur 47 | 12 → 10 sur 13 | 13,00 → 11,29 (7) | 7,40 → 12,10 (10 sur 11) |
| .02 → .05 | 32 → 37 sur 38 | 21 → 17 sur 22 | 17,60 → 9,20 (5) | 14,33 → 12,83 (12 sur 13) |

Les treize enrichissements ciblent des difficultés déjà observées. Guide, format, contexte et contrôle ont également changé. Même à texte constant, une hausse de 34 points sur `P71688e9ef1` et une baisse de 33 sur `P84ddd13a29` entre .04 et .05 se compensent presque. Les variations ne mesurent aucun effet causal.

### Sensibilité aux fractions et aux fiches

| Édition | Avant compression | Avant Hamilton | Après Hamilton | MAE si une fiche retirée | Même dominante, écart ≥ 2 quarts |
|---|---:|---:|---:|---:|---:|
| .02 | non observable | 15,05 | 15,17 | 13,59–16,06 | 2 |
| .03 | 10,68 | 10,65 | 10,67 | 8,35–11,29 | 2 |
| .04 partiel | 10,13 | 9,80 | 9,71 | 8,25–10,31 | 3 |
| .05 | 11,96 | 11,81 | 11,83 | 10,53–12,53 | 3 |

Le partage égal des décisions précède leur compression en quatre quarts par mesure. Hamilton arrondit ensuite le vecteur de fiche à 100. La distance est la moitié de la somme des quatre écarts absolus, moyennée à poids égal par fiche. En .04 le passage sous 10 est sensible à la compression. En .05 ni la suppression de l’arrondi ni le retrait d’une seule fiche ne suffisent.

En .05, `P71688e9ef1` (34), `P7a510b2295` (33) et `P6043c6b555` (33) expliquent 100 des 213 points cumulés. Dans les trois cas, une mesure entière change de destination. Les trois grands écarts cachés concernent `P5ba579578a-2` (moitié F1 chez A), `P71c70af977-4` (moitié F2 chez G) et `P8f1945a6f8-2` (moitié F2 chez A). L’autre lecture est entièrement H. En .02, 17 accords diffèrent par destination, dont 16 sur les masses et un entre variantes à masse constante. Les détails, contributions et retraits figurent sous `donnees.fiches`.
