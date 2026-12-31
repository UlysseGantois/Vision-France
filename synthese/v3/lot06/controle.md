# Périmètre et contrôles du premier lot

**Reprise du 31 décembre 2026.** [Vague autorisée et contrôles actuels](../vague3/README.md). Sept lignes et deux questions individuelles réunies, neuf identifiants dont les six initiaux conservés. Comparaison de l’âge et de la durée, test de la transition, relecture du discours et de la campagne. Les paragraphes suivants décrivent la première remise, conservée dans le bundle `09e20e4`.

[Décision](README.md) · [Guide](preuves.md#mesures) · [Registre](sources.md) · [Vérificateur](verifier.py)

**Point de départ.** Le [diagnostic .08](../pilote/diagnostic08/rapport.md) demande de distinguer le minimum de la durée. Les [situations](../situations/bilan.md) ajoutent les ressources du couple et le sacrifice budgétaire. La [preuve initiale du 06](../situations/06-travail-retraites/preuves.md) fournit la piste sur la carrière. L’extrait anonyme M37 reste sans attribution. La consultation publique suit la [règle de 0C](../situations/README.md).

**Filtrage.** Seules les métadonnées de partition servent à sélectionner les couples. Sur 180 couples, 108 en découverte et 27 témoins sont ouverts, 45 réservés exclus avant lecture. Dans le 06, huit en découverte et deux témoins. Aucun autre thème instruit. Aucune lecture des fiches d’alignement, des exports politiques ou des données compilées du site. Pas de validation politique globale ni de build qui les chargerait. R4 .02 reste en échec, .03 à .05 suspendues.

**Contradiction.** Pour le cas retenu 06-03, relire la rubrique historique de la même page et vérifier à quelle prestation s’applique le seul montant contemporain. Pour 06-05, lire la phrase qui suit l’objectif général. Pour 06-06 et la question de la députée RN, vérifier le signataire et le type d’acte avant tout rapprochement avec un parti. La vérification humaine doit aussi porter sur l’intégralité du chapitre de 06-01 et 06-02. Le lot ne permet de mesurer ni l’exhaustivité des sources ni la compréhension autonome.

**Comptes.** Aucun montant affecté aux mesures par ressemblance. En particulier, les cotisations d’un régime ne sont pas un devis du socle. Avant tout rapprochement R1, isoler la pension, la fraction d’Aspa éventuellement remplacée et le complément résiduel, par bénéficiaire, caisse, période et assiette. Vérifier le propriétaire de chaque flux avec la fiscalité et ne compter qu’une fois la dépense commune. Aucune réconciliation ni faisabilité juridique R5 établie ici. R3 distingue toujours les cas couverts, hors spectre établis, indéterminés et réorientés. Aucune masse ne change. L’absence de preuve demeure indéterminée.

**Limite de mandat.** [Option A](../ARBITRAGES_V3-2d.md) maintenue. Complément hors panier et hors totaux, coût inconnu à l’échelle de ces comparaisons. B/C reste ouvert avant V3-4. Aucun changement de catalogue, du moteur ou de la publication. La matrice intersectorielle et l’audit macro de V3-3 attendent l’arbitrage sur ce lot.

**Relecture ciblée.** Le relecteur citoyen a repéré une confusion entre l’âge de départ et les trimestres pour soins. Le guide isole désormais l’effet de ces trimestres à âge fixe. La réserve sur les questions parlementaires porte sur la preuve disponible et le changement de seuil figure dès la première page. Aucun jury ni nouvel essai humain. Le bénéfice attendu est de pouvoir expliquer comment une personne peut être visée sans gagner davantage. Il reste à l’observer.

## Rejouer depuis la racine

```powershell
uv run --no-sync python -B synthese/v3/lot06/verifier.py
uv run --no-sync python -B scripts/validate_manifests.py --strict-all --strict-urls
uv run --no-sync python -B scripts/check_synthese.py
uv run --no-sync python -B -m pytest -q -p no:cacheprovider tests/test_arbitrages_macro.py tests/test_replis_macro.py tests/test_simulate_macro_trajectories.py tests/test_v30_scenarios08.py
```

Le premier contrôle rejoue le [vérificateur historique](../preparation2d/verifier.py). Ses cinq arbitrages vides décrivent la remise **avant** décision. Il vérifie les vingt témoins, les 72 variantes, les 72 choix et ajustements, les corrections, les 72 échéanciers et les 109 conditions. Les empreintes des fichiers complets contrôlent aussi les valeurs par rapport à `62ea595`. La livraison locale V3-2 termine à `8872de7` sur cette base. Ses 23 fichiers concordaient avec le travail local avant ce lot.

**Résultats avant reprise.** Les 73 renvois locaux, les calculs des deux couples, les 18 manifestes, le contrôle de synthèse et les 45 tests ciblés passent. La lecture des sites reste datée et manuelle. Les limites de l’accès direct sont dans le [registre](sources.md). Les tests sur les scénarios vérifient la conservation des références, sans conclure à leur soutenabilité.
