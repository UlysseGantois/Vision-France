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
- **Socle historique et parcimonie V3 :** chaque thème repose sur **4 variantes historiques contrastées** qui restent sanctuarisées (aucune suppression ni affadissement, même à 0 % de rattachement partisan). Une extension exceptionnelle à **5 ou 6 variantes** est autorisée uniquement pour les thèmes approuvés en Niveau 2 dans le cadre V3, sous **plafond strict de 9 ajouts** sur l'ensemble du corpus (au plus 7 thèmes de Niveau 2, dont au maximum **2 sixièmes variantes** ; total maximal de `81` variantes) et **sans quota minimal** (`0` ajout explicitement admis).
- **Indépendance substantielle :** toute variante Visions France doit se justifier par principes premiers même si tous les programmes partisans disparaissent. Les fiches politiques ne commandent jamais l'ouverture ni la suppression d'une variante.
- **Anti-censure financière :** les finances publiques sont **un indicateur précieux et vérifiable parmi d'autres** (et modulable par la fiscalité), **jamais un filtre censeur**. Ne micro-neutralise jamais des variantes sérieuses du débat public autour de 0 Md€ sous prétexte de prudence comptable.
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
- **Idempotence et exception ciblée V3 :** avant de traiter un thème, vérifie si `dossier.md` et `manifest.json` existent déjà et passent `python scripts/validate_manifests.py themes/<theme_id>`. Si oui, passe au suivant — **sauf** exception explicite pour un thème formellement approuvé en Niveau 2 dans un plan V3 validé (`synthese/v3/plan-extension-v3.json` ou Plan Pilote V3-1) ou dans une passe de consolidation arbitrée par l'utilisateur (`01`, `12`), auquel cas les 4 variantes historiques du thème demeurent intactes.
- **Validation obligatoire :** un thème n'est considéré terminé qu'après passage réussi du validateur Python et commit Git dédié.

