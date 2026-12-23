# CURRENT_PHASE_DEV.md — Phase -1 : Recadrage éditorial & rééquilibrage vision / finances

> **Rôle de ce fichier** : brief opérationnel unique et autosuffisant pour l’orchestrateur **`Gemini Neon (Medium)`** (`agy`).  
> **Branche Git active** : `feat/v2-ux-programmes-politiques`.  
> **Périmètre autorisé** : Phase -1 uniquement (audit d’ouverture des 18 thèmes + audit de la synthèse + porte de gouvernance Go/No-Go ; **aucune** modification du code web `web/`, **aucune** création de `politique/`).  
> **Règle d’or** : avant toute réécriture Étape 1 ou Étape 2, **s’arrêter obligatoirement à la Porte de gouvernance (-1.3)** pour présenter le plan consolidé et attendre la validation explicite de l’utilisateur.

---

## 1. Mission exacte

[HISTORIQUE.md](HISTORIQUE.md) (§5) montre une dérive financière forte dans la synthèse et l’interface comparative (`ratio financier / exploratoire : 4,64 → 9,64`).  
**Le but de Vision France n’est pas de faire des plans de finances**, mais d’**explorer différentes visions futures de la France** et la manière dont elles s’articulent ou s’excluent. Les finances publiques sont **un indicateur précieux parmi d’autres** (arithmétiquement vérifiable, et modulable par les recettes/la fiscalité), **jamais le filtre censeur des idées**.

Ta mission est d’exécuter les étapes **`-1.0` → `-1.1` → `-1.1b` → `-1.2` → `-1.3`**, puis de **t’arrêter au jalon Go/No-Go** :
1. **Ne rien supprimer** du travail financier et macro déjà réalisé (simulations 2027–2032, `coherence-budgetaire.md`, chiffrages).
2. **Détecter thème par thème** (indépendamment, avec **reset complet de la fenêtre de contexte** entre chaque thème) si :
   - **Axe A (Fond / Censure)** : des variantes intéressantes ou présentes dans le débat public (dignes de ne pas être reléguées en « idées reçues ») ont été écartées ou édulcorées pour des motifs financiers ;
   - **Axe B (Cadrage / Indicateurs)** : même si les 4 variantes sont solides, les indicateurs (`chiffres_cles`), le diagnostic ou l’analyse écrasent les enjeux non financiers (physiques, sociaux, qualité de vie, souveraineté, démocratie, capacité administrative).
3. **Produire un plan d’action chiffré et vérifié** (`synthese/plan-recadrage-phase-m1.json` + résumé court `synthese/plan-recadrage-phase-m1.md`) précisant, pour chaque thème, le type de boucle éventuelle et les `thinking_effort` vérifiés.

---

## 2. Garde-fous obligatoires (discipline `AGENTS.md` + quota)

1. **Interdiction de lecture lourde dans `Gemini Neon`** : ne **jamais** ouvrir en entier `themes/*/dossier.md`, `themes/*/notes/*.md` ou `synthese/scenarios-globaux.md` dans ton contexte. Lis uniquement :
   - ce fichier (`CURRENT_PHASE_DEV.md`) ;
   - des JSON compacts (`synthese/phase-m1/*.json`, `synthese/plan-recadrage-phase-m1.json`, `logs/codex/state.json`) ;
   - pour le contre-audit `-1.1b`, uniquement les **paquets compacts** `logs/phase_m1/packets/<theme_id>.md` (~3–5 Ko).
2. **Isolation stricte** : les 18 appels `-1.1` doivent passer par des invocations distinctes de `scripts/codex_worker.py` (mode `read-only`, `--no-search`, sans état partagé entre thèmes).
3. **Concurrence et quota Codex** :
   - Respecter `max_concurrency: 2` (`config/codex_routing.json`).
   - Sur code de retour `42` (`rate_limited`), **arrêt propre immédiat** sans écraser les verdicts déjà générés.
   - Timeouts : `high: 1200`, `medium: 900`, `low: 300`.
