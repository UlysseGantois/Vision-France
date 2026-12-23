# Vision France V2 · Roadmap, Objectifs & Architecture Multi-Agents

> **Statut** : document de réflexion et de cadrage (aucune ligne de code modifiée).  
> **Branche** : `feat/v2-ux-programmes-politiques` (issue de `main` / `a5777cc`).  
> **Point de départ** : un corpus solide (`18/18 SOLID`, 72 variantes, 4 méta-programmes, 1 139 interdépendances, simulation macro 2027–2032), mais souffrant d'une **dérive financière et technique à l'écran** (documentée dans [HISTORIQUE.md](HISTORIQUE.md) §5) et d'une **absence de passerelle vers l'offre politique réelle 2027**.

---

## 1. Diagnostic de l'existant : pourquoi l'interface actuelle freine la découverte

L'audit des cinq vues actuelles ([Cockpit.tsx](web/src/Cockpit.tsx), [Reader.tsx](web/src/Reader.tsx), [Configurator.tsx](web/src/Configurator.tsx), [Compare.tsx](web/src/Compare.tsx), [MacroComparison.tsx](web/src/MacroComparison.tsx), [Graph.tsx](web/src/Graph.tsx)) met en évidence **trois frictions structurelles** :

1. **Une porte d'entrée d'auditeur interne, pas de citoyen** : l'utilisateur atterrit sur `Cockpit & Qualité` (note moyenne `4,1/5`, taux de liens HTTP `78,3 %`, filtre *« thèmes à retravailler : 0 »*). Rien n'explique en 20 secondes à quoi sert le site, ni par où commencer.
2. **Une surcharge et une redondance d'indicateurs** :
   - Sur `Comparaison`, la dette/PIB et le déficit/PIB apparaissent **trois fois** (courbes, en-tête du tableau sectoriel, frise 5 ans), aux côtés de deux blocs budgétaires complets (*brut* + *ajusté* = 18 chiffres/programme), des barèmes CSG/TVA/pensions, de 4 agrégats macro (*besoin sectoriel*, *financement national*, *marge directe*, *retour PO*), de 22 à 41 assiettes fiscales (statique / net dynamique / min / max), des plafonds P2 en M€, des 105 conditions suspensives, d'un profil macro à 7 couleurs et d'une analyse OAT.
   - Plusieurs indicateurs affichés au premier plan ont aujourd'hui une **entropie quasi nulle** : badge `SOLID` identique sur 18/18 thèmes, ligne `Confiance : Faible · ordre de grandeur` identique sur 71/72 variantes, statuts HTTP détaillés répétés sur trois vues.
   - Le jargon budgétaire (*SEC 2010*, *bornes croisées hors corrélations*, *spread OAT*, *retour PO*) est exposé sans médiation, avec un risque élevé de confusion entre **solde des mesures** et **déficit public national** (risque déjà pointé dans [STATE.md](STATE.md)).
3. **Un corpus analytique encore déconnecté du débat politique réel** : les 4 scénarios (`P1`–`P4`) sont précieux pour penser hors du clivage gauche/droite, mais un citoyen ne peut pas savoir de quel parti ou candidat une mesure se rapproche, ni tester ce qui se passe lorsqu'il **mixe** des propositions issues de programmes politiques différents.

---

## 2. Cap produit V2 : 3 objectifs et 4 principes non négociables

### Objectifs
1. **Rendre la première expérience immédiatement lisible et accueillante**, sans jamais supprimer ni édulcorer la profondeur analytique existante.
2. **Désencombrer et traduire les indicateurs**, pour qu'un non-expert comprenne les ordres de grandeur et les arbitrages sans avoir un économiste à côté de lui.
3. **Connecter le corpus à la politique actuelle (2027)** : rattacher de manière nuancée et sourcée les mesures aux programmes réels, révéler les proximités, et permettre de mixer les programmes tout en révélant leurs contradictions.

