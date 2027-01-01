"""Diagnostic annuel de pièces internes. Aucun appel de simulation ou de publication."""
import argparse
from collections import Counter
import csv
from decimal import Decimal as D
import io
import json
from pathlib import Path
import subprocess

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
YEARS = range(2028, 2033)
POSTS = ("fonctionnement", "investissement", "transferts")
SEC = {"P2-02": "SEC01", "P2-05": "SEC02", "P3-05": "SEC03",
       "P4-05": "SEC04", "P4-17": "SEC05"}
# Repères des tableaux et de leurs exceptions, par rang sectoriel et non par programme.
SOURCES = {
    1: "153", 2: ("249-259", "294-326", "372-404", "439-479"),
    3: "194-200,339-352", 4: "147-154,241,279-309",
    5: ("163-173", "197-225", "241-268", "284-315"),
    6: "164-174", 7: "134,197-202,268-279,314-319,380-386", 8: "165-177",
    9: "167-176", 10: "159-168", 11: "323-330,464-478", 12: "221-230",
    13: "156-164,261,320-326", 14: "184-192,216-227", 15: "164-173",
    16: "174-186", 17: "172-181", 18: "230,281-288,319-326,422-431"
}
LIMITS = {
    "P3-02": "Pôles et ateliers datés, dépollution, consortiums et redevances sans série complète.",
    "P1-02": "Surcoûts des marchés datés, garanties et crédit vert sans compte annuel complet.",
    "P4-02": "Soutiens des sites par cohorte, ensemble des contrats et ressources non ventilé.",
    "P1-05": "Offices et cohortes partielles. Au point 2031 retirer 0,018 d’intérêts du dossier.",
    "P3-05": "Entrées Jeanbrun 2029–31, sans série consolidée des autres aides et ressources.",
    "P4-05": "DMTO conditionnels dès 2029, sans série consolidée de réemploi et plus-values.",
    "P1-14": "Lots datés, sans série complète des autres conventions, équipes et recettes."
}
ADAPT = {
    "P1-03": "Accords puis contributions mutualisées à partir de 2030.",
    "P4-03": "Appelés à partir de 2030. Contrôler le nombre d’anciens rappelables en 2032.",
    "P1-08": "Migration des prestations et assiettes liée au même calendrier.",
    "P2-13": "Déclaration à blanc puis première perception et aides en 2030.",
    "P1-16": "Révision supposée effective en 2030. Vérifier la charge du scrutin unique.",
    "P4-16": "Transferts après autorisation en 2030, pactes du dossier dès 2029.",
    "P1-18": "Appel mutualisé après autorisation en 2030. Reconstituer le parc réellement livré."
}


def check(condition, message):
    if not condition:
        raise ValueError(message)


def read(path):
    return json.loads((ROOT / path).read_bytes(), parse_float=D)


def archive(ref):
    data = subprocess.check_output(["git", "show", ref + ":synthese/modele-macro.json"], cwd=ROOT)
    return json.loads(data, parse_float=D)["simulation"]


def number(cell):
    return D(cell.strip().strip("*").replace(",", ".").replace("−", "-"))


def cells(lines, n):
    return lines[n - 1].strip("|").split("|")


