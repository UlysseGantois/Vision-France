from decimal import Decimal as D

import pytest

from synthese.v3.consolidation_comptes import votes


@pytest.fixture(scope="module")
def params():
    return votes.parametres()


def test_etages_de_tva_et_identite_des_marges(params):
    _, etablissements = votes.incidence_p3(params)
    par_categorie = {(x["annee"], x["ventes_exposees"]): x for x in etablissements}
    for an in votes.ANNEES:
        for categorie in ("normal", "reclasse"):
            ligne = par_categorie[an, categorie]
            initial = 20 if categorie == "normal" else 10
            attendu = (24 if categorie == "normal" else 10) if an == 2028 else 31 if an == 2029 else 34
            assert (ligne["initial_pct"], ligne["final_pct"]) == (initial, attendu)
            reste = ligne["volume_restant_pct"] / 100
            # Marge finale au prix HT encaissé et coût initial fixe de 0,70 €/unité.
            perte = 600_000 - 2_000_000 * reste * (ligne["ht_final_par_euro"] - D(".70"))
            assert abs(ligne["perte_marge"] - perte) < D(".000001")
            assert ligne["avantage_repris"] == (0 if an == 2028 else 40_000)
    for categorie in ("normal", "reclasse"):
        assert abs(par_categorie[2030, categorie]["rapport_ttc_vote"] -
                   (1 + D(".088") / D("1.23"))) < D("1e-20")
    assert par_categorie[2028, "reclasse"]["perte_marge"] == 0


def test_meme_famille_et_versement_unique(params):
    foyers, _ = votes.incidence_p3(params)
    par_panier = {(x["annee"], x["panier_reclasse_ht"]): x for x in foyers}
    assert len(par_panier) == 20
    for an in votes.ANNEES:
        petit, grand = [par_panier[an, r] for r in (700, 2700)]
        for ligne in (petit, grand):
            assert ligne["panier_normal_ht"] == 24_000
            assert ligne["compensation"] == (0 if an == 2028 else 548)
        if an == 2028:
            assert petit["perte_apres_compensation"] == grand["perte_apres_compensation"] == 768
        else:
            assert petit["cout_pivot_normal"] + petit["cout_pivot_reclasse"] == D("648.80")
            assert grand["cout_pivot_reclasse"] - petit["cout_pivot_reclasse"] == 208
    assert round(par_panier[2030, 700]["perte_apres_compensation"], 2) == D("2262.80")
    assert round(par_panier[2037, 2700]["perte_apres_compensation"], 2) == D("2643.08")


def test_translation_et_stock(params):
    groupes = params["arbitrages_complementaires"]["programmes"]
    reports = list(votes.comparer_reports(params))
    for code, programme in groupes.items():
        lignes = [r for r in reports if r["programme"] == code]
        assert [x["annee"] for x in lignes] == list(votes.ANNEES)
        assert [x["gain_direct_integral"] for x in lignes] == [
            0, 0, *(x["gain_direct"] for x in programme["chemins"]["vote"][:8])]
        cumul_ecart = 0
        for r in lignes:
            cumul_ecart -= r["ecart_solde_courant"]
            assert abs(r["ecart_dette_courante"] - cumul_ecart) < D(".000001")
        if code in ("P1", "P4"):
            assert all(x["ecart_dette_courante"] == x["ecart_direct"] == 0 for x in lignes)
        if code == "P2":
            assert [x["ecart_direct"] for x in lignes] == [
                0, 0, D("-2.70"), D("-2.70"), D("-1.35"), 0, 0, 0, 0, 0]
            assert [x["pension_nette"] for x in lignes] == [
                0, 0, D("2.88"), D("5.76"), D("5.76"), D("5.60"), D("5.28"), 0, 0, 0]
            assert round(lignes[-1]["dette_pct_integral"], 4) == D("134.1223")
        if code == "P3":
            assert [x["ecart_direct"] for x in lignes] == [0, 0, D("-5.50"), 0, 0, 0, 0, 0, 0, 0]
            assert round(lignes[-1]["dette_pct_integral"], 4) == D("132.8959")


def test_tables_livrees(params):
    for nom, texte in votes.sorties(params).items():
        assert (votes.ICI / nom).read_text(encoding="utf-8") == texte


def test_incidence_reportee_et_base_commune(params):
    foyer, entreprise = votes.incidence_p3(params, "report_courant")
    autre, integral = votes.incidence_p3(params, "report_integral")
    for a, b in zip(foyer, autre, strict=True):
        assert a["perte_apres_compensation"] == b["perte_apres_compensation"]
    for a, b in zip(entreprise, integral, strict=True):
        an = a["annee"]
        assert a["perte_marge"] == b["perte_marge"]
        assert abs(a["perte_vote_seul_avec_reprise"] - b["perte_vote_seul_avec_reprise"]
                   - (40000 if an == 2030 else 0)) < D("1e-10")
        if an < 2030:
            assert abs(a["perte_vote_seul_avec_reprise"]) < D("1e-10")
        if an >= 2029:
            assert a["final_pct"] == {2029: 23, 2030: 27, 2031: 31}.get(an, 34)
