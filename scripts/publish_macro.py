"""Republier les simulations et leurs tableaux après contrôle dans un répertoire temporaire."""
import re
import shutil
from tempfile import TemporaryDirectory
from pathlib import Path

import check_synthese as checks
import arbitrages_macro as arbitrages
import replis_macro as replis
import macro_tables as tables
import passage_budgetaire as bridge
import simulate_macro_trajectories as sim
from audit_manifests import AUDIT, OUT, loads, atomic_write, build_audit, encode_json, read_json, require

TITLE = "## Simulation annuelle des quatre programmes"


def calendar(text, programs):
    rows = iter(t for p in programs for t in p["calendrier"])

    def update(match):
        entry = next(rows)
        require(int(match[2]) == entry["an"], "Année du calendrier déplacée")
        return match[1] + bridge.fr(entry["dette_pib_pct"], 2) + " % |"

    text, count = re.subn(r"^(\| An ([1-5]) · 20\d\d \| .* \| )[\d,]+ % \|$", update, text, flags=re.M)
    require(count == sum(len(p["calendrier"]) for p in programs), "Calendrier Markdown incomplet")
    return text


def comparison(programs):
    lines = tables.header("Année", *(p["nom"] for p in programs))
    for group in zip(*(p["simulation"]["chemins"]["central"] for p in programs), strict=True):
        lines.append(tables.line(group[0]["annee"], *(bridge.fr(x["dette_pib_pct"], 2) + " %" for x in group)))
    return "\n".join(lines)


def section(model, programs, *, detailed):
    lines = [TITLE, *model["simulation"]["guide"].values(), tables.headline(programs),
             "### Conditions suspensives par échéance", tables.decisions(programs)]
    if detailed:
        lines += ["### Dépenses nettes et plafonds européens",
                  "Montants en Md€ courants et taux en %. Le calcul prudent écarte les nouvelles recettes "
                  "sectorielles positives. La colonne « Tous produits » les inclut. Après 2029, les repères "
                  "sont indicatifs et le cumul n’est plus calculé.", tables.eu_table(programs),
                  "### Dette en 2032 selon les rendements et les multiplicateurs, en % du PIB",
                  tables.risk_table(programs), "### Sensibilité à l’indexation de la TVA supplémentaire",
                  "Les deux calculs coïncident en l’absence de hausse nationale supplémentaire.",
                  tables.vat_test(programs), tables.neutralisations(programs),
                  "### Défaut de collecte, taux majoré de 100 pb et surcoût de 10 %",
                  "Le surcoût porte sur le fonctionnement et l’investissement engagés. Les pertes fiscales "
                  "demeurent, les produits et les économies disparaissent. Montants en Md€ 2026, "
                  "sauf les intérêts en euros courants et les ratios en %.", tables.cost_test(programs)]
    for p in programs:
        x = p["simulation"]
        lines.append(f"### {x['code']} · {p['nom']}")
        if detailed:
            lines += ["Écarts à H en Md€ 2026. Écarts à 3 % et à la stabilisation en Md€ courants. "
                      "Comptes en Md€ courants, sauf PIB réel en Md€ 2026 et ratios en %. "
                      "Les chocs de taux s’appliquent aux nouveaux emprunts et aux refinancements.",
                      tables.civil_bridge(x), tables.paths_table(x), tables.stress_table(x)]
        else:
            lines += [tables.program_tables(p), tables.critical_table(p)]
    if not detailed:
        lines.append(arbitrages.rendre(model["simulation"]["arbitrages_complementaires"]))
        lines.append(replis.rendre(model["simulation"]["replis_complementaires"]))
    return "\n\n".join(lines)


def publish():
    audit = build_audit()
    model, data, inputs = (read_json(OUT / k) for k in (sim.M, sim.S, bridge.BRIDGE))
    programs = data["programmes"]
    results = sim.simulate(audit, model, data, inputs)
    model["simulation"]["trajectoires"] = sim.summary(results)
    for p in programs:
        p["simulation"] = results[p["id"]]
        for t, x in zip(p["calendrier"], p["simulation"]["chemins"]["central"][1:], strict=True):
            t.setdefault("dette_cible_h_pct", t["dette_pib_pct"])
            t["dette_pib_pct"] = sim.rounded(x["dette_pib_pct"], 2)
    checks.check_programs(data, audit, read_json(OUT / checks.MATRIX), model, enrich=True)

    data = loads(encode_json(data).decode())
    programs = data["programmes"]
    model["simulation"]["arbitrages_complementaires"] = arbitrages.calculer(programs, model)
    model["simulation"]["replis_complementaires"] = replis.calculer(
        model["simulation"]["arbitrages_complementaires"], model)

    def intro(name, marker):
        body = (OUT / name).read_text(encoding="utf-8-sig")
        require(body.count(marker) == 1, f"Annexe absente ou répétée dans {name}")
        return body.partition(marker)[0].partition(TITLE)[0].rstrip()

    book = calendar(intro(checks.BOOK, checks.ANNEX), programs)
    heading = "### 9.5. Comparaison des trajectoires conditionnelles"
    head, sep, tail = book.partition(heading)
    _, marker, rest = tail.partition("**Incertitude commune.**")
    require(sep and marker, "Comparaison nationale introuvable")
    book = "\n\n".join([head.rstrip(), heading, comparison(programs), marker + rest,
                        section(model, programs, detailed=False), checks.annex(data)])
    note = "\n\n".join([intro(checks.COHERENCE, bridge.ANNEX), section(model, programs, detailed=True),
                        bridge.annexe(audit, model, data, inputs)])
    resume = (OUT / "_resume.md").read_text(encoding="utf-8-sig")
    head, sep, tail = resume.partition("| Programme | Besoin civil")
    _, marker, rest = tail.partition("| Programme | critique_an1")
    require(sep and marker, "Comparaison absente du résumé")
    resume = head + tables.headline(programs) + "\n\n" + marker + rest
    outputs = {sim.M: encode_json(model), sim.S: encode_json(data), "_resume.md": resume.encode(),
               checks.BOOK: (book.rstrip() + "\n").encode(),
               checks.COHERENCE: (note.rstrip() + "\n").encode(),
               tables.REGISTER: tables.register(audit, model, programs).encode()}
    with TemporaryDirectory() as tmp:
        stage = Path(tmp)
        for name in (AUDIT, bridge.BRIDGE, checks.MATRIX, checks.REPORT, checks.REVIEW):
            shutil.copyfile(OUT / name, stage / name)
        for name, content in outputs.items():
            (stage / name).write_bytes(content)
        checks.check(stage)
        for name, content in outputs.items():
            atomic_write(OUT / name, content)


if __name__ == "__main__":
    publish()