4. **Ne pas écraser ni committer les fichiers locaux préexistants** : `HISTORIQUE.md` et `TECHNICAL.md` peuvent avoir des modifications locales de l’utilisateur. Vérifie `git status -sb` au démarrage.
5. **Environnement Python** : utiliser `uv run --no-sync python ...` pour tout script Python. *(Note : si `uv` échoue dans la sandbox avec accès refusé sur le binaire Python hors workspace, vérifier le chemin `.venv/Scripts/python.exe`.)*
6. **Écriture atomique & validation** : vérifier que chaque JSON produit respecte le schéma défini en section 4 ci-dessous.
7. **Anti-polling** : pas de boucle `wait` courte ; utiliser des exécutions synchrones ou notifications longues (`>= 30 s`).

---

## 3. Outils et commandes de référence du dépôt

- **Worker Codex** : `scripts/codex_worker.py`
  ```powershell
  uv run --no-sync python scripts/codex_worker.py `
    --role quality_gate `
    --model gpt-6.3-astra `
    --effort high `
    --no-search `
    --prompt-file logs/phase_m1/prompts/<theme_id>.md `
    --schema-path schemas/phase_m1_audit.schema.json `
    --output-path synthese/phase-m1/<theme_id>.json
  ```
  - Par défaut `codex_worker.py` tourne en **`read-only`** (n’ajoute **pas** `--write-access` pour les audits `-1.1` et `-1.2`).
  - L’idempotence est native : si le livrable JSON existe et est valide, le worker ne relance pas le modèle (sauf `--force`).
- **Configuration du routage** : `config/codex_routing.json` (`gpt-6.3-astra`, `gpt-6.2-astra`, `gpt-6.2-sol`, `gpt-6.1-terra`, `gpt-6-luna`).
- **Liste officielle des 18 thèmes** : `themes/taxonomy.json`.

---

## 4. Schéma de sortie strict à créer : `schemas/phase_m1_audit.schema.json`

Créer un schéma Draft-07 minimal exigeant les champs suivants pour chaque fichier `synthese/phase-m1/<theme_id>.json` :

```json
{
  "theme_id": "01-energie-climat",
  "verdict": "OK | REEQUILIBRAGE_LEGER | REFONTE_PARTIELLE | REFONTE_COMPLETE",
  "axe_a_censure_financiere": {
    "score_ouverture": "1 à 5 (5 = très ouvert, 1 = fortement censuré par la contrainte budgétaire)",
    "variantes_ecartees_ou_edulcorees": [
      {
        "vision": "Nom court de la vision absente ou édulcorée",
        "presente_dans_debat_public": true,
        "ou_releguee": "absente | idee_recue | variante_edulcoree | mecanisme_retire",
        "motif_financier_suspecte": "Explication factuelle courte",
        "pourquoi_digne_de_variante": "Pourquoi elle mérite mieux qu'une idée reçue"
      }
    ],
    "variante_redondante_a_remplacer": "id ou null",
    "constat": "2 à 4 phrases factuelles"
  },
  "axe_b_surpoids_financier_indicateurs": {
    "score_equilibre": "1 à 5 (5 = bien équilibré, 1 = tout est vu sous l'angle comptable)",
    "indicateurs_trop_financiers_ou_redondants": ["liste courte"],
    "dimensions_non_financieres_sous_representees": ["ex. physique/énergie, cohésion sociale, souveraineté, démocratie, capacité administrative"],
    "ajustements_cadrage_recommandes": ["liste d'actions concrètes sans supprimer le chiffrage"]
  },
  "boucle_recommandee": {
    "type": "AUCUNE | REEQUILIBRAGE_LEGER | ETAPE_1_PARTIELLE | ETAPE_1_COMPLETE",
    "agents_a_declencher": ["ex. benchmark-voisins", "architecte-variantes", "avocat-du-diable", "redacteur-schema"],
    "impact_potentiel_etape_2": false,
    "effort_recommande_par_agent": {
      "agent_name": "low | medium | high"
    },
    "justification": "1 à 3 phrases"
  },
  "elements_financiers_a_preserver": ["liste courte de ce qui reste précieux et ne doit PAS être supprimé"]
}
```

> **Règle de cohérence verdict ↔ `boucle_recommandee.type`** :
> - `OK` → `AUCUNE` (`impact_potentiel_etape_2: false`)
> - `REEQUILIBRAGE_LEGER` → `REEQUILIBRAGE_LEGER` (`impact_potentiel_etape_2: false`)
> - `REFONTE_PARTIELLE` → `ETAPE_1_PARTIELLE` (`impact_potentiel_etape_2: true`)
> - `REFONTE_COMPLETE` → `ETAPE_1_COMPLETE` (`impact_potentiel_etape_2: true`)

---

## 5. Procédure pas à pas à exécuter

### Étape -1.0 · Extraction déterministe des paquets compacts (0 token LLM)
1. Créer et exécuter `scripts/export_phase_m1_packets.py` qui, pour chacun des 18 thèmes de `themes/taxonomy.json`, génère :
   - `logs/phase_m1/packets/<theme_id>.md` (~3 à 5 Ko max), contenant uniquement :
     - `brief.md` (titre, périmètre, enjeu) ;
     - `manifest.json` → `diagnostic.constat_synthetique`, liste des `chiffres_cles` (`indicateur`, `valeur`, `annee`), liste des `idees_recues_debunkees` (`idee_recue`, résumé 1 phrase) ;
     - résumé des 4 variantes (`id`, `nom`, `axe_strategique`, `vision_directrice`, noms des `mecanismes_concrets`, `depenses_central` / `recettes_central` / `solde_net_central`, `type_depense`, `arbitrages_et_perdants`) ;
     - titres H2/H3 + extraits critiques d’impact financier de `notes/04_critique.md` (borné à ~800 caractères) ;
     - `synthese/jury/<theme_id>.json` → `moyenne`, `verdict`, `defauts_majeurs` (3 lignes).
   - Un paquet `logs/phase_m1/packets/_synthese.md` (~5 à 8 Ko max) résumant les 4 méta-programmes (`scenarios-globaux.json` → `id`, `nom`, `vision`, `talon_achille`, liste des 18 choix, solde sectoriel), `synthese/_resume.md` (si court), et `HISTORIQUE.md` §5.
2. Vérifier en console la taille en Ko de chaque paquet (alerter si > 12 Ko).

### Étape -1.1 · Audit indépendant des 18 thèmes (Codex, fenêtre réinitialisée à chaque thème)
1. Créer `scripts/prepare_phase_m1_prompts.py` (ou intégrer au script précédent) qui génère **18 prompts autonomes** dans `logs/phase_m1/prompts/<theme_id>.md`, incluant :
   - la posture obligatoire (zéro militantisme, principe premier, finances = **1 indicateur parmi d’autres**, recettes modulables par la fiscalité, aucune censure budgétaire d’une vision sérieuse) ;
   - la distinction stricte entre **Axe A** (fond / censure des variantes) et **Axe B** (cadrage / indicateurs trop comptables) ;
   - le contenu du paquet compact `logs/phase_m1/packets/<theme_id>.md` **inline** (pas besoin de lecture de `dossier.md`).
2. Lancer les **18 workers Codex isolés** (`--role quality_gate --model gpt-6.3-astra --effort high --no-search --schema-path schemas/phase_m1_audit.schema.json`), par vagues de **`max_concurrency: 2`**, vers `synthese/phase-m1/<theme_id>.json`.
   - **Récapitulatif post-vague** : vérifier l’absence d’erreur `42` et la validité JSON des 18 fichiers.

### Étape -1.1b · Contre-audit sondage inter-familles (par `Gemini Neon High` ou en sous-agent isolé)
- Sélectionner **3 à 4 thèmes** parmi :
  - tous les thèmes classés `REFONTE_COMPLETE` / `REFONTE_PARTIELLE` (max 3), **plus**
  - **1 thème classé `OK`** choisi au hasard (ou parmi les thèmes à forte charge budgétaire : `06-travail-retraites`, `08-sante-autonomie`, `12-fiscalite-finances-publiques`).
- Lire **uniquement** leur paquet compact (~4 Ko) et leur JSON `synthese/phase-m1/<theme_id>.json` pour vérifier l’absence de **faux positif** (demande de refonte injustifiée) ou de **faux négatif** (biais financier évident manqué).
- Consigner toute divergence dans `synthese/phase-m1/_contre_audit_neon.json`.

### Étape -1.2 · Audit parallèle de la synthèse (`synthese/`)
- Lancer **1 appel Codex isolé** (`--model gpt-6.3-astra --effort high --no-search`) sur `logs/phase_m1/packets/_synthese.md` vers `synthese/phase-m1/_synthese.json` pour évaluer :
  1. si les 4 méta-programmes (`P1`–`P4`) couvrent un vrai spectre sociétal ou ont été comprimés par un même cadre budgétaire ;
  2. quelles sections de `_resume.md` / `scenarios-globaux.md` rééquilibrer éditorialement (visions devant, bouclage macro 2027–2032 préservé intact en Couche 2).

### Étape -1.3 · Porte de gouvernance du Coordinateur (ARRÊT OBLIGATOIRE Go/No-Go)
1. Agréger les 18 verdicts + `_contre_audit_neon.json` + `_synthese.json` dans :
   - `synthese/plan-recadrage-phase-m1.json` (source de vérité structurée) ;
   - `synthese/plan-recadrage-phase-m1.md` (rapport synthétique lisible en 2 minutes).
2. Effectuer les **3 contrôles de cohérence obligatoires** :
   - **Cohérence des `thinking_effort`** :
     - `REEQUILIBRAGE_LEGER` → **interdiction** de `xhigh`/`ultra`/`max` (utiliser `gpt-6.2-astra / medium` + `gpt-6.2-sol / low`).
     - `REFONTE_PARTIELLE` → `benchmark-voisins` (`gpt-6.2-sol / medium`, `--search`), `architecte-variantes` (`gpt-6.2-astra / high`), `avocat-du-diable` (`gpt-6.3-astra / high`), `redacteur-schema` (`gpt-6.2-astra / high`), `D2` (`gpt-6.2-sol / medium`).
     - `REFONTE_COMPLETE` → idem + `etat-des-lieux` (`gpt-6.2-sol / medium`, `--search`).
     - Escalade `xhigh` autorisée **uniquement** après un échec concret documenté en `high`.
   - **Portée de l’Étape 2 transversale** :
     - Si `nb(REFONTE_PARTIELLE + REFONTE_COMPLETE) == 0` → **Étape 2 non relancée** (simple rééquilibrage éditorial de `_resume.md` / `scenarios-globaux.md`).
     - Si `>= 1` → **Étape 2 différentielle** (`auditeur-interdependances` sur thèmes modifiés → `economiste-macro` + `simulate_macro_trajectories.py` → `assembleur-programmes`).
   - **Protection des acquis** : lister explicitement que les simulations 2027–2032, `coherence-budgetaire.md` et les chiffrages existants non remplacés sont conservés.
3. **STOP** : présenter le tableau récapitulatif des 18 thèmes (verdict, Axe A, Axe B, boucle proposée, modèles/`thinking_effort` vérifiés, impact Étape 2) et **attendre le Go/No-Go explicite de l’utilisateur** avant d’exécuter la moindre modification sur `themes/` ou `synthese/`.

---

## 6. Critères de complétion de cette première passe (avant Go/No-Go)

- [ ] `schemas/phase_m1_audit.schema.json` créé et valide.
- [ ] `scripts/export_phase_m1_packets.py` créé et exécuté (`18` paquets + `_synthese.md`, tous < 12 Ko).
- [ ] `18/18` fichiers `synthese/phase-m1/<theme_id>.json` générés en sessions isolées et valides au schéma.
- [ ] `synthese/phase-m1/_contre_audit_neon.json` (sondage inter-familles sur 3–4 thèmes) complété.
- [ ] `synthese/phase-m1/_synthese.json` complété.
- [ ] `synthese/plan-recadrage-phase-m1.json` et `synthese/plan-recadrage-phase-m1.md` générés avec contrôle de cohérence des `thinking_effort`.
- [ ] **Aucune** modification effectuée dans `themes/*/dossier.md`, `themes/*/manifest.json`, `web/` ou `politique/`.
- [ ] Commit Git propre sur `feat/v2-ux-programmes-politiques` (sans inclure `HISTORIQUE.md` / `TECHNICAL.md` modifiés par l’utilisateur).
