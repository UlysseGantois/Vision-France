"""Fictions en mémoire et saisies sur copies temporaires, sans fiches partisanes."""
from decimal import Decimal as D
from copy import deepcopy
import json
from pathlib import Path
import re
import subprocess

import pytest
from jsonschema import ValidationError

from synthese.v3.b1 import verifier as b, contrat, originaux, saisir


@pytest.fixture
def jeu():
    # Les séances suivantes peuvent ajouter des avis. Rejouer les mutations
    # sur le seul historique de départ, sans modifier le registre du porteur.
    args = b.charger()
    d = args[-1]
    cibles = b.lot.lire(b.ICI / "migration.json")["avis_migres"]
    d["avis"] = {c: d["avis"][c][:2 if c == "I-06-03-1" else 1] for c in cibles}
    return args


def test_registre_courant_et_sorties():
    args = b.charger()
    pages, _ = saisir.controler(args)
    saisir.verifier_version(b.ICI, args[-1], pages)



def avis(d, cible, decision):
    d["avis"].setdefault(cible, []).append({
        "par": "Fiction de test", "date": "2026-12-31", "motif": "Simulation en mémoire",
        "origine": "Test", "decision": decision, "empreinte": b.empreintes(d)[cible]})


@pytest.mark.parametrize("erreur", [
    "accès vaut gain", "question vaut programme", "silence vaut opposition",
    "ressemblance finance", "réception vaut attribution", "extrait confirmé",
    "hors périmètre", "vision étrangère", "version supprimée", "ambiguïté supprimée",
    "effet confondu avec texte", "sans objection", "refus sans motif", "même motif",
    "confusion règle et incidence", "appui manquant", "montant du socle inventé",
])
def test_rejet(jeu, erreur):
    _, _, d = jeu
    m, p = d["mesures"], d["passages"]
    socle = m["06-03"]["lectures"][0]
    match erreur:
        case "accès vaut gain":
            socle["gain_garanti"] = True
        case "question vaut programme":
            m["06-06"]["portee"] = "programme"
        case "silence vaut opposition":
            socle["opposition"] = True
        case "ressemblance finance":
            m["01-02"]["transfert_budgetaire"] = True
        case "réception vaut attribution":
            p["vie"]["attribution"] = "confirmée"
        case "extrait confirmé":
            avis(d, "A-minimum", "confirmée")
        case "hors périmètre":
            d["pieces"]["budget"]["acteur"] = "acteur-fictif"
        case "vision étrangère":
            m["06-08"]["lectures"][0]["liens"]["europe-des-nations"] = deepcopy(m["18-04"]["lectures"][0]["liens"]["europe-des-nations"])
        case "version supprimée":
            m["18-03"]["lectures"].pop()
        case "ambiguïté supprimée":
            m["06-05"]["lectures"].pop()
        case "effet confondu avec texte":
            p["prix"]["fond"] = "ambigu"
        case "sans objection":
            socle["objection"] = " "
        case "refus sans motif":
            del socle["refus"]
        case "même motif":
            liens = m["01-02"]["lectures"][0]["liens"]
            liens["chaleur-collective-et-eau"] = liens["contrats-flexibilite"]
        case "confusion règle et incidence":
            del m["12-01"]["incidence"]["mecanisme"]
        case "appui manquant":
            m["12-01"]["lectures"][0]["appuis"].append("absent")
        case "montant du socle inventé":
            m["06-03"]["cout"] = "financé par P1"
    with pytest.raises((ValueError, ValidationError)):
        b.valider(*jeu)



USINE = "I-18-04-1"
COALITION = "L-18-04-1-autonomie-strategique-multipolaire"
NATIONS = "L-18-04-1-europe-des-nations"
POMPE = "L-12-01-1-bascule-production-consommation"


def perimes(d):
    return {k for k, v in b.etats(d).items() if v.startswith("à réexaminer")}


