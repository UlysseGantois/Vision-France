"""Étalonnage technique V3-0, exclusivement sur les témoins et des cas synthétiques."""

import hashlib
import json
from pathlib import Path

import pytest

if __package__:
    from . import validate_politique as vp
else:
    import validate_politique as vp

ROOT = Path(__file__).resolve().parents[1]
V3 = ROOT / "politique/v3"
PARTITION = "d22d1a4e6807938ffa56ecb7464da8e44ab5c931f4b9fdfdc435c74879632628"
SUITE = "tests/test_v3_prerequis_r1_r5.py"
SYNTHETIQUES = [
    "test_r1_mesure_doctrinale_neutre_zero_variation_financiere",
    "test_r1_interdit_interpolation_lineaire_et_partiel_sans_table",
    "test_r1_controles_stricts_table_partielle_et_statut_indetermine",
    "test_r3_degradation_f2_accroit_u_sans_hausse_hs",
    "test_r3_conservation_4_masses_f1_anti_double_comptage_et_f3",
    "test_r5_suspension_symetrique_et_trois_scenarios",
    "test_r5_rejet_niveau_non_couvert_et_flux_dupliques",
    "test_r5_propagation_indetermination_si_non_decomposable",
]


def entree_gelee(gel, chemin):
    contenu = (ROOT / chemin).read_bytes().replace(b"\r\n", b"\n")
    vp.require(hashlib.sha256(contenu).hexdigest() == gel["sha256_lf"][chemin],
               "Entrée R2 ou protocole divergent du gel")
    return json.loads(contenu)


def temoins():
    gel = json.loads((V3 / "partition_gelee_v3.json").read_bytes())
    canonique = json.dumps({k: gel[k] for k in ("assignments", "counts")},
                           sort_keys=True, ensure_ascii=False, separators=(",", ":")).encode()
    vp.require(hashlib.sha256(canonique).hexdigest() == gel["partition_sha256"] == PARTITION,
               "Partition différente du gel V3-0")
    cles = {k for k, lot in gel["assignments"].items() if lot == "cas_temoins"}
    protocole = entree_gelee(gel["gel"], "politique/protocole_v3.json")
    lot = protocole["partition_corpus_anti_contamination"]["partitions"]["cas_temoins"]
    imposes = {"::".join(reversed(cas.split("/"))) for cas in lot["cas_obligatoires"]}
    vp.require(len(cles) == 27 and len(imposes) == 3 and imposes <= cles, "Témoins incomplets")

    # Les tableaux R2 sont stockés par acteur. Seule la clé est lue avant le filtre.
    fiches = {}
    for acteur in sorted({k.split("::")[1] for k in cles}):
        for fiche in entree_gelee(gel["gel"], f"politique/alignements/{acteur}.json"):
            cle = f"{fiche['theme_id']}::{fiche['acteur_id']}"
            if cle in cles:
                vp.require(cle not in fiches and fiche["acteur_id"] == acteur, "Témoin incohérent")
                fiches[cle] = fiche
    vp.require(fiches.keys() == cles, "Témoin absent")
    return fiches, imposes


def verifier_r1(fiche, impose, budgets, schema):
    theme = fiche["theme_id"]
    montants = budgets[theme]
    vp.verify_card(fiche, fiche["acteur_id"], budgets, schema)
    vp.require(fiche["statut_qualification"] == "indeterminee", "Entrée hors R2")
    budget = vp.transferable_budget(fiche, montants)
    vp.require(budget is None, "Reprise financière indue")
    lien = fiche["rattachement_vision_france"]
    params = dict(theme_id=theme, n_measures=len(fiche["mesures_phares"]),
                  statut_qualification=fiche["statut_qualification"])
    with pytest.raises(ValueError, match="Interpolation financière"):
        vp.verify_alignment(dict(lien, chiffrage_interpole={}), montants, **params)
    transfert = dict(lien["transfert_budgetaire"], statut="integral_transferable",
                     perimetre_identique=True, financements_documentes=True, calibrage_comparable=True,
                     mecanismes_couverts=[m for p in lien["ponderation_variantes"]
                                          for m in montants[p["variante_id"]]["_mecanismes"]])
    force = dict(lien, transfert_budgetaire=transfert)
    with pytest.raises(ValueError, match="statut_qualification='indeterminee'"):
        vp.verify_alignment(force, montants, **params)
    resultat = {"budget_transferable": budget, "interpolation_rejetee": True,
                "reprise_integrale_r2_rejetee": True}
    if impose:
        # Isoler la condition de couverture même en levant fictivement le verrou R2.
        with pytest.raises(ValueError, match="integral_transferable exige mode unique"):
            vp.verify_alignment(force, montants, theme_id=theme, n_measures=params["n_measures"])
        simulation = dict(fiche, statut_qualification="qualifiee_v3", rattachement_vision_france=force)
        vp.require(vp.transferable_budget(simulation, montants) is None, "Reprise malgré couverture partielle")
        resultat["reprise_rejetee_meme_sans_verrou_r2"] = True
    return resultat


def verifier_synthetiques():
    reussis = []

    class Suivi:
        def pytest_runtest_logreport(self, report):
            if report.when == "call" and report.passed:
                reussis.append(report.nodeid.split("::")[-1])

    cibles = [f"{ROOT / SUITE}::{nom}" for nom in SYNTHETIQUES]
    statut = pytest.main(["-q", "-p", "no:cacheprovider", *cibles], plugins=[Suivi()])
    vp.require(statut == 0 and sorted(reussis) == sorted(SYNTHETIQUES), "Tests synthétiques incomplets")
    return {"fichier": SUITE, "tests_reussis": sorted(reussis)}


def main():
    fiches, imposes = temoins()
    budgets = vp.budgets(ROOT, {fiche["theme_id"] for fiche in fiches.values()})
    schema = vp.validator(ROOT)
    rapport = {
        "partition_sha256": PARTITION,
        "usage": "Étalonnage technique des cas témoins. Aucune notation ni décision R4.",
        "commande": "uv run --no-sync python scripts/v30_temoins.py",
        "effectif": len(fiches),
        "cas_obligatoires": sorted(imposes),
        "controles_r1": {k: verifier_r1(fiches[k], k in imposes, budgets, schema) for k in sorted(fiches)},
        "controles_synthetiques": verifier_synthetiques(),
    }
    cible = V3 / "coffre/etalonnage.json"
    cible.parent.mkdir(parents=True, exist_ok=True)
    tmp = cible.with_suffix(".json.tmp")
    tmp.write_text(json.dumps(rapport, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    vp.require(json.loads(tmp.read_bytes()) == rapport, "Rapport incomplet")
    tmp.replace(cible)
    print(f"{len(fiches)} témoins contrôlés, dont {len(imposes)} imposés.")


if __name__ == "__main__":
    main()
