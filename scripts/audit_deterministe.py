"""Audit reproductible des pièces, des scénarios et des liens. Aucun accès en écriture aux thèmes."""

from __future__ import annotations

import argparse
import concurrent.futures
import errno
import hashlib
import ipaddress
import json
import os
import re
from http.client import HTTPException
import socket
import ssl
import subprocess
import sys
import threading
from collections import Counter, defaultdict
from datetime import datetime, timezone
from urllib.error import HTTPError, URLError
from urllib.parse import quote, urlsplit
from urllib.request import HTTPRedirectHandler, HTTPSHandler, Request, build_opener

from audit_manifests import ROOT, OUT, atomic_write, build_audit, encode_json, read_json
from check_synthese import (
    MACRO, MATRIX, SCENARIOS, PUBLISHED, check_macro, check_matrix, check_programs, urls, validate,
)

DETERMINISTIC = OUT / "audit-deterministe.json"
SNAPSHOT = "instantane-audit"
REVIEWED = "empreintes-audit.json"
THEME_FILES = ("manifest.json", "dossier.md", "notes/04_critique.md")
SYNTHESIS_FILES = (MATRIX, MACRO, SCENARIOS, "coherence-budgetaire.md")
SOURCE_FILES = (*SYNTHESIS_FILES, "rapport-interdependances.md", "scenarios-globaux.md",
                "critique-finale.json", "ventilation-programmes.json", "registre-financement.md",
                "_input_audit.json", "jury/synthese.json")
FILES = ("01_etat_des_lieux.md", "02_benchmarks.md", "03_variantes_v1.md", "04_critique.md")
USER_AGENT = "Mozilla/5.0 (compatible; VisionFrance/1.0; verification de references)"
LOCAL = {"reseau_interdit", "non_controle"}
SUCCESS = {"2xx", "3xx"}
TLS = ssl.create_default_context()


def fingerprints(folder, files):
    """Les fins de ligne dépendent de core.autocrlf. Le contenu doit rester identique."""
    return {f: hashlib.sha256((folder / f).read_bytes().replace(b"\r\n", b"\n")).hexdigest()
            for f in files}


def synthesis(root=ROOT):
    """Privilégier la publication et ne jamais mélanger des versions de la synthèse."""
    published = root / "synthese"
    def complete(path):
        return all((path / f).is_file() for f in SYNTHESIS_FILES)

    if complete(published):
        return published
    resume = published / "_resume.md"
    if resume.is_file():
        match = re.search(r"`(logs/\.steps/synthese/run-[\w-]+)`", resume.read_text(encoding="utf-8-sig"))
        if match and complete(root / match[1] / "final"):
            return root / match[1] / "final"
    if complete(published / SNAPSHOT):
        return published / SNAPSHOT
    return published


def strings(value):
    if isinstance(value, str):
        yield value
    elif isinstance(value, dict):
        for k, v in value.items():
            yield k
            yield from strings(v)
    elif isinstance(value, list):
        for item in value:
            yield from strings(item)


def extract(text):
    """Conserver les fragments cités, en ôtant la ponctuation Markdown extérieure."""
    for link in urls(text):
        link = link.rstrip("’»…*.,;:!")
        while link.endswith(")") and link.count(")") > link.count("("):
            link = link[:-1]
        yield link


def resource(link):
    return link.partition("#")[0]


def synthesis_sources(directory):
    """Corpus publié, hors archives et sorties du contrôle HTTP lui-même."""
    current = (directory / "registre-financement.md").exists()
    files = SOURCE_FILES if current else SYNTHESIS_FILES
    found = {}
    for filename in files:
        path = directory / filename
        texts = strings(read_json(path)) if path.suffix == ".json" else [path.read_text(encoding="utf-8-sig")]
        for url in {resource(link) for text in texts for link in extract(text)}:
            found.setdefault(url, []).append(filename)
    return dict(sorted(found.items()))


def inspect_theme(tid):
    directory = ROOT / "themes" / tid
    dossier = (directory / "dossier.md").read_text(encoding="utf-8-sig")
    manifest = read_json(directory / "manifest.json")
    confidence = Counter(v["impact_budgetaire_annuel_mdeur"]["niveau_confiance"] for v in manifest["variantes"])
    count = len(manifest["variantes"])
    cited = set(extract(dossier))
    structured = {url for text in strings(manifest) for url in extract(text)}
    files = {f: (directory / "notes" / f) for f in FILES}
    return {
        "theme_id": tid, "mots": len(dossier.split()), "variantes": count,
        "pieces_sha256": fingerprints(directory, THEME_FILES),
        "confiance": {key: {"nombre": confidence[key], "part": confidence[key] / count}
                      for key in ("eleve_source_officielle", "moyen_extrapolation", "faible_ordre_grandeur")},
        "notes": {k: p.is_file() and bool(p.read_text(encoding="utf-8-sig").strip()) for k, p in files.items()},
        "urls": sorted(cited | structured), "nb_urls_dossier": len(cited), "nb_urls_manifeste": len(structured),
        "sources_uniques": len({resource(link) for link in cited | structured}),
    }