def test_migration_et_absence_de_deduction(jeu):
    d = jeu[-1]
    b.valider(*jeu)
    b.verifier_migration(d, rejouer=True)
    b.verifier_visions(d)
    etats = b.etats(d)
    assert not perimes(d)
    assert len(etats) == 18 + 19 + 12
    assert {k: v for k, v in etats.items() if v != "hors séance"} == {
        **{"A-" + k: "confirmée" for k in ("vie", "age", "universel", "front", "retrait")},
        "A-taux": "en attente", "A-prix": "en attente",
        "I-06-05-1": "conserver", "I-06-05-2": "conserver", "I-06-03-1": "conserver",
        USINE: "conserver", COALITION: "conserver", NATIONS: "conserver",
        "I-12-01-1": "en attente", POMPE: "accord de principe"}
    ancien, actuel = d["avis"]["I-06-03-1"]
    assert ancien["decision"] == "corriger" and ancien["date"] == "2026-12-31"
    assert actuel["date"] == "2027-01-01" and ancien["empreinte"] != actuel["empreinte"]
    assert sum(map(len, d["avis"].values())) == 16
    assert etats["I-06-09-1"] == "hors séance"
    assert d["passages"]["vie"]["fond"] == "ambigu"
    assert {v["type"] for _, _, l in b.lignes(d) for v in l["liens"].values()} == b.TYPES.keys()


@pytest.mark.parametrize("champ", ["raison", "limite", "type", "preuve_vision"])
def test_un_seul_lien(jeu, champ):
    d = jeu[-1]
    lien = d["mesures"]["18-04"]["lectures"][0]["liens"]["europe-des-nations"]
    lien[champ] = {"type": "convergence_conditionnelle", "preuve_vision": "0"*64}.get(champ, "Correction")
    b.valider(*jeu)
    assert perimes(d) == {NATIONS}
    assert b.etats(d)[COALITION] == b.etats(d)[USINE] == "conserver"
    if champ == "preuve_vision":
        with pytest.raises(ValueError, match=NATIONS):
            b.verifier_visions(d)
    avis(d, NATIONS, "suspendre")
    b.valider(*jeu)
    assert b.etats(d)[NATIONS] == "suspendre" and not perimes(d)
    assert d["avis"][NATIONS][0]["decision"] == "conserver"
    aller, retour = b.rendre(d)["lectures.md"].split(b.ancre("visions"))
    assert all("Avis sur ce lien · **suspendre**" in texte for texte in [aller, retour])


@pytest.mark.parametrize("objet,attendu", [
    ("http", set()), ("sondage", set()), ("ordre", set()),
    ("lecture", {USINE, COALITION, NATIONS}),
    ("résumé", {USINE, COALITION, NATIONS}),
    ("original", {"A-retrait", USINE, COALITION, NATIONS}),
    ("intégralité", {"A-front", "A-retrait", USINE, COALITION, NATIONS}),
    ("rôles", {USINE, COALITION, NATIONS}),
    ("appui", {"A-retrait", USINE, COALITION, NATIONS}),
    ("version", {"A-front", "A-retrait", USINE, COALITION, NATIONS}),
    ("âge", {"A-age", "I-06-05-1", "I-06-05-2"}),
    ("camille", {"I-06-03-1", "I-06-05-1", "I-06-05-2"}),
    ("alternative", {"I-06-05-1"}),
    ("dispositif", {"A-taux", "I-12-01-1", POMPE}),
])
def test_peremption_ciblee(jeu, objet, attendu):
    d = jeu[-1]
    p, ms = d["passages"], d["mesures"]
    l = ms["18-04"]["lectures"][0]
    avant = b.empreintes(d)
    match objet:
        case "http":
            d["pieces"]["liste"]["acces"] = "403"
        case "sondage":
            p["front"]["sondage"] += " Autre piste."
        case "ordre":
            ms["06-05"]["lectures"].reverse()
        case "lecture":
            l["objection"] += " Correction."
        case "résumé":
            p["retrait"]["contexte"] += " Autre phrase voisine."
        case "original":
            p["retrait"]["original"] = "0"*64
        case "intégralité":
            d["pieces"]["liste"]["lecture"] = "extrait indexé"
        case "rôles":
            l["passage"], l["appuis"] = "retrait", ["front"]
        case "appui":
            p["retrait"]["extrait"] += " Suite."
        case "version":
            d["pieces"]["liste"]["date"] = "Autre version"
        case "âge":
            d["pieces"]["campagne"]["url"] = "https://example.org/correction"
            assert avant["I-06-09-1"] != b.empreintes(d)["I-06-09-1"]
            assert b.etats(d)["I-06-09-1"] == "hors séance"
        case "camille":
            d["situations"]["camille"] += " Autre hypothèse."
        case "alternative":
            ms["06-05"]["lectures"][0]["effet"] += " À vérifier."
        case "dispositif":
            p["taux"]["repere"] += " Rectificatif."
    b.valider(*jeu)
    assert perimes(d) == attendu
    if objet == "appui":
        sorties = b.rendre(d)
        aller, retour = sorties["lectures.md"].split(b.ancre("visions"))
        for texte in (aller, retour, sorties["relecture.md"]):
            assert "à réexaminer" in texte
            assert "Lien expressément conservé" not in texte


