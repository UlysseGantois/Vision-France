"""Assembler les avis isolés des jurés sans réévaluer les réponses."""

import json
from collections import Counter
from statistics import mean

import passage_budgetaire as bridge
from audit_deterministe import (DETERMINISTIC, OUT, REVIEWED, ROOT, SNAPSHOT, SYNTHESIS_FILES, THEME_FILES,
                                fingerprints, resource, summary, synthesis, synthesis_sources)
from audit_manifests import read_json, atomic_write, encode_json, invalid_number, unique_keys

BEFORE_MACRO = f"{SNAPSHOT}/financement-4caaa7a.json"
AXES = (
    "rigueur_empirique", "differenciation_variantes", "transposabilite_france",
    "integration_avocat_du_diable", "credibilite_chiffrage",
)
VERDICTS = {"SOLID": "Solide", "A_RENFORCER": "À renforcer", "A_REFAIRE": "À refaire"}
PROFILE = ("gpt-6.3-astra", "xhigh")
GROUPS = {
    "ok": "Réponse 2xx ou redirection 3xx",
    "acces_bloque": "Accès limité (401, 403, 429)",
    "morts": "Introuvables (404, 410) ou DNS",
    "autres": "Autres erreurs ou contrôles sans réponse",
}


def link_review(links, results, http):
    """Calcul sur les ressources distinctes, y compris les échecs hors HTTP."""
    counts, codes, broken = Counter(), Counter(), []
    for url in sorted({resource(link) for link in links}):
        result = results[url]
        status = result["statut"]
        if "http" in result:
            codes[str(result["http"])] += 1
        if status in ("2xx", "3xx"):
            group = "ok"
        elif status == "acces_bloque":
            group = "acces_bloque"
        elif status in ("introuvable", "dns"):
            group = "morts"
            broken.append({"url": url, "motif": str(result.get("http", "DNS"))})
        else:
            group = "autres"
        counts[group] += 1
    return {
        "codes_http": dict(sorted(codes.items())),
        "repartition": {k: {"nombre": counts[k],
                             "taux": counts[k] / http["total"] if http["taux"] is not None else None}
                        for k in GROUPS},
        "urls_mortes": broken,
    }


def review(row, theme_id):
    if set(row) != {"theme_id", "modele", "effort", "axes", "defauts_majeurs", "verdict"}:
        raise ValueError(f"{theme_id} — champs du jury non conformes")
    if row["theme_id"] != theme_id or set(row["axes"]) != set(AXES):
        raise ValueError(f"{theme_id} — axes ou identifiant incohérents")
    if row["modele"] != PROFILE[0] or row["effort"] not in {"high", "xhigh"}:
        raise ValueError(f"{theme_id} — profil non conforme")
    grades = []
    for key in AXES:
        item = row["axes"][key]
        grade = item["note"]
        if type(grade) is not int or not 0 <= grade <= 5 or len(item["justification"].strip()) < 50:
            raise ValueError(f"{theme_id} — évaluation incomplète sur {key}")
        grades.append(grade)
    defects = row["defauts_majeurs"]
    if (not isinstance(defects, list) or len(defects) != 3
            or not all(isinstance(d, str) and d.strip() for d in defects)
            or len({d.strip() for d in defects}) != 3):
        raise ValueError(f"{theme_id} — trois défauts distincts requis")
    score = mean(grades)
    verdict = "A_RENFORCER"
    if score < 2.5 or min(grades) <= 1:
        verdict = "A_REFAIRE"
    elif score >= 4 and min(grades) >= 3:
        verdict = "SOLID"
    if row["verdict"] != verdict:
        raise ValueError(f"{theme_id} — verdict incohérent, attendu {verdict} pour {grades}")
    return {**row, "moyenne": score}


def read(path):
    return json.loads(path.read_text(encoding="utf-8-sig"),
                      parse_constant=invalid_number, object_pairs_hook=unique_keys)


