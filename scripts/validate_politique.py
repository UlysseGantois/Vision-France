"""Validation indépendante des fiches politiques. Aucun accès réseau sans --check-http."""
import argparse
import ipaddress
import math
import re
import socket
import sys
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from datetime import date
from decimal import Decimal
from http.client import HTTPException
from urllib.error import HTTPError
from urllib.parse import urldefrag, urlsplit
from urllib.request import HTTPRedirectHandler, Request, build_opener

from jsonschema import Draft202012Validator, FormatChecker

if __package__:
    from .audit_manifests import LEVELS, ROOT, read_json, require
else:
    from audit_manifests import LEVELS, ROOT, read_json, require

PILOT_ACTORS = {"rn", "lfi", "dlf"}
PILOT_THEMES = {"01-energie-climat", "06-travail-retraites", "12-fiscalite-finances-publiques"}
WAVE2_ADDITIONS = {"02-industrie-souverainete", "04-transports-mobilites", "05-logement-urbanisme"}
WAVE2_THEMES = PILOT_THEMES | WAVE2_ADDITIONS
WAVE3_ADDITIONS = {"07-education-recherche", "08-sante-autonomie", "11-drogues-addictions"}
WAVE3_THEMES = WAVE2_THEMES | WAVE3_ADDITIONS
WAVE4_ADDITIONS = {"03-defense-armee", "09-justice-prisons", "10-securite-maintien-ordre"}
WAVE4_THEMES = WAVE3_THEMES | WAVE4_ADDITIONS
WAVE5_ADDITIONS = {"13-agriculture-alimentation", "14-numerique-ia", "15-culture-tourisme-amenagement"}
WAVE5_THEMES = WAVE4_THEMES | WAVE5_ADDITIONS
WAVE6_ADDITIONS = {"16-institutions-decentralisation", "17-immigration-integration", "18-europe-politique-etrangere"}
# Les fiches validées restent à leur place. Chaque vague ajoute trois thèmes par numéro croissant.
FULL_ORDER = tuple(tid for batch in (PILOT_THEMES, WAVE2_ADDITIONS, WAVE3_ADDITIONS,
                                    WAVE4_ADDITIONS, WAVE5_ADDITIONS, WAVE6_ADDITIONS)
                   for tid in sorted(batch))
ARGUMENTS = ("convergences", "divergences_et_hors_spectre", "angles_morts")
# Un signal de longueur déclenche une relecture. Le volume de preuves peut varier.
LENGTH_RATIO = 1.6
BIASED = re.compile(
    r"\b(?:extrême[ -](?:droite|gauche)|centre[ -](?:droit|gauche)|gauche radicale|droite radicale|"
    r"(?:parti|bloc|camp|formation) (?:de |du |d[’'])?(?:droite|gauche|centre)|solid|a_refaire|"
    r"populistes?|démagog\w*|irresponsables?|fantaisistes?|irréalistes?|courageu\w+|utopiqu\w*|"
    r"miraculeu\w+|scandaleu\w+|laxistes?|xénophob\w*|liberticides?|"
    r"pensée\s+floue|pensée\s+magique|sans\s+colonne\s+vertébrale)\b|"
    r"(?<![\d/])(?:[0-5](?:[.,]\d+)?)\s*/\s*5\b", re.I
)
F3_FINANCING_ONLY = re.compile(
    r"absence\s+de\s+financement|financement\s+non\s+précis|non\s+financ[ée]|sans\s+financement",
    re.I,
)
FORMATS = FormatChecker()


# L'installation minimale de jsonschema ne fournit pas toujours le format URI.
@FORMATS.checks("uri", raises=ValueError)
def http_uri(value):
    if not isinstance(value, str):
        return True
    if not re.fullmatch(r"[a-zA-Z0-9._~:/?#@!$&'()*+,;=%-]+", value):
        return False
    if re.search(r"%(?![a-fA-F0-9]{2})", value) or value.count("#") > 1:
        return False
    parsed = urlsplit(value)
    return (parsed.scheme in ("https", "http") and bool(parsed.hostname)
            and parsed.username is None and parsed.port is None
            and len(parsed.hostname) <= 253 and all(
                re.fullmatch(r"[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?", label)
                for label in parsed.hostname.split(".")))