@pytest.mark.parametrize("erreur", [
    "perte", "faux visa", "accord définitif", "condition perdue", "soutien",
    "type manquant", "score", "lien forcé", "fusion", "id inconnu", "mauvaise page",
])
def test_garde_fous_v2(jeu, erreur):
    d = jeu[-1]
    l = d["mesures"]["12-01"]["lectures"][0]
    lien = next(iter(l["liens"].values()))
    match erreur:
        case "perte":
            del d["avis"]["A-age"]
        case "faux visa":
            d["avis"]["I-06-03-1"][0]["decision"] = "conserver"
        case "accord définitif":
            avis(d, POMPE, "conserver")
        case "condition perdue":
            del d["avis"][POMPE][0]["condition"]
        case "soutien":
            lien["type"] = "priorite_commune"
        case "type manquant":
            del lien["type"]
        case "score":
            lien["score"] = 1
        case "lien forcé":
            lecture = d["mesures"]["06-03"]["lectures"][0]
            del lecture["refus"]
            lecture["liens"]["retraite-soixante-deux-ans"] = lien
        case "fusion":
            l["appuis"] = []
        case "id inconnu":
            d["avis"]["A-inconnu"] = d["avis"]["A-age"]
        case "mauvaise page":
            d["cas"]["pompe"][2] = "../autre.md"
    with pytest.raises((ValueError, ValidationError)):
        b.valider(*jeu)


def test_contrat_generique_sans_pilote(jeu):
    _, schema, d = jeu
    # Une seule fiction, sans registre, question ou acteur réel supplémentaire.
    d["avis"] = {}
    d["cas"] = {"cas": ["02-fictif", "Question", "page.md"]}
    d["situations"] = {"cas": "Hypothèse"}
    d["pieces"] = {"source": dict(d["pieces"]["edf"], acteur="fiction", nature="note")}
    d["passages"] = {"extrait": dict(d["passages"]["edf"], piece="source")}
    m = d["mesures"]["01-01"]
    m.update(cas="cas", portee="note")
    m["lectures"][0].update(id="02-01-1", passage="extrait", questions=[])
    d["mesures"] = {"02-01": m}
    contrat.valider_format(schema, d, {"02": {"fiction"}}, {"02-fictif": []}, {"02-fictif": set()})


