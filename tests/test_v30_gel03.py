"""Essais de rupture sur les entrées, la trace et les voies conditionnelles."""
from copy import deepcopy
import json

import pytest

from scripts.porte_juridique import evaluer_porte_juridique
from scripts.v30_gel03 import AVANT, RAPPORT, REP, ROOT, controler, lire, preparer, sha, verifier_texte
from scripts.v30_trace03 import verifier_trace, projeter_03


def test_invariance_depuis_016d226():
    preuve = lire(RAPPORT / "invariance.json")
    assert len(preuve["sha256_lf"]) == 54
    for path, digest in preuve["sha256_lf"].items():
        assert sha((ROOT / path).read_bytes().replace(b"\r\n", b"\n")) == digest, path
    assert preuve["baseline_sha256_octets"] == "5218d762669dc8bae99ec7fac638a1d75c836ff578d26896b25e18171188e486"
    plan = lire(ROOT / "synthese/v3/plan-pilote-v3-1.json")
    assert not any((plan["approuve"], plan["autorise_v3_1"], plan["ajouts_autorises"]))
    assert plan["controle_formel_03"] is None and plan["porte_r4"] == "FAIL"


def test_sceau_sans_autorisation():
    fichiers, gel = preparer()
    controler(REP, fichiers, gel)
    assert gel["validation_humaine"] is None
    assert not gel["campagne_autorisee"] and not gel["plan_approuve"]
    assert gel["familles"] == ["gpt-6.3-astra/high", "gemini-4-neon-high"]
    modifiees = set()
    for nom, contenu in fichiers.items():
        if not nom.endswith(".json"):
            continue
        paquet, ancien = json.loads(contenu), lire(AVANT / nom)
        assert paquet["version"] == "V3-0.3"
        paquet["version"] = ancien["version"]
        for fiche, reference in zip(paquet["fiches"], ancien["fiches"], strict=True):
            for m, r in zip(fiche["mesures"], reference["mesures"], strict=True):
                if m["precision"] != r["precision"]:
                    modifiees.add(m["source"])
                    m["precision"] = r["precision"]
        assert paquet == ancien
    assert len(modifiees) == 10 and sorted(modifiees) == gel["pieces_documentaires_ajoutees"]
    with pytest.raises(ValueError, match="Altération"):
        controler(REP, dict(fichiers, **{"aveugle/06.json": b"{}"}), gel)
    with pytest.raises(ValueError, match="Scellé"):
        controler(REP, fichiers, dict(gel, campagne_autorisee=True))


@pytest.mark.parametrize("texte", ["https://exemple.fr", "PCF", "HS_etabli", "F2", "Codex", "kappa"])
def test_contamination(texte):
    with pytest.raises(ValueError):
        verifier_texte(texte)


def fiction():
    origine, autre = "01-energie-climat", "02-industrie-souverainete"
    source = dict(id="M", source="S", intitule="Ouvrir un droit", precision="Moyen inconnu")
    paquet = dict(version="V3-0.3", theme_id=origine, themes=[{"id": origine}, {"id": autre}],
                  variantes=[{"id": "V"}, {"id": "W"}], fiches=[dict(id="P", mesures=[source])])
    m = dict(id="M", instrument="reglementation", finalite="Accès", cible_ou_assiette="Tous",
             regle_decision="Droit", echelle="Nationale", contraintes_juridiques_r5=["inconnu"],
             motif="[R5 inconnu] Deux décisions. Compression du moyen inconnu.", etiquette="couvert",
             citation="Moyen inconnu", champ_manquant="instrument",
             decisions=[{"W": 4}, {"V": 3, "F2": 1}], parts={"V": 2, "W": 2})
    notes = {"P": dict(r1="non_transferable", motif_r1="Versement requis supprimé, autre inconnu",
                       niveau2=False, motif_n2="Aucune règle autonome", mesures=[m])}
    return paquet, notes, m, autre


