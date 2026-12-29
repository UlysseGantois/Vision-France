"""Rejouer les quatre comptes internes 2032 du thème 18, sans transfert R1."""
import argparse
import json
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

from scripts.v30_paquets08 import put, read

THEME = "18-europe-politique-etrangere"
SOURCE = Path("themes") / THEME
DEST = Path("synthese/v3/pilote/europe31a/pieces")
REGISTRE = Path("synthese/registre-dependances.json")
BORNES = ("min", "central", "max")
D = Decimal


def arrondi(x):
    return float(x.quantize(D("0.001"), rounding=ROUND_HALF_UP))


def triplet(valeur):
    return [valeur * i for i in (1, 2, 3)]


def tableau(texte, numero):
    cellules = texte[numero - 1].strip("|").replace("*", "").replace("−", "-").split("|")
    return [s.strip() for s in cellules]


def nombre(cellule):
    return float(cellule.replace(",", "."))


def verifier(test, objet):
    if not test:
        raise ValueError(f"Incohérence du compte 18 · {objet}")


def lignes_catalogue():
    ir = D("92.6") * D("1.02") * D("0.95")
    benefices = D("287") * D("1.02") * D("0.90")
    taux = triplet(D("0.001"))
    ue = triplet(D("18.90"))
    direct = [D("8362") * D("0.80") * D("0.75") * t for t in taux]
    emprunt = triplet(D("2"))
    rnb = [cout - produit - dette for cout, produit, dette in zip(ue, direct, emprunt)]
    # Une ligne autonome peut être instruite sans succès de la négociation européenne.
    # Son vote et sa mise en œuvre restent à établir.
    def poste(numero, nature, montants, condition, repli, doublon):
        return numero, nature, montants, condition, repli, doublon

    return {
        "europe-ouverte": [
            poste(250, "fonctionnement", triplet(D("10") * D("0.010")),
                  "Retards documentés et autorité compétente dotée en personnel.",
                  "autonome", "Isoler les équipes nouvelles des services déjà financés."),
            poste(251, "investissement", triplet(D("5") * D("0.1")),
                  "Convention, obstacle documenté, propriétaire, gestionnaire et réception.",
                  "suspendu", "Seule la part française des tranches réceptionnées est retenue."),
            poste(252, "transfert", triplet(D("40000") * 10000 / 10**9),
                  "Crédits distincts, perte établie, cohorte éligible sur un an.",
                  "indéterminé", "Déduire les droits déjà financés en 06. Une seconde année change la cohorte."),
            poste(253, "transfert_ue", [D(v) * D("0.16") for v in (2, 5, 8)],
                  "Accord sur la convergence et appel additionnel. Suspendre sans accord.",
                  "suspendu", "Ni PSR historique ni baisse de PAC enregistrée comme économie nationale."),
            poste(255, "recettes", triplet(ir * D("0.005")),
                  "Vote de la majoration de cotisation IR et simulation de rendement.",
                  "autonome", "Une seule assiette avec 12. La couverture totale de 3,12 % remplace le taux central."),
        ],
        "europe-puissance": [
            poste(321, "fonctionnement", triplet(D(250) * 200000 / 10**9),
                  "Vote des emplois de négociation et de contrôle.",
                  "autonome", "Déduire les moyens existants. Isoler les coûts de préparation."),
            poste(322, "investissement", triplet(D("2") * D("0.05")),
                  "Tests et réception des lots nationaux utilisables sans renfort.",
                  "autonome", "Identifier les actifs français résiduels hors patrimoine commun et moyens du 03."),
            poste(323, "transfert_ue", [D("0.16") * x for x in rnb],
                  "Accords sur le patrimoine, la ressource, la dette et la clé d’appel. Suspendre le montage refusé.",
                  "suspendu", "Imputer seulement la part nationale de l’appel net, sans ajouter les actifs UE."),
            poste(325, "recettes", [D(0)] * 3,
                  "Zéro explicite au seul compte national du programme principal. Taxe affectée à l’Union.",
                  "indéterminé", "Exclure la taxe directe et l’émission du produit fiscal français."),
        ],
        "autonomie-strategique-multipolaire": [
            poste(353, "fonctionnement", triplet(D(300) * 200000 / 10**9),
                  "Crédits, recrutement et affectation sur les postes prioritaires.",
                  "autonome", "Vérifier que les emplois sont additionnels."),
            poste(354, "fonctionnement", triplet(D(10) * D("0.05")),
                  "Offres au prix de marché et capacité supplémentaire vérifiée. Différer si requalification.",
                  "suspendu", "Écarter les capacités déjà rémunérées, notamment en 02 et 03."),
            poste(355, "investissement", triplet(D(6) * D("0.05")),
                  "Livraison et capacité de qualification des plateformes françaises.",
                  "autonome", "Séparer actifs reçus, service de disponibilité et moyens du 02."),
            poste(356, "transfert", triplet(D(10) * D("0.1")),
                  "Accord du partenaire et convention contrôlable. Suspendre les nouvelles tranches refusées.",
                  "suspendu", "Les dons pour actifs étrangers restent des transferts. Ventilation courant et capital inconnue."),
            poste(358, "recettes", triplet(benefices * D("0.0025")),
                  "Vote sur bénéfices imposables après pertes et simulation du rendement.",
                  "autonome", "Vérifier l’assiette avec 12. Le taux de pleine couverture de 1,41 point est alternatif."),
        ],
        "europe-des-nations": [
            poste(386, "fonctionnement", triplet(D(10) * D("0.02")),
                  "Crédits des sites, équipes, exercices et entretien du parc.",
                  "autonome", "Entretien déjà inclus. Vérifier la capacité résiduelle après maintenance."),
            poste(387, "investissement", triplet(D(6) * D("0.1")),
                  "Marchés et réception de matériels employables en autonomie.",
                  "autonome", "Identifier les lots civils séparément des moyens du 03 et des plateformes du 02."),
            poste(388, "transfert", triplet(D("0.40") * D("0.25") * D("0.80")),
                  "Base d’aide compatible et instruction des frais individuels. Différer en attente de décision.",
                  "suspendu", "Exclure les essais publics déjà payés et le concours antérieur. Commande de repli exclusive."),
            poste(390, "recettes", triplet(ir * D("0.002")),
                  "Vote sur la cotisation d’IR et simulation de rendement.",
                  "autonome", "Réconcilier avec 12. Le taux de couverture de 1,96 % remplace le taux proposé."),
        ],
    }


