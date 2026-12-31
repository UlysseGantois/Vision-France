# Contrôles et contradictions · 31 décembre 2026

[Rapport](rapport.md) · [Annexe de décision](annexe.md) · [Éléments pour la consolidation](consolidation.md)

## Rejouer depuis la racine

Le vérificateur utilise l’environnement existant du dépôt, sans réseau, sans compilation du site ni parcours des fiches. Sous PowerShell, dans une nouvelle session, ces commandes cantonnent aussi les fichiers temporaires de travail à la livraison.

```powershell
$env:TEMP = (Resolve-Path synthese/v3/audit_comptes).Path
$env:TMP = $env:TEMP
$env:PYTHONDONTWRITEBYTECODE = '1'
$env:PYTHONUTF8 = '1'
uv run --no-sync --no-cache python -B synthese/v3/audit_comptes/verifier.py
uv run --no-sync --no-cache python -B scripts/validate_manifests.py
uv run --no-sync --no-cache python -B scripts/check_synthese.py
uv run --no-sync --no-cache python -B synthese/v3/pilote/energie31b/comptes.py
uv run --no-sync --no-cache python -B synthese/v3/pilote/retraites31b/comptes.py
uv run --no-sync --no-cache python -B -m pytest -p no:cacheprovider -q tests/test_simulate_macro_trajectories.py tests/test_arbitrages_macro.py tests/test_replis_macro.py
```

**Résultat du rejeu.** 18 manifestes valides, contrôle de synthèse réussi, comptes locaux 01 et 06 reproduits, 36 tests ciblés réussis. Aucun test de l’ensemble politique. Les adresses de référence du contrôle de synthèse sont vérifiées par le code du dépôt, sans campagne HTTP. Les [travaux ciblés](preuves.md) ont été consultés séparément.

- [verifier.py](verifier.py) compare les fichiers complets au commit `de332ecf0de9630db18c6d3b0dfa369f6d72a955` par `git show`, avec seule normalisation CRLF. Le commit doit être présent. Contrôle de la taxonomie, des 18 manifestes, du registre, de la matrice, du modèle, des scénarios, de la ventilation, des contrats et scripts désignés. Les 72 couples thème–variante et les 72 choix coïncident, ajustements, corrections, échéanciers et 109 conditions inclus. La comparaison ignore les fichiers du chantier A.
- Le moteur est rappelé par sa fonction `verify` avec ses propres données. Égalité des résultats publiés, des arbitrages et des replis après arrondis natifs. Identité des quatre témoins. Sur 20 exercices, contrôle du direct, du passage au solde et de la variation de dette, avec tolérance absolue de 0,000002 pour les identités sur sorties arrondies. Les 20 lignes des cinq tableaux par scénario du rapport sont vérifiées à 0,005 près. Les commentaires et les hypothèses économiques nécessitent une relecture.
- [flux.csv](flux.csv) comprend 216 séries de dépenses avant économies, y compris les postes nuls, et 58 ressources. En Md€ 2026 par an, retrancher les dépenses, ajouter les recettes, les pertes déjà négatives et les économies positives. Ce sont des lignes internes au degré de détail disponible. Le fichier ne convertit aucune ressemblance en euros. [blocs.csv](blocs.csv) relie les 113 couples sélectionnés à la pièce attendue et à la clause d’échec de la matrice, y compris les quatre compatibles dont la clause ne devient pas suspensive. La clé commune identifie un choix. Plusieurs conditions peuvent porter sur la même dépense. Ne jamais sommer une jointure brute des deux fichiers.
- [dependances.py](dependances.py) vérifie les 452 possibilités de la matrice et les 28 priorités sur 24 choix, les conflits, les synergies, les goulots et les bases des reports. Le rapprochement détaillé avec les cumuls des dossiers porte sur les thèmes 11 et 13. Le contrôle automatique des 72 échéanciers civils ne certifie pas la cohérence de chaque phrase des 18 dossiers. L’option `--generer` du vérificateur régénère uniquement les deux CSV et [trajectoires.md](trajectoires.md) par remplacement local. Sans option, toute divergence de ces trois pièces fait échouer le contrôle.
- Contrôles synthétiques R1, R3 et R5 sur fonctions pures et sous-schéma de rattachement. Cas à quatre masses de 25, totaux 99 et 101 refusés, alias erroné, conflit F1/F3, propriétaire erroné, tout exclu, indétermination, table partielle absente ou répétée, bornes croisées et repli inconnu. Les deux limites A1 et A2 sont reproduites comme observations du code de référence. Les tests ne couvrent ni la vérité des attributions, ni la pertinence des exclusions, ni les arrondis réels par mesure. Le 18 est rapproché sur ses 18 lignes internes au centre. Les 72 manifestes restent au format juridique historique.

