# Pièces de travail de l’audit du 22 décembre 2026

**Statut provisoire.** Le répertoire [de synthèse](../_resume.md) indique qu’une décision reste à prendre sur douze limites signalées lors de la correction différentielle. Ces quatre pièces reproduisent les entrées de l’audit. Leur présence ici ne clôt aucune réserve et ne publie aucune synthèse définitive.

Les documents proviennent du sous-répertoire `final` de la session de travail identifiée dans [empreintes.json](empreintes.json). Ces copies permettent de reproduire les calculs et de lire le rapport dans un clone sans les fichiers de travail locaux.

- `matrice-dependances.json` fournit les contraintes entre variantes.
- `modele-macro.json` contient les hypothèses et corrections budgétaires.
- `scenarios-globaux.json` décrit les quatre sélections et leurs budgets.
- `coherence-budgetaire.md` explique le passage des choix sectoriels aux agrégats.

Les empreintes SHA-256 couvrent ces quatre pièces et les trois documents évalués pour chacun des 18 thèmes. Seules les fins de ligne sont normalisées en LF. Le contrôle utilise en priorité le jeu complet publié dans `synthese/`, puis celui du répertoire actif mentionné dans `_resume.md`, puis cette copie. L’agrégation signale une divergence avec les pièces examinées par les jurés. Une nouvelle rédaction nécessite une nouvelle évaluation des pièces concernées avant d’actualiser les empreintes.

Le document complémentaire `scenarios-globaux.md` permet de lire la rédaction intégrale des méta-programmes dans les interfaces web et Streamlit. Sa provenance est identique. Le compilateur web vérifie que son annexe budgétaire correspond au JSON des scénarios.
