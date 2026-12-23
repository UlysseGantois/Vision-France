# Vision France V2 · Roadmap, Objectifs & Architecture Multi-Agents

> **Statut** : feuille de route V2 cadrée (aucune ligne de code modifiée).  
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
1. **Invariance « du simple vers le compliqué »** : chaque écran ouvre sur le niveau le plus simple (max **3 repères** au-dessus de la ligne de flottaison) et déploie la complexité uniquement à la demande.
2. **Sélecteur d'unité d'affichage (défaut : `Md€/an`)** : les montants restent en **`Md€/an`** par défaut, avec une bascule instantanée vers des unités parlantes calculées de façon déterministe à partir de constantes INSEE/PLF sourcées (`€/ménage/an`, `% du budget de l'État`, `% du PIB`).
3. **Glossaire inline accessible** : chaque terme technique conservé (*SEC 2010*, *OAT*, *CSG*, *condition suspensive*, *ordre de grandeur*) est souligné en pointillés et ouvre une définition en 1–2 phrases claires (accessible au clavier).
4. **Séparation typographique stricte** entre *Solde des mesures choisies* (impact incrémental des réformes) et *Déficit national* (comptes complets de la France) : jamais côte à côte dans le même bloc visuel.
5. **Visualisation de l'incertitude** : remplacer la mention cryptique *« Bornes croisées hors corrélations »* par une jauge visuelle lisible (*Fourchette prudente ↔ optimiste*) avec l'explication méthodologique au clic.
6. **Lecture « Qui gagne / Qui paie » structurée** : exploiter les données `arbitrages_et_perdants` déjà présentes dans les 72 variantes pour offrir un résumé lisible par profils (actifs, retraités, ménages modestes, propriétaires/locataires, entreprises, territoires ruraux/urbains).

---

## 5. Chantier 3 · Intégrer la politique actuelle (Programmes réels, Rattachement & Mixage)

### 5.1 Le piège méthodologique à éviter
Un parti politique réel ne rentre **jamais proprement** dans une seule de nos 4 variantes analytiques : sur un thème donné, un programme partisan peut être proche d'une variante, emprunter deux mécanismes à deux variantes différentes, proposer une mesure **hors-spectre** (absente de nos 72 options), ou présenter un **angle mort** (sujet non traité ou non chiffré).

Forcer un lien `Parti X = Variante A` serait intellectuellement faux et politiquement biaisé. Il faut donc un **modèle de pont nuancé**.

### 5.2 Périmètre politique V2, millésimes et règle anti-étiquetage idéologique
- **Périmètre retenu (9 à 10 partis / mouvements)** :
  - **Rassemblement National (Marine Le Pen)**
  - **Reconquête**
  - **Nouvelle Énergie**
  - **Debout la France (Nicolas Dupont-Aignan)** — *inclus uniquement si l'audit pilote confirme des propositions distinctives apportant un réel écart programmatique ; sinon écarté pour éviter la redondance*.
  - **Les Républicains (LR)**
  - **Renaissance**
  - **Horizons**
  - **Parti Socialiste (PS)**
  - **Parti Communiste Français (PCF)**
  - **La France Insoumise (LFI)**