def global_review(row):
    if row["modele"] != PROFILE[0] or row["effort"] not in {"high", PROFILE[1]} or not row["constats"]:
        raise ValueError("Revue globale incomplète ou profil incorrect")
    for finding in row["constats"]:
        if set(finding) != {"titre", "preuve", "limite"} or not all(
                isinstance(s, str) and s.strip() for s in finding.values()):
            raise ValueError("Constat de synthèse incomplet")
    if row.get("verdict") not in VERDICTS or len(row.get("defauts_majeurs", [])) != 3:
        raise ValueError("Revue globale incomplète")
    if row.get("pieces_sha256") != fingerprints(OUT, SYNTHESIS_FILES):
        raise ValueError("Empreintes du jury de synthèse périmées")
    return row


def reviewed_files(theme_ids):
    return ["_resume.md", "rapport-interdependances.md", "scenarios-globaux.md", "critique-finale.json",
            "ventilation-programmes.json", "registre-financement.md", BEFORE_MACRO,
            f"{SNAPSHOT}/bilan-v1.json",
            f"{SNAPSHOT}/liens-v1.md", "jury/synthese.json",
            *(f"jury/{tid}.json" for tid in theme_ids)]


def verify_inputs(facts):
    """Un nouveau contrôle des URL ne vaut pas une nouvelle notation éditoriale."""
    record = OUT / REVIEWED
    reviewed = read(record if record.is_file() else OUT / SNAPSHOT / "empreintes.json")
    current = fingerprints(synthesis(), SYNTHESIS_FILES)
    if not (current == facts["synthese"]["pieces_sha256"] == reviewed["synthese"]):
        raise ValueError("Synthèse modifiée depuis la revue globale. Examen du jury requis.")
    if record.is_file():
        files = reviewed_files(row["theme_id"] for row in facts["themes"])
        if fingerprints(OUT, files) != reviewed["annexes_et_avis"]:
            raise ValueError("Annexes de synthèse, référence V1 ou avis modifiés depuis la revue")
        if reviewed["provisoire"] != facts["synthese"]["provisoire"]:
            raise ValueError("Statut de publication divergent")
    links = set()
    for row in facts["themes"]:
        tid = row["theme_id"]
        current = fingerprints(ROOT / "themes" / tid, THEME_FILES)
        if not (current == row["pieces_sha256"] == reviewed["themes"][tid]):
            raise ValueError(f"{tid} — pièces modifiées depuis la notation")
        links.update(row["urls"])
        if summary(row["urls"], facts["liens"]) != row["http"]:
            raise ValueError(f"{tid} — décompte HTTP incohérent")
    if summary(links, facts["liens"]) != facts["http"]:
        raise ValueError("Décompte HTTP global incohérent")
    if {resource(link) for link in links} != set(facts["liens"]):
        raise ValueError("Les ressources contrôlées divergent du corpus")
    citations = synthesis_sources(synthesis())
    extra = facts["liens_synthese"]
    if citations != facts["references_synthese"] or citations.keys() != extra.keys():
        raise ValueError("Ressources de synthèse divergentes")
    shared = extra.keys() & facts["liens"].keys()
    if any(extra[url] != facts["liens"][url] for url in shared):
        raise ValueError("Réponse HTTP divergente pour une même ressource")
    union = facts["liens"] | extra
    if (summary(extra, extra) != facts["http_synthese"]
            or summary(union, union) != facts["http_global"]):
        raise ValueError("Décompte des ressources de synthèse ou de l’union incohérent")


