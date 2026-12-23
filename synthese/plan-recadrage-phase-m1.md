# Plan de recadrage Phase -1 — Porte de gouvernance (-1.3 · Go/No-Go)

> **Statut** : ARRÊT OBLIGATOIRE avant toute écriture dans `themes/`, `synthese/` (hors artefacts Phase -1), `web/` ou `politique/`.

## 1. Synthèse exécutive
- **Verdicts Codex bruts (`gpt-6.3-astra / high`, 18 sessions isolées)** : `0` OK · `9` Rééquilibrage léger · `8` Refonte partielle · `1` Refonte complète.
- **Verdicts gouvernance recommandés (après contre-audit `Gemini Neon High` sur 4 thèmes)** : **`3` OK** · **`6` Rééquilibrage léger** · **`7` Refonte partielle** · **`2` Refonte complète**.
- **Audit synthèse (`_synthese.json`)** : `REEQUILIBRAGE_EDITORIAL` (ouverture sociétale P1–P4 = `5/5`, équilibre éditorial = `2/5`, compression budgétaire des 4 méta-programmes = `false`).
- **Impact Étape 2 transversale** : **`ETAPE_2_DIFFERENTIELLE`** (`9` thèmes en refonte partielle/complète → `auditeur-interdependances` sur thèmes modifiés → `economiste-macro` + `simulate_macro_trajectories.py` → `assembleur-programmes` + rééquilibrage Couche 1 de `_resume.md` / `scenarios-globaux.md`).

## 2. Tableau récapitulatif des 18 thèmes

