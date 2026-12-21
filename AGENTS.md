# AGENTS.md — Charte du projet « Programme Présidentiel 2027 »

## 1. Mission et posture intellectuelle
Ce dépôt construit une feuille de route politique de niveau gouvernemental pour la France (horizon 2027–2037), organisée en 18 thèmes sectoriels puis consolidée en méta-programmes macro-cohérents.

Posture obligatoire pour tous les agents :
- **Zéro militantisme, zéro consensus mou.** Ne cherche pas un « juste milieu » confortable. Expose les vrais choix de société, les arbitrages difficiles et ce que chaque option sacrifie.
- **Raisonnement par principes premiers.** Remonte aux causes structurelles (incitations économiques, démographie, physique/énergie, capacités administratives, droit) plutôt que de répéter les éléments de langage médiatiques.
- **Vision avant catalogue, mécanismes pour prouver la vision.** Chaque variante exprime une philosophie cohérente, mais DOIT être ancrée dans 3 à 5 mécanismes concrets (instruments fiscaux, juridiques, organisationnels ou budgétaires) afin d'éviter les vœux pieux.

## 2. Règles épistémologiques et traçabilité des sources
- **Hiérarchie des preuves :**
  1. Méta-analyses, revues systématiques, évaluations d'impact quasi-expérimentales (J-PAL, NBER, CEPR, Lancet, Nature, etc.).
  2. Institutions statistiques et d'audit publiques (INSEE, Cour des comptes, DARES, DREES, France Stratégie, CAE, HCAAM, RTE, ADEME, OCDE, Eurostat, FMI).
  3. Rapports parlementaires transpartisans et études de think tanks (en signalant toujours leur orientation).
- **Interdiction absolue d'halluciner une donnée ou une étude.** Toute statistique, loi ou étude étrangère citée doit provenir d'une recherche web effectuée pendant la session, avec source nommée, année et URL vérifiée.
- **Transparence sur les chiffrages :** Si une mesure n'a pas de chiffrage officiel existant, indique explicitement `[Estimation ordre de grandeur]` et détaille la formule de calcul (assiette x taux, coût unitaire x volume).
- **Distinction stricte en trois niveaux :** sépare toujours (a) les faits établis, (b) les zones d'incertitude scientifique/économique, et (c) les choix purement normatifs (valeurs).

## 3. Règle du benchmark étranger
- Privilégie les pays culturellement, institutionnellement ou économiquement comparables : **Allemagne, Pays-Bas, Danemark, Suède, Suisse, Espagne, Portugal, Italie, Belgique, Autriche, Royaume-Uni** (et ponctuellement Japon, Corée du Sud, Canada ou Nouvelle-Zélande si très pertinent).
- Ne présente jamais un exemple étranger comme une recette magique : documente systématiquement (1) les résultats mesurés sur plusieurs années, (2) les effets secondaires constatés, et (3) les **conditions de transposabilité à la France** (structure de l'État, confiance sociale, démographie, droit).
- Inclus aussi au moins un **échec documenté** (une réforme populaire qui a échoué ou produit l'inverse de l'effet attendu).

## 4. Règle sur les variantes politiques
- Propose **2 à 4 variantes réellement distinctes** par thème (jamais 3 déclinaisons tièdes de la même idée).
- **Ne te limite pas à un axe droite/gauche.** Utilise des axes structurants adaptés au sujet :
  - *Incitation par les prix vs Norme/interdiction vs Investissement public direct*
  - *Centralisation régalienne vs Décentralisation/expérimentation locale*
  - *Assurance publique universelle vs Régulation d'un marché concurrentiel*
  - *Prévention/réduction des risques vs Répression/dissuasion*
- Chaque variante doit nommer explicitement ses **gagnants**, ses **perdants** et les **risques politiques/sociaux** assumés.

## 5. Conventions macro-budgétaires (préparation de l'Étape 2)
- Tous les chiffrages sont exprimés en **milliards d'euros constants 2026 par an en régime de croisière (horizon 5 ans)**, avec une fourchette `min / central / max`.
- Distingue impérativement les dépenses de fonctionnement courant, les investissements productifs (actifs durables / transition / R&D) et les transferts.
- Un déficit temporaire (politique keynésienne / investissement contra-cyclique) est parfaitement légitime s'il est justifié par un multiplicateur documenté, un effet sur le PIB potentiel et une trajectoire soutenable (charge d'intérêts OAT, règles européennes).
- Identifie systématiquement les **dépendances entrantes** (ce qui doit changer dans un autre thème pour que la variante marche) et les **effets de bord sortants** (tensions ou synergies avec d'autres thèmes) en utilisant uniquement les identifiants officiels de `themes/taxonomy.json`.

## 6. Discipline d'exécution multi-agents (Étape 1)
- **Isolation stricte :** en Étape 1, chaque pipeline travaille exclusivement dans `themes/<theme_id>/`. Aucun agent ne modifie un fichier partagé (`taxonomy.json`, `AGENTS.md`, `synthese/*`) pendant un run parallèle.
- **Idempotence :** avant de traiter un thème, vérifie si `dossier.md` et `manifest.json` existent déjà et passent `python scripts/validate_manifests.py themes/<theme_id>`. Si oui, passe au suivant.
- **Validation obligatoire :** un thème n'est considéré terminé qu'après passage réussi du validateur Python et commit Git dédié.

## 7. Délégation d'exécution vers `codex exec` (Orchestration économe en tokens)
- **Rôle de l'orchestrateur :** l'agent principal assure exclusivement la planification, le routage (`config/codex_routing.json`), la validation (`scripts/validate_manifests.py`), la gestion d'état (`logs/codex/state.json`, `logs/progress.md`) et les commits Git.
- **Exécution déléguée obligatoire :** toute tâche lourde de sous-agent (exploration, benchmarks, variantes, critique contradictoire, rédaction, synthèse macro-budgétaire, corrections de validation) passe par `scripts/codex_worker.py` (CLI ou API importable `run_codex_worker` / `run_codex_batch`) qui invoque `codex exec -` via `stdin` UTF-8 strict sans BOM.
- **Routage et escalade :** respecter `max_concurrency: 2` et les couples `(model, effort)` de `config/codex_routing.json` (`exploration`/`extraction` -> `gpt-6.2-sol`/`medium`, `critique`/`synthese_macro` -> `gpt-6.3-astra`/`high`, `fix_validation` -> `gpt-6.2-sol`/`low`). L'effort n'est escaladé d'un cran qu'après 2 échecs de validation sur le même livrable (`persistent` réservé à `gpt-6.3-astra`).
- **Lecture économe et écriture atomique :** en retour d'un worker, l'orchestrateur lit **uniquement les fichiers JSON/MD validés** et le résumé JSON compact du worker — **jamais les logs bruts `logs/codex/*.stderr.log`** en fonctionnement normal. Tout livrable passe par `<output_path>.tmp`, validation, puis renommage atomique.
- **Reprise sur quota :** sur code retour `42` (`rate_limited`), stopper immédiatement la soumission de nouvelles tâches sans corrompre aucun fichier ni supprimer les livrables déjà validés.