### Principes non négociables (hérités de [AGENTS.md](AGENTS.md))
- **Zéro militantisme, zéro note sur les partis** : aucun parti ni candidat ne reçoit de note `/5` ni de badge `SOLID` / `A_REFAIRE`. Même exigence de sources primaires et même symétrie de critique (angles morts, financements manquants) pour tous.
- **Zéro donnée ou calcul inventé côté navigateur** : tout chiffrage, équivalent parlant ou score de proximité reste 100 % déterministe, traçable et reproductible hors ligne (aucun appel LLM en runtime).
- **Étanchéité des couches de données** : la nouvelle couche `politique/` ne modifie ni les 18 dossiers validés (`themes/*/dossier.md`, `manifest.json`), ni les calculs macro de référence (`synthese/`).
- **Profondeur préservée à 100 %** : chaque courbe, assiette fiscale, condition suspensive, critique d'Avocat du diable et lien HTTP reste accessible à la demande.

---

## 3. Chantier 1 · Simplifier la première expérience (Architecture à 3 profondeurs)

L'idée centrale est d'appliquer la **divulgation progressive** (*Progressive Disclosure*) recommandée dans [HISTORIQUE.md](HISTORIQUE.md) §7 : séparer nettement la **Couche 1 (Choix de société)** de la **Couche 2 (Stress-test budgétaire)** et de la **Couche 3 (Audit & Méthode)**.

### 3.1 Nouvelle page de garde (`#accueil`)
Remplace `Cockpit & Qualité` comme page d'entrée. Objectif : compréhension en **moins de 30 secondes**, sans tableau technique ni jauge d'audit.

- **Bloc 1 — La promesse (3 lignes)** : *« Explorer les vrais choix pour la France 2027–2037 : ce que propose chaque option, qui y gagne, qui paie, et ce qui coince quand on combine des mesures. »*
- **Bloc 2 — Trois portes d'entrée par intention** (remplaçant les 5 onglets techniques à égalité) :
  1. **Comprendre un sujet** (*Logement, Santé, Énergie, Retraites…*) → accès rapide par pôle ou par préoccupation du quotidien vers le **Lecteur (niveau Essentiel)**.
  2. **Comparer les visions (et les partis)** → **Comparateur (Couche 1 : choix de société)**, avec passerelle vers le stress-test macro 2027–2032.
  3. **Composer ou mixer mon programme** → **Mon programme** (démarrage libre, depuis un scénario analytique, ou depuis un programme politique actuel).