| # | Thème | Verdict (Gouv. / Codex) | Axe A | Axe B | Boucle proposée | Modèles & `thinking_effort` vérifiés | Étape 2 |
|---|---|---|---|---|---|---|---|
| 01 | `01-energie-climat` | **REFONTE_PARTIELLE** | 3/5 (1 éc.) | 3/5 | `ETAPE_1_PARTIELLE` | bench(6.2-sol/med,search) → arch(6.2-astra/high) → crit(6.3-astra/high) → redac(6.2-astra/high) → D2(6.2-sol/med) | Oui (diff.) |
| 02 | `02-industrie-souverainete` | **REEQUILIBRAGE_LEGER** | 5/5 (0 éc.) | 2/5 | `REEQUILIBRAGE_LEGER` | 6.2-astra/med + 6.2-sol/low | Non |
| 03 | `03-defense-armee` | **REFONTE_PARTIELLE** | 2/5 (3 éc.) | 2/5 | `ETAPE_1_PARTIELLE` | bench(6.2-sol/med,search) → arch(6.2-astra/high) → crit(6.3-astra/high) → redac(6.2-astra/high) → D2(6.2-sol/med) | Oui (diff.) |
| 04 | `04-transports-mobilites` | **REEQUILIBRAGE_LEGER** | 4/5 (0 éc.) | 3/5 | `REEQUILIBRAGE_LEGER` | 6.2-astra/med + 6.2-sol/low | Non |
| 05 | `05-logement-urbanisme` | **REEQUILIBRAGE_LEGER** | 5/5 (0 éc.) | 3/5 | `REEQUILIBRAGE_LEGER` | 6.2-astra/med + 6.2-sol/low | Non |
| 06 | `06-travail-retraites` | **REFONTE_PARTIELLE** | 2/5 (3 éc.) | 4/5 | `ETAPE_1_PARTIELLE` | bench(6.2-sol/med,search) → arch(6.2-astra/high) → crit(6.3-astra/high) → redac(6.2-astra/high) → D2(6.2-sol/med) | Oui (diff.) |
| 07 | `07-education-recherche` | **OK** *(Codex: REEQUILIBRAGE_LEGER)* | 4/5 (0 éc.) | 4/5 | `AUCUNE` | Aucun agent | Non |
| 08 | `08-sante-autonomie` | **REFONTE_PARTIELLE** | 3/5 (1 éc.) | 2/5 | `ETAPE_1_PARTIELLE` | bench(6.2-sol/med,search) → arch(6.2-astra/high) → crit(6.3-astra/high) → redac(6.2-astra/high) → D2(6.2-sol/med) | Oui (diff.) |
| 09 | `09-justice-prisons` | **OK** *(Codex: REEQUILIBRAGE_LEGER)* | 4/5 (0 éc.) | 4/5 | `AUCUNE` | Aucun agent | Non |
| 10 | `10-securite-maintien-ordre` | **OK** *(Codex: REEQUILIBRAGE_LEGER)* | 4/5 (0 éc.) | 4/5 | `AUCUNE` | Aucun agent | Non |
| 11 | `11-drogues-addictions` | **REEQUILIBRAGE_LEGER** | 4/5 (0 éc.) | 3/5 | `REEQUILIBRAGE_LEGER` | 6.2-astra/med + 6.2-sol/low | Non |
| 12 | `12-fiscalite-finances-publiques` | **REFONTE_COMPLETE** *(Codex: REFONTE_PARTIELLE)* | 2/5 (2 éc.) | 2/5 | `ETAPE_1_COMPLETE` | edl+bench(6.2-sol/med,search) → arch(6.2-astra/high) → crit(6.3-astra/high) → redac(6.2-astra/high) → D2(6.2-sol/med) | Oui (diff.) |
| 13 | `13-agriculture-alimentation` | **REFONTE_PARTIELLE** | 3/5 (1 éc.) | 4/5 | `ETAPE_1_PARTIELLE` | bench(6.2-sol/med,search) → arch(6.2-astra/high) → crit(6.3-astra/high) → redac(6.2-astra/high) → D2(6.2-sol/med) | Oui (diff.) |
| 14 | `14-numerique-ia` | **REFONTE_PARTIELLE** | 3/5 (2 éc.) | 4/5 | `ETAPE_1_PARTIELLE` | bench(6.2-sol/med,search) → arch(6.2-astra/high) → crit(6.3-astra/high) → redac(6.2-astra/high) → D2(6.2-sol/med) | Oui (diff.) |
| 15 | `15-culture-tourisme-amenagement` | **REEQUILIBRAGE_LEGER** | 4/5 (0 éc.) | 3/5 | `REEQUILIBRAGE_LEGER` | 6.2-astra/med + 6.2-sol/low | Non |
| 16 | `16-institutions-decentralisation` | **REEQUILIBRAGE_LEGER** | 4/5 (1 éc.) | 2/5 | `REEQUILIBRAGE_LEGER` | 6.2-astra/med + 6.2-sol/low | Non |
| 17 | `17-immigration-integration` | **REFONTE_PARTIELLE** | 3/5 (2 éc.) | 4/5 | `ETAPE_1_PARTIELLE` | bench(6.2-sol/med,search) → arch(6.2-astra/high) → crit(6.3-astra/high) → redac(6.2-astra/high) → D2(6.2-sol/med) | Oui (diff.) |
| 18 | `18-europe-politique-etrangere` | **REFONTE_COMPLETE** | 2/5 (4 éc.) | 1/5 | `ETAPE_1_COMPLETE` | edl+bench(6.2-sol/med,search) → arch(6.2-astra/high) → crit(6.3-astra/high) → redac(6.2-astra/high) → D2(6.2-sol/med) | Oui (diff.) |