def compare(facts, before):
    """Associer les états par identifiant, indépendamment de leur ordre de notation."""
    previous = {row["theme_id"]: row for row in before["themes"]}
    if len(previous) != len(before["themes"]) or set(previous) != {t["theme_id"] for t in facts["themes"]}:
        raise ValueError("Thèmes du bilan V1 incohérents")
    current = []
    previous_dead = {item["url"] for row in before["themes"] for item in row["urls_mortes"]}
    reintroduced = [{"url": url, "statut": facts["liens"][url]["statut"]}
                    for url in sorted(previous_dead.intersection(facts["liens"]))]
    for row in facts["themes"]:
        old = previous[row["theme_id"]]
        notes = {key: row["axes"][key]["note"] for key in AXES}
        if (row["theme_id"] not in facts["jury"]["themes_reexamines"]
                and old["verdict"] == "SOLID" and old["notes"] != notes):
            raise ValueError(f"{row['theme_id']} — notation initiale à conserver")
        current.append({
            "theme_id": row["theme_id"], "moyenne": row["moyenne"], "verdict": row["verdict"],
            "notes": notes, "http": row["http"], "urls_mortes": row["bilan_liens"]["urls_mortes"],
        })
    return {
        "avant": before,
        "apres": {"liens_v1_reintroduits": reintroduced, "date_utc": facts["date_utc"], "http": facts["http"],
                  "codes_http": facts["bilan_liens"]["codes_http"], "themes": current},
    }


def macro_comparison(facts):
    """Conserver les cibles initiales séparées de la simulation avec mesures effectives."""
    past = read(OUT / BEFORE_MACRO)
    verdict = facts["revue_globale"].get("verdict")
    if verdict not in VERDICTS or facts["synthese"]["provisoire"] != (verdict != "SOLID"):
        raise ValueError("Le statut du jury global et celui de la synthèse divergent")
    active = read(OUT / "scenarios-globaux.json")["programmes"]
    # Les portefeuilles de 4caaa7a sont archivés. Seules les cibles H des
    # sélections actives permettent une comparaison à périmètre constant.
    inputs = read_json(OUT / bridge.BRIDGE)
    if {p["id"] for p in active} != inputs["programmes"].keys():
        raise ValueError("Référence du financement incompatible")
    targets = {}
    for pid, policy in inputs["programmes"].items():
        end = bridge.profile(inputs["hypotheses"], policy)[-1]
        targets[pid] = {k: float(round(end[k], 8)) for k in ("effort", "dette", "sans_effort")}
    new = []
    for p in active:
        s = p["simulation"]
        routes = s["chemins"]
        central = routes["central"][-1]
        if s["comparaison_cibles"][-1]["effort_h"] != targets[p["id"]]["effort"]:
            raise ValueError(f"{p['id']} — objectif H altéré")
        new.append({
            "id": p["id"], "code": s["code"],
            "conditions": dict(sorted(Counter(q["criticite"] for q in p["conditions_suspensives"]).items())),
            "deficit_2029_pct": routes["central"][2]["deficit_pib_pct"],
            "dette_2032_pct": {name: path[-1]["dette_pib_pct"] for name, path in routes.items()},
            "deficit_2032_pct": central["deficit_pib_pct"],
            "besoin_sectoriel_2032": central["besoin_sectoriel"],
            "rendement_national_2032": central["financement"],
            "marge_directe_2032": central["marge_directe"],
            "gain_solde_2032": s["comparaison_cibles"][-1]["gain_solde_complet"],
            "ecart_cible_2032": s["comparaison_cibles"][-1]["ecart_cible_recalcule"],
            "marge_minimale_sans_produits": min(q["marge_directe"] for q in s["sans_produits_sectoriels"][1:]),
        })
    return {
        "cibles_h": targets,
        "avant": {k: past[k] for k in ("commit", "verdict", "date_utc", "programmes", "http",
                                       "bilan_liens", "http_synthese", "http_global")},
        "apres": {"verdict": verdict, "date_utc": facts["date_utc"], "programmes": new,
                  "http": facts["http"], "http_synthese": facts["http_synthese"],
                  "http_global": facts["http_global"]},
    }