def check_scenarios(audit, directory):
    matrix, model, scenarios = [read_json(directory / name) for name in (MATRIX, MACRO, SCENARIOS)]
    for name, data in zip((MATRIX, MACRO, SCENARIOS), (matrix, model, scenarios)):
        validate(PUBLISHED[name], data, name)
    check_matrix(matrix, audit)
    check_macro(model, audit)
    # Contrôle des 18 choix distincts, conflits durs, conditions, corrections, budgets et années.
    check_programs(scenarios, audit, matrix, model)
    record = directory / REVIEWED
    draft = directory != OUT or (record.is_file() and read_json(record)["provisoire"])
    return {
        "source": directory.relative_to(ROOT).as_posix(), "provisoire": draft,
        "pieces_sha256": fingerprints(directory, SYNTHESIS_FILES),
        "conflits_bloquants_matrice": sum(r["severite"] == "bloquant" for r in matrix["conflits"]),
        "dependances_bloquantes": len(matrix["dependances_bloquantes"]),
        "programmes": [{
            "id": p["id"], "nom": p["nom"], "themes": len(p["choix"]),
            "conflits_bloquants": active_conflicts(p, matrix),
            "conditions_suspensives": len(p["conditions_suspensives"]),
            "solde_central": p["budget"]["solde_net"]["central"],
        } for p in scenarios["programmes"]],
    }


def active_conflicts(program, matrix):
    choice = {c["variante_id"] for c in program["choix"]}
    return sum(c["severite"] == "bloquant" and {c["variante_a"], c["variante_b"]} <= choice
               for c in matrix["conflits"])


class FirstResponse(HTTPRedirectHandler):
    """On mesure la première réponse. Ne pas suivre les redirections vers un autre hôte."""
    def redirect_request(self, *args, **kwargs):
        return None


def status(code):
    if 200 <= code < 300:
        return "2xx"
    if 300 <= code < 400:
        return "3xx"
    if code in (401, 403, 429):
        return "acces_bloque"
    if code in (404, 410):
        return "introuvable"
    return "erreur_http"


def probe(url, timeout):
    method = "HEAD"
    try:
        parts = urlsplit(url)
        if parts.scheme not in ("http", "https") or not parts.hostname or parts.username or parts.password:
            return {"statut": "url_invalide"}
        host = parts.hostname.encode("idna").decode("ascii")
        port = parts.port or (443 if parts.scheme == "https" else 80)
        addresses = socket.getaddrinfo(host, port, type=socket.SOCK_STREAM)
        if any(not ipaddress.ip_address(row[4][0]).is_global for row in addresses):
            return {"statut": "non_controle", "cause": "adresse non publique"}
        target = parts._replace(netloc=parts.netloc.replace(parts.hostname, host),
                                path=quote(parts.path, safe="/%=:@!$&'()*+,;~-"),
                                query=quote(parts.query, safe=":/?%=&+;,!@'()*$~-")).geturl()
        opener = build_opener(FirstResponse(), HTTPSHandler(context=TLS))
        for method in ("HEAD", "GET"):
            headers = {"User-Agent": USER_AGENT, "Accept": "*/*"}
            if method == "GET":
                headers["Range"] = "bytes=0-1023"
            try:
                with opener.open(Request(target, headers=headers, method=method), timeout=timeout) as response:
                    code = response.status
            except HTTPError as exc:
                code = exc.code
                exc.close()
            if method == "HEAD" and code in (400, 403, 404, 405, 501):
                continue
            return {"statut": status(code), "http": code, "methode": method}
    except (OSError, URLError, ValueError, HTTPException) as exc:
        cause = getattr(exc, "reason", exc)
        if isinstance(cause, socket.gaierror):
            state = "dns"
        elif isinstance(cause, TimeoutError):
            state = "timeout"
        elif isinstance(cause, ssl.SSLError):
            state = "tls"
        elif isinstance(cause, ValueError):
            state = "url_invalide"
        elif getattr(cause, "errno", None) in (errno.EACCES, errno.EPERM, 10013):
            state = "reseau_interdit"
        else:
            state = "connexion"
        return {"statut": state, "methode": method, "cause": type(cause).__name__}