def test_cartes_autonomes(jeu):
    d = jeu[-1]
    file = b.rendre(d)["relecture.md"]
    assert file.count("<details>") == file.count("</details>") == len(b.CARTES)
    for titre, codes in b.CARTES:
        carte = file.split(b.ancre("carte-" + codes[0]))[1].split("</details>")[0]
        avant, apres = carte.split("<details>")
        assert titre in avant and "Avant de déplier" in avant
        for terme in ("Avis éditorial", "Objection", "confirmée", "corriger", "contre-exemple", "conserver**"):
            assert terme not in avant
        for cle, m, l in b.lignes(d):
            if cle.rsplit("-", 1)[0] not in codes:
                continue
            assert d["situations"][m["cas"]] in avant
            for k in b.sources(l):
                p, s = d["passages"][k], b.piece(d, k)
                assert all(x in avant for x in (b.adresse(d,k), s["auteur"], s["date"], p["repere"],
                                               p["extrait"], p["contexte"], p["recherche"]))
            assert l["objection"] in apres and f'Texte principal** · A-{l["passage"]}' in apres
    assert "Lecture directe" in file or "lecture directe à compléter" in file
    assert "Contexte** · A-retrait" in file and "Contexte** · A-prix" in file
    assert "Nouvelle rédaction proposée" not in file and "Rédaction simplifiée adoptée" in file
    assert "ne pas la ressaisir" in file


def test_coherence_des_parcours(jeu):
    d = jeu[-1]
    b.valider(*jeu)
    sorties = b.rendre(d)
    b.verifier_liens(sorties)
    guide, retour = sorties["lectures.md"].split(b.ancre("visions"))
    file = sorties["relecture.md"]
    for k in d["passages"]:
        assert file.count(b.ancre(k)) == 1
    for cle, m, l in b.lignes(d):
        bloc = guide.split(b.ancre(cle))[1].split("<a id=")[0]
        assert f'](#{m["cas"]})' in bloc
        for v, lien in l["liens"].items():
            inverse = retour.split(b.ancre(v))[1].split("<a id=")[0]
            assert f"](#{v})" in bloc and f"](#{cle})" in inverse
            for x in (lien["raison"], lien["limite"], b.TYPES[lien["type"]], l["objection"]):
                assert x in bloc and x in inverse
        if not l["liens"]:
            assert l["refus"] in bloc and f"](#{cle})" not in retour
    assert ".pdf#page=20)" in file.split(b.ancre("retrait"))[1] and ".pdf#page=20)" in retour
    for texte in (guide, retour, file):
        assert "**Contre-exemple · divergence**" in texte and "accord de principe" in texte
        assert d["avis"][POMPE][0]["condition"] in texte
        assert "Le type proposé reste à relire" in texte
    inverse = retour.split(b.ancre("bascule-production-consommation"))[1].split("<a id=")[0]
    assert all(x in inverse for x in ("Limite.", "en attente", "accord de principe",
                                      d["avis"][POMPE][0]["condition"], "Aucun soutien déduit"))
    for a, r in [(guide.replace("Contre-exemple · divergence", "Soutien"), retour),
                 (guide, retour.replace("Contre-exemple · divergence", "Soutien"))]:
        with pytest.raises(ValueError, match="Divergence"):
            b.verifier_liens(dict(sorties, **{"lectures.md": a + b.ancre("visions") + r}))


def test_pages_citoyennes(jeu):
    b.valider(*jeu)
    pages = {k: (b.ICI / nom).read_text("utf8") for k, nom in b.PAGES.items()}
    for fragment in ("retraités", "sans condition", "conserver", "pensions déjà liquidées",
                     "s’il cotise encore", "elle ne gagne rien"):
        assert fragment in pages["camille"]
    assert "160 trimestres" in pages["noe"] and "taux plein" in pages["noe"]
    assert "juillet" in pages["barrage"] and "août" in pages["barrage"]
    assert "incompatible" in pages["usine"] and "Aucun versement" in pages["usine"]
    assert "Contre-exemple · divergence" in pages["pompe"] and "Lecture directe en attente" in pages["pompe"]
    assert "Rapprochement suspendu" in (b.ICI / "../lot06/preuves.md").read_text("utf8")