def macro_report(facts):
    comparison = facts["comparatif_financement"]
    actual = comparison["apres"]
    old = comparison["cibles_h"]
    totals = Counter()
    for row in actual["programmes"]:
        totals.update(row["conditions"])
    lines = ["## Financement des quatre programmes", "",
             f"La [revue indépendante](jury/synthese.json) conclut à **{actual['verdict']}**. "
             f"Les programmes de la [référence historique]({BEFORE_MACRO}) étaient différents. "
             "La comparaison ci-dessous utilise les cibles H recalculées sur les sélections actuelles.", "",
             "**[Estimation ordre de grandeur]** Les six colonnes chiffrées sont en Md€ 2026 pour 2032. "
             "H mesure le redressement associé à la cible. La marge directe déduit le besoin sectoriel "
             "des recettes nationales supplémentaires. Le gain de solde compare au témoin après activité "
             "et intérêts. L’écart à la cible est recalculé dans le modèle civil.", "",
             "| Choix | Cible H | Besoin civil | Rendement national | Marge directe | Gain de solde | Écart à la cible |",
             "|---|---:|---:|---:|---:|---:|---:|"]

    def amount(x):
        return f"{x:.2f}".replace(".", ",")

    for p in actual["programmes"]:
        vals = [old[p["id"]]["effort"], *(p[k] for k in ("besoin_sectoriel_2032",
                "rendement_national_2032", "marge_directe_2032", "gain_solde_2032", "ecart_cible_2032"))]
        lines.append(f"| {p['code']} | " + " | ".join(map(amount, vals)) + " |")
    lines += ["", "En % du PIB. L’ancienne dette cible incorporait l’effort intégral. "
              "La dette simulée après révision comprend le déficit effectivement calculé et les opérations hors solde. "
              "Les colonnes de taux portent sur la dette en 2032.", "",
              "| Choix | Dette cible H | Dette sans H | Déficit 2029 | Déficit 2032 "
              "| Dette centrale | +50 pb | +100 pb |",
              "|---|---:|---:|---:|---:|---:|---:|---:|"]
    for p in actual["programmes"]:
        earlier = old[p["id"]]
        values = [earlier["dette"], earlier["sans_effort"], p["deficit_2029_pct"], p["deficit_2032_pct"],
                  *(p["dette_2032_pct"][k] for k in ("central", "plus50", "plus100"))]
        lines.append(f"| {p['code']} | " + " | ".join(map(amount, values)) + " |")
    lines += ["", "Les quatre programmes dépassent le seuil de 3 % en 2029. Les [comptes](coherence-budgetaire.md) "
              "quantifient l’écart européen, les conditions d’emprunt et la décision à prendre en cas de refus. "
              "Aucun scénario ne stabilise la dette au terme du calcul.", "",
              f"Le [registre](registre-financement.md) rapproche les 72 choix des manifestes et classe "
              f"{sum(totals.values())} conditions, dont {totals['critique_an1']} critiques en an 1, "
              f"{totals['structurelle_an2_3']} structurelles en années 2 et 3 et "
              f"{totals['accompagnement']} d’accompagnement. Toutes restent suspensives. "
              "Les [quatre programmes](scenarios-globaux.md) détaillent le calendrier, les perdants et les replis.", ""]
    return lines


