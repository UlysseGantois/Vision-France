# Rejeu et décisions de méthode

[Retour au bilan](README.md) · [Schéma](schema.json) · [Exemples](exemples.json) · [Validateur et génération](verifier.py) · [Tests](test_b1.py) · [Consolidation proposée](consolidation.md)

## Lire ou corriger une pièce

Le 31 décembre 2026, la branche `feat/v3-extension-spectre` part de `de332ec`. Le filtre du lot 06 contrôle l’empreinte de la partition et ses 108 entrées de découverte, 27 témoins et 45 entrées fermées. Seuls les deux premiers groupes alimentent les listes permises. On obtient respectivement 7, 10, 7 et 6 acteurs ouverts en 01, 06, 12 et 18. Aucun fichier de fiche politique, paquet global de relecture ou export du site n’est requis. Les deux questions écrites sont rattachées à un couple pour contrôler le périmètre. Ce rattachement ne constitue pas un mandat du parti.

**La référence B1 est le [jeu unique](exemples.json).** La pièce porte l’auteur, le millésime ou la limite de datation, la nature, l’adresse, la réception technique et la lecture effective. Le passage porte le repère, l’extrait, l’avis humain et le doute de fond. Les dates de fichier restent distinctes des dates de publication. Les statuts de lecture des pièces du pilote proviennent de ses [registres](../vague3/README.md), complétés par les contrôles ci-dessous. La date de consultation est commune à ce lot.

