"""Unisce i frammenti di tools/frammenti in mkdocs.yml (menu) e guida.yml (codici della guida F1).

Uso, dalla radice del repository:

    python tools\\unisci-frammenti.py

Ogni area consegna <area>.nav.yml e <area>.guida.yml. Le aree elencate insieme in SEZIONI finiscono nella stessa voce
di menu. Segnala i codici assegnati due volte e le pagine che stanno in docs/ ma non nel menu, o viceversa.
"""

import pathlib
import re
import sys

import yaml

ROOT = pathlib.Path(__file__).resolve().parent.parent
FRAMMENTI = ROOT / "tools" / "frammenti"
DOCS = ROOT / "docs"

# Voce di menu -> frammenti che la compongono, nell'ordine in cui si leggono.
SEZIONI = [
    ("Primi passi", ["introduzione"]),
    ("Come si fa", ["come-si-fa"]),
    ("Archivi", ["archivi-anagrafiche", "archivi-articoli", "archivi-tabelle"]),
    ("Vendite", ["vendite-documenti", "vendite-banco"]),
    ("Ordini", ["ordini"]),
    ("Magazzino", ["magazzino"]),
    ("Contabilità", ["contabilita"]),
    ("Scadenze", ["scadenze"]),
    ("Inventario", ["inventario"]),
    ("Analisi dati", ["analisi-dati"]),
    ("Casse e bilance", ["casse"]),
    ("Trasferimenti", ["trasferimenti"]),
    ("Utility", ["utility"]),
    ("Utenti", ["utenti"]),
    ("RENTRI", ["rentri"]),
    ("Moduli di settore", ["settori"]),
]
APPENDICI = {"Messaggi a video": "appendici/messaggi.md", "Glossario": "appendici/glossario.md"}


def voci(area: str) -> list:
    """Le voci del frammento, senza l'eventuale titolo di sezione che le racchiude."""
    dati = yaml.safe_load((FRAMMENTI / f"{area}.nav.yml").read_text(encoding="utf-8")) or []
    if len(dati) == 1 and isinstance(dati[0], dict):
        (contenuto,) = dati[0].values()
        if isinstance(contenuto, list):
            return contenuto
    return dati


def pagine(nodo) -> list:
    if isinstance(nodo, str):
        return [nodo]
    if isinstance(nodo, dict):
        nodo = list(nodo.values())
    return [p for figlio in nodo for p in pagine(figlio)]


def main() -> int:
    errori = []
    menu = [{"Home": "index.md"}]
    codici = {}
    noti = {a for _, aree in SEZIONI for a in aree}
    for f in sorted(FRAMMENTI.glob("*.yml")):
        if f.name.rsplit(".", 2)[0] not in noti:
            errori.append(f"frammento fuori da SEZIONI: {f.name}")

    for titolo, aree in SEZIONI:
        contenuto = []
        for area in aree:
            if not (FRAMMENTI / f"{area}.nav.yml").exists():
                print(f"  manca ancora: {area}")
                continue
            contenuto += voci(area)
            guida = FRAMMENTI / f"{area}.guida.yml"
            for codice, pagina in (yaml.safe_load(guida.read_text(encoding="utf-8")) or {}).items() if guida.exists() else []:
                if codici.get(codice, pagina) != pagina:
                    errori.append(f"codice doppio {codice}: {codici[codice]} e {pagina}")
                codici.setdefault(codice, pagina)
        if contenuto:
            # l'indice della sezione per primo
            contenuto.sort(key=lambda v: not (isinstance(v, str) and v.endswith("index.md")))
            menu.append({titolo: contenuto})
    appendici = [{t: p} for t, p in APPENDICI.items() if (DOCS / p).exists()]
    if appendici:
        menu.append({"Appendici": appendici})
    if (DOCS / "novita/index.md").exists():
        menu.append({"Novità": "novita/index.md"})

    in_menu = pagine(menu)
    su_disco = {p.relative_to(DOCS).as_posix() for p in DOCS.rglob("*.md")}
    errori += [f"nel menu ma non in docs: {p}" for p in in_menu if p not in su_disco]
    errori += [f"in docs ma non nel menu: {p}" for p in sorted(su_disco - set(in_menu))]
    errori += [f"due volte nel menu: {p}" for p in sorted({p for p in in_menu if in_menu.count(p) > 1})]

    testo = (ROOT / "mkdocs.yml").read_text(encoding="utf-8")
    nav = yaml.safe_dump({"nav": menu}, allow_unicode=True, sort_keys=False, width=200)
    nuovo, n = re.subn(r"^nav:\n(?:[ \t#-].*\n|\n(?=[ \t-]))*", lambda _: nav, testo, count=1, flags=re.M)
    if n != 1:
        sys.exit("mkdocs.yml: sezione nav non trovata")
    (ROOT / "mkdocs.yml").write_text(nuovo, encoding="utf-8")

    testata = (
        "# Codice della schermata (nome della rotta in minuscolo) -> pagina del manuale. Lo legge tools/hooks/guida.py.\n"
    )
    corpo = "".join(f"{c}: {p}\n" for c, p in codici.items())
    (ROOT / "guida.yml").write_text(testata + corpo, encoding="utf-8")

    print(f"{len(in_menu)} pagine nel menu, {len(codici)} codici.")
    for e in errori:
        print("  !", e)
    return 1 if errori else 0


if __name__ == "__main__":
    sys.exit(main())
