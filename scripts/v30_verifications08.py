"""Repérage reproductible des passages à vérifier après les lectures. Pas de preuve d’absence par mot-clé."""
from scripts.v30_paquets08 import D, Path, batches, put
import re

TERMS = [
    "hydroélect|barrage|titulaire|virtuel|délestage|captif|chaleur fatale",
    "mutualis|double source|stock|sortie de l.État|conflit d.intérêts|logement",
    "famill|prolongation|affectation|relève|double emploi|formation obligatoire",
    "retour de secours|dernier retour|contingent|demande de transport|crédit mobilité",
    "surpeuplement|scolar|attribution au besoin|assainissement|raccordement",
    "carrière complète|à taux plein|minimum contributif|plancher|reclassement|départ dérogatoire",
    "renouvellement|exploratoire|tutorat|première difficulté|décrochage",
    "première consultation|sans médecin|aidants|nuits?|refus de garde",
    "visites?|ancienneté|urgence|proximité familiale|irréversib",
    "menaces?|priorité|péréquation|sans police|dernier équipage",
    "aller.vers|mobile|rendez-vous|attente|file active",
    "entretien|urgence|réserve conjoncturelle|gros travaux",
    "sécheresse|aléa|contrat de volume|quantités|reprise|prix plancher",
    "provisoire|suspension|indu|avance|versement|conservatoire",
    "dernier retour|seconde|trajet|visiteurs|résidents|scolaires",
    "censure|successeur|guichet|réaffectation|dossier en attente",
    "prise de rendez-vous|dépôt|débutant|priorité|échéance|français professionnel",
    "suspendre|suspension|dérogation|désobéissance|unilatéral|consentement|retrait du partenaire",
]


def evidence():
    out={}
    for _,ms in batches():
        for m in ms:
            t=m['theme_id']
            p=Path('themes')/t/'dossier.md'
            pattern=TERMS[int(t[:2])-1]
            hits={}
            for no,s in enumerate(p.read_text(encoding='utf-8-sig').splitlines(),1):
                hit=re.search(pattern,s,re.I)
                if hit:
                    hits[str(no)]=s[max(0,hit.start()-90):hit.end()+120]
            out[t]=dict(source=p.as_posix(),recherche=pattern,extraits=hits)
    return out


if __name__=='__main__':
    put(D/'reperes.json',evidence())
