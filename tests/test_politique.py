"""Vérifications hors ligne du pilote et des vagues politiques."""
from fractions import Fraction
from io import BytesIO
from urllib.error import HTTPError

import pytest

from scripts import validate_politique as vp
from scripts.export_variantes_compact import export


WAVES = {1: vp.PILOT_THEMES, 2: vp.WAVE2_ADDITIONS, 3: vp.WAVE3_ADDITIONS,
         4: vp.WAVE4_ADDITIONS, 5: vp.WAVE5_ADDITIONS, 6: vp.WAVE6_ADDITIONS}
OUT_OF_SCOPE = "19-theme-inconnu"


def validate_wave(wave):
    return vp.validate() if wave == 6 else vp.validate(**{f"wave{wave}": True})


@pytest.mark.parametrize("wave", WAVES)
def test_vague_et_fractions(wave):
    inventory = vp.read_json(vp.ROOT / f"politique/sources/vague_{wave}_inventaire.json")
    index = vp.read_json(vp.ROOT / "politique/sources/variantes_compact.json")
    actors = {a["id"] for a in vp.read_json(vp.ROOT / "politique/acteurs.json")["acteurs"]}
    if wave == 1:
        actors -= vp.PILOT_ACTORS
    themes = WAVES[wave]
    cards = {(actor, card["theme_id"]): card for actor in actors
             for card in vp.read_json(vp.ROOT / f"politique/alignements/{actor}.json")
             if card["theme_id"] in themes}
    assert len(cards) == len(inventory["fiches"]) == (21 if wave == 1 else 30)
    urls = vp.validate(pilot=True) if wave == 1 else vp.validate(**{f"wave{wave - 1}": True})
    for entry in inventory["fiches"]:
        tid = entry["theme_id"]
        card = cards.pop((entry["acteur_id"], tid))
        link = card["rattachement_vision_france"]
        measures = card["mesures_phares"]
        assert entry["recherche"].strip()
        assert len(entry["preuves"]) == len(measures) and all(entry["preuves"])
        if link["mode"] == "non_documente":
            assert not measures and not entry["fractions"] and link["hors_spectre_pct"] is None
            continue
        for item in measures:
            urls.update(vp.urldefrag(item[key]).url for key in ("url_primaire", "url_chiffrage") if key in item)
        # Reconstituer chaque part exacte avant d’attribuer les points d’arrondi.
        totals = {v["id"]: Fraction(0) for v in index[tid]}
        totals["hors_spectre"] = Fraction(0)
        unit = Fraction(1, len(measures))
        assert len(entry["fractions"]) == len(measures)
        for allocation in entry["fractions"]:
            covered = Fraction(0)
            for vid, raw in allocation.items():
                part = Fraction(raw)
                assert vid != "hors_spectre" and part / unit in (Fraction(1, 4), Fraction(1, 2), Fraction(3, 4), 1)
                totals[vid] += part
                covered += part
            assert covered <= unit
            totals["hors_spectre"] += unit - covered
        points = {k: int(v * 100) for k, v in totals.items()}
        order = sorted(totals, key=lambda k: totals[k] * 100 - points[k], reverse=True)
        for k in order[:100 - sum(points.values())]:
            points[k] += 1
        assert points.pop("hors_spectre") == link["hors_spectre_pct"]
        assert {k: n for k, n in points.items() if n} == {
            p["variante_id"]: p["poids_pct"] for p in link["ponderation_variantes"]}
        coverage = sum(points.values())
        assert link["degre_proximite"] == ("fort" if coverage >= 75 else "partiel" if coverage >= 25
                                           else "eloigne" if coverage else "hors_spectre")
    assert not cards
    assert validate_wave(wave) == urls