def dependances(vision, registre):
    entrees = []
    for condition in vision["dependances_entrantes"]:
        cible = condition["theme_cible"]
        ids = [d["id"] for d in registre if d["variante"] == vision["id"]
               and d["theme_cible"] == cible and d["condition"] == condition["condition_requise"]]
        verifier(len(ids) == int(condition["criticite"] == "bloquante"), cible)
        entrees.append({**condition, "registre": ids})
    return entrees


def compte(vision, postes, texte, registre):
    identifiant = vision["id"]
    budget = vision["impact_budgetaire_annuel_mdeur"]
    lignes = []
    for numero, nature, valeurs, condition, repli, doublon in postes:
        formule, *cellules = tableau(texte, numero)
        montants = [arrondi(x) for x in valeurs]
        verifier(montants == list(map(nombre, cellules[:3])), numero)
        lignes.append({
            "source": f"dossier.md#L{numero}", "nature": nature, "formule": formule,
            "montants": montants, "confiance": cellules[3], "condition": condition,
            "refus_du_prerequis": repli, "controle_double_compte": doublon,
            "transfert_budgetaire": None,
        })
    charges = [sum(colonne) for colonne in zip(*(p[2] for p in postes[:-1]))]
    depenses = [arrondi(x) for x in charges]
    recettes = lignes[-1]["montants"]
    solde = [arrondi(r - d) for r, d in zip(postes[-1][2], charges)]
    for nom, montants in (("depenses", depenses), ("recettes", recettes)):
        verifier(montants == [budget[f"{nom}_{borne}"] for borne in BORNES], identifiant)
    verifier(solde[1] == budget["solde_net_central"], identifiant)
    for numero, montants in zip((postes[-1][0] - 1, postes[-1][0] + 1), (depenses, solde)):
        verifier(list(map(nombre, tableau(texte, numero)[1:4])) == montants, numero)
    return {
        "id": identifiant, "nom": vision["nom"], "mecanismes": [m["nom"] for m in vision["mecanismes_concrets"]],
        "hypotheses": budget["hypothese_chiffrage"], "lignes": lignes,
        "depenses": depenses, "recettes": recettes, "solde": solde,
        "besoin_non_couvert": [-x for x in solde],
        "dependances_entrantes": dependances(vision, registre),
        "effets_de_bord_sortants": vision["effets_de_bord_sortants"],
    }

