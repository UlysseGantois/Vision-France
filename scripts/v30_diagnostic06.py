"""Rejeu local de V3-0.6. Aucun export officiel, aucune écriture des choix humains."""
import argparse
import json
from hashlib import sha256

from scripts.v30_mesures06 import D, ROOT, statistiques, scelles, lire
from scripts.v30_integrite06 import integrite
from scripts.v30_registre06 import registre

# Index éditorial des motifs déjà rendus. Un point commun ne certifie jamais la liste entière.
NOYAUX = {
    "P05a0fa53dc": "Déployer aussi de petits réacteurs",
    "P0e7fc95b2c": "Fixer âge et durée indépendamment des gains de longévité",
    "P5ba579578a": "Liquider sans âge légal, moduler selon la durée",
    "P6043c6b555": "Demander une dérogation négociée aux obligations communes",
    "P6854b3ed6a": "Opposer une limite d’âge aux prolongations du parc",
    "P71688e9ef1": "Suspendre par vote national une règle commune déjà applicable",
    "P71c70af977": "Imposer un minimum salarial brut",
    "P7a510b2295": "Réserver le titre au sortant et ouvrir des droits commerciaux",
    "P84ddd13a29": "Lancer un lot supplémentaire de réacteurs",
    "P8f1945a6f8": "Réserver à EDF production et distribution",
    "Pacd2a02c40": "Imposer un minimum salarial net",
    "Pb60e7d6c60": "Soumettre aux électeurs la sortie et un traité de remplacement",
    "Pd4405f2b56": "Garantir un minimum pour carrière complète",
    "Pddb291a0e8": "Créer une dotation capitalisée dès la naissance",
    "Pe4b4ce0410": "Remplacer les deux types de contrat à l’embauche",
    "Pe6424d1c0c": "Substituer la capitalisation à la répartition",
}
PARTICULIERS = {
    ("02", "P6854b3ed6a"): "Première tranche gratuite et tarif au coût",
    ("02", "P71c70af977"): "Indexer automatiquement les revenus sur les prix",
    ("02", "Pacd2a02c40"): "Lier le versement aux salariés aux dividendes",
    ("02", "Pe4b4ce0410"): "Socle universel et capitalisation obligatoire",
    ("02", "Pb60e7d6c60"): "Sortie et primauté nationale",
    ("03", "P84ddd13a29"): "Renforcer le signal carbone frontalier",
    ("05", "P6854b3ed6a"): "Sortie des fossiles et généralisation des renouvelables",
}
ECARTS = {
    ("02", "Pe4b4ce0410"): "G ajoute le contrat unique au minimum de pension.",
    ("02", "P6854b3ed6a"): "G associe le pôle public au tarif, A ne conclut pas au monopole.",
    ("03", "P71688e9ef1"): "G ajoute la condition onusienne à la suspension parlementaire.",
    ("04", "P84ddd13a29"): "A renvoie le volet frontalier au commerce européen, G le retient aussi ici.",
    ("05", "P6043c6b555"): "A ajoute le mandat face à la Chine, G retient la seule dérogation.",
    ("05", "P71688e9ef1"): "G ajoute le mandat ONU, distinct du droit de suspendre.",
    ("05", "P7a510b2295"): "A ajoute la trajectoire à 80 ans, distincte du titre hydraulique.",
    ("05", "P84ddd13a29"): "G suppose un engagement immédiat, A laisse ses conditions ouvertes.",
}
for edition in ("03", "04", "05"):
    if edition != "04":
        ECARTS[edition, "P71c70af977"] = "La portée autonome de la borne de 60 ans reste à distinguer du SMIC."
    ECARTS[edition, "Peda1e0a9cb"] = "G propose une règle fiscale, A ne retient aucune candidature."
ECARTS["05", "Pd4405f2b56"] = "G ajoute âge et décote. Le minimum et l’extension négociée sont deux règles distinctes."


