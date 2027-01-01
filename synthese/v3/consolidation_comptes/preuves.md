# Deux contrôles séparés · 31 décembre 2026

Le [mandat](../PROMPT_V3-3-apres-calibration.md) sépare le défaut observé de la correction. La base de départ `ac5ca414a3303603407f3841049e55f0809bfb05` descend de `2bee5b0`. La présence du bilan B1, de l’annexe des comptes et du relevé de calibration a été vérifiée avant édition.

## Rejeu depuis la racine

Dans une session PowerShell dédiée, avec l’environnement uv du projet déjà installé et l’historique Git local disponible, créer un répertoire temporaire privé hors dépôt. La première commande Python ne sert qu’au témoin. Les deux suivantes contrôlent le travail courant, la dernière incluant les tests de l’avant-dernière.

```powershell
$env:PYTHONUTF8 = '1'
$env:PYTHONDONTWRITEBYTECODE = '1'
$env:GIT_OPTIONAL_LOCKS = '0'
$env:TEMP = (New-Item -ItemType Directory -Path (Join-Path ([IO.Path]::GetTempPath()) ([guid]::NewGuid().ToString()))).FullName
$env:TMP = $env:TEMP
uv run --no-sync --no-cache python -B synthese/v3/consolidation_comptes/controle.py --historique
uv run --no-sync --no-cache python -B synthese/v3/consolidation_comptes/controle.py
uv run --no-sync --no-cache python -B synthese/v3/consolidation_comptes/controle.py --suite
```

**Avant.** Le [vérificateur intact](../audit_comptes/verifier.py) a été exécuté directement sur la base de départ sans option de génération. [Sortie conservée](avant.txt), code 0. Ses assertions exigent notamment l’acceptation d’une réorientation sans masse et le zéro en cas d’omission du repli. Il reproduit les comptes, les votes, les replis, les 274 lignes de flux et les 20 ponts annuels. Ce témoin ne peut plus réussir directement dans l’arbre corrigé.

**Reconstitution isolée vérifiée.** [controle.py](controle.py) lit les seuls objets nommés par `git show`. Il reconstitue dans un répertoire temporaire la charte racine, la taxonomie et les manifestes, les dossiers 11 et 13, le protocole, les deux schémas, les scripts nécessaires, les cinq JSON comptables, la pièce interne 18 et les pièces de l’audit listées. Les comparaisons Git du script historique utilisent le répertoire Git existant en lecture et la copie comme arbre de travail. Aucun checkout, archive générale, export de fiche, index ni ajout de worktree. Les fichiers absents des groupes facultatifs d’empreintes restent absents. Aucune assertion du témoin n’est désactivée. Le contrôle exige la même sortie, ligne par ligne, après les deux lignes d’identification.

**Après.** La comparaison intégrale des octets, avec seule normalisation CRLF, porte sur les entrées comptables, les 18 dossiers, les 18 manifestes, la taxonomie, le protocole, la pièce 18, le moteur, ses dépendances et les sorties incorporées dans le modèle et les scénarios contre `de332ec`. Les pièces du témoin sont comparées à `ac5ca41`. Les deux validateurs et les deux schémas modifiés sont éprouvés séparément. Les empreintes globales d’exécution et de gouvernance incluant ces fichiers peuvent donc changer. Aucune empreinte de référence régénérée.

**Résultat local.** 23 tests autonomes A1/A2, 38 tests au total avec les sept cas synthétiques sélectionnés par nom, les trois tests de rapprochement et les cinq tests des votes. Les 18 manifestes passent avec `--strict-all`. Les contrôles relisent les trois tables d’échéanciers, les trois tables de votes et les 113 couples. Les deux versions historiques additionnelles utilisées pour les huit choix sont limitées à `synthese/modele-macro.json`. Les exercices de coalition, les contraintes et la ventilation restent des hypothèses des pièces internes. Les tests ne certifient ni les comportements économiques, ni les autorisations juridiques, ni les contrats à venir. Les calculs de sensibilité ne mettent pas à jour la référence.

Les commandes n’exécutent ni le validateur politique global, ni une campagne R4, ni une compilation du site. Les données réservées et leurs produits dérivés sont exclus. Les textes partagés et les journaux restent au pilote après les deux remises.

## Contradiction indépendante

Trois lectures distinctes par `agy`, modèle `gemini-4-neon-high`, effort élevé, sans reprise de conversation, consigne sans outils, hors dépôt. La première tentative d’accès dans le bac à sable n’avait pas d’authentification. Le contrôle automatique a refusé la transmission de l’annexe interne. Elle n’a pas été envoyée. La lecture de méthode a porté sur des cas abstraits. Le porteur a ensuite autorisé explicitement le seul envoi des quatre notes du Fil 1 pour relecture. Aucune fiche, donnée brute, pièce de code ou table jointe. Les avis bruts ci-dessous précèdent les corrections qu’ils ont suscitées. Leur portée se limite au texte reçu.

1. [Méthode](neon-methode.md). Retenu la séparation des fenêtres, la recherche des signes contraires, les contrôles d’exclusion et la conservation des traces de refus. Le statut supplémentaire de base vide proposé par Neon aurait changé le protocole. Les quatre zéros avec toutes les mesures exclues et les masses nulles sans documentation restent distincts. Un même signe ou son inversion ne suffit pas à identifier une cause.
2. [Votes et premières décisions](neon-decisions.md). Ajout des cas individuels sous les deux reports, correction du comparateur de marge, explicitation du passage des gains réels à la dette nominale et de la première année. Le maintien de 40 000 € d’allègement supplémentaire avancé par le lecteur reste une hypothèse. La pièce interne chiffre la moitié reprise dans le test, sans garantir les rôles du fabricant. A5 et A6 gardent chacun les deux volets de l’annexe. Les droits, les encaissements et la disponibilité des capacités devront être prouvés séparément.
3. [Bilan et diagnostic](neon-final.md). Le contre-audit a relevé à juste titre que les fonds et les recettes se compensent presque en P3-11. Décomposition ajoutée par nature, titre corrigé, périmètres et comptes des lignes non nulles précisés. Ajout du suivi 2027, des risques de reconduction après 2032, du passage de l’appel européen au budget français et des conditions proposées avant interface. L’arrêt du tableau des aides en 2031 ne démontre pas à lui seul leur extinction. Les sensibilités de prolongation restent conditionnelles. La seule présence d’une inconnue dans une note de décision ne déclenche aucun calcul R5 sur les variantes historiques.
