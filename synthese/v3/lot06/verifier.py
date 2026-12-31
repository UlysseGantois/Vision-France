"""Rejeu local du seul lot 06, sans lecture des fiches politiques."""

from collections import Counter
from hashlib import sha256
from pathlib import Path
import re
import subprocess
import sys

ICI = Path(__file__).resolve().parent
V3 = ICI.parent
RACINE = V3.parents[1]
sys.path.insert(0, str(V3))
from preparation2d.verifier import lire

THEME = "06-travail-retraites"
PARTITION = RACINE / "politique/v3/partition_gelee_v3.json"
CAS = V3 / "situations" / THEME
PAGES = ("README.md", "noe.md", "preuves.md", "sources.md", "controle.md")


def empreinte(fichier):
    return sha256(fichier.read_bytes().replace(b"\r\n", b"\n")).hexdigest()


def perimetre():
    assert empreinte(PARTITION) == "e5c7eb6f8ff5ecbd447bffcc993ccb67283a53b32e7719fe84a725ede0d66fba"
    affectations = lire(PARTITION)["assignments"]
    assert Counter(affectations.values()) == {
        "decouverte": 108, "cas_temoins": 27, "validation_externe_gelee": 45
    }
    ouverts = {cle.split("::")[1]: groupe for cle, groupe in affectations.items()
               if cle.startswith(THEME + "::") and groupe in {"decouverte", "cas_temoins"}}
    assert Counter(ouverts.values()) == {"decouverte": 8, "cas_temoins": 2}
    return ouverts


def verifier_liens():
    # Liste fermée avant même de lire la cible d'une ancre.
    admis = {ICI / nom for nom in (*PAGES, "verifier.py")} | {
        PARTITION, RACINE / "themes" / THEME / "dossier.md",
        *(CAS / nom for nom in ("citoyen.md", "preuves.md", "releve.json")),
        *(V3 / nom for nom in (
            "vague3/README.md", "vague3/sources06.md", "vague3/verifier.py",
            "BILAN_V3-2.md", "PROMPT_V3-3.md", "ARBITRAGES_V3-2d.md",
            "situations/cartographie.md", "situations/bilan.md", "situations/README.md",
            "pilote/diagnostic08/rapport.md", "preparation2d/verifier.py",
            "essais2c/fiche-31.html", "consolidation2b2/annexe.md",
        )),
    }
    nombre = 0
    for nom in PAGES:
        page = ICI / nom
        for lien in re.findall(r"\]\(([^)]+)\)", page.read_text(encoding="utf-8")):
            if lien.startswith("https://"):
                continue
            chemin, _, ancre = lien.partition("#")
            cible = (ICI / chemin).resolve() if chemin else page
            assert cible in admis and cible.is_file(), lien
            if ancre:
                texte = cible.read_text(encoding="utf-8")
                if re.fullmatch(r"L[1-9]\d*", ancre):
                    assert int(ancre[1:]) <= len(texte.splitlines()), lien
                else:
                    assert texte.count(f'id="{ancre}"') == 1, lien
            nombre += 1
    return nombre


def verifier():
    ouverts = perimetre()
    sources = (ICI / "sources.md").read_text(encoding="utf-8")
    acteurs = re.findall(r"^(?:\*\*|\| )([a-z-]+)(?= ·| \|)", sources, re.M)
    assert Counter(acteurs) == Counter(ouverts.keys())
    for acteur, groupe in ouverts.items():
        assert (f"{acteur} · témoin" in sources) == (groupe == "cas_temoins")
    preuves = (ICI / "preuves.md").read_text(encoding="utf-8")
    mesures = re.findall(r'<a id="([a-z]+)"></a>\[(06-\d\d) ·[^]]+\]\(sources.md#([a-z-]+)\)', preuves)
    assert sorted(code for _, code, _ in mesures) == [f"06-{i:02}" for i in range(1, 10)]
    principal, encart = preuves.split('<a id="individuel"></a>')
    encart = encart.split('<a id="depart"></a>')[0]
    for code, auteur in (("06-06", "Echaniz"), ("06-07", "Robert-Dehault")):
        assert code not in principal and f"[{code} · {auteur}, question écrite]" in encart
    assert encart.count("question écrite]") == 2
    assert "à taux plein pour 40 annuités" in sources
    assert "172 − 4 = 168" in preuves and "Il manque 8 trimestres" in preuves
    for age, duree, attendu in [(60, 160, (True, False)), (62, 160, (True, False)),
                                 (62, 168, (True, True)), (62, 159, (False, False))]:
        assert (age >= 60 and duree >= 40 * 4, age >= 62 and duree >= 172 - 4) == attendu
    assert 170 - 4 == 166 < 168 and "166 trimestres" in preuves
    for ancre, code, origine in mesures:
        section = sources.split(f'<a id="{origine}"></a>')[1].split('<a id=')[0]
        assert f"[{code}](preuves.md#{ancre})" in section, code
    lignes = preuves.split('id="couple"')[0]
    assert not re.search(r"1\s?200|75\s?%|225\s?€", lignes)
    cas = lire(CAS / "releve.json")["situations"][0]
    visions = lire(V3 / "situations/reference.json")["themes"][THEME]
    assert [q["id"] for q in cas["questions"]] == [
        "06.pension.carriere", "06.pension.ressources", "06.pension.priorite"
    ]
    for question in cas["questions"]:
        liens = question["liens_visions"]
        assert set(liens) == set(visions)
        assert all(v["statut"] == "Choix ouvert" for v in liens.values())
        assert "#" + question["id"].replace(".", "-") in preuves
    couples = [(900, 2000), (1000, 1000)]

    def aide(seuil, revenu):
        return 3 * max(0, seuil - revenu) / 4

    personnel = [sum(aide(1200, r) for r in couple) for couple in couples]
    familial = [aide(2700, sum(couple)) for couple in couples]
    assert personnel == [225, 300] and familial == [0, 525]
    assert sum(personnel) == sum(familial) == 525 and aide(2400, 2000) == 300
    for montant in ("225 € pour Camille", "2 900 € dépassent le repère, donc 0 €",
                    "= 300 €", "= 525 €", "| 525 € | 525 € |"):
        assert montant in preuves, montant
    for nom, attendu in {
        "scenarios-globaux.json": "48a709f87f7749c4a409867d46fa1cf1febed6a87e674ac16749411e454f0449",
        "modele-macro.json": "33e2e153c61af4cbfa3fa0f4eda926f6409e0873ac9f811773cde9dde54ba39d",
        "registre-dependances.json": "54f64a2c6cb0de0c1677071431b60fce64990091be3278e4869bb92d99be63be",
    }.items():
        assert empreinte(V3.parent / nom) == attendu, nom
    nombre = verifier_liens()
    subprocess.run([sys.executable, "-B", V3 / "preparation2d/verifier.py"], check=True)
    print(f"Lot 06 conforme · 10 acteurs ouverts, 7 lignes et 2 questions individuelles, 12 choix ouverts, "
          f"{nombre} liens locaux, comparaison à 525 € et références intactes.")


if __name__ == "__main__":
    if not __debug__:
        raise ValueError("Activer les assertions")
    verifier()