@pytest.mark.parametrize("defect,reason", [
    ("dlf", "Acteurs manquants"), ("missing", "thèmes manquants"), ("angle", "Angle mort absent"),
    ("extra", "Thème hors périmètre"),
])
def test_perimetre_vague(monkeypatch, defect, reason):
    original = vp.read_json
    folder = vp.ROOT / "politique/alignements"
    glob = type(folder).glob

    def altered(path):
        data = original(path)
        if path.name == "ps.json":
            if defect == "missing":
                data.pop(0)
            elif defect == "angle":
                data[0]["rattachement_vision_france"]["angles_morts"] = []
            elif defect == "extra":
                data[0]["theme_id"] = OUT_OF_SCOPE
        return data

    if defect == "dlf":
        monkeypatch.setattr(type(folder), "glob", lambda path, pattern: (
            p for p in glob(path, pattern) if p != folder / "dlf.json"))
    monkeypatch.setattr(vp, "read_json", altered)
    with pytest.raises(ValueError, match=reason):
        vp.validate(wave1=True)


@pytest.mark.parametrize("defect,reason", [
    ("missing", "thèmes manquants"), ("duplicate", "Thème répété"),
    ("angle_empty", "Au moins un angle mort"), ("angle_multi", None), ("unknown", "Thème hors périmètre"),
    ("undocumented", None), ("fallback", None), ("unmarked", "mention_fallback"),
])
@pytest.mark.parametrize("wave", [wave for wave in WAVES if wave > 1])
def test_vagues_cumulees(monkeypatch, defect, reason, wave):
    original = vp.read_json

    def altered(path):
        data = original(path)
        if path.name != "rn.json":
            return data
        card = next(row for row in data if row["theme_id"] in WAVES[wave])
        link = card["rattachement_vision_france"]
        if defect == "missing":
            data.remove(card)
        elif defect == "duplicate":
            data.append(card)
        elif defect == "angle_empty":
            link["angles_morts"] = []
        elif defect == "angle_multi":
            # R3 : la limite d'un seul angle mort hors thèmes pilotes est levée
            link["angles_morts"].append("Second angle mort documenté (R3)")
        elif defect == "unknown":
            card["theme_id"] = OUT_OF_SCOPE
        elif defect == "undocumented":
            card.update(millesime_source=None, mesures_phares=[])
            card.pop("mention_fallback", None)
            link.update(mode="non_documente", degre_proximite="non_documente",
                        hors_spectre_pct=None, hors_spectre_etabli_pct=None,
                        indetermine_pct=None, reoriente_inter_themes_pct=None,
                        chiffrage_interpole=None, ponderation_variantes=[], convergences=[],
                        divergences_et_hors_spectre=[], angles_morts=["Aucune pièce vérifiable dans ce test."])
        else:
            card["millesime_source"] = "2022_fallback"
            card["mesures_phares"] = [
                dict(intitule=f"Test {n}", source="Test", date_source="2022-01-01",
                     url_primaire=f"https://exemple.invalid/{n}", statut_chiffrage="non_chiffre")
                for n in (1, 2)]
            link.update(mode="hors_spectre", degre_proximite="hors_spectre",
                        hors_spectre_pct=100, hors_spectre_etabli_pct=100,
                        indetermine_pct=0, reoriente_inter_themes_pct=0,
                        chiffrage_interpole=None, ponderation_variantes=[], convergences=[],
                        divergences_et_hors_spectre=["Exemple fictif"])
            card.pop("mention_fallback", None)
            if defect == "fallback":
                card["mention_fallback"] = "Source 2022 · non actualisé 2027"
        return data

    monkeypatch.setattr(vp, "read_json", altered)
    if reason:
        with pytest.raises(ValueError, match=reason):
            validate_wave(wave)
    else:
        validate_wave(wave)


def test_ordre_complet(monkeypatch):
    original = vp.read_json

    def swapped(path):
        data = original(path)
        if path.name == "rn.json":
            data[-2], data[-1] = data[-1], data[-2]
        return data

    monkeypatch.setattr(vp, "read_json", swapped)
    with pytest.raises(ValueError, match="ordre des thèmes"):
        vp.validate()


