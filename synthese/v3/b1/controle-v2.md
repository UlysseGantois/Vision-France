# Contrôler B1 v2 et reprendre une décision

[Cartes](relecture.md) · [Parcours](lectures.md) · [Données](exemples.json) · [Schéma](schema.json) · [Contrat générique](contrat.py) · [Pilote](verifier.py) · [Tests](test_b1.py)

## Lire les originaux dans les cartes

```powershell
uv run --no-sync --with pypdf==7.4.2 python -B synthese/v3/b1/originaux.py
```

[Extraction à la demande](originaux.py) · neuf adresses publiques déjà retenues dans B1, dix passages, aucun moteur de recherche. Le script contrôle la liste des adresses avant toute requête, refuse les redirections et ne conserve aucun fichier source. Il donne le chemin d’une copie de lecture temporaire hors dépôt. Les cinq passages confirmés ont chacun leur paragraphe en contexte. Les textes courts gardent leur longueur réelle. À Yerres, deux extraits distants restent séparés. Les huit autres passages du registre ont une copie ou un index partiel, signalé dans la carte. Leurs résumés n’ont pas valeur de citation.

Le contrôle compare les paragraphes après normalisation des espaces, suppression du balisage HTML et réunion des césures PDF en fin de ligne. Un original non reçu laisse une alerte et le résumé. Un texte différent bloque la copie pour éviter d’afficher un avis ancien sur une nouvelle version. Vérifier alors l’original, actualiser la pièce et le champ `original` du passage avec la nouvelle empreinte de la liste des extraits de `extraire`, sans modifier les anciens avis. Rejouer le suivi. L’extraction du PDF sur l’électricité a émis des avertissements de structure. La sélection sur la page 17 a pu être contrôlée, le renvoi de départ reste page 16 pour les deux pages à lire. Une récupération réussie ne valide aucune attribution.

## Provenance

Le [relevé du 31 décembre](../CALIBRATION_V3-3_RESULTATS.md) reste la source des avis et des lectures spontanées. Le [passage de B1 à B1 v2](migration.json) conserve les 18 empreintes composites initiales et la correspondance des 23 usages U avec 19 interprétations I. Pour retrouver un avis, suivre l’identifiant A ou la cible I, puis le cas de séance dans `avis`. Les deux liens de l’usine et le seul lien du carburant ont leur propre entrée L. Les liens ne sont pas de nouveaux usages U.

Les sept empreintes de séance ont été recalculées **avant** transformation. Le rejeu lit par Git le seul fichier B1 initial du commit indiqué, après le filtre de partition. Le contrôle courant vérifie le relevé, la table de migration et le premier enregistrement de chacun des quinze objets examinés. Les SHA-256 v2 servent de repères de migration. La séance n’a pas porté sur les nouveaux résumés, les noms de types, la nouvelle rédaction ou la présentation v2. Les champs « motif » condensent les décisions, sans prétendre les citer.

## Ce qui rouvre un avis

| Objet | Preuve incluse dans l’empreinte | Conséquence |
|---|---|---|
| A · attribution | Identité de la pièce, auteur, nature, date ou version, adresse, qualité de lecture, passage, page, repère, extrait et empreinte du paragraphe disponible | Un extrait corrigé rouvre son attribution et les lectures et liens qui en dépendent. Un changement de version commune touche les passages de cette pièce. |
| I · interprétation | Identifiant stable, faits et question du cas, mesure, portée, incidence éventuelle, rôles principal et contexte, empreintes A, résumés, doute de fond, sens, objection, effet, questions et abstention éventuelle | Une correction d’objection rouvre cette lecture et ses liens. La réorganisation des lectures ne change pas leur identité. |
| L · lien | Empreinte I, cible, preuve de la vision, type, raison, limite | Une correction du seul motif ou de la limite rouvre ce lien. La lecture et les liens voisins subsistent. |

L’état HTTP, les consignes de sondage, les libellés de navigation et l’ordre des cartes n’accordent ni ne retirent de visa. La vérification humaine de l’intégralité reste nécessaire. Si le texte en ligne change sans changer d’adresse, il faut actualiser sa version ou l’extrait dans le registre. Il n’y a pas de surveillance continue des pages. Un changement du contexte **cité comme appui** rouvre l’attribution de cet appui. Une retouche du **résumé éditorial** touche les interprétations qui s’en servent, sans remettre en cause une citation inchangée.

