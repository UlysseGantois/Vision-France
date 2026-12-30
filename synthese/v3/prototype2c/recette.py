"""Ouvre deux origines éphémères pour la recette Playwright puis les ferme."""
from contextlib import ExitStack
from pathlib import Path
import subprocess
import sys
import threading
from serveur import serveur


if __name__ == "__main__":
    with ExitStack() as stack:
        urls = []
        for ordre in (None, "carte-droit"):
            http = stack.enter_context(serveur(0, ordre))
            threading.Thread(target=http.serve_forever, daemon=True).start()
            stack.callback(http.shutdown)
            urls.append(f"http://127.0.0.1:{http.server_port}")
        subprocess.run(["node", str(Path(__file__).with_suffix(".mjs")), *urls, *sys.argv[1:]], check=True)
