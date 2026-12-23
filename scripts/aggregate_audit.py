"""Assembler les avis isolés des jurés sans réévaluer les réponses."""

import json
from collections import Counter
from statistics import mean

from audit_deterministe import (DETERMINISTIC, OUT, ROOT, SNAPSHOT, SYNTHESIS_FILES, THEME_FILES,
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


def verify_inputs(facts):
    """Un nouveau contrôle des URL ne vaut pas une nouvelle notation éditoriale."""
    reviewed = read(OUT / SNAPSHOT / "empreintes.json")
    current = fingerprints(synthesis(), SYNTHESIS_FILES)
    if not (current == facts["synthese"]["pieces_sha256"] == reviewed["synthese"]):
        raise ValueError("Synthèse modifiée depuis la revue globale. Examen du jury requis.")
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
    facts["revue_globale"] = global_review(read(OUT / "jury/global.json"))
    facts["classement"] = [t["theme_id"] for t in sorted(facts["themes"], key=lambda t: (t["moyenne"], t["theme_id"]))]
    return facts


def fr(n):
    return f"{n:.1f}".replace(".", ",")


def rate(http):
    return "n.m." if http["taux"] is None else fr(100 * http["taux"]) + " %"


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
    lines += ["", *network_report(facts)]
    lines += ["## Méthode et limites", "",
              "Chaque juré a examiné séparément le dossier, le manifeste et la quatrième note de critique. "
              "La moyenne arithmétique donne le même poids aux cinq axes. Un axe à 1 ou moins ou une moyenne "
              "sous 2,5 impose une refonte. Une moyenne d’au moins 4 sans note inférieure à 3 donne le verdict solide. "
              "Les autres dossiers sont à renforcer. Un seul avis par thème, sans mesure d’accord entre jurés. "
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
