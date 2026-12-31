"""Reconstitution hors site des couples retenus et de leurs échéances, en lecture seule."""

import hashlib
import json
import re
import unicodedata
from collections import Counter
from decimal import Decimal
from pathlib import Path


RACINE = Path(__file__).resolve().parents[3]
POSTES = ("fonctionnement", "investissement", "transferts")
ANS = list(range(2028, 2033))
CRITIQUES = {
    "P1": "D006 D013 D030 D038 D050 D075 D108",
    "P2": "D001 D008 D009 D017 D028 D048 D110",
    "P3": "D004 D005 D025 D041 D052 D073 D074",
    "P4": "D007 D015 D036 D037 D054 D077 D100",
}


def lire(nom):
    return json.loads((RACINE / nom).read_text(encoding="utf-8-sig"), parse_float=Decimal)


def exiger(test, message):
    if not test:
        raise ValueError(f"Dépendances · {message}")


def indexer(lignes, cle):
    index = {x[cle]: x for x in lignes}
    exiger(len(index) == len(lignes), f"doublon sur {cle}")
    return index


def catalogue():
    """Recalcul de la clé R6 depuis les seuls manifestes de la taxonomie."""
    themes = indexer(lire("themes/taxonomy.json")["themes"], "id")
    variantes = {}
    entrees = {}
    for theme in themes:
        contenu = lire(f"themes/{theme}/manifest.json")
        exiger(contenu["theme_id"] == theme, theme)
        for v in contenu["variantes"]:
            vid = v["id"]
            exiger(vid not in variantes, vid)
            variantes[vid] = theme
            for d in v["dependances_entrantes"]:
                if d["criticite"] != "bloquante":
                    continue
                cible = d["theme_cible"]
                exiger(cible in themes and cible != theme, vid)
                texte = d["condition_requise"]
                normalise = unicodedata.normalize("NFKD", " ".join(texte.lower().split()))
                base = "".join(c for c in normalise if not unicodedata.combining(c))
                suffixe = d.get("dep_id") or hashlib.sha256(base.encode()).hexdigest()[:12]
                cle = f"{vid}::{cible}::{suffixe}"
                exiger(cle not in entrees, cle)
                entrees[cle] = (theme, vid, cible, texte, d.get("dep_id"))
    exiger(len(themes) == 18 and len(variantes) == 72, "périmètre du socle")
    return variantes, entrees


def verifier_matrice(variantes, entrees, matrice):
    registre = lire("synthese/registre-dependances.json")
    deps = indexer(registre["dependances"], "id")
    regles = indexer(matrice["dependances_bloquantes"], "id")
    exiger(registre["mode"] == "append_only" and registre["next_id"] == 114
           and registre["frozen_baseline_max_id"] == "D113", "borne du registre")
    exiger(deps.keys() == regles.keys() == {f"D{i:03}" for i in range(1, 114)}, "registre ou matrice")
    exiger(indexer(list(deps.values()), "cle_metier").keys() == entrees.keys(), "clés métier")
    classes = Counter()
    for ident, d in deps.items():
        ligne = regles[ident]
        champs = ("theme_source", "variante", "theme_cible", "condition", "dep_id")
        exiger(d["statut"] == "active" and not d["remplacee_par"] and d["motif_tombstone"] is None
               and tuple(d[k] for k in champs) == entrees[d["cle_metier"]], ident)
        cibles = {v for v, t in variantes.items() if t == d["theme_cible"]}
        partition = [v for k in ("compatibles", "sous_conditions", "incompatibles") for v in ligne[k]]
        exiger(Counter(partition) == Counter(cibles), f"{ident} · partition")
        exiger(all(ligne[k].strip() for k in ("justification", "avant_execution", "si_echec")), ident)
        classes.update({k: len(ligne[k]) for k in ("compatibles", "sous_conditions", "incompatibles")})
    exiger(classes == {"compatibles": 8, "sous_conditions": 444, "incompatibles": 0}, "452 cibles")
    for nature, taille in (("conflits", 16), ("synergies", 17)):
        exiger(len(matrice[nature]) == taille, nature)
        vus = set()
        for lien in matrice[nature]:
            paire = frozenset((lien["variante_a"], lien["variante_b"]))
            exiger(paire not in vus and lien["theme_a"] != lien["theme_b"] and all(
                variantes[lien["variante_" + cote]] == lien["theme_" + cote] for cote in "ab"
            ), nature)
            vus.add(paire)
    exiger(len(indexer(matrice["goulots_ressources"], "ressource")) == 11, "goulots")
    ecarts = {}
    for g in matrice["goulots_ressources"]:
        domaines = {variantes[v] for v in g["variantes_concernees"]}
        declares = set(g["themes_en_competition"])
        exiger(domaines <= declares, g["ressource"])
        if domaines != declares:
            ecarts[g["ressource"]] = sorted(declares - domaines)
    exiger(ecarts == {"Puissance électrique locale disponible en pointe": ["01-energie-climat"]},
           "thèmes de goulot sans variante à réexaminer")
    return deps, regles, ecarts


