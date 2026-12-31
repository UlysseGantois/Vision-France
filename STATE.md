# Visions France · État du projet au 29 décembre 2026

**L’application permet de comparer quatre scénarios analytiques, d’explorer les positions sourcées de dix acteurs politiques sur 18 thèmes et de composer ou mixer une sélection libre.** La [référence historique](synthese/v3/baseline_ref.json) de la branche `feat/v3-extension-spectre` est gelée à `cf07fdf`. Après la clôture des prérequis R1–R7 au jalon `8df777d` et la consolidation de 01, 12 et de la synthèse, le porteur a [clos la campagne méthodologique V3-0.1 à .07](synthese/v3/CLOTURE_V3-0.md).

[Guide de lecture](README.md) · [Reproduire les contrôles](TECHNICAL.md) · [Comprendre les versions](HISTORIQUE.md)

## Ce que l’on peut conclure

### Trois verdicts indépendants à ne jamais confondre

1. **Validation éditoriale des dossiers** — Les 18 dossiers sont classés `SOLID`, pour une moyenne de **4,07/5**. Les deux nouveaux avis, [énergie](synthese/jury/01-energie-climat.json) et [fiscalité](synthese/jury/12-fiscalite-finances-publiques.json), attribuent chacun 4/5.
2. **Intégrité technique de la simulation `P1`–`P4`** : les 4 scénarios, leurs 72 choix, les 7 corrections (`SEC01`–`SEC05`, `DC01`–`DC02`) et les 109 conditions suspensives se réconcilient arithmétiquement.
3. **Soutenabilité macroéconomique** — La revue de synthèse conclut à **`SOLID`**. Le [jury de synthèse](synthese/jury/synthese.json) évalue la démonstration. La dette augmente encore dans les quatre trajectoires centrales. Le [jury global de financement](synthese/jury/global.json) reste archivé.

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
| P1 · Investir et protéger ensemble en Europe | 6,06 | 7,90 | **135,58** | 138,00 |
| P2 · Liberté de produire, autorité de l’État | 5,65 | 6,52 | **133,81** | 136,20 |
| P3 · Changer de métier sans quitter son territoire | 5,80 | 7,12 | **133,95** | 136,33 |
| P4 · Partager le temps et préserver les lieux de vie | 5,66 | 6,84 | **133,65** | 136,02 |

Le choc de taux touche les nouveaux emprunts et la dette renouvelée à échéance. Sans vote complémentaire, le déficit atteint 5,65 à 6,06 % du PIB en 2029 et 6,52 à 7,90 % en 2032.

