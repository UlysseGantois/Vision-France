# Relevés et restitution · convention interne des seize thèmes

Travail dans le seul dossier portant l’identifiant complet du thème, sans modification de la référence. Depuis la racine, importer si utile les fonctions de campagne.py, notamment put(chemin, objet) pour l’écriture atomique UTF-8 d’un texte ou d’un objet JSON. En PowerShell, définir $OutputEncoding et [Console]::OutputEncoding en UTF-8 avant de transmettre du français à Python. Définir UV_CACHE_DIR sur .uv-cache du dépôt et utiliser uv run --no-sync.

## Après la double découverte

- faits.txt et sources.md viennent du préparateur et du contrôle des omissions. Ne pas les modifier après la découverte.
- cas.txt vise deux situations, une seule si nécessaire ou trois avec justification dans motif-troisieme.txt. Les lignes commencent dans l’ordre par « I. », « II. » ou « III. » avec une espace après le point. Un titre commun « Situations fictives » est possible. Chaque situation permet une décision tangible sous contrainte et un contre-test.
- cartes.txt comporte une ligne par carte, sans numéro, sans titre de provenance, sans lien ni auteur. Harmoniser longueur et profondeur, avec un principe, une conduite vérifiable, un sacrifice et une limite. Ne pas confondre un résultat et un objectif. Conserver les conditions qui changent l’issue. Ne pas écrire « variante », « catalogue », « partisan » ni les codes du projet dans ces fichiers anonymes.
- cle.md relie chaque numéro de ligne de cartes.txt à un passage précis du dossier ou des découvertes, documente les ajouts de conception, les principes réunis et les écarts conservés hors des cas. Aucun auteur externe supposé. Cette clé reste hors des paquets.

## Après les examens en situation et leur contradiction éventuelle

Écrire citoyen.md, arbitrage.md, preuves.md et releve.json. Ouvrir la page citoyenne par le vécu, sans codes. Montrer les bénéficiaires et les sacrifices, les branches ouvertes et les réponses des quatre visions, avec liens vers les sections complètes du dossier (../../../../themes/identifiant/dossier.md#L123). Les liens du thème vers la carte commune utilisent ../cartographie.md. Dans la note au porteur, une page, avis de représentation et meilleure objection, coût de l’alternative, ce qui ferait changer d’avis. Ne décider aucune modification.

Dans preuves.md, lier sources.md et cle.md, avis/codex/A/lecture.md et équivalents neon, B et C si présent, paquets/A.json et équivalents, le passage du diagnostic ../../pilote/diagnostic08/themes.md#L... et les paragraphes décisifs des textes. Distinguer signaux de provenance, omissions et désaccords, retraits, meilleure reconstruction, pertes, limites de droit, moyens, absence de calcul ou transfert. Ne pas attribuer une fiche anonyme à un parti. Aucune conclusion partisane sans source primaire publique datée contrôlée en session.

Le JSON minimal ci-dessous est illustratif. Utiliser les identifiants réels de ../reference.json, les cas dans l’ordre et le texte du cas sans numéro dans situation. Pour chaque question, donner les options et TOUS les liens motivés vers les quatre visions. Les seules valeurs de statut sont « Prévu explicitement », « Déduit de la philosophie » et « Choix ouvert ». Une inférence exige hypothèse, rival et réfutation. Un choix ouvert précise branches ou pièce manquante. Les clés des questions sont uniques, stables et commencent par l’identifiant de situation suivi d’un point. Garder liens_mesures vide si aucune attribution n’est établie.

```json
{
  "theme":"identifiant-complet",
  "situations":[{
    "id":"04.cle","situation":"…","perte":"…",
    "questions":[{
      "id":"04.cle.question","question":"… ?","decideur":"…","nature":"…",
      "reponses":[{"option":"…","beneficiaire":"…","sacrifice":"…"}],
      "sources":["preuves.md","cle.md"],
      "liens_visions":{"identifiant-de-vision":{"statut":"Choix ouvert","motif":"…","ligne":123}},
      "liens_mesures":[]
    }]
  }],
  "hors_selection":[],
  "synthese":{"constat":"…","couverture":"…","perte":"…","objection":"…","suite":"…"}
}
```

La synthèse doit pouvoir se lire seule sur une ligne de la cartographie. Mentionner aussi les limites des thèmes jugés solides.
