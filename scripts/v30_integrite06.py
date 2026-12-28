"""V3-0.6 · Contrôles de provenance en lecture seule, avant tout calcul interlecteurs."""
from contextlib import redirect_stdout
from io import StringIO

from scripts import v30_campagne03 as campagne, v30_lecture04 as lecture
from scripts.v30_contre_audit import decoder
from scripts.v30_gel02 import preparer
from scripts.v30_gel05 import LOTS, OUT
from scripts.v30_paquets import BASE, lire, sha
from scripts.v30_relecture import _lire, verifier_entrees
from scripts.v30_verifier05 import rejouer


PILOTE = OUT.parent
EDITIONS = {
    "02": ("reprise02", "reprise02"),
    "03": ("campagne03", "reprise03"),
    "04": ("lecture04", "preparation04"),
    "05": ("lecture05", "preparation05"),
}


def _rejouer():
    # Les générateurs historiques ci-dessous renvoient des objets en mémoire.
    # Ne jamais invoquer leur voie de sauvegarde ou de comparaison.
    _, _, gel = verifier_entrees()
    if preparer()[1] != gel:
        raise ValueError("Gel .02 divergent")
    # La préparation .04 appelle verifier_suspension() et rejoue campagne.etat() en .03.
    etat = lecture.etat()
    if etat != lire(lecture.OUT / "etat.json"):
        raise ValueError("État .04 divergent")
    # Le rejeu .05 vérifie aussi l'archive F2 .03 en CRLF dans une copie
    # temporaire lorsque le checkout la restitue en LF.
    with redirect_stdout(StringIO()):
        rejouer()
    return etat["erreurs"]


def _perimetre(paquet, notes):
    fiches = [f["id"] for f in paquet["fiches"]]
    if len(set(fiches)) != len(fiches) or set(notes) != set(fiches):
        raise ValueError("Fiches absentes, étrangères ou dupliquées")
    mesures = []
    for fiche in paquet["fiches"]:
        fid = fiche["id"]
        attendues = [m["id"] for m in fiche["mesures"]]
        if [m["id"] for m in notes[fid]["mesures"]] != attendues:
            raise ValueError(f"{fid} · mesure manquante, dupliquée ou déplacée")
        mesures.extend(attendues)
    if len(set(mesures)) != len(mesures):
        raise ValueError("Unité répétée")
    return len(fiches), len(mesures)


def _trace02(dossier, lot, brut):
    """Reprendre la consigne de v30_preuves02 sans ses projections ni le tiers."""
    registre = lire(PILOTE / "reprise02/executions.json")
    guide = (dossier / "aveugle/guide.md").read_bytes()
    paquet = (dossier / f"aveugle/{lot[1:]}.json").read_bytes()
    depot = registre["executions"][lot]
    if (sha(brut) != depot["scelle_sha256"] or sha(paquet) != depot["paquet_sha256"]
            or sha(guide) != registre["guide_sha256"]):
        raise ValueError(f"Scellé divergent .02/{lot}")
    if lot.startswith("A"):
        t = registre["codex"]
        return dict(modele=t["model"] + "/" + t["reasoning_effort"], fork_turns=t["fork_turns"])
    chemin = dossier / f"traces/{lot}.json"
    archive = _lire(chemin.read_bytes())
    t = archive["trace"]
    prompt = b"Lecture aveugle sans outil ni delegation. JSON seul selon le guide. Sois concis.\n" + guide + b"\n" + paquet
    if (archive["num_turns"] != 1 or archive["status"] != "SUCCESS" or t["code"] != 0
            or t["modele"] != campagne.MODELES["G"] or t["theme"] != lot[1:]
            or t["prompt_sha256"] != sha(prompt) or t["guide_sha256"] != sha(guide)
            or t["paquet_sha256"] != sha(paquet) or decoder(archive["response"]) != _lire(brut)):
        raise ValueError(f"Trace divergente .02/{lot}")
    return dict(modele=t["modele"], trace_sha256=sha(chemin.read_bytes()), tours=archive["num_turns"],
                prompt_sha256=t["prompt_sha256"])