Les [arbitrages jusqu’en 2037](synthese/scenarios-globaux.md#arbitrages-complémentaires-de-2029-à-2037) donnent un déficit de 2,68 à 2,90 % en 2029 après vote et de 3,42 à 3,77 % sous stress. Les barèmes testés atteignent dans certains cas 17 points supplémentaires de CSG sur les revenus d’activité ou 14 points de TVA au taux normal dès 2030. Les effets extrapolés restent très incertains. Après le vote initial et son renforcement, il manque encore 31,29 à 70,47 Md€ courants pour revenir à 3 % en 2037. Une décision supplémentaire par vision est testée séparément au regard de la stabilisation du ratio de dette.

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

- **Consolidation avant V3-0** — Les 18 manifestes, 180 fiches, quatre programmes et empreintes passent les contrôles. Les 241 tests Python et 30 tests web réussissent, ainsi que les builds locaux Vite et Cloudflare. Le [contre-audit GPT](synthese/v3/contre-audit-consolidation.json) précise les calculs vérifiés. Le relevé HTTP reste celui du 24 décembre.

## Clôture méthodologique et prochaine décision

Sur 27 mesures ciblées, l’[expérience interne V3-0.7](synthese/v3/pilote/experience07/rapport.md) relève un seul accord strict. En admettant les inférences, les deux lecteurs retiennent la même variante unique pour 12 mesures. Le porteur a tranché les [quatre questions de méthode](synthese/v3/pilote/experience07/arbitrages.json) dans les [décisions du 28 décembre](synthese/v3/CLOTURE_V3-0.md) (A/A/B/A). L’IA peut aider à rédiger une comparaison qualitative par mesure. Tout rattachement à une vision demande une vérification humaine.

Le [diagnostic V3-0.6](synthese/v3/pilote/diagnostic06/rapport.md) confirme l’échec de V3-0.2 au [protocole R4](politique/protocole_v3.json). Les comparaisons officielles de V3-0.3 à V3-0.5 et la publication de scores partisans restent suspendues. Les 45 fiches de validation externe restent fermées.

Le [diagnostic V3-0.8](synthese/v3/pilote/diagnostic08/rapport.md) du 28 décembre 2026, repris depuis `f2048c6`, couvre 18 thèmes, 108 paires, 72 retraits et 72 choix de P1–P4. Le porteur a clos V3-0 et [consigné ses décisions](synthese/v3/pilote/diagnostic08/arbitrages.json). L’étude européenne examinera au niveau 2 la priorité donnée au mandat national après un refus. Le minimum de pension reste à examiner comme droit transversal ou vision distincte. Pour les barrages, l’étude distinguera le titre d’exploitation de l’accès commercial. La présentation de la censure est maintenue à titre provisoire.

Pour la file d’attente (FILE), le porteur a reformulé la question. Il s’agit de comparer, dans les soins et la justice, l’ordre ordinaire, la dernière chance, le délai maximal et la latitude locale. Le choix de la priorité revient au citoyen. La lecture commencera par un arbitrage vécu, avec accès à toutes les options et à leurs sources.

**V3-1a · Europe · Clôture validée le 28 décembre 2026.** [Rapport](synthese/v3/pilote/europe31a/rapport.md) · [Décisions du porteur](synthese/v3/ARBITRAGES_V3-1a.md) · [Démonstrateur de clôture hors site](synthese/v3/pilote/europe31a/demonstrateur-cloture.html). Le jury juge la lecture `SOLID` et l’activation `A_RENFORCER`. Le catalogue reste inchangé et les 45 fiches externes restent fermées.

Le porteur retient un guide de premier niveau pour REFUS. Les trois conduites apparaissent à égalité, avec le droit constant comme repère. Seule une doctrine globale dotée de mécanismes, de sacrifices et d’un budget propres justifierait de rouvrir l’examen d’une variante. DECOUPAGE réserve les questions séparées aux choix indépendants. Le lecteur voit aussitôt le sacrifice et peut accéder directement aux visions complètes.

**V3-1c · Étape 0 validée localement le 29 décembre 2026.** Le [rapport](synthese/v3/pilote/essai31c/rapport.md) (livraison `3d0aecc`) présente l’essai de la [méthode révisée](synthese/v3/METHODE_PHILOSOPHIES.md) sur le travail et les retraites (06), puis sur l’énergie et le climat (01). À ce stade, le porteur devait trancher les deux questions du [bilan V3-1b](synthese/v3/pilote/energie31b/bilan-commun.md) sur la garantie de pension et le reclassement infructueux et préciser la portée de la maîtrise des barrages. La [note sur les raccordements](synthese/v3/pilote/essai31c/01/raccordement.md) précise comment représenter les priorités d’accès au réseau. Toute modification du catalogue, des schémas ou de P1–P4 et tout recalcul macro exigent un arbitrage humain explicite. L’activation et la publication restent soumises à des décisions distinctes.

**V3-0C · Validée localement le 29 décembre 2026.** Les deux pilotes et les seize autres thèmes du [mandat](synthese/v3/PROMPT_V3-0C.md) couvrent 36 situations fictives et 98 questions confrontées aux 72 visions. Le [bilan](synthese/v3/situations/bilan.md) recense 106 avis contrôlés et 23 rapprochements partiels avec les programmes. La [carte hors site](synthese/v3/situations/cartographie.html) permet de retrouver les preuves par vision ou par situation. Livraison `Visions-France-V3-0C.bundle`. Le [registre de remise](synthese/v3/situations/arbitrages.json) est scellé. Le porteur a donné son accord de principe pour une cinquième vision en 06. Sa conception et les quatre autres arbitrages restent ouverts. La compréhension humaine reste à vérifier.

**V3-2a · Validée localement le 29 décembre 2026.** Les [36 entrées](synthese/v3/consolidation2a/README.md) couvrent les 36 cas et renvoient aux 98 questions. La seconde lecture en reprend 62. Les 392 statuts et P1–P4 restent inchangés. La livraison cumulative `Visions-France-V3-2a.bundle` part de `e8c09ff` et inclut `2475a3d` puis `93531ca`.

**V3-2b · Étude close localement le 29 décembre 2026.** La [dernière passe V3-2b.2](synthese/v3/consolidation2b2/README.md) prolonge le [cahier du 06](synthese/v3/consolidation2a/cahier-06.md) et l’[étude initiale](synthese/v3/conception2b/README.md). Le jury s’est prononcé en faveur du test de compréhension sous réserve de précisions communes. Elles figurent dans les deux textes. Le financement et la faisabilité restent à établir. La livraison `Visions-France-V3-2b.2.bundle` inclut le jalon d’étude `bb547d3` sur la base `a28071d`. Les 72 variantes et les 72 choix de P1–P4 restent inchangés. Quatre arbitrages restent ouverts et les 45 fiches réservées restent fermées. Aucun test humain, aucune activation, aucun prototype, recalcul ou déploiement. À ce stade, V3-2c attendait l’accord du porteur.

**31 décembre 2026 · Le porteur a validé la [clôture exploratoire de V3-2](synthese/v3/BILAN_V3-2.md).** La compréhension autonome reste à vérifier. Selon les [arbitrages du 30 décembre](synthese/v3/ARBITRAGES_V3-2d.md), l’option A maintient le complément personnel visible hors simulation. Le choix entre B et C reste ouvert. Les 72 variantes et les 72 choix de P1–P4 restent inchangés.

**V3-3 · Deux chantiers remis le 31 décembre 2026.** Le [prototype B1](synthese/v3/b1/README.md) couvre des cas des thèmes 06, 01, 18 et 12. Sur les 18 passages et 23 usages du prototype, la [calibration du porteur](synthese/v3/CALIBRATION_V3-3_RESULTATS.md) a porté sur sept passages et cinq interprétations. Cinq attributions ont été confirmées, deux restent en attente et onze passages restent hors séance. La compréhension autonome reste à éprouver. Les 45 fiches réservées sont fermées.

**[Estimation ordre de grandeur]** Dans l’[audit des comptes](synthese/v3/audit_comptes/rapport.md), le témoin natif sans mesures nouvelles donne une dette de 134,09 % du PIB en 2032 (encours divisé par PIB nominal). La convention à déficit total constant donne 128,71 % (ratio précédent divisé par 1,0302, puis ajout de 5 points par an). Comparer P1–P4 au premier. Le rejeu confirme les calculs publiés sous leurs hypothèses. Les [écarts A1 à A7 et les calendriers 11 et 13](synthese/v3/audit_comptes/annexe.md) restent à arbitrer. Aucun flux modifié.
