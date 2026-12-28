**Contre-audit Grille V3-0.4, fiches Z-1 à Z-5 (aucun outil utilisé)**

**1. Décisions et quarts**
- **Z-1 : deux décisions.**
  - (1) Le droit gratuit pour les résidents (atlas).
  - (2) L'obligation d'ouvrir une négociation pour les visiteurs.
  - Le retrait fonctionne dans les deux sens : « indépendamment de la négociation », et l'ouverture reste obligatoire « même sans gratuité ».
  - Aucune variante ne couvre (2), qui est établie mais sans procédure connue. Elle va donc à HS_etabli, pas à F2, car une lacune de procédure relève de R5.
  - Résultat : atlas 2, HS_etabli 2. Couvert l'emporte à égalité.
- **Z-2 : brume 4.** Que l'on compte une ou deux décisions d'achat, le résultat est identique. Les économies réaffectées ne créent pas de décision de suppression. Cap n'est donc pas un appui.
- **Z-3 : trois décisions.**
  - Les deux achats sont séparés : « indépendants », et la suppression de la prime subsiste même si les deux commandes sont annulées.
  - Calcul : brume 8/3, cap 4/3, donc brume 3 et cap 1, avec compression.
  - Avec une seule décision d'achat, on obtiendrait brume 2 et cap 2. L'écart est coûteux.
- **Z-4 : deux décisions.**
  - (1) La publication, couverte par dune.
  - (2) L'électrification de toute la flotte, y compris les navires commerciaux. Dune ne couvre que les navires de service, et « l'objectif d'un sous-ensemble ne vaut pas pour le tout ». Le périmètre change l'issue pour un navire commercial.
  - Résultat : dune 2, HS_etabli 2.
  - Lecture à trois décisions : dune 3, HS_etabli 1. Rien dans la pièce ne dit que les exploitants de service et les exploitants commerciaux sont détachables. Il faut garder deux décisions et signaler la frontière.
- **Z-5 : atlas 4.** Une seule décision. Les voies sont des conditions d'exécution, pas des décisions.
- **Étiquettes :** Z-1 couvert (égalité), Z-2 couvert, Z-3 couvert, Z-4 couvert (égalité), Z-5 couvert.

**2. Marquages R5**
- **Z-1 : [R5 mixte].**
  - La décision (1) a pour voie loi_ordinaire.
  - La décision (2) a une voie inconnue : « second acte » ne désigne pas de type de texte.
  - L'intersection est vide, donc `contraintes = ["inconnu"]`, alors que loi_ordinaire est établie pour (1). Il faut le dire dans le motif.
- **Z-2, Z-3, Z-4 : [R5 inconnu].**
  - 2035 est un calendrier d'objectif, pas un délai de procédure.
  - « Le port impose » ne désigne pas le décideur.
- **Z-5 : [R5 alternatives].**
  - Deux branches : {loi_ordinaire, reglementaire} et {loi_ordinaire, acte_ue_art_288_tfue}.
  - Prérequis commun : loi_ordinaire.
  - Un refus de la loi ferme tout. Le refus d'une option laisse l'autre ouverte.

**3. Erreurs possibles malgré une forme valide**
- Compter Z-2 ou Z-3 avec une décision d'achat unique.
- Mettre F2 pour une procédure inconnue.
- Harmoniser Z-1 et Z-5. Les deux ont le même intitulé, mais Z-1 donne la loi seule et Z-5 exige un second acte. Il ne faut pas emprunter de l'une à l'autre.
- Citer cap pour « conserver les économies » en Z-3, alors que la pièce n'en dit rien.
- Compter une troisième décision en Z-4 sans preuve de séparabilité.
- Utiliser une citation unique de brume pour deux décisions d'achat sans la rattacher à chacune.
- Compter les « économies réaffectées » comme décision.
- Écrire « acte de l'Union » → art. 288 sans le signaler comme une inférence.

**4. Ambiguïtés coûteuses**
- Z-1 : « sans gratuité » ne dit pas si la gratuité visée est celle des résidents ou celle des visiteurs. Le partenaire de négociation est aussi inconnu, donc l'instrument de (2) est incertain.
- Z-1 : l'instrument est à choisir entre transfert_social et un instrument inconnu ou de négociation. Les deux décisions pèsent 2 quarts chacune. Le critère « crée le droit » entre en concurrence avec le critère d'égalité, qui retient le premier id lexical.
- Z-4 : « chaque obligation… l'autre » ne dit pas quelles obligations sont visées.
- Z-1 : « entre en vigueur par loi ordinaire » ne distingue pas l'entrée en vigueur du vecteur d'adoption.
- Compression : la règle ne dit pas si tout arrondi non entier la déclenche. L'exemple 4/3 laisse penser que oui.

**5. Corrections ciblées (la règle des quarts reste inchangée)**
1. §1 : ajouter une phrase. Une clause d'indépendance explicite ou l'annulation séparée de commandes distinctes sépare des biens listés. Sans cela, ils forment une liste.
2. §1 : exiger de nommer l'antécédent de « l'autre » ou « chaque ». Si l'antécédent manque, conserver le noyau et signaler la frontière.
3. §3 : définir « compression » comme tout arrondi d'une part théorique non entière.
4. §5 : préciser que `contraintes_juridiques_r5 = ["inconnu"]` en [R5 mixte] n'efface pas une voie établie. Le motif doit alors nommer le niveau connu.
5. §4 : poser une règle pour traduire « acte de l'Union » (ou le déclarer inconnu) et pour distinguer entrée en vigueur et adoption.
6. §5 : ajouter l'instrument `inconnu` dans la règle de départage par ordre lexical, ou l'exclure.
7. §6 : ajouter que les mesures d'une même fiche ne se complètent jamais mutuellement, même à intitulé identique.
