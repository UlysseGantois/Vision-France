# Vision France · Programme 2027–2037

Que change un choix de politique publique pour les autres secteurs, qui en supporte le coût et quelles décisions restent à prendre ? Vision France propose **18 dossiers, 4 variantes par thème et 4 programmes** pour explorer ces questions. Vous pouvez aussi composer votre propre sélection.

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

1. Dans **Cockpit & Qualité**, ouvrez *Logement et urbanisme*. Le **Lecteur** présente le diagnostic, les quatre variantes, leurs critiques et les sources. Repérez qui bénéficie de chaque mesure et qui en paie le prix.
2. Dans **Programme à la carte**, chargez le premier scénario. Changez uniquement la variante du logement. Ouvrez *Détail du budget* et les alertes pour voir ce que votre choix modifie.
3. Dans **Interdépendances**, examinez les liens du logement avec les autres thèmes. Une condition suspensive exige une décision ou une preuve avant d’engager la mesure concernée.
4. Dans **Comparaison**, retrouvez les quatre programmes publiés. Leurs courbes nationales ne s’appliquent pas à votre sélection personnalisée. Le site recalcule son budget sectoriel et ses alertes.

## Comparer les quatre programmes

Chaque programme retient une variante par thème. Les quatre passent les contrôles de compatibilité. Chacun doit encore instruire huit conditions prioritaires en 2028.

| Programme | Arbitrage central | Solde à cinq ans | Conditions au total |
|---|---|---:|---:|
| P1 · Capacités essentielles | L’État investit pour préserver des capacités industrielles et des services essentiels. Les actifs financent une part importante de l’effort. | −12,11 | 26 |
| P2 · Offre et transitions | Faciliter l’entrée sur les marchés et alléger des charges sur les entreprises reporte une partie de l’effort sur les consommateurs et retraités. | −5,48 | 25 |
| P3 · Bassins de vie | Les territoires organisent les services de proximité. La solidarité nationale fait aussi contribuer les habitants des zones moins desservies. | −9,52 | 24 |
| P4 · Sobriété et résilience | Réutiliser l’existant et réduire les consommations préserve les ressources. Les ménages qui disposent de peu d’alternatives restent exposés. | −8,42 | 30 |

**[Estimation ordre de grandeur]** Le solde central correspond aux recettes moins les dépenses des mesures, après retrait des doubles comptes et avant financement national. Il est exprimé en milliards d’euros par an aux prix de 2026, la cinquième année. Ainsi, pour P1, 7,24 milliards de recettes moins 19,35 de dépenses laissent **12,11 milliards à financer cette année-là**. Les [comptes détaillés](synthese/coherence-budgetaire.md) donnent aussi les hypothèses défavorables et favorables.

## Lire les résultats avec prudence

- **Qui paie ?** Les simulations supposent des hausses de la contribution sociale généralisée (CSG) sur les revenus d’activité et de la TVA, ainsi qu’une moindre revalorisation des pensions. Ces décisions restent à voter. Le [registre de financement](synthese/registre-financement.md) détaille les calculs et les conditions.
- **Que reste-t-il à emprunter ?** Le déficit public inclut aussi les comptes existants, les intérêts et les effets sur l’activité. Les quatre simulations dépassent 3 % du produit intérieur brut en 2029 et la dette augmente encore en 2032. Les courbes de taux montrent ce qui se passerait si l’État empruntait plus cher.
- **Que vaut un verdict `SOLID` ?** Un jury d’agents d’IA a évalué la documentation selon [cinq critères](scripts/jury_editorial.md). Le verdict laisse ouvertes les décisions politiques et la vérification des hypothèses. Sur 72 chiffrages, 71 restent des ordres de grandeur et un repose sur une extrapolation. Un lien accessible ne garantit pas que la source démontre le propos.

## Pour aller plus loin

- [État du projet](STATE.md) · résultats des contrôles, réserves et priorités.
- [Historique](HISTORIQUE.md) · versions, choix de méthode et consommation de tokens.
- [Guide technique](TECHNICAL.md) · données, développement, tests et actualisation des liens.
- [Rapport d’audit](synthese/rapport-audit.md) · notes, critiques et évolutions par thème.
