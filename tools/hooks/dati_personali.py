"""Ferma la compilazione se in una pagina c'e' un dato che potrebbe essere di qualcuno.

Il sito e' pubblico: partite IVA, codici fiscali, IBAN, email e telefoni non si scrivono, nemmeno inventati, perche' un numero
formalmente valido puo' appartenere a qualcuno. Sono ammessi solo i segnaposto elencati in AMMESSI.
Le immagini le controlla tools/cattura/cattura.mjs, che legge il testo della schermata prima di fotografarla.
"""

import re

from mkdocs.exceptions import PluginError

AMMESSI = {
    "0941/563653",  # assistenza RSA, scritto nell'avviso della scheda Ditte
    "+39 333 1234567",  # numero di esempio nei messaggi di WhatsApp
    "00000000000", "IT00000000000", "XXXXXX00X00X000X"}
DOMINI_AMMESSI = ("esempio.it", "example.com", "rsasoftware.it")
REGOLE = {
    "partita IVA": re.compile(r"(?<![\w.,/#-])(?:IT)?\d{11}(?![\w])"),
    "codice fiscale": re.compile(r"\b[A-Z]{6}\d{2}[A-Z]\d{2}[A-Z]\d{3}[A-Z]\b", re.I),
    "IBAN": re.compile(r"\bIT\d{2}\s?[A-Z]\s?(?:\d\s?){10}(?:[A-Z0-9]\s?){12}\b"),
    "email": re.compile(r"\b[\w.+-]+@[\w-]+\.[\w.-]+\b"),
    "telefono": re.compile(r"(?<![\w.,-])(?:\+39[\s.]?)?(?:0\d{1,3}[\s./-]\d{5,8}|3\d{2}[\s./-]?\d{6,7})(?![\w])"),
}


def trova(testo):
    for nome, regola in REGOLE.items():
        for m in regola.finditer(testo):
            valore = m.group(0).strip()
            if valore.upper() in AMMESSI or (nome == "email" and valore.lower().rstrip(".").endswith(DOMINI_AMMESSI)):
                continue
            yield nome, valore, testo.count("\n", 0, m.start()) + 1


def on_page_markdown(markdown, page, config, files):
    trovati = [f"{page.file.src_uri} riga {riga}: {nome} «{valore}»" for nome, valore, riga in trova(markdown)]
    if trovati:
        raise PluginError("Dati che non possono stare in un sito pubblico:\n  " + "\n  ".join(trovati))
    return markdown