def combined_network_report(facts):
    past = facts["comparatif_financement"]["avant"]
    common = len(set(facts["liens"]) & set(facts["liens_synthese"]))
    lines = ["## Contrôle HTTP des publications actives", "",
             "Les mesures avant et après portent sur les ressources distinctes hors fragments. "
             f"Les thèmes et la synthèse partagent {common} ressources. Le total dédupliqué les compte une seule fois. "
             "La mesure précédente couvrait les thèmes. Aucune valeur globale rétrospective n’a été imputée.", "",
             "| État et corpus | URL | 2xx/3xx | Part | 401/403/429 | Dont 403 | 404 | 410 | DNS | Autres |",
             "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|"]
    for name, http, review in [
            ("Avant · thèmes (4caaa7a)", past["http"], past["bilan_liens"]),
            ("Après · thèmes", facts["http"], facts["bilan_liens"]),
            ("Après · synthèse", facts["http_synthese"], facts["bilan_synthese"]),
            ("Après · ensemble", facts["http_global"], facts["bilan_global"])]:
        codes, groups = review["codes_http"], review["repartition"]
        cells = [name, http["total"], http["accessibles"], rate(http), groups["acces_bloque"]["nombre"],
                 *(codes.get(code, 0) for code in ("403", "404", "410")), http["statuts"].get("dns", 0),
                 groups["autres"]["nombre"]]
        lines.append("| " + " | ".join(map(str, cells)) + " |")
    lines += ["", "Le calcul parcourt les dossiers et les manifestes, puis les pièces actives de la synthèse "
              "et l’avis global. Il exclut les anciennes cibles des archives et les comptes rendus du contrôle. "
              "Le [relevé complet](audit-deterministe.json) donne la méthode, la réponse initiale et les "
              "pièces citant chaque ressource de synthèse. Les erreurs techniques ne sont pas classées en liens morts.", "",
              "Ensemble dédupliqué · " + " · ".join(f"{key} {count}" for key, count in
                                                      facts["http_global"]["statuts"].items()) + ".", ""]
    if "mesure_http_initiale" in facts:
        lines += [f"Le relevé initial couvrait {facts['mesure_http_initiale']['total']} URL. "
                  "Le nouveau registre conserve uniquement les liens actifs dans la publication. "
                  "La date et les réponses HTTP du relevé initial sont conservées.", ""]
    for item in facts["bilan_synthese"]["urls_mortes"]:
        lines += [f"- Synthèse · {item['motif']} · <{item['url']}>"]
    if not facts["bilan_synthese"]["urls_mortes"]:
        lines += ["Aucune erreur 404, 410 ou DNS observée dans la synthèse.", ""]
    return lines


def assemble():
    facts = read(DETERMINISTIC)
    taxonomy = read(ROOT / "themes/taxonomy.json")["themes"]
    titles = {t["id"]: t["titre"] for t in taxonomy}
    if len(titles) != 18 or [r["theme_id"] for r in facts["themes"]] != list(titles):
        raise ValueError("Audit incompatible avec la taxonomie")
    verify_inputs(facts)
    facts["bilan_liens"] = link_review(facts["liens"], facts["liens"], facts["http"])
    for row in facts["themes"]:
        tid = row["theme_id"]
        jury = review(read(OUT / "jury" / f"{tid}.json"), tid)
        row.update(jury, titre=titles[tid])
        row["bilan_liens"] = link_review(row["urls"], facts["liens"], row["http"])
    edition = read(OUT / REVIEWED)
    reexamined = edition["themes_reexamines"]
    efforts = Counter(row["effort"] for row in facts["themes"])
    if any(row["effort"] != "xhigh" and row["theme_id"] not in reexamined for row in facts["themes"]):
        raise ValueError("Profil inattendu pour un avis conservé")
    facts["jury"] = {"profil": "jury-editorial", "modele": PROFILE[0], "effectifs_par_effort": dict(efforts),
                     "themes_reexamines": reexamined,
                     "themes_reequilibres_sans_nouvel_avis": edition["themes_reequilibres_sans_nouvel_avis"],
                     "execution": "Avis sectoriels isolés, efforts conservés par thème.",
                     "protocole": "scripts/jury_editorial.md", "axes": list(AXES)}
    before = read(OUT / SNAPSHOT / "bilan-v1.json")
    facts["comparatif"] = compare(facts, before)
    facts["revue_globale"] = global_review(read(OUT / "jury/synthese.json"))
    extra = facts["liens_synthese"]
    union = facts["liens"] | extra
    facts["bilan_synthese"] = link_review(extra, extra, facts["http_synthese"])
    facts["bilan_global"] = link_review(union, union, facts["http_global"])
    facts["comparatif_financement"] = macro_comparison(facts)
    facts["classement"] = [t["theme_id"] for t in sorted(facts["themes"], key=lambda t: (t["moyenne"], t["theme_id"]))]
    return facts


def fr(n):
    return f"{n:.1f}".replace(".", ",")


def rate(http):
    return "n.m." if http["taux"] is None else fr(100 * http["taux"]) + " %"