def sector(i, v, dep, rec, lines):
    """Année -> (dépenses, ressources, besoin). Pas de ventilation déduite d'un solde."""
    result = {}

    def add(year, d=None, r=None, *, net=None):
        result[year] = (d, r, d - r if net is None else net)

    if i == 11:
        columns = [[number(x) / 1000 for x in field.split("/")]
                   for field in cells(lines, 467 + v)[1:]]
        for year, (state, social, local, tax, health, balance) in enumerate(zip(*columns, strict=True), 2027):
            add(year, state + social + local, tax + health)
            check(result[year][2] == -balance, "Solde consolidé 11")
        return result

    if i == 5 and v == 1:
        for year in range(2027, 2032):
            row = cells(lines, 167 + year - 2027)
            check(int(row[0]) == year, "05 calendrier")
            add(year, number(row[5]), number(row[9]))
        return result

    for j, year in enumerate(YEARS):
        p = D(j + 1) / 5
        if i in (1, 3, 8, 14, 15, 18):
            d, r = dep * p, rec * p
            if i == 3 and v == 4:
                d = (dep - D(".12")) * p + D([0, 60, 180, 360, 600][j]) / 5000
            elif i == 14 and v == 1:
                if year < 2032:
                    continue
            elif i == 15:
                d = number(cells(lines, 167 + v)[2+j])
                check(d == dep*p, "15 dépenses")
            elif i == 18:
                if v == 2:
                    investment, running, loan, interest = (
                        number(cells(lines, n)[2+j]) for n in (283, 285, 286, 288))
                    d = D(".30")*p + D(".16")*(investment + running + interest - D("10.0344")*p - loan)
                else:
                    r = {1: D(".897294"), 3: D("1.31733"), 4: D(".3589176")}[v] * p
            add(year, d, r)
        elif i == 2:
            if v == 1:
                row = cells(lines, 253 + j)
                add(year, number(row[3]), number(row[7]))
                check(result[year][2] == -number(row[8]), "02 solde")
            elif year == 2032:
                add(year, dep, rec)
        elif i == 4:
            add(year, net=-number(cells(lines, 150 + v)[1+j]))
        elif i == 5:
            if year == 2031:
                add(year, dep - (D(".018") if v == 2 else 0), rec)
        elif i == 6:
            add(year, net=-number(cells(lines, [168, 169, 170, 172][v-1])[2+j]))
        elif i == 7:
            operation = number([".0075", ".0225", ".005", "0"][v-1])
            ramp = number([".30", ".60", "1", "1", "1"][j])
            stock = number([".1", ".4", "1", "2", "3"][j])
            add(year, (dep - 3*operation)*ramp + stock*operation, rec)
        elif i in (9, 10, 16, 17):
            index = {9: 170+v, 10: 162+v, 16: [178, 179, 181, 182][v-1], 17: 175+v}[i]
            value = number(cells(lines, index)[2+j])
            if i == 17:
                add(year, net=value)
            else:
                check(rec == 0, "Ressource nouvelle à instruire")
                add(year, value, rec)
        elif i == 12:
            if v == 1:
                gross, cost = map(number, cells(lines, 225)[2+j].split("−"))
                add(year, cost, gross)
            else:
                add(year, net=-number(cells(lines, 224 + v)[2+j]))
        elif i == 13:
            tax = D(j) / 4
            d, r = dep*p, rec*tax
            if v == 2:
                r = D(".0216")*tax + D([0, 4000, 12000, 24000, 40000][j])*150 / 10**9
            elif v == 4:
                d = D(".83")*p + D(".20")*min(2*p, 1)
                r = D(".225")*p + D(".10")*tax
            add(year, d, r)
        else:
            raise ValueError(i)
    return result


def civil(params, key, year):
    j = year - 2028
    row = params["depenses_civiles"][key]
    costs = [row[field][j] for field in POSTS]
    # Même précision que les sorties publiées. Certains rapports comme 5/12
    # sont stockés sous forme de décimales finies dans les profils.
    resources = [
        round(sum(x["profil"][j]*x["manifeste"] for x in params["assiettes"]
                  if x["cle"] == key and x["nature"] == field), 8)
        for field in ("recette", "perte", "economie")
    ]
    return costs, resources


def outside_2027(i, v, doc, lines, budget):
    """Besoin sectoriel hors comparaison, seulement si le dossier le donne ou le détermine."""
    if 2027 in doc:
        return doc[2027][2]
    if i == 6:
        return -number(cells(lines, [168, 169, 170, 172][v-1])[1])
    if i == 7:
        operation = number([".0075", ".0225", ".005", "0"][v-1])
        return (budget["depenses_central"] - 3*operation)/10
    if i == 13:
        return D(".010")
    if i == 14 and v != 1:
        return -D(budget["solde_net_central"])/10
    if i == 15:
        return number(cells(lines, 167+v)[1])
    if i == 16:
        return number(cells(lines, [178, 179, 181, 182][v-1])[1])
    if i in (3, 9, 10, 12, 17):
        return D(0)
    return None


