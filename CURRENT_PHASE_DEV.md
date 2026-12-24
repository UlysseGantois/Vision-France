# CURRENT_PHASE_DEV.md — Phase -1 (Exécution Option A) : Recadrage éditorial & rééquilibrage vision / finances

> **Rôle de ce fichier** : brief opérationnel vivant et autosuffisant pour l’orchestrateur **`Gemini Neon (Medium)`** (`agy`).  
> **Branche Git active** : `feat/v2-recadrage-ux-politique` *(renommée depuis `feat/v2-ux-programmes-politiques`)*.  
> **État actuel** : **Phase -1 techniquement close le 24 décembre 2026** sur `feat/v2-recadrage-ux-politique`. La synthèse reste provisoire (`A_RENFORCER`). Prochaine étape, **Phase 0 V2**, à démarrer.
> **Périmètre interdit** : aucune modification dans `web/`, `politique/`, `HISTORIQUE.md` ou `TECHNICAL.md` (ces deux derniers portent des modifications locales de l’utilisateur).

---

## 1. État acquis (ne pas refaire)

- **Schémas & scripts prêts** : `schemas/phase_m1_audit.schema.json`, `schemas/phase_m1_synthese.schema.json`, `scripts/export_phase_m1_packets.py`, `scripts/run_phase_m1_audits.py`, `scripts/build_phase_m1_plan.py`.
- **Audits isolés validés** : `18/18` fichiers dans `synthese/phase-m1/<theme_id>.json`, audit synthèse `synthese/phase-m1/_synthese.json` (`REEQUILIBRAGE_EDITORIAL`, ouverture sociétale `5/5`, équilibre éditorial `2/5`), contre-audit inter-familles `synthese/phase-m1/_contre_audit_neon.json`.
- **Plan de référence** : `synthese/plan-recadrage-phase-m1.json` (source de vérité) et `synthese/plan-recadrage-phase-m1.md`.
- **Répartition validée (Option A)** :
  - **`3` OK (aucune action)** : `07-education-recherche`, `09-justice-prisons`, `10-securite-maintien-ordre`.
  - **`6` `REEQUILIBRAGE_LEGER`** : `02-industrie-souverainete`, `04-transports-mobilites`, `05-logement-urbanisme`, `11-drogues-addictions`, `15-culture-tourisme-amenagement`, `16-institutions-decentralisation`.
  - **`7` `REFONTE_PARTIELLE`** : `01-energie-climat`, `03-defense-armee`, `06-travail-retraites` *(brief renforcé)*, `08-sante-autonomie`, `13-agriculture-alimentation`, `14-numerique-ia`, `17-immigration-integration`.
  - **`2` `REFONTE_COMPLETE`** : `12-fiscalite-finances-publiques` *(variantes actuelles macro-neutralisées 0,00 à +0,04 Md€/an)*, `18-europe-politique-etrangere` *(Axe A 2/5, Axe B 1/5)*.

---

## 2. Règles d’exécution strictes

1. **Délégation 100 % Codex (`scripts/codex_worker.py`, `max_concurrency: 2`)** :
   - **Aucun sous-agent Gemini** pour rédiger ou éditer les dossiers ou les manifestes.
   - Respecter exactement les modèles et `thinking_effort` de `synthese/plan-recadrage-phase-m1.json` :
     - `etat-des-lieux` / `benchmark-voisins` : `gpt-6.2-sol` / `medium` (`--search`).
     - `architecte-variantes` / `redacteur-schema` : `gpt-6.2-astra` / `high`.
     - `avocat-du-diable` / `quality_gate` : `gpt-6.3-astra` / `high`.
     - `D2` JSON : `gpt-6.2-sol` / `medium` (`--no-search`, `--output-schema schemas/manifest.schema.json`).
     - `REEQUILIBRAGE_LEGER` : `gpt-6.2-astra` / `medium` (édition ciblée) + `gpt-6.2-sol` / `low` (JSON), **sans** relance de recherche web.
   - Escalade `xhigh` **uniquement** après un échec concret documenté en `high`. Plafond : **1 passe de correction ciblée (`D1_fix`) max** par thème.
   - Sur code `42` (`rate_limited`), **arrêt propre immédiat** sans écraser aucun fichier validé.
