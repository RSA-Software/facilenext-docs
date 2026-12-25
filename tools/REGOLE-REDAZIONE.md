# Regole di redazione del manuale Facile Next

## Chi legge

Clienti nuovi che useranno solo Facile Next e non hanno mai visto Facile per Windows. Conoscono la loro azienda, non il
programma: un termine gestionale non ovvio (sezione, causale, partita, ventilazione) si spiega in mezza riga alla prima
comparsa. **Mai** confronti con il programma desktop, mai «come in Facile».

## Fonti, in quest'ordine

1. `C:\RSA.WEB\FacileNext-3.0\src`: `views/`, `components/`, `core/`, `core/config/MainMenuConfig.ts`, `router/index.ts`,
   etichette del menu in `core/plugins/i18n.ts`. È l'unica fonte per etichette, campi, comandi e messaggi.
2. `C:\RSA.NET\FacileWepApiServices\FacileWebApiService`: che cosa succede davvero e i messaggi di rifiuto che arrivano a video.
3. `C:\RSA.CLAUDE\facile-docs\docs` (programma desktop): **da consultare sempre** per il significato dei campi e le regole
   gestionali. Vale solo ciò che il codice web conferma: schermate, comandi e messaggi lì sono diversi.
4. `C:\RSA.CLAUDE\hotel-docs\docs`: il testo delle schermate comuni (contabilità, scadenze, tabelle) si può adattare dopo
   averlo confrontato con il codice di Facile Next.

I sorgenti si leggono soltanto: nessuna modifica fuori da `facilenext-docs`.

## Non inventare

Ogni affermazione poggia su qualcosa letto nel codice. Se un significato non si ricava: `<!-- DA VERIFICARE: <domanda precisa> -->`
e avanti. Le funzioni non ancora disponibili si dichiarano come limiti, non si tacciono.
Un comportamento che sembra un errore del programma non si descrive come normale e non si corregge: si segnala a parte.

## Stile

- italiano professionale, **tu** («Premi **Salva**»); **premi** per i pulsanti, **clicca** per righe ed elementi;
- nel testo mai nomi di file, classi, rotte, tabelle o campi del database; unico riferimento tecnico `pagina` nell'intestazione;
- etichette in **grassetto** ed esatte; messaggi in *corsivo* ed esatti, con i segnaposto `&lt;numero&gt;` (mai < > nudi);
- procedure numerate, un'azione per passo, l'ultimo dice cosa si vede; percorsi con ▸; tasti così: ++f2++;
- `!!! warning` solo per effetti irreversibili o non ovvi; niente frasi di riempimento;
- una voce che compare solo con una licenza, un permesso o un'impostazione della ditta lo dichiara;
- le schermate semplici meritano pagine brevi: non gonfiare. Le cose comuni a tutti gli elenchi (Cerca, filtri, Excel, F2)
  stanno in `introduzione/finestra-di-lavoro.md` e non si ripetono;
- nell'intestazione YAML i valori con i due punti vanno fra virgolette.

## Quando una pagina, quando un paragrafo

- Schermata con una sua logica: una pagina. Scheda che si apre da un elenco: stessa pagina se breve, altrimenti pagina propria.
- Tabelle semplici (codice, descrizione e poco altro): insieme in una pagina, un `##` per tabella, con l'ancora in `guida.yml`.
- Stessa schermata da due voci di menu: una pagina sola, due codici.

## Schermate

L'immagine si cita solo se il file esiste già in `docs/assets/img/<cartella>/<slug>.png`. Se manca, si scrive al suo posto
`<!-- SCHERMATA: <slug> -->`. Mai nomi veri di persone o ditte, nemmeno negli esempi: si usano ROSSI SRL, BIANCHI SPA.

## Struttura

Quella di `templates/documento-schermata.md`, senza aggiungere o riordinare sezioni; una sezione vuota si toglie.
Collegamenti ad altre pagine senza ancore, e solo a pagine esistenti o assegnate nell'indice.

## Dati personali

Il sito è pubblico. Mai partite IVA, codici fiscali, IBAN, email o telefoni, **nemmeno inventati**: un numero formalmente valido
può essere di qualcuno. Se serve un esempio si usano `00000000000`, `XXXXXX00X00X000X`, `nome@esempio.it`. Nelle immagini
lo stesso, piè di pagina compreso. `tools/hooks/dati_personali.py` ferma la compilazione se ne trova.