def comparison_report(facts):
    if "comparatif" not in facts:
        return []
    before = facts["comparatif"]["avant"]
    rows = {r["theme_id"]: r for r in facts["themes"]}
    old_http = before["http"]
    now = facts["http"]
    lines = ["## Avant / Après par thème", "",
             f"La référence du {before['date_utc'][:10]} est le [bilan V1]({SNAPSHOT}/bilan-v1.json) "
             f"du commit `{before['commit'][:7]}`. Neuf thèmes ont fait l’objet d’une nouvelle lecture. "
             "Les neuf autres avis sont antérieurs à cette vague. Les notes des thèmes "
             + ", ".join(t[:2] for t in facts["jury"]["themes_reequilibres_sans_nouvel_avis"])
             + " précèdent leur rééquilibrage éditorial. "
             f"Les [URL écartées par thème]({SNAPSHOT}/liens-v1.md) conservent le diagnostic d’origine.", "",
             "| Thème | Note avant | Note après | Verdict avant | Verdict après | Morts avant | Morts après | 2xx/3xx avant | 2xx/3xx après |",
             "|---|---:|---:|---|---|---:|---:|---:|---:|"]
    for old in sorted(before["themes"], key=lambda t: (t["moyenne"], t["theme_id"])):
        row = rows[old["theme_id"]]
        lines.append(f"| {row['theme_id'][:2]} · {row['titre']} | {fr(old['moyenne'])} | {fr(row['moyenne'])} "
                     f"| {VERDICTS[old['verdict']]} | {VERDICTS[row['verdict']]} | {len(old['urls_mortes'])} "
                     f"| {len(row['bilan_liens']['urls_mortes'])} | {rate(old['http'])} | {rate(row['http'])} |")
    lines += ["", f"Les deux mesures portent sur {old_http['total']} puis {now['total']} ressources distinctes. "
              "Les changements de sources et les réponses variables des serveurs modifient les taux. "
              "Un lien mort est une réponse 404 ou 410 ou un échec DNS observé.", "",
              "| Ressources distinctes | Avant | Après |", "|---|---:|---:|"]

    def cell(stage, key):
        data = facts["comparatif"][stage]
        total = data["http"]["total"]
        if key.isdigit():
            count = data["codes_http"].get(key, 0)
        elif key == "autres":
            excluded = {"2xx", "3xx", "acces_bloque", "introuvable", "dns"}
            count = sum(n for status, n in data["http"]["statuts"].items() if status not in excluded)
        elif key == "dns":
            count = data["http"]["statuts"].get(key, 0)
        else:
            count = data["http"][key]
        percent = fr(100 * count / total) + " %" if total and data["http"]["taux"] is not None else "n.m."
        return f"{count} ({percent})"

    sections = [("2xx/3xx", "accessibles"), ("403", "403")]
    for code in ("401", "429"):
        if code in before["codes_http"] or code in facts["bilan_liens"]["codes_http"]:
            sections.append((code, code))
    sections.extend([("404", "404"), ("410", "410"), ("DNS", "dns"), ("Autres incidents", "autres")])
    for label, key in sections:
        lines.append(f"| {label} | {cell('avant', key)} | {cell('apres', key)} |")
    lines.append(f"| **Total** | **{old_http['total']}** | **{now['total']}** |")
    supplement = OUT / "controle-http-complementaire.md"
    if supplement.is_file() and f"`{facts['date_utc']}`" in supplement.read_text(encoding="utf-8-sig"):
        lines += ["", f"Le [contrôle complémentaire]({supplement.name}) "
                  "détaille les changements de corpus et le second passage sur les redirections et les incidents. "
                  "Les taux ci-dessus utilisent uniquement les relevés initiaux."]
    return [*lines, ""]


