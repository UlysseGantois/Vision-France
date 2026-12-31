# Calibration humaine B1 · Résultats de la séance du 31 décembre 2026

**Porteur du projet · 4 cas, 7 passages, 5 interprétations · Temps actif total : 16 minutes.**  
Protocole suivi : [CALIBRATION_V3-3.md](CALIBRATION_V3-3.md) (lecture des sources originales et avis spontané **avant** exposition à l’analyse des agents). Aucune modification du rendu généré ni des fichiers de référence ; les décisions ci-dessous préparent l’évolution du schéma `B1` v2.

## 1. Décisions consignées par cas

### Cas 1 · Camille et le minimum (Fabien Roussel) — `3 min`
- **Temps observé** : 1 min (discours PCF) + 2 min (page campagne 2027, rédaction incluse).
- **Attributions** :
  - `A-vie` (`af0da419f262a652b61d23abb7a77b36d04ecfb3282a406621b519541293016f`) : **confirmée**.
  - `A-age` (`5159a5c8831c34cd84e6297029622cb9ff4d5c3db6e7b929e97ec34406eff7b9`) : **confirmée**.
- **Lecture spontanée avant exposition** : citations fidèles ; Camille ne semble pas forcément concernée car elle n’a pas nécessairement « travaillé toute sa vie ». *(Note éditoriale hors cas Camille : l’argumentaire de la page de campagne sur les ouvriers et métiers pénibles suggère aussi une piste distincte de départ à 60 ans pour les métiers pénibles / plus tard pour les cols blancs.)*
- **Arbitrage après confrontation** : le porteur a d’abord jugé politiquement plausible la lecture contributive (« phrase choc + condition implicite »), puis retenu le parti de la **prudence textuelle** face à l’absence du terme « taux plein » dans le discours.
  - `06-05-1` (`U-vie-06-05-1`, `U-age-06-05-1`) : **conserver** (lecture large, sans lien forcé vers une vision).
  - `06-05-2` (`U-vie-06-05-2`, `U-age-06-05-2`) : **conserver** (lecture contributive, sans lien forcé vers une vision).

### Cas 2 · Camille et le socle (David Lisnard / Nouvelle Énergie) — `7 min`
- **Temps observé** : 7 min (page programme longue à fouiller sans extrait-contexte).
- **Attribution** :
  - `A-universel` (`40abc8ddbe1456dfa60470a898f42ebf30ecaa77431d909a3e59d6499ad5fe9d`) : **confirmée**.
- **Lecture spontanée avant exposition** : le texte reste ambigu en parlant à la fois de *« conserver »* un minimum (actuellement conditionné à une carrière complète ou aux ressources) et d’un socle *« sans condition »* ; de plus, *« pour tous les retraités »* suppose déjà la qualité de retraité ayant cotisé (vrai pour Camille à 900 €, pas pour toute personne de 67 ans sans pension), et la bascule à 40 % de capitalisation dépend pour Alex de son statut (actif ou déjà retraité).
- **Arbitrage après confrontation** :
  - `06-03-1` (`U-universel-06-03-1`) : **corriger** pour intégrer dans les limites/objections la tension interne *« conserver » / « sans condition »* et la portée de *« pour tous les retraités »* (qualité de retraité déjà liquidé, et distinction actif/retraité pour le conjoint). Rapprochement vision maintenu suspendu.

### Cas 3 · Une aide industrielle en Europe (Liste Deffontaines / PCF, 2024) — `3 min`
- **Temps observé** : 3 min (PDF p. 9 et p. 20).
- **Attributions** :
  - `A-front` (`dc1819284e29a32dfa61ec1dda788694426dbc80c79d51cc6743d3080e58fd35`) : **confirmée**.
  - `A-retrait` (`86219f9c15c81725ee2a2a502a4067b71c4daf9d120b2c1a7584081ecf082e66`) : **confirmée**.
- **Lecture spontanée avant exposition** : citations fidèles ; le texte paraît permettre d’aller à l’encontre des règles européennes puisque la fermeture de l’usine peut être vue comme une régression sociale locale.
- **Arbitrage après confrontation** : après examen de l’objection p. 20 (retrait ciblé sur les directives de libéralisation, modification du traité demandée pour les articles 101–107 sur les aides d’État), validation intégrale de la lecture et des deux rapprochements.
  - `18-04-1` (`U-front-18-04-1`, `U-retrait-18-04-1`) : **conserver**, y compris les deux liens visions `autonomie-strategique-multipolaire` et `europe-des-nations`.

### Cas 4 · Le plein de carburant (Amendement I-748, Jean-Philippe Tanguy, RN) — `3 min`
- **Temps observé** : 3 min (site de l’Assemblée nationale en maintenance ; recherche infructueuse d’un miroir complet du dispositif).
- **Attributions** :
  - `A-taux` (`57fd4caa01b980b251cbfc112df3ae3c6713fefaaf851502ed5e674a851f9ca1`) : **en attente** *(accès direct impossible — maintenance Assemblée le 31 décembre 2026)*.
  - `A-prix` (`08ccac27fc84ed9f474b3053b1e2fdd0f9fc505ae837247ae31c3b02628d83aa`) : **en attente** *(même motif)*.
- **Lecture spontanée avant exposition** : le porteur se souvient de l’esprit médiatisé de la proposition (baisse conditionnée à la stricte répercussion à la pompe, mesure annulée si les prix ne baissent pas).
- **Arbitrage après confrontation** :
  - `12-01-1` (`U-taux-12-01-1`, `U-prix-12-01-1`) : **maintenir en attente de lecture directe du dispositif**, avec **validation de principe** du maintien du lien vers `bascule-production-consommation` **uniquement s’il est explicitement typé comme contre-exemple / divergence** dans le schéma `B1` v2 et à l’écran, et conservation de la distinction entre intention de l’exposé et règles opposables du dispositif.

## 2. Synthèse opérationnelle et cahier des charges pour `B1` v2

1. **Charge humaine mesurée** : **16 min** pour 4 cas (moyenne **4 min/cas**, pic à **7 min** sur un texte long non découpé), contre **15 à 30 min** estimés par le porteur pour seulement survoler les `.md` bruts (et 1 h–1 h 30 pour une lecture commentée).
2. **Carte de relecture auto-suffisante obligatoire** : ne jamais obliger le vérificateur à ouvrir plusieurs `.md` ou à fouiller de longues pages. Générer une carte unique par cas incluant directement **le paragraphe complet autour de la citation** (3–5 phrases), le lien direct, le mot-clé `Ctrl+F`, la lecture, l’objection et les liens.
3. **Granularité allégée des visas** : enregistrer **1 décision d’attribution par passage** et **1 décision éditoriale par interprétation** (au lieu de dupliquer les usages sous chaque passage lié, comme `vie`/`age`), avec possibilité de dissocier l’approbation de chaque **lien vision** pris séparément et empreinte SHA-256 pour n’invalider que ce qui change.
4. **Typage qualitatif obligatoire des liens + pont léger non contaminant** : distinguer explicitement `convergence_mecanisme`, `priorite_commune`, `convergence_conditionnelle` et `divergence_contre_exemple` (sans score numérique), et ajouter des renvois légers vers `R1`/`R5`/conditions physiques comme **questions au lecteur** sans transférer les coûts ni les conditions suspensives de `P1`–`P4` à un acteur partisan.
5. **Découplage des exemples pilotes** : séparer le schéma/validateur générique `B1` (ouvert aux 18 thèmes) des tests de non-régression propres aux 4 thèmes pilotes.
