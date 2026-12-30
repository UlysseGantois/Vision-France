# V3-2d · Préparer la décision d’intégration

Sur instruction du porteur, préparer le plan d’extension et le soumettre à arbitrage. Le présent mandat ouvre uniquement la préparation de V3-2d. Il ne clôt pas V3-2c, ne généralise pas la fiche du 06 et n’autorise aucune activation.

**Décision à rendre possible.** Que peut-on reprendre du prototype sans changer les droits ni les comptes ? Quels choix politiques ou techniques faut-il approuver avant de modifier le catalogue ? Quelle serait la conséquence d’un maintien des 72 variantes ?

## Reprise

Lire la [charte](../../AGENTS.md), le [complément scientifique](../AGENTS.md), le [journal de phase](../../CURRENT_PHASE_DEV.md), les sections 0, 3 à 5 de la [feuille de route](../../ROADMAP.md) et le [mandat V3-2](PROMPT_V3-2.md). Vérifier une fois les droits Git et la filiation locale. Le jalon de relecture `112943b` sur `6716d6f` contient la fiche du 30 décembre. Un relais documentaire peut lui succéder. Préserver les travaux locaux et tous les scellés.

Partir des [arbitrages en attente](consolidation2a/arbitrages.json), des [décisions européennes](ARBITRAGES_V3-1a.md), du [bilan de 2b](consolidation2b2/README.md), des [impacts du 06](conception2b/impact.md), du [bilan du prototype](prototype2c/bilan.md) et de la [relecture du porteur](prototype2c/bilan-essais.md). Consulter les autres documents par extraits ciblés.

## 1. Conserver un témoin pour les essais humains

La fiche illustrée du 30 décembre est la référence pour les [essais courts](PROMPT_V3-2c-essais.md). La conserver intacte, ainsi que l’entretien initial. Le porteur a relu une fiche qu’il connaissait. Aucune première découverte ni réussite de navigation humaine ne résulte de cette relecture.

Si des notes de lecteurs sont disponibles, distinguer la version vue, les explications spontanées, les aides et les obstacles de navigation. Sinon, inscrire « compréhension en première découverte non vérifiée » et poursuivre l’inventaire. Aucun test simulé, aucun recrutement par l’agent. Les essais sur une seule page ne départagent pas deux architectures.

## 2. Séparer les décisions

Produire un relevé compact pour les 18 thèmes à partir de la cartographie et des travaux existants. Une ligne par thème suffit hors exception. Distinguer maintien, clarification de lecture et évolution de fond. Relever les principes réutilisables du 06 et les cas où un exemple chiffré ou un visuel masquerait l’arbitrage. Aucune réécriture en série.

Pour le 06, présenter trois possibilités à périmètre explicite.

1. Conserver les quatre visions et présenter la proposition personnelle hors simulation.
2. Créer un droit transversal, avec règles de priorité, compatibilités et coûts propres à chaque combinaison autorisée.
3. Créer une cinquième vision complète. Préciser séparément si elle devrait exclure les autres et ce que cette règle empêcherait.

Pour chacune, donner le meilleur argument adverse, les choix perdus, les conditions nécessaires, l’effet sur le lecteur et ce qui ferait réviser la recommandation. Séparer visibilité, exclusivité, cumul et financement. Ne pas confondre l’exemple pédagogique à seuils comparables du 30 décembre avec les [cas à dépense identique](consolidation2b2/annexe.md). Garder visibles les réserves sur le logement, les ressources effectivement accessibles, le coût à plein recours et le droit européen.

Présenter les quatre arbitrages encore ouverts sur le reclassement, les barrages, la continuité et l’entraide. Pour chacun, indiquer ce que le porteur doit décider maintenant et ce qu’il peut différer. Conserver les recommandations distinctes des décisions. Aucune réouverture automatique des pilotes.

## 3. Préparer une migration réversible

Suivre les [conditions de migration](IMPACTS_V3-1.md). Inventorier les références touchées par chaque option, les mécanismes et flux concernés, les conditions juridiques, les dépendances, les éventuels doubles comptes, les sauvegardes, les exports et les effets sur les moteurs Python et TypeScript. Identifier les tests et le retour arrière nécessaires. Ne pas attribuer une variante supplémentaire à P1–P4 par défaut.

Conserver les inconnues explicites. Une recette hypothétique, un exemple fictif ou une proximité politique ne justifient aucun transfert de flux. Identifier les contrôles manquants avant activation, dont le jury indépendant requis pour tout ajout de niveau 2. Appliquer le protocole de double examen en aveugle uniquement en cas de nouvelle évaluation de fond importante. Ne pas relancer 2b.

## 4. Relecture indépendante des futures fiches

Reprendre la [grille du relecteur citoyen](../../.agents/agents/relecteur-citoyen.md). Pour une fiche rédigée par Codex, privilégier un contre-audit indépendant via Gemini Neon avec agy selon le [routage](../../config/codex_routing.json). Transmettre la page et ses justificatifs sans la défense de l’auteur. Utiliser le profil Codex en lecture seule pour les unités, seuils et cohérences, ou en repli signalé si la seconde famille est indisponible. Déclarer le modèle réellement utilisé. Ne pas déduire une meilleure qualité du seul nom du modèle.

Conserver le principe général avant le cas particulier, un terme par notion, des unités comparables et les hypothèses nécessaires au raisonnement. Limiter le retour à cinq corrections utiles au maximum, sans quota. Aucun agent ne tient lieu de lecteur humain. Ne pas demander une nouvelle relecture de la fiche témoin pour ce seul cadrage.

## Remise et arrêt

- Préparer `synthese/v3/plan-extension-v3.json` avec statut global de proposition, aucune autorisation d’activation et des décisions ouvertes explicites. Vérifier au préalable qu’aucun outil ne traite la simple présence du fichier comme une approbation. Si c’est le cas, conserver le projet sous `synthese/v3/preparation2d/plan-extension-v3.projet.json` et signaler le risque. Ne jamais écraser un plan existant.
- Fournir dans `synthese/v3/preparation2d/` une note de décision courte, avec recommandations, objection principale et conséquences de chaque choix, ainsi qu’une annexe technique ciblée. Ne présenter au porteur que les questions qui changent le périmètre de la suite.
- Contrôler le JSON, les références, les 18 thèmes, les 72 variantes, les 72 choix et les scellés antérieurs. Rejouer les vérificateurs de 2b.2 et du prototype. Respecter les écritures atomiques, `uv run --no-sync` et les règles de livraison Git. Journaliser le jalon avec `journal-phase`. Réserver la synchronisation documentaire de phase à la clôture validée.

**Arrêt à la soumission du plan.** Aucune modification du catalogue, des schémas, du site ou des scénarios, aucun recalcul macro de proposition, test des 45 fiches réservées, déploiement ni lancement de V3-3. La suite exige un arbitrage humain explicite.
