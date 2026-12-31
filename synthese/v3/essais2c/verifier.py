"""Contrôler la fiche révisée et ses renvois sur un port local éphémère."""
from html import unescape
import re
import subprocess
import sys
from threading import Thread
from urllib.parse import urlsplit
from urllib.request import urlopen
from serveur_essais import ICI, creer
from repere import complement


def page(url):
    with urlopen(url, timeout=10) as reponse:
        return reponse.read().decode()


if __name__ == "__main__":
    with creer(0) as http:
        fil = Thread(target=http.serve_forever, daemon=True)
        fil.start()
        origine = f"http://127.0.0.1:{http.server_port}"
        try:
            article = page(origine + "/projet")
            assert "manquent encore" in page(origine + "/projet-30-decembre")
            assert "deux façons de les répartir" in page(origine + "/projet-31-v1")
            assert "deux façons de les répartir" not in article
            precedente = page(origine + "/projet-31-v2")
            assert "Deuxième version" in precedente and 'id="cout-national"' not in precedente
            temoin = page(origine + "/projet-31-v3")
            assert "Seuil de calcul" not in precedente and "Seuils visibles" in temoin
            vie = page(origine + "/projet-31-vie-commune")
            assert 'id="vie-commune"' not in temoin and "Vie commune" in vie
            assert 'id="quotidien"' not in vie and "Troisième version" in vie
            assert complement(104_359) == 11_731
            assert 104_359 + complement(104_359) - 90_000 == 26_090
            assert 26_090 - complement(90_000) == 3_590
            assert "Quatrième version" in article and "par personne</strong>, si toutes" in article
            assert [3 * (s - 900) // 4 for s in (1100, 1200, 1300)] == [150, 225, 300]
            for n, aide, frais, attendu in [(2.30085,210,51,5.8),(3.774928,300,209,13.8),(5.945396,420,773,30.7)]:
                assert round((n * aide * 12 + frais) / 1000, 1) == attendu
            # Comparer les versements avant frais, sur les mêmes ressources en centimes.
            couples = [(90_000, 200_000), (100_000, 100_000)]
            personnel = [complement(a) + complement(b) for a, b in couples]
            familial = [complement(a + b, 2) for a, b in couples]
            ajuste = [3 * max(0, 270_000 - a - b) // 4 for a, b in couples]
            assert personnel == [22_500, 30_000] and familial == [0, 30_000]
            assert [f - p for f, p in zip(ajuste, personnel)] == [-22_500, 22_500]
            assert sum(ajuste) == sum(personnel) == 52_500
            assert (900 + 2000) / 2 == 1450
            part = 112_640 // 2
            centimes = 2 * ((29_579 - 11_600) * 11 + (part - 29_579) * 30)
            impot = (centimes + 50) // 100
            assert impot == 20_000 and 225 * 12 * 100 - impot * 17 == -70_000
            ids = re.findall(r' id="([^"]+)"', article)
            assert len(ids) == len(set(ids))
            for lien in re.findall(r'href="([/#][^"]*)"', article):
                url = urlsplit(unescape(lien))
                cible = page(origine + url.path) if url.path else article
                if url.fragment:
                    assert f'id="{url.fragment}"' in cible, lien
            subprocess.run(["node", str(ICI / "recette.mjs"), origine, *sys.argv[1:]], check=True)
        finally:
            http.shutdown()
            fil.join()