def test_recouvrement_dlf():
    result = vp.read_json(vp.ROOT / "politique/evaluation_dlf.json")
    assert result["statut_pilote"] == "retenu"
    assert result["decision_utilisateur"] == "maintenu"
    cards = {actor: {card["theme_id"]: card for card in vp.read_json(
        vp.ROOT / f"politique/alignements/{actor}.json") if card["theme_id"] in vp.PILOT_THEMES}
        for actor in ("rn", "dlf")}
    scores, distinct = [], []
    assert {row["theme_id"] for row in result["themes"]} == vp.PILOT_THEMES
    for row in result["themes"]:
        tid = row["theme_id"]
        weights = {}
        for actor, themes in cards.items():
            link = themes[tid]["rattachement_vision_france"]
            weights[actor] = {p["variante_id"]: p["poids_pct"] for p in link["ponderation_variantes"]}
            assert row[f"poids_{actor}_pct"] == weights[actor]
        comparable = all(weights.values())
        assert row["comparable"] == comparable
        if comparable:
            scores.append(sum(min(n, weights["rn"].get(v, 0)) for v, n in weights["dlf"].items()))
            assert row["recouvrement_pct"] == scores[-1]
        else:
            assert row["recouvrement_pct"] is None and row["motif_exclusion"]
        assert len(row["mesures_dlf"]) == len(cards["dlf"][tid]["mesures_phares"])
        for i, measure in enumerate(row["mesures_dlf"], 1):
            assert measure["mesure_id"] == f"M{i}"
            if measure["distinctive"]:
                distinct.append(f"{tid}/M{i}")
    assert result["themes_comparables"] == len(scores) == 2
    assert result["themes_exclus"] == len(vp.PILOT_THEMES) - len(scores)
    assert result["recouvrement_pct"] == sum(scores) / len(scores) == 3
    assert result["mesures_distinctives"]["references"] == distinct
    assert result["mesures_distinctives"]["nombre"] == len(distinct)


def test_index_reproductible():
    index = export()
    assert sum(map(len, index.values())) == 72
    assert index == vp.read_json(vp.ROOT / "politique/sources/variantes_compact.json")


def test_inventaire_pilote():
    inventory = vp.read_json(vp.ROOT / "politique/sources/pilote_2a_inventaire.json")
    docs = {item["id"]: item["url"] for item in inventory["sources"]}
    assert len(set(docs.values())) == len(docs) == len(inventory["sources"])
    assert vp.validate(pilot=True) == set(docs.values())
    cards = {(actor, card["theme_id"]): card for actor in vp.PILOT_ACTORS
             for card in vp.read_json(vp.ROOT / f"politique/alignements/{actor}.json")
             if card["theme_id"] in vp.PILOT_THEMES}
    for entry in inventory["fiches"]:
        card = cards.pop((entry["acteur_id"], entry["theme_id"]))
        assert card["date_consultation"] == inventory["date_consultation"]
        for n, (proof, measure) in enumerate(zip(entry["mesures"], card["mesures_phares"], strict=True), 1):
            assert proof["id"] == f"M{n}" and proof["verification"]
            assert docs[proof["document"]] == measure["url_primaire"]
            assert docs.get(proof.get("chiffrage")) == measure.get("url_chiffrage")
    assert not cards


@pytest.fixture
def hybrid():
    data = {"a": dict(depenses_min=1, depenses_central=2, depenses_max=3,
                      recettes_min=0, recettes_central=1, recettes_max=2, _mecanismes=["Mécanisme A1"]),
            "b": dict(depenses_min=2, depenses_central=4, depenses_max=6,
                      recettes_min=4, recettes_central=6, recettes_max=8, _mecanismes=["Mécanisme B1"])}
    card = vp.read_json(vp.ROOT / "politique/alignements/lfi.json")[1]
    card["statut_qualification"] = "qualifiee_v3"
    schema = vp.validator(vp.ROOT)
    card["rattachement_vision_france"].update(
        mode="hybride_pondere",
        hors_spectre_pct=49, hors_spectre_etabli_pct=49, indetermine_pct=0, reoriente_inter_themes_pct=0,
        ponderation_variantes=[dict(variante_id="a", poids_pct=31), dict(variante_id="b", poids_pct=20)],
        chiffrage_interpole=None,
        transfert_budgetaire={
            "statut": "partiel_identifie",
            "mecanismes_couverts": ["Mécanisme A1"],
            "perimetre_identique": False,
            "financements_documentes": True,
            "calibrage_comparable": True,
            "table_externe_reconciliee": {
                "reference": "Table externe réconciliée de test",
                "lignes": [
                    {
                        "variante_id": "a",
                        "mecanisme": "Mécanisme A1",
                        "depenses": dict(min=1, central=2, max=3),
                        "recettes": dict(min=0, central=1, max=2),
                        "justification": "Réconciliation exacte sur le mécanisme A1.",
                    }
                ],
                "depenses": dict(min=1, central=2, max=3),
                "recettes": dict(min=0, central=1, max=2),
                "solde_net": dict(min=-3, central=-1, max=1),
            },
            "justification": "Transfert partiel réconcilié pour le test unitaire.",
        })
    return card, lambda: vp.verify_card(card, "lfi", {card["theme_id"]: data}, schema)