def ledger():
    params = read("synthese/modele-macro.json")["simulation"]
    old = archive("897c05f")
    revision = archive("0d7b04e")
    programs = read("synthese/scenarios-globaux.json")["programmes"]
    choices = {(c["theme_id"], c["variante_id"]): (p["simulation"]["code"], c)
               for p in programs for c in p["choix"]}
    details, totals, origins = [], [], []
    for theme in read("themes/taxonomy.json")["themes"]:
        tid = theme["id"]
        i = int(tid[:2])
        folder = ROOT / "themes" / tid
        lines = (folder/"dossier.md").read_text(encoding="utf8").splitlines()
        for v, variant in enumerate(read(folder/"manifest.json")["variantes"], 1):
            vid = variant["id"]
            code, choice = choices[tid, vid]
            key = code + "-" + tid[:2]
            profile = params["depenses_civiles"][key]
            check(profile["variante"] == vid, key)
            budget = variant["impact_budgetaire_annuel_mdeur"]
            doc = sector(i, v, D(budget["depenses_central"]), D(budget["recettes_central"]), lines)
            common = sorted(set(doc).intersection(YEARS))
            check(len(common) == (1 if key in LIMITS else 4 if 2027 in doc else 5), key)
            source = SOURCES[i] if isinstance(SOURCES[i], str) else SOURCES[i][v-1]
            header = dict(cle=key, theme=tid, variante=vid, rang=v, lignes_dossier=source,
                          correction_incluse=SEC.get(key, "aucune"), unite="Md€ constants 2026")
            diffs, need, model = [], [], []
            for year in YEARS:
                costs, resources = civil(params, key, year)
                d, r = sum(costs), sum(resources)
                net = d-r
                ds, rs, b = doc.get(year, (None, None, None))
                delta = net-b if b is not None else None
                if delta is not None:
                    diffs.append(delta)
                    need.append(b)
                    model.append(net)
                details.append(dict(**header, annee=year, F=costs[0], I=costs[1], T=costs[2],
                                    recettes=resources[0], pertes_signees=resources[1], economies=resources[2],
                                    besoin_civil=net, D_dossier=ds, R_et_economies_dossier=rs,
                                    besoin_dossier=b, ecart=delta,
                                    delta_D=d-ds if ds is not None else None,
                                    delta_ressources=r-rs if rs is not None else None))
                if i in (11, 13):
                    check(old["depenses_civiles"][key]["variante"] == vid, key)
                    prior_d, prior_r = civil(old, key, year)
                    od, ore = sum(prior_d), sum(prior_r)
                    end_d, end_r = civil(old, key, 2032)
                    check((od*5, ore*5) == (sum(end_d)*(year-2027), sum(end_r)*(year-2027)),
                          "Profil antérieur non proportionnel " + key)
                    check(civil(revision, key, year) == (costs, resources), "Profil 0d7b04e " + key)
                    origins.append(dict(cle=key, annee=year, D_897c05f=od, R_897c05f=ore,
                                        delta_D_depuis_897c05f=d-od, delta_R_depuis_897c05f=r-ore,
                                        ancien_moins_dossier=od-ore-b if b is not None else None,
                                        actuel_moins_ancien=net-od+ore, actuel_moins_dossier=delta))
            amount = sum(diffs)
            if key in LIMITS:
                sign, kind = "indéterminé", "point isolé"
            elif key in ("P1-04", "P2-04"):
                check(all(abs(x) <= D(".0005") for x in diffs), key)
                check(abs(sum(model)-D("2.042" if key=="P1-04" else ".272")) <= D(".0005"), key)
                sign, kind = "arrondi", "compatible à la précision publiée"
            elif not any(diffs):
                sign, kind = "nul", "identité du besoin"
            else:
                sign = "moindre" if amount < 0 else "supérieur" if amount > 0 else "nul"
                kind = "adaptation explicite, pont à justifier" if key in ADAPT else "écart non réconcilié"
            totals.append(dict(**header, exercices="–".join(map(str, [common[0], common[-1]]))
                               if len(common)>1 else str(common[0]), nombre=len(common),
                               statut=kind, sens_cumul=sign, besoin_dossier=sum(need),
                               besoin_civil=sum(model), ecart_commun=amount,
                               dossier_2027_hors_fenetre=outside_2027(i, v, doc, lines, budget),
                               civil_2032_hors_fenetre=net if 2027 in doc else None,
                               motif=LIMITS.get(key, ADAPT.get(key, "Voir le profil et la notice du thème.")),
                               profil_civil=profile["calcul"], ajustement=choice["ajustement"]))
    check(len(choices)==len(totals)==len({t["cle"] for t in totals})==72, "Couverture")
    check(len(details)==360 and len(origins)==40, "Exercices")
    for p in programs:
        for row in p["simulation"]["chemins"]["central"][1:]:
            net = sum(x["besoin_civil"] for x in details
                      if x["annee"]==row["annee"] and x["cle"].startswith(p["simulation"]["code"]))
            check(abs(net + row["marge_directe"]) < D(".000002"), "Pont annuel")
    return totals, details, origins


def render(rows):
    out = io.StringIO(newline="")
    writer = csv.DictWriter(out, list(rows[0]), lineterminator="\n")
    writer.writeheader()
    for row in sorted(rows, key=lambda x: (x["cle"][3:], x["cle"], x.get("annee", 0))):
        writer.writerow({k: format(v.normalize() or D(0), "f") if isinstance(v, D) else v
                         for k, v in row.items()})
    return out.getvalue()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--generer", action="store_true")
    options = parser.parse_args()
    outputs = ledger()
    for name, rows in zip(("choix", "annuites", "origine"), outputs, strict=True):
        target = HERE / (name+".csv")
        data = render(rows)
        if options.generer:
            temp = target.with_suffix(".tmp")
            temp.write_text(data, encoding="utf8", newline="")
            check(temp.read_text(encoding="utf8")==data and
                  len(list(csv.DictReader(io.StringIO(data))))==len(rows), name)
            temp.replace(target)
        check(target.read_text(encoding="utf8")==data, name)
    print(Counter(x["sens_cumul"] for x in outputs[0]))


if __name__ == "__main__":
    main()