2. **Règle d’or éditoriale & compatibilité** :
   - Conserver **exactement 4 variantes par thème** (remplacer/réouvrir les variantes redondantes ou macro-neutralisées plutôt que d’ajouter une 5e).
   - **Zéro suppression** du travail financier existant : les finances publiques sont **un indicateur arithmétiquement vérifiable parmi d’autres** (recettes modulables par la fiscalité), jamais un filtre censeur.
   - Préserver les sources primaires vérifiées et réutiliser tout ce qui reste valide.
3. **Discipline de contexte (orchestrateur `Gemini Neon`)** :
   - Ne **jamais** charger un `dossier.md`, `notes/*.md` ou `scenarios-globaux.md` complet dans le contexte orchestrateur. Piloter uniquement via JSON compacts, validateurs Python et paquets compacts.
4. **Hygiène Git & agent `journal-phase` (mise à jour de ce fichier)** :
   - Un commit Git dédié par vague (ou par thème pour la Vague 1), **sans jamais** inclure `HISTORIQUE.md` / `TECHNICAL.md` ni `logs/phase_m1/` temporaire sauf si explicitement demandé.
   - **Règle d’automatisation `journal-phase`** : déclencher l’agent léger `journal-phase` (`.codex/agents/journal-phase.toml` en `gpt-6-luna / low`, ou `.agents/agents/journal-phase.md` en `Gemini Helium / low`) **uniquement à chaque fin de vague ou gros jalon validé** (pas à chaque petit commit, afin d’éviter le bruit inutile). Il ne lit que `git log --oneline -n 10`, ce fichier et les JSON de statut compacts pour cocher et résumer la section **« Journal d’avancement »** en quelques secondes.

---

## 3. Plan d’exécution par vagues (Option A)

### Vague 1 · Pilote fort (`REFONTE_COMPLETE`) — POINT D’ÉTAPE OBLIGATOIRE
- Thèmes : **`12-fiscalite-finances-publiques`** et **`18-europe-politique-etrangere`**.
- Boucle par thème : `etat-des-lieux` + `benchmark-voisins` (`6.2-sol / med --search`) → `architecte-variantes` (`6.2-astra / high`) → `avocat-du-diable` (`6.3-astra / high`) → `redacteur-schema` (`6.2-astra / high`) → `quality_gate` (`6.3-astra / high`, max 1 `D1_fix`) → `D2` manifeste (`6.2-sol / med`).
- Validation : `uv run --no-sync python scripts/validate_manifests.py themes/<theme_id>`.
- **Contre-audit inter-familles obligatoire** : `Gemini Neon (High)` relit uniquement les **paquets compacts régénérés** (via `export_phase_m1_packets.py`) pour confirmer la réouverture réelle des visions et l’absence de dérive.
- Commit dédié par thème, mise à jour du journal ci-dessous, puis **point d’étape compact à l’utilisateur** avant les Vagues 2–4.

### Vague 2 · `REFONTE_PARTIELLE` (lots de 2)
- Thèmes : `01-energie-climat`, `03-defense-armee`, `06-travail-retraites` *(brief renforcé)*, `08-sante-autonomie`, `13-agriculture-alimentation`, `14-numerique-ia`, `17-immigration-integration`.
- Boucle ciblée : `benchmark-voisins` ciblé → `architecte-variantes` (variante(s) à remplacer/ouvrir) → `avocat-du-diable` → `redacteur-schema` → `quality_gate` (max 1 `D1_fix`) → `D2` manifeste.
- Validation : `validate_manifests.py` sur chaque thème + commit par lot.

### Vague 3 · `REEQUILIBRAGE_LEGER` (sans recherche web)
- Thèmes : `02-industrie-souverainete`, `04-transports-mobilites`, `05-logement-urbanisme`, `11-drogues-addictions`, `15-culture-tourisme-amenagement`, `16-institutions-decentralisation`.
- Retouche chirurgicale des `chiffres_cles` et du cadrage pour rééquilibrer dimensions non financières et indicateurs comptables, **sans** modifier le fond des 4 variantes ni relancer l’Étape 1.
- Validation : `validate_manifests.py` + commit groupé.