- **Bloc 3 — Contrat de confiance (sobre)** : 3 faits vérifiables (*18 thèmes · 72 options contrastées · sources publiques vérifiables, sans parti pris*) + lien discret vers **Méthode & Audit** (l'ex-Cockpit).

### 3.2 Nouvelle navigation (4 entrées principales + 1 entrée Méthode)

| Entrée | Rôle | Ce qu'elle absorbe |
|---|---|---|
| **Accueil** | Expliquer le site et orienter selon l'intention | Nouveau |
| **Thèmes** *(ex-Lecteur)* | Comprendre un sujet et ses 4 options | Index des 18 thèmes + Lecteur |
| **Comparer** | Confronter les 4 scénarios et (à terme) les blocs politiques | Comparaison Couche 1 + onglet *Stress-test macro 2027–2032* |
| **Mon programme** *(ex-Programme à la carte)* | Choisir, mixer et tester la cohérence de sa sélection | Configurateur + alertes contextuelles + boussole politique |
| **Méthode & Audit** *(lien discret header/footer)* | Transparence totale, qualité du corpus et graphe complet | Ex-`Cockpit & Qualité` + `Carte des 1 139 interdépendances` |

### 3.3 Les 3 niveaux de profondeur sur chaque vue

| Niveau | Public / Temps | Ce qui s'affiche par défaut ou au clic |
|---|---|---|
| **Niveau 1 · Essentiel** *(par défaut)* | Citoyen curieux (1–3 min) | Idée centrale, qui gagne / qui paie, 3 chiffres repères par thème, ordre de grandeur budgétaire traduit en langage courant, alertes majeures expliquées simplement, talon d'Achille. |
| **Niveau 2 · Approfondir** *(tiroirs / onglets)* | Lecteur engagé (10–20 min) | Mécanismes concrets, comparaisons européennes (benchmarks + transposabilité), idées reçues débunkées, dossier complet, **Avocat du diable**, détail des conflits/synergies, écarts détaillés avec les partis. |
| **Niveau 3 · Expert & Audit** *(à la demande)* | Analyste, journaliste, chercheur | Courbes Dette/PIB & Déficit/PIB 2027–2032, chocs OAT (+50/+100 pdb), barèmes CSG/TVA/pensions, assiettes statique vs net dynamique, brut vs ajusté, 105 conditions suspensives & verrous An 1, plafonds P2, passage SEC 2010, notes du jury `/5`, statuts HTTP des 1 474 URLs, graphe réseau complet. |

> **Choix ergonomique clé** : privilégier des **passerelles contextuelles explicites** (*« Voir l'impact sur la dette 2027–2032 et les impôts requis → »*, *« Ouvrir la critique de l'Avocat du diable → »*) plutôt qu'un simple interrupteur caché, tout en offrant éventuellement une préférence mémorisée *« Mode Expert »* pour les utilisateurs réguliers qui souhaitent tout déplier d'emblée.

---

## 4. Chantier 2 · Réduire les indicateurs redondants et supprimer le jargon non médiatisé

### 4.1 Audit des indicateurs actuels : garder, fusionner ou reléguer

| Indicateur actuel | Où il apparaît | Problème constaté | Décision proposée |
|---|---|---|---|
| **Dette/PIB & Déficit/PIB 2032** | 3 endroits dans `Compare.tsx` | Triplon visuel ; mélange l'horizon 2032 avec les soldes sectoriels à 5 ans | **1 seul endroit** (onglet *Stress-test macro* N3) + 1 phrase repère en N1 |
| **Budget sectoriel brut + ajusté** | `Compare` (2 blocs complets) + `Configurator` | 18 chiffres par programme ; l'utilisateur ne sait pas lequel lire | Afficher **uniquement le solde ajusté** en N1/N2 ; reléguer le passage brut → ajusté (7 corrections) en N3 |
| **Badge `SOLID` + filtre « À retravailler »** | `Cockpit` (18×) + `Reader` + `Compare` | Entropie nulle (18/18 `SOLID`, 0 à retravailler) ; bruit de QA interne | Retirer des vues citoyennes ; déplacer dans **Méthode & Audit** |
| **Taux de liens HTTP vérifiés** | `Cockpit` (19×), `Compare` (2×), `Reader` | Indicateur technique (259 refus robot 403 mal interprétés comme erreurs) | Garder uniquement dans **Sources** (N2) et **Méthode & Audit** (N3) |
| **Ligne `Confiance` par variante** | Matrice des 4 variantes (`Reader`) | 71/72 identiques (`faible_ordre_grandeur`) | Mention globale unique + badge uniquement sur les exceptions |
| **Statique / Net dynamique / Marge directe / Retour PO** | `MacroComparison.tsx` | Jargon finances publiques illisible sans expert | Reléguer en N3 ; traduire en N1 par **3 questions** : *Coût net des mesures ?*, *Qui finance ?*, *Incertitude ?* |
| **Profil macro qualitatif (5 critères × 7 couleurs)** | `Compare.tsx` | Comptage non pondéré de 7 nuances donnant une illusion de précision | Simplifier en **3 polarités** (*Favorable / Mitigé-Incertain / Défavorable*) en N1, détail 7 niveaux en N2 |
| **Graphe complet (1 139 arêtes)** | Onglet `Interdépendances` isolé | Impressionnant mais paralysant sans point d'entrée | Privilégier les **relations contextuelles** (autour du thème lu ou des choix actifs) ; déplacer la carte globale en N3 |

### 4.2 Méthode de « Traduction citoyenne » (comprendre sans expert)
1. **Règle des 3 repères maximum** au-dessus de la ligne de flottaison sur chaque écran.
2. **Ancres cognitives déterministes** : un montant en `Md€/an` est peu parlant. Afficher en complément (ou au survol) un équivalent concret calculé à partir de constantes INSEE/PLF sourcées (ex. *≈ € par foyer fiscal / an*, *≈ % du budget de l'État*, *≈ points de TVA équivalents*).
3. **Glossaire inline accessible** : chaque terme technique conservé (*SEC 2010*, *OAT*, *CSG*, *condition suspensive*, *ordre de grandeur*) est souligné en pointillés et ouvre une définition en 1–2 phrases claires (accessible au clavier).
4. **Séparation typographique stricte** entre *Solde des mesures choisies* (impact incrémental des réformes) et *Déficit national* (comptes complets de la France) : jamais côte à côte dans le même bloc visuel.
5. **Visualisation de l'incertitude** : remplacer la mention cryptique *« Bornes croisées hors corrélations »* par une jauge visuelle lisible (*Fourchette prudente ↔ optimiste*) avec l'explication méthodologique au clic.
6. **Lecture « Qui gagne / Qui paie » structurée** : exploiter les données `arbitrages_et_perdants` déjà présentes dans les 72 variantes pour offrir un résumé lisible par profils (actifs, retraités, ménages modestes, propriétaires/locataires, entreprises, territoires ruraux/urbains).

---

## 5. Chantier 3 · Intégrer la politique actuelle (Programmes réels, Rattachement & Mixage)

### 5.1 Le piège méthodologique à éviter
Un parti politique réel ne rentre **jamais proprement** dans une seule de nos 4 variantes analytiques : sur un thème donné, un programme partisan peut être proche d'une variante, emprunter deux mécanismes à deux variantes différentes, proposer une mesure **hors-spectre** (absente de nos 72 options), ou présenter un **angle mort** (sujet non traité ou non chiffré).

Forcer un lien `Parti X = Variante A` serait intellectuellement faux et politiquement biaisé. Il faut donc un **modèle de pont nuancé**.

### 5.2 Architecture de données proposée (`politique/`, isolée de `themes/`)

```text
politique/
├── acteurs.json                  # Liste datée des blocs/partis inclus + critères objectifs d'inclusion
├── sources/                      # Inventaire des sources primaires (programmes, PL/PPL, votes, chiffrages)
└── alignements/
    └── <acteur_id>.json          # 18 fiches thématiques validées contre schemas/alignement_politique.schema.json
```

Pour chaque couple `(acteur, thème)`, le schéma stocke :
- `millesime_source` et `niveau_maturite` (`programme_2027`, `legislatives_2024`, `programme_2022_et_votes`, `declarations`).
- `mesures_phares` (2 à 4 propositions sourcées du parti, avec URL primaire exacte et statut du chiffrage : *non chiffré / chiffré par le parti / évalué par organisme indépendant*).
- `rattachement_vision_france` :
  - `variante_principale` (ID officiel ou `null`) + `degre_proximite` (`fort` | `partiel` | `eloigne` | `hors_spectre` | `non_documente`).
  - `variante_secondaire` (optionnelle, si position hybride).
  - `convergences` (mécanismes communs avec la variante).
  - `divergences_et_hors_spectre` (ce que le parti fait différemment ou en dehors de nos 72 variantes).
  - `angles_morts` (ce que le parti ne précise pas : financement, gouvernance, droit UE, calendrier).

### 5.3 Trois fonctionnalités clés dans l'interface
1. **Rattachement à la demande (dans *Thèmes*)** : sur chaque variante, un tiroir discret *« Dans le débat politique actuel »* montre les partis proches (avec niveau de proximité et divergences) — **masqué par défaut en mode aveugle** pour permettre de juger sur le fond avant l'étiquette.
2. **Mixage de programmes (dans *Mon programme*)** :
   - Deux groupes de points de départ : *Scénarios d'analyse (P1–P4)* et *Profils approchés des partis*.
   - Charger un parti pré-remplit les thèmes où son alignement est `fort` ou `partiel` (en signalant explicitement les thèmes `hors_spectre` ou `non_documente` non pré-remplis, et en rappelant que le budget calculé est celui des variantes Vision France approchantes, pas un chiffrage officiel du parti).
   - L'utilisateur peut **mixer librement** (*ex. Énergie du Parti A + Fiscalité du Parti B + Logement du Parti C*) et voir immédiatement les **conflits bloquants** et le **coût net** créés par son assemblage.
3. **Boussole de proximité (dans *Mon programme*)** : un panneau dépliable *« À qui ressemble votre sélection ? »* calcule de façon déterministe (en TypeScript, zéro IA) la proximité globale et par pôle entre la sélection de l'utilisateur, les 4 scénarios P1–P4 et les acteurs politiques — avec explication transparence thème par thème.

### 5.4 Périmètre initial recommandé (à confirmer)
Inclure les **6 à 7 grands blocs politiques** sur un critère objectif et public (ex. principaux groupes représentés à l'Assemblée nationale ou familles structurant la présidentielle 2027 : LFI, PS / Place Publique, Les Écologistes, Bloc central [Renaissance–MoDem–Horizons], Les Républicains, Rassemblement National — éventuellement PCF / Reconquête selon le seuil retenu), avec une mise à jour horodatée à mesure de la publication des programmes officiels 2027.

---

## 6. Roadmap phasée (sans brûler les étapes)

Tirant la leçon majeure de [HISTORIQUE.md](HISTORIQUE.md) (§6–§7 : 139,68 M de tokens perdus en V1 faute d'avoir verrouillé le pipeline sur un pilote avant le passage à l'échelle), la V2 procède en **4 phases étanches avec jalons de validation**.

| Phase | Objectif | Livrables | Critère de sortie (« Done ») |
|---|---|---|---|
| **Phase 0 · Cadrage & Contrats** | Lever le flou produit, figer l'architecture d'information et les schémas | `web/DESIGN_SPEC.md` V2, inventaire N1/N2/N3 des indicateurs, `schemas/alignement_politique.schema.json`, liste officielle des acteurs politiques | Validation explicite par toi avant toute implémentation |
| **Phase 1 · Refonte UX & Indicateurs** *(sans données partisanes)* | Rendre le site immédiatement clair, ajouter la page de garde, dédoublonner les indicateurs | Page `#accueil`, navigation 4+1, 3 profondeurs, glossaire inline, ancres cognitives, réorganisation Stress-test macro & Méthode/Audit | `npm test` + `npm run build` + QA visuelle desktop/mobile (clair & sombre) + test compréhension « lecteur naïf » |
| **Phase 2 · Pipeline Politique (Pilote → Échelle)** | Produire la couche `politique/` fiable, sourcée et neutre | **Jalon 2A (Pilote)** : 2 partis contrastés × 3 thèmes validés de bout en bout. **Jalon 2B (Échelle)** : 6–7 blocs × 18 thèmes | Validateur Python 100 % PASS, 0 lien mort/proxy, double audit Fidélité + Neutralité comparative PASS |
| **Phase 3 · Intégration UI Politique & Mixage** | Brancher les partis dans le Lecteur et le Configurateur | Tiroir *Débat actuel* (mode aveugle par défaut), chargement & mixage de partis, Boussole de proximité déterministe | Tests unitaires `political.ts`, build propre, QA visuelle + audit anti-biais final |
| **Phase 4 · Vie du corpus 2027** *(continu)* | Suivre les vrais programmes 2027 dès leur parution | Mise à jour incrémentale par diff sur les seuls thèmes modifiés, historique de millésimes | Re-validation automatique + re-contrôle HTTP |

> **Pourquoi faire la Phase 1 avant la Phase 2 ?**  
> 1) Aucun risque sur les 18 dossiers existants ; 2) gain immédiat d'utilisabilité visible sur le site ; 3) on évite d'injecter une couche politique complexe dans une interface déjà saturée.

---

## 7. Architecture multi-agents, routage des modèles & chaîne d'audit

### 7.1 Rôle de chaque modèle (et discipline coût / `thinking_effort`)

Le projet dispose de deux familles complémentaires — **Gemini (Antigravity / `agy`)** et **Codex (`codex exec`)** — ce qui permet une vraie **indépendance inter-familles** pour l'audit (réduisant les biais corrélés d'un même modèle).