def validator(root):
    schema = read_json(root / "schemas/alignement_politique.schema.json")
    Draft202012Validator.check_schema(schema)
    return Draft202012Validator(schema, format_checker=FORMATS)


def budgets(root, themes):
    result = {}
    for tid in sorted(themes):
        manifest = read_json(root / "themes" / tid / "manifest.json")
        require(manifest["theme_id"] == tid, f"Manifeste incohérent · {tid}")
        variants = manifest["variantes"]
        result[tid] = {
            v["id"]: {
                **v["impact_budgetaire_annuel_mdeur"],
                "_mecanismes": [m["nom"] for m in v.get("mecanismes_concrets", [])],
            }
            for v in variants
        }
        require(len(result[tid]) == len(variants) and 4 <= len(variants) <= 6,
                f"Identifiants ou cardinalité de variantes (4 à 6) · {tid}")
    return result


def transferable_budget(card, amounts):
    """Contrat R1 : retourne le budget transférable réconcilié ou None (jamais 0 ni interpolation par poids_pct)."""
    if card.get("statut_qualification") != "qualifiee_v3":
        return None
    link = card["rattachement_vision_france"]
    if link["mode"] in ("non_documente", "hors_spectre"):
        return None
    tb = link.get("transfert_budgetaire") or {}
    statut = tb.get("statut")
    if statut not in ("integral_transferable", "partiel_identifie"):
        return None
    # Même contrôle des mécanismes et des montants à la lecture et à la validation.
    try:
        verify_alignment(link, amounts, theme_id=card.get("theme_id"),
                         n_measures=len(card["mesures_phares"]) if "mesures_phares" in card else None)
    except ValueError:
        return None
    if statut == "integral_transferable":
        vid = link["ponderation_variantes"][0]["variante_id"]
        b = amounts[vid]
        dep = {lvl: Decimal(str(b[f"depenses_{lvl}"])) for lvl in LEVELS}
        rec = {lvl: Decimal(str(b[f"recettes_{lvl}"])) for lvl in LEVELS}
        solde = {lvl: rec[lvl] - dep[opp] for lvl, opp in zip(LEVELS, reversed(LEVELS))}
        return {"depenses": dep, "recettes": rec, "solde_net": solde}
    if statut == "partiel_identifie":
        table = tb.get("table_externe_reconciliee")
        if not table:
            return None
        return {
            flow: {lvl: Decimal(str(table[flow][lvl])) for lvl in LEVELS}
            for flow in ("depenses", "recettes", "solde_net")
        }
    return None


