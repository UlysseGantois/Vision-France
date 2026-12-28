# Contre-audit indépendant · 26 décembre 2026

**Avis du contrôleur quality-gate, gpt-6.3-astra high, contexte vierge et lecture seule. Scellé préparatoire recevable. NO-GO pour la campagne et V3-1.** Restitution de ses constatations, distincte du [jury de méthode](jury.md). Le périmètre couvre les scripts et tests de reprise, les pièces du pilote et le contrat R4. Le contrôleur ne s'est prononcé ni sur les pages web primaires ni sur l'absence d'appels extérieurs aux traces.

## Objections reproduites puis contrôlées

1. Un motif comprenant successivement les marqueurs R5 inconnu et mixte échappait au contrôle. Une exclusion F3-L correctement formée pouvait aussi omettre la revue d'un chemin R5 mixte. Les deux exemples ont été exécutés sur une fiction. Le [validateur](../../../../scripts/v30_trace03.py) exige maintenant un seul marqueur et contrôle la revue jusque dans les exclusions. Le contrôleur a confirmé les deux rejets après correction. Les cas F3 sans preuve, R1 actif, F1 en conflit et R5 mixte suspendent également la projection.
2. Le renvoi à la première édition visait un conteneur incluant une lecture exploratoire. Les dix-huit liens ciblent désormais le seul différend Neon. Le contrôle a résolu les 36 renvois des deux éditions et vérifié les empreintes des trois réponses Neon et des trois tiers initiaux.
3. Les 18 champs `motif_tiers_transcrit` du coffre proviennent de la première édition. Les 18 justificatifs F2 relèvent de la seconde. La correspondance avec les identifiants a été contrôlée une à une. Le [diagnostic](diagnostic.json) sépare leur provenance et conserve aussi le motif du tiers de la seconde édition. Cette précision ne modifie aucun extrait aveugle.

## Limites de l'avis

Le contrôleur a reproduit huit pièces de V3-0.2 à l'octet et vérifié la présence des 24 divergences de fractions. Il a fait passer 54 tests V3-0.3 au moment de sa revue. L'ajout ultérieur du contrôle des empreintes du corpus est compté séparément dans la clôture. Il n'a détecté ni nom partisan explicite ni score antérieur dans le guide et les trois paquets. Des paramètres emblématiques peuvent néanmoins permettre une reconnaissance.

Aucune des vérifications techniques ne réduit les 15,17 points de MAE observés ni ne signe les différends R1 et Niveau 2. Le contrôle indépendant est un contrôle Codex. Aucun nouvel avis inter-familles n'est revendiqué.