def test_temoin_editorial_et_limite_du_schema(jeu):
    d = jeu[-1]
    page = b.rendre(d)["lectures.md"]
    for fragment in ("part égale des 900 € de Camille, elle ne gagne rien", "aucun engagement collectif",
                     "Aucun ordre de conserver", "Aucun financement transféré",
                     "La décision négative demeure", "le même plein devient plus cher"):
        assert fragment in page
    # Une assertion mensongère en prose peut être structurellement valide.
    d["mesures"]["06-03"]["lectures"][0]["effet"] = "L’accès garantit un gain."
    b.valider(*jeu)
    assert "L’accès garantit un gain." in b.rendre(d)["lectures.md"]
    assert perimes(d) == {"I-06-03-1"}


def test_prix_et_recettes():
    ttc = D("1.80") * 40
    base = ttc / D("1.20")
    gain = base * (D(".20") - D(".055"))
    assert gain == D("8.70")
    prix = [ttc - part * gain for part in (1, D(".5"), 0)]
    assert prix == [D("63.30"), D("67.65"), D("72")]
    assert [round(x / D("1.055"), 2) for x in prix] == [60, D("64.12"), D("68.25")]
    texte = (b.ICI / "12.md").read_text("utf8")
    assert all(x in texte for x in ("8,70 €", "4,35 €", "68,25 €", "64,12 €", "63,30 €"))


def test_integrite_des_textes_de_depart(jeu):
    d = jeu[-1]
    trace = b.lot.lire(b.ICI / "migration.json")
    original = json.loads(subprocess.check_output(
        ["git", "show", trace["base"] + ":synthese/v3/b1/exemples.json"], cwd=b.ICI))
    assert d["pieces"] == original["pieces"]
    assert d["cas"] == original["cas"]
    for k, passage in original["passages"].items():
        assert d["passages"][k]["extrait"] == passage["extrait"]
    for cle, m, l in b.lignes(d):
        code, i = cle.rsplit("-", 1)
        precedent = original["mesures"][code]["lectures"][int(i)-1]
        if cle == "06-03-1":
            # La seule substitution autorisée est celle du 1er janvier.
            revision = {k: l[k] for k in ("sens", "objection", "effet")}
            texte = " ".join(revision.values())
            revue = (b.V3 / "REVUE_V3-3-post-calibration.md").read_text("utf8")
            assert texte.replace("“conserver”", "« conserver »") in revue
            for nom in ("README.md", "preuves.md"):
                assert texte in (b.V3 / "lot06" / nom).read_text("utf8").replace("\n\n", " ")
            precedent = dict(precedent, **revision)
        liens = {v: [x["raison"], x["limite"]] for v, x in l["liens"].items()}
        assert {k: v for k, v in dict(l, liens=liens).items() if k != "id"} == precedent


def test_paragraphe_manquant_ou_modifie(jeu):
    d = jeu[-1]
    assert set(originaux.PLAGES) == {k for k, p in d["passages"].items() if "original" in p}
    assert "Original non reçu" in originaux.preparer(d, {})
    original = "Et concernant nos retraités, aucune retraite fictive. Et c'est le minimum vital."
    html = f"<script>{original} Autre version.</script><p>{original}</p>".encode()
    assert originaux.extraire("vie", html) == [original]
    with pytest.raises(ValueError, match="A-vie"):
        originaux.preparer(d, {"vie": [original]})
    d["passages"]["vie"]["original"] = b.h([original])
    carte = originaux.preparer(d, {"vie": [original]}).split("<details>")[0]
    assert original in carte and d["passages"]["vie"]["contexte"] not in carte
    assert perimes(d) == {"A-vie", "I-06-05-1", "I-06-05-2"}
    with pytest.raises(ValueError, match="ambiguë"):
        originaux.extraire("vie", html + original.replace("fictive", "différente").encode())