def verify_alignment(link, amounts, theme_id=None, *, n_measures=None, statut_qualification="qualifiee_v3"):
    require(link.get("chiffrage_interpole") is None,
            "Interpolation financière linéaire par poids_pct interdite (R1)")
    tb = link["transfert_budgetaire"]
    statut = tb["statut"]
    if statut_qualification == "indeterminee":
        require(statut in ("non_transferable", "indetermine") and tb.get("table_externe_reconciliee") is None,
                "Une fiche en statut_qualification='indeterminee' ne peut déclarer un transfert budgétaire actif (R1/R2)")
    reorientations = link.get("reorientations_f1", [])
    require(isinstance(reorientations, list), "reorientations_f1 doit être une liste")
    if link["mode"] == "non_documente":
        require(not reorientations, "Réorientation F1 interdite en mode non_documente")
        require(link.get("exclusions_f3", []) == [], "Exclusion F3 interdite en mode non_documente")
        require(link.get("ponderation_variantes") == [] and all(
            field in link and link[field] is None for field in (
                "hors_spectre_pct", "hors_spectre_etabli_pct", "indetermine_pct", "reoriente_inter_themes_pct"
            )), "Mode non_documente : pondération vide et masses nulles obligatoires (R3)")
        require(statut in ("non_transferable", "indetermine"),
                "Une fiche non documentée ne peut avoir de transfert budgétaire actif")
        require(tb.get("table_externe_reconciliee") is None,
                "Une fiche non documentée ne peut référencer de table externe")
        return
    if link["mode"] == "hors_spectre":
        require(statut in ("non_transferable", "indetermine") and tb.get("table_externe_reconciliee") is None,
                "Une fiche hors_spectre (aucune variante couverte) ne peut déclarer de transfert budgétaire actif (R1)")

    parts = link["ponderation_variantes"]
    weights = {p["variante_id"]: p["poids_pct"] for p in parts}
    require(len(weights) == len(parts), "Variante répétée")
    require(weights.keys() <= amounts.keys(), f"Variante hors thème · {weights.keys() - amounts.keys()}")

    hs = link.get("hors_spectre_etabli_pct")
    u = link.get("indetermine_pct")
    t = link.get("reoriente_inter_themes_pct")
    require(all(isinstance(value, (int, float, Decimal)) and not isinstance(value, bool)
                and 0 <= value <= 100 and value == int(value) for value in (hs, u, t)),
            "Masses documentées obligatoirement entières entre 0 et 100 (R3)")
    require(link["hors_spectre_pct"] == hs,
            "hors_spectre_pct doit égaler hors_spectre_etabli_pct (R3)")

    # Contrôles F3 (hors dénominateur des 4 masses, R3/R4)
    exclusions_f3 = link.get("exclusions_f3") or []
    f3_indices = set()
    for excl in exclusions_f3:
        idx = excl["mesure_index"]
        require(n_measures is None or 1 <= idx <= n_measures,
                f"exclusions_f3 : mesure_index {idx} hors bornes (1..{n_measures})")
        require(idx not in f3_indices, f"exclusions_f3 : mesure_index {idx} dupliqué")
        f3_indices.add(idx)
        if excl["code"] == "F3-L":
            require(not F3_FINANCING_ONLY.search(excl["identite_ou_contrainte"]),
                    "Une absence de financement ne peut jamais être classée F3-L (R4)")

    all_excluded_f3 = n_measures is not None and n_measures > 0 and len(f3_indices) == n_measures
    mass_total = sum(weights.values()) + hs + u + t
    if all_excluded_f3:
        require(mass_total == 0 and link["mode"] == "hors_spectre",
                "Si 100 % des mesures sont exclues F3, les 4 masses évaluables doivent valoir 0")
    else:
        require(mass_total == 100,
                "Conservation à 4 masses violée : somme des poids + HS_etabli + U_indetermine + T_reoriente != 100")

    # Contrôles F1 (unicité du propriétaire comptable par mesure_index, bornage, plafond par mesure et disjonction F3)
    n_evaluable = (n_measures - len(f3_indices)) if n_measures is not None else None
    max_per_measure = math.ceil(100 / n_evaluable) if (n_evaluable is not None and n_evaluable > 0) else 100
    if reorientations:
        require(t > 0, "Réorientation F1 sans masse positive documentée")
        f1_indices = set()
        for item in reorientations:
            idx = item["mesure_index"]
            require(n_measures is None or 1 <= idx <= n_measures,
                    f"reorientations_f1 : mesure_index {idx} hors bornes (1..{n_measures})")
            require(idx not in f1_indices,
                    f"Règle anti-double-comptage F1 : mesure_index {idx} déjà réorientée vers un propriétaire comptable")
            require(idx not in f3_indices,
                    f"Conflit F1/F3 : mesure_index {idx} ne peut être simultanément réorientée (F1) et exclue (F3)")
            poids = item["poids_pct"]
            require(isinstance(poids, (int, float, Decimal)) and not isinstance(poids, bool)
                    and 1 <= poids <= 100 and poids == int(poids),
                    f"reorientations_f1 : mesure_index {idx} exige un poids_pct entier positif")
            require(poids <= max_per_measure,
                    f"reorientations_f1 : mesure_index {idx} a poids_pct={item['poids_pct']} > plafond par mesure {max_per_measure} (100/{n_evaluable})")
            f1_indices.add(idx)
            if theme_id is not None:
                require(item["theme_cible"] != theme_id,
                        f"Réorientation F1 auto-référencée vers {theme_id}")
                require(item["proprietaire_comptable"] == item["theme_cible"],
                        "Règle anti-double-comptage F1 : proprietaire_comptable doit égaler theme_cible")
        require(sum(item["poids_pct"] for item in reorientations) == t,
                "Somme des reorientations_f1 différente de reoriente_inter_themes_pct")
    elif t > 0:
        require(False, "reoriente_inter_themes_pct > 0 exige reorientations_f1 explicites (anti-double-comptage F1)")

    # Contrôles R1 sur transfert_budgetaire et table_externe_reconciliee
    table = tb.get("table_externe_reconciliee")
    covered_mechs = set(tb.get("mecanismes_couverts") or [])
    if statut == "integral_transferable":
        require(link["mode"] == "unique" and len(parts) == 1 and parts[0]["poids_pct"] == 100
                and hs == 0 and u == 0 and t == 0,
                "integral_transferable exige mode unique à 100 % sans masse non couverte")
        require(tb["perimetre_identique"] is True and tb["financements_documentes"] is True
                and tb["calibrage_comparable"] is True and len(covered_mechs) >= 1,
                "integral_transferable exige périmètre, financements, calibrage et mécanismes documentés")
        vid = parts[0]["variante_id"]
        manifest_mechs = set(amounts[vid].get("_mecanismes") or [])
        require(manifest_mechs, f"Référentiel des mécanismes absent ou vide pour '{vid}'")
        unknown = covered_mechs - manifest_mechs
        missing = manifest_mechs - covered_mechs
        require(not unknown,
                f"integral_transferable : mécanisme(s) inconnu(s) du manifeste de '{vid}' : {sorted(unknown)}")
        require(not missing,
                f"integral_transferable exige une couverture exhaustive des mécanismes de '{vid}' "
                f"(manquants : {sorted(missing)} ; utiliser partiel_identifie pour une couverture partielle)")
        require(table is None, "integral_transferable n'utilise pas de table externe partielle")
    elif statut == "partiel_identifie":
        require(len(covered_mechs) >= 1, "partiel_identifie exige mecanismes_couverts")
        allowed_mechs = {m for vid in weights for m in (amounts[vid].get("_mecanismes") or [])}
        unknown_partial = covered_mechs - allowed_mechs
        require(not unknown_partial,
                f"partiel_identifie : mécanisme(s) absent(s) des variantes couvertes : {sorted(unknown_partial)}")
        if table is not None:
            lignes = table["lignes"]
            require(len(lignes) >= 1, "Table externe réconciliée sans ligne")
            seen_mech_pairs = set()
            for ligne in lignes:
                vid = ligne["variante_id"]
                mech = ligne["mecanisme"]
                require(vid in weights,
                        f"Table externe R1 : variante '{vid}' absente des ponderation_variantes couvertes")
                require(mech in covered_mechs,
                        f"Table externe R1 : mécanisme '{mech}' absent de transfert_budgetaire.mecanismes_couverts")
                manifest_mechs = amounts[vid].get("_mecanismes") or []
                require(mech in manifest_mechs,
                        f"Table externe R1 : mécanisme '{mech}' introuvable dans le manifeste de '{vid}'")
                pair = (vid, mech)
                require(pair not in seen_mech_pairs,
                        f"Table externe R1 : double compte détecté sur ({vid}, {mech})")
                seen_mech_pairs.add(pair)
                for flow in ("depenses", "recettes"):
                    vals = [Decimal(str(ligne[flow][lvl])) for lvl in LEVELS]
                    require(vals == sorted(vals), f"Bornes incohérentes dans table externe ({flow})")
            for level, opposite in zip(LEVELS, reversed(LEVELS)):
                dep_exp = sum(Decimal(str(l["depenses"][level])) for l in lignes)
                rec_exp = sum(Decimal(str(l["recettes"][level])) for l in lignes)
                solde_exp = rec_exp - sum(Decimal(str(l["depenses"][opposite])) for l in lignes)
                require(Decimal(str(table["depenses"][level])) == dep_exp,
                        f"Table externe depenses.{level} non réconciliée")
                require(Decimal(str(table["recettes"][level])) == rec_exp,
                        f"Table externe recettes.{level} non réconciliée")
                require(Decimal(str(table["solde_net"][level])) == solde_exp,
                        f"Table externe solde_net.{level} non réconcilié")
    else:
        require(table is None, f"Statut {statut} interdit toute table externe chiffrée")