def network_report(facts):
    review = facts["bilan_liens"]
    total, checked = (format(facts["http"][key], ",").replace(",", " ") for key in ("total", "controles"))
    lines = ["## Contrôle des liens des 18 thèmes", "",
             f"Sur {total} ressources distinctes, {checked} ont renvoyé un code HTTP.", "",
             "| Résultat | Ressources | Part du corpus |", "|---|---:|---:|"]
    for key, title in GROUPS.items():
        group = review["repartition"][key]
        lines.append(f"| {title} | {group['nombre']} | {rate(group)} |")
    if review["codes_http"]:
        lines += ["", " · ".join(f"HTTP {code} × {n}" for code, n in review["codes_http"].items()) + "."]
    lines += ["", "Les refus d’accès peuvent provenir d’une protection contre les robots. "
              "Un délai dépassé, un échec TLS et une erreur serveur restent à vérifier. "
              "Une erreur DNS indique que le nom ne se résolvait pas lors du contrôle.", "",
              "### Liens à remplacer par thème", "",
              "Chaque URL apparaît une fois par thème concerné et une fois dans le total global. "
              "Les fragments de page sont ignorés.", ""]
    recurring = facts["comparatif"]["apres"]["liens_v1_reintroduits"]
    if recurring:
        lines += ["Des références signalées en V1 sont à nouveau citées. Statut du dernier contrôle disponible", ""]
        lines.extend(f"- {item['statut']} · <{item['url']}>" for item in recurring)
        lines.append("")
    for row in facts["themes"]:
        broken = row["bilan_liens"]["urls_mortes"]
        if broken:
            lines += [f"#### {row['theme_id'][:2]} · {row['titre']} ({len(broken)})", ""]
            lines.extend(f"- {item['motif']} · <{item['url']}>" for item in broken)
            lines.append("")
    if not review["urls_mortes"]:
        lines += ["Aucune erreur 404, 410 ou DNS observée.", ""]
    return lines


