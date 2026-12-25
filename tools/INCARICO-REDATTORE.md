# Incarico comune dei redattori

Scrivi una parte del manuale utente di Facile Next in `C:\RSA.CLAUDE\facilenext-docs`. Leggi prima, per intero:
`tools/REGOLE-REDAZIONE.md`, `templates/documento-schermata.md`, `tools/INDICE-PAGINE.md`; poi, come esempio di tono e misura,
`C:\RSA.CLAUDE\hotel-docs\docs\adempimenti\prima-nota.md` e `C:\RSA.CLAUDE\hotel-docs\docs\introduzione\finestra-di-lavoro.md`.
`tools/menu.txt` è l'albero del menu: etichetta [licenza] | codice della schermata | file.

**Metodo.** Per ogni schermata assegnata apri il file indicato, i componenti che usa e gli endpoint che chiama; poi la pagina
corrispondente di `facile-docs` per il significato gestionale. Etichette, campi, comandi e messaggi si copiano dal codice web.

**Consegna**, per l'area `<area>` (la chiave che ricevi):
1. le pagine in `docs/<cartella>/`, UTF-8, fine riga LF, compresa `index.md` se la cartella è tua: che cosa si fa in quest'area,
   in che ordine, e una tabella delle pagine;
2. `tools/frammenti/<area>.nav.yml`: il pezzo di `nav` della tua area, come elenco YAML nell'ordine del menu;
3. `tools/frammenti/<area>.guida.yml`: `codice: cartella/pagina.md` o `cartella/pagina.md#ancora`, uno per ogni schermata assegnata
   e per ogni scheda che si apre da lì (sezione «rotte fuori dal menu» in fondo a `tools/menu.txt`). Codici in minuscolo.
   L'ancora è quella che MkDocs ricava dal titolo: minuscolo, senza accenti, spazi in `-`;
4. `tools/frammenti/<area>.difetti.md`: i difetti del programma visti leggendo il codice, con file e riga, causa ed effetto per
   l'utente. Solo quelli certi. Non correggere nulla.

**Confini.** Scrivi solo i file qui sopra. Non toccare `mkdocs.yml`, `guida.yml`, pagine di altre aree, né alcun file fuori da
`facilenext-docs`. Non avviare programmi, non chiamare la Web API, nessuna operazione git, nessun altro agente: compila il sito chi coordina.

**Controlli prima di finire.** Rileggi ogni pagina e verifica: etichette e messaggi ritrovati alla lettera nel codice (cerca i messaggi con
grep); collegamenti solo verso pagine esistenti tue o elencate in `INDICE-PAGINE.md`; nessun nome tecnico nel testo; nessun nome vero.

**Rapporto finale**, massimo 150 parole: pagine scritte, schermate assegnate senza pagina e perché, numero di `DA VERIFICARE`, difetti gravi.
