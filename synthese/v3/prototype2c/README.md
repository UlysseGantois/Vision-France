# Visions France · atelier de lecture V3-2c

Prototype local autonome, hors du site public. Depuis la racine du dépôt, choisir **un seul mode**. Les pages sont produites en mémoire à partir des sources locales. Le serveur écoute exclusivement sur la boucle locale, sans journal de requêtes, script client, cookie ni télémétrie. Les liens externes des pièces ne sont suivis qu’à l’initiative du lecteur.

## Essais courts · version illustrée du 30 décembre 2026

Pour la prochaine séance, utiliser le [mode libre](#explorer-librement) et ouvrir directement [la proposition](http://127.0.0.1:8726/projet). Garder la [fiche A4](fiche-essais.pdf) hors de la vue du lecteur. Noter la version de la page avec les observations. Le [bilan d’étape](bilan-essais.md) distingue la relecture du porteur et les essais. L’entretien à deux lectures ci-dessous appartient au protocole initial.

Pour relire une autre fiche avant de la montrer, transmettre à l’agent [`relecteur-citoyen`](../../../.agents/agents/relecteur-citoyen.md) son texte, ses justificatifs et, si disponibles, ses captures mobile et bureau. La demande suivante peut servir de modèle.

> Relis cette fiche avec les détails fermés, puis vérifie ses exemples et ses sources. Indique les passages qui peuvent induire en erreur, propose des corrections précises et dis comment les vérifier. Si c’est une seconde passe, vérifie d’abord les changements depuis la précédente.

## Conduire un entretien

Si les deux activités sont prévues, faire l’entretien en premier. La personne qui anime prend connaissance du [guide](animation.md), de la [grille vierge](grille.md) et du [protocole scientifique et de ses critères](protocole.md) hors de la vue du lecteur. Après accord, alterner les commandes entre séances.

Première séquence

```powershell
uv run --no-sync python -B synthese/v3/prototype2c/serveur.py --ordre carte-droit
```

Séquence inverse

```powershell
uv run --no-sync python -B synthese/v3/prototype2c/serveur.py --ordre droit-carte
```

Montrer uniquement [le premier écran](http://127.0.0.1:8726/). Après la reformulation et les trois situations, saisir [la seconde adresse](http://127.0.0.1:8726/suite) dans le même onglet. Aucun lien visible ne fait avancer le lecteur à sa place. L’aide au calcul demande une intervention de l’animateur, à noter sur la grille. Ne pas exposer les pièces d’analyse durant le test. Le mode lecteur ne sert que ces deux pages. Terminer l’exercice final à l’oral et arrêter le serveur avec Ctrl+C.

## Explorer librement

```powershell
uv run --no-sync python -B synthese/v3/prototype2c/serveur.py --libre
```

Ouvrir [l’accueil local](http://127.0.0.1:8726/). En cas de port occupé, ajouter par exemple `--port 8731` et reprendre le port indiqué. Si le cache système uv est verrouillé sous Windows, définir au préalable `$env:UV_CACHE_DIR = Join-Path $PWD 'logs/.steps/uv-2c'`. La navigation fonctionne sans installation web. Pour un téléphone, exécuter le serveur sur l’appareil ou utiliser une redirection locale de port vers le poste de test. Aucune exposition réseau n’est nécessaire.

- [Camille et Sacha](http://127.0.0.1:8726/cas/06-pension) donnent accès aux questions du ménage, aux quatre visions, au projet distinct et aux pièces de calcul. Comparer aussi [le planning de nuit](http://127.0.0.1:8726/question/06-nuit-rotation) et [l’achat de Salomé](http://127.0.0.1:8726/question/11-salome-achat).
- [Une place rare](http://127.0.0.1:8726/principe/1) relie notamment santé et justice. Depuis une question, ouvrir un passage puis suivre « Revenir au passage précédent ». Le lien restitue jusqu’à douze étapes dans l’adresse. L’historique normal du navigateur reste utilisable.
- [Les scénarios](http://127.0.0.1:8726/scenarios) renvoient à leurs dix-huit choix respectifs. Les montants sont repris de l’édition de référence. Aucun panier modifiable, simulation nouvelle ou classement partisan.

## Rejouer les contrôles

```powershell
uv run --no-sync python -B synthese/v3/consolidation2b2/verifier.py
uv run --no-sync python -B synthese/v3/prototype2c/verifier.py
uv run --no-sync python -B synthese/v3/prototype2c/recette.py logs/.steps/qa-2c
```

La dernière commande requiert Node, Playwright déjà installé dans web et Edge sous Windows ou Chromium Playwright ailleurs. La variable VF_BROWSER permet de choisir un autre canal installé. Les ports de recette sont éphémères. Omettre le dernier argument pour ne garder aucune capture. Les images de contrôle ne contiennent aucune donnée de participant.

[Note de parcours](parcours.md) · [Bilan pour arbitrage](bilan.md) · [Mandat](../PROMPT_V3-2c.md)
