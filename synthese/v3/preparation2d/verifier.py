"""Vérifie uniquement la proposition V3-2d du 30 décembre, hors moteur et hors site."""

from hashlib import sha256
import json
from pathlib import Path
import re
import sys

ICI = Path(__file__).resolve().parent
V3 = ICI.parent
SYNTHESE = V3.parent
PLAN = V3 / "plan-extension-v3.json"
PAGES = [ICI / "README.md", ICI / "annexe.md"]


def unique(paires):
    objet = dict(paires)
    if len(objet) != len(paires):
        raise ValueError("Clé JSON dupliquée")
    return objet


def invalide(nombre):
    raise ValueError(nombre)


def lire(fichier):
    return json.loads(fichier.read_bytes(), object_pairs_hook=unique, parse_constant=invalide)


def verifier(provisoire=False):
    def chemin(fichier):
        if provisoire and fichier in [PLAN, *PAGES]:
            return fichier.with_name(fichier.name + ".tmp")
        return fichier

    def renvoi(base, lien):
        nom, _, ancre = lien.partition("#")
        cible = chemin((base / nom).resolve())
        assert cible.is_file(), lien
        if ancre:
            assert f'id="{ancre}"' in cible.read_text(encoding="utf-8"), lien

    plan = lire(chemin(PLAN))
    assert plan["statut"] == "proposition" and plan["validation_humaine"] is None
    assert plan["activation_autorisee"] is False
    assert set(plan["autorisations"]) == {
        "modifier_catalogue", "modifier_schemas", "modifier_site", "modifier_scenarios",
        "recalcul_macro", "tests_reserves", "deploiement", "lancer_v3_3",
    }
    assert all(v is False for v in plan["autorisations"].values())
    for cle in ("niveau_2_approuve", "ajouts_autorises", "retraits_autorises",
                "combinaisons_autorisees", "vagues_autorisees"):
        assert plan[cle] == [], cle
    protocole = lire(SYNTHESE.parent / "politique/protocole_v3.json")
    global_v3 = protocole["separation_plans_v3"]["plan_global_v3_2"]
    assert PLAN == SYNTHESE.parent / global_v3["fichier_cible"]
    assert plan["plafonds"] == global_v3["plafond_strict_corpus"]
    assert plan["maximum_themes_par_vague"] == 3
    for lien in plan["documents"]:
        renvoi(V3, lien)
    for page in PAGES:
        for lien in re.findall(r"\]\(([^)\s]+)\)", chemin(page).read_text(encoding="utf-8")):
            if not lien.startswith("https://"):
                renvoi(ICI, lien)

    registre = lire(V3 / "consolidation2a/arbitrages.json")["decisions"]
    pension, *autres = plan["arbitrages_ouverts"]
    assert plan["acquis"] == dict(accord_de_principe=registre[0]["choix"], REFUS="guide", DECOUPAGE="questions")
    assert pension["id"] == "06.pension" and pension["choix"] is pension["motif"] is None
    assert set(pension["options"]) == {"A", "B", "C"}
    assert len(autres) == 4 and autres == registre[1:]
    assert all(d["choix"] is d["motif"] is None for d in autres)
    assert len(pension["parametres_a_trancher"]) == 10
    assert all(v is None for v in pension["parametres_a_trancher"].values())
    hypotheses = plan["hypotheses_non_activees"]
    assert {k: v["variantes"] for k, v in hypotheses.items()} == {"A": 72, "B": 72, "C": 73}
    assert hypotheses["C"]["exclusivite"] is None
    devis = plan["estimation_06"]
    couts = lire(V3 / devis["source"])["finances"]["couts_pleins"]
    assert devis["depenses_min_central_max"] == [x["depense"] for x in couts]
    assert devis["couts_combines"] is devis["solde_complet"] is None
    assert devis["transfert_budgetaire_autorise"] is False

    temoin = plan["v3_2c"]
    assert temoin["statut"] == "ouverte" and temoin["temoin"] == "112943b"
    assert temoin["navigation_humaine_verifiee"] is temoin["departage_architectures"] is False
    pieces = temoin["empreintes_sha256_lf_sauf_pdf"]
    assert len(pieces) == 20 and {"essai.md", "repere.py", "lecture.py"} <= pieces.keys()
    for nom, attendu in pieces.items():
        data = (V3 / "prototype2c" / nom).read_bytes()
        if not nom.endswith(".pdf"):
            data = data.replace(b"\r\n", b"\n")
        assert sha256(data).hexdigest() == attendu, nom

    reference = lire(V3 / "situations/reference.json")
    themes = reference["themes"]
    assert len(themes) == len(plan["themes"]) == 18
    assert {t["theme_id"] for t in plan["themes"]} == themes.keys()
    variantes = {v for ids in themes.values() for v in ids}
    assert len(variantes) == 72 and all(len(ids) == 4 for ids in themes.values())
    assert variantes == lire(SYNTHESE / "ventilation-programmes.json")["ventilation"].keys()
    annexe = chemin(PAGES[1]).read_text(encoding="utf-8")
    libelles = {"clarification": "Clarification", "maintien": "Maintien", "fond_en_attente": "Fond en attente"}
    echeances = {}
    for ligne in plan["themes"]:
        tid = ligne["theme_id"]
        source = ligne["source"]
        assert source == f"consolidation2a/selection.md#t{tid[:2]}"
        renvoi(V3, source)
        assert annexe.count(f"](../{source}) | {libelles[ligne['lecture']]} |") == 1
        manifeste = lire(SYNTHESE.parent / "themes" / tid / "manifest.json")
        assert manifeste["theme_id"] == tid
        assert sorted(ligne["historiques"]) == sorted(themes[tid]) == sorted(v["id"] for v in manifeste["variantes"])
        choix = {code: p["choix"][tid]["variante_id"] for code, p in reference["programmes"].items()}
        assert ligne["choix_conserves"] == choix and set(choix.values()) == set(themes[tid])
        echeances.update({f"{code}-{tid[:2]}": vid for code, vid in choix.items()})
    simulation = lire(SYNTHESE / "modele-macro.json")["simulation"]
    assert len(echeances) == 72
    assert echeances == {k: v["variante"] for k, v in simulation["depenses_civiles"].items()}
    programmes = lire(SYNTHESE / "scenarios-globaux.json")["programmes"]
    assert len(programmes) == 4 and {p["simulation"]["code"] for p in programmes} == {"P1", "P2", "P3", "P4"}
    for p in programmes:
        ref = reference["programmes"][p["simulation"]["code"]]
        assert p["id"] == ref["id"] and p["corrections_appliquees"] == ref["corrections_appliquees"]
        assert len(p["choix"]) == 18
        assert {c["theme_id"]: dict(variante_id=c["variante_id"],
                ajustement_sha256=sha256(c["ajustement"].encode()).hexdigest()) for c in p["choix"]} == ref["choix"]
    conditions = [g["id"] for p in programmes for g in p["conditions_suspensives"]]
    assert len(conditions) == len(set(conditions)) and set(conditions) == simulation["priorites"].keys()
    print(f"Proposition sans activation, 5 arbitrages ouverts, 20 pièces du témoin, liens locaux, "
          f"18 thèmes, 72 variantes, 72 choix et ajustements, 72 échéanciers et {len(conditions)} conditions conformes.")


if __name__ == "__main__":
    if not __debug__ or sys.argv[1:] not in ([], ["--provisoire"]):
        raise ValueError("Activer les assertions et utiliser uniquement --provisoire ou aucun argument")
    verifier(bool(sys.argv[1:]))