def arbitrages(s):
    suivi = {}
    for e, jeu in s["lectures"].items():
        for f, paire in jeu.items():
            a, g = (paire[k] for k in "AG")
            labels = [i for i, v in s["fiches"][e][f]["mesures"].items() if not v["accord"]]
            f3 = [i for i in labels if any(p["mesures"][i]["etiquette"].startswith("F3") for p in (a, g))]
            motifs = []
            if f3:
                motifs.append("F3")
            if a["r1"] != g["r1"]:
                motifs.append("R1")
            if a["niveau2"] or g["niveau2"]:
                motifs.append("N2")
            ecart = ECARTS.get((e, f))
            noyau = None
            if a["niveau2"] and g["niveau2"]:
                noyau = PARTICULIERS.get((e, f), NOYAUX[f])
            ecart_masses = (None not in (a["masses"], g["masses"]) and a["masses"] != g["masses"])
            diff = (labels or ecart_masses or a["niveau2"] != g["niveau2"]
                    or a["r1"] != g["r1"])
            if motifs or diff:
                suivi[e + "/" + f] = dict(
                    motifs=motifs, desaccord_etiquettes=labels, f3=f3, desaccord_r4=bool(diff),
                    desaccord_masses=None if None in (a["masses"], g["masses"]) else ecart_masses,
                    divergence_binaire_n2=a["niveau2"] != g["niveau2"],
                    noyau_commun_minimal=noyau, ecart_de_regle_identifie=ecart,
                    preuve=f"statistiques.json#/donnees/lectures/{e}/{f}",
                    tiers_sur_ecart_r4=bool(diff and motifs), controle_candidature="N2" in motifs,
                    historique="Voir reprise02/arbitrages.json et campagne03/validation.json, sans rouvrir les décisions"
                    if e == "02" else "Suspension maintenue")
    return dict(
        regle="Inventaire conservateur de toutes les candidatures, y compris les doubles oui. "
              "Contrôler chaque règle dans les deux motifs, sans assimiler absence d’écart relevé à identité. "
              "Revue de tous les écarts. Tiers aveugle indépendant puis validation humaine pour les cas critiques, "
              "avant tout usage. Aucun lecteur initial ne tranche. Aucun nouvel arbitrage ici.",
        dossiers=suivi)


def croiser(s, r):
    cas = {}
    for cle, item in r["occurrences"].items():
        for e, obs in item["editions"].items():
            fiche = s["fiches"][e][item["fiche"]]
            obs["mesure_brute"] = fiche["mesures"][item["mesure"]]
            obs["distance_fiche_non_attribuable"] = fiche["distance"]
    for f, data in s["fiches"]["05"].items():
        for mid, m in data["mesures"].items():
            obs = {k: v["editions"]["05"] for k, v in r["occurrences"].items() if v["mesure"] == mid}
            cas[mid] = dict(**m, reserves=[k for k, v in obs.items() if v["axes"]],
                            erreurs_conjointes=[k for k, v in obs.items() if v["erreur_corroboree"]])
    r["croisement_05"] = cas
    return r


def enveloppe(donnees):
    return dict(version="V3-0.6", usage="diagnostic_interne_retro", publication=False,
                go_v3_1=False, donnees=donnees)


def rendre(nom, donnees, verifier):
    if nom not in {"statistiques", "integrite", "registre", "obligations", "sensibilite"}:
        raise ValueError("Sortie interne non autorisée")
    p = D / (nom + ".json")
    obj = enveloppe(donnees)
    b = (json.dumps(obj, ensure_ascii=False, indent=2, allow_nan=False, sort_keys=True) + "\n").encode()
    if verifier:
        if p.read_bytes() != b:
            raise ValueError(f"{nom} divergent")
        return
    tmp = p.with_suffix(".json.tmp")
    tmp.write_bytes(b)
    if lire(tmp) != obj:
        raise ValueError("Écriture incomplète")
    tmp.replace(p)


def simulations():
    hypotheses = lire(D / "hypotheses.json")
    textes = {}
    for n in ("01", "06", "18"):
        p = lire(ROOT / f"politique/v3/preparation05/aveugle/{n}.json")
        for f in p["fiches"]:
            textes.update({m["id"]: m for m in f["mesures"]})
    sorties = {}
    for h in hypotheses:
        src = textes[h["mesure"]]
        if not h["citation"] or not any(h["citation"] in src[k] for k in ("intitule", "precision")):
            raise ValueError("Citation absente")
        if not all(h[k] for k in ("preuve", "inference", "alternative", "invalidation", "inconnue")):
            raise ValueError("Hypothèse incomplète")
        if set(h["destinations"]) != {"prudente", "hypothese", "alternative"}:
            raise ValueError("Scénarios incomplets")
        sorties[h["mesure"]] = dict(**h["destinations"],
                                   stable=len(set(h["destinations"].values())) == 1)
    return dict(type="simulation qualitative, sans réattribution de fractions", scenarios=sorties,
                stables=sum(x["stable"] for x in sorties.values()),
                source_sha256=sha256((D / "hypotheses.json").read_bytes()).hexdigest())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--verifier", action="store_true", help="Comparer sans écrire")
    args = parser.parse_args()
    scelles()
    controles = integrite()
    s = statistiques()
    objets = dict(integrite=controles, statistiques=s, obligations=arbitrages(s),
                  registre=croiser(s, registre()), sensibilite=simulations())
    scelles()
    for nom, donnees in objets.items():
        rendre(nom, donnees, args.verifier)
    print("V3-0.6 · diagnostic interne, suspensions conservées, aucune publication")


if __name__ == "__main__":
    main()