def _trace(edition, dossier, lot, brut):
    if edition == "02":
        return _trace02(dossier, lot, brut)
    chemin = dossier / f"traces/{lot}.json"
    t = _lire(chemin.read_bytes())
    info = dict(modele=t["modele"], trace_sha256=sha(chemin.read_bytes()))
    if lot.startswith("A"):
        info.update(repertoire=t["contexte"], fork_turns=t["fork_turns"])
        if edition == "04":
            info["agent"] = lecture.lecteurs()[lot]["agent"]
        if edition == "05":
            info["agent"] = t["agent"]
    else:
        ident = t["resultat"]["conversation_id"]
        if not ident or t.get("contexte", ident) != ident or t["resultat"]["num_turns"] != 1:
            raise ValueError(f"Conversation divergente .{edition}/{lot}")
        info.update(conversation_id=ident, tours=t["resultat"]["num_turns"], etapes=t["etapes"])
        if edition == "05":
            info["repertoire"] = lire(OUT / f"appels/{lot}.json")["repertoire"]
    for champ in ("appel_sha256", "evenements_sha256", "stdin_sha256"):
        if champ in t:
            info[champ] = t[champ]
    return info


def _execution(edition, lot, paquet):
    dossier = BASE / EDITIONS[edition][0]
    if edition == "02":
        brut = (dossier / f"scelles/{lot}.json").read_bytes()
        notes = _lire(brut)
    else:
        brut = (dossier / f"bruts/{lot}.txt").read_bytes()
        notes = decoder(brut.decode("utf-8-sig"))
    fiches, mesures = _perimetre(paquet, notes)
    return dict(**_trace(edition, dossier, lot, brut), reponse_sha256=sha(brut),
                fiches=fiches, mesures=mesures)


def _identites(lots, exclus):
    """Un chemin de tâche est un alias. Un répertoire est un indice local d'isolement."""
    vus, alias = set(exclus), {}
    for cle, trace in lots.items():
        if trace.get("agent"):
            alias.setdefault(trace["agent"], []).append(cle)
        if cle.split("/")[1].startswith("A") and trace.get("fork_turns") != "none":
            raise ValueError(f"{cle} · historique non isolé")
        if cle.startswith("02/"):
            continue
        requis = "conversation_id" if cle.split("/")[1].startswith("G") else "repertoire"
        if not trace.get(requis):
            raise ValueError(f"{cle} · identifiant absent · {requis}")
        for champ in ("conversation_id", "repertoire"):
            if champ in trace:
                ident = trace[champ]
                if not ident.strip() or ident.strip() != ident or ident in vus:
                    raise ValueError(f"{cle} · identifiant absent ou réutilisé · {champ}")
                vus.add(ident)
    return alias


def _incidents(lots, erreurs):
    incident = lire(lecture.OUT / "incident.json")
    r = incident["resultat"]
    retire = r["conversation_id"]
    if (incident["lot"] != "G06" or r["finished_reason"] != "print_timeout"
            or r["response"] != "" or r["usage"]["total_tokens"] != 0
            or not retire or lots["04/G06"]["conversation_id"] == retire):
        raise ValueError("Incident G06 .04 divergent")
    exclus = {retire}
    for p in (PILOTE / "preparation04/essais").glob("*-trace.json"):
        trace = lire(p)
        exclus.add(trace.get("contexte") or trace["resultat"]["conversation_id"])
    for p in (lecture.OUT / "tiers").glob("trace*.json"):
        exclus.add(lire(p)["resultat"]["conversation_id"])
    for p in (OUT / "essais").glob("rejet*.json"):
        exclus.add(lire(p)["repertoire"])
    exclus.add(lire(OUT / "essai.json")["repertoire"])
    for passe in lire(OUT / "controleurs.json").values():
        exclus.update(t["repertoire"] for t in passe.values())
    alias = _identites(lots, exclus)
    incident05 = lire(OUT / "incident-contexte.json")
    agent = incident05["agent"]
    revues = sorted(k for k, v in lire(lecture.OUT / "revues.json").items() if v["contexte"] == agent)
    if (agent != "/root/tilleul" or incident05["lot"] != "A01" or alias.get(agent) != ["05/A01"]
            or not revues or lire(OUT / "bilan.json")["collision_nom"] != {"A01": agent}):
        raise ValueError("Homonymie .05 divergente")
    return dict(
        transmission04=dict(lot="G06", conversation_ecartee=retire, raison=r["finished_reason"],
                            empreinte_evenements_ecartes=incident["events_sha256"],
                            conversation_retenue=lots["04/G06"]["conversation_id"],
                            constat="Réponse vide et compteur nul. La nouvelle conversation fournit la seule "
                                    "réponse archivée. La consommation réelle du premier appel reste inconnue."),
        forme04={lot+"/"+mid: cause for lot, lignes in erreurs.items() for mid, cause in lignes.items()},
        homonymie05=dict(agent=agent, revues04=revues, lot="A01",
                         repertoire05=lots["05/A01"]["repertoire"],
                         avis04_sha256=sha((lecture.OUT / "avis/tilleul.json").read_bytes()),
                         incident_sha256=sha((OUT / "incident-contexte.json").read_bytes()),
                         qualification="Alerte administrative. Le filtre historique maintient la suspension.",
                         limite="La revue .04 conserve un nom de tâche sans identifiant de session fournisseur. "
                                "Le répertoire .05 est distinct des répertoires connus et fork_turns vaut none. "
                                "Aucune contamination démontrée. L’indépendance complète reste invérifiable.",
                         sensibilite="Isoler A01 .05 et les paires correspondantes en cas de doute. "
                                     "Les avis .04 concernés sont postérieurs aux lectures .04."))