def verify_card(card, actor, inputs, schema):
    error = next(schema.iter_errors(card), None)
    if error:
        raise ValueError(f"{error.json_path} · {error.message[:240]}")
    require(card["acteur_id"] == actor, "Acteur différent du nom du fichier")
    tid = card["theme_id"]
    require(tid in inputs, f"Thème hors périmètre · {tid}")
    link = card["rattachement_vision_france"]
    verify_alignment(
        link,
        inputs[tid],
        theme_id=tid,
        n_measures=len(card["mesures_phares"]),
        statut_qualification=card.get("statut_qualification", "indeterminee"),
    )
    require(date.fromisoformat(card["date_consultation"]) <= date.today(), "Consultation future")
    titles = []
    urls = set()
    for measure in card["mesures_phares"]:
        require(measure["date_source"] <= card["date_consultation"], "Source postérieure à la consultation")
        titles.append(" ".join(measure["intitule"].casefold().split()))
        for key in ("url_primaire", "url_chiffrage"):
            if key not in measure:
                continue
            url = urldefrag(measure[key]).url
            parts = urlsplit(url)
            require(parts.path.strip("/") or parts.query, "Page d’accueil au lieu d’une pièce précise")
            require(parts.hostname not in {"bit.ly", "tinyurl.com", "t.co", "webcache.googleusercontent.com",
                                           "web.archive.org", "r.jina.ai", "translate.google.com"},
                    f"URL intermédiaire · {url}")
            urls.add(url)
    require(len(set(titles)) == len(titles), "Intitulé de mesure répété")
    # Les titres bibliographiques restent fidèles aux auteurs, hors analyse de la rédaction.
    lines = titles + [line for key in ARGUMENTS for line in link[key]]
    for line in lines:
        hit = BIASED.search(line)
        require(not hit, f"Lexique ou notation à revoir · {hit[0] if hit else ''}")
    return urls, len(" ".join(lines))