@pytest.fixture
def copie(tmp_path, jeu):
    d = jeu[-1]
    pages = b.rendre(d)
    for nom, texte in {**pages, "exemples.json": json.dumps(d, ensure_ascii=False)}.items():
        (tmp_path / nom).write_text(texte, encoding="utf8")
    return tmp_path


def simuler(monkeypatch, copie, jeu, code, *reponses):
    entrees = iter(["Première impression", "Test local", *reponses, ""])
    monkeypatch.setattr("builtins.input", lambda invite: next(entrees))
    codes = next(c for _, c in b.CARTES if c[0] == code)
    saisir.seance(copie, jeu, codes)
    resultat = b.lot.lire(copie / "exemples.json")
    pages, _ = saisir.controler((*jeu[:2], resultat))
    saisir.verifier_version(copie, resultat, pages)
    return resultat


def test_saisie_progressive_et_dissociation(monkeypatch, copie, jeu, capsys):
    avant = jeu[-1]
    apres = simuler(monkeypatch, copie, jeu, "18-04", "5", "3", "Second lien seul", "oui")
    assert "Aperçu" in capsys.readouterr().out
    assert b.etats(apres)[NATIONS] == "suspendre"
    assert apres["avis"][NATIONS][:-1] == avant["avis"][NATIONS]
    assert apres["avis"][COALITION] == avant["avis"][COALITION]
    assert b.etats(apres)[USINE] == "conserver"
    assert "Le type proposé reste à relire" not in b.rendre(apres)["lectures.md"].split(
        "Second lien seul", 1)[1].split("\n\n")[0]
    reprise = simuler(monkeypatch, copie, (*jeu[:2], apres), "18-04", "4", "4", "Pièce à revoir", "oui")
    assert b.etats(reprise)[COALITION] == "en attente"
    assert reprise["avis"][NATIONS] == apres["avis"][NATIONS]


def test_saisie_en_chaine_sur_copie(monkeypatch, copie, jeu):
    d = simuler(monkeypatch, copie, jeu, "01-02", "1", "1", "Pièce lue", "oui",
                "2", "1", "Interprétation examinée", "oui",
                "3", "1", "Lien retenu", "oui", "4", "3", "Lien distinct", "oui")
    assert [b.etats(d)[c] for c in saisir.objets(d, ["01-02"])] == [
        "confirmée", "conserver", "conserver", "suspendre"]
    assert len(d["avis"]) == len(jeu[-1]["avis"]) + 4
    assert "Le type proposé reste à relire" not in b.rendre(d)["relecture.md"].split(
        b.ancre("carte-01-02"))[1].split("</details>")[0]


def test_dependances_et_copie_absente(monkeypatch, copie, jeu, capsys):
    for code, reponses, actifs in [
        ("06-09", ["1", "3"], ["I-06-05-1", "I-06-05-2"]),
        ("18-04", ["3", "3"], [COALITION, NATIONS]),
        ("06-06", ["1", "1", "non"], ["Confirmation annulée"]),
    ]:
        assert simuler(monkeypatch, copie, jeu, code, *reponses) == jeu[-1]
        message = capsys.readouterr().out.split("</summary>")[-1]
        assert all(x in message for x in actifs)
        if code != "06-06":
            assert "Réviser d’abord les avis dépendants · " + ", ".join(actifs) in message


def test_verrou_et_reexamen(monkeypatch, copie, jeu):
    d = jeu[-1]
    verrou = copie / ".saisie-b1.tmp"
    verrou.touch()
    with pytest.raises(FileExistsError):
        simuler(monkeypatch, copie, jeu, "01-01", "1", "1", "Test", "oui")
    assert verrou.exists() and b.lot.lire(copie / "exemples.json") == d
    verrou.unlink()
    d["mesures"]["18-04"]["lectures"][0]["liens"]["europe-des-nations"]["raison"] += " Correction."
    assert perimes(d) == {NATIONS}
    for nom, texte in {**b.rendre(d), "exemples.json": json.dumps(d)}.items():
        (copie / nom).write_text(texte, encoding="utf8")
    apres = simuler(monkeypatch, copie, jeu, "18-04", "5", "1", "Nouvelle lecture", "oui")
    assert not perimes(apres) and apres["avis"][NATIONS][:-1] == d["avis"][NATIONS]
    assert apres["avis"][NATIONS][-1]["empreinte"] != d["avis"][NATIONS][-1]["empreinte"]