def test_table_externe_et_reconciliation_bornes_croisees(hybrid):
    card, check = hybrid
    link = card["rattachement_vision_france"]
    check()
    link["transfert_budgetaire"]["table_externe_reconciliee"]["solde_net"]["min"] = 0
    with pytest.raises(ValueError, match="solde_net.min"):
        check()
    # Sans table externe, partiel_identifie est valide mais produit un budget None (jamais 0)
    link["transfert_budgetaire"]["table_externe_reconciliee"] = None
    check()
    assert vp.transferable_budget(card, {"a": {}, "b": {}}) is None


@pytest.mark.parametrize("key,value", [
    ("variante_id", "b"), ("variante_id", "autre-theme"), ("poids_pct", 32),
])
def test_ponderations_invalides(hybrid, key, value):
    card, check = hybrid
    card["rattachement_vision_france"]["ponderation_variantes"][0][key] = value
    with pytest.raises(ValueError):
        check()


@pytest.mark.parametrize("key,value", [
    ("date_source", "2026-02-30"), ("url_primaire", "https://exemple.fr/%zz"),
    ("url_primaire", "https://exemple.fr/"), ("intitule", "Note de 4/5"),
    ("intitule", "Mesure démagogique"), ("intitule", "Parti de gauche"), ("intitule", "SOLID"),
])
def test_formats_et_neutralite(hybrid, key, value):
    card, check = hybrid
    card["mesures_phares"][0][key] = value
    with pytest.raises(ValueError):
        check()


def test_acteur_et_theme(hybrid):
    card, check = hybrid
    card["acteur_id"] = "rn"
    with pytest.raises(ValueError, match="Acteur"):
        check()
    card["acteur_id"] = "lfi"
    with pytest.raises(ValueError, match="Thème hors périmètre"):
        vp.verify_card(card, "lfi", {}, vp.validator(vp.ROOT))


def test_doublon_de_theme(monkeypatch):
    def once_more(path):
        data = read(path)
        if path.name == "rn.json":
            data.append(data[0])
        return data

    read = vp.read_json
    monkeypatch.setattr(vp, "read_json", once_more)
    with pytest.raises(ValueError, match="Thème répété"):
        vp.validate(pilot=True)


@pytest.mark.parametrize("code,status", [(403, "bloquee"), (404, "morte"), (410, "morte"), (503, "erreur")])
def test_http_sans_reseau(monkeypatch, code, status):
    url = "https://exemple.invalid/texte"

    class FakeOpener:
        def open(self, request, timeout):
            raise HTTPError(url, code, "Test", {}, BytesIO(b"Test"))

    monkeypatch.setattr(vp, "public_url", lambda url: None)
    monkeypatch.setattr(vp, "build_opener", lambda handler: FakeOpener())
    assert vp.probe(url)["statut"] == status


def test_http_nouvel_essai_limite_aux_delais(monkeypatch):
    calls = []

    class FakeOpener:
        def open(self, request, timeout):
            url = request.full_url
            calls.append(url)
            if url.endswith("/refus"):
                raise HTTPError(url, 403, "Test", {}, BytesIO(b"Test"))
            raise TimeoutError("Test")

    monkeypatch.setattr(vp, "public_url", lambda url: None)
    monkeypatch.setattr(vp, "build_opener", lambda handler: FakeOpener())
    slow, blocked = "https://exemple.invalid/lent", "https://exemple.invalid/refus"
    results = vp.check_http([slow, blocked, slow])
    assert calls == [slow, blocked, slow]
    assert results[slow]["statut"] == "erreur"
    assert results[blocked]["statut"] == "bloquee"