## 7. Architecture Codex natif, routage des agents et discipline coût
- **Source unique du routage :** les fichiers `.agents/agents/*.md` décrivent le **métier** ; les modèles et `thinking_effort` effectifs sont pilotés exclusivement par `config/codex_routing.json` et `.codex/agents/*.toml`.
- **Partage sélectif des comptes rendus (anti-biais) :**
  - `avocat-du-diable` ouvre `notes/04_critique.md` par un résumé structuré compact (`objections_bloquantes`, `risques_chiffrage`, `angles_morts_intersectoriels`) consommé par `redacteur-schema`, `jury-editorial`, `auditeur-interdependances` et `economiste-macro`.
  - **`jury-editorial` ne lit JAMAIS** les anciens rapports `synthese/jury/*.json` ni les auto-justifications de `D1_fix` (indépendance stricte, pas d'ancrage).
- **Utiliser les profils de `.codex/agents/*.toml` (ne pas tout lancer en `worker` `gpt-6.3-astra`/`xhigh`) :**
  - `jury-editorial` (`gpt-6.3-astra`, `xhigh`, lecture seule, contexte isolé) : **bon ROI** (~1,2 M tokens/thème) grâce à un passage court sans édition.
  - `architecte-ux` (`gpt-6.3-astra`, `high`) : conception de parcours / `web/DESIGN_SPEC.md`.
  - `dev-frontend` (`gpt-6.2-sol`, `medium`) : implémentation React/TS, scripts, tests, remplacement d'URLs 404, extraction JSON. Découper en **sous-tâches courtes et ciblées** (1 composant / 1 lot fonctionnel / 1 passe de tests) avec des agents éphémères pour rester sous **~100 K de contexte** par `dev-frontend` plutôt que de prolonger un même worker au fil de toute la phase.
  - `qa-visuelle` (`gpt-6.1-terra`, `medium`, sous-agent éphémère) : inspection Playwright (**2–4 captures ciblées par passe max**, retour texte court ; ne jamais accumuler une quinzaine d'images base64 dans le fil orchestrateur).
  - `journal-phase` (`gpt-6-luna`, `low` côté Codex ; `.agents/agents/journal-phase.md` en `Gemini Helium / low` côté Gemini) : maintient la section **« Journal d’avancement »** de `CURRENT_PHASE_DEV.md` et ajoute une entrée compacte en fin de `HISTORIQUE.md`. À déclencher **uniquement à chaque fin de vague / gros jalon** (jamais à chaque petit commit) ; lit uniquement `git log --oneline -n 10`, `CURRENT_PHASE_DEV.md` et les JSON de statut compacts.
  - `sync-docs-phase` (`gpt-6.2-sol`, `medium` côté Codex ; `.agents/agents/sync-docs-phase.md` en `Gemini Helium / medium` côté Gemini) : synchronise par éditions chirurgicales les documents racine impactés (`STATE.md`, `README.md`, `TECHNICAL.md`, `ROADMAP.md`) à partir du compte rendu de clôture. À déclencher **uniquement en fin de phase validée** (jamais sur une vague intermédiaire) ; interdiction absolue de modifier `AGENTS.md` ou de réécrire `HISTORIQUE.md`.
  - **Pas de spawn `default` implicite :** toujours choisir un profil `.codex/agents/*.toml` nommé ou passer explicitement un couple `model` + `reasoning_effort` adapté à la tâche (`gpt-6.3-astra`/`high` réservé aux audits éditoriaux/politiques ou arbitrages complexes, `gpt-6.2-sol`/`medium` pour code/scripts/vérifications standards, `gpt-6-luna`/`low` pour tâches mécaniques).
  - **Workers d'édition / correction de thème :** utiliser `gpt-6.3-astra` ou `gpt-6.2-astra` en **`high`** (jamais `xhigh`/`persistent` par défaut). Escalader en `xhigh` **uniquement** après un échec concret documenté en `high`.
- **Contexte minimal & lecture ciblée :**
  - Ne jamais lire intégralement un `dossier.md`, un `manifest.json` ou `synthese/_input_audit.json` par tranches successives quand un script Python ciblé (`uv run --no-sync python -c ...`) ou un JSON de diagnostic suffit.
  - Grouper dans un même appel les lectures ou vérifications **indépendantes** (plages ciblées, `rg`, statuts), et tronquer uniquement les sorties redondantes ou hors-sujet — sans jamais sacrifier le contexte nécessaire ni brider les boucles itératives édition → test → correction quand elles servent la qualité du résultat.
  - Garder les workers de correction sous **~100 K de contexte** et interdire les sous-agents imbriqués (`worker` ne spawn pas d'autres agents).
  - Limite commune : `max_concurrent_threads_per_session = 6` (vagues de 3 thèmes max recommandées).
- **Anti-polling (`wait`) :** privilégier l'exécution synchrone ou des attentes longues (`yield_time_ms >= 30000`). **Interdiction** de boucler sur `wait` à `1 ms`, `100 ms` ou `1000 ms`.
- **1 session = 1 phase claire :** s'arrêter proprement après validation locale (`validate_manifests.py`, `pytest`, build) et fournir un résumé compact avant de passer à la phase suivante dans un nouveau fil.
- **Continuité documentaire à chaque passe.** Le pilote vérifie si une décision, une preuve nouvelle ou une limite change la suite du travail. Mettre à jour uniquement les documents concernés, en respectant les périmètres d’édition et le rythme des journaux et de la synchronisation de fin de phase. Réserver `AGENTS.md` aux règles durables validées, `ROADMAP.md` aux orientations et conditions de passage, les mandats et passations au périmètre autorisé et aux questions ouvertes. Dater les décisions, renvoyer aux pièces et distinguer proposition, autorisation et résultat vérifié. En cas de divergence entre fils, vérifier la décision à sa source avant de la propager. Préserver les témoins historiques.
- **Écriture atomique, `uv` exclusif et hygiène Git :**
  - Tout exécuter via `uv run --no-sync` (sans `pip` ni `requirements.txt`).
  - Les gros livrables passent par fichier `.tmp`, validation, puis renommage atomique.
  - Vérifier **une seule fois** au démarrage si `.git` est accessible en écriture ; si la sandbox le protège en lecture seule, ne pas retenter de commit et produire **un unique bundle cumulatif vérifié** en fin de phase.
