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

## 7. Architecture `agy` (orchestrateur léger) + `codex exec` (production complète)
- **Répartition des tâches :**
  - **Codex (`scripts/codex_worker.py`, `max_concurrency: 2`, `read-only` via `-o`)** gère toute la production : `A1`/`A2` et compléments ciblés (`exploration` → `gpt-6.2-sol`/`medium`, `--search`), `B` (`architecte_variantes` → `gpt-6.2-astra`/`high`), `C` (`critique` → `gpt-6.3-astra`/`high`, `--search`, borné `15–20` recherches / `~3 500–5 500` mots), **`D1` (`redaction_dossier` → `gpt-6.2-astra`/`high`, `--no-search`, ~7 500–10 500 mots)**, **`D1_fix` (`fix_dossier` → `gpt-6.2-astra`/`high`, `--no-search`)**, `quality_gate` (`gpt-6.3-astra`/`high`, `--no-search`), `D2` (`extraction` → `gpt-6.2-sol`/`medium`, `--no-search`, `--output-schema`) et `synthese_macro` (`gpt-6.3-astra`/`high`).
  - **`agy` (Gemini natif)** assure uniquement l'orchestration, les contrôles déterministes (`scripts/pipeline_tools.py check_dossier`, `validate_manifests.py --strict-urls`), le suivi `logs/progress.md` et les commits Git. **Interdiction de charger `notes/*.md` ou `dossier.md` complets dans `agy`** (lecture exclusive des JSON compacts).
- **Contrat `D1` (anti-compression, URLs strictes & anti-surcorrection) :** bandeau épistémologique, `2.1`–`2.4` ≥12 indicateurs sourcés, `3.1`–`3.3` avec 6 cas étrangers + 3–4 échecs, 6–7 idées reçues, matrice 2×2, 4 variantes × 5 mécanismes typés (`fiscalite`, `reglementation`, `investissement_public`, `organisation_etat`, `diplomatie_ue`) et tableaux dépenses/recettes/solde, matrice ≥7 critères, IDs `taxonomy.json`, bilan épistémologique 3 niveaux, bibliographie structurée. Utiliser uniquement des URLs primaires directes issues de `notes/01`–`04` (ou d'un micro-appel `codex_worker.py --search`) : `0` URL `vertexaisearch`, `0` URL racine générique. Quand `04_critique.md` invalide un levier, proposer un instrument de rechange conforme et chiffré (ou justifier explicitement l'absence d'alternative crédible).
- **Ordre strict & Quality Gate :** pour chaque thème, `D1` (Codex) → `scripts/pipeline_tools.py check_dossier` → `quality_gate` (`gpt-6.3-astra`/`high`, `--no-search`, **jamais en parallèle de `D2`**) → `[1 passe D1_fix max + check_dossier + 2e quality_gate différentiel si FAIL]` → `D2` (`--output-schema`, `--force`) → `validate_manifests.py --strict-urls`. Seuls sont bloquants : double compte budgétaire, incohérence de phasage/horizon, confusion besoin de financement vs déficit SEC 2010, instrument juridique illégal ou non étayé, assiette non décomposée (pivots prospectifs balisés `[Estimation ordre de grandeur]` nécessitant des microdonnées non publiques = `warnings`), URL invalide ou proxy.
- **Chevauchement, timeouts et garde-fou quota :** chevauchement entre thèmes autorisé (`max_concurrency: 2` côté Codex, `effort_timeouts_sec` : `medium: 900`, `high: 1200`). Sur code retour `42` (`rate_limited`), arrêt propre immédiat sans corrompre aucun fichier ni démarrer de nouveau thème.
- **Lecture économe et écriture atomique :** ne jamais lire les logs bruts `logs/codex/*.stderr.log` ni les gros `.md` en fonctionnement normal ; uniquement les livrables JSON compacts et le résumé JSON du worker. Tout livrable Codex passe par `<output_path>.tmp`, validation, puis renommage atomique.