Pour une vision, le pilote compare le thème, la cible et la ligne citée du dossier interne à `preuve_vision`. Une différence bloque la génération et désigne le lien à contrôler. Après vérification du repère, remplacer la preuve concernée par `h([theme, vision, ligne_sans_fin_de_ligne])`. Le lien devient à réexaminer. La preuve porte sur la ligne citée, pas sur tout le dossier. Les conséquences d’une modification ailleurs dans le dossier nécessitent une lecture humaine.

### Sens des liens proposés

- `convergence_mecanisme` · la même opération intervient des deux côtés, par exemple former une coalition sur un objectif. Ses suites peuvent diverger.
- `priorite_commune` · une fin est partagée, les instruments ou les obligations diffèrent.
- `convergence_conditionnelle` · une hypothèse doit être vérifiée pour que la comparaison tienne, par exemple la disponibilité de l’énergie vendue.
- `divergence_contre_exemple` · les effets ou prescriptions s’opposent. Pour le plein, la comparaison porte sur le prix avant compensation. L’accord de principe reste conditionnel dans les deux parcours.

Les questions R1, R5 et de disponibilité renvoient à des pièces locales. Elles ne transmettent ni montant, ni échéance, ni condition de scénario. Les rapprochements proposés n’engagent aucun auteur.

## Rejeu depuis la racine

```powershell
$env:PYTHONDONTWRITEBYTECODE = '1'
$env:UV_CACHE_DIR = Join-Path $env:TEMP 'vf-b1v2-ac5ca414-uv'
uv run --no-sync python -B synthese/v3/b1/verifier.py --migration
uv run --no-sync python -B synthese/v3/b1/verifier.py --suivi
uv run --no-sync python -B -m pytest -p no:cacheprovider --noconftest -q synthese/v3/b1/test_b1.py
uv run --no-sync python -B synthese/v3/vague3/verifier.py
```

Sans option, le vérificateur contrôle aussi la fraîcheur des deux sorties. `--migration` et le test historique demandent l’accès au commit initial. Le vérificateur de la vague appelle ceux du lot 06 et de 2d. La partition gelée et ses effectifs sont contrôlés avant la lecture des exemples. Aucun test général, export, serveur, fiche réservée ou fichier du Fil 1 n’est requis.

## Enregistrer un avis du jour

Utiliser [la saisie locale](saisir.py) avec le [code de la carte](README.md#dix-cartes). Elle contrôle le registre, les lignes de vision et les deux pages avant lecture. Elle calcule l’empreinte sur cette version en mémoire. Après l’aperçu, elle valide la copie enrichie, produit les deux pages en temporaire, prend un verrou local et compare à nouveau les fichiers à la version présentée. Toute modification du registre, même un avis concurrent, impose de reprendre. Les trois fichiers sont remplacés un par un, le JSON en dernier, puis relus. Une erreur de remplacement déclenche la restauration des fichiers déjà remplacés.

Utiliser une seule session à la fois, sans édition parallèle. Ces remplacements ne forment pas une transaction résistante à une coupure de courant. Après interruption brutale, vérifier qu’aucune saisie ne tourne avant de retirer un éventuel verrou résiduel `.saisie-b1.tmp`. Contrôler le dernier avis dans le registre. Si seules les vues sont périmées, les reconstruire avec `uv run --no-sync python -B synthese/v3/b1/verifier.py --generer` et vérifier sans option. La saisie ne valide pas les sites distants.

Une décision « corriger » concerne la version examinée. Soumettre séparément sa réécriture. L’[arbitrage du 1er janvier](../PASSATION_PILOTAGE_V3-3.md) ajoute un deuxième avis à I-06-03-1. Le vérificateur protège cet ajout et les quinze avis migrés. Le test du registre courant inclut les saisies suivantes. Les fictions repartent de l’historique arrêté au 1er janvier sur copie.

Le schéma ne garantit ni la vérité de la prose ni l’identité du relecteur. Le mécanisme ne mesure ni les omissions hors sélection ni la compréhension.
