"""A5 et A7. Lecture des seuls comptes civils publiés, sensibilités en mémoire."""
import argparse
import csv
import io
import json
import os
import sys
import tempfile
from decimal import Decimal as D
from pathlib import Path

ICI = Path(__file__).resolve().parent
RACINE = ICI.parents[2]
sys.path.insert(0, str(RACINE / "scripts"))
import simulate_macro_trajectories as sim
from replis_macro import ENTREPRISES

ANNEES = range(2028, 2038)
ZERO = D(0)
CENT = D(100)


def parametres():
    with (RACINE / "synthese/modele-macro.json").open(encoding="utf-8") as fichier:
        return json.load(fichier, parse_float=D)["simulation"]


def comparer_reports(params):
    """Translation des reprises, sur le chemin report déjà publié au centre."""
    programmes = params["arbitrages_complementaires"]["programmes"]
    reponse = sim.kernels(params)["transferts"]
    reponse = reponse + [reponse[-1]] * 5
    retour = params["base"]["2027"]["po_pib"] * params["base"]["elasticite_po"]
    taux = params["oat"]["taux_marginal"]
    for code, programme in programmes.items():
        leviers = programme["leviers"]
        variations_reprise = []
        delta_dette = ZERO
        for j, (annee, courant) in enumerate(zip(ANNEES, programme["chemins"]["report"], strict=True)):
            if courant["annee"] != annee:
                raise ValueError(f"{code}, millésime inattendu")
            # Sixième exercice du vote reporté = 2035. La pension est rattrapée.
            if j < 2:
                csg = tva = minoration = pension = reprise_entiere = reprise_courante = ZERO
                gain_baremes = ZERO
            else:
                origine = j - 2
                ligne = leviers[min(origine, 4)]
                csg, tva, minoration = (ligne[k] for k in (
                    "csg_points", "tva_points", "sous_indexation_points"))
                pension = ligne["retraites_nettes"] if origine < 5 else ZERO
                gain_baremes = ligne["csg"] + ligne["tva_nette"] + pension
                reprise_entiere = ligne["reprise"]
                reprise_courante = leviers[min(j, 4)]["reprise"]
            ecart = reprise_entiere - reprise_courante
            variations_reprise.append(ecart)
            delta_pib_reel = -sim.impulse(variations_reprise, reponse)
            prix = courant["indice_prix"]
            delta_primaire = (ecart + retour * delta_pib_reel) * prix
            delta_interets = taux * (delta_dette - delta_primaire / 2) / (1 - taux / 2)
            delta_solde = delta_primaire - delta_interets
            delta_dette -= delta_solde
            pib = courant["pib_nominal"] + delta_pib_reel * prix
            if abs(gain_baremes + reprise_courante - courant["gain_direct"]) > D(".00000002"):
                raise ValueError(f"{code} {annee}, gain publié non réconcilié")
            yield dict(programme=code, annee=annee, points_csg=csg, points_tva=tva,
                       points_minoration_pension=minoration, pension_nette=pension,
                       reprise_courante=reprise_courante, reprise_integrale=reprise_entiere,
                       gain_direct_courant=courant["gain_direct"], gain_direct_integral=gain_baremes + reprise_entiere,
                       ecart_direct=ecart, ecart_pib_reel=delta_pib_reel, ecart_solde_courant=delta_solde,
                       ecart_dette_courante=delta_dette, deficit_pct_courant=courant["deficit_pib_pct"],
                       deficit_pct_integral=-CENT * (courant["solde"] + delta_solde) / pib,
                       dette_pct_courant=courant["dette_pib_pct"],
                       dette_pct_integral=CENT * (courant["dette"] + delta_dette) / pib)


def prix_produit(initial, pivot, points_vote, transmission):
    """À quantité de référence unitaire, avec répercussion sur le HT de chaque étage."""
    ancien_ttc = 1 + initial / CENT
    ttc_pivot = ancien_ttc + transmission * (pivot - initial) / CENT
    ht_pivot = ttc_pivot / (1 + pivot / CENT)
    ttc_final = ttc_pivot + ht_pivot * transmission * points_vote / CENT
    ht_final = ttc_final / (1 + (pivot + points_vote) / CENT)
    return ancien_ttc, ttc_pivot, ttc_final, ht_final