def test_file_de_reprise(jeu):
    d = jeu[-1]
    guide = (b.ICI / "README.md").read_text("utf8").split("## Pour une relecture")[0]
    groupes = guide.split("### ")[1:]
    assert len(groupes) == 3
    cibles = set()
    for groupe, acces, nombre in zip(groupes, ["document reçu", "403", "maintenance"], [5, 4, 1], strict=True):
        codes = re.findall(r"relecture.md#carte-(\d\d-\d\d)", groupe.split("**Hors des dix")[0])
        assert len(codes) == nombre
        for code in codes:
            objets = saisir.objets(d, next(c for _, c in b.CARTES[4:] if c[0] == code))
            assert {b.piece(d, c[2:])["acces"] for c in objets if c.startswith("A-")} == {acces}
            cibles.update(objets)
    assert cibles & d["avis"].keys() == {"A-age"}
    assert cibles - d["avis"].keys() == {c for c, e in b.etats(d).items() if e == "hors séance"}


def test_saisie_attente_condition_et_annulation(monkeypatch, copie, jeu):
    d = simuler(monkeypatch, copie, jeu, "12-01",
                "1", "2", "Copie absente", "oui", "2", "1", "Sans suite", "",
                "3", "3", "Dispositif manquant", "oui",
                "4", "4", "Comparaison fictive", "Uniquement si explicite", "oui")
    assert d["avis"]["A-prix"] == jeu[-1]["avis"]["A-prix"]
    for cible in ("A-taux", "I-12-01-1", POMPE):
        assert d["avis"][cible][:-1] == jeu[-1]["avis"][cible]
        assert d["avis"][cible][-1]["empreinte"] == b.empreintes(d)[cible]
    assert b.etats(d)["A-taux"] == b.etats(d)["I-12-01-1"] == "en attente"
    assert d["avis"][POMPE][-1]["condition"] == "Uniquement si explicite"
    assert b.rendre(d)["lectures.md"].count("Uniquement si explicite") == 2


@pytest.mark.parametrize("modification", ["passage", "page", "autre avis"])
def test_changement_pendant_apercu(monkeypatch, copie, jeu, modification):
    entrees = iter(["", "Fiction", "1", "1", "Contrôlé"])
    attendu = {}

    def repondre(invite):
        if "Taper oui" not in invite:
            return next(entrees)
        autre = deepcopy(jeu[-1])
        if modification == "page":
            (copie / "relecture.md").write_text("Carte différente", encoding="utf8")
        else:
            if modification == "passage":
                autre["passages"]["edf"]["extrait"] += " Mise à jour."
            else:
                avis(autre, "A-edf", "en attente")
            (copie / "exemples.json").write_text(json.dumps(autre), encoding="utf8")
            for nom, contenu in b.rendre(autre).items():
                (copie / nom).write_text(contenu, encoding="utf8")
        attendu.update({p: p.read_bytes() for p in copie.iterdir()})
        return "oui"

    monkeypatch.setattr("builtins.input", repondre)
    with pytest.raises(ValueError, match="Version modifiée"):
        saisir.seance(copie, jeu, ["01-01"])
    assert attendu == {p: p.read_bytes() for p in copie.iterdir()}