def report(facts):
    rows = {r["theme_id"]: r for r in facts["themes"]}
    ranking = [rows[tid] for tid in facts["classement"]]
    total = facts["http"]
    synth = facts["synthese"]
    lines = [
        "# Audit de qualité · Visions France", "",
        f"Mesure HTTP du {facts['date_utc'][:10]} · {len(rows)} dossiers · "
        f"{sum(t['variantes'] for t in ranking)} variantes · "
        f"moyenne de {fr(mean(t['moyenne'] for t in ranking))}/5.", "",
        " · ".join(f"{title} — {sum(t['verdict'] == code for t in ranking)}"
                   for code, title in VERDICTS.items()), "",
        *macro_report(facts), *combined_network_report(facts),
        "Les axes sont notés indépendamment. Moyennes sur cinq pour les 18 dossiers.", "",
        " · ".join(f"{name} {fr(mean(r['axes'][key]['note'] for r in ranking))}"
                   for key, name in zip(AXES, ("Rigueur", "Différenciation", "Transposition",
                                                "Traitement des objections", "Chiffrage"))), "",
        "## Ordre de reprise", "",
        "Les notes mesurent la solidité de l’argumentation. Elles ne départagent pas les choix politiques. "
        "À moyenne égale, les numéros des thèmes fixent l’ordre de lecture.", "",
        "| Thème | Rigueur | Différenciation | Transposition | Critique | Chiffrage | Moyenne /5 | Verdict | 2xx/3xx | Accès limité | 404/410/DNS | Autres |",
        "|---|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|---:|",
    ]
    for row in ranking:
        scores = " | ".join(str(row["axes"][k]["note"]) for k in AXES)
        parts = row["bilan_liens"]["repartition"]
        lines.append(f"| {row['theme_id'][:2]} · {row['titre']} | {scores} | {fr(row['moyenne'])} "
                     f"| {VERDICTS[row['verdict']]} | {rate(row['http'])} | {parts['acces_bloque']['nombre']} "
                     f"| {parts['morts']['nombre']} | {parts['autres']['nombre']} |")
    lines += ["", *comparison_report(facts), *network_report(facts)]
    lines += ["## Méthode et limites", "",
              "Chaque juré a examiné séparément le dossier, le manifeste et la quatrième note de critique. "
              "La moyenne arithmétique donne le même poids aux cinq axes. Un axe à 1 ou moins ou une moyenne "
              "sous 2,5 impose une refonte. Une moyenne d’au moins 4 sans note inférieure à 3 donne le verdict solide. "
              "Les autres dossiers sont à renforcer. Un avis retenu par thème et par état, sans mesure d’accord entre jurés. "
              "Le [protocole](../scripts/jury_editorial.md) précise les repères de notation.", "",
              "Le contrôle `validate_manifests.py --strict-all` a accepté les 18 thèmes. "
              f"{len(facts['validation']['references_sans_url'])} références structurées sans URL. "
              "Les sources uniques sont les URL des dossiers et des manifestes, dédupliquées hors fragment. "
              "Le taux rapporte les premières réponses HTTP 2xx et 3xx à toutes les ressources citées, "
              "échecs DNS et délais dépassés compris. Une redirection ne certifie ni la destination ni le contenu. "
              "Un refus d’accès ne prouve pas qu’une page a disparu. Le contrôle ne valide pas les affirmations.", "",
              f"Sur {total['total']} ressources sectorielles, {total['controles']} réponses HTTP, dont {total['accessibles']} en 2xx ou 3xx. "
              + " · ".join(f"{key} {count}" for key, count in total["statuts"].items()) + ".", ""]
    if total["taux"] is None:
        lines += ["**Mesure réseau incomplète.** La mention « n.m. » signale un taux non mesurable. "
                  "Les restrictions locales ne sont pas imputables aux éditeurs des sources.", ""]
    for ref in facts["validation"]["references_sans_url"]:
        lines += [f"- {ref['theme_id']} · {ref['champ']} · {ref.get('source') or 'source non précisée'}"]
    lines += ["", "## Cohérence des scénarios", "",
              f"Source {'provisoire' if synth['provisoire'] else 'publiée'} — `{synth['source']}`. "
              f"La matrice recense {synth['conflits_bloquants_matrice']} conflit(s) de sévérité bloquante et "
              f"{synth['dependances_bloquantes']} dépendances bloquantes. "
              "Le contrôle structurel et arithmétique recalcule les budgets, applique les corrections et "
              "vérifie la compatibilité des dépendances. Il ne valide pas les hypothèses macroéconomiques. "
              "Une condition suspensive exige encore une action avant engagement.", "",
              "| Méta-programme | Thèmes | Conflits bloquants | Conditions | Solde ajusté¹ |", "|---|---:|---:|---:|---:|"]
    for p in synth["programmes"]:
        net = str(p["solde_central"]).replace(".", ",")
        lines.append(f"| {p['nom']} | {p['themes']} | {p['conflits_bloquants']} | {p['conditions_suspensives']} | {net} |")
    lines += ["", "¹ Md€ constants 2026 par an à cinq ans. Central hors financement complémentaire. "
              "Le passage du solde SEC 2010 à la trésorerie est propre à chaque scénario.", ""]
    for finding in facts["revue_globale"]["constats"]:
        lines += [f"### {finding['titre']}", "", finding["preuve"], "", finding["limite"], ""]
    lines += ["## Défauts à traiter par thème", ""]
    for r in ranking:
        lines += [f"### {r['theme_id'][:2]} · {r['titre']} — {fr(r['moyenne'])}/5", "",
                  f"{r['mots']} mots · {r['sources_uniques']} sources · {sum(r['notes'].values())}/4 notes intermédiaires · "
                  f"[Justifications des cinq notes](jury/{r['theme_id']}.json)", ""]
        lines.extend(f"{i}. {item}" for i, item in enumerate(r["defauts_majeurs"], 1))
        lines.append("")
    return "\n".join(lines)


def main():
    facts = assemble()
    text = report(facts)
    atomic_write(OUT / "audit-qualite.json", encode_json(facts))
    atomic_write(OUT / "rapport-audit.md", text.encode("utf-8"))
    print(f"{len(facts['themes'])} évaluations agrégées · {facts['revue_globale']['verdict']} · "
          f"liens accessibles, thèmes {rate(facts['http'])}, ensemble {rate(facts['http_global'])}")


if __name__ == "__main__":
    main()