## Deux lectures indépendantes

La session agy authentifiée proposait `gemini-4-neon-high`. Deux invocations distinctes sans reprise avec effort `high`, demande explicite de lecture sans outil, textes fournis directement dans le message. Une tentative initiale via l’entrée standard n’avait livré aucun texte au lecteur. Les deux avis ci-dessous proviennent des lectures avec pièces. Le [script de préparation](lecture.py) indique les champs sélectionnés. Les réponses sont conservées en texte brut. Le lecteur ne disposait pas du dépôt comme pièce de preuve, n’a pas rejoué les comptes et n’a reçu aucune fiche. Aucune mesure de compréhension humaine ou d’accord statistique.

**[Première contradiction, choix structurants](neon-methode.md).** Avant rédaction, les quatre visions, leurs choix, leur principe financier et les séries de direct, solde et dette du centre et du témoin ont été présentés sans jugement de l’équipe. Retenus, la séparation entre encours et PIB, le risque de double cadrage des votes, le financement du courant, le personnel en concurrence, les bassins hors pôles et les contraintes physiques. Le déflateur commun exclut d’attribuer l’écart de ratio à une inflation différentielle. L’apparente inversion de P4 est expliquée par l’activité et les prélèvements. Neon se trompe en présentant son solde de −6,84 % comme meilleur que −6,52 % pour P2. La dette relative de P4 est bien plus faible. R3 porte sur des parts de mesures. Les transferts privé–public relèvent des comptes et de l’incidence.

**[Relecture du rapport](neon-rapport.md).** Nouvelle session sur le rapport et l’annexe avant corrections avec les en-têtes et les lignes 2032 des tables, sans premier avis. Retenus, l’arrondi du cumul, les reprises au millésime courant, les décaissements P2, le cumul de TVA P3, les ajustements stock-flux et sensibilités symétriques, l’activité après vote, la dette 2037 avec et sans repli, les années comparables du 11 et le signalement des deux limites contractuelles. Les trajectoires détaillées contenaient déjà les sensibilités qui manquaient dans le texte principal.

**Objections écartées ou bornées.** La règle de trois de Neon entre rendement de CSG P4 et P2 suppose un rendement constant par point. La fonction de réponse est non linéaire et la minoration passée des pensions produit encore 5,28 en 2032. Le gain publié se recompose. L’écart d’arrondi de P4 n’est pas une erreur de cumul. Une acquisition d’actifs modifie la trésorerie, sans réduire la marge primaire du même montant. Le détail accru du lien emploi–mobilité–fiscalité de P3 répond au mandat. Les quatre paniers ont les mêmes contrôles numériques.

Le témoin natif n’a pas de volet sous +100 points de base, de vote correcteur propre, de trajectoire de prix endogène ni de prolongation après 2032. Les séries nouvelles proposées par Neon, dont la réponse divisée par deux, ne sont pas construites ici. Le test à 75 % existe pour les ratios de dette, sans publication correspondante du solde stressé dans ce champ. Ne pas traiter une approximation du lecteur comme une sortie du moteur. Les avis décrivent les versions soumises, antérieures aux corrections. La dernière vérification est déterministe.
