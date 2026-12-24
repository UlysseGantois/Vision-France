# Vision France V2 · Phase 1 — Refonte UX & Indicateurs

> **Branche** `feat/v2-recadrage-ux-politique` · **Orchestration** Gemini Neon / medium (`agy`).
> **État actuel** La Phase 0 V2 est livrée en local. La Phase 1 attend la validation explicite du cadrage et n’a pas démarré.
> **But** En moins de 30 secondes, un nouveau lecteur sait ce qu’il peut comprendre, comparer ou composer. Chaque chiffre, critique et hypothèse reste accessible à la demande.

## 1. Point de départ

- Lire [la spécification V2](web/DESIGN_SPEC.md) §§ 1–5 et 7–9, [la feuille de route](ROADMAP.md) §§ 2–4 et 7–8, [le fonctionnement du site](TECHNICAL.md) §§ 5–6 et [les types](web/src/types.ts). Le § 6 de la spécification décrit la Phase 3.
- La Phase −1 a livré 18 thèmes, 72 variantes et 4 scénarios de 18 choix. La synthèse reste provisoire (`A_RENFORCER`), notamment sur les ventilations, calendriers et financements. Conserver les limites publiées. Calculer les compteurs d’après l’édition compilée, sans figer les anciens effectifs de la feuille de route.
- Les [acteurs](politique/acteurs.json) et le [schéma d’alignement](schemas/alignement_politique.schema.json) sont des contrats pour la suite. **Aucune collecte, aucun rattachement, aucune commande partisane en Phase 1.** La décision sur DLF appartient au pilote 2A.
- **Périmètre de travail après validation** · Interface, compilation et tests dans `web/`, documentation de suivi aux jalons. Préserver `themes/`, `synthese/`, `politique/`, les schémas et les calculs de référence. Laisser les modifications locales de l’utilisateur intactes. Aucune édition manuelle de `web/src/generated/` ou de `web/public/data/`.

## 2. Ordre d’exécution après validation

1. **Établir la référence.** Vérifier branche et état Git, puis une seule fois la possibilité d’écrire dans `.git`. Depuis `web/`, lancer `uv run --no-sync npm run data`. Le catalogue généré localement peut précéder la Phase −1. Vérifier les 18 identifiants de la [taxonomie](themes/taxonomy.json), les quatre options par thème, les quatre pôles d’affichage de `build_data.py` et les états `ready` et `draft`. Distinguer une source indisponible d’une publication provisoire.
2. **Ouvrir les parcours.** Installer `#accueil` par défaut avec promesse en trois lignes, trois portes et contrat de confiance. Ajouter Thèmes, Comparer et Mon programme, puis le lien secondaire Méthode & Audit. Maintenir les liens profonds et les redirections de `#cockpit` et `#carte`. Tester retour, focus, filtres, choix en mémoire et rechargement.
3. **Réorganiser la lecture.** Appliquer la matrice N1 Essentiel / N2 Approfondir / N3 Expert & Audit et les huit arbitrages du § 3 de la spécification. Au plus trois repères au premier écran. Ouvrir sur visions, gagnants, perdants, risques et concessions. Garder la critique et le dossier en N2. Déplacer le graphe complet et les contrôles d’édition en N3.
4. **Rendre les montants lisibles.** Compiler les trois constantes sourcées du § 4, leurs dates, unités et périmètres. Proposer Md€/an par défaut, €/ménage/an, % du budget de l’État et % du PIB. Préserver les valeurs natives, les signes et les bornes. Ajouter le glossaire accessible et les explications des incertitudes. Montrer le solde ajusté en N1/N2, réserver la décomposition au N3. Regrouper dette et déficit nationaux dans le seul stress-test 2027–2032 des scénarios publiés.
5. **Recetter et s’arrêter.** Vérifier les parcours ci-dessous, corriger les défauts constatés et produire un bilan court. Attendre la validation de Phase 1 avant de traiter la Phase 2.

## 3. Répartition et discipline de travail

- `architecte-ux` porte la spécification. `dev-frontend` implémente la compilation, les vues React/TypeScript et les tests. Faire relire séparément l’exactitude des montants et des libellés, puis la compréhension par un lecteur sans connaissance du dépôt. Appliquer le routage de [la configuration](config/codex_routing.json) et les profils `.codex/agents/`.
- `qa-visuelle` inspecte deux à quatre captures ciblées par passe. Pour le test de compréhension prévu avec Gemini Carbon, transmettre uniquement l’accueil, les libellés et les définitions. Consigner ce qui a été testé et ce qui reste à vérifier.
- Exécuter les commandes via `uv run --no-sync`. Utiliser des extractions ciblées et les artefacts compilés. Aucun chargement intégral des dossiers dans le contexte. Écrire les gros livrables par fichier temporaire vérifié puis remplacement atomique.
- À chaque fin de vague ou jalon majeur validé, déclencher `journal-phase` pour ce journal et une entrée datée en fin de [l’historique](HISTORIQUE.md). En cas de protection Git, conserver les fichiers locaux et produire un seul bundle cumulatif vérifié en fin de phase.

## 4. Recette de sortie de Phase 1

Depuis `web/`, actualiser les assertions V1 de `tests/engine.test.mjs` et `scripts/qa.mjs` pour les nouveaux parcours, puis exécuter les contrôles.

```powershell
uv run --no-sync npm test
uv run --no-sync npm run build
uv run --no-sync npm run qa
```

- Vérifier les quatre scénarios et une sélection libre, les conflits, les corrections, les bornes, le changement d’unité et les retours à l’identique. Ne jamais fabriquer une trajectoire nationale pour une sélection libre.
- Tester à 1 440 × 900 et 390 × 844, en clair et sombre, à la souris, au clavier et au zoom. Contrôler les erreurs de chargement, la récupération après échec, les liens historiques et le retour au passage d’origine. Appliquer les critères du § 9 de la spécification.
- Faire reformuler la promesse et choisir la bonne porte en moins de 30 secondes. Vérifier que le lecteur distingue solde des mesures, déficit national et équivalent théorique par ménage. Rapporter les hésitations observées.
- Depuis la racine, relancer `uv run --no-sync pytest -q tests/test_contrats_phase0.py` si la palette ou les fonds changent. Fournir résultats et limites, sans lancer la collecte.

## 5. Journal d’avancement

- [x] **Phase −1 · 24 décembre 2026** — Clôture technique consignée dans [l’historique](HISTORIQUE.md). Les réserves de la synthèse restent visibles.
- [x] **Phase 0 · Cadrage & Contrats · 24 décembre 2026** — Le jalon `ecf0706` du bundle local couvre la navigation 4+1, les trois profondeurs et les huit arbitrages. Les 28 tests de contrat passent pour le schéma et le registre de 10 acteurs, dont DLF à évaluer. Les 40 contrastes dépassent le seuil AA.
- [ ] **Validation explicite du cadrage** — Feu vert pour démarrer la Phase 1.
- [ ] **Phase 1 · Parcours** — Accueil, navigation, index et liens historiques.
- [ ] **Phase 1 · Indicateurs** — Trois profondeurs, unités, glossaire, stress-test et audit.
- [ ] **Phase 1 · Recette** — Tests, build, vérifications visuelles et compréhension.