def check_urls(links, workers=16, timeout=5.0):
    """Une requête par ressource hors fragment. Deux requêtes simultanées maximum par domaine."""
    # Alterner les hôtes pour ne pas saturer le pool avec le même sémaphore.
    by_domain = defaultdict(list)
    for url in sorted({resource(link) for link in links}):
        try:
            host = urlsplit(url).hostname
        except ValueError:
            host = None  # probe classera le lien invalide sans interrompre les autres.
        by_domain[host].append(url)
    unique = [rows[i] for i in range(max(map(len, by_domain.values()), default=0))
              for rows in by_domain.values() if i < len(rows)]
    by_host = defaultdict(lambda: threading.BoundedSemaphore(2))
    limits = {url: by_host[host] for host, group in by_domain.items() for url in group}

    def task(url):
        with limits[url]:
            return probe(url, timeout)

    results = {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as pool:
        futures = {pool.submit(task, url): url for url in unique}
        for n, future in enumerate(concurrent.futures.as_completed(futures), 1):
            results[futures[future]] = future.result()
            if n % 100 == 0:
                print(f"HTTP {n}/{len(unique)}", flush=True)
    return dict(sorted(results.items()))


def summary(links, results):
    counts = Counter(results[url]["statut"] for url in {resource(link) for link in links})
    n = sum(counts.values())
    attempted = n - sum(counts[k] for k in LOCAL)
    checked = sum(counts[k] for k in SUCCESS | {"acces_bloque", "introuvable", "erreur_http"})
    ok = sum(counts[k] for k in SUCCESS)
    return {"total": n, "controles": checked, "accessibles": ok,
            "taux": ok / n if checked and attempted == n else None, "statuts": dict(sorted(counts.items()))}


def run(workers, timeout, *, reuse_http=False):
    validator = subprocess.run(
        ["uv", "run", "--no-sync", "python", "scripts/validate_manifests.py", "--strict-all"],
        cwd=ROOT, capture_output=True, encoding="utf-8", env={**os.environ, "PYTHONUTF8": "1"},
    )
    if validator.returncode:
        raise ValueError(validator.stdout + validator.stderr)
    audit = build_audit()
    directory = synthesis()
    scenarios = check_scenarios(audit, directory)
    citations = synthesis_sources(directory)
    themes = [inspect_theme(tid) for tid in audit["themes"]]
    all_links = {url for row in themes for url in row["urls"]}
    thematic = {resource(link) for link in all_links}
    resources = thematic | set(citations)
    if reuse_http:
        previous = read_json(DETERMINISTIC)
        cache = previous["liens"] | previous["liens_synthese"]
        if not resources <= cache.keys():
            raise ValueError("URL sans mesure antérieure, relancer le contrôle HTTP complet")
        results = {url: cache[url] for url in sorted(resources)}
        measured = previous["date_utc"]
    else:
        results = check_urls(resources, workers, timeout)
        measured = datetime.now(timezone.utc).isoformat(timespec="seconds")
    for row in themes:
        row["http"] = summary(row["urls"], results)
    payload = {
        "date_utc": measured,
        "validation": {"strict_all": True, "sortie": validator.stdout.strip(),
                       "references_sans_url": audit["references_sans_url"]},
        "synthese": scenarios, "themes": themes,
        "http": summary(thematic, results),
        "liens": {k: v for k, v in results.items() if k in thematic},
        "references_synthese": citations,
        "liens_synthese": {k: results[k] for k in citations},
        "http_synthese": summary(citations, results),
        "http_global": summary(results, results),
    }
    if reuse_http:
        payload["mesure_http_initiale"] = previous.get("mesure_http_initiale", previous["http_global"])
    atomic_write(DETERMINISTIC, encode_json(payload))
    for group in ("http", "http_synthese", "http_global"):
        print(group, json.dumps(payload[group], ensure_ascii=False))
    return payload


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workers", type=int, default=16)
    parser.add_argument("--timeout", type=float, default=5.0)
    parser.add_argument("--reuse-http", action="store_true",
                        help="Réindexer un sous-ensemble des URL déjà mesurées en conservant la date initiale.")
    args = parser.parse_args()
    if not 1 <= args.workers <= 48 or not 0 < args.timeout <= 30:
        parser.error("Choisir 1 à 48 travailleurs et un délai de 0 à 30 secondes.")
    try:
        report = run(args.workers, args.timeout, reuse_http=args.reuse_http)
        if report["http_global"]["taux"] is None:
            sys.exit("Mesure réseau incomplète. Résultats conservés sans taux fictif.")
    except (OSError, ValueError, KeyError) as exc:
        sys.exit(f"Échec du contrôle — {exc}")
