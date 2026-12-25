"""Confronta le schermate di Facile Next con guida.yml.

Uso, dalla radice del repository:

    python tools\\verifica-guida.py [cartella di FacileNext-3.0]

Il codice è il nome della rotta in minuscolo. Elenca i codici di guida.yml che non corrispondono più a una rotta (errore: esce con 1) e le schermate senza una pagina,
per le quali il programma apre l'indice del manuale. Pagine e ancore le controlla mkdocs, con tools/hooks/guida.py.
"""

import pathlib
import re
import sys

import yaml

# Prima dell'accesso, pagine di errore e rimandi: non hanno il pannello.
SENZA_GUIDA = {"home", "sign-in", "sign-up", "multi-step-sign-up", "password-reset", "reimposta-password", "totp-enroll", "totp-verify", "404", "500"}
# Pagine dimostrative del tema grafico e schermate per uso interno di RSA: volutamente senza pagina.
FUORI_MANUALE = re.compile(
    r"^(apps-|modals-|profile|account|builder$|horizontal-wizard$|vertical-wizard$|widgets-|demo-|dashboard-default$|energy-monitor$"
    r"|.*licenze.*|consumi-digithera$|situazione-crediti-fe$|stampa-canoni-assistenza$|(richiesta|rimozione)-offline$|seriali-mancanti$|dashboard-commessa$|attivita$|risorse-da-consegnare$)"
)

radice = pathlib.Path(__file__).resolve().parent.parent
app = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else r"C:\RSA.WEB\FacileNext-3.0")
sorgente = (app / "src/router/index.ts").read_text(encoding="utf-8")
rotte = {n.lower() for n in re.findall(r"^\s*name: ['\"]([^'\"]+)['\"]", sorgente, re.M)}
codici = yaml.safe_load((radice / "guida.yml").read_text(encoding="utf-8"))

inesistenti = sorted(c for c in codici if c.split(".")[0] not in rotte)
scoperte = sorted(rotte - {c.split(".")[0] for c in codici} - SENZA_GUIDA)
scoperte = [c for c in scoperte if not FUORI_MANUALE.match(c)]
print(f"{len(rotte)} schermate, {len(codici)} codici.")
for c in inesistenti:
    print(f"  codice senza schermata: {c}")
for c in scoperte:
    print(f"  schermata senza pagina: {c}")
sys.exit(1 if inesistenti else 0)
