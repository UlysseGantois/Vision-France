# B1 v2 · Relire un passage, puis juger ce qu’on en déduit

**1er janvier 2027 · Prototype local.** [Dix cartes à examiner](#dix-cartes) · [Explorer les deux parcours](lectures.md) · [Bilan préparatoire](bilan-preparatoire.md)

<a id="dix-cartes"></a>
## Dix cartes à examiner, une à la fois

Depuis la racine, remplacer le code final par celui de la carte choisie. On peut s’arrêter après chaque avis et reprendre avec la même commande. Les accès ci-dessous sont ceux du [registre du 31 décembre](exemples.json). Vérifier la pièce à l’ouverture.

```powershell
uv run --no-sync python -B synthese/v3/b1/saisir.py 06-09
```

### Texte intégral reçu · cinq cartes

| Carte | Où commencer | Point à vérifier |
|---|---|---|
| [06-09 · Noé](relecture.md#carte-06-09) | Page de campagne de Roussel, A-age déjà confirmé | Examiner l’usage pour Noé puis le lien avec le départ à 62 ans. |
| [01-01 · Barrage](relecture.md#carte-01-01) | Programme DLF, p. 5 | Le texte précise-t-il qui exploitera l’ouvrage au renouvellement ? |
| [01-02 · Vallée](relecture.md#carte-01-02) | Brochure LR, p. 16 et 17 | Juger séparément les deux liens, vente d’électricité et gestion de l’eau. |
| [18-02 · Référendum](relecture.md#carte-18-02) | Programme Lisnard, institutions | Comparer les deux interprétations du même passage et leurs liens respectifs. |
| [18-03 · Deux versions](relecture.md#carte-18-03) | Discours de Yerres puis livret, p. 3 | Comparer ce qui se passerait avant le vote. Conserver les deux dates. |

### Consultation manuelle · quatre cartes en 403

| Carte | Pièce à retrouver | Réserve si l’accès échoue |
|---|---|---|
| [06-01 · Deux minimums](relecture.md#carte-06-01) | Livre LFI, partie 3, chapitre 1 | Un seul extrait pour 06-01 et 06-02. Vérifier à quel minimum se rapporte la carrière complète. |
| [06-08 · Noé](relecture.md#carte-06-08) | Même chapitre, puce précédente | Distinguer annuités de départ et conditions du minimum. |
| [01-03 · Enchères](relecture.md#carte-01-03) | Communiqué du groupe LFI, 5 février 2026 | Corps indexé. Vérifier position finale et portée du report. |
| [18-01 · Vote](relecture.md#carte-18-01) | Livre LFI, partie 6, chapitre 1 | Retrouver la condition de suspension et l’éventuel acte de paiement. |

### Maintenance de l’Assemblée · une carte et une réserve antérieure

- [06-06 · Ressources du couple](relecture.md#carte-06-06) réunit 06-06 et 06-07. Comparer les [questions 2130 et 12006](../lot06/sources.md#question) séparément, sur copies identifiées ou originaux. Distinguer question, réponse et position du parti. Si la copie manque à la séance, laisser l’attribution en attente.
- **Hors des dix cartes**, [I-748](relecture.md#carte-12-01) reste en réserve. A-taux, A-prix et I-12-01-1 attendent la lecture du dispositif. Seul l’affichage du contre-exemple fiscal dans les deux sens bénéficie d’un accord de principe conditionnel.

Un extrait indexé ne permet pas de confirmer une attribution. Si un original retrouvé complète ou change la pièce, arrêter cette carte et faire [actualiser la preuve](controle-v2.md) avant toute confirmation. Une réserve motivée peut terminer l’examen de la carte. Passer aux autres sans attendre.

## Pour une relecture

**Pour voir les paragraphes originaux dans les cartes**, lancer cette commande depuis la racine. Elle donne le chemin d’une copie Markdown temporaire à ouvrir en aperçu. Les dix passages accessibles sont comparés aux versions repérées. Les huit autres restent signalés comme incomplets. [Détails du contrôle](controle-v2.md).

```powershell
uv run --no-sync --with pypdf==7.4.2 python -B synthese/v3/b1/originaux.py
```

1. Choisir une carte. Lire la situation et les passages ensemble. Chaque extrait a son auteur, son millésime, un lien et un mot à chercher dans l’original. Dans les cartes hors ligne, le résumé de la rédaction est séparé de l’extrait. Si la pièce manque, noter ce qui reste à vérifier.
2. **Avant de déplier**, écrire en une phrase ce que le texte garantit et ce qui pourrait changer la réponse. Noter le temps actif et les reprises. Utiliser un lecteur Markdown qui prend en charge les volets repliables. Le texte brut laisse voir les deux parties.
3. Déplier, comparer son avis aux objections et répondre seulement sur les objets examinés. Une attribution peut tenir même si deux interprétations restent ouvertes. Un lien peut être refusé sans perdre son voisin.

| Quatre cartes de la séance | Ce qui reste ouvert |
|---|---|
| [Camille et le minimum](relecture.md#carte-06-05) | Garder les deux sens de la référence à une vie de travail. [L’usage pour Noé](relecture.md#carte-06-09) reste hors séance. |
| [Camille et le socle](relecture.md#carte-06-03) | [Rédaction adoptée le 1er janvier](../PASSATION_PILOTAGE_V3-3.md). Rapprochement suspendu. |
| [L’aide à l’usine](relecture.md#carte-18-04) | Examiner séparément le choix des alliés et la maîtrise des engagements. |
| [Le plein](relecture.md#carte-12-01) | Reprendre le dispositif original. Le lien figure à titre de contre-exemple uniquement. |

Les cinq pages citoyennes traitent du [minimum](../lot06/README.md), du [départ](../lot06/noe.md), du [barrage](../vague3/01.md), de [l’usine](../vague3/18.md) et du [carburant](12.md). Leurs avertissements historiques portent sur les registres entiers. Le [relevé de séance](../CALIBRATION_V3-3_RESULTATS.md) conserve les décisions initiales.

## Comment rendre son avis

1. Lire l’original et l’extrait affiché dans le terminal. Noter sa première lecture avant de déplier. La note accompagne chaque avis sauvegardé pendant cette session. Sans avis, elle n’est pas enregistrée. Conserver aussi le temps actif observé, les reprises et les omissions éventuelles dans le motif ou ses notes de séance.
2. Saisir son nom. Choisir le numéro du **passage A**, de l’**interprétation I** ou d’un seul **lien L**. Pour conserver I, confirmer d’abord tous les passages utilisés. Pour conserver L, conserver d’abord I. Lors d’une révision, suspendre d’abord les liens puis les lectures qui dépendent d’un avis qu’on retire. Vérifier chaque lien dans les [deux sens](lectures.md#visions).
3. Choisir une décision, préciser son motif et, pour un accord de principe sur une divergence, sa condition. Relire l’aperçu. Seul `oui` enregistre cet avis à la date locale. Toute autre réponse l’annule. Au menu, Entrée quitte. La commande suivante retrouve les états enregistrés et les deux pages à jour.

Une absence de réponse ne vaut jamais accord. Si la version change, reprendre la carte à partir du registre contrôlé. La copie temporaire avec originaux et un ancien onglet Markdown peuvent être périmés.

[Traçabilité et commandes](controle-v2.md) · [Couverture proposée, sans extension](couverture.md) · [Remise A initiale](consolidation.md) · [Contrôles A initiaux](controle.md)