def test_preuve_meme_si_invisible_et_r1_mixte():
    paquet, notes, _, _ = fiction()
    original = deepcopy(notes)
    projection, journal = projeter_03(paquet, notes, {"V": {}, "W": {}})
    assert original == notes and journal["M"]["citation"] == "Moyen inconnu"
    assert journal["M"]["pertes_par_masse"]["F2"] == "1/2"
    assert projection["P"]["masses"] == [100, 0, 0, 0]
    assert projection["P"]["chiffrage_interpole"] is None
    assert projection["P"]["transfert_budgetaire"]["table_externe_reconciliee"] is None
    assert all(s["indetermine"] for s in projection["P"]["scenarios_juridiques"].values())


@pytest.mark.parametrize("erreur", [dict(citation="inventée"), dict(motif="Droit"),
                                     dict(parts={"W": 4}), dict(decisions=[]),
                                     dict(id="M2"), dict(motif="conflit F1")])
def test_preuve_et_calcul_obligatoires(erreur):
    paquet, notes, m, _ = fiction()
    m.update(erreur)
    with pytest.raises(ValueError):
        verifier_trace(paquet, notes)


@pytest.mark.parametrize("n,parts", [(3, {"V": 3, "F1": 1}), (7, {"V": 4})])
def test_proprietaire_y_compris_avant_arrondi(n, parts):
    paquet, notes, m, autre = fiction()
    m.pop("citation")
    m.pop("champ_manquant")
    m.update(decisions=[{"V": 4}] * n + [{"F1": 4}], parts=parts, theme_cible=autre)
    copie, journal = verifier_trace(paquet, notes)
    assert journal["M"]["theme_cible"] == autre
    assert ("theme_cible" in copie["P"]["mesures"][0]) == ("F1" in parts)
    m["theme_cible"] = paquet["theme_id"]
    with pytest.raises(ValueError, match="propriétaire"):
        verifier_trace(paquet, notes)


def test_suspension_et_revue_sans_exclusion_forcee():
    paquet, notes, m, _ = fiction()
    m.update(motif="[R5 mixte] Deux lacunes", decisions=[{"F2": 4}] * 2, parts={"F2": 4},
             etiquette="F2")
    assert verifier_trace(paquet, notes)[1]["M"]["revue_requise"]
    with pytest.raises(ValueError, match="Revue documentaire"):
        projeter_03(paquet, notes, {})
    notes["P"]["mesures"] = [dict(id="M", incident="F3_mixte", motif="6 > 5, droit autonome intact")]
    with pytest.raises(ValueError, match="F3 mixte"):
        verifier_trace(paquet, notes)


def test_marqueur_unique_et_revue_meme_sur_exclusion():
    paquet, notes, m, _ = fiction()
    m.update(motif="[R5 inconnu] [R5 mixte] Compression.")
    with pytest.raises(ValueError, match="R5"):
        projeter_03(paquet, notes, {})
    m.pop("citation")
    m.pop("champ_manquant")
    m.update(motif="[R5 mixte] Deux exigences", decisions=[], parts={}, etiquette="F3-L",
             identite_ou_contrainte="Stock fermé", preuve="6 + 6 > 10")
    with pytest.raises(ValueError, match="Revue documentaire"):
        projeter_03(paquet, notes, {})


def test_voies_alternatives_isolees():
    paquet, notes, m, _ = fiction()
    m["motif"] = "[R5 alternatives] Compression. Deux voies sans préalable commun."
    assert verifier_trace(paquet, notes)[1]["M"]["voie_r5"] == "alternatives"
    m["motif"] = "[R5 acte] Compression. Voie inconnue."
    with pytest.raises(ValueError, match="R5"):
        verifier_trace(paquet, notes)
    m["theme_cible"] = None
    with pytest.raises(ValueError, match="conflit F1"):
        verifier_trace(paquet, notes)

    def scenario(*voies):
        return evaluer_porte_juridique(dict(
            niveaux_normatifs_r5=list(voies),
            conditions_juridiques=[dict(id=v, niveau_normatif=v) for v in voies],
            flux_juridiques=[dict(id="versement", type_flux="depense", conditionnel=True,
                                 conditions_requises=list(voies), montant_mdeur_central=1, sans_repli=True)]))
    a, b = "loi_ordinaire", "traite_international"
    assert scenario(a, b)["a_droit_constant"]["flux_suspendus"] == ["versement"]
    assert scenario(a)["refus_repli"]["flux_suspendus"] == ["versement"]
    assert scenario(b)["apres_realisation"]["flux_actifs"] == ["versement"]