- Une entrée de cas réunit l’identifiant du thème, la question et sa page. Les libellés locaux de Noé et de la pompe évitent de leur inventer une situation historique. La caisse frontalière du 18 fournit une analogie de décision après refus. L’usine reste une autre fiction.
- Une mesure réunit une ou plusieurs lectures. Chacune cite un passage principal et éventuellement d’autres passages de contexte. Les deux versions de 18-03 subsistent. Les lectures de 06-05 et 18-02 restent concurrentes même avec le texte entier. La justification, l’objection, l’effet et les ruptures restent rédigés librement. Le couple de textes par vision donne le motif de la comparaison puis sa limite. Une liste vide exige une abstention motivée. Un lien peut instruire un désaccord. Une absence de réponse ne code jamais une opposition.
- Ce schéma local contraint les exemples autorisés et les coûts non établis. Il ne prescrit ni ces valeurs ni une page complète au futur registre. Les [lectures](lectures.md) et la [file](relecture.md) sont dérivées. Corriger la pièce ou le passage puis régénérer. Les pages citoyennes et témoins précédents restent rédactionnels et demandent une vérification séparée.
- Pour chaque décision A, contrôler auteur et version sur la pièce originale, conserver une réserve si elle manque. Pour chaque U, apprécier la lecture, son objection, chaque rapprochement ou refus, puis vérifier les autres passages de cette lecture. Regrouper les avis par identifiant, conserver les versions antérieures et les motifs dans le relevé humain avant toute correction. Ne jamais éditer directement les sorties générées. Le champ facultatif `visa` exige nom, date, motif et empreinte de la version examinée. L’empreinte couvre l’analyse et ses sources associées. Changer une pièce de fond rend l’avis antérieur périmé, même si le lien web est inchangé. Un incident HTTP seul ne l’annule pas. L’empreinte ne prouve ni l’identité ni la qualité du relecteur. Aucun avis humain enregistré. Le prototype prépare les décisions U sans automatiser leur saisie ou leur acceptation.
- **Sondage des omissions.** Outre les quatre passages de contrôle, revenir aux dossiers sans lien. Pour tester une omission hors sélection, repartir de la [mention du stockage agricole](../vague3/sources01.md#horizons) et chercher qui tranche un lâcher. Pour tester une omission dans une comparaison retenue, repartir de la page 20 de la liste de 2024. Le retrait vise les directives et une autre phrase demande de modifier les traités pour les aides. Le sondage ne mesure pas un taux d’erreur.

## Deux contradictions indépendantes par Gemini Neon High

Deux appels distincts à `agy`, modèle `gemini-4-neon-high`, sans outils demandés, le 31 décembre 2026. Premier paquet anonymisé des quatre cas, puis bilan provisoire et extraits ouverts du rendu, sans fichiers du chantier B. Le premier essai technique par entrée standard n’avait livré aucune pièce au modèle. Aucune validation indépendante des sources originales par Neon.

**Première lecture.** Retenu le suivi des corrections jusqu’aux objections, la séparation entre impossibilité de conclure et refus exécutoire et l’examen des hypothèses de cumul et de marge. Écarté le diagnostic de contradiction nécessaire entre « aucune » et la vie travaillée. Le second membre peut aussi justifier le premier. Une omission devient prioritaire si elle peut inverser la réponse. Le choix de rester dans l’incertitude appartient au relecteur.

**Relecture du bilan.** Retiré le rapprochement de 06-05 avec les droits pour soins, absent du discours. Les deux interprétations survivent sans lien imposé. Corrigé le renvoi PDF du retrait vers la page 20. Contrôle du texte des pages 9 et 20 et des pages 16–17 de LR par extraction locale en mémoire. La livraison ferme n’est plus suggérée. La disponibilité devient une question de Visions France. La comparaison par bassin s’arrête à la coordination de plusieurs ouvrages. Ajout du maintien d’EDF et du référendum à la file pour instruire les lacunes du premier échantillon. La version relue comptait 16 passages et 20 usages. La version remise en compte 18 et 23. Pas de troisième lecture.

**Désaccords.** Garder la bascule fiscale comme contre-exemple explicite aide à demander si la protection passe par le litre ou par les ressources. Garder les deux motifs de 18-04 permet de dissocier coalition et maîtrise de l’engagement. Aucun sens de lecture ne donne de réciprocité politique. Les hypothèses des personnes et la portée du droit se lisent sur les pages liées, notamment [le barrage](../vague3/preuves01.md#eau), [l’usine](../vague3/preuves18.md#droit) et [le plein](12.md). Le [constat R4 antérieur](../CLOTURE_V3-0.md) demeure une limite de la comparaison quantitative. Il n’est ni rejoué ni réparé par cette méthode.

## Contrôles locaux

Depuis la racine, avec le cache et le temporaire hors des livrables. Omettre `--generer` pour une vérification sans réécriture.

```powershell
$env:UV_CACHE_DIR = (New-Item -ItemType Directory -Force -Path 'logs/.steps/uv-cache').FullName
$env:TEMP = (New-Item -ItemType Directory -Force -Path 'logs/.steps/b1-temp').FullName
$env:TMP = $env:TEMP
$env:PYTHONUTF8 = '1'
uv run --no-sync python -B synthese/v3/b1/verifier.py --generer
uv run --no-sync python -B synthese/v3/b1/verifier.py
uv run --no-sync python -B synthese/v3/vague3/verifier.py --web
uv run --no-sync python -B scripts/validate_manifests.py --strict-all --strict-urls
uv run --no-sync python -B scripts/check_synthese.py
uv run --no-sync python -B -m pytest -q -p no:cacheprovider synthese/v3/b1/test_b1.py tests/test_arbitrages_macro.py tests/test_replis_macro.py tests/test_simulate_macro_trajectories.py tests/test_v30_scenarios08.py
```

**Portée du rejeu.** Le rejeu du pilote appelle les témoins 06 et 2d. Les empreintes des trois fichiers de référence et la comparaison des identifiants portent sur les 72 variantes, les 72 choix de P1–P4 et leurs ajustements, les corrections, 72 échéanciers et 109 conditions. Les cinq décisions historiques du témoin 2d ont depuis fait l’objet des [arbitrages du 30 décembre](../ARBITRAGES_V3-2d.md). Les 18 manifestes, la synthèse, les 45 tests ciblés et les 22 tests B1 passent. Les mutations détectent des assertions structurées interdites, une branche perdue, un mauvais rattachement et un faux visa. Un test montre expressément qu’une affirmation mensongère en prose peut passer le schéma. Les textes, oublis, intentions, conséquences et arbitrages restent à examiner.

**Accès observé.** Sur les 59 adresses du pilote, 35 documents reçus au premier passage, puis 32 et 3 réponses 202 ou vides au suivant. Les deux passages comptent aussi 14 réponses 403 ou vides, 8 écrans de maintenance et 2 retours 307 ou vides. Sur le sous-ensemble B1 augmenté des références fiscales, 20 adresses distinctes hors fragments, 13 documents reçus, 4 refus 403 ou réponses vides, 3 maintenances. Les ensembles se recoupent. Le passage de Bercy est accessible par index, celui de l’Assemblée aussi. La lecture économique compare des méthodes et des champs différents. Aucun taux français de transmission d’une baisse de TVA n’est ainsi mesuré.
