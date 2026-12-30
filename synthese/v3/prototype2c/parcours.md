# V3-2c · Parcours de lecture

Note de conception du prototype local. Le serveur Python assemble en mémoire les extraits existants et rend des pages HTML sémantiques. Les liens fonctionnent sans script, sans compte, sans télémétrie et sans écriture dans le catalogue ou les paniers.

## Cinq vues en exploration libre

| Vue | Première action | Où poursuivre |
| --- | --- | --- |
| Accueil `/` | Partir d’une situation, d’un thème ou d’un principe. Donner la même importance aux trois entrées. | Présenter les scénarios en second niveau pour voir comment plusieurs décisions se combinent. |
| Situations `/situations` | Parcourir 36 récits fictifs par thème. Ouvrir un récit, puis l’une des 98 questions via `/question/{id}`. | Retrouver les quatre visions, les pièces du cas et les questions voisines. |
| Thèmes `/themes` | Ouvrir l’un des 18 thèmes, par exemple `/theme/06`. Lire les quatre titres historiques et les deux situations. | Chaque fiche `/vision/{id}` expose une décision, ses bénéficiaires, son sacrifice et ses mécanismes. Les 72 visions restent accessibles. |
| Principes `/principes` | Ouvrir une question commune dans `/principe/{n}`. | Passer d’un secteur à l’autre par les questions concrètes et retrouver les réponses concurrentes. |
| Scénarios `/scenarios` | Consulter P1 à P4 sur un pied d’égalité. | Depuis `/scenario/P1`, retrouver les visions retenues, les compromis, les coûts publiés et leurs hypothèses. Aucun recalcul ni sélection. |

La marque ramène à l’accueil. Garder les quatre index accessibles, souligner la rubrique active et la signaler avec `aria-current`. Les titres et liens nomment la décision en français. Prévoir un retour explicite au passage de départ avec ancre sur le lien utilisé, y compris depuis une pièce `/preuve/…`. Conserver Précédent et Suivant du navigateur. Sur entrée directe, proposer le parent naturel. Une adresse inconnue donne une page 404 avec accès aux index. Une pièce manquante est signalée près du propos avec retour au dossier. Un choix ouvert constitue une réponse à afficher.

## Lire, vérifier, contester

1. **Synthèse.** Commencer par le dilemme et ses conséquences. Qui décide, qui gagne, qui attend, que peut-on refuser et comment éviter la prochaine pénurie ? Associer à chaque réponse son statut écrit « Prévu explicitement », « Déduit de la philosophie » ou « Choix ouvert ». Isoler sous un intertitre les hypothèses de prolongement éditorial.
2. **Preuve.** Auprès de l’affirmation, donner accès au passage précis, à sa provenance et à ses limites. Joindre unité, horizon et hypothèses aux montants. Distinguer estimation, observation et préférence.
3. **Critique.** Donner la même visibilité aux objections de chaque vision. Montrer ce qui pourrait inverser le jugement et offrir le retour aux autres réponses. Aucun podium ni profil du lecteur.

**Deux trajets à vérifier dans les deux sens.** Depuis `/cas/06-pension`, suivre Camille jusqu’à la question des ressources du conjoint, puis aux quatre visions qui laissent ce choix ouvert. Retrouver une preuve et revenir au récit. Le projet de revenu à son nom reste distinct du catalogue historique. Depuis la consultation en santé (`08-rappel-temps`), passer par le principe de la place rare à l’audience familiale (`09-audience-rang`). Comparer la demi-journée et l’audience, l’autorité qui attribue la place et le dommage pour ceux qui attendent. Revenir au point de départ sans transposer automatiquement la première réponse.

## Entretien 06 isolé

Lancer par commande dédiée avant toute exploration. Le serveur lecteur ne livre que l’extrait demandé. Garder hors de ses pages et routes les index, le guide, les relances, le corrigé et les repères complémentaires. L’animateur alterne l’ordre entre personnes. Afficher une seule présentation à la fois, sans numéro de passage ni choix précoché.

Reprendre [le texte de référence](../consolidation2b2/lecture.md) avec consigne, espace, typographie et ordre identiques. Seul l’encadrement change. Dans « Qui paierait ? », séparer aux mêmes fins de phrase le coût, la piste fiscale avec son exemple et la fragilité du financement. Conserver les chiffres exacts. Vérifier automatiquement les deux corps, les coupures, les montants ordonnés et l’aide commune.

Recueillir d’abord les mots spontanés, sans aide ni relance. Répéter les trois situations dans le même ordre. Fournir le même calcul sur demande et noter son usage séparément. Réserver la règle d’exclusivité à l’après-lecture des deux versions. Distinguer première exposition, relecture et navigation. L’effet d’une option supplémentaire sur la compréhension reste à tester.

## Recette visuelle et clavier

- À 1 440 px, centrer sur 1 280 px au maximum. Manchette sérif, filets fins, prose de 18 à 20 px sur 68 à 72 caractères, interligne proche de 1,65. Garder les chiffres tabulaires et les unités ensemble.
- À 390 et 320 px ou au zoom de 200 %, vérifier une colonne, marges de 16 px, texte de 17 à 18 px, navigation et liens longs sur plusieurs lignes, aucun débordement horizontal de page. Prévoir des commandes de 44 × 44 px.
- Sur papier `#FAF9F5`, privilégier l’encre `#14233C` et les liens soulignés `#174BBE`. Mesurer au moins 4,5:1 pour le texte courant et 3:1 pour grands titres, contours utiles et focus. Aucune distinction par couleur seule.
- Tester le lien d’évitement en premier, un titre principal par page, Tab et Maj+Tab en ordre de lecture, Entrée sur les liens et Espace sur les boutons. Vérifier un anneau visible d’au moins 2 px, la cible d’ancre dégagée et le retour au bon passage sur les deux trajets.