def replis(texte):
    """Substitutions à programme constant, sans les cumuler avec le principal."""
    tva = D("0.0012")
    besoin = D("0.30") + D("1411") * tva + D("0.16") * (D("37.8") - D("8362") * tva - 4)
    essais = 200 * D("0.0008")
    verifier(arrondi(besoin) == 5.796 and "5,796" in texte[328], 329)
    verifier(arrondi(essais) == nombre(tableau(texte, 388)[2]) and "200 essais" in texte[395], 396)
    return {
        "europe-ouverte": {
            "source": [259, 261, 263],
            "decision": "Revoir le ciblage et la formation. Une autre répartition du besoin UE exige un nouvel accord.",
            "solde": None,
        },
        "europe-puissance": {
            "source": [329, 420],
            "decision": "Préserver le socle national. Sous accord distinct, substituer un appel TVA à la taxe directe et retirer la charge directe hors solde.",
            "formule": "0,30 + 1 411 × 0,0012 + 16 % × (37,80 − 8 362 × 0,0012 − 4)",
            "solde": [None, -arrondi(besoin), None],
        },
        "autonomie-strategique-multipolaire": {
            "source": [349, 362, 364],
            "decision": "Sans réservation, maintenir par hypothèse les trois autres postes et la contribution. Un retrait du partenaire appelle une nouvelle instruction.",
            "formule": "Dépenses hors réservation de 1,36 / 2,72 / 4,08. Recettes inchangées sous hypothèse de vote.",
            "solde": [
                arrondi(r - d) for r, d in zip(triplet(D("263.466") * D("0.0025")), triplet(D("1.36")))
            ],
        },
        "europe-des-nations": {
            "source": [382, 394, 396],
            "decision": "Si le crédit échoue, vérifier besoin public et prix avant commande. Sinon différer. Frais privés de repli inconnus.",
            "formule": "200 × 0,0008 en fonctionnement remplacent 0,160 de transfert au centre, à majoration IR maintenue.",
            "solde": [None, arrondi(D("89.7294") * D("0.004") - D("1.60") - essais), None],
        },
    }


def produire():
    manifeste = read(SOURCE / "manifest.json")
    texte = (SOURCE / "dossier.md").read_text(encoding="utf-8").splitlines()
    registre = [d for d in read(REGISTRE)["dependances"] if d["statut"] == "active"]
    postes = lignes_catalogue()
    verifier([v["id"] for v in manifeste["variantes"]] == list(postes), "ordre des visions")
    visions = [compte(v, postes[v["id"]], texte, registre) for v in manifeste["variantes"]]
    alternatives = replis(texte)
    for position, v in enumerate(visions, 2):
        for numero, cle in ((416, "depenses"), (417, "recettes"), (418, "solde")):
            montants = tableau(texte, numero)[position - 1]
            verifier([nombre(x) for x in montants.split("/")] == v[cle], numero)
        v["hors_solde"] = tableau(texte, 419)[position - 1]
        v["repli"] = alternatives[v["id"]]
    verifier(visions[2]["repli"]["solde"] == [-0.701, -1.403, -2.104], 362)
    return {
        "theme_id": THEME,
        "sources": [(SOURCE / f).as_posix() for f in ("manifest.json", "dossier.md")] + [REGISTRE.as_posix()],
        "unite": "[Estimation ordre de grandeur] Md€ constants 2026 additionnels par an en 2032, cinq ans après 2027.",
        "bornes": list(BORNES),
        "convention": "Hypothèses internes conditionnelles. Solde français = recettes − dépenses avant couverture. Arrondi au millième après calcul.",
        "inconditionnel": "Obligations antérieures et préparatifs conservés. Surcoût 2027 et engagements irrévocables non isolés.",
        "cout_preparation": None,
        "solde_droit_constant": None,
        "solde_refus_global": None,
        "transfert_budgetaire": None,
        "visions": visions,
        "dependances_autres_themes_vers_18": [
            {k: d[k] for k in ("id", "theme_source", "variante", "condition")}
            for d in registre if d["theme_cible"] == THEME
        ],
    }


def format_montants(valeurs):
    if valeurs is None:
        return "indéterminé"
    return " / ".join("ND" if v is None else f"{v:.3f}".replace(".", ",") for v in valeurs)


