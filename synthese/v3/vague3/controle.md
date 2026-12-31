# Ce qui a été vérifié

[Retour au bilan](README.md) · [Rejeu](verifier.py) · [Premier lot et témoins](../lot06/controle.md)

## Contradiction du 31 décembre 2026

**Lecture indépendante de Gemini Neon High par agy.** Premier paquet sans conclusions, noms ni liens. Trois cas et mécanismes concurrents, extraits et résumés des premières pièces ouvertes, aucune fiche. Lecture sur pièces fournies, sans recherche indépendante. Les formulations peuvent évoquer certains acteurs. Les résultats renseignent les risques de lecture, sans mesurer un accord ni une compréhension humaine.

- **06.** Neon pointe les pensions déjà liquidées, l’assiette du couple et le risque de fusionner le discours avec un autre auteur. Retenu. En revanche, il rapproche les deux promesses comme si les deux planchers étaient conditionnés et reprend les 40 annuités comme définition du minimum. [Les phrases](../lot06/sources.md#lfi) ne suffisent à établir ni l’une ni l’autre conclusion. Les deux questions écrites sont regroupées, avec leurs différences.
- **01.** Objection retenue contre une opposition entre tout marché et tout État. La [coordination par vallée](sources01.md#lr) peut subsister avec des ventes concurrentielles. Ne pas étendre le lien à la sûreté nucléaire à tout défenseur d’une exploitation publique. Le [pouvoir préfectoral](preuves01.md#eau) est une faculté, pas un ordre automatique.
- **18.** Refus de transposer une déclaration migratoire à l’aide industrielle, retenu. Le second dépouillement a toutefois trouvé un [livret général](sources18.md#dlf) et un [passage institutionnel](sources18.md#nouvelle-energie) absents du premier paquet. Restreindre les deux acteurs à la seule immigration effacerait des pièces. Ni la réciprocité future ni l’ordre de payer ne sont déduits.

**Relecture finale de Neon High.** Nouvelle session, rapport et trois pages, contrôle et précisions des registres, sans outils. Le lecteur a pointé des pertes de sens entre annexes et pages. Après vérification, retour au premier niveau des deux versions de DLF, de la désobéissance parallèle et de sa condition, des deux exigences de LR et du repli parlementaire de LFI. La question du signataire devient celle de l’acte imposant le paiement. Le prix de la continuité est testé sur [les sept dossiers](preuves01.md#charges). La page 06 nomme les deux députés, signale le lien inconnu entre annuités et minimum et précise la convention de dépense égale.

**Désaccords conservés.** Un autre financement est possible, mais faire varier le seuil familial reste utile pour isoler la répartition sur deux foyers. Le mot « arbitrer » figure dans [le texte de Nouvelle Énergie](sources18.md#nouvelle-energie), sans garantir de vote. La mention d’accès partiel reste ciblée sur les pièces réellement incomplètes. Le critère de carrière explicite chez Mélenchon ne justifie pas d’inventer la même hésitation que chez Roussel. Inversement, ce critère ne démontre ni exclusion de toute aide ni nombre de trimestres pour le minimum. Accord sur la fragilité des recherches limitées à un seul passage et l’absence de coût humain mesuré. Aucune troisième lecture.

## Périmètre et charge

Le filtre a précédé la collecte publique. Dix couples en 06, sept en 01 et six en 18, dont respectivement deux, un et deux témoins. Trois collectes parallèles, deux familles de recherches au minimum par acteur (formulation et limites), puis confrontation aux quatre visions de chaque thème. Les 23 couples ont une entrée et un retour depuis la comparaison, y compris les refus. La symétrie porte sur la recherche et le seuil de preuve. Le nombre de pièces disponibles diffère.

**Coût observé en unités de travail.** Trois pages courtes, un registre par thème, le registre du premier lot repris, douze retours par vision et deux lectures demandées à Neon. La reprise du 06 a nécessité de distinguer deux actes individuels, de reclasser un texte d’archive et d’éprouver deux durées de référence. Sur le 01, séparer amendement et choix final demande de revenir aux séances successives. Sur le 18, le passage le plus utile peut être ailleurs dans le même document. L’effort humain de validation reste inconnu. Ne pas extrapoler une durée ou un coût national à partir de ces cas choisis.

**Arrêt documentaire.** Après recherche de la formulation contraire, des exceptions, des textes voisins et d’une version plus récente dans le périmètre, conserver la question qui ferait basculer le cas. L’intervalle observé entre la vérification de disponibilité de Neon à 16 h 41 et un nouveau contrôle des liens à 16 h 59 est d’environ 18 minutes, recherches en parallèle comprises. Ce repère partiel exclut le démarrage, la remise Git et la validation humaine. Il ne mesure pas des heures-personnes. Le recueil ne démontre ni exhaustivité, ni fréquence des ambiguïtés, ni absence de position. Aucun effet causal estimé. La preuve recherchée porte sur des textes et des conditions logiques.

## Rejeu depuis la racine

```powershell
$env:UV_CACHE_DIR = Join-Path $PWD 'logs/.steps/uv-cache'
uv run --no-sync python -B synthese/v3/vague3/verifier.py
uv run --no-sync python -B synthese/v3/vague3/verifier.py --web
uv run --no-sync python -B scripts/validate_manifests.py --strict-all --strict-urls
uv run --no-sync python -B scripts/check_synthese.py
uv run --no-sync python -B -m pytest -q -p no:cacheprovider tests/test_arbitrages_macro.py tests/test_replis_macro.py tests/test_simulate_macro_trajectories.py tests/test_v30_scenarios08.py
```

Le contrôle local lit la partition gelée, puis uniquement les pièces permises. Les cinq témoins sont RN en 01, LR et RN en 06, Horizons et PS en 18. Il reprend le lot 06 et le vérificateur de la remise 2d antérieure aux arbitrages. Ce dernier affiche encore cinq choix ouverts dans son témoin. Les [décisions ultérieures](../ARBITRAGES_V3-2d.md) font foi. Le mode web teste la réception et les écrans de maintenance. Un document reçu peut avoir changé. Relire le passage avant attribution.

**Résultats au 31 décembre 2026.** Les contrôles locaux couvrent notamment les 23 entrées et leurs renvois dans les deux sens, le calcul à dépense égale, les carrières fictives et la présence des trois conduites. Les 18 manifestes, le contrôle de synthèse et les 45 tests ciblés passent. Le rejeu 2d et les empreintes des fichiers complets confirment les 72 variantes, les 72 choix et ajustements P1–P4, corrections, échéanciers et 109 conditions. Ce résultat ne démontre ni soutenabilité ni exactitude de l’interprétation des pièces.

**Réception HTTP.** Sur 59 adresses distinctes hors fragments, 35 documents reçus directement, 14 refus 403, 8 écrans de maintenance malgré un statut 200 et 2 redirections techniques 307 lors du contrôle. Les copies web, extraits et refus sont distingués dans les registres. L’ancienne adresse PCF signalée en texte brut est en plus, avec retour 404 en direct et copie indexée. Les adresses peuvent changer de statut. Aucun de ces compteurs ne vaut vérification humaine.

**Filiation.** Branche `feat/v3-extension-spectre`, base locale et distante observée `62ea595`. Le bundle du premier lot vérifié mène de cette base à `09e20e4` via `8872de7`. L’index initial différait de cette livraison sur la charte, la passation et le mandat. Des précisions de pilotage et le mandat du pilote étaient aussi présents hors index. Ils sont conservés dans la remise cumulative. Le dépôt de travail et son index restent en place, le paquet est construit dans un dépôt Git temporaire.

**Limites maintenues.** Option A, complément personnel hors panier et totaux, B/C ouvert. R1 sans transfert ni réconciliation par analogie. R2 sans migration. R3 conserve couvert, hors spectre établi, indéterminé et réorienté. R4 .02 en échec, .03 à .05 suspendues, 45 fiches fermées. R5 sans validation de faisabilité, ni activation, ni repli réputé acquis. Aucune attribution automatique, aucun score, aucune compilation du site ou validation politique globale pouvant ouvrir les fiches. Aucun audit macro global, aucune publication.
