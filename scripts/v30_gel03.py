"""Scellé préparatoire V3-0.3. Aucune notation ni activation implicite de R4."""
import argparse
import json
import re
from pathlib import Path

from scripts.v30_paquets import BASE, ROOT, lire, octets, sceller, sha

REP = BASE / "reprise03"
AVANT = BASE / "reprise02"
AUDIT = BASE / "coffre/audit-f2-03.json"
RAPPORT = ROOT / "synthese/v3/pilote/reprise03"
INTERDIT = re.compile(
    r"https?://|#[0-9a-f]{6}\b|\b(?:RN|LFI|DLF|LR|PS|PCF|Horizons|Reconquête|Renaissance|"
    r"Nouvelle [ÉE]nergie|Mélenchon|Retailleau|Philippe|Zemmour|Attal|Lisnard|Dupont-Aignan|"
    r"Bardella|Le Pen|Roussel|Faure|F[123]|HS_etabli|acteur_id|poids_pct|motif_n2|"
    r"validation_humaine|Gemini|Codex|kappa|V3-0\.[12])\b", re.I)


def verifier_texte(texte):
    if not isinstance(texte, str) or not texte.strip() or INTERDIT.search(texte):
        raise ValueError("Texte absent, identifiable ou contaminé")


def precision(m, audit):
    """Conserver les versions concurrentes et borner les silences au bon passage."""
    cle = m["source"]
    texte = m["precision"]
    ajout = audit.get(cle, {}).get("complement")
    if ajout is not None:
        verifier_texte(ajout)
        if cle == "S9f3d8dba8f86":
            texte = texte.replace(" Les capacités restent à chiffrer.", "")
            ajout += (" Pour la sortie des fossiles, le chapitre général indique avant 2050"
                      " et le plan maritime indique 2050.")
        if cle == "S3b72663c63c7":
            ajout += (" Un autre entretien vise les soutiens aux énergies intermittentes"
                      " sans reprendre la condition de défaillance.")
        if cle == "Sce041ff1b51c":
            ajout = "Dans un entretien ultérieur, " + ajout[0].lower() + ajout[1:]
        texte += " " + ajout
    verifier_texte(texte)
    return texte


def empreinte_entree(path):
    """Reconstituer les fins de ligne du relevé initial après extraction Git."""
    data = path.read_bytes()
    if path == AUDIT:
        # Le relevé du collecteur a été scellé sous Windows avant le passage en LF de Git.
        data = data.replace(b"\r\n", b"\n").replace(b"\n", b"\r\n")
    elif path == ROOT / "politique/protocole_v3.json":
        data = data.replace(b"\r\n", b"\n")
    return sha(data)


