"""Reprise R4 : verrouiller la totalité du pilote, sans consulter les notes."""
import json
import re

from scripts.v30_paquets import BASE, construire, lire, octets, sceller, sha

REP = BASE / "reprise02"


def preparer():
    entrees = construire()
    for path, obj in entrees.items():
        if (BASE / path).read_bytes() != octets(obj):
            raise ValueError(f"Entrée initiale divergente {path}")
    tirage = entrees["coffre/tirage.json"]
    complement = BASE / "coffre/complements-v02.json"
    pieces = lire(complement)
    if pieces.keys() != entrees["coffre/sources.json"].keys() or len(pieces) != 60:
        raise ValueError("Correspondance des 60 pièces requise")
    fichiers = {"aveugle/guide.md": (REP / "aveugle/guide.md").read_bytes()}
    ids = []
    for num in tirage["paquets_sha256"]:
        nom = f"aveugle/{num}.json"
        paquet = entrees[nom]
        paquet["version"] = "V3-0.2"
        for fiche in paquet["fiches"]:
            ids.append(fiche["id"])
            for m in fiche["mesures"]:
                extrait = pieces[m["source"]]["precision"]
                if not extrait.strip() or re.search(
                    r"https?://|#[0-9a-f]{6}\b|\b(?:RN|LFI|DLF|LR|PS|PCF|Horizons|Reconquête|Renaissance|Nouvelle [ÉE]nergie|"
                    r"Mélenchon|Retailleau|Philippe|Zemmour|Attal|Lisnard|Dupont-Aignan|Bardella|Le Pen|Roussel|Faure|F[123])\b",
                    extrait, re.I):
                    raise ValueError(f"Vérifier anonymisation de {m['source']}")
                m["precision"] = extrait
        fichiers[nom] = (json.dumps(paquet, ensure_ascii=False, separators=(",", ":")) + "\n").encode()
    if sorted(ids) != tirage["doubles"]:
        raise ValueError("Périmètre modifié")
    gel = dict(version="V3-0.2", date="2026-12-25", revision_initiale="4ad48ba298b01bb1c85b21e94e982031bb8772b5",
               partition_sha256=tirage["partition_sha256"], seed=tirage["seed"], axes=tirage["axes"],
               tirage_sha256=sha((BASE / "coffre/tirage.json").read_bytes()),
               meta_sha256=sha((BASE / "coffre/meta.json").read_bytes()),
               complements_sha256=sha(complement.read_bytes()), doubles=sorted(ids),
               convention="3 quarts si seul le moyen diffère à cible, priorité et arbitrage identiques. Aucune interpolation financière.",
               validation_humaine_des_cas_anterieurs=None, approbation_plan=False,
               familles=["gpt-6.3-astra/high", "gemini-4-neon-high"],
               sha256={k: sha(v) for k, v in fichiers.items()})
    return fichiers, gel


if __name__ == "__main__":
    fichiers, gel = preparer()
    for nom, contenu in fichiers.items():
        cible = REP / nom
        if not cible.exists():
            tmp = cible.with_suffix(".tmp")
            tmp.write_bytes(contenu)
            if lire(tmp)["version"] != gel["version"]:
                raise ValueError(nom)
            tmp.rename(cible)
        if cible.read_bytes() != contenu:
            raise ValueError(nom)
        print(nom, len(contenu), sha(contenu))
    sceller(REP / "gel.json", gel)