def conditions(programme, code, choix, deps, regles, priorites):
    attendues = {}
    compatibles = []
    par_source = {}
    for ident, d in sorted(deps.items()):
        if choix[d["theme_source"]]["variante_id"] != d["variante"]:
            continue
        cible = choix[d["theme_cible"]]["variante_id"]
        ligne = regles[ident]
        par_source.setdefault(d["variante"], []).append(ident)
        if cible in ligne["compatibles"]:
            compatibles.append(ident)
            continue
        exiger(cible in ligne["sous_conditions"], f"{code} · {ident} incompatible")
        rang = priorites[ident]
        exiger(rang["criticite"] in ("critique_an1", "structurelle_an2_3", "accompagnement"), ident)
        if rang["criticite"] == "critique_an1":
            exiger(rang["intitule"].strip() and rang["motif_priorite"].strip(), ident)
        attendues[ident] = {
            "id": ident, "variante": d["variante"], "variante_cible": cible,
            "condition": d["condition"], "avant_execution": ligne["avant_execution"],
            "si_echec": ligne["si_echec"], **rang,
        }
    recues = indexer(programme["conditions_suspensives"], "id")
    exiger(recues.keys() == attendues.keys(), code + " · conditions")
    for ident, attendue in attendues.items():
        exiger(recues[ident] == attendue, f"{code} · {ident} · contenu ou repli")
    for ligne in choix.values():
        mentions = re.sub(r"D(\d{3}) à D(\d{3})", lambda m: " ".join(
            f"D{i:03}" for i in range(int(m[1]), int(m[2]) + 1)), ligne["ajustement"])
        exiger(set(re.findall(r"D\d{3}", mentions)) == set(par_source.get(ligne["variante_id"], [])),
               f"{code} · ajustement {ligne['theme_id']}")
    critiques = [k for k, g in attendues.items() if g["criticite"] == "critique_an1"]
    exiger(critiques == CRITIQUES[code].split(), code + " · priorités")
    return attendues, compatibles, critiques


def echeancier(p, code, choix, params, critiques, deps):
    simulation = p["simulation"]
    exiger([x["an"] for x in p["calendrier"]] == list(range(1, 6)), code + " · calendrier")
    exiger([x["annee"] for x in simulation["comptes_sectoriels"]] == ANS, code + " · comptes")
    exiger([x["annee"] for x in simulation["chemins"]["central"]] == [2027, *ANS], code + " · origine")
    lignes = {code + "-" + k[:2]: c for k, c in choix.items()}
    depenses = params["depenses_civiles"]
    for cle, c in lignes.items():
        ligne = depenses[cle]
        exiger(ligne["variante"] == c["variante_id"] and ligne["calcul"].strip(), cle)
        for poste in POSTES:
            profil = ligne[poste]
            exclus = ligne["hors_demande"].get(poste, [0] * 5)
            exiger(len(profil) == len(exclus) == 5 and all(0 <= h <= b for h, b in zip(exclus, profil)),
                   f"{cle} · {poste}")
    ressources = {(x["cle"], x["nom"]): x for x in simulation["ressources"] if x["cle"] in lignes}
    hors_choix = {x["cle"] for x in simulation["ressources"] if x["cle"] not in lignes}
    exiger(hors_choix == {code + "-" + k for k in ("CSG", "TVA", "RET")}, code + " · ressources nationales")
    assiettes = [x for x in params["assiettes"] if x["cle"].startswith(code + "-")]
    exiger(len(ressources) == len(assiettes) == len(simulation["ressources"]) - 3, code + " · assiettes")
    sans_priorite = set()
    for x in assiettes:
        cle = x["cle"]
        flux = ressources.pop((cle, x["nom"]))
        exiger(flux["condition"] == x["condition"] == lignes[cle]["ajustement"]
               and flux["nature"] == x["nature"], cle + " · condition ou nature")
        exiger(len(x["profil"]) == 5 and x["profil"][-1] == 1 and min(x["profil"]) >= 0, cle)
        for borne, montant in zip(("statique", "min", "net", "max"), (x["manifeste"], *x["bornes"]), strict=True):
            exiger(flux[borne] == [round(montant * t, 8) for t in x["profil"]], cle + " · " + borne)
        if flux["net"][0] and all(deps[i]["variante"] != lignes[cle]["variante_id"] for i in critiques):
            sans_priorite.add(cle)
    return sorted(sans_priorite)