- **Aucune étiquette de bloc idéologique affichée** (*Extrême droite / Droite / Centre / Gauche / Extrême gauche*) : pour éviter tout classement arbitraire ou polémique (notamment sur des positionnements évolutifs), chaque acteur est identifié uniquement par son nom officiel et son **code couleur usuel** (avec contraste WCAG vérifié en clair/sombre et repère textuel pour l'accessibilité).
- **Règle de millésime (fallback 2027 → 2022)** : priorité absolue aux programmes et propositions 2027 (ou textes récents 2024–2026). Si un parti n'a pas de proposition documentée sur un thème en 2027, reprise du **programme 2022 avec mention explicite** (`Source 2022 · non actualisé 2027`).

### 5.3 Architecture de données proposée (`politique/`, isolée de `themes/`)

```text
politique/
├── acteurs.json                  # Liste datée des 9-10 partis + codes couleurs accessibles (sans étiquette de bloc)
├── sources/                      # Inventaire des sources primaires (programmes 2027/2022, PL/PPL, votes, chiffrages)
└── alignements/
    └── <acteur_id>.json          # 18 fiches thématiques validées contre schemas/alignement_politique.schema.json
```

Pour chaque couple `(acteur, thème)`, le schéma stocke :
- `millesime_source` (`2027` | `2024_legislatives` | `2022_fallback` | `votes_declaratif`) + libellé de mention si fallback 2022.
- `mesures_phares` (2 à 4 propositions sourcées du parti, avec URL primaire exacte et statut du chiffrage : *non chiffré / chiffré par le parti / évalué par organisme indépendant*).
- `rattachement_vision_france` (**modèle pondéré, sans nouvelles variantes en V2**) :
  - `mode` : `unique` | `hybride_pondere` | `hors_spectre` | `non_documente`.
  - `ponderation_variantes` : tableau de `{ variante_id, poids_pct }` (ex. `60 % V2 + 40 % V3`, somme ≤ 100 % ; si somme < 100 %, le reliquat est explicitement étiqueté `hors_spectre`).
  - `degre_proximite` (`fort` | `partiel` | `eloigne` | `hors_spectre` | `non_documente`).
  - `chiffrage_interpole` : lorsque `mode = hybride_pondere` avec couverture majoritaire des variantes, le moteur calcule une **estimation budgétaire pondérée** (`x % Budget(V_a) + y % Budget(V_b)`), affichée telle quelle avec mention claire *« Estimation pondérée à partir des variantes Vision France, hors mesures non couvertes »*.
  - `convergences`, `divergences_et_hors_spectre`, `angles_morts` (ce que le parti ne précise ou ne chiffre pas).

> **Reporté en V3** : la création de **nouvelles variantes** propres à des mesures aujourd'hui hors-spectre (pour ne pas casser la matrice des 1 139 interdépendances ni la cohérence des 18 dossiers en V2).

### 5.4 Visibilité des étiquettes partisanes & quatre fonctionnalités clés

| Contexte de navigation | Visibilité des étiquettes partisanes (code couleur usuel) |
|---|---|
| **Création de son programme (`Mon programme`)** | **Masquées par défaut**, affichables à la demande (boussole + rattachement). |
| **Exploration par sujet (`Thèmes`)** | **Masquées par défaut**, affichables au cas par cas + bouton global **« Tout afficher »**. |
| **Exploration des programmes des partis** | **Visibles directement**. |

1. **Rattachement à la demande (dans *Thèmes*)** : sur chaque variante, un tiroir ou badge coloré (masqué par défaut, dépliable individuellement ou globalement) indique les partis proches, leur poids (ex. `60 %`), les divergences et le millésime.
2. **Mixage de programmes (dans *Mon programme*)** :
   - Deux groupes de points de départ : *Scénarios d'analyse (P1–P4)* et *Programmes des partis*.
   - Charger un parti pré-remplit les thèmes alignés (en signalant explicitement les pondérations hybrides, les thèmes `hors_spectre` et les fallbacks `2022`).
   - L'utilisateur peut **mixer librement** thème par thème (*ex. Énergie du Parti A + Fiscalité du Parti B + Logement du Parti C*) et observer instantanément les **conflits bloquants** et le **solde net** induits.
3. **Boussole de proximité (dans *Mon programme*)** : panneau dépliable *« À qui ressemble votre sélection ? »* calculé de façon 100 % déterministe côté navigateur (proximité globale et par pôle avec P1–P4 et les 9–10 partis).
4. **Vue « Panorama 18 thèmes × 9–10 partis » (dans *Comparer*)** — comment représenter ~180 positions × 4 variantes sans noyer l'utilisateur :
   - **Vue principale — Matrice interactive filtrable (18 lignes groupées par 4 pôles × 9–10 colonnes partis)** :
     - Menu de sélection : filtrer par pôle, choisir **2 à 10 partis à comparer**, trier par *thèmes les plus clivants* ou *plus consensuels*, ou filtrer sur les seuls programmes `2027`.
     - Chaque cellule affiche une **pastille sobre** : lettre/teinte de la variante dominante (`A`/`B`/`C`/`D`), ou **mini-barre bicolore proportionnelle** pour un positionnement hybride (`60 % / 40 %`), plus un marqueur discret si `2022` ou `hors-spectre`.
     - Clic sur une cellule → tiroir latéral avec mesures sourcées, écarts, chiffrage pondéré et lien direct vers le thème.
   - **Vue complémentaire (onglet) — Carte de proximité 2D** : projection géométrique (MDS/PCA déterministe précalculée en Python à la compilation) positionnant les 9–10 partis, les 4 scénarios P1–P4 et (si active) la sélection personnalisée de l'utilisateur, filtrable par pôle.
   - **Adaptation mobile (390 px)** : comparateur face-à-face de 2 partis sélectionnés thème par thème (évitant le tableau large illisible).

---

## 6. Phase -1 · Recadrage éditorial & rééquilibrage vision / finances (avant la Phase 0)

### 6.1 Pourquoi cette étape est indispensable avant l'UX et la politique actuelle
[HISTORIQUE.md](HISTORIQUE.md) (§5) a établi un constat nuancé :
- La **dérive financière** est massive dans la **synthèse** (ratio lexical financier/exploratoire doublé : `4,64 → 9,64`) et dans l'**interface comparative**.
- Dans les **18 dossiers sectoriels**, le ratio lexical global est resté stable (`3,31 → 3,24`), **mais rien ne garantit aujourd'hui** que, thème par thème, des visions de société intéressantes et présentes dans le débat public n'aient pas été écartées, édulcorées ou reléguées en « idées reçues » par prudence comptable — ni que certains diagnostics/indicateurs ne soient sur-dominés par l'angle budgétaire.

**Règle de recadrage** : le but de Vision France est d'**explorer des visions contrastées du futur de la France** et la façon dont elles s'articulent ou s'excluent. Les finances publiques sont **un indicateur précieux parmi d'autres** (arithmétiquement vérifiable, et modulable par la fiscalité), **jamais le filtre censeur** des idées. On ne supprime **rien** du travail financier existant : on rétablit l'équilibre entre **visions de société** et **contrainte budgétaire**.

### 6.2 Protocole en 4 étapes à consommation de tokens minimale

#### Étape -1.0 · Extraction déterministe de paquets d'audit compacts (0 token LLM)
Un script Python dédié (`scripts/export_phase_m1_packets.py`) extrait pour chacun des 18 thèmes un **paquet JSON/Markdown ultra-compact (~3 à 5 Ko/thème)** contenant uniquement :
- `brief.md` + `diagnostic.constat_synthetique` + `chiffres_cles` + `idees_recues_debunkees` ;
- le résumé structuré des 4 variantes (`id`, `nom`, `axe_strategique`, `vision_directrice`, noms des mécanismes, solde net, `arbitrages_et_perdants`) ;
- les titres/objections clés de `notes/04_critique.md` et les 3 défauts de `synthese/jury/<theme>.json`.

> **Gain tokens** : on évite totalement de charger les ~272 800 mots des `dossier.md` complets dans l'agent d'évaluation.

#### Étape -1.1 · Audit d'ouverture & de biais financier (18 appels indépendants, fenêtre réinitialisée)
Un agent évaluateur inspecte **chaque thème séparément avec reset complet du contexte entre chaque thème** (18 sessions isolées de < 10–15 Ko chacune) et note **deux axes distincts** :
- **Axe A · Censure / rétrécissement des variantes** : des visions structurantes, crédibles et présentes dans le débat public (méritant mieux qu'un renvoi en « idée reçue ») ont-elles été écartées ou édulcorées pour des motifs financiers/budgétaires ou par consensus mou ?
- **Axe B · Sur-représentation financière du cadrage et des indicateurs** : même si les 4 variantes sont bonnes sur le fond, les `chiffres_cles`, le diagnostic ou la hiérarchie d'analyse écrasent-ils les enjeux non financiers (physiques, sociaux, qualité de vie, souveraineté, démocratie, capacité administrative) sous une lecture comptable ?

Chaque appel produit un verdict JSON strict dans `synthese/phase-m1/<theme_id>.json` :

| Verdict | Diagnostic | Action déclenchée (et coût associé) |
|---|---|---|
| **`OK`** | 4 variantes ouvertes + bon équilibre vision/finances | **Aucune action** (0 token dépensé ensuite). |
| **`REEQUILIBRAGE_LEGER`** | Variantes solides (Axe A sain), mais indicateurs/cadrage trop comptables (Axe B) | **Retouche chirurgicale** du cadrage et des `chiffres_cles` non financiers (sans relancer l'Étape 1 complète). |
| **`REFONTE_PARTIELLE`** | 1 variante redondante/édulcorée ou 1 vision majeure absente pour motif financier | **Boucle Étape 1 ciblée** : `benchmark-voisins` (ciblé) → `architecte-variantes` (1 variante) → `avocat-du-diable` → `redacteur-schema`. |
| **`REFONTE_COMPLETE`** | Cadrage trop comptable + plusieurs visions structurantes écartées | **Boucle Étape 1 complète** : `etat-des-lieux` → `benchmark-voisins` → `architecte-variantes` → `avocat-du-diable` → `redacteur-schema`. |

#### Étape -1.2 · Audit parallèle de la synthèse (`synthese/`)
En parallèle (1 appel isolé sur un paquet compact de `scenarios-globaux.json`, `_resume.md` et `HISTORIQUE.md` §5), un évaluateur vérifie :
1. Si les **4 méta-programmes (`P1`–`P4`)** ont été artificiellement resserrés autour d'un même moule budgétaire ou s'ils représentent déjà des projets de société bien distincts.
2. Quelles sections de `_resume.md` et `scenarios-globaux.md` doivent être rééquilibrées (visions et choix de société devant ; bouclage macro 2027–2032 conservé intact en Couche 2).

#### Étape -1.3 · Porte de gouvernance du Coordinateur (Gate obligatoire avant toute réécriture)
**Avant** de lancer la moindre boucle Étape 1 ou Étape 2, l'agent **Coordinateur** agrège les 18 verdicts JSON + l'audit synthèse dans `synthese/plan-recadrage-phase-m1.json` et exécute **3 contrôles bloquants** :
1. **Cohérence des `thinking_effort`** : vérifie que l'effort demandé à chaque agent est strictement proportionnel au verdict (jamais `xhigh`/`ultra` sur un `REEQUILIBRAGE_LEGER` ; escalade uniquement sur les thèmes `REFONTE_PARTIELLE` / `REFONTE_COMPLETE` complexes).
2. **Déclenchement différentiel de l'Étape 2** :
   - Si **0 variante modifiée sur le fond** (uniquement `OK` et `REEQUILIBRAGE_LEGER`) → **Étape 2 non relancée** (simple rééquilibrage éditorial de `_resume.md` / `scenarios-globaux.md` ; zéro impact sur les simulations 2027–2032).
   - Si **1 à N variantes remplacées/modifiées** → **Étape 2 ciblée** : `auditeur-interdependances` (sur les thèmes modifiés) → `economiste-macro` + `simulate_macro_trajectories.py` → `assembleur-programmes` (uniquement sur les méta-programmes touchés ou pour ajouter un profil sociétal manquant).
3. **Validation humaine (Go / No-Go)** : le plan consolidé (liste des thèmes touchés, type de boucle, modèles et `thinking_effort` vérifiés) t'est présenté avant le lancement effectif des workers.

### 6.3 Modèles, `thinking_effort` et choix de l'Orchestrateur (Neon vs Codex)

#### Routage des tâches de la Phase -1

| Tâche | Modèle recommandé | `thinking_effort` | Justification |
|---|---|---|---|
| **-1.0 Extraction paquets compacts** | Python déterministe | — | 0 token ; reproductible ; réduit l'entrée de 120 Ko à ~4 Ko/thème. |
| **-1.1 Audit par thème (×18, reset contexte)** | `gpt-6.3-astra` *(ou `gpt-6.2-astra` sur thèmes simples)* | `high` *(suffisant sur 4 Ko ; `xhigh` inutile ici)* | Jugement fin sur la censure idéologique/financière sans brûler de quota Gemini. |
| **-1.1b Contre-audit sondage (3–4 thèmes)** | `Gemini Neon` *(inter-familles)* | `High` | Contre-expertise sur les thèmes jugés `REFONTE_*` ou litigieux pour éviter tout faux positif GPT→GPT. |
| **-1.2 Audit de `synthese/`** | `gpt-6.3-astra` | `high` | Analyse transversale des 4 méta-programmes et du biais financier documenté. |
| **-1.3 Porte de gouvernance (vérif. efforts & plan)** | Orchestrateur *(voir arbitrage ci-dessous)* | `medium` (`high` ponctuel) | Lecture purement JSON + contrôle de cohérence des efforts avant Go/No-Go. |
| **Étape 1 · `REEQUILIBRAGE_LEGER`** | `gpt-6.2-astra` (édition ciblée) + `gpt-6.2-sol` (JSON) | `medium` / `low` | Pas de relance recherche ; retouche chirurgicale des indicateurs/cadrage. |
| **Étape 1 · `REFONTE_PARTIELLE` / `COMPLETE`** | `etat-des-lieux` & `benchmark-voisins` : `gpt-6.2-sol` (`medium`, `--search`) ; `architecte-variantes` & `redacteur-schema` : `gpt-6.2-astra` (`high`) ; `avocat-du-diable` & `quality_gate` : `gpt-6.3-astra` (`high`) ; `D2` JSON : `gpt-6.2-sol` (`medium`) | `medium` → `high` *(escalade `xhigh` uniquement si 2e échec concret)* | Reprend exactement le pipeline `D1 Codex` éprouvé (8/8 `SOLID` du premier coup en V1). |
| **Étape 2 · Transversale (si déclenchée)** | `auditeur-interdependances`, `economiste-macro`, `assembleur-programmes` : `gpt-6.3-astra` | `high` *(escalade `xhigh` sur bouclage macro complexe)* | Cohérence systémique 18 thèmes + vérification Python (`simulate_macro_trajectories.py`, `check_synthese.py`). |
| **Jury final Phase -1** | `gpt-6.3-astra` (lecture seule) + `Gemini Neon` (sondage inter-familles) | `xhigh` (Astra, court) / `High` (Neon) | Vérifie que la réouverture des visions ne dégrade ni la rigueur empirique ni la solidité budgétaire. |

#### Arbitrage Orchestrateur : `Gemini Neon` (`agy`) vs `Codex` (`gpt-6.3-astra`)

| Critère | Option A · **Orchestrateur `Gemini Neon (Medium)` (`agy`)** + workers 100 % Codex | Option B · **Orchestrateur 100 % Codex (`gpt-6.3-astra / medium`)** |
|---|---|---|
| **Conso tokens Gemini** | **Très faible** (~quelques % : ne lit que des JSON compacts, jamais `dossier.md`). | **Quasi nulle** (Gemini uniquement appelé en contre-audit ponctuel). |
| **Indépendance d'audit** | **Structurelle** : Neon coordonne, vérifie les `thinking_effort` et joue naturellement le rôle de contre-pouvoir face aux workers GPT. | **À forcer manuellement** : risque d'autovalidation GPT→GPT si l'on n'impose pas un jalon Gemini externe. |
| **Autonomie d'exécution** | Pilote `scripts/codex_worker.py` (architecture déjà en place et éprouvée : 8/8 `SOLID` en V1). | Natif dans Codex CLI (`.codex/agents/*.toml`, exécution directe sans pont Python). |

> **Recommandation** :
> - **Par défaut : `Gemini Neon (Medium)` en orchestrateur léger (`agy`) + 100 % des workers sur Codex** — c'est le meilleur compromis coût/indépendance (consommation Gemini minuscule car 100 % sur JSON compacts, séparation native orchestrateur ≠ workers GPT, architecture déjà rodée dans `.agents/rules/codex-orchestration.md`).
> - **Alternative si tu veux lancer un long run autonome uniquement dans Codex CLI** : **`gpt-6.3-astra (medium)`** comme coordinateur Codex natif, en gardant obligatoirement le **jalon de contre-audit `Gemini Neon (High)`** à la Porte de gouvernance (-1.3) et au Jury final pour éviter l'autovalidation.

---

## 7. Roadmap phasée (sans brûler les étapes)

Tirant la leçon majeure de [HISTORIQUE.md](HISTORIQUE.md) (§6–§7 : 139,68 M de tokens perdus en V1 faute d'avoir verrouillé le pipeline sur un pilote avant le passage à l'échelle), la V2 procède en **5 phases étanches avec jalons de validation**.

| Phase | Objectif | Livrables | Critère de sortie (« Done ») |
|---|---|---|---|
| **Phase -1 · Recadrage éditorial** | Vérifier et corriger toute censure ou sur-pondération financière dans les 18 thèmes et la synthèse sans perdre la rigueur budgétaire | 18 verdicts JSON isolés + audit synthèse, plan de recadrage validé, retouches/refontes ciblées Étape 1 & Étape 2 différentielle | 18/18 `SOLID`, équilibre vision/finances rétabli, `validate_manifests.py` & `check_synthese.py` PASS |
| **Phase 0 · Cadrage & Contrats** | Figer l'architecture d'information et les schémas de données | `web/DESIGN_SPEC.md` V2, inventaire N1/N2/N3 des indicateurs, `schemas/alignement_politique.schema.json`, `politique/acteurs.json` (9–10 partis + palettes accessibles) | Validation explicite avant toute implémentation |
| **Phase 1 · Refonte UX & Indicateurs** *(sans données partisanes)* | Rendre le site immédiatement clair, ajouter la page de garde, dédoublonner les indicateurs | Page `#accueil`, navigation 4+1, 3 profondeurs, glossaire inline, sélecteur d'unité (défaut `Md€/an`), réorganisation Stress-test macro & Méthode/Audit | `npm test` + `npm run build` + QA visuelle desktop/mobile (clair & sombre) + test compréhension « lecteur naïf » |
| **Phase 2 · Pipeline Politique (Pilote → Échelle)** | Produire la couche `politique/` fiable, sourcée et neutre (avec pondérations hybrides et fallback 2022) | **Jalon 2A (Pilote)** : 2 partis contrastés (+ évaluation DLF/Dupont-Aignan) × 3 thèmes validés de bout en bout. **Jalon 2B (Échelle)** : 9–10 partis × 18 thèmes | Validateur Python 100 % PASS, 0 lien mort/proxy, double audit Fidélité + Neutralité comparative inter-familles PASS |
| **Phase 3 · Intégration UI Politique, Panorama & Mixage** | Brancher les partis dans le Lecteur, le Configurateur et le Panorama 18 × 9–10 | Étiquettes masquées/affichables + « Tout afficher », chargement & mixage de partis, Boussole de proximité, **Matrice interactive 18 × 9–10 + Carte de proximité 2D** | Tests unitaires `political.ts`, build propre, QA visuelle desktop/mobile + audit anti-biais final |
| **Phase 4 · V3 & Vie du corpus 2027** *(horizon ultérieur)* | Suivre les vrais programmes 2027 et enrichir les variantes | Mise à jour incrémentale des millésimes 2022 → 2027 ; **V3** : création de nouvelles variantes pour les grandes propositions hors-spectre | Re-validation automatique + re-contrôle HTTP |

> **Pourquoi cet ordre strict (-1 → 0 → 1 → 2 → 3) ?**  
> 1) La **Phase -1** garantit que les 72 variantes et la synthèse reflètent de vraies visions de société avant de construire l'UX et le mapping politique dessus ; 2) la **Phase 1** assainit l'interface avant d'y injecter la couche partisane ; 3) chaque phase est testable indépendamment.

---

## 8. Architecture multi-agents, routage des modèles & chaîne d'audit (Stratégie GPT-first + Gemini ciblé)

### 8.1 Règle d'allocation des tokens : ~85–90 % GPT/Codex, ~10–15 % Gemini
Le réservoir de tokens étant nettement plus large côté **GPT / Codex** (avec accès complet à `gpt-6.3-astra` jusqu'à `xhigh` / `max` / `ultra` / `persistent`), la V2 confie **l'essentiel de la production et de la conception à GPT**, et réserve **Gemini (`Neon`, `Carbon`, `Helium`) strictement à trois cas** :
1. **Évaluation croisée inter-familles (Modèle B audite Modèle A)** pour éviter toute autovalidation (neutralité politique comparée, audit anti-jargon).
2. **Tâches peu gourmandes en tokens** (orchestration légère sur JSON compacts, arbitrage produit avec toi).
3. **Plus-value spécifique démontrée** face à GPT (ex. simulation rapide « lecteur naïf » sur un court extrait).

| Modèle | `thinking_effort` recommandé | Rôles dédiés en V2 | Ce qu'il NE doit PAS faire |
|---|---|---|---|
| **gpt-6.3-astra** | `high` / `xhigh` (escalade `max` / `ultra` uniquement sur blocage concret ; `persistent` exceptionnel sur chantier long autonome) | **Architecte UX** (`web/DESIGN_SPEC.md` V2, Panorama 18×10), **Analyste d'alignement politique complexe** (cas hybrides `x % / y %`), **Auditeur de fidélité & rigueur** (vérification stricte des sources et anti-contresens), **Jury final** | Tâches mécaniques (JSON, formatage, recherche web brute) où `6.2-sol` ou `6-luna` suffisent |
| **gpt-6.2-astra** | `high` (analyse/rédaction) / `medium` (pédagogie) | **Rédacteur pédagogique** (glossaire, textes de la page de garde, résumés courts « 3 lignes »), **Analyste d'alignement politique standard**, escalade sur refactor React/TS délicat | Collecte web brute ou triage haute fréquence |
| **gpt-6.2-sol** | `medium` (`low` pour JSON/fixes) | **Moteur principal de production** : Dev Frontend React/TS (`dev-frontend`, Panorama 18×10, sélecteur d'unités, boussole), scripts Python & validateurs, tests unitaires, **Collecteur web primaire** (`--search`), extraction JSON stricte (`--output-schema`) | Arbitrage éditorial ou audit de neutralité |
| **gpt-6.1-terra** | `medium` (`high` si défaut visuel subtil) | **QA Visuelle Playwright** (`qa-visuelle`) : inspection de **2 à 4 captures ciblées par passe max** (1440×900 & 390×844, clair & sombre, contraste des codes couleurs partis) | Édition de code ou analyse politique |
| **gpt-6-luna** | `low` / `medium` | **Triage haute fréquence** : contrôle de format, détection de jargon résiduel, vérification de symétrie lexicale/longueur entre les 9–10 partis, dédoublonnage d'URLs, détection rapide de redondance (ex. test d'apport distinctif DLF) | Raisonnement politique ou juridique nuancé |
| **Gemini Neon** *(usage ciblé)* | `Medium` (orchestration) / `High` (audit croisé) | **Orchestrateur léger (`agy`)** sur JSON compacts uniquement + **Auditeur inter-familles de neutralité comparative** (lit les 9–10 fiches produites par GPT côte à côte sur un même thème pour traquer toute asymétrie de ton) | Production de code, rédaction longue, chargement de `dossier.md` complets |
| **Gemini Carbon** *(usage ciblé)* | `Medium` | **Testeur inter-familles « lecteur naïf »** (budget tokens minimal : relit uniquement la page d'accueil, les libellés UI et le glossaire produits par GPT, sans accès au code, pour signaler jargon et surcharge) | Production de masse ou calculs macro |
| **Gemini Helium** *(usage exceptionnel)* | `High` | **Arbitre de contre-expertise** uniquement en cas de désaccord entre `gpt-6.3-astra` (Fidélité) et `Gemini Neon` (Neutralité) sur un dossier partisan sensible | Usage systématique |
| *Modèles legacy* (`gpt-6.1-sol`, `gpt-6-sol`, `gpt-6-astra`, `gpt-5.6-luna`) | — | **Écartés par défaut** (surclassés par `6.2-sol`, `6.2-astra` et `6-luna`) ; secours quota uniquement | Usage nominal |

### 8.2 Matrice « Qui fait quoi / Qui audite qui ? »

Règle d'or : **aucun agent ne s'auto-audite**, tout auditeur travaille en **lecture seule et contexte isolé**, et les étapes sensibles croisent **GPT (production) ↔ Gemini (contre-évaluation compacte)** pour éliminer l'autovalidation.

#### A. Pipeline Refonte UX, Indicateurs & Panorama (Phases 0, 1 et 3)
```text
[1. Spécification UX]        architecte-ux (gpt-6.3-astra / high → xhigh si complexe)
        │
        ├──▶ Audit charge cognitive (inter-familles, léger) : lecteur-citoyen (Gemini Carbon / medium)
        └──▶ Audit rigueur métier                           : jury-rigueur (gpt-6.3-astra / high, contexte isolé)
        │
[2. Contenu pédagogique]     redacteur-clair (gpt-6.2-astra / medium-high) ──▶ glossaire, accueil, résumés courts
        │
        ├──▶ Audit exactitude       : jury-rigueur (gpt-6.3-astra / high, lecture seule)
        └──▶ Test clarté citoyenne  : lecteur-citoyen (Gemini Carbon / medium, sur extrait compact)
        │
[3. Implémentation React/TS] dev-frontend (gpt-6.2-sol / medium ; escalade 6.2-astra / high si blocage)
        │
        ├──▶ Contrôles déterministes : vitest + tsc + vite build + check intégrité montants/pondérations
        ├──▶ QA visuelle             : qa-visuelle (gpt-6.1-terra / medium, 2-4 captures/passe)
        └──▶ Validation finale       : orchestrateur (Gemini Neon / medium, sur rapports JSON compacts)
```

#### B. Pipeline Politique Actuelle (Phase 2 — Pilote puis 9–10 partis × 18 thèmes)
```text
[P1. Collecte primaire]      collecteur-programme (gpt-6.2-sol / medium, --search)
        │                    Entrée : 1 parti × 1 thème (priorité 2027, fallback 2022 daté)
        ▼
[P2. Mapping & Pondération]  analyste-alignement (gpt-6.2-astra / high, escalade gpt-6.3-astra / high si hybride fin)
        │                    Entrée : fiche P1 + résumés compacts des 4 variantes (JAMAIS dossier.md entier)
        ▼
[P3. Structuration JSON]     extracteur-json (gpt-6.2-sol / low-medium, --output-schema)
        │
        ▼
[P4. Contrôles automatiques] scripts/validate_politique.py + check HTTP + check symétrie (gpt-6-luna / low)
        │
        ├──▶ Audit 1 · Fidélité & Sources (GPT)      : jury-fidelite (gpt-6.3-astra / high-xhigh, lecture seule)
        │    Vérifie : aucune mesure inventée, pondérations x%/y% justifiées, fallback 2022 bien signalé.
        │
        └──▶ Audit 2 · Neutralité comparée (Gemini)  : arbitre-neutralite (Gemini Neon / high, inter-familles)
             Reçoit un tableau JSON compact des 9–10 partis CÔTE À CÔTE sur 1 thème (très peu de tokens)
             pour détecter tout biais de ton ou traitement asymétrique.
             (Si désaccord entre Audit 1 et Audit 2 → contre-expertise ponctuelle Gemini Helium / high.)
```

### 8.3 Garde-fous tokens & qualité (leçons directes de la V1)
1. **Zéro chargement de `dossier.md` complet** : générer un index compact déterministe des 72 variantes (`id`, `nom`, `axe`, `vision`, `mecanismes`, `solde_net` ≈ 15 Ko par thème) comme unique référence d'alignement.
2. **Gemini toujours sur entrées compactes** : ne transmettre aux auditeurs Gemini que des synthèses JSON ou extraits UI courts (quelques Ko), jamais les logs bruts ni les dossiers complets.
3. **Plafond de retouches** : maximum **1 passe de correction ciblée** après audit (en ne transmettant que le JSON des anomalies), jamais de réécriture totale en boucle.
4. **Concurrence maîtrisée** : vagues de 2–3 unités max côté Codex, pas de polling actif, arrêt propre sur limite de quota.

---

## 9. Synthèse des décisions actées & périmètre V3

### Décisions actées pour la V2
- **Phase -1 préalable** : audit indépendant thème par thème (reset de contexte, sur paquets compacts) + audit synthèse, puis porte de gouvernance du coordinateur vérifiant la cohérence des `thinking_effort` avant toute boucle Étape 1 / Étape 2 différentielle.
- **Périmètre politique** : 9–10 partis (RN / Marine Le Pen, Reconquête, Nouvelle Énergie, DLF / Nicolas Dupont-Aignan sous réserve d'apport distinctif, LR, Renaissance, Horizons, PS, PCF, LFI) — **sans étiquette de camp idéologique**, avec **codes couleurs usuels** et **fallback 2022 explicitement mentionné** si 2027 absent.
- **Visibilité des étiquettes** : masquées et affichables dans *Mon programme* et *Thèmes* (avec bouton « Tout afficher ») ; visibles directement dans l'exploration des programmes des partis.
- **Modélisation** : pas de nouvelles variantes en V2 ; support des **positionnements hybrides pondérés (`x % V_a + y % V_b`)** avec estimation budgétaire interpolée affichée telle quelle ; ajout d'une **vue Panorama 18 thèmes × 9–10 partis** (matrice interactive + carte de proximité 2D).
- **UX & Unités** : progression systématique **du simple vers le compliqué** ; **sélecteur d'unité** (défaut `Md€/an`).
- **Modèles** : stratégie **GPT-first** (`6.3-astra`, `6.2-astra`, `6.2-sol`, `6.1-terra`, `6-luna`), **Gemini (`Neon`, `Carbon`, `Helium`)** réservé à l'orchestration légère et au contre-audit inter-familles sur entrées compactes.

### Reporté en V3
- Création de **nouvelles variantes sectorielles** pour intégrer et chiffrer proprement les grandes propositions politiques aujourd'hui *hors-spectre* (et mise à jour associée de la matrice d'interdépendances).
- **Mise à jour continue 2027** au fil de la publication des programmes officiels des candidats déclarés.