def validate(root=ROOT, *, pilot=False, wave1=False, wave2=False, wave3=False, wave4=False, wave5=False):
    """Les modes historiques contrôlent leurs fiches dans les tableaux cumulés."""
    require(sum((pilot, wave1, wave2, wave3, wave4, wave5)) <= 1, "Choisir un seul périmètre")
    full = not any((pilot, wave1, wave2, wave3, wave4, wave5))
    cumulative = not (pilot or wave1)
    folder = root / "politique"
    registry = read_json(folder / "acteurs.json")["acteurs"]
    registered = {a["id"] for a in registry}
    schema = validator(root)
    require(len(registry) == len(registered) == 10 and all(a.get("statut_pilote") == "retenu" for a in registry) and
            registered == set(schema.schema["properties"]["acteur_id"]["enum"]),
            "Registre des dix acteurs incohérent")
    actors = PILOT_ACTORS if pilot else registered
    taxonomy = {t["id"] for t in read_json(root / "themes/taxonomy.json")["themes"]}
    if pilot or wave1:
        themes = PILOT_THEMES
    elif wave2:
        themes = WAVE2_THEMES
    elif wave3:
        themes = WAVE3_THEMES
    elif wave4:
        themes = WAVE4_THEMES
    elif wave5:
        themes = WAVE5_THEMES
    else:
        require(len(FULL_ORDER) == len(taxonomy) == 18 and set(FULL_ORDER) == taxonomy,
                "Périmètre complet incohérent avec la taxonomie")
        themes = taxonomy
    later_themes = set(FULL_ORDER) - themes
    require(themes <= taxonomy, "Thème inconnu dans le périmètre")
    inputs = budgets(root, themes)
    names = {p.stem for p in (folder / "alignements").glob("*.json")}
    errors, urls, lengths = [], set(), defaultdict(dict)
    if actors - names:
        errors.append(f"Acteurs manquants · {sorted(actors - names)}")
    if names - registered:
        errors.append(f"Acteurs hors périmètre · {sorted(names - registered)}")
    for actor in sorted(names & actors):
        try:
            cards = read_json(folder / "alignements" / f"{actor}.json")
            require(isinstance(cards, list), "Tableau de fiches attendu")
        except (ValueError, OSError) as exc:
            errors.append(f"{actor} · {exc}")
            continue
        seen = set()
        for i, card in enumerate(cards, 1):
            try:
                candidate = card.get("theme_id") if isinstance(card, dict) else None
                if isinstance(candidate, str) and candidate in later_themes:
                    continue
                if isinstance(candidate, str):
                    require(candidate in themes, f"Thème hors périmètre · {candidate}")
                links, size = verify_card(card, actor, inputs, schema)
                tid = card["theme_id"]
                require(tid not in seen, f"Thème répété · {tid}")
                if (wave1 or cumulative) and tid in PILOT_THEMES:
                    require(card["mesures_phares"], f"Mesures absentes · {tid}")
                    require(card["rattachement_vision_france"]["angles_morts"],
                            f"Angle mort absent · {tid}")
                if cumulative and tid not in PILOT_THEMES:
                    require(len(card["rattachement_vision_france"]["angles_morts"]) >= 1,
                            f"Au moins un angle mort attendu · {tid}")
                seen.add(tid)
                urls.update(links)
                if card["mesures_phares"]:
                    lengths[tid][actor] = size
            except ValueError as exc:
                errors.append(f"{actor} fiche {i} · {exc}")
        if themes - seen:
            errors.append(f"{actor} · thèmes manquants ou invalides · {sorted(themes - seen)}")
        elif full and len(cards) == len(FULL_ORDER) and tuple(c["theme_id"] for c in cards) != FULL_ORDER:
            errors.append(f"{actor} · ordre des thèmes différent de celui des vagues")
    for tid, sizes in sorted(lengths.items()):
        print(tid, "· caractères hors bibliographie ·", " ".join(f"{a}={n}" for a, n in sizes.items()))
        if max(sizes.values()) > min(sizes.values()) * LENGTH_RATIO:
            print(f"À relire · {tid} · rapport de longueurs supérieur à {LENGTH_RATIO}")
    if errors:
        raise ValueError("\n".join(errors))
    print(f"{len(actors)} acteurs · {len(actors) * len(themes)} fiches · {len(urls)} URL distinctes")
    return urls


