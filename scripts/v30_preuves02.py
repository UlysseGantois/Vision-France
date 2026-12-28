"""Rejouer les pièces de la reprise à partir des réponses scellées, sans appel externe."""
from scripts.v30_contre_audit import decoder
from scripts.v30_paquets import lire, sceller, sha
from scripts.v30_pilote import comparables, preuves_f2
from scripts.v30_relecture import BASE, OUT, NUMEROS, V3, verifier_entrees


def pieces():
    _, meta, gel = verifier_entrees()
    lectures = {s: lire(BASE / f"projections/{s}.json") for s in "AGT"}
    sources = lire(V3 / "coffre/sources.json")
    preuves = preuves_f2(lectures, {"coffre/sources.json": sources})
    for lignes in preuves.values():
        for ligne in lignes.values():
            ligne["citation_paquet_02"] = ligne.pop("citation_r2")
    yield V3 / "coffre/justificatifs-f2-reprise02.json", preuves
    yield OUT / "comparables.json", {
        s: {f or "ensemble": comparables(lectures[s], meta, f) for f in (None, "2027")}
        for s in "AG"
    }
    traces = {}
    for num in NUMEROS:
        archive = lire(BASE / f"traces/G{num}.json")
        trace = archive["trace"]
        guide = (BASE / "aveugle/guide.md").read_bytes()
        paquet = (BASE / f"aveugle/{num}.json").read_bytes()
        prompt = b"Lecture aveugle sans outil ni delegation. JSON seul selon le guide. Sois concis.\n" + guide + b"\n" + paquet
        if (archive["num_turns"] != 1 or archive["status"] != "SUCCESS"
                or trace["modele"] != "gemini-4-neon-high" or trace["code"] != 0
                or trace["theme"] != num or trace["prompt_sha256"] != sha(prompt)
                or trace["guide_sha256"] != sha(guide) or trace["paquet_sha256"] != sha(paquet)
                or decoder(archive["response"]) != lire(BASE / f"scelles/G{num}.json")):
            raise ValueError(f"Trace G{num} incohérente")
        for s in "AGT":
            traces[s + num] = dict(
                paquet_sha256=sha(paquet),
                scelle_sha256=sha((BASE / f"scelles/{s}{num}.json").read_bytes()),
                jetons_cli=archive["usage"] if s == "G" else None,
            )
    yield OUT / "executions.json", dict(
        gel="cffc18b1f127f000734481129842c5ae176699cc",
        guide_sha256=gel["sha256"]["aveugle/guide.md"],
        series={"A": "Codex", "G": "gemini-4-neon-high via agy", "T": "Codex tiers aveugle hors accord"},
        codex=dict(model="gpt-6.3-astra", reasoning_effort="high", fork_turns="none"),
        limite="Paramètres des appels et traces locales. Pas d’attestation indépendante du fournisseur.",
        executions=traces,
    )


if __name__ == "__main__":
    for chemin, objet in pieces():
        sceller(chemin, objet)
        print(chemin.name, len(objet))
