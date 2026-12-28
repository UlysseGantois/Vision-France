"""Après scellement des dilemmes, paquets identiques des deux lecteurs."""
from scripts.v30_paquets08 import D, batches, views, put, fingerprint, read

C = """Examen indépendant en français, sans outils externes ni autre pièce, sans sous-délégation. Dans chaque thème, éprouve les dilemmes et cherche librement les règles manquantes ou les recouvrements. Distingue priorité, instrument et paramètre. Pour chaque piste donne la meilleure combinaison compatible, un cas discriminant à situation constante, le perdant, un contre-exemple et ce qui te ferait changer d’avis. Un silence du paquet laisse une vérification ouverte. La suffisance est permise. Ne nomme aucun acteur partisan. Cite les codes et moyens (1 = premier). Réponse compacte par thème."""
F = """Examen transversal indépendant, en français, sans autre source, outil externe ni délégation. Lis chaque lot séparément puis rapproche les décisions entre lots. Dégage librement des familles à partir des priorités et mécanismes. Aucun nombre imposé. Chevauchement, choix isolés et échec admis. Pour chacune, donne une règle opératoire, plusieurs codes d’ancrage, un vrai contre-exemple, puis prédis avant toute révélation une décision observable et sa réfutation dans un des domaines réservés (institutions territoriales, immigration, relations internationales). Reste concis."""
R = """Contre-épreuve indépendante en français. Aucune autre source, aucun outil ni délégation. Pour chaque hypothèse y compris maintien et redondance, tente de la réfuter. À circonstances constantes quelle combinaison des mécanismes existants donne déjà la décision, à qui et quand ? Vérifie ressources, autorité, droits concurrents. Varie un seuil, donne la meilleure objection, la réponse, un cas contraire et la preuve qui te ferait changer d’avis. Cite les codes. Conserve les inconnues, évite toute attribution partisane. Réponds brièvement par hypothèse."""


def packets():
    for lot, ms in batches():
        yield {m['titre']: views(m) for m in ms}


def prepare():
    rows=list(packets())
    for i, row in enumerate(rows,1):
        dilemmas=(D/f'd{i}.md').read_text(encoding='utf-8-sig')
        put(D/'paquets'/f'c{i}.json',dict(dilemmes=dilemmas,catalogue=row))
    for k,guide in zip('cfr',[C,F,R]):
        put(D/'paquets'/f'{k}.md',guide)
    put(D/'paquets/familles.json',[
        {title:{key:[v['priorite'],[n for n,_ in v['moyens']]] for key,v in group.items()}
          for title,group in row.items()} for row in rows[:5][::-1]])
    put(D/'avant-lecture.json',fingerprint([*D.glob('d?.md'),*D.glob('paquets/*'),D/'gel.json']))


if __name__=='__main__':
    prepare()