def public_url(url):
    require(http_uri(url), "URL de redirection incorrecte")
    parts = urlsplit(url)
    records = socket.getaddrinfo(parts.hostname, None, type=socket.SOCK_STREAM)
    require(all(ipaddress.ip_address(row[4][0]).is_global for row in records), "Adresse non publique")


class PublicRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        public_url(newurl)
        return super().redirect_request(req, fp, code, msg, headers, newurl)


def probe(url):
    """GET réel avec lecture bornée, sans désactivation de TLS ni contournement des refus."""
    try:
        public_url(url)
        opener = build_opener(PublicRedirect())
        request = Request(url, headers={"User-Agent": "VisionFrance/2.0 (verification des sources publiques)"})
        try:
            response = opener.open(request, timeout=15)
        except HTTPError as exc:
            response = exc
        with response:
            status = response.status
            final = response.geturl()
            sample = response.read(8192)
        lower = sample.lower()
        challenge = any(token in lower for token in (b"just a moment...", b"cf-chl-",
                        b"javascript is required. please enable javascript", b"captcha-delivery.com"))
        if status in (404, 410):
            group = "morte"
        elif status == 403 or challenge:
            group = "bloquee"
        elif not (200 <= status < 300) or not sample:
            group = "erreur"
        elif (urlsplit(final).path in ("", "/") and not urlsplit(final).query
              or (urlsplit(url).path.lower().endswith(".pdf") and b"%PDF-" not in sample[:1024])):
            group = "redirection ou contenu inattendu"
        else:
            group = "OK"
        return {"statut": group, "http": status, "url_finale": final, "defi_automatique": challenge}
    except TimeoutError as exc:
        return {"statut": "erreur", "motif": str(exc), "delai_depasse": True}
    except (ValueError, OSError, HTTPException) as exc:
        return {"statut": "erreur", "motif": str(exc)}


