"""Assembler les avis isolés des jurés sans réévaluer les réponses."""

import json
from collections import Counter
from statistics import mean

from audit_deterministe import (DETERMINISTIC, OUT, REVIEWED, ROOT, SNAPSHOT, SYNTHESIS_FILES, THEME_FILES,
                                fingerprints, resource, summary, synthesis)
from audit_manifests import atomic_write, encode_json, invalid_number, unique_keys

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
    if (row["modele"], row["effort"]) != PROFILE:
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
    if (row["modele"], row["effort"]) != PROFILE or not row["constats"]:
        raise ValueError("Revue globale incomplète ou profil incorrect")
    for finding in row["constats"]:
        if set(finding) != {"titre", "preuve", "limite"} or not all(
                isinstance(s, str) and s.strip() for s in finding.values()):
            raise ValueError("Constat de synthèse incomplet")
    return row


def reviewed_files(theme_ids):
    return ["rapport-interdependances.md", "scenarios-globaux.md", "critique-finale.json",
            "ventilation-programmes.json", f"{SNAPSHOT}/bilan-v1.json",
            f"{SNAPSHOT}/liens-v1.md", "jury/global.json",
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


def compare(facts, before):
    """Associer les états par identifiant, indépendamment de leur ordre de notation."""
    previous = {row["theme_id"]: row for row in before["themes"]}
    if len(previous) != len(before["themes"]) or set(previous) != {t["theme_id"] for t in facts["themes"]}:
        raise ValueError("Thèmes du bilan V1 incohérents")
    current = []
    for row in facts["themes"]:
        old = previous[row["theme_id"]]
        notes = {key: row["axes"][key]["note"] for key in AXES}
        if old["verdict"] == "SOLID" and old["notes"] != notes:
            raise ValueError(f"{row['theme_id']} — notation initiale à conserver")
        current.append({
            "theme_id": row["theme_id"], "moyenne": row["moyenne"], "verdict": row["verdict"],
            "notes": notes, "http": row["http"], "urls_mortes": row["bilan_liens"]["urls_mortes"],
        })
    return {
        "avant": before,
        "apres": {"date_utc": facts["date_utc"], "http": facts["http"],
                  "codes_http": facts["bilan_liens"]["codes_http"], "themes": current},
    }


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
    facts["jury"] = {"profil": "jury-editorial", "modele": PROFILE[0], "effort": PROFILE[1],
                     "execution": "18 sous-agents natifs en contextes indépendants",
                     "protocole": "scripts/jury_editorial.md", "axes": list(AXES)}
    if (OUT / REVIEWED).is_file():
        before = read(OUT / SNAPSHOT / "bilan-v1.json")
        facts["comparatif"] = compare(facts, before)
        facts["jury"]["execution"] = (
            "18 avis sectoriels indépendants en V1. Nouvelle lecture isolée des neuf dossiers "
            "à renforcer et maintien des neuf avis initiaux sur les dossiers solides."
        )
    facts["revue_globale"] = global_review(read(OUT / "jury/global.json"))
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
             "Sur les neuf thèmes déjà solides, seuls les liens morts pouvaient être remplacés. "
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
    lines = ["## Contrôle des liens", "",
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
        "# Audit de qualité · Vision France", "",
        f"Contrôle du {facts['date_utc'][:10]} · {len(rows)} dossiers · "
        f"{sum(t['variantes'] for t in ranking)} variantes · "
        f"moyenne de {fr(mean(t['moyenne'] for t in ranking))}/5.", "",
        " · ".join(f"{title} — {sum(t['verdict'] == code for t in ranking)}"
                   for code, title in VERDICTS.items()), "",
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
              f"Sur {total['total']} ressources, {total['controles']} réponses HTTP, dont {total['accessibles']} en 2xx ou 3xx. "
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
    print(f"{len(facts['themes'])} évaluations agrégées · liens accessibles {rate(facts['http'])}")


if __name__ == "__main__":
    main()