def test_avis_perime_et_echec_ecriture(monkeypatch, copie, jeu):
    d = jeu[-1]
    avant = {p: p.read_bytes() for p in copie.iterdir()}
    a = dict(d["avis"]["A-age"][0], motif="Autre lecture")
    with pytest.raises(ValueError, match="Avis périmé"):
        saisir.enregistrer(copie, jeu, b.rendre(d), "A-edf", a)
    remplacer = Path.replace

    def panne(fichier, destination):
        if fichier.name == "exemples.json":
            raise PermissionError("Fichier indisponible")
        return remplacer(fichier, destination)

    monkeypatch.setattr(Path, "replace", panne)
    with pytest.raises(PermissionError):
        simuler(monkeypatch, copie, jeu, "01-01", "1", "1", "Test", "oui")
    assert avant == {p: p.read_bytes() for p in copie.iterdir()}


def blocs_fictifs(d):
    pages = b.rendre(d)
    aller, retour = pages["lectures.md"].split(b.ancre("visions"))
    yield pages["relecture.md"].split(b.ancre("carte-18-02"))[1].split("</details>")[0]
    yield aller.split(b.ancre("18-02-1"))[1].split("<a id=")[0]
    yield retour.split(b.ancre("europe-des-nations"))[1].split("[Mesure fictive]")[1].split("[Revoir ma question]")[0]


@pytest.fixture
def fiction(jeu):
    d = jeu[-1]
    s = b.piece(d, "arbitrer")
    s.update(auteur="Auteur fictif", url="https://example.org/fiction")
    d["passages"]["arbitrer"].update(extrait="Choisir la voie A ou B", recherche="voie", contexte="Texte fictif")
    m = d["mesures"]["18-02"]
    m["mesure"] = "Mesure fictive"
    for i, l in enumerate(m["lectures"]):
        l.update(sens="Lecture fictive", objection="Portée contestable", effet=f"Voie {'AB'[i]}")
        l["liens"]["europe-des-nations"].update(type="divergence_contre_exemple",
                                               raison="L’autre texte exclut ce choix.", limite="Cas fictif.")
    b.valider(*jeu)
    return d


def test_divergence_et_cout_absent_sur_les_trois_vues(fiction):
    for bloc in blocs_fictifs(fiction):
        assert "Auteur fictif" in bloc and "**Contre-exemple · divergence**" in bloc
        assert "aucun soutien déduit" in bloc
        assert not re.search(r"soutien|adhésion|convergence|priorité commune|mécanisme commun",
                             bloc.replace("aucun soutien déduit", ""), re.I)
        assert "Coût propre non établi pour ce cas" in bloc
        assert not re.search(r"\b0(?:[,.]0+)?\s*(?:€|Md|euros?)|coût (?:propre )?(?:nul|gratuit|0)", bloc, re.I)


@pytest.mark.parametrize("champ,valeur", [("montant_scenario", "987,65 Md€"),
                                         ("condition_scenario", "Si le seuil fictif est franchi")])
def test_aucun_transfert_vers_acteur(jeu, fiction, champ, valeur):
    m = fiction["mesures"]["18-02"]
    l = m["lectures"][0]
    initial = b.rendre(fiction)
    for objet in (b.piece(fiction, "arbitrer"), m, l, l["liens"]["europe-des-nations"]):
        objet[champ] = valeur
        with pytest.raises(ValidationError):
            b.valider(*jeu)
        assert b.rendre(fiction) == initial
        del objet[champ]


def test_source_incomplete_et_ambiguite_apres_confirmation(jeu, fiction):
    s = b.piece(fiction, "arbitrer")
    s.update(lecture="extrait indexé", acces="403")
    avis(fiction, "A-arbitrer", "en attente")
    b.valider(*jeu)
    for bloc in blocs_fictifs(fiction):
        assert "extrait indexé" in bloc and "attribution non confirmée" in bloc
        assert "ambigu" not in bloc and "Lecture provisoire" in bloc
    s.update(lecture="texte intégral", acces="document reçu")
    avis(fiction, "A-arbitrer", "confirmée")
    b.valider(*jeu)
    for bloc in blocs_fictifs(fiction):
        assert "**confirmée**" in bloc and "texte ambigu" in bloc
        assert "attribution non confirmée" not in bloc and "hors séance" in bloc