def rapport(donnees):
    texte = [
        "# Comptes français des quatre visions européennes", "",
        donnees["unite"], "",
        "Le catalogue suppose les actes requis adoptés et exécutés. Chaque colonne combine ses propres volumes et taux. "
        "Les montants relèvent des hypothèses internes du thème 18, à faible confiance. "
        "Les lignes 212–216 et 230 du dossier fixent le périmètre et les assiettes. "
        "Après la préparation de 2027, les volumes progressent par cinquièmes de 2028 à 2032. "
        "Les équipements, la dette et les droits pluriannuels suivent leurs cohortes.", "",
        "Le solde français soustrait les dépenses des recettes avant couverture du besoin résiduel. "
        "Le thème 12 doit instruire cette couverture. Le coût des intérêts français éventuels reste inconnu. "
        "R1 interdit ici toute attribution à un autre projet. Chaque ligne garde un montant transférable indéterminé.", "",
        "À droit constant, les obligations existantes et la préparation subsistent. "
        "Leur coût additionnel reste inconnu. En cas de refus, une ligne autonome peut être instruite séparément, "
        "sous réserve de ses propres crédits et actes. Une ligne suspendue attend la réalisation de sa condition. "
        "Un droit ouvert ou un engagement signé doit être examiné à part. Aucun solde global de refus ne peut être déduit.", "",
    ]
    for v in donnees["visions"]:
        texte.extend([f"## {v['nom']}", "",
                      "| Ligne du dossier et hypothèse | Min / central / max | Après refus du préalable |",
                      "|---|---:|---|"])
        for ligne in v["lignes"]:
            numero = ligne["source"].split("#L")[1]
            texte.append(f"| [L{numero}](../../../../../{SOURCE.as_posix()}/dossier.md#L{numero}) · {ligne['formule']} "
                         f"| {format_montants(ligne['montants'])} | {ligne['refus_du_prerequis']} · {ligne['condition']} |")
        for cle, nom in (("depenses", "Dépenses"), ("recettes", "Recettes"), ("solde", "Solde net")):
            texte.append(f"| **{nom}** | **{format_montants(v[cle])}** | |")
        autre = v["repli"]
        texte.extend(["", f"Hors solde · {v['hors_solde']}.", "",
                      f"{autre['decision']} " + (autre["formule"] + " " if "formule" in autre else "") +
                      f"Solde du repli en min / central / max · {format_montants(autre['solde'])}. "
                      f"Lignes {', '.join(map(str, autre['source']))}.", ""])
        entrees = [d["theme_cible"] + " " + "".join(d["registre"]) for d in v["dependances_entrantes"]]
        sorties = dict.fromkeys(d["theme_affecte"] for d in v["effets_de_bord_sortants"])
        texte.extend([f"Prérequis · {', '.join(e.strip() for e in entrees)}.", "",
                      f"Effets sortants · {', '.join(sorties)}.", ""])
    texte.extend([
        "## Contrôles de périmètre", "",
        "Les trois sommes de chaque vision correspondent aux tableaux définitifs, aux lignes 416–418 et aux champs "
        "du manifeste aux bornes disponibles. Le tableau initial des lignes 220–228 est antérieur à la révision. "
        "Le registre JSON reprend les contrôles par poste, les conditions des dépendances bloquantes, "
        "les autres prérequis, les effets sortants et les demandes adressées au thème 18 par les autres thèmes.", "",
        "Le calcul européen des lignes 283–315 donne au centre 24 d’actifs, 60 × 0,225 de fonctionnement et "
        "10 × 3 % d’intérêts, soit 37,80. L’appel résiduel déduit 10,0344 de taxe directe et 4 d’émission nette. "
        "La charge sur les achats français figure hors solde. Les remboursements du principal dès 2033 "
        "relèvent de la trésorerie. La ligne 329 précise le remplacement exclusif de la ressource.", "",
        "Les bases nationales retenues sont 92,6 × 1,02 × 0,95 pour la cotisation d’IR et 287 × 1,02 × 0,90 "
        "pour les bénéfices. La microsimulation reste requise. Une prolongation des droits à deux ans "
        "porterait la dépense stabilisée d’Europe ouverte à 3,60 (ligne 259). La maintenance du parc national "
        "pourrait porter celle d’Europe des nations à 1,94 si les autres charges absorbent toute l’enveloppe "
        "(ligne 398). Ces sensibilités s’examinent séparément.", "",
        "Rejeu en lecture seule depuis la racine avec `uv run --no-sync python -m scripts.v31_comptes --check`.",
    ])
    return "\n".join(texte)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Comparer les deux pièces sans les écrire.")
    args = parser.parse_args()
    donnees = produire()
    for nom, contenu in (("comptes.json", donnees), ("comptes.md", rapport(donnees))):
        chemin = DEST / nom
        if args.check:
            rendu = contenu if isinstance(contenu, str) else json.dumps(contenu, ensure_ascii=False, indent=2)
            verifier(chemin.read_text(encoding="utf-8") == rendu.strip() + "\n", chemin)
        else:
            put(chemin, contenu)
    nombre_lignes = sum(len(v["lignes"]) for v in donnees["visions"])
    print(f"R1 · 4 visions, {nombre_lignes} lignes, 12 soldes réconciliés.")


if __name__ == "__main__":
    main()