def check_http(urls):
    """Un seul GET à la fois par hôte, puis un seul nouvel essai en cas de délai dépassé."""
    hosts = defaultdict(list)
    for url in sorted(set(urls)):
        hosts[urlsplit(url).hostname].append(url)

    def check_host(group):
        return {url: probe(url) for url in group}

    with ThreadPoolExecutor(max_workers=3) as pool:
        results = {url: row for group in pool.map(check_host, hosts.values()) for url, row in group.items()}
    return {url: probe(url) if row.get("delai_depasse") else row for url, row in sorted(results.items())}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    scope = parser.add_mutually_exclusive_group(required=True)
    scope.add_argument("--pilot", action="store_true", help="RN, LFI et DLF, trois thèmes")
    scope.add_argument("--wave1", action="store_true", help="Dix acteurs, thèmes 01, 06 et 12 uniquement")
    scope.add_argument("--wave2", action="store_true", help="Dix acteurs, thèmes 01, 02, 04, 05, 06 et 12")
    scope.add_argument("--wave3", action="store_true", help="Dix acteurs, neuf thèmes cumulés, dont 07, 08 et 11")
    scope.add_argument("--wave4", action="store_true", help="Dix acteurs, douze thèmes cumulés de 01 à 12")
    scope.add_argument("--wave5", action="store_true", help="Dix acteurs, quinze thèmes cumulés de 01 à 15")
    scope.add_argument("--full", action="store_true", help="Tous les acteurs retenus, 18 thèmes par fichier")
    parser.add_argument("--check-http", action="store_true", help="Distinguer les blocages des liens morts")
    args = parser.parse_args()
    try:
        urls = validate(pilot=args.pilot, wave1=args.wave1, wave2=args.wave2,
                        wave3=args.wave3, wave4=args.wave4, wave5=args.wave5)
        if args.check_http:
            checks = check_http(urls)
            for url, row in checks.items():
                print(row["statut"], row.get("http", row.get("motif")), url)
            counts = Counter(row["statut"] for row in checks.values())
            print("HTTP ·", dict(counts))
            if counts["bloquee"]:
                print("Accès bloqué · vérifier le contenu indépendamment. Aucun succès HTTP présumé.")
            require(not (counts.keys() - {"OK", "bloquee"}), "Échec de vérification HTTP")
    except (ValueError, OSError, KeyError) as exc:
        print(exc, file=sys.stderr)
        return 1
    print("PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