def interactions(matrice, selection):
    resultat = {}
    for type_lien in ("conflits", "synergies"):
        couples = []
        for ligne in matrice[type_lien]:
            if {ligne["variante_a"], ligne["variante_b"]} <= selection:
                exiger(ligne.get("severite") != "bloquant", ligne["explication"])
                couples.append(ligne["theme_a"][:2] + "/" + ligne["theme_b"][:2])
        resultat[type_lien] = couples
    resultat["goulots"] = [g["ressource"] for g in matrice["goulots_ressources"]
                            if len(selection.intersection(g["variantes_concernees"])) >= 2]
    return resultat


def comparer(params, p, theme, depenses, recettes):
    """Solde direct cumulé du poste, sans intérêt ni retour macro."""
    cle = p["simulation"]["code"] + "-" + theme
    ligne = params["depenses_civiles"][cle]
    d = sum(sum(ligne[poste]) for poste in POSTES)
    r = sum(sum(x["net"]) for x in p["simulation"]["ressources"] if x["cle"] == cle)
    return {
        "depenses_simulation": float(d), "recettes_simulation": float(r),
        "depenses_dossier": float(depenses), "recettes_dossier": float(recettes),
        "ecart_besoin": float((d - r) - (depenses - recettes)),
    }


def rapprochement_13(params, programmes):
    """Cumul sectoriel du tableau sur six exercices, hors année préparatoire."""
    dossier = (RACINE / "themes/13-agriculture-alimentation/dossier.md").read_text(encoding="utf-8")
    tableau = dossier.split("**Phasage sur six exercices.", 1)[1].split("\n\n", 2)[1]
    lignes = [ligne.split("|") for ligne in tableau.splitlines() if ligne.startswith("| V")]
    bilan = {}
    for code, variante in zip(CRITIQUES, ("V4", "V1", "V2, même vision", "V3"), strict=True):
        ligne, = [l for l in lignes if l[1].strip().startswith(variante)]
        d, r, besoin = [Decimal(x.strip().replace(",", ".")) for x in ligne[2:5]]
        exiger(d - r == besoin, variante + " · tableau agricole")
        bilan[code] = comparer(params, programmes[code], "13", d, r)
    return bilan


def rapprochement_11(params, programmes):
    """Les cinq exercices du dossier sont décalés d'un an par rapport à la simulation."""
    dossier = (RACINE / "themes/11-drogues-addictions/dossier.md").read_text(encoding="utf-8")
    tableau = dossier.split("#### Échéancier de financement par administration", 1)[1]
    extrait = tableau.split("**Construction des annuités.", 1)[0]
    exiger("2027, 2028, 2029, 2030 et 2031" in extrait, "origine des annuités 11")
    lignes = [ligne.split("|") for ligne in extrait.splitlines() if ligne.startswith("| V")]
    bilan = {}
    for code, variante in zip(CRITIQUES, ("V3", "V1", "V2", "V4"), strict=True):
        ligne, = [l for l in lignes if l[1].strip() == variante]
        colonnes = [[int(v) for v in cellule.replace("−", "-").split("/")] for cellule in ligne[2:8]]
        exiger(all(len(c) == 5 for c in colonnes), code + " · annuités 11")
        d = sum(map(sum, colonnes[:3]))
        r = sum(map(sum, colonnes[3:5]))
        exiger(abs(r - d - sum(colonnes[5])) <= 5, code + " · arrondis 11")
        bilan[code] = comparer(params, programmes[code], "11", Decimal(d) / 1000, Decimal(r) / 1000)
        # Dates communes strictes, sans prolonger ni avancer les recettes du dossier.
        cle = code + "-11"
        civil = params["depenses_civiles"][cle]
        ressources = [x["net"] for x in programmes[code]["simulation"]["ressources"] if x["cle"] == cle]
        ecarts = []
        for j in range(4):
            besoin = sum(civil[k][j] for k in POSTES) - sum(s[j] for s in ressources)
            autre = sum(s[j+1] for s in colonnes[:3]) - sum(s[j+1] for s in colonnes[3:5])
            ecarts.append(besoin - Decimal(autre) / 1000)
        bilan[code]["ecarts_2028_2031"] = [float(x) for x in ecarts]
        bilan[code]["cumul_ecarts_2028_2031"] = float(sum(ecarts))
    return bilan