### Vague 4 · Étape 2 différentielle & rééquilibrage éditorial de la synthèse
- **Déclenchée uniquement une fois les 15 thèmes modifiés validés.**
- `auditeur-interdependances` (`gpt-6.3-astra / high`) sur les **9 thèmes refondus** → `economiste-macro` (`gpt-6.3-astra / high`) + `scripts/simulate_macro_trajectories.py` → `assembleur-programmes` (`gpt-6.3-astra / high`, si un choix ou un scénario doit bouger).
- Rééquilibrage éditorial **Couche 1** de `synthese/_resume.md` et `synthese/scenarios-globaux.md` : visions de société et arbitrages de valeurs en tête ; bouclage macro 2027–2032, `coherence-budgetaire.md` et chocs OAT conservés **intacts** en Couche 2.
- Vérifications finales obligatoires :
  - `uv run --no-sync python scripts/validate_manifests.py --strict-all`
  - `uv run --no-sync python scripts/simulate_macro_trajectories.py`
  - `uv run --no-sync python scripts/check_synthese.py`
  - `uv run --no-sync python scripts/passage_budgetaire.py`
  - `uv run --no-sync pytest -q`
- Contre-audit final court : `gpt-6.3-astra` (lecture seule, `xhigh` court autorisé ici) + sondage `Gemini Neon (High)`.

---

## 4. Journal d’avancement (à mettre à jour à chaque fin de vague)

- [x] **Audits `-1.0` → `-1.3`** — `5982c7f` (`18/18` thèmes + `_synthese.json` + `_contre_audit_neon.json` + plan consolidé).
- [x] **Vague 1** (`12`, `18`) — `dbc92a5` (`12` : `17 217` mots, Axe A `2→5`, Axe B `2→4`, soldes `[−29,54 ; +35,0]` ; `18` : `17 742` mots, Axe A `2→4`, Axe B `1→4`, soldes `[−1,401 ; −4,102]` ; `validate_manifests.py` OK + contre-audit `Neon High` PASS).
- [x] **Vague 2** (`01`, `03`, `06`, `08`, `13`, `14`, `17`) — `c029f22` (`7/7` thèmes `REFONTE_PARTIELLE` validés par `validate_manifests.py`, `7/7` en-têtes `## Résumé structuré (handoff)` vérifiés, poussé sur `origin/feat/v2-recadrage-ux-politique`).
- [x] **Vague 3** (`02`, `04`, `05`, `11`, `15`, `16`) — `89a8ed9` (`6/6` thèmes `REEQUILIBRAGE_LEGER` validés, `validate_manifests.py --strict-all` = `18/18` OK, poussé sur `origin/feat/v2-recadrage-ux-politique`).
- [x] **Vague 4** (Étape 2 différentielle + rééquilibrage synthèse + vérifications + jury V2) — `2a9f037` (Étape 2 différentielle publiée avec handoffs critiques, rééquilibrage Couche 1 de `_resume.md` et `scenarios-globaux.md`, `jury-editorial` V2 sur 9 thèmes refondus = `7/9` `SOLID` et `8/9` à `5/5` en différenciation, `validate_manifests --strict-all` `18/18` OK, `check_synthese.py` OK, `passage_budgetaire.py` OK ; point ouvert recalibrage dédié : `simulate_macro_trajectories.py` et `tests/test_simulate_macro_trajectories.py` encodant encore les invariants V1 `105` conditions / `P2-01=2,02` / `P2-12` CFE).
- [x] **Clôture technique de la Phase -1 · 24 décembre 2026** — Macro `cf5a30a` (4 programmes × 18 thèmes, 109 conditions), audit `cab9e28` (relevé `audit_deterministe.py` de 1 600 URL en vague 4, puis 1 519 références actives réindexées avec `--reuse-http` sans nouvelle mesure), profils `fd101d3` (5/5). Empreintes SHA-256 de `synthese/jury/synthese.json` vérifiées. Avis `A_RENFORCER` sur les ventilations, les calendriers et le financement. Les 94 tests et la compilation des données web passent.