## 3. Enseignements du contre-audit inter-familles (`Gemini Neon High`)
- **Biais systémique détecté** : Sur cet échantillon, Codex (gpt-6.3-astra) présente un biais asymétrique de compression vers le milieu : (1) un biais de sévérité perfectionniste sur l'Axe B en haut de distribution, qui applique mécaniquement une grille anti-financière (jusqu'à sanctionner l'ordre des puces dans 07-education-recherche pourtant à 67 % non financier, ou des séries macro-budgétaires légitimes dans 12-fiscalite-finances-publiques), expliquant l'absence totale de verdict OK sur les 18 thèmes ; (2) à l'inverse, une forme de frilosité analytique sur l'Axe A face aux variantes macro-neutralisées mais formellement distinctes (12-fiscalite-finances-publiques, et partiellement 06-travail-retraites), où Codex sous-évalue le rapport entre l'ordre de grandeur des soldes proposés et le périmètre macroéconomique requis par l'Étape 2.
- **Ajustements appliqués dans la recommandation gouvernance** :
  - `07-education-recherche` : `REEQUILIBRAGE_LEGER` → **`OK`** (Contre-audit Neon High (faux_positif_codex) : Reclasser en OK (aucune boucle d'agents à déclencher). L'ordre des 3 premiers chiffres clés et la fusion des deux lignes de bourses relèvent d'un polissage éditorial marginal qui n)
  - `09-justice-prisons` : `REEQUILIBRAGE_LEGER` → **`OK`** (Règle seuil OK (contre-audit Neon High) : A>=4, B>=4, 0 variante écartée et 0 impact Étape 2 → reclassé OK sans boucle d'agents.)
  - `10-securite-maintien-ordre` : `REEQUILIBRAGE_LEGER` → **`OK`** (Règle seuil OK (contre-audit Neon High) : A>=4, B>=4, 0 variante écartée et 0 impact Étape 2 → reclassé OK sans boucle d'agents.)
  - `12-fiscalite-finances-publiques` : `REFONTE_PARTIELLE` → **`REFONTE_COMPLETE`** (Contre-audit Neon High (faux_negatif_codex) : Reclasser en REFONTE_COMPLETE (avec consigne stricte de préserver intact le socle macro-budgétaire existant de l'état des lieux). Compléter `etat-des-lieux` avec la ventilation des)
- **Renforcement de brief sans changement de verdict** : `06-travail-retraites` reste en `REFONTE_PARTIELLE`, avec consigne d'interdire les micro-dispositifs à solde quasi nul et d'intégrer le clivage allègements bas salaires (95 Md€) / assurance chômage / marché du travail.

## 4. Contrôles de gouvernance & protection des acquis
- **Cohérence des `thinking_effort`** : vérifiée sur 18/18 thèmes (`xhigh`/`max`/`ultra` bloqués par défaut ; `REEQUILIBRAGE_LEGER` strictement borné à `medium`/`low`). Anomalies brutes corrigées : `0`.
- **Acquis financiers & macro strictement préservés** :
  - Simulations macroéconomiques 2027–2032 (`simulate_macro_trajectories.py`, `modele-macro.json`, courbes déficit/dette/charge OAT).
  - Intégralité de `synthese/coherence-budgetaire.md` conservée intacte en Couche 2 (stress-test financier).
  - Chiffrages budgétaires existants et hypothèses SEC 2010 des variantes non remplacées.
  - Matrice des 1 139 interdépendances et registre des 105 conditions suspensives (mise à jour différentielle uniquement sur les thèmes refondus).
  - Barèmes explicites de financement (CSG, TVA, pensions) requalifiés comme arbitrages de simulation en Couche 2.
  - Archives d'audit V1 (`synthese/jury/*.json`) et scripts de validation (`validate_manifests.py`, `check_synthese.py`).

## 5. Options de Go / No-Go proposées à l'utilisateur
1. **Option A (Recommandée — Plan gouvernance complet)** : `3 OK` (`07`, `09`, `10`), `6 REEQUILIBRAGE_LEGER`, `7 REFONTE_PARTIELLE`, `2 REFONTE_COMPLETE` (`12`, `18`), suivi de l'**Étape 2 différentielle** et du rééquilibrage éditorial de `_resume.md` / `scenarios-globaux.md`.
2. **Option B (Vague prioritaire macro/stratégique)** : lancer d'abord uniquement les 2 `REFONTE_COMPLETE` (`12-fiscalite-finances-publiques`, `18-europe-politique-etrangere`) + les `REFONTE_PARTIELLE` les plus critiques (`03`, `06`, `08`), puis décider pour le reste.
3. **Option C (Éditorial seul — sans Étape 2)** : renoncer aux refontes de variantes, limiter Phase -1 aux `REEQUILIBRAGE_LEGER` et au rééquilibrage éditorial Couche 1 de la synthèse, et passer directement en Phase 0.