def integrite():
    """Reconstruire les entrées et apparier chaque dépôt à ses seules pièces gelées."""
    erreurs = _rejouer()
    editions, lots = {}, {}
    for edition, (dossier, preparation) in EDITIONS.items():
        rep = BASE / preparation / "aveugle"
        gel = BASE / dossier / ("gel.json" if edition == "02" else "gel-formel.json")
        paquets = {n: _lire((rep / f"{n}.json").read_bytes()) for n in campagne.NUMEROS}
        fiches = [f for p in paquets.values() for f in p["fiches"]]
        mesures = [m for f in fiches for m in f["mesures"]]
        if (len(fiches) != 18 or len(mesures) != 60 or len({f["id"] for f in fiches}) != 18
                or len({m["id"] for m in mesures}) != 60 or len({m["source"] for m in mesures}) != 60):
            raise ValueError(f"Périmètre divergent .{edition}")
        editions[edition] = dict(
            gel_sha256=sha(gel.read_bytes()), guide_sha256=sha((rep / "guide.md").read_bytes()),
            paquets_sha256={n: sha((rep / f"{n}.json").read_bytes()) for n in paquets},
            fiches=len(fiches), mesures=len(mesures), sources=len({m["source"] for m in mesures}),
            lots={lot: _execution(edition, lot, paquets[lot[1:]]) for lot in LOTS})
        lots.update({edition+"/"+lot: t for lot, t in editions[edition]["lots"].items()})
    if len({t["reponse_sha256"] for t in lots.values()}) != len(lots):
        raise ValueError("Dépôt identique dans plusieurs lots")
    return dict(
        retrospectif=True, publication_autorisee=False, editions=editions,
        incidents=_incidents(lots, erreurs),
        sources_sha256=sha((BASE / "coffre/sources.json").read_bytes()),
        limites=[
            "Les sources et unités sont vérifiées dans les archives locales du pilote. "
            "La conformité des extraits au programme complet dépend du contrôle documentaire.",
            ".02 conserve les scellés JSON, les paramètres Codex et les réponses Gemini avec consigne "
            "reconstituée. Les identifiants de conversation et les journaux Codex manquent.",
            ".03 à .05 conservent les conversations Gemini et les répertoires Codex. Ces derniers "
            "documentent le dépôt local et la déclaration fork_turns, sans attestation du fournisseur.",
            "Les traces Gemini .03 et .04 résument les étapes. Seule .05 permet de redécoder les flux "
            "archivés et de les confronter aux réponses brutes.",
            "Les 24 réponses couvrent les identifiants attendus. La recevabilité de chaque champ "
            "et de chaque masse relève du contrôle de calculabilité.",
        ])
