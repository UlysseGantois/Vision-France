# B1 v2 · Relire un passage, puis juger ce qu’on en déduit

**31 décembre 2026 · Fil 2 · Prototype local.** [Commencer par les cartes](relecture.md) · [Explorer les deux parcours](lectures.md) · [Remise pour arbitrage](consolidation-b1-v2.md)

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
| [Camille et le socle](relecture.md#carte-06-03) | Relire la rédaction proposée. Distinguer public visé, critères conservés, transition et gain. |
| [L’aide à l’usine](relecture.md#carte-18-04) | Examiner séparément le choix des alliés et la maîtrise des engagements. |
| [Le plein](relecture.md#carte-12-01) | Reprendre le dispositif original. Le lien figure à titre de contre-exemple uniquement. |

Les dix autres cartes restent disponibles dans la [file](relecture.md). Les cinq pages citoyennes traitent du [minimum](../lot06/README.md), du [départ](../lot06/noe.md), du [barrage](../vague3/01.md), de [l’usine](../vague3/18.md) et du [carburant](12.md). Leurs avertissements historiques portent sur les registres entiers. Seuls les avis précisément délimités dans le [relevé de séance](../CALIBRATION_V3-3_RESULTATS.md) ont été repris.

## Comment rendre son avis

Une réponse libre suffit. Indiquer le cas, la date, son nom, la première lecture, puis la décision et son motif. Pour chaque **passage A**, confirmer, contester ou laisser en attente. Pour chaque **interprétation I**, conserver, corriger, suspendre ou attendre. Nommer séparément chaque **lien L** sur lequel on se prononce. Une réserve conditionnelle doit indiquer sa condition. Une absence de réponse ne vaut jamais accord.

Exemple de forme fictif · « J’ai retrouvé le passage. Je garde la première lecture et je suspends seulement le lien vers la seconde vision. Pour le reprendre, il me faudrait une règle sur les pensions en cours. » Le responsable de la transcription rattache les décisions explicites à leurs identifiants et à la version montrée. Aucun calcul d’empreinte à la charge du relecteur.

[Traçabilité et commandes](controle-v2.md) · [Couverture proposée, sans extension](couverture.md) · [Remise A initiale](consolidation.md) · [Contrôles A initiaux](controle.md)
