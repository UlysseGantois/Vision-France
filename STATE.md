# Visions France · État du projet au 25 décembre 2026

**L’application permet de comparer quatre scénarios analytiques, d’explorer les positions sourcées de dix acteurs politiques sur 18 thèmes et de composer ou mixer une sélection libre.** La référence factuelle de la branche active `feat/v3-extension-spectre` (`cf07fdf`) est gelée automatiquement dans [synthese/v3/baseline_ref.json](synthese/v3/baseline_ref.json). La **Phase V3-−1 (pré-requis bloquants R1–R7)** est en cours d’exécution selon [ROADMAP.md](ROADMAP.md).

[Guide de lecture](README.md) · [Reproduire les contrôles](TECHNICAL.md) · [Comprendre les versions](HISTORIQUE.md)

## Ce que l’on peut conclure

### Trois verdicts indépendants à ne jamais confondre

1. **Validation éditoriale des dossiers** : **16 dossiers `SOLID` et 2 dossiers `A_RENFORCER`** (`01-energie-climat` à `3,6/5` et `12-fiscalite-finances-publiques` à `3,8/5`), pour une moyenne de **`4,03/5`**.
2. **Intégrité technique de la simulation `P1`–`P4`** : les 4 scénarios, leurs 72 choix, les 7 corrections (`SEC01`–`SEC05`, `DC01`–`DC02`) et les 109 conditions suspensives se réconcilient arithmétiquement.
3. **Soutenabilité macroéconomique et revue globale** : la revue de synthèse [synthese/jury/synthese.json](synthese/jury/synthese.json) conclut **`A_RENFORCER`** (édition marquée `provisoire`, 3 défauts majeurs sur la ventilation 30/35/35, le calendrier linéaire civil et l’absence de couverture chiffrée complète de l’écart aux 3 % en 2029). Le [jury global de financement](synthese/jury/global.json) antérieur reste archivé (`SOLID`).

### Les dossiers sont étayés, les coûts restent des ordres de grandeur

L’[audit éditorial](synthese/rapport-audit.md) examine les preuves, la différence entre les variantes, leur transposition en France, le traitement des objections et la crédibilité des coûts. Des agents d’IA ont réalisé ces évaluations. La note mesure leur appréciation de la documentation. Elle ne donne aucune probabilité de réussite.

| Indicateur | Audit initial `82928c8` | Référence gelée (`cf07fdf`) |
|---|---:|---:|
| Thèmes valides au contrôle strict | 18/18 | 18/18 |
| Dossiers jugés `SOLID` / `A_RENFORCER` | 9 / 9 | **16 / 2** (`01`, `12`) |
| Moyenne des notes sur 5 | 3,77 | **4,03** |
| Chiffrages classés en ordre de grandeur | 60/72 | **72/72** |
| Dépendances bloquantes / conditions activées (`P1`–`P4`) | 100 / 100 | **113 (`D001`–`D113`) / 109** |

Aucun des **72 chiffrages** sectoriels ne relève d’une confiance élevée ni d’une extrapolation moyenne : tous sont explicitement classés `faible_ordre_grandeur` dans les manifestes. Les réserves sectorielles sur `01-energie-climat` et `12-fiscalite-finances-publiques` ainsi que les 3 défauts majeurs de `synthese/jury/synthese.json` restent visibles.

### Les choix sont compatibles sous conditions, la dette reste orientée à la hausse

Les quatre programmes n’activent aucun conflit bloquant dans la [matrice](synthese/rapport-interdependances.md). Parmi les **109 conditions suspensives** activées (sur 113 dépendances bloquantes `D001`–`D113`), **28 sont critiques dès l’an 1** (7 par programme). Une autorisation manquante suspend les flux conditionnels concernés.

**[Estimation ordre de grandeur]** Résultats vérifiés des [comptes annuels](synthese/coherence-budgetaire.md) (`synthese/scenarios-globaux.json`), en pourcentage du produit intérieur brut (PIB).

