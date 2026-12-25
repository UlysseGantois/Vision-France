# Visions France · Programme 2027–2037

Que change un choix de politique publique pour les autres secteurs, qui en supporte le coût et quelles décisions restent à prendre ? Visions France V2 propose **18 dossiers, 4 variantes par thème, 4 scénarios analytiques et 180 fiches sourcées couvrant 10 acteurs politiques (551 mesures)** pour explorer ces questions, comparer les positions et composer ou mixer votre propre programme.

L’horizon politique va jusqu’en 2037. **Les comptes annuels s’arrêtent en 2032.** Pour une première lecture sans installation, ouvrez la [synthèse courte](synthese/_resume.md) ou les [quatre scénarios détaillés](synthese/scenarios-globaux.md).

## Ouvrir l’application

Depuis la racine du projet, avec Python 3.12 ou ultérieur, uv, Node.js 22.12 ou ultérieur et npm, lancez ces commandes dans PowerShell.

```powershell
# À la première installation
uv sync --locked

# Installer les dépendances web, compiler et ouvrir le site local
npm.cmd --prefix web run launch:production
```

Sous macOS ou Linux, remplacez `npm.cmd` par `npm`. La première installation nécessite Internet. Gardez le terminal ouvert pendant la visite et arrêtez le serveur avec `Ctrl+C`.

## Essayer un arbitrage en cinq minutes

1. Depuis **Accueil**, ouvrez **Thèmes** et choisissez *Logement et urbanisme*. Le lecteur présente d’abord l’essentiel (qui gagne, qui paie, ordre de grandeur), puis les mécanismes, critiques et sources à la demande. Les positions des partis sont masquées par défaut et affichables au choix.
2. Dans **Mon programme**, démarrez de zéro, d’un scénario analytique (P1–P4) ou d’un acteur politique. Mixez les choix thème par thème, annulez librement et ouvrez la **Boussole** pour mesurer le recouvrement avec les scénarios et les partis, ainsi que les alertes et le budget recalculé.
3. Dans **Comparer**, confrontez les quatre scénarios publiés (et leur *Stress-test macro 2027–2032* séparé) ou ouvrez **Programmes des partis** pour explorer le **Panorama 18×10** (ou le face-à-face à 2 acteurs sur mobile) et la **Carte de proximité 2D** (accompagnée d’une liste accessible équivalente).
4. Dans **Méthode & Audit**, consultez la transparence des sources, le glossaire, les notes d’audit et le graphe complet des 1 139 interdépendances.

## Comparer les quatre programmes

Chaque programme retient une variante par thème. Les quatre passent les contrôles techniques de compatibilité (zéro conflit bloquant), tout en activant **109 conditions suspensives** au total dont **7 conditions critiques dès 2028 par programme** (`28` au total). L’édition de synthèse reste marquée **provisoire** (`synthese/jury/synthese.json` : `A_RENFORCER`).

| Programme | Arbitrage central | Solde à cinq ans | Conditions au total |
|---|---|---:|---:|
| P1 · Investir et protéger ensemble en Europe | Mutualisation européenne, investissement public massif et protection sociale élargie ; besoin de financement sectoriel élevé. | −55,33 | 27 |
| P2 · Liberté de produire, autorité de l’État | Allègement de la dépense publique et priorité régalienne ; améliore le solde sectoriel avant trajectoire nationale. | +14,05 | 28 |
| P3 · Changer de métier sans quitter son territoire | Sécurisation des parcours professionnels et investissement territorial ciblé ; besoin intermédiaire. | −17,52 | 29 |
| P4 · Partager le temps et préserver les lieux de vie | Sobriété matérielle, partage du temps de travail et réallocation écologique ; exposition forte aux conditions de mise en œuvre. | −4,95 | 25 |

**[Estimation ordre de grandeur]** Le solde central correspond aux recettes moins les dépenses des mesures, après retrait des doubles comptes (`DC01`–`DC02`) et reclassements de périmètre (`SEC01`–`SEC05`), avant financement national. Il est exprimé en milliards d’euros par an aux prix de 2026, la cinquième année. Ainsi, pour P1, 35,37 milliards de recettes moins 90,70 de dépenses laissent **55,33 milliards à financer cette année-là**. Les [comptes détaillés](synthese/coherence-budgetaire.md) donnent aussi les hypothèses défavorables et favorables.

## Lire les résultats avec prudence

- **Qui paie ?** Les simulations macroéconomiques exposent l’écart aux 3 % de déficit en 2029 (5,63 à 6,20 % du PIB) sans présumer de barèmes fiscaux nationaux votés ; les pistes de financement restent à arbitrer. Le [registre de financement](synthese/registre-financement.md) détaille les calculs et les conditions.
- **Que reste-t-il à emprunter ?** Le déficit public inclut aussi les comptes existants, les intérêts et les effets sur l’activité. Les quatre simulations dépassent largement 3 % du PIB en 2029 et la dette atteint **133,59 à 135,02 % du PIB en 2032** (hors choc de taux).
- **Distinguer trois verdicts indépendants :** (1) la *validation éditoriale* (**16 dossiers `SOLID` et 2 `A_RENFORCER`** : `01-energie-climat` et `12-fiscalite-finances-publiques` ; moyenne `4,03/5` ; **72/72** chiffrages en ordre de grandeur) ; (2) l’*intégrité technique* de la simulation `P1`–`P4` ; (3) la *soutenabilité macroéconomique* et la revue de synthèse (`A_RENFORCER`, provisoire). Un lien accessible ne garantit pas que la source démontre le propos.
- **Comment lire la couche politique ?** Aucun parti ne reçoit de note ni d’étiquette idéologique. Les noms des partis restent masqués par défaut dans *Thèmes* et *Mon programme*. Les poids doctrinaux (`poids_pct`) mesurent la part des propositions rattachées et sont strictement séparés des flux budgétaires (`transfert_budgetaire`, aucune interpolation linéaire par défaut) ; la Boussole ne renormalise pas les poids et affiche les masses d’incertitude et hors spectre.

## Pour aller plus loin

- [État du projet](STATE.md) · résultats des contrôles, réserves et priorités.
- [Historique](HISTORIQUE.md) · versions, choix de méthode et consommation de tokens.
- [Guide technique](TECHNICAL.md) · données, développement, tests et actualisation des liens.
- [Rapport d’audit](synthese/rapport-audit.md) · notes, critiques et évolutions par thème.
