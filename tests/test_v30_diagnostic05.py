"""L'homonymie suspend le calcul. Le diagnostic préserve la population entière."""
import pytest

from scripts.v30_diagnostic05 import OUT, CAMP, blocage, verifier_depots, pieces, lire
from scripts.v30_verifier05 import GEL_SHA256
from scripts.v30_bilan05 import comparer
from scripts.v30_gel05 import GEL
from scripts.v30_paquets import sha


def test_suspension_et_exhaustivite():
    assert sha(GEL.read_bytes()) == GEL_SHA256
    # Le rejeu complet en checkout LF passe par la commande de vérification,
    # qui reconstitue dans une copie le seul fichier historique CRLF.
    from scripts.v30_gel05 import ROOT
    nom = "politique/v3/coffre/audit-f2-03.json"
    b = (ROOT / nom).read_bytes()
    if sha(b) != lire(GEL)["sha256"][nom]:
        assert sha(b.replace(b"\n", b"\r\n")) == lire(GEL)["sha256"][nom]
        from scripts.v30_verifier05 import rejouer
        rejouer()
        return
    with pytest.raises(ValueError, match="Contexte réutilisé"):
        comparer(GEL_SHA256)
    assert blocage(GEL_SHA256) == {"A01":"/root/tilleul"}
    assert verifier_depots(GEL_SHA256) == lire(OUT / "controle.json")
    vus = []
    for passe in ("lecture", "verification"):
        index, dossiers = pieces(GEL_SHA256, passe)
        assert len(dossiers) == 6 and len(set(index.values())) == 120
        assert all("contexte" not in p and "lot" not in p for p in dossiers.values())
        vus.append(index)
    assert not vus[0].keys() & vus[1].keys()
    assert set(vus[0].values()) == set(vus[1].values())
    assert not any(p.exists() for p in (CAMP / "projections", OUT / "accord.json", OUT / "progression.json"))