| Programme | Déficit 2029 | Déficit 2032 | Dette 2032 (central) | Dette 2032 (+100 pb) |
|---|---:|---:|---:|---:|
| P1 · Investir et protéger ensemble en Europe | 6,20 | 7,70 | **135,02** | 137,44 |
| P2 · Liberté de produire, autorité de l’État | 5,63 | 6,53 | **133,81** | 136,19 |
| P3 · Changer de métier sans quitter son territoire | 5,79 | 7,05 | **133,59** | 135,97 |
| P4 · Partager le temps et préserver les lieux de vie | 5,71 | 6,84 | **133,66** | 136,04 |

Le choc de taux touche les nouveaux emprunts de l’État et la dette renouvelée à échéance. Dans les quatre trajectoires centrales, le déficit dépasse largement 3 % du PIB en 2029 (5,63 à 6,20 %) et 2032 (6,53 à 7,70 %), et la dette continue de progresser en 2032 sans stabilisation acquise.

## Ce qui a été vérifié

### Accessibilité des sources

Dans l’[audit détaillé](synthese/audit-qualite.json) du **24 décembre 2026 (17 h 09 UTC)**, le contrôle global dénombre **1 519 adresses distinctes** après dédoublonnage des dossiers et de la synthèse (**1 370** réponses HTTP exploitables).

| Résultat du contrôle global (`audit-qualite.json`) | Adresses | Part |
|---|---:|---:|
| Accessibles (`2xx` : 1 051 · `3xx` : 49) | **1 100** | **72,4 %** |
| Accès refusé au robot (`403` / `429`) | **248** | 16,3 % |
| Liens morts (`404` : 8 · `DNS` : 1) | **9** | 0,6 % |
| Autres incidents (TLS, timeouts, 5xx, connexion) | **162** | 10,7 % |

Une redirection ou un code 200 ne démontre pas que la source valide le propos ; il faut retrouver le passage cité. La [contre-vérification réseau](synthese/controle-http-complementaire.md) documente une mesure antérieure.

### Couche politique et diagnostics de référence (`baseline_ref.json`)

- **Couche `politique/` (180 fiches, 551 mesures)** — 10 acteurs × 18 thèmes validés (`82 unique`, `23 hybride_pondere`, `75 hors_spectre`, `0 non_documente`), **551 mesures** dont **478 non chiffrées (86,8 %)**, **73 chiffrées par le parti** et **0 évaluée par organisme indépendant** ; millésimes : **140** `2027`, **33** `votes_declaratif`, **7** `2024_legislatives`, **0** `2022_fallback` ; part hors spectre moyenne **`85,19 %`** (médiane **`87 %`**).
- **Contrôles de référence V2 → V3-−1** — Avant migration R2 : 1 seule fiche interpolée (`nouvelle-energie/02-industrie-souverainete`), 3 fiches à couverture > 50 % (`nouvelle-energie/02`, `lr/06`, `rn/06`), 8 à exactement 50 %. Dans l’ACP 2D globale (`all`), `P1`–`P4` concentrent **`90,06 %`** de l’inertie contre **`9,94 %`** pour les 10 acteurs, avec $\sigma_2/\sigma_3 = 1{,}0029$ (quasi-dégénérescence du plan 2D, traitée par R7).

### Reproductibilité technique

- **Instantané de référence `cf07fdf`** — `pytest -q` : **189 PASS** ; `npm.cmd --prefix web test` : **29 PASS** ; `validate_politique.py --full` : **PASS** (10 acteurs, 180 fiches, 207 URL distinctes sans contrôle HTTP) ; `check_synthese.py` : échoue sur l’empreinte unique mélangeant corpus et `AGENTS.md` (résolu par la séparation en 4 empreintes de Phase V3-−1).

## Priorités en cours (Phase V3-−1)

1. **Lever intégralement les 7 pré-requis bloquants R1–R7** ([ROADMAP.md](ROADMAP.md) § 1) sans modifier les 72 variantes historiques pendant V3-−1.
2. **Arbitrage humain consigné sur les réserves historiques (`01`, `12`, `synthese`)** : une passe éditoriale et macro dédiée devra **consolider `01-energie-climat`, `12-fiscalite-finances-publiques` et `synthese/jury/synthese.json` après clôture de V3-−1 et avant l’ouverture de V3-0** (hors périmètre immédiat de R1–R7).
3. **Valider les 4 empreintes, le registre `D001`–`D113`, la migration atomique R2 des 180 fiches et le build Cloudflare fail-fast** avant la porte Go/No-Go finale de V3-−1.