| Modèle | `thinking_effort` recommandé | Rôles dédiés en V2 | Ce qu'il NE doit PAS faire |
|---|---|---|---|
| **Gemini Neon** | `High` (`XHigh` rare) | **Orchestrateur principal (`agy`)**, cadrage produit/architecture avec toi, **Auditeur de neutralité comparative** (comparaison horizontale multi-partis, inter-familles face à Codex) | Ne jamais charger des dossiers complets de 15 000 mots ou écrire du code répétitif en masse |
| **Gemini Helium** | `High` | **Contre-expertise indépendante** sur sujets sensibles (2e avis de neutralité politique ou d'arbitrage méthodologique quand Neon et Astra divergent) | Production de masse ou tâches mécaniques |
| **Gemini Carbon** | `Medium` (audit) / `High` (rédaction) | **Rédacteur pédagogique** (glossaire, résumés courts « 3 lignes », textes de la page de garde) + **Testeur « lecteur naïf »** (détection de jargon et surcharge cognitive) | Calculs macro ou architecture complexe |
| **gpt-6.3-astra** | `high` par défaut ; `xhigh` **uniquement** sur jury court en lecture seule | **Architecte UX** (`web/DESIGN_SPEC.md` V2), **Auditeur de fidélité & rigueur** (anti-contresens sur la vulgarisation, vérification stricte des alignements politiques), **Jury final** | **Jamais** en `xhigh`/`persistent` pour du code ou de la réécriture longue (source majeure de la facture V1) |
| **gpt-6.2-astra** | `high` (analyse) / `medium` (reformulation) | **Analyste d'alignement politique** (mapping nuancé parti ↔ 4 variantes + divergences/angles morts), escalade ponctuelle sur refactor React/TS délicat | Collecte web brute ou micro-tâches JSON |
| **gpt-6.2-sol** | `medium` (`low` pour JSON/fixes) | **Cheval de trait production** : Dev Frontend React/TS (`dev-frontend`), scripts Python & validateurs, tests unitaires, **Collecteur web primaire** (`--search`), extraction JSON stricte (`--output-schema`) | Arbitrage éditorial ou audit de neutralité |
| **gpt-6.1-terra** | `medium` (`high` si défaut visuel subtil) | **QA Visuelle Playwright** (`qa-visuelle`) : inspection de **2 à 4 captures ciblées par passe max** (1440×900 & 390×844, clair & sombre), hiérarchie visuelle, lisibilité | Édition de code ou analyse politique |
| **gpt-6-luna** | `low` / `medium` | **Triage haute fréquence à bas coût** : contrôle de format, détection de jargon résiduel, vérification de symétrie lexicale/longueur entre fiches partis, dédoublonnage d'URLs | Raisonnement politique ou juridique nuancé |
| *Modèles legacy* (`gpt-6.1-sol`, `gpt-6-sol`, `gpt-6-astra`, `gpt-5.6-luna`) | — | **Écartés par défaut** (surclassés par `6.2-sol`, `6.2-astra` et `6-luna`) ; conservés uniquement en secours si quota saturé | Usage nominal |

### 7.2 Matrice « Qui fait quoi / Qui audite qui ? »

Règle d'or : **aucun agent ne s'auto-audite**, tout auditeur travaille en **lecture seule et contexte isolé**, et les sujets à fort risque (simplification sans contresens, neutralité politique) subissent un **audit croisé inter-familles**.

#### A. Pipeline Refonte UX & Simplification (Phases 0 et 1)
```text
[1. Spécification UX]        architecte-ux (gpt-6.3-astra / high)
        │
        ├──▶ Audit charge cognitive : lecteur-citoyen (Gemini Carbon / medium, sans accès au code)
        └──▶ Audit anti-contresens  : verificateur-rigueur (Gemini Neon / high)
        │
[2. Contenu pédagogique]     redacteur-clair (Gemini Carbon / high)  ──▶ glossaire + résumés courts
        │
        └──▶ Audit exactitude       : jury-rigueur (gpt-6.3-astra / high, lecture seule)
        │
[3. Implémentation React/TS] dev-frontend (gpt-6.2-sol / medium ; escalade 6.2-astra/high si blocage)
        │
        ├──▶ Contrôles déterministes : vitest + tsc + vite build + check intégrité montants
        ├──▶ QA visuelle             : qa-visuelle (gpt-6.1-terra / medium, 2-4 captures/passe)
        └──▶ Revue finale            : orchestrateur (Gemini Neon / high)
```

#### B. Pipeline Politique Actuelle (Phase 2 — Pilote puis Échelle)
```text
[P1. Collecte primaire]      collecteur-programme (gpt-6.2-sol / medium, --search)
        │                    Entrée : 1 acteur × 1 pôle/thème · Sortie : faits & URLs primaires datées
        ▼
[P2. Mapping & Écarts]       analyste-alignement (gpt-6.2-astra / high, --no-search)
        │                    Entrée : fiche P1 + résumés compacts des 4 variantes (JAMAIS dossier.md entier)
        ▼
[P3. Structuration JSON]     extracteur-json (gpt-6.2-sol / low-medium, --output-schema)
        │
        ▼
[P4. Validateur Python]      scripts/validate_politique.py + check HTTP + métriques de symétrie (gpt-6-luna / low)
        │
        ├──▶ Audit 1 · Fidélité & Sources   : jury-fidelite (gpt-6.3-astra / high, lecture seule)
        │    Vérifie : aucune attribution inventée, citations exactes, angles morts factuels.
        │
        └──▶ Audit 2 · Neutralité comparée  : arbitre-neutralite (Gemini Neon / high, inter-familles)
             Lit les 6-7 partis CÔTE À CÔTE sur un même thème pour traquer toute asymétrie de ton.
             (Si désaccord entre Jury Fidélité et Arbitre Neutralité → contre-expertise Gemini Helium / high.)
```

### 7.3 Garde-fous tokens & qualité (leçons directes de la V1)
1. **Zéro chargement de `dossier.md` complet** : pour le mapping politique, générer une fois pour toutes un extrait compact déterministe des 72 variantes (`id`, `nom`, `axe`, `vision`, `mecanismes`, `solde_net` ≈ 15 Ko par thème au lieu de 120 Ko).
2. **Plafond de retouches** : maximum **1 passe de correction ciblée** après audit (en ne transmettant que le JSON des anomalies), jamais de réécriture totale en boucle.
3. **Concurrence maîtrisée** : vagues de 2–3 unités max côté Codex (`max_concurrency: 2` à `3`), pas de polling actif, arrêt propre sur limite de quota.
4. **Budget cible maîtrisé** : en réservant `gpt-6.3-astra` aux seuls passages courts en lecture seule et en concentrant la production sur `gpt-6.2-sol` + `Gemini Carbon` + `gpt-6-luna`, le coût tokens de la V2 doit rester très inférieur à la phase de réécriture V1 (139,68 M).

---

## 8. Décisions ouvertes à trancher ensemble avant la Phase 0

Cinq arbitrages produit restent volontairement ouverts à ce stade :

1. **Périmètre politique initial** : quels partis/blocs inclure en V2 (ex. les 6–7 grands blocs parlementaires : LFI, PS/Place Publique, Écologistes, Bloc central, LR, RN — +/- PCF, Reconquête) ? Se fonder sur les partis/blocs ou déjà sur des candidats nominatifs 2027 ?
2. **Mode aveugle par défaut ?** Souhaites-tu que les étiquettes politiques soient **masquées par défaut** (révélées en un clic ou à la fin du configurateur) pour encourager le choix par les idées, ou visibles directement ?
3. **Traitement des mesures politiques « hors-spectre »** : en V2, les affiche-t-on comme *écarts qualitatifs sourcés* (recommandé : rapide, fiable, ne casse pas le moteur budgétaire des 72 variantes), ou souhaites-tu chiffrer de nouvelles variantes propres à chaque parti (chantier beaucoup plus lourd, plutôt V3) ?
4. **Public prioritaire de la page de garde** : orientée *grand public curieux* (parcours guidé en 3 minutes, voire mini-questionnaire d'entrée), ou *citoyen engagé / journaliste* (accès direct aux thèmes et comparaisons), ou équilibre des deux via les 3 cartes d'entrée ?
5. **Ancres cognitives chiffrées** : préfères-tu traduire les `Md€/an` en **€/ménage/an**, en **% du budget de l'État**, ou laisser l'utilisateur basculer l'unité d'affichage ?
