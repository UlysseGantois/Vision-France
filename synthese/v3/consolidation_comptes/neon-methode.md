### 1. Pièges à repérer avant analyse
- **Biais de sélection** : des écarts de même signe sur un sous-ensemble de dossiers peuvent provenir du critère de sélection, d’une convention de signe ou d’un déphasage, et non d’une cause commune.
- **Confusion des états de repli** : rabattre « aucun repli », « repli chiffré à 0 » et « repli inconnu » sur une même valeur nulle fausse les agrégats et efface l’incertitude.
- **Réorientation sans assise** : autoriser une réorientation depuis un rattachement dépourvu de masses documentées crée une marge budgétaire fictive.
- **Dénominateur vidé** : des exclusions cumulées annulant le dénominateur provoquent divisions impossibles, taux aberrants ou suppressions silencieuses.
- **Annualisation déguisée** : proratiser des exercices décalés détruit les dates d’effet réelles et masque la saisonnalité fiscale.
- **Hétérogénéité confondue** : agréger des périmètres, bases comptables et corrections disparates mêle écarts méthodologiques et écarts de fond.

### 2. Éprouver schéma, calcul et projection publique
- **Schéma** : imposer un type fermé à trois états mutuellement exclusifs pour tout flux conditionnel (`aucun_repli`, `repli_chiffré` numérique incluant `0`, `repli_inconnu`), sans valeur par défaut. Rendre une référence vérifiable à des masses documentées bloquante pour toute réorientation. Exiger explicitement périmètre, base brute, exclusions et dénominateur net, puis vérifier le rejet de tout enregistrement incomplet ou ambigu.
- **Calcul** : éprouver les cas limites et invariants : (1) blocage de toute réorientation sans masse documentée et conservation des masses ; (2) statut explicite `base_vide` dès que les exclusions vident le dénominateur (jamais `0`, `100 %` ni omission) ; (3) règles d’agrégation distinctes : `aucun_repli` hors enveloppe conditionnelle, `repli_chiffré = 0` intégré au total, `repli_inconnu` propageant un drapeau d’indétermination sans conversion en zéro.
- **Projection publique** : tester la fidélité entre calcul et restitution. Publier séparément les trois états de repli, le dénominateur brut, les exclusions, le dénominateur net, les cas `base_vide` et le lien entre chaque réorientation et ses masses documentées. Interdire tout solde unique fusionnant montants certains et `repli_inconnu` sans alerte explicite, et vérifier qu’aucun formatage ne transforme une inconnue ou base vide en zéro.

### 3. Éprouver la cause commune sur tout le corpus sans annualiser
- **Corpus exhaustif** : inclure tous les dossiers (écarts nuls et de signe opposé compris) pour vérifier si la prévalence d’un signe dépasse le hasard.
- **Alignement natif** : comparer calendriers sectoriels et simulation de coalition sur leurs fenêtres exactes de recouvrement (dates d’effet, sous-périodes ou exercices décalés complets) et en cumul pluriannuel exact, sans jamais proratiser à 12 mois.
- **Stratification et décomposition** : regrouper les dossiers à périmètre, calendrier et régime de correction homogènes, puis isoler dans chaque strate l’effet de périmètre, l’effet de retraitement et le résidu pur.
- **Tests d’hypothèses concurrentes** : examiner la compensation entre exercices adjacents (inversion de signe et cumul proche de zéro = pur déphasage ; persistance cumulée = cause structurelle) et contrôler des dossiers témoins hors mesure de coalition (un écart résiduel y signe un biais d’outil ou de convention).

### 4. Contrôles discriminants sur les deux scénarios
- **Double hausse de TVA** :
  - Vérifier deux marches distinctes aux dates d’effet exactes, en dissociant fait générateur, encaissement et remboursements de crédits de TVA.
  - Contrôler les achats anticipés puis le creux consécutif autour de chaque palier.
  - Ventiler par taux et biens exonérés, et vérifier l’effet prix TTC sur l’assiette HT (non-additivité simple entre les deux hausses).
- **Report du seul barème vs report de toute la séquence avec reprise de dépenses fiscales** :
  - *Populations témoins* : comparer les contribuables touchés par le seul barème (sans niches) et ceux exposés aux dépenses fiscales reprises.
  - *Profil temporel* : si seul le barème est reporté, la reprise des dépenses fiscales génère un rendement dès la date initiale tandis que l’effet barème glisse ; si toute la séquence est reportée, les deux effets sont nuls au départ puis conjoints.
  - *Interaction taux marginal* : opposer déductions d’assiette (sensibles au barème actif) et réductions ou crédits d’impôt (moins sensibles hors plafonds) pour identifier le calendrier réellement appliqué.
