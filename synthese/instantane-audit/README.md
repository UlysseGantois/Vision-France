# Référence de l’audit réseau V1

Ce répertoire conserve la version de travail examinée avant le rattrapage. Les 18 notes initiales et la mesure HTTP du 22 décembre 2026 correspondent au commit `82928c8`. Le jeu actif se trouve à présent dans [synthese/](../_resume.md).

- [bilan-v1.json](bilan-v1.json) contient les notes par axe, les empreintes des avis, les codes HTTP globaux et les liens morts par thème.
- [liens-v1.md](liens-v1.md) identifie les anciennes cibles et les publications de remplacement.
- [empreintes.json](empreintes.json) identifie le répertoire de travail d’origine, les quatre pièces de synthèse évaluées et les trois documents contrôlés pour chacun des 18 thèmes. Seules les fins de ligne ont été normalisées en LF.
- `matrice-dependances.json`, `modele-macro.json`, `scenarios-globaux.json` et `coherence-budgetaire.md` sont les pièces de synthèse du premier audit. Le texte `scenarios-globaux.md` complète cette archive pour la lecture dans les interfaces.

Utiliser le commit de référence pour reproduire l’état V1 avec ses dossiers, ses avis et ses propres mesures réseau. Les documents sectoriels révisés ne sont pas interchangeables avec ceux de la V1. Pour l’édition courante, l’agrégation vérifie les [empreintes actives](../empreintes-audit.json) et restitue la comparaison dans le [rapport d’audit](../rapport-audit.md). Une nouvelle notation est nécessaire si le fond d’un dossier ou de la synthèse change.