def preparer():
    gel = lire(AVANT / "gel.json")
    tirage = lire(BASE / "coffre/tirage.json")
    partition = lire(BASE / "partition_gelee_v3.json")
    justifs = lire(BASE / "coffre/justificatifs-f2-reprise02.json")
    audit = lire(AUDIT)
    if (len(audit) != 18 or audit.keys() != justifs.keys()
            or any(not v["requetes"] or not v["piece"]["passage"]
                   or not v["piece"]["url_primaire"].startswith("https://")
                   or not v["localisation"] or not v["limite"] for v in audit.values())):
        raise ValueError("Preuves F2 incomplètes")
    if (gel["partition_sha256"] != partition["partition_sha256"]
            or partition["counts"] != dict(decouverte=108, cas_temoins=27, validation_externe_gelee=45)
            or tirage["doubles"] != gel["doubles"]
            or gel["tirage_sha256"] != sha((BASE / "coffre/tirage.json").read_bytes())
            or gel["meta_sha256"] != sha((BASE / "coffre/meta.json").read_bytes())):
        raise ValueError("Tirage ou partition divergents")
    fichiers = {"aveugle/guide.md": (REP / "aveugle/guide.md").read_bytes()}
    ids, mesures, sources = [], [], []
    for num in ("01", "06", "18"):
        nom = f"aveugle/{num}.json"
        data = (AVANT / nom).read_bytes()
        if sha(data) != gel["sha256"][nom]:
            raise ValueError(f"Paquet historique divergent {num}")
        paquet = json.loads(data)
        paquet["version"] = "V3-0.3"
        for fiche in paquet["fiches"]:
            ids.append(fiche["id"])
            if set(fiche) != {"id", "mesures"}:
                raise ValueError("Champ de fiche inattendu")
            for m in fiche["mesures"]:
                if set(m) != {"id", "source", "intitule", "precision"}:
                    raise ValueError("Champ de mesure inattendu")
                mesures.append(m["id"])
                sources.append(m["source"])
                verifier_texte(m["intitule"])
                m["precision"] = precision(m, audit)
        contenu = json.dumps(paquet, ensure_ascii=False, separators=(",", ":")) + "\n"
        verifier_texte(contenu)
        fichiers[nom] = contenu.encode()
    if (sorted(ids) != gel["doubles"] or len(ids) != 18 or len(set(mesures)) != len(mesures)
            or len(mesures) != 60 or len(set(sources)) != 60 or not audit.keys() <= set(sources)):
        raise ValueError("Périmètre modifié")
    historique = [AVANT / "gel.json", BASE / "partition_gelee_v3.json",
                  ROOT / "politique/protocole_v3.json", AUDIT,
                  BASE / "coffre/justificatifs-f2-reprise02.json",
                  RAPPORT / "etalonnage.md", RAPPORT / "essais.md", RAPPORT / "jury.md",
                  RAPPORT / "limites.md", RAPPORT / "grille-essai.md", RAPPORT / "compression.json"]
    sceau = dict(version="V3-0.3", date="2026-12-26", statut="preparatoire_non_diffusable",
                 reference="016d2264735df354cb1794abe8965f53fd904b3d",
                 validation_humaine=None, campagne_autorisee=False, plan_approuve=False,
                 familles=["gpt-6.3-astra/high", "gemini-4-neon-high"],
                 pieces_documentaires_ajoutees=sorted(k for k, v in audit.items() if v["complement"]),
                 mesures=len(mesures), **{k: gel[k] for k in (
                     "partition_sha256", "doubles", "tirage_sha256", "meta_sha256", "axes", "seed")},
                 entrees={p.relative_to(ROOT).as_posix(): empreinte_entree(p) for p in historique},
                 sha256={k: sha(v) for k, v in fichiers.items()})
    return fichiers, sceau


def controler(base: Path, fichiers, sceau):
    if (base / "gel.json").read_bytes() != octets(sceau):
        raise ValueError("Scellé préparatoire divergent")
    if {p.name for p in (base / "aveugle").iterdir()} != {Path(n).name for n in fichiers}:
        raise ValueError("Pièce absente ou étrangère dans le lot aveugle")
    for nom, contenu in fichiers.items():
        if (base / nom).read_bytes() != contenu:
            raise ValueError(f"Altération de {nom}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--preparer", action="store_true", help="Créer les seules pièces absentes")
    args = parser.parse_args()
    fichiers, sceau = preparer()
    if args.preparer:
        for nom, contenu in fichiers.items():
            path = REP / nom
            if path.exists():
                if path.read_bytes() != contenu:
                    raise ValueError(f"Refus d'écrasement de {nom}")
                continue
            tmp = path.with_suffix(".tmp")
            with tmp.open("xb") as f:
                f.write(contenu)
            if lire(tmp)["version"] != sceau["version"] or tmp.read_bytes() != contenu:
                raise ValueError(nom)
            tmp.rename(path)
        sceller(REP / "gel.json", sceau)
    controler(REP, fichiers, sceau)
    print("18 fiches, 60 mesures · scellé préparatoire vérifié · diffusion interdite")


if __name__ == "__main__":
    main()