def incidence_p3(params, calendrier="vote"):
    if calendrier not in ("vote", "report_courant", "report_integral"):
        raise ValueError(calendrier)
    foyer, entreprise = [], []
    programme = params["arbitrages_complementaires"]["programmes"]["P3"]
    transmission = params["tva"]["part_repercutee"][1]
    profil = next(x["profil"] for x in params["assiettes"] if x["cle"] == "P3-12" and x["nature"] == "recette")
    if profil != [0, 1, 1, 1, 1]:
        raise ValueError("Revoir les dates de la bascule P3-12")
    ventes, marge, avantage_repris = ENTREPRISES["Fabricant imposé"]
    for j, annee in enumerate(ANNEES):
        rang = j if calendrier == "vote" else j - 2
        ligne = programme["leviers"][min(rang, 4)] if rang >= 0 else {"tva_points": 0, "reprise": 0}
        reprise = (programme["leviers"][min(j, 4)]["reprise"]
                   if calendrier == "report_courant" and rang >= 0 else ligne["reprise"])
        bascule = profil[min(j, 4)]
        produits = {}
        for categorie, initial in (("normal", params["tva"]["taux_depart_pct"]), ("reclasse", 10)):
            pivot = 23 if bascule else initial
            points = ligne["tva_points"] if categorie == "normal" or bascule else 0
            ancien, avant_vote, final, ht_final = prix_produit(initial, pivot, points, transmission)
            produits[categorie] = (avant_vote - ancien, final - avant_vote)
            rapport_vote = final / avant_vote
            volume = (final / ancien) ** D("-1.5")
            marge_volume = ventes * (1 - volume) * marge
            absorption = ventes * volume * (1 - ht_final)
            repris = avantage_repris * reprise / programme["leviers"][-1]["reprise"]
            ht_pivot = avant_vote / (1 + D(pivot) / CENT)
            volume_pivot = (avant_vote / ancien) ** D("-1.5")
            perte_pivot = ventes * (marge - volume_pivot * (ht_pivot - 1 + marge))
            entreprise.append(dict(calendrier=calendrier, annee=annee, ventes_exposees=categorie, initial_pct=initial,
                                   sans_vote_pct=pivot, supplement_points=points, final_pct=pivot + points,
                                   rapport_ttc_vote=rapport_vote, rapport_ttc_total=final / ancien,
                                   volume_restant_pct=CENT * volume, ht_final_par_euro=ht_final,
                                   perte_marge_volume=marge_volume, perte_marge_sur_unites_vendues=absorption,
                                   perte_marge=marge_volume + absorption, avantage_repris=repris,
                                   perte_marge_sans_vote=perte_pivot,
                                   perte_vote_seul_avec_reprise=marge_volume + absorption + repris - perte_pivot))
        # Deux paniers de la même famille D3–D5 au §5.3.1 du dossier 12.
        for reclasse in (700, 2700):
            normal = 24_000
            pivot_n, vote_n = (normal * v for v in produits["normal"])
            pivot_r, vote_r = (reclasse * v for v in produits["reclasse"])
            compensation = 548 * bascule
            perte = pivot_n + vote_n + pivot_r + vote_r - compensation
            foyer.append(dict(calendrier=calendrier, annee=annee, panier_normal_ht=normal, panier_reclasse_ht=reclasse,
                              cout_pivot_normal=pivot_n, cout_pivot_reclasse=pivot_r,
                              cout_vote_normal=vote_n, cout_vote_reclasse=vote_r, compensation=compensation,
                              perte_apres_compensation=perte,
                              perte_si_gain_prive_du_dossier_maintenu=perte - D("68.10") * bascule))
    return foyer, entreprise


def csv_texte(lignes):
    lignes = list(lignes)
    tampon = io.StringIO(newline="")
    auteur = csv.DictWriter(tampon, fieldnames=lignes[0], lineterminator="\n")
    auteur.writeheader()
    for ligne in lignes:
        auteur.writerow({k: format(round(v, 8) or ZERO, "f") if isinstance(v, D) else v for k, v in ligne.items()})
    return tampon.getvalue()


def sorties(params):
    foyer, entreprise = incidence_p3(params)
    for calendrier in ("report_courant", "report_integral"):
        menages, societes = incidence_p3(params, calendrier)
        foyer.extend(menages)
        entreprise.extend(societes)
    return {"votes_report.csv": csv_texte(comparer_reports(params)), "votes_foyer.csv": csv_texte(foyer),
            "votes_etablissement.csv": csv_texte(entreprise)}


def main():
    arguments = argparse.ArgumentParser(description=__doc__)
    arguments.add_argument("--generer", action="store_true")
    options = arguments.parse_args()
    for nom, texte in sorties(parametres()).items():
        cible = ICI / nom
        if options.generer:
            with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", newline="", suffix=".tmp",
                                             delete=False) as fichier:
                fichier.write(texte)
            temporaire = Path(fichier.name)
            try:
                if temporaire.read_text(encoding="utf-8") != texte:
                    raise ValueError(f"Écriture incomplète pour {nom}")
                os.replace(temporaire, cible)
            finally:
                temporaire.unlink(missing_ok=True)
        elif cible.read_text(encoding="utf-8") != texte:
            raise SystemExit(f"Écart dans {nom}")
    print("A5/A7 : 60 lignes foyer, 60 établissement, 40 reports annuels.")


if __name__ == "__main__":
    main()