def replis(params, programmes):
    """Vérifier la base des reports, les montants repris et les reliquats disponibles."""
    depenses = params["depenses_civiles"]
    resultats = {}
    for code, p in programmes.items():
        plan = params["replis_complementaires"]["programmes"][code]
        report = plan["report"][:5]
        poste = "transferts" if code == "P4" else "investissement"
        base = depenses[report][poste][1]
        exiger(plan["base_report"] == base and plan["stress"]["annee"] == 2029
               and plan["stress"]["gain_direct"] == base / 2
               and plan["rattrapage"]["annee"] == 2030
               and plan["rattrapage"]["gain_direct"] == -base / 2, code + " · report")
        leviers = params["arbitrages_complementaires"]["programmes"][code]["leviers"]
        exiger([x["annee"] for x in leviers] == ANS, code + " · leviers")
        if code == "P2":
            perte, = [x["net"] for x in p["simulation"]["ressources"]
                      if x["cle"] == "P2-02" and x["nature"] == "perte"]
            exiger([x["reprise"] for x in leviers] == [-v for v in perte], "P2 · reprise")
        decision = plan["decision"][:5]
        if code == "P3":
            plafond = 11 - leviers[-1]["reprise"]
        else:
            poste = "investissement" if code == "P2" else "transferts"
            plafond = depenses[decision][poste][-1] / 2
        exiger(plan["plafond"] == plafond and [x["annee"] for x in plan["suite"]] == list(range(2033, 2038))
               and [x["gain_direct"] for x in plan["suite"]] == [plafond * i / 5 for i in range(1, 6)],
               code + " · suite")
        resultats[code] = {"report": report, "gain_2029": float(base / 2),
                           "decision": decision, "plafond_2037": float(plafond)}
    return resultats


def verifier():
    variantes, entrees = catalogue()
    matrice = lire("synthese/matrice-dependances.json")
    deps, regles, ecarts = verifier_matrice(variantes, entrees, matrice)
    modele = lire("synthese/modele-macro.json")
    params = modele["simulation"]
    programmes = lire("synthese/scenarios-globaux.json")["programmes"]
    par_code = {params["baremes"][p["id"]]["code"]: p for p in programmes}
    exiger(len(programmes) == 4 and par_code.keys() == CRITIQUES.keys(), "programmes")
    exiger(len(params["depenses_civiles"]) == 72 and len(params["assiettes"]) == 58, "échéanciers")
    bilan = {}
    tous = []
    for code, p in sorted(par_code.items()):
        choix = indexer(p["choix"], "theme_id")
        selection = {c["variante_id"] for c in choix.values()}
        exiger(len(choix) == 18 and p["simulation"]["code"] == code, code)
        exiger(all(variantes[c["variante_id"]] == k for k, c in choix.items()), code + " · choix")
        tous.extend(selection)
        attendues, compatibles, critiques = conditions(p, code, choix, deps, regles, params["priorites"])
        corrections = [x["id"] for x in modele["corrections"] if set(x["variantes_requises"]) <= selection]
        exiger(corrections == p["corrections_appliquees"] and not any(k.startswith("DC") for k in corrections),
               code + " · corrections")
        sujets = {deps[i]["variante"] for i in critiques}
        bilan[code] = {
            "compatibles": compatibles, "conditions": len(attendues), "critiques_an1": critiques,
            "repartition": dict(Counter(g["criticite"] for g in attendues.values())),
            "themes_critiques": sorted(variantes[v][:2] for v in sujets),
            "corrections": corrections, **interactions(matrice, selection),
            "flux_2028_sans_priorite_an1": echeancier(p, code, choix, params, critiques, deps),
        }
    exiger(Counter(tous) == Counter(variantes.keys()), "couverture effective des 72 variantes")
    suspendues = [g["id"] for p in programmes for g in p["conditions_suspensives"]]
    exiger(Counter(suspendues) == Counter(params["priorites"].keys()) and len(suspendues) == 109, "priorités")
    nombre_critiques = sum(len(x["critiques_an1"]) for x in bilan.values())
    nombre_choix = sum(len(x["themes_critiques"]) for x in bilan.values())
    exiger(nombre_choix == 24, "choix distincts à contrôler dès 2028")
    return {"registre": len(deps), "conditions": len(suspendues), "critiques_an1": nombre_critiques,
            "choix_critiques_an1": nombre_choix,
            "programmes": bilan, "goulot_sans_variante": ecarts, "replis": replis(params, par_code),
            "echeanciers_13": rapprochement_13(params, par_code),
            "echeanciers_11": rapprochement_11(params, par_code)}


if __name__ == "__main__":
    print(json.dumps(verifier(), ensure_ascii=False, indent=2))
