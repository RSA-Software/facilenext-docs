---
title: Messaggi a video
description: Elenco alfabetico dei messaggi del programma, con la schermata che li mostra, la causa e cosa fare.
---

# Messaggi a video

Tutti i messaggi documentati nelle schede, in un elenco solo. Cerca il
testo comparso a video con il campo di ricerca in alto.

Aggiornato al 2026-12-27 — **1303 messaggi**.

!!! note "Come leggere la colonna «Dove»"

    Porta alla pagina della schermata che mostra il messaggio.

    L'elenco è **generato dalle schede**: ogni messaggio è spiegato anche
    in fondo alla pagina della sua schermata, insieme agli altri che si
    incontrano nello stesso momento.

<!-- File generato da tools/appendice-messaggi.py: non modificarlo a mano. -->

| Messaggio | Dove | Causa | Cosa fare |
|---|---|---|---|
| *Acquisite &lt;numero&gt; righe, scartate &lt;numero&gt;: il dettaglio è nell’esito.* | Inventario: [Acquisizione ed Esportazione](../inventario/acquisizione.md) | Alcuni codici non sono stati riconosciuti. | Leggi il motivo di ogni scarto. |
| *«A Data» non può essere vuota né minore di «Da Data».* | Trasferimenti: [Esportazione Documenti](../trasferimenti/esportazione-documenti.md) | Le date sono incomplete o invertite. | Correggile. |
| *Agente non trovato.* | Archivi: [Agenti](../archivi/agenti.md) | L'agente è stato eliminato nel frattempo. | Torna all'elenco. |
| *Aggiornati &lt;numero&gt; articoli.* | Archivi: [Assortimento Depositi](../archivi/articoli-assortimento.md) | La colonna è stata cambiata. | Niente. |
| *Aggiunti &lt;numero&gt; articoli su &lt;numero&gt; codici letti: gli altri non esistono in anagrafica.* | Archivi: [Modifica Articoli da Griglia](../archivi/articoli-modifica-griglia.md) | Alcuni codici sono sconosciuti. | Controlla l'elenco. |
| *Alcuni file non risultano emessi dalla ditta. Vuoi caricarli lo stesso?* | Contabilità: [Fatture Elettroniche Attive](../contabilita/fatture-elettroniche-attive.md) | La partita IVA di chi emette non è quella della ditta. | **Annulla**, salvo casi particolari: le fatture ricevute vanno nelle [passive](../contabilita/fatture-elettroniche-passive.md). |
| *Allegato della fattura non trovato.* | Magazzino: [Controllo Merci in Entrata](../magazzino/controllo-merci.md) | La fattura è in elenco ma il suo file non c'è. | Usa **Fattura XML** con il file del computer. |
| *Anno di esercizio diverso da anno emissione scontrini!* | Vendite: [Pos TouchScreen](../vendite/pos-touchscreen.md) | Lavori in un esercizio diverso dall'anno di oggi. | Entra nell'esercizio giusto. |
| *Anno di inizio e fine devono essere uguali* | RENTRI: [Conservazione Registro Cronologico](../rentri/conservazione-registro.md) | Il periodo è a cavallo di due anni | Genera un file per anno |
| *Anno di registrazione non valido.* | Contabilità: [Gestione Prima Nota](../contabilita/prima-nota.md) | Data con un anno prima del 1980. | Correggi la data. |
| *Anno non valido* | Archivi: [Ditte](../archivi/ditte.md) | Manca l'anno di una ditta nuova. | Scrivilo. |
| *Annullamento in corso: si fermerà al termine del passo attuale* | Utility: [Elaborazioni e avvisi](../utility/elaborazioni-e-avvisi.md) | Hai premuto **Annulla**. | Attendi. |
| *Annullare la ventilazione di &lt;periodo&gt;?* | Contabilità: [Ventilazione Corrispettivi](../contabilita/ventilazione-corrispettivi.md) | Conferma di annullamento. | Scegli secondo il caso. |
| *Anomala differenza tra data carico e data documento. Si prega di verificarne la correttezza. Vuoi continuare?* | Magazzino: [Carico Merci](../magazzino/carico-merci.md) | Fra le due date passano più di 60 giorni. Un avviso uguale esiste per la data della fattura. | Controlla l'anno e correggi. |
| *Apertura Conti eseguita: è necessario annullare l'apertura per continuare.* | Utility: [Chiusura Esercizio](../utility/chiusura-esercizio.md) | L'anno è già riaperto. | Annulla la riapertura e ripetila. |
| *Articolo inesistente* | Vendite: [Pos TouchScreen](../vendite/pos-touchscreen.md) | Il codice non è in archivio. | Controlla il codice o cercalo con **PLU**. |
| *Articolo Inesistente!* | Magazzino: [Carico Merci](../magazzino/carico-merci.md) | Il codice non è in archivio. | Correggilo, oppure conferma *Vuoi crearlo?*. |
| *Articolo &lt;codice&gt;: la quantità non è un numero intero di confezioni.* / *Articolo &lt;codice&gt;: la quantità è negativa.* | Moduli di settore: [Gestione Farmaceutica](../settori/farmaceutica.md) | Riga ferma | Correggi la quantità |
| *Articolo &lt;codice&gt;: nella vendita all'estero il lotto è obbligatorio.* | Moduli di settore: [Gestione Farmaceutica](../settori/farmaceutica.md) | Riga ferma | Indica il lotto sul documento |
| *Articolo &lt;codice&gt;: nessun fornitore abituale o alternativo, non ordinato.* | Ordini: [Generazione ordini](../ordini/generazione-ordini.md) | L'articolo non ha un fornitore. | Indicalo sull'articolo e ripeti. |
| *Articolo &lt;codice&gt; non trovato* | Magazzino: [Importa Movimenti da Excel](../magazzino/importa-movimenti.md) | Il codice non esiste. | Correggilo o spunta **Crea gli articoli mancanti**. |
| *Articolo &lt;codice&gt; non trovato.* | Magazzino: [Interrogazione Articolo](../magazzino/interrogazione-articolo.md) | Il codice non esiste. | Cercalo con ++f10++. |
| *Articolo &lt;codice&gt; non trovato.* | Casse e bilance: [Gestione e Stampa Frontalini](../casse/frontalini.md) | Il codice non esiste. | Controlla codice o codice a barre. |
| *Articolo &lt;codice&gt; non trovato e codice troppo lungo per crearlo (massimo 15 caratteri)* | Magazzino: [Importa Movimenti da Excel](../magazzino/importa-movimenti.md) | Il codice supera il limite. | Accorcialo. |
| *Articolo &lt;codice&gt; non trovato e descrizione vuota: articolo non creato* | Magazzino: [Importa Movimenti da Excel](../magazzino/importa-movimenti.md) | Manca `DESCRIZIONE`. | Compilala. |
| *Articolo non trovato* | Archivi: [Distribuzione Automatica Scorte e Riordino](../archivi/articoli-distribuzione-riordino.md) | L'articolo è stato cancellato. | Toglilo dall'elenco. |
| *Articolo non trovato sui carichi selezionati.* | Magazzino: [Controllo Merci in Entrata](../magazzino/controllo-merci.md) | L'articolo acquisito a mano non è fra le righe. | Controlla il codice. |
| *Articolo non trovato: verra' creato con questo codice.* | Archivi: [Caricamento Prezzi](../archivi/articoli-caricamento-prezzi.md) | Il codice è nuovo. | Compila i dati e salva, oppure premi **Svuota** se hai sbagliato a leggere. |
| *Associare il lettore SumUp con il suo Pairing Code.* | Utility: [Impostazioni](../utility/impostazioni.md) | Salvi senza aver associato il lettore. | Premi prima **Associa**. |
| *Attenzione: e' gia' stata registrata una prima nota (n. &lt;numero&gt;) con lo stesso numero documento.* | Contabilità: [Fatture Elettroniche Passive](../contabilita/fatture-elettroniche-passive.md) | Possibile doppione. | Controlla la registrazione indicata. |
| *Attenzione: per l'ordine selezionato e' gia' stato generato un ordine a fornitore.* | Ordini: [Generazione ordini](../ordini/generazione-ordini.md) | Rischi di ordinare due volte. | Controlla gli ordini fornitori prima di proseguire. |
| *Attivare il Flag Aggiorna Data Inventario sulla Causale.* | Archivi: [Analisi Listino da Vendite/Esistenza](../archivi/analisi-listino.md) | La causale non è adatta. | Correggila in [Causali Magazzino](../archivi/causali-magazzino.md). |
| *Attivare il Flag Aggiorna Data Inventario sulla Causale.* | Inventario: [Chiusura Inventario](../inventario/chiusura.md) | La causale non aggiorna la data d'inventario. | Attiva l'opzione sulla causale. |
| *Avviando la produzione vengono scritti &lt;numero&gt; movimenti di magazzino: l'inizio produzione e l'impegno dei componenti. Confermi ?* | Magazzino: [Avanzamento Produzione](../magazzino/produzione.md) | Conferma dell'avvio. | Premi **Avvia**. |
| *Azione non disponibile* | RENTRI: [Copie dei FIR cartacei](../rentri/copie-fir-cartaceo.md) | La tua azienda non ha un ruolo da confermare in quella copia | Scegli un'altra copia |
| *Banco &lt;codice&gt;: non trovato in archivio, non movimentato.* | Magazzino: [Banchi Conservatori](../magazzino/banchi-conservatori.md) | Il banco è stato eliminato nel frattempo. | Aggiorna l'elenco. |
| *Bancone/PLU non trovato in anagrafica* | Casse e bilance: [Bilance](../casse/bilance.md) | Fra gli scarti: nessun articolo ha quella coppia. | Correggi la scheda dell'articolo e registra a mano lo scarico. |
| *Bisogna stampare il documento &lt;numero&gt; prima di procedere all'invio!* | Vendite: [Invio massivo fatture elettroniche](../vendite/invio-massivo-fatture.md) | Fattura solo salvata. | Confermala, poi riprova. |
| *Bollini azzerati su &lt;numero&gt; clienti.* | Archivi: [Bollini](../archivi/bollini.md) | Operazione riuscita. | Niente. |
| *Bollini ricalcolati su &lt;numero&gt; clienti.* | Archivi: [Bollini](../archivi/bollini.md) | Ricalcolo riuscito. | Niente. |
| *Campagna attuale chiusa su &lt;numero&gt; clienti.* | Archivi: [Bollini](../archivi/bollini.md) | Operazione riuscita. | Niente. |
| *Cancellando la produzione vengono cancellati anche i suoi movimenti di magazzino. Confermi ?* | Magazzino: [Avanzamento Produzione](../magazzino/produzione.md) | Hai premuto **Elimina**. | Conferma solo se la produzione è da annullare. |
| *Caricamento non riuscito* | Archivi: [Magazzino, documenti e contenuti dell'articolo](../archivi/articolo-linguette.md) | Il file non è stato caricato. | Controlla la dimensione e riprova. |
| *Caricare un file ELGA per volta (un file = un bancone).* | Casse e bilance: [Bilance](../casse/bilance.md) | Hai scelto più file. | Caricane uno per volta. |
| *Carico Merci n. &lt;numero&gt;/&lt;registro&gt; non trovato in archivio !* | Inventario: [Acquisizione ed Esportazione](../inventario/acquisizione.md) | Il carico non esiste nell'anno di lavoro. | Controlla numero, registro e anno. |
| *Causale Contabile acquisti non impostata o non valida !* | Magazzino: [Controllo Merci in Entrata](../magazzino/controllo-merci.md) | Manca la causale nelle impostazioni della ditta. | Impostala nella scheda della [ditta](../archivi/ditte.md). |
| *Causale Contabile Incassi non Impostata o non Valida.* / *Causale Contabile Pagamenti non Impostata o non Valida.* | Scadenze: ["Scadenziario Clienti e Fornitori"](../scadenze/scadenziario.md) | Manca la causale nella ditta. | Impostala nella [ditta](../archivi/ditte.md). |
| *Causale Mag. Riporto Esistenze non valida o non impostata!* | Utility: [Ricalcolo](../utility/ricalcolo.md) | Nella ditta manca la causale del riporto. | Impostala nella scheda della [ditta](../archivi/ditte.md). |
| *Causale Vendita non impostata o non valida!* | Vendite: [Pos TouchScreen](../vendite/pos-touchscreen.md) | Manca la causale nella ditta. | Completa la [Ditta](../archivi/ditte.md). |
| *Certificato del Sistema Tessera Sanitaria non trovato: serve a cifrare codice fiscale e pincode. Contattare l'assistenza per installarlo.* | Trasferimenti: [Invio Dati 730 Precompilati](../trasferimenti/invio-dati-730.md) | Manca il certificato. | Chiedi all'assistenza. |
| *Chiusura Conti eseguita: è necessario annullare la chiusura per continuare.* | Utility: [Chiusura Esercizio](../utility/chiusura-esercizio.md) | L'anno è già chiuso. | Annulla la chiusura e ripetila. |
| *Chiusura terminata con differenze* | Inventario: [Chiusura Inventario](../inventario/chiusura.md) | Qualche articolo non coincide ancora con le letture. | Premi **Scarica differenze (CSV)** e controlla quegli articoli. |
| *Ci sono ancora &lt;numero&gt; righe di impegno: verranno tolte. Confermi ?* | Magazzino: [Avanzamento Produzione](../magazzino/produzione.md) | Chiudi senza aver consumato tutto ciò che era impegnato. | Se hai dimenticato dei consumi, annulla e registrali. |
| *Ci sono componenti con il costo a zero. Continuare ?* | Magazzino: [Distinte di Produzione](../magazzino/distinte.md) | Qualche costo manca. | Premi **Costi da Acquisto** o prosegui. |
| *Ci sono &lt;numero&gt; articoli modificati e non ancora salvati. Vuole proseguire perdendo le modifiche?* | Archivi: [Modifica Articoli da Griglia](../archivi/articoli-modifica-griglia.md) | Stai per svuotare o ricaricare la griglia. | **Annulla** per tornare a salvare. |
| *Ci sono &lt;numero&gt; righe di impegno fatte in anni diversi da quello corrente: vanno rimosse dall'esercizio in cui sono state generate.* | Magazzino: [Avanzamento Produzione](../magazzino/produzione.md) | La produzione è cominciata l'anno prima. Non viene scritto niente: gli impegni di quest'anno restano. | Togli gli impegni lavorando nell'anno in cui sono nati, poi chiudi. |
| *Ci sono &lt;numero&gt; righe ferme per anomalie, elencate con FERMO nelle note: i loro documenti non partono.* | Moduli di settore: [Gestione Farmaceutica](../settori/farmaceutica.md) | Alcuni documenti hanno anomalie | **No** per correggerle prima; **Sì** per generare il file con gli altri |
| *Ci sono registrazioni senza la data del documento: non entrano nell'elenco finché non vengono corrette.* | Contabilità: [Elenco Clienti e Fornitori](../contabilita/elenco-clienti-fornitori.md) | Registrazioni incomplete, elencate sotto con il numero. | Aggiungi la data in prima nota. |
| *Cliente sul barcode diverso da cliente su Conferimento!* | Vendite: [Scontrini](../vendite/scontrini.md) | Il cliente non è quello dello scontrino. | I punti sono già registrati: verifica lo scontrino. |
| *Clienti senza indirizzo email, saltati: &lt;numero&gt;.* | Scadenze: ["Calcolo e Invio Estratti Conto"](../scadenze/estratti-conto.md) | Indirizzo mancante. | Completa l'anagrafica. |
| *Codice a barre non valido!* | Vendite: [Scontrini](../vendite/scontrini.md) | Il codice letto non è di uno scontrino. | Rileggilo. |
| *Codice a Barre vuoto* | Archivi: [Magazzino, documenti e contenuti dell'articolo](../archivi/articolo-linguette.md) | Hai premuto **Check** senza codice. | Scrivi o leggi il codice. |
| *Codice abilitazione per l'invio e il controllo esiti delle Fatture PA non impostato.* | Vendite: [Invio massivo fatture elettroniche](../vendite/invio-massivo-fatture.md) | La ditta non è abilitata all'invio. | Contatta la R.S.A. ai recapiti indicati nel messaggio. |
| *Codice Articolo &lt;codice&gt; non valido !* | Trasferimenti: [Ricezione Dati](../trasferimenti/ricezione-dati.md) | L'articolo del DDT non esiste. | Crealo in [Articoli](../archivi/articoli.md). |
| *Codice Articolo non trovato in archivio !* | Inventario: [Letture Inventario](../inventario/letture.md) | Il codice non esiste. | Controllalo o inserisci l'[articolo](../archivi/articoli.md). |
| *Codice Articolo non valido : &lt;codice&gt;* | Inventario: [Acquisizione ed Esportazione](../inventario/acquisizione.md) | Motivo di scarto: il codice non esiste. | Correggilo nel foglio. |
| *Codice carica obbligatorio se presente il Codice Fiscale Dichiarante!* | Contabilità: [Comunicazione Trimestrale Operaz. IVA](../contabilita/comunicazione-trimestrale-iva.md) | Dichiarante senza carica. | Scegli la **Carica**. |
| *Codice Fiscale Cliente non impostato!* | Archivi: [Gestione Clienti](../archivi/clienti.md) | Manca un dato per l'autorizzazione al trattamento dei dati. Messaggi simili riguardano indirizzo, città e i dati della tua azienda. | Completa il dato indicato: quelli dell'azienda stanno in [Ditte](../archivi/ditte.md). |
| *Codice Fiscale Dichiarante non valido!* | Contabilità: [Comunicazione Trimestrale Operaz. IVA](../contabilita/comunicazione-trimestrale-iva.md) | Codice fiscale errato. | Correggilo. |
| *Codice Fiscale Dichiarante obbligatorio per i contribuenti diversi dalle persone fisiche!* | Contabilità: [Comunicazione Trimestrale Operaz. IVA](../contabilita/comunicazione-trimestrale-iva.md) | La ditta è una società. | Indica il codice fiscale di chi firma. |
| *CODICE FISCALE DUPLICATO CON &lt;tipo&gt; &lt;codice&gt; - RIGO &lt;numero&gt;* | Contabilità: [Elenco Clienti e Fornitori](../contabilita/elenco-clienti-fornitori.md) | Stesso codice fiscale. | Controlla quale è giusta. |
| *Codice Fiscale non valido!* | Vendite: [Scontrini](../vendite/scontrini.md) | Il codice è scritto male. | Correggilo. |
| *Codice Fiscale non Valido ! Vuoi Continuare ?* | Contabilità: [Cointestatari Fatture](../contabilita/cointestatari-fatture.md) | Il codice fiscale non supera il controllo. | **Annulla** e correggilo; **Continua** solo se è giusto. |
| *Codice Fiscale non Valido ! Vuoi Continuare ?* | Contabilità: [Dettagli Corrispettivi](../contabilita/dettagli-corrispettivi.md) | Il codice fiscale non supera il controllo. | **Correggi**; **Continua** solo se è giusto. |
| *Codice Fiscale Società obbligatorio in presenza di Codice carica pari a 9!* | Contabilità: [Comunicazione Trimestrale Operaz. IVA](../contabilita/comunicazione-trimestrale-iva.md) | Carica 9 senza società. | Compila **Cod. Fisc. Società**. |
| *Codice inesistente.* | Archivi: [Cancellazione Articoli](../archivi/articoli-cancellazione.md) | Un codice del filtro non esiste. | Usa la lente. |
| *Codice inesistente.* | Archivi: [Caricamento Prezzi](../archivi/articoli-caricamento-prezzi.md) | Un codice della classificazione non esiste. | Usa la lente. |
| *Codice IVA esente non impostato o non valido nei parametri della Ditta: impossibile continuare.* | Vendite: [Emissione fatture](../vendite/emissione-fatture.md) | Manca il codice IVA esente. | Completa la [ditta](../archivi/ditte.md). |
| *Codice iva obbligatorio* | Archivi: [Scheda dell'articolo](../archivi/articolo-scheda.md) | Manca l'aliquota. | Scegli il **Codice IVA**. |
| *Codice &lt;codice&gt;: lo elimini?* | Archivi: [Prezzi e fornitori dell'articolo](../archivi/articolo-prezzi.md) | Stai togliendo un codice fornitore. | Conferma. |
| *Codice Nazione Ditta non valido!* / *Manca codice fiscale ditta!* / *Codice fiscale ditta non valido!* | Contabilità: [Spesometro](../contabilita/spesometro.md) | Dati della ditta incompleti. | Correggili nella [ditta](../archivi/ditte.md). |
| *Codice reparto obbligatorio* | Archivi: [Scheda dell'articolo](../archivi/articolo-scheda.md) | La ditta richiede il reparto. | Scegli il **Reparto**. |
| *Codice Tessera già attribuito al cliente (&lt;codice&gt;)!* | Archivi: [Le altre linguette del cliente](../archivi/cliente-linguette.md) | La tessera è già di un altro cliente. | Controlla il codice, o togli la tessera all'altro cliente. |
| *Codici aggancio fatture elettroniche non impostati per il fornitore &lt;fornitore&gt;* | Magazzino: [Controllo Merci in Entrata](../magazzino/controllo-merci.md) | Il programma non sa come riconoscere gli articoli. | Completa la scheda del fornitore. |
| *Codici non trovati in archivio, non riportati: &lt;codici&gt;* | Magazzino: [Carico Merci](../magazzino/carico-merci.md) | Il lettore ha letto codici sconosciuti. | Crea gli articoli e inserisci le righe a mano. |
| *Colonna BARCODE non trovata nel documento* | Archivi: [Gestione Listini Fornitori](../archivi/listini-fornitori.md) | Come sopra. | Aggiungi la colonna. |
| *Colonna CODICE non trovata nel documento* | Archivi: [Gestione Listini Fornitori](../archivi/listini-fornitori.md) | Manca il nome della colonna. | Correggi la prima riga del file. |
| *Colonna CODICE non trovata nel documento.* | Vendite: [Vendita al banco](../vendite/vendita-al-banco.md) | Nel foglio manca l'intestazione. | Aggiungi la riga delle intestazioni. |
| *Colonna CODICE non trovata nel file excel!* | Magazzino: [Importa Movimenti da Excel](../magazzino/importa-movimenti.md) | Manca un'intestazione. Lo stesso vale per le altre colonne obbligatorie. | Correggi la prima riga del foglio. |
| *Commessa non trovata.* | Vendite: [Analisi Commessa](../vendite/analisi-commessa.md) | Il codice non esiste. | Cercala con la lente. |
| *Commessa obbligatoria per questa causale.* | Magazzino: [Movimenti di Magazzino](../magazzino/movimenti.md) | La causale la richiede. Lo stesso vale per il centro di costo. | Indicala. |
| *Con assegno da incassare, messe in parcheggio: &lt;numero&gt;* | Scadenze: ["Incassi degli agenti"](../scadenze/incassi-agente.md) | Assegni con data successiva. | Incassali quando maturano. |
| *Conferma la pulizia della griglia?* | Archivi: [Analisi Listino da Vendite/Esistenza](../archivi/analisi-listino.md) | Hai premuto **Pulisci**. | Conferma. |
| *Confermi il ricalcolo delle provvigioni?* | Vendite: [Provvigioni](../vendite/provvigioni.md) | Stai per riscrivere le provvigioni. | Conferma solo se vuoi sostituirle. |
| *Confermi la cancellazione degli archivi bilance e la ritrasmissione completa?* | Casse e bilance: [Bilance](../casse/bilance.md) | Hai chiesto lo svuotamento delle bilance ZENITH. | Conferma solo se il banco può restare fermo il tempo dell'invio. |
| *Confermi la cancellazione dell’intero listino del fornitore &lt;fornitore&gt;?* | Archivi: [Gestione Listini Fornitori](../archivi/listini-fornitori.md) | Hai premuto **Elimina** nell'elenco. | **Cancella** solo se vuoi togliere tutte le righe. |
| *Confermi la cancellazione di &lt;numero&gt; articoli?* | Archivi: [Cancellazione Articoli](../archivi/articoli-cancellazione.md) | Prima conferma. | **Continua** solo se il numero è quello atteso. |
| *Confermi la Chiusura dell’Inventario?* | Inventario: [Chiusura Inventario](../inventario/chiusura.md) | Conferma prima di scrivere. | Conferma se hai controllato il tabulato. |
| *Confermi l'aggiornamento dei costi delle distinte di produzione ?* | Magazzino: [Distinte di Produzione](../magazzino/distinte.md) | Avvii l'aggiornamento di tutti i costi. | Leggi l'avviso qui sotto. |
| *Confermi l'annullamento del fir?* | RENTRI: [Gestione FIR Emessi](../rentri/fir-emessi.md) | Conferma di **ANNULLA** | Conferma solo se il trasporto non si fa |
| *Confermi la rimozione di tutti i &lt;numero&gt; articoli dal paniere?* | Archivi: [Gestione Panieri](../archivi/panieri.md) | Hai premuto **Svuota**. | Conferma. |
| *Confermi la rimozione di tutti i &lt;numero&gt; clienti dalla lista?* | Archivi: [Liste di Mailing](../archivi/liste-di-mailing.md) | Hai premuto **Svuota**. | Conferma solo se vuoi ripartire da zero. |
| *Confermi la variazione degli sconti?* | Archivi: [Variazione Sconti](../archivi/varia-sconti.md) | Stai per scrivere. | Conferma se l'anteprima è giusta. |
| *Confermi la variazione dei Listini?* | Archivi: [Apporta Variazioni](../archivi/apporta-variazioni.md) | Stai per cambiare i prezzi. | Conferma. |
| *Confermi la variazione delle provvigioni?* | Archivi: [Variazione Provvigioni](../archivi/varia-provvigioni.md) | Stai per scrivere. | Conferma. |
| *Confermi l’azzeramento degli articoli negativi alla data indicata?* | Inventario: [Azzeramenti](../inventario/azzeramenti.md) | Conferma per le esistenze negative. | Conferma se hai controllato data e deposito. |
| *Confermi l’azzeramento degli articoli non inventariati alla data indicata?* | Inventario: [Chiusura Inventario](../inventario/chiusura.md) | Avvii l'azzeramento. | Conferma solo dopo aver visto l'elenco. |
| *Confermi l'azzeramento dei bollini della campagna precedente di &lt;numero&gt; clienti?* | Archivi: [Bollini](../archivi/bollini.md) | Prima domanda di **Azzera Precedente**. | Premi **Continua**. |
| *Confermi l'eliminazione della lista "&lt;lista&gt;" e dei suoi &lt;numero&gt; clienti?* | Archivi: [Liste di Mailing](../archivi/liste-di-mailing.md) | Hai premuto **Elimina**. | Conferma: si cancella la lista, non i clienti. |
| *Confermi l'eliminazione del paniere "&lt;nome&gt;" e dei suoi &lt;numero&gt; articoli?* | Archivi: [Gestione Panieri](../archivi/panieri.md) | Hai premuto **Elimina**. | Conferma: spariscono solo i collegamenti. |
| *Confermi l’Esportazione?* | Contabilità: [Esportazione Movimenti](../contabilita/esportazione-movimenti.md) | Conferma prima di partire. | Conferma se i filtri sono giusti. |
| *Confermi l' esportazione completa ?* | Trasferimenti: [Generazione Dati](../trasferimenti/generazione-dati.md) | Hai scelto `COMPLETA`. | Conferma: il lavoro può richiedere tempo. |
| *Confermi l' esportazione di tutte le variazioni dall' inizio dell' anno ?* | Trasferimenti: [Generazione Dati](../trasferimenti/generazione-dati.md) | Hai scelto le variazioni da inizio anno. | Conferma, o riduci il periodo. |
| *Confermi l’inizializzazione?* | Inventario: [Azzeramenti](../inventario/azzeramenti.md) | Seconda conferma. | Conferma o annulla. |
| *Confermi l'invio dell'SMS ai &lt;numero&gt; destinatari selezionati?* | Archivi: [Gestione Compleanni](../archivi/compleanni.md) | Conferma prima di spedire. | Controlla il numero e conferma. |
| *Confermi l'invio dell'SMS ai &lt;numero&gt; numeri dei destinatari selezionati?* | Archivi: [Liste di Mailing](../archivi/liste-di-mailing.md) | Conferma prima di spedire. | Controlla il numero: ogni SMS ha un costo. |
| *Configurazione non trovata!* / *Facile Mobile non è ancora configurato: contattare l'assistenza.* | Trasferimenti: [Generazione Dati](../trasferimenti/generazione-dati.md) | Facile Mobile non è ancora configurato. | Chiedi all'assistenza. |
| *Configurazione non trovata!* / *Manca la configurazione per il Sistema Tessera Sanitaria: contattare l'assistenza.* | Trasferimenti: [Invio Dati 730 Precompilati](../trasferimenti/invio-dati-730.md) | L'invio non è stato ancora preparato. | Chiedi all'assistenza. |
| *Con la conferma manuale bisogna prima guardare l'anteprima e scegliere le righe.* | Archivi: [Variazione Listini di Vendita](../archivi/varia-listini.md) | Hai premuto **Applica** senza anteprima. | Premi **Anteprima**. |
| *Con questa procedura vengono azzerati i dati delle letture acquisite. Tutti i dati andranno persi.* | Inventario: [Azzeramenti](../inventario/azzeramenti.md) | Prima conferma per eliminare le letture. | Prosegui solo se l'inventario è chiuso. |
| *Contabilizzate &lt;numero&gt; fatture su &lt;numero&gt; esaminate.* | Vendite: [Contabilizza e controllo](../vendite/contabilizza.md) | Esito. | Leggi gli eventuali avvisi. |
| *Contatori dell'articolo ricalcolati.* | Archivi: [Scheda dell'articolo](../archivi/articolo-scheda.md) | **Ricalcola** è finito. | Niente. |
| *Controllare i lotti chiusi nella data indicata, poi premere di nuovo Riapri.* | Archivi: [Chiusura Lotti](../archivi/articoli-chiusura-lotti.md) | È il primo passo della riapertura. | Controlla e premi **Riapri**. |
| *Da &lt;numero&gt; canoni nasceranno le fatture. Confermi l'emissione?* | Vendite: [Fatture ricorrenti](../vendite/fatture-ricorrenti.md) | Conferma. | **Emetti** o **Annulla**. |
| *Data dell'anno &lt;anno&gt;, diverso dall'anno di lavoro &lt;anno&gt;* | Magazzino: [Importa Movimenti da Excel](../magazzino/importa-movimenti.md) | La riga è di un altro anno. | Importala lavorando in quell'anno. |
| *Data emissione documento assente.* | RENTRI: [Gestione FIR Emessi](../rentri/fir-emessi.md) | Il formulario non ha data | Compila **Data Emissione** e salva |
| *Data esterna all’esercizio corrente!* | Contabilità: [Stampe Contabili](../contabilita/stampe-contabili.md) | Libro Mastro fuori dall'anno. | Usa date dell'esercizio. |
| *Data fine trasporto assente o non valida* / *Data inizio trasporto maggiore data fine trasporto.* | RENTRI: [Gestione Movimenti](../rentri/registro-movimenti.md) | Date del trasporto mancanti o invertite | Correggile |
| *Data fuori dall'esercizio corrente. Vuoi continuare ?* | Magazzino: [Movimenti di Magazzino](../magazzino/movimenti.md) | La data è di un altro anno. | Correggila, o premi **Continua** se è voluto. |
| *Data fuori dell'esercizio corrente! Vuoi continuare?* | Magazzino: [Carico Merci](../magazzino/carico-merci.md) | La data del carico non è nell'anno di lavoro. | Premi **Correggi**, oppure **Continua** se è voluto. |
| *Data Iniziale e Data Finale sul filtro di ricerca non possono ricadere in due mesi diversi!* | Vendite: [Emissione fatture](../vendite/emissione-fatture.md) | Controllo di **Controlla Date DDT**. | Fattura un mese per volta. |
| *Data non valida.* | RENTRI: [Gestione Movimenti](../rentri/registro-movimenti.md) | La data è precedente al 13/02/2025 | Correggi la data |
| *Dati campo obbligatorio assenti*, seguito dal dato | Archivi: [Altre tabelle](../archivi/altre-tabelle.md) | Nell'anagrafica banchi: marca, categoria o modello mancanti o inesistenti. | Sceglili con la lente. |
| *Deposito Attivo non Impostato!* | Casse e bilance: [Bilance](../casse/bilance.md) | Manca il deposito. | Scegli **Deposito**, o imposta **Deposito Principale** nella scheda della ditta. |
| *Deposito attivo non impostato o non valido!* | Vendite: [Pos TouchScreen](../vendite/pos-touchscreen.md) | Manca il deposito attivo. | Impostalo nella ditta. |
| *Deposito inesistente.* | Archivi: [Aggiornamento Ubicazione](../archivi/articoli-ubicazione.md), [Esportazioni su Excel](../archivi/articoli-esportazioni-excel.md) | Il codice del deposito non esiste. | Usa la lente. |
| *Deposito inesistente.* | Archivi: [Fuori Assortimento con Ubicazione](../archivi/articoli-fuori-assortimento.md), [Stampe Articoli](../archivi/articoli-stampe.md) | Il codice non esiste. | Usa la lente. |
| *Deposito &lt;numero&gt;  Articolo &lt;codice&gt; - Esistenza insufficiente per poter effettuare la vendita!* | Vendite: [Scheda del documento](../vendite/documento.md) | Nella scheda della ditta è attivo **Blocca Scarico senza Giacenza** e nel deposito della riga non c'è abbastanza merce. Il documento non viene confermato. | Riduci la quantità, cambia deposito o registra prima il carico. |
| *Deposito non impostato o non valido!* | Magazzino: [Importa Movimenti da Excel](../magazzino/importa-movimenti.md) | Deposito mancante. Un messaggio uguale esiste per la causale. | Sceglilo. |
| *Deposito principale non impostato o non valido !* | Inventario: [Acquisizione ed Esportazione](../inventario/acquisizione.md) | Manca nella scheda della ditta. | Impostalo. |
| *Descrizione della promozione mancante* | Vendite: [Promozioni Sellout](../vendite/promozioni-sellout.md) | Manca il nome. | Scrivilo. |
| *Descrizione obbligatoria.* | Archivi: [Provvigioni per sconto](../archivi/provvigioni-per-sconto.md) | Manca il nome. | Scrivilo. |
| *Deve essere eseguita la numerazione dei Progressivi!* | RENTRI: [Invio Massivo Rentri](../rentri/invio-massivo.md) | Fra gli spuntati ce n'è uno senza progressivo | Premi **Assegna Progressivi** |
| *Deve essere eseguita la numerazione dei Progressivi!* / *Prima dell'invio è necessario attribuire i progressivi.* | RENTRI: [Gestione Movimenti](../rentri/registro-movimenti.md) | Il movimento non ha progressivo | Premi **Assegna Progressivi** |
| *Deve essere presente almeno un trasportatore* | RENTRI: [Gestione FIR Digitale](../rentri/fir-digitale.md) | Nessun trasportatore in **Partenza** | Aggiungilo |
| *Deve essere selezionata una Nota di variazione!* | Contabilità: [Gestione Aggregazioni](../contabilita/aggregazioni.md) | **Separa** con nessuna o più righe. | Seleziona una sola riga. |
| *Devi selezionare un solo ordine!* | Ordini: [Ordini clienti](../ordini/ordini-clienti.md) | Il comando lavora su un ordine alla volta. | Lascia una sola spunta. |
| *Devono essere indicate i riferimenti alle operazioni di carico (Anno e Progressivo Rentri)* | RENTRI: [Gestione Movimenti](../rentri/registro-movimenti.md) | Scarico senza carico di provenienza | Usa **Aggiungi Riferimento** |
| *Documento N. &lt;numero&gt;: evaso in parte e non frazionabile, il resto non si fattura.* | Vendite: [Emissione fatture](../vendite/emissione-fatture.md) | L'ordine è cambiato dopo la ricerca. | Come sopra. |
| *Documento N. &lt;numero&gt;: in uso da un altro posto di lavoro.* | Vendite: [Emissione fatture](../vendite/emissione-fatture.md) | Documento aperto da un collega. | Fallo chiudere e ripeti. |
| *Documento N. &lt;numero&gt;: &lt;motivo&gt;* | Vendite: [Contabilizza e controllo](../vendite/contabilizza.md) | Documento saltato. | Correggilo e ripeti. |
| *Documento N. &lt;numero&gt;: non e' piu' da emettere, lo stato e' cambiato.* | Vendite: [Emissione fatture](../vendite/emissione-fatture.md) | Un collega l'ha già fatturato o annullato. | Premi di nuovo **Cerca Documenti**. |
| *Documento N. &lt;numero&gt;: non resta niente da fatturare.* | Vendite: [Emissione fatture](../vendite/emissione-fatture.md) | Tutte le righe dell'ordine sono già state consegnate. | Apri l'ordine e controlla le righe. |
| *E' gia' stato registrato un documento con lo stesso numero il &lt;data&gt;. Vuoi continuare?* | Contabilità: [Gestione Prima Nota](../contabilita/prima-nota.md) | Possibile registrazione doppia. | Controlla in elenco prima di continuare. |
| *Elaborazione già in corso, lanciata da &lt;utente&gt;.* | Utility: [Elaborazioni e avvisi](../utility/elaborazioni-e-avvisi.md) | Lo sta facendo un collega. | Aspetta che finisca. |
| *Elaborazione già in corso, lanciata da &lt;utente&gt;.* | Utility: [Ricalcolo](../utility/ricalcolo.md) | Un collega sta già facendo lo stesso lavoro. | Aspetta che finisca. |
| *Eliminare il cointestatario &lt;codice&gt; ?* | Contabilità: [Cointestatari Fatture](../contabilita/cointestatari-fatture.md) | Conferma di cancellazione. | Conferma solo se sei sicuro. |
| *Eliminare il gruppo "&lt;descrizione&gt;"? Ne fanno parte &lt;numero&gt; utenti, che lo perderanno insieme ai suoi permessi.* | Utenti: [Gruppi Utenti](../utenti/gruppi-utenti.md) | Conferma di eliminazione. | **Elimina** o **Annulla**. |
| *Eliminare il listino del fornitore &lt;fornitore&gt;?* | Archivi: [Prezzi e fornitori dell'articolo](../archivi/articolo-prezzi.md) | Hai premuto **Elimina**. | Conferma. |
| *Eliminare l'aggancio del cliente &lt;cliente&gt;?* | Archivi: [Agganci Trasf. Documenti](../archivi/agganci-documenti.md) | Hai premuto **Elimina**. | Conferma se il codice non serve più. |
| *Eliminare la lettura n. &lt;numero&gt;* | Inventario: [Letture Inventario](../inventario/letture.md) | Hai premuto **Elimina**. | Conferma o annulla. |
| *Eliminare la liquidazione salvata? I valori scritti a mano vanno persi e il periodo viene ricalcolato.* | Contabilità: [Liquidazione IVA](../contabilita/liquidazione-iva.md) | Conferma di **Elimina**. | **Elimina** o **Annulla**. |
| *Eliminare la regola "&lt;descrizione&gt;"?* | Archivi: [Calcolo Scorta Ottimale](../archivi/articoli-scorta-ottimale.md) | Hai premuto **Elimina**. | Conferma. |
| *Eliminare la relazione con &lt;codice&gt;?* | Archivi: [Magazzino, documenti e contenuti dell'articolo](../archivi/articolo-linguette.md) | Hai premuto **Elimina**. | Conferma. |
| *Eliminare la riga &lt;codice&gt; dal listino?* | Archivi: [Gestione Listini Fornitori](../archivi/listini-fornitori.md) | Stai togliendo una riga. | Conferma. |
| *Eliminare l'associazione del cliente &lt;cliente&gt;?* | Archivi: [Giri agenti](../archivi/giri-agenti.md) | Hai premuto **Elimina**. | Conferma se il cliente non va più visitato. |
| *Eliminare l'associazione del gruppo &lt;gruppo&gt;?* | Archivi: [Associazione Gruppi](../archivi/associazione-gruppi.md) | Hai premuto **Elimina**. | Conferma se la regola non serve più. |
| *Email inviate: &lt;numero&gt;.* / *PEC inviate: &lt;numero&gt;.* | Scadenze: ["Calcolo e Invio Estratti Conto"](../scadenze/estratti-conto.md) | Riepilogo finale. | Nessuna azione. |
| *Emesse &lt;numero&gt; fatture da &lt;numero&gt; documenti.* | Vendite: [Emissione fatture](../vendite/emissione-fatture.md) | Esito. | Leggi le eventuali segnalazioni. |
| *E' necessario acquistare del credito per poter effettuare l'invio delle fatture elettroniche.* | Vendite: [Cruscotto fatture elettroniche](../vendite/cruscotto-fatture.md) | Credito esaurito. | Acquista altro credito. |
| *E' necessario indicare prima l'articolo!* | Vendite: [Scheda del documento](../vendite/documento.md) | Riga senza articolo. | Indica l'articolo. |
| *E' necessario selezionare almeno una riga!* | Archivi: [Tassonomie](../archivi/tassonomie.md) | Nessun articolo selezionato. | Clicca le righe. |
| *E' necessario selezionare almeno una riga!* | Vendite: [Invio massivo fatture elettroniche](../vendite/invio-massivo-fatture.md) | Nessuna fattura spuntata. | Spunta le fatture. |
| *E' necessario selezionare almeno una riga!* | RENTRI: [Copie dei FIR cartacei](../rentri/copie-fir-cartaceo.md) | Nessuna riga selezionata | Clicca una riga |
| *E' necessario selezionare almeno una riga!* | RENTRI: [Invio Massivo Rentri](../rentri/invio-massivo.md) | Nessuna spunta in **Sel.** | Spunta i movimenti |
| *E' necessario selezionare un agente!* | Archivi: [Agenti](../archivi/agenti.md) | Hai premuto **Modifica** senza una riga selezionata. | Clicca un agente. |
| *E' necessario selezionare una regola!* | Archivi: [Calcolo Scorta Ottimale](../archivi/articoli-scorta-ottimale.md) | Nessuna riga selezionata. | Clicca una regola. |
| *E' necessario selezionare una riga!* | Vendite: [Scheda del documento](../vendite/documento.md) | Nessuna riga scelta. | Clicca una riga. |
| *E' necessario selezionare una riga!* | Vendite: [Scontrini](../vendite/scontrini.md) | Nessuno scontrino selezionato. | Clicca sulla riga. |
| *E' necessario selezionare una riga!* | Ordini: [Ordini clienti](../ordini/ordini-clienti.md), [Ordini fornitori](../ordini/ordini-fornitori.md) | Nessun ordine selezionato. | Clicca su un ordine. |
| *E' necessario selezionare una riga!* | Scadenze: ["Scadenziario Clienti e Fornitori"](../scadenze/scadenziario.md) | Nessuna scadenza scelta. | Clicca la riga. |
| *E' necessario selezionare una riga!* | Scadenze: [Distinte Incasso e Distinte Pagamento](../scadenze/distinte.md) | **Modifica** senza una riga scelta. | Clicca una distinta. |
| *E' necessario selezionare una riga!* | RENTRI: [Gestione Movimenti](../rentri/registro-movimenti.md) | Nessun movimento selezionato | Clicca una riga |
| *E' necessario selezionare una riga!* | Moduli di settore: [Documenti Accompagnatori Semplificati](../settori/energy.md) | **Duplica** senza riga | Clicca il DAS |
| *E' necessario selezionare un registro!* | RENTRI: [Gestione Movimenti](../rentri/registro-movimenti.md) | Il comando lavora su un registro solo | Scegli il **Registro** nei filtri |
| *E' obbligatorio indicare la matricola!* | Inventario: [Letture Inventario](../inventario/letture.md) | L'articolo è a matricola. | Indicala. |
| *Errore durante la verifica del FIR* | RENTRI: [Gestione FIR Ricevuti](../rentri/fir-ricevuti.md) | Il portale non ha risposto | Riprova |
| *Errori di Comunicazione Fattura n. &lt;numero&gt;* | Vendite: [Invio massivo fatture elettroniche](../vendite/invio-massivo-fatture.md) | Il collegamento non è riuscito. | Leggi il dettaglio e riprova. |
| *"Escludi" è spuntato: indichi &lt;cosa&gt; da escludere.* | Scadenze: [Stampe dello scadenziario](../scadenze/stampe-scadenziario.md) | **Escludi** senza codice. | Indica il codice o togli la spunta. |
| *Esiste già un gruppo "&lt;descrizione&gt;".* | Utenti: [Gruppi Utenti](../utenti/gruppi-utenti.md) | Nome già usato. | Cambialo. |
| *E' stato raggiunto il massimo numero di utenti* | Utenti: [Gestione Utenti](../utenti/utenti.md) | La licenza non ne permette altri. | Contatta l'assistenza. |
| *E' stato superato il fido concesso al cliente* | Ordini: [Ordini clienti](../ordini/ordini-clienti.md) | Il cliente supera il credito massimo concesso. | Fai incassare; solo un amministratore può proseguire. |
| *E' stato superato il Fido concesso al Cliente (&lt;fido&gt;) per l' importo di &lt;importo&gt;* | Vendite: [Scheda del documento](../vendite/documento.md) | Il cliente ha superato il credito che gli concedi. | Incassa, oppure alza il fido nella scheda del cliente. |
| *E' stato superato il fido concesso al cliente (€ &lt;fido&gt;) per l'importo di € &lt;importo&gt;. Vuoi continuare?* | Vendite: [Pos TouchScreen](../vendite/pos-touchscreen.md) | Con questo documento il cliente supera il credito che gli concedi. | **Continua** per emetterlo lo stesso, **Annulla** per rinunciare. Su ordini e preventivi il controllo non si fa. |
| *… estensione non prevista (attese …).* | Trasferimenti: [Ricezione Dati](../trasferimenti/ricezione-dati.md) | Il file non è del tipo atteso. | Controlla di aver scelto l'importazione giusta. |
| *Fattura N. &lt;numero&gt;: emessa ma non contabilizzata (&lt;motivo&gt;)* | Vendite: [Emissione fatture](../vendite/emissione-fatture.md) | La registrazione contabile non è riuscita. | Correggi e usa [Contabilizza](../vendite/contabilizza.md). |
| *File correttamente generato!* | Contabilità: [Spesometro](../contabilita/spesometro.md) | Operazione riuscita. | Trasmetti il file. |
| *File del registro non trovato!* | RENTRI: [Conservazione Registro Cronologico](../rentri/conservazione-registro.md) | Il file non è più sul server | Rigeneralo |
| *File di Interscambio non Valido!* | Trasferimenti: [Ricezione Dati](../trasferimenti/ricezione-dati.md) | Il file non è nel tracciato atteso, o è rovinato. | Fattelo rimandare. |
| *Fir già annullato* | RENTRI: [Gestione FIR Emessi](../rentri/fir-emessi.md) | L'annullamento è già avvenuto | Emetti un nuovo formulario |
| *Fir non trovato!* | RENTRI: [Gestione FIR Ricevuti](../rentri/fir-ricevuti.md) | Il numero non esiste sul portale | Ricontrollalo sul formulario |
| *Formato foglio non valido: manca la colonna CODICE nell'intestazione.* | Archivi: [Gestione Listini di Vendita](../archivi/listini-vendita.md) | Manca il nome della colonna. | Aggiungi l'intestazione, o parti dal modello. |
| *Formato non valido!* | RENTRI: [Gestione FIR Ricevuti](../rentri/fir-ricevuti.md) | Il numero non rispetta la forma richiesta | Riscrivilo con gli spazi |
| *Fornitore non trovato.* | Archivi: [Analisi Fornitore](../archivi/analisi-fornitore.md), [Gestione Listini Fornitori](../archivi/listini-fornitori.md) | Il codice non esiste. | Usa la lente. |
| *Fornitore non trovato.* | Archivi: [Prezzi e fornitori dell'articolo](../archivi/articolo-prezzi.md) | Il codice del fornitore non esiste. | Sceglilo con la lente. |
| *Funzione non disponibile in questa versione* | Archivi: [Chiusura Lotti](../archivi/articoli-chiusura-lotti.md) | La licenza per l'ortofrutta gestisce i lotti in altro modo. | Niente. |
| *Gia' confermate nel frattempo: &lt;numero&gt;* | Scadenze: ["Incassi degli agenti"](../scadenze/incassi-agente.md) | Le ha confermate un altro utente. | Nessuna azione. |
| *Gli anni da confrontare vanno dal 2002 in poi.* | Analisi dati: [Venduto Agenti](../analisi-dati/venduto-agenti.md) | Un anno manca o è troppo vecchio. | Correggilo. |
| *Gli articoli che soddisfano il filtro sono &lt;numero&gt;: l'estrazione si ferma ai primi &lt;numero&gt;. Restringa il filtro per averli tutti.* | Archivi: [Esportazioni su Excel](../archivi/articoli-esportazioni-excel.md) | Il limite è 20.000 articoli. | Esporta a gruppi. |
| *Gli articoli erano già nel paniere.* | Archivi: [Gestione Panieri](../archivi/panieri.md) | Non c'era niente da aggiungere. | Niente. |
| *Gli scaglioni di quantita' non sono validi: devono essere crescenti e con quantita' finale non inferiore a quella iniziale.* | Archivi: [Prezzi e fornitori dell'articolo](../archivi/articolo-prezzi.md) | Gli scaglioni si sovrappongono. | Correggi **Da Q.tà** e **A Q.tà**. |
| *Gli sconti devono essere in ordine crescente.* | Archivi: [Provvigioni per sconto](../archivi/provvigioni-per-sconto.md) | Una fascia ha uno sconto uguale o minore di quella prima. | Riordina le fasce. |
| *I bollini di &lt;numero&gt; clienti (&lt;numero&gt; bollini) passano alla campagna precedente e vengono azzerati alla data del &lt;data&gt;. Confermi?* | Archivi: [Bollini](../archivi/bollini.md) | Hai premuto **Azzera Attuale**. | Conferma con **Azzera** se i numeri sono quelli attesi. |
| *I carichi non hanno il numero della fattura.* | Magazzino: [Controllo Merci in Entrata](../magazzino/controllo-merci.md) | Manca il numero; un messaggio uguale esiste per la data. | Attribuiscili con **Num. Fattura**. |
| *I conti delle spese per questo tracciato non sono configurati: contattare l'assistenza.* | Trasferimenti: [Esportazione Documenti](../trasferimenti/esportazione-documenti.md) | Il tracciato SISTEMI DATA non è stato preparato. | Chiedi all'assistenza. |
| *I criteri sono cambiati: la lista è stata ricaricata. Controllarla, poi ripetere il comando.* | Archivi: [Chiusura Lotti](../archivi/articoli-chiusura-lotti.md) | Hai cambiato un filtro dopo **Mostra**. | Controlla l'elenco e ripeti. |
| *I dati del destinatario sono obbligatori* | RENTRI: [Gestione FIR Digitale](../rentri/fir-digitale.md) | Manca il destinatario | Compilalo |
| *I Dati del documento non possono essere modificati.* | Vendite: [Scheda del documento](../vendite/documento.md) | Documento già emesso. | Annullalo e ripristinalo, poi correggi. |
| *I dati del titolare sono mancanti: va inserito fra i destinatari dell'anagrafica.* | Contabilità: [Operazioni Speciali](../contabilita/operazioni-speciali.md) | Persona fisica straniera senza i dati del titolare. | Aggiungili fra i destinatari dell'anagrafica. |
| *… I dati importati aggiornano anagrafiche e listini e l'operazione non si può annullare.* | Trasferimenti: [Ricezione Dati](../trasferimenti/ricezione-dati.md) | Conferma prima di scrivere. | **Importa** se hai una copia di sicurezza, altrimenti **Annulla**. |
| *I dati sono stati correttamente salvati!* | Archivi: [Gestione Clienti](../archivi/clienti.md), [Gestione Fornitori](../archivi/fornitori.md), [Scheda dell'articolo](../archivi/articolo-scheda.md) | Il salvataggio è riuscito. | Niente. |
| *I dati sono stati correttamente salvati!* | Archivi: [Sconti e gruppi fornitori](../archivi/sconti-e-gruppi-fornitori.md) | La voce è registrata. | Niente. |
| *Identificatore postazione non impostato ! Va indicato nelle impostazioni della ditta prima di esportare.* | Trasferimenti: [Generazione Dati](../trasferimenti/generazione-dati.md) | Manca il **N. Postazione**. | Chiedi all'amministratore di indicarlo nella scheda della ditta. |
| *I documenti del periodo usano piu' di quattro codici IVA diversi: la nota di credito non puo' essere composta.* | Vendite: [Emissione fatture](../vendite/emissione-fatture.md) | Troppe aliquote insieme. | Riduci il periodo. |
| *I documenti scelti non hanno righe articolo.* | Archivi: [Conferma Listini](../archivi/conferma-listini.md) | I documenti sono vuoti. | Scegline altri. |
| *I due listini non hanno differenze, coi filtri indicati.* | Archivi: [Confronto Differenze Listini](../archivi/confronto-listini.md) | I prezzi coincidono. | Niente. |
| *I formati scelti sono diversi da quelli memorizzati nella ditta. Vuoi memorizzarli?* | Casse e bilance: [Bilance](../casse/bilance.md) | Hai cambiato i formati BIZERBA. | **Memorizza** per ritrovarli la prossima volta. |
| *Il bancone va da 0 a 99.* | Casse e bilance: [Stampe Bilance](../casse/stampe-bilance.md) | Il numero è fuori intervallo. | Correggilo. |
| *Il blocco non può essere vuoto* | RENTRI: [Gestione FIR Emessi](../rentri/fir-emessi.md) | Manca il **Blocco** | Sceglilo |
| *Il browser non ha permesso di copiare negli appunti.* | Utility: [Informazioni su Facile](../utility/informazioni-su-facile.md) | Il browser blocca la copia. | Consenti l'accesso agli appunti e riprova. |
| *Il campo Registri puo' contenere solo lettere e virgole.* | Vendite: [Emissione fatture](../vendite/emissione-fatture.md) | Registri scritti male. | Scrivi per esempio `A,B`. |
| *Il carico n. &lt;numero&gt; e' gia' stato creato ma le righe non ci sono arrivate: confermando si riprova su quello, senza crearne un altro.* | Magazzino: [Carico da Ordini](../magazzino/carico-ordini.md) | Il collegamento si è interrotto a metà. | Premi **Riprova**. |
| *Il carico n. &lt;numero&gt; ha gia' attribuito il num. di fattura &lt;numero&gt;.* | Magazzino: [Controllo Merci in Entrata](../magazzino/controllo-merci.md) | Stai sostituendo un numero già presente. | Prosegui solo se il vecchio è sbagliato. |
| *Il carico n. &lt;numero&gt; ha la data documento posteriore alla data della fattura.* | Magazzino: [Controllo Merci in Entrata](../magazzino/controllo-merci.md) | Le date non sono coerenti. | Controllale. |
| *Il Carico N. &lt;numero&gt; non ha attribuito il num. di fattura. Impossibile continuare !* | Magazzino: [Controllo Merci in Entrata](../magazzino/controllo-merci.md) | Hai contabilizzato un carico senza fattura. | Usa **Num. Fattura**. |
| *Il carico non ha righe di magazzino da acquisire.* | Inventario: [Acquisizione ed Esportazione](../inventario/acquisizione.md) | Il carico è vuoto. | Scegline un altro. |
| *Il certificato del Sistema Tessera Sanitaria è scaduto il &lt;data&gt;: contattare l’assistenza per installare quello nuovo.* | Trasferimenti: [Invio Dati 730 Precompilati](../trasferimenti/invio-dati-730.md) | Il certificato non è più valido. | Chiedi all'assistenza. |
| *Il cliente finale non può precedere quello iniziale.* | Scadenze: [Stampe dello scadenziario](../scadenze/stampe-scadenziario.md) | Intervallo errato. | Correggilo. |
| *Il cliente finale non è valido.* | Archivi: [Stampe clienti](../archivi/stampe-clienti.md) | Nella scheda clienti **A Cliente** è vuoto o viene prima di **Da Cliente**. | Correggi l'intervallo. |
| *Il cliente finale non è valido.* / *Il fornitore finale non è valido.* | Contabilità: [Stampa Scheda Clienti, Fornitori e Conti](../contabilita/stampa-schede.md) | Intervallo errato. | Correggi il codice finale. |
| *Il cliente finale precede quello iniziale.* | Archivi: [Stampe clienti](../archivi/stampe-clienti.md) | I due codici sono scambiati. | Correggi l'intervallo. |
| *Il cliente indicato come precedente non esiste.* | Archivi: [Gestione Clienti](../archivi/clienti.md) | Il codice in **Cliente Precedente** non corrisponde a nessuno. | Scegli il cliente dall'elenco o svuota il campo. |
| *Il cliente indicato come precedente è già collegato a questo cliente.* | Archivi: [Gestione Clienti](../archivi/clienti.md) | I due clienti si indicherebbero a vicenda. | Indica il cliente giusto o svuota il campo. |
| *Il cliente &lt;codice&gt; e' cessato.* | Vendite: [Vendita al banco](../vendite/vendita-al-banco.md) | Il cliente è segnato come cessato. | Scegline un altro o correggi l'anagrafica. |
| *Il cliente selezionato risulta cessato: non si possono inserire scadenze.* | Scadenze: [Scheda della scadenza](../scadenze/scadenza.md) | Cliente cessato su scadenza nuova. | Scegline un altro. |
| *Il cliente selezionato risulta cessato ! Vuoi continuare?* | Contabilità: [Gestione Prima Nota](../contabilita/prima-nota.md) | Cliente cessato. | Verifica l'intestatario. |
| *Il cliente selezionato risulta cessato!* … *Vuoi continuare?* | Scadenze: [Scheda della scadenza](../scadenze/scadenza.md) | Modifica di un cliente cessato. | **Sì** per salvare. |
| *Il cliente selezionato risulta non più attivo !* | Vendite: [Scheda del documento](../vendite/documento.md) | Cliente disattivato. | Controlla la scheda del cliente. |
| *Il codice a barre deve contenere solo cifre.* | Archivi: [Magazzino, documenti e contenuti dell'articolo](../archivi/articolo-linguette.md) | Hai premuto **Check** su un codice con lettere o altri segni. | Correggi il codice. |
| *Il codice articolo contiene un carattere non ammesso ( ? _ % * \ / . ).* | Magazzino: [Carico Merci](../magazzino/carico-merci.md) | Il codice nuovo ha un carattere vietato. | Toglilo. |
| *Il codice articolo contiene un carattere non ammesso ( ? _ % &#42; &#92; / . ).* | Archivi: [Caricamento Prezzi](../archivi/articoli-caricamento-prezzi.md) | Il codice nuovo ha un carattere vietato. | Toglilo. |
| *Il codice articolo non puo' contenere il carattere '/'. Utilizzare ad esempio '-' al suo posto.* | Archivi: [Scheda dell'articolo](../archivi/articolo-scheda.md) | C'è una barra nel codice. | Sostituiscila con un trattino. |
| *Il codice cliente finale è minore di quello iniziale.* | Archivi: [Liste di Mailing](../archivi/liste-di-mailing.md) | Intervallo scambiato nel filtro. | Correggilo. |
| *Il codice conto è obbligatorio: indica mastro, conto e sottoconto.* | Archivi: [Scheda dell'articolo](../archivi/articolo-scheda.md) | **Codice Conto** è vuoto o incompleto. | Sceglilo con la lente. |
| *Il codice del Capo Area non è valido o disponibile.* | Archivi: [Agenti](../archivi/agenti.md) | Il capo area non esiste più. | Sceglilo con la lente. |
| *Il codice del centro di Costo non è valido o disponibile.* | Archivi: [Piano dei conti](../archivi/piano-dei-conti.md) | Il centro di costo non esiste. | Sceglilo con la lente. |
| *Il codice del conto di riclassificazione non é valido o disponibile.* | Archivi: [Piano dei conti](../archivi/piano-dei-conti.md) | La combinazione di livelli non esiste. | Creala in **Conti di Riclassificazione**. |
| *Il codice del Conto non è valido o disponibile.* | Archivi: [Piano dei conti](../archivi/piano-dei-conti.md) | Il conto non esiste sotto quel mastro. | Sceglilo con la lente. |
| *Il codice del Fornitore non è valido o disponibile.* | Magazzino: [Carico Merci](../magazzino/carico-merci.md) | Il fornitore manca o non esiste. | Sceglilo dalla lente. |
| *Il codice della Causale Contabile non è valido o disponibile. Impostare la Causale Contabile delle note di credito nei parametri della Ditta (scheda Contabilita', "Note Credito Clienti").* | Vendite: [Gestione dei documenti](../vendite/gestione-documenti.md) | Manca la causale contabile delle note di credito. | Completa la [ditta](../archivi/ditte.md). |
| *Il codice della Causale di Magazzino richiesto non è valido o disponibile.* | Magazzino: [Carico Merci](../magazzino/carico-merci.md) | La causale manca o non esiste. | Sceglila dalla lente. |
| *Il codice della Causale di Magazzino richiesto non è valido o disponibile. Impostare la Causale di Magazzino dei resi da cliente nei parametri della Ditta (scheda Magazzino, "Resi da Cliente").* | Vendite: [Gestione dei documenti](../vendite/gestione-documenti.md) | Manca la causale per le note di credito. | Completa la [ditta](../archivi/ditte.md). |
| *Il Codice dell' Articolo Associato non è valido o disponibile.* | Archivi: [Scheda dell'articolo](../archivi/articolo-scheda.md) | L'articolo indicato in **Cod. Associato** non esiste. | Sceglilo con la lente. |
| *Il codice dell'articolo contiene un carattere non ammesso (&lt;carattere&gt;)* | Archivi: [Scheda dell'articolo](../archivi/articolo-scheda.md) | Il codice contiene `? _ % * .` o una barra rovesciata. | Togli il carattere. |
| *Il codice dell'articolo è obbligatorio.* | Archivi: [Scheda dell'articolo](../archivi/articolo-scheda.md) | Manca il **Codice**. | Scrivilo. |
| *Il codice dell' Articolo è uguale al codice associato.* | Archivi: [Scheda dell'articolo](../archivi/articolo-scheda.md) | Hai associato l'articolo a se stesso. | Scegline un altro. |
| *Il codice della tessera fidelity è già presente in archivio* | Archivi: [Gestione Clienti](../archivi/clienti.md) | La tessera indicata è di un altro cliente. | Controlla il codice della tessera. |
| *Il Codice della Zona non è valido o disponibile.* | Archivi: [Agenti](../archivi/agenti.md) | La zona non esiste più. | Sceglila con la lente. |
| *Il codice del Mastro non é valido o disponibile.* | Archivi: [Piano dei conti](../archivi/piano-dei-conti.md) | Il mastro non esiste. | Sceglilo con la lente. |
| *Il codice del Sottoconto non é valido o disponibile.* | Archivi: [Gestione Fornitori](../archivi/fornitori.md) | La contropartita è incompleta o non esiste. | Scegli il sottoconto dall'elenco, o svuota i tre campi. |
| *Il codice del Tipo di Pagamento non è valido o disponibile.* | Archivi: [Gestione Clienti](../archivi/clienti.md) | Il pagamento indicato non esiste più. Messaggi simili riguardano banca, trasportatore, agente, zona e le altre tabelle. | Scegli il codice dall'elenco con la lente. |
| *Il codice del Tipo di Pagamento non è valido o disponibile.* | Archivi: [Gestione Fornitori](../archivi/fornitori.md) | Il pagamento non esiste più. Messaggi simili riguardano banca, trasportatore, zona e le altre tabelle. | Scegli il codice con la lente. |
| *Il codice finale deve essere indicato e non può precedere quello iniziale.* | Inventario: [Stampe Letture e Articoli](../inventario/stampe.md) | Intervallo sbagliato. | Correggilo. |
| *Il codice finale non può essere minore di quello iniziale.* | Archivi: [Stampe clienti](../archivi/stampe-clienti.md), [Stampe fornitori](../archivi/stampe-fornitori.md) | Lo stesso, nell'elenco IVA. | Correggi l'intervallo. |
| *Il codice finale non può essere minore di quello iniziale.* | Contabilità: [Stampe Contabili](../contabilita/stampe-contabili.md) | Elenco IVA con intervallo invertito. | Correggi i codici. |
| *Il codice finale precede quello iniziale.* | Archivi: [Tabella Listini](../archivi/tabella-listini.md) | In stampa i codici sono invertiti o vuoti. | Correggili. |
| *Il codice fiscale (o la partita IVA) non e' valido.* | Vendite: [Vendita al banco](../vendite/vendita-al-banco.md) | Il codice è scritto male. | Correggilo o svuota la casella. |
| *Il Codice Iva non è valido o disponibile.* / *Il codice del Deposito non è valido o disponibile.* | Vendite: [Scheda del documento](../vendite/documento.md) | Codice inesistente nella riga. | Sceglilo con la lente. |
| *Il codice lotteria e' di 8 caratteri alfanumerici.* | Vendite: [Pos TouchScreen](../vendite/pos-touchscreen.md) | Codice incompleto. | Ribattilo. |
| *Il codice &lt;numero&gt; non era più disponibile: i dati sono stati salvati con il codice &lt;numero&gt;.* | Archivi: [Banche](../archivi/banche.md), [Causali Magazzino](../archivi/causali-magazzino.md), [Depositi](../archivi/depositi.md), [Gestione Clienti](../archivi/clienti.md), [Gestione Fornitori](../archivi/fornitori.md), [Pagamenti](../archivi/pagamenti.md) | Mentre compilavi, un altro utente ha usato il codice proposto. | Prendi nota del codice nuovo. |
| *Il codice &lt;numero&gt; non si può usare: per questa ditta i codici vanno da &lt;numero&gt; a &lt;numero&gt;.* | Archivi: [Gestione Clienti](../archivi/clienti.md) | Nella ditta è impostato un intervallo per i codici dei clienti. | Scrivi un codice compreso nell'intervallo, o lascia quello proposto. |
| *Il codice &lt;numero&gt; non si può usare: per questa ditta i codici vanno da &lt;numero&gt; a &lt;numero&gt;.* | Archivi: [Gestione Fornitori](../archivi/fornitori.md) | Nella ditta è impostato un intervallo per i codici dei fornitori. | Scrivi un codice compreso nell'intervallo, o lascia quello proposto. |
| *Il Codice Minsan/AIC deve avere 9 cifre, oppure la lettera E seguita da 8 cifre.* | Archivi: [Scheda dell'articolo](../archivi/articolo-scheda.md) | Il codice del farmaco è scritto male. | Ricopialo dalla confezione. |
| *Il codice non può contenere il carattere &lt;carattere&gt;* | Archivi: [Articoli](../archivi/articoli.md) | Il codice ha uno fra `/ . ? _ % *` o una barra rovesciata. | Togli il carattere. |
| *Il codice non può contenere spazi.* | Archivi: [Articoli](../archivi/articoli.md) | C'è uno spazio nel codice. | Toglilo, o usa il trattino. |
| *Il coefficiente di conversione deve essere maggiore di zero.* | Magazzino: [Movimenti di Magazzino](../magazzino/movimenti.md) | **Coef. Convers.** è zero. | Metti 1 se non c'è conversione. |
| *Il collegamento al server FTP non e' attivo nelle impostazioni della ditta: il file si potra' solo scaricare.* | Ordini: [Ordini clienti](../ordini/ordini-clienti.md) | Manca il server. | Configuralo nella [Ditta](../archivi/ditte.md). |
| *Il collegamento con Flormar-Proserpina non è configurato (manca il server FTP): contattare l'assistenza.* (o *l'utente FTP*, *la password FTP*) | Trasferimenti: [Esportazione Documenti](../trasferimenti/esportazione-documenti.md) | L'esportazione FLORMAR non è stata preparata. | Chiedi all'assistenza. |
| *Il collegamento resta su «Accesso a Meta completato» finché manca l'indirizzo pubblico del servizio: scrivilo qui sotto e premi «Salva indirizzo».* | Utility: [Impostazioni WhatsApp](../utility/whatsapp.md) | Manca l'indirizzo. | Scrivilo e premi **Salva indirizzo**. |
| *Il conducente è obbligatorio* | RENTRI: [Gestione FIR Digitale](../rentri/fir-digitale.md) | Trasporto terrestre senza conducente | Scrivi nome e cognome |
| *Il controllo soglia assumerà il valore 2 - IMPORTO COMPLESSIVO AGGREGAZIONE* | Contabilità: [Gestione Aggregazioni](../contabilita/aggregazioni.md) | Hai scelto di raggruppare tutti i documenti con la soglia annua. | Nessuna azione: il programma ha corretto la scelta. |
| *Il DAS nuovo deve avere un numero o un registro diverso da quello di partenza.* | Moduli di settore: [Documenti Accompagnatori Semplificati](../settori/energy.md) | Numero e registro uguali | Cambiane uno |
| *Il deposito &lt;codice&gt; non ha il codice del sito NSIS.* | Moduli di settore: [Gestione Farmaceutica](../settori/farmaceutica.md) | Riga ferma | Compilalo nel deposito |
| *Il deposito è escluso dall'inventario.* | Magazzino: [Stampe di Magazzino](../magazzino/stampe-magazzino.md) | Il deposito scelto non partecipa al valore di magazzino. | Scegline un altro. |
| *Il documento indicato e' gia' presente in archivio!* | Moduli di settore: [Documenti Accompagnatori Semplificati](../settori/energy.md) | Quel numero è già usato | Scegline un altro |
| *Il documento &lt;numero&gt; risulta annullato e non puo' essere inviato!* | Vendite: [Invio massivo fatture elettroniche](../vendite/invio-massivo-fatture.md) | Fattura annullata. | Toglila dalla selezione. |
| *Il documento N. &lt;numero&gt; e' gia' presente in archivio.* | Vendite: [Ricezione fatture e DDT](../vendite/ricezione-documenti.md) | Già importato, oppure numero già usato. | Viene scartato. Se non è lo stesso documento, controlla la numerazione dell'agente. |
| *Il documento non e' ancora stato stampato: non puo' essere inviato per email.* | Vendite: [Scheda del documento](../vendite/documento.md) | Documento non confermato. | Premi prima **Conferma**. |
| *Il documento non e' ancora stato stampato: non puo' essere inviato per email.* | Ordini: [Richieste d'offerta](../ordini/richieste-offerta.md) | La richiesta è solo salvata. | Stampala, poi inviala. |
| *Il documento non e' ancora stato stampato o contabilizzato: non puo' essere inviato per email.* | Ordini: [Ordini clienti](../ordini/ordini-clienti.md) | L'ordine è solo salvato. | Stampalo, poi invialo. |
| *Il documento non ha scadenze da incassare.* | Scadenze: [Distinte Incasso e Distinte Pagamento](../scadenze/distinte.md) | Incasso richiesto su un documento senza scadenze. | Controlla il documento. |
| *Il documento non è stato salvato: il ricalcolo dei totali non è riuscito. Riprova con Salva.* / *Il documento non è stato salvato: il ricalcolo dei totali non risponde. Riprova con Salva.* | Vendite: [Scheda del documento](../vendite/documento.md) | Hai premuto **Salva** mentre i totali si ricalcolavano, e il ricalcolo si è interrotto o non ha risposto entro 10 secondi. | Premi di nuovo **Salva**: il ricalcolo si ripete da solo. Se il messaggio torna, controlla la connessione. |
| *Il documento richiesto non esiste in archivio.* | Ordini: [Richieste d'offerta](../ordini/richieste-offerta.md) | Numero, anno o registro sbagliati. | Controllali. |
| *Il documento risulta gia' contabilizzato. Vuoi continuare?* | Contabilità: [Fatture Elettroniche Attive](../contabilita/fatture-elettroniche-attive.md), [Fatture Elettroniche Passive](../contabilita/fatture-elettroniche-passive.md) | Possibile doppia registrazione. | Controlla la prima nota prima di confermare. |
| *Il documento è bloccato. Per eseguire la stampa il documento deve essere sbloccato!* | Vendite: [Scheda del documento](../vendite/documento.md) | Il documento è in uso. | Attendi che venga chiuso e riprova. |
| *Il documento è dell'esercizio &lt;anno&gt;: per aprirlo occorre entrare in quell'anno.* | Vendite: [Analisi Commessa](../vendite/analisi-commessa.md) | Il documento è di un altro anno. | Cambia esercizio e riaprilo. |
| *Il file contiene scontrini non fiscali (100\|V\|009) ma non e' impostata la causale di magazzino delle vendite non fiscali nelle impostazioni della ditta.* | Casse e bilance: [Casse](../casse/casse.md) | Manca la causale **Vendite Senza Documenti**. | Impostala nella scheda della ditta, **Parametri Magazzino**. |
| *Il file dei segreti di WhatsApp di questo servizio è di un'altra installazione: questo servizio non elabora i messaggi di WhatsApp. Per sistemare serve l'intervento di R.S.A.* | Utility: [Impostazioni WhatsApp](../utility/whatsapp.md) | Il programma è stato copiato da un altro server. | Chiama l'assistenza. |
| *Il file del documento non e' leggibile: impossibile contabilizzarlo.* | Contabilità: [Fatture Elettroniche Attive](../contabilita/fatture-elettroniche-attive.md), [Fatture Elettroniche Passive](../contabilita/fatture-elettroniche-passive.md) | File danneggiato. | Registra a mano dalla prima nota. |
| *Il file «&lt;nome&gt;» supera i &lt;numero&gt; MB consentiti e non è stato allegato* | Utility: [Chat](../utility/chat.md) | Il file è troppo grande. | Riducilo. Il limite è di 10 MB, se chi gestisce il servizio non l'ha cambiato. |
| *Il file non contiene distinte.* | Scadenze: ["Incassi degli agenti"](../scadenze/incassi-agente.md) | File vuoto o sbagliato. | Scegli il file giusto. |
| *Il file non contiene documenti.* | Vendite: [Ricezione fatture e DDT](../vendite/ricezione-documenti.md) | File vuoto o sbagliato. | Scegli un altro file. |
| *Il file non contiene nessun ordine.* | Ordini: [Ordini clienti](../ordini/ordini-clienti.md) | Il file è sbagliato. | Scegli quello degli ordini. |
| *Il file non ha righe da importare* | Archivi: [Gestione Listini Fornitori](../archivi/listini-fornitori.md) | C'è solo l'intestazione. | Controlla il file. |
| *Il file non rispetta lo schema del Ministero e non è stato scritto:* … | Moduli di settore: [Gestione Farmaceutica](../settori/farmaceutica.md) | Il controllo del formato è fallito | Manda il testo all'assistenza |
| *Il file XML non e' una fattura elettronica.* | Magazzino: [Controllo Merci in Entrata](../magazzino/controllo-merci.md) | File sbagliato. | Scegli il file ricevuto dal Sistema di Interscambio. |
| *Il File XML presenta errori, non è possibile inviarlo in conservazione* | RENTRI: [Conservazione Registro Cronologico](../rentri/conservazione-registro.md) | La validazione ha trovato errori | Correggi i movimenti, elimina il file e rigeneralo |
| *Il filtro seleziona &lt;numero&gt; articoli: l'anteprima ne mostra i primi &lt;numero&gt;. L'applicazione senza conferma manuale li scriverebbe comunque tutti.* | Archivi: [Variazione Listini di Vendita](../archivi/varia-listini.md) | Gli articoli sono più di quelli che l'elenco può mostrare. | Restringi i filtri se vuoi vederli tutti. |
| *Il filtro seleziona più di 2000 articoli: l'anteprima mostra i primi 2000 e si scrivono solo quelli. Restringa il filtro per variare gli altri.* | Archivi: [Variazione Provvigioni](../archivi/varia-provvigioni.md) | Gli articoli sono troppi per una volta. | Lavora per gruppi più piccoli. |
| *Il filtro seleziona più di &lt;numero&gt; articoli: sono stati caricati i primi &lt;numero&gt;, restringa la selezione.* | Archivi: [Analisi Listino da Vendite/Esistenza](../archivi/analisi-listino.md) | Il limite è 500. | Restringi la selezione. |
| *Il filtro seleziona più di &lt;numero&gt; articoli: sono stati caricati i primi &lt;numero&gt;, restringa la selezione.* | Archivi: [Gestione Listini di Vendita](../archivi/listini-vendita.md) | Il limite è 2000. | Restringi il filtro. |
| *Il filtro seleziona più di &lt;numero&gt; articoli: sono stati caricati i primi &lt;numero&gt;, restringa la selezione.* | Archivi: [Modifica Articoli da Griglia](../archivi/articoli-modifica-griglia.md) | Il limite è 2000. | Lavora a gruppi. |
| *Il filtro è cambiato: premi di nuovo «Anteprima».* | Archivi: [Variazione Provvigioni](../archivi/varia-provvigioni.md) | Hai cambiato filtro o listino: l'anteprima si è svuotata. | Premi **Anteprima**. |
| *Il fir per cui è stata richiesta la vidimazione non può essere cancellato.* | RENTRI: [Gestione FIR Emessi](../rentri/fir-emessi.md) | Il numero è già stato chiesto | Usa **ANNULLA** |
| *Il foglio non contiene nessuna riga da importare.* | Magazzino: [Importa Movimenti da Excel](../magazzino/importa-movimenti.md) | Ci sono solo le intestazioni. | Controlla di aver usato il primo foglio. |
| *Il foglio è vuoto.* | Archivi: [Gestione Listini di Vendita](../archivi/listini-vendita.md) | Non hai incollato niente. | Incolla righe e intestazione. |
| *Il formato dell'Albo Gestori Ambientali non è corretto* | Archivi: [Gestione Clienti](../archivi/clienti.md) | Il numero di iscrizione nella linguetta **Rentri** non ha la forma richiesta. | Scrivi due lettere maiuscole, la barra e sei cifre. |
| *Il formato dell'Albo Gestori Ambientali non è corretto* | Archivi: [Le altre linguette del cliente](../archivi/cliente-linguette.md) | Il numero di iscrizione non è scritto come richiesto. | Scrivi due lettere maiuscole, la barra e sei cifre. |
| *Il formulario viene annullato sul portale RENTRI e l'operazione non si può riprendere. Vuoi annullarlo?* | RENTRI: [Gestione FIR Digitale](../rentri/fir-digitale.md) | Conferma di **ANNULLA** nella scheda | **Annulla il FIR** procede, **Indietro** lascia tutto com'è |
| *Il fornitore e' gia' in tutti i gruppi definiti.* | Archivi: [Gestione Fornitori](../archivi/fornitori.md) | Non ci sono altri gruppi da scegliere. | Creane uno in [Sconti e gruppi fornitori](../archivi/sconti-e-gruppi-fornitori.md). |
| *Il fornitore finale non è valido.* | Archivi: [Stampe fornitori](../archivi/stampe-fornitori.md) | Nella scheda fornitori **A Fornitore** è vuoto o viene prima di **Da Fornitore**. | Correggi l'intervallo. |
| *Il fornitore finale precede quello iniziale.* | Archivi: [Stampe fornitori](../archivi/stampe-fornitori.md) | Lo stesso, nei saldi. | Correggi l'intervallo. |
| *Il fornitore &lt;codice&gt; non esiste.* | Moduli di settore: [Gestione Farmaceutica](../settori/farmaceutica.md) | Codice sbagliato | Cercalo con la lente |
| *Il fornitore non coincide per tutti i carichi selezionati.* | Magazzino: [Controllo Merci in Entrata](../magazzino/controllo-merci.md) | Hai mescolato fornitori. | Lascia un solo fornitore. |
| *Il gruppo non esiste più: si rilegge l'elenco.* | Utenti: [Gruppi Utenti](../utenti/gruppi-utenti.md) | Un altro l'ha eliminato nel frattempo. | Controlla l'elenco aggiornato. |
| *Il listino deve essere compreso fra 1 e 3.* | Archivi: [Importazione Listino](../archivi/importazione-listino.md) | Il formato accetta solo i primi tre. | Cambia listino. |
| *Il lotto non è valido o disponibile.* | Magazzino: [Movimenti di Magazzino](../magazzino/movimenti.md) | Il lotto non esiste per l'articolo. | Controlla il lotto. |
| *Il mastro clienti non è impostato nei dati della ditta.* | Contabilità: [Scheda Cliente](../contabilita/scheda-cliente.md) | Manca l'impostazione. | Completa i dati della ditta. |
| *Il mastro fornitori non si puo' usare per queste imputazioni.* | Vendite: [Contabilizza e controllo](../vendite/contabilizza.md) | Conto non ammesso. | Scegline un altro. |
| *Il mastro fornitori non è impostato nei dati della ditta.* | Contabilità: [Scheda Fornitore](../contabilita/scheda-fornitore.md) | Manca l'impostazione. | Completa i dati della ditta. |
| *Il messaggio si può modificare solo entro 15 minuti dall'invio* | Utility: [Chat](../utility/chat.md) | È passato troppo tempo. | Eliminalo e riscrivilo. |
| *Il messaggio supera i 10.000 caratteri: accorcialo o invialo come allegato* | Utility: [Chat](../utility/chat.md) | Il testo è troppo lungo. | Accorcialo o allega un file. |
| *Il messaggio è partito, ma questi numeri non sono validi e sono stati scartati: &lt;numeri&gt;* | Utility: [Email e SMS](../utility/email-e-sms.md) | Alcuni numeri sono sbagliati. | Correggili e rimanda solo a quelli. |
| *Il motivo è obbligatorio* | RENTRI: [Gestione Movimenti](../rentri/registro-movimenti.md) | Manca il motivo dell'annullamento | Scrivilo |
| *Il movimento e' dell'anno &lt;anno&gt;: va tolto dall'esercizio in cui e' stato generato.* | Magazzino: [Avanzamento Produzione](../magazzino/produzione.md) | La riga è di un altro anno. | Cambia anno di lavoro ed eliminala lì. |
| *Il movimento non esiste, non e’ del registro Corrispettivi o non e’ della tua sezione.* | Contabilità: [Dettagli Corrispettivi](../contabilita/dettagli-corrispettivi.md) | Numero errato. | Sceglilo dall'elenco. |
| *Il movimento non e' una fattura emessa, oppure e' una nota di variazione, oppure e' di un'altra sezione.* | Contabilità: [Cointestatari Fatture](../contabilita/cointestatari-fatture.md) | Registrazione non adatta. | Scegli una fattura emessa. |
| *Il movimento non è stato accettato da Rentri!* / *La registrazione non è stata inviata correttamente a Rentri* | RENTRI: [Gestione Movimenti](../rentri/registro-movimenti.md) | Si rettificano e si annullano solo i movimenti accettati | Scarica gli esiti; se è respinto, correggilo |
| *Il movimento non è stato creato: la tua azienda non è il destinatario di questo FIR. Controlla il codice fiscale del destinatario.* | RENTRI: [Gestione FIR Ricevuti](../rentri/fir-ricevuti.md) | **REGISTRO C/S** lavora solo se la tua azienda è il destinatario | Controlla il destinatario del formulario e il suo codice fiscale in [Clienti](../archivi/clienti.md) |
| *Il movimento non è stato creato: la tua azienda non è né il trasportatore né il destinatario di questo FIR. Controlla il codice fiscale dei due soggetti.* | RENTRI: [Gestione FIR Emessi](../rentri/fir-emessi.md) | **REGISTRO C/S** lavora solo se la tua azienda è uno dei due | Controlla i soggetti del formulario e il loro codice fiscale in [Clienti](../archivi/clienti.md) |
| *Il movimento non è stato inviato!* | RENTRI: [Gestione Movimenti](../rentri/registro-movimenti.md) | Hai chiesto la ricevuta di un movimento da inviare | Invialo |
| *Il movimento non è stato inviato!* | RENTRI: [Invio Massivo Rentri](../rentri/invio-massivo.md) | Hai chiesto la ricevuta di un movimento senza esito | Invialo, o leggi prima l'esito in [Gestione Movimenti](../rentri/registro-movimenti.md) |
| *Il movimento risulta esportato al consulente. Prendere nota delle modifiche apportate e segnalarle.* | Contabilità: [Gestione Prima Nota](../contabilita/prima-nota.md) | La registrazione era già stata passata al consulente. | Comunicagli la modifica. |
| *Il movimento risulta squadrato. Vuoi salvarlo comunque?* | Contabilità: [Gestione Prima Nota](../contabilita/prima-nota.md) | Dare e avere diversi. | **Annulla** e correggi, di norma. |
| *Il movimento è già stato annullato!* / *Non è possibile annullare una registrazione di annullamento!* | RENTRI: [Gestione Movimenti](../rentri/registro-movimenti.md) | L'annullamento non si ripete e non si annulla | Registra un movimento nuovo |
| *Il movimento è già stato inviato!* | RENTRI: [Gestione Movimenti](../rentri/registro-movimenti.md) | È in attesa di esito o già accettato | Leggi l'esito con **Scarica Esiti**; se è accettato e va corretto, usa **Rettifica** |
| *Il movimento è già stato inviato!* | RENTRI: [Invio Massivo Rentri](../rentri/invio-massivo.md) | Fra gli spuntati ce n'è uno in attesa di esito o già accettato | Togli la spunta. Un movimento respinto invece si può inviare di nuovo |
| *Il movimento è già stato trasmesso a Rentri: non si può eliminare, va annullato.* | RENTRI: [Gestione Movimenti](../rentri/registro-movimenti.md) | Un movimento trasmesso non si cancella | Usa **Annulla** |
| *Il nome utente "&lt;nome&gt;" e' gia' usato dall'utente &lt;altro utente&gt;: scegline un altro.* | Utenti: [Gestione Utenti](../utenti/utenti.md) | Nome doppio. | Cambialo. |
| *Il numero della fattura non coincide per tutti i carichi selezionati.* | Magazzino: [Controllo Merci in Entrata](../magazzino/controllo-merci.md) | Hai mescolato fatture diverse. | Lascia i carichi di una sola fattura. |
| *Il numero della rata supera il totale delle rate.* | Scadenze: [Scheda della scadenza](../scadenze/scadenza.md) | Rate incoerenti. | Correggi **Rata**. |
| *Il numero deve avere da 8 a 15 cifre, senza lettere.* | Utility: [Impostazioni WhatsApp](../utility/whatsapp.md) | Il numero di prova non è valido. | Correggilo. |
| *Il numero di registrazione finale non è valido.* | Contabilità: [Squadrature Movimenti](../contabilita/squadrature-movimenti.md) | Intervallo di numeri rovesciato. | Correggi **Al Numero**. |
| *Il numero di scadenza finale non può precedere quello iniziale.* | Scadenze: [Stampe dello scadenziario](../scadenze/stampe-scadenziario.md) | Numeri errati. | Correggili. |
| *Il numero di serie &lt;numero&gt; e' gia' stato indicato.* | Vendite: [Vendita al banco](../vendite/vendita-al-banco.md) | Il seriale è doppio: ne serve uno per pezzo. | Indica l'altro seriale. |
| *Il numero di serie va da 1 a 9999999.* | Utility: [Stampa Etichette](../utility/stampa-etichette.md) | **N. Serie** fuori dai limiti. | Correggi il numero. |
| *Il numero documento e' obbligatorio per i titolari di Partita IVA !* / *Il numero documento e' obbligatorio in presenza di fattura !* | Contabilità: [Operazioni Speciali](../contabilita/operazioni-speciali.md) | Manca il numero: serve sempre, salvo i privati italiani, i fornitori italiani e le note di variazione. | Scrivilo. |
| *Il numero finale deve essere maggiore o uguale a quello iniziale.* | Vendite: [Contabilizza e controllo](../vendite/contabilizza.md) | Intervallo errato. | Correggi i numeri. |
| *Il numero finale e' minore di quello iniziale.* / *Indicare un periodo valido.* | Scadenze: [Distinte Incasso e Distinte Pagamento](../scadenze/distinte.md) | Selezione errata in stampa. | Correggila. |
| *Il numero finale non può essere minore di quello iniziale.* | Contabilità: [Stampe Contabili](../contabilita/stampe-contabili.md) | Numeri invertiti. | Correggili. |
| *Il numero finale non può precedere quello iniziale.* | Utility: [Rinumerazione Scontrini](../utility/rinumerazione-scontrini.md) | L'intervallo è invertito. | Correggi i due numeri. |
| *Il nuovo codice è uguale a quello di partenza.* | Archivi: [Articoli](../archivi/articoli.md) | Non hai cambiato il codice. | Scrivine un altro. |
| *Il nuovo numero non può cadere dentro l'intervallo da rinumerare.* | Utility: [Rinumerazione Scontrini](../utility/rinumerazione-scontrini.md) | Il numero nuovo è fra quelli da cambiare. | Scegli un numero fuori dall'intervallo. |
| *Il paniere è usato da &lt;numero&gt; righe di promozione: va tolto da lì prima di poterlo eliminare.* | Archivi: [Gestione Panieri](../archivi/panieri.md) | Una promozione usa il paniere. | Toglilo dalla [promozione](../vendite/promozioni-sellout.md). |
| *Il periodo non è valido.* | Analisi dati: [Analisi Vendite](../analisi-dati/analisi-vendite.md) | In **Analisi Scontrini** le date mancano o sono invertite. | Correggile. |
| *Il prefisso della nazione deve essere inferiore a 1000!* | Archivi: [Magazzino, documenti e contenuti dell'articolo](../archivi/articolo-linguette.md) | Il prefisso nelle impostazioni della ditta non è valido. | Correggilo in [Ditte](../archivi/ditte.md). |
| *Il processo di firma è fallito.* | RENTRI: [Gestione FIR Digitale](../rentri/fir-digitale.md) | Il dispositivo o il portale non hanno risposto | Ricontrolla il dispositivo e riprova |
| *Il Provider SMS non è impostato: sceglilo nella scheda della ditta, linguetta Comunicazioni, riquadro SMS.* | Utility: [Email e SMS](../utility/email-e-sms.md) | Nella ditta non è scelto il fornitore degli SMS. | Sceglilo nella scheda della [ditta](../archivi/ditte.md). |
| *Il punto vendita da riassortire è il deposito centrale: scegliere un altro deposito.* | Ordini: [Generazione ordini](../ordini/generazione-ordini.md) | Hai scelto il deposito da cui parte la merce. | Scegli il deposito del negozio. |
| *Il record è stato eliminato da un altro nodo della rete.* | Archivi: [Scheda dell'articolo](../archivi/articolo-scheda.md) | Un collega ha cancellato l'articolo. | Torna all'elenco. |
| *Il record è stato modificato da un altro nodo della rete.* | Archivi: [Gestione Clienti](../archivi/clienti.md) | Un altro utente ha salvato lo stesso cliente mentre lo modificavi. | Torna all'elenco, riapri il cliente e ripeti la modifica. |
| *Il record è stato modificato da un altro nodo della rete.* | Archivi: [Gestione Fornitori](../archivi/fornitori.md) | Un altro utente ha salvato lo stesso fornitore. | Riaprilo dall'elenco e ripeti la modifica. |
| *Il record è stato modificato da un altro nodo della rete.* | Archivi: [Scheda dell'articolo](../archivi/articolo-scheda.md) | Un collega ha salvato lo stesso articolo mentre lo modificavi. | Riapri la scheda e ripeti la modifica. |
| *Il record è stato modificato da un altro nodo della rete.* | Vendite: [Scheda del documento](../vendite/documento.md) | Un collega lo ha salvato mentre lo avevi aperto. | Riaprilo e ripeti la modifica. |
| *Il record è stato modificato da un altro nodo della rete.* | Magazzino: [Carico Merci](../magazzino/carico-merci.md) | Un collega ha cambiato lo stesso carico. | Riapri il carico e ripeti la modifica. |
| *Il record è stato modificato da un altro nodo della rete.* | Scadenze: ["Scadenziario Clienti e Fornitori"](../scadenze/scadenziario.md) | Un collega ha appena incassato, riaperto o cambiato la stessa scadenza. | Aggiorna l'elenco e controlla la scadenza prima di riprovare. |
| *Il record è stato modificato da un altro nodo della rete.* | Scadenze: [Scheda della scadenza](../scadenze/scadenza.md) | Un altro utente l'ha cambiata. | Premi **Ricarica** e ripeti. |
| *Il registratore non emette vendite con righe in negativo: per un reso usare Scarica.* | Vendite: [Vendita al banco](../vendite/vendita-al-banco.md) | Hai chiesto lo scontrino di un reso. | Premi **Scarica**. |
| *Il registratore non ha eseguito il comando. Registrare comunque il movimento di cassa?* | Vendite: [Pos TouchScreen](../vendite/pos-touchscreen.md) | Il registratore non ha risposto. | Conferma solo se il denaro è stato davvero spostato. |
| *Il Registro Carico/scarico risulta chiuso.* | RENTRI: [Gestione Movimenti](../rentri/registro-movimenti.md) | Il registro è stato chiuso sul portale | Usa un registro aperto |
| *Il Registro Carico/scarico risulta locale e non può accettare dati tramite interoperabilità.* | RENTRI: [Gestione Movimenti](../rentri/registro-movimenti.md) | È un registro a uso locale | Usa un altro registro |
| *Il registro della causale contabile non e' valido: serve una causale del registro acquisti.* | Contabilità: [Fatture Elettroniche Passive](../contabilita/fatture-elettroniche-passive.md) | Causale di un altro registro. | Scegline una d'acquisto. |
| *Il registro della causale contabile non e' valido: serve una causale del registro fatture emesse.* | Contabilità: [Fatture Elettroniche Attive](../contabilita/fatture-elettroniche-attive.md) | Causale di un altro registro. | Scegline una di vendita. |
| *Il registro della Causale Contabile non è Valido* | Vendite: [Scheda del documento](../vendite/documento.md) | Causale contabile non adatta. | Scegli una causale delle vendite. |
| *Il registro delle trasmissioni non è stato aggiornato: il file è stato cancellato.* | Moduli di settore: [Gestione Farmaceutica](../settori/farmaceutica.md) | La registrazione non è riuscita | Genera di nuovo il file |
| *Il registro di partenza è diverso dal registro di arrivo. Vuoi continuare?* | Utility: [Rinumerazione Scontrini](../utility/rinumerazione-scontrini.md) | Stai spostando gli scontrini su un altro registro. | **Continua** se è quello che vuoi. |
| *Il report non ha prodotto alcun risultato.* | Archivi: [Giri agenti](../archivi/giri-agenti.md) | Nel giro non ci sono clienti di quell'agente. | Controlla **Agente** e **Giro**. |
| *Il report non ha prodotto alcun risultato.* | Archivi: [Stampe clienti](../archivi/stampe-clienti.md) | Nessun cliente risponde ai filtri. | Allarga i filtri; in quelli di testo controlla l'asterisco. |
| *Il report non ha prodotto alcun risultato.* | Archivi: [Stampe fornitori](../archivi/stampe-fornitori.md) | Nessun fornitore risponde ai filtri. | Allarga i filtri; in quelli di testo controlla l'asterisco. |
| *Il report non ha prodotto alcun risultato.* | Contabilità: [Scheda Cliente](../contabilita/scheda-cliente.md), [Scheda Conto](../contabilita/scheda-conto.md), [Scheda Fornitore](../contabilita/scheda-fornitore.md) | La stampa è vuota. | Controlla i filtri. |
| *Il ricalcolo riscrive scorta minima e massima degli articoli di questa regola. Procedere?* | Archivi: [Calcolo Scorta Ottimale](../archivi/articoli-scorta-ottimale.md) | Stai per applicare la regola. | Conferma se la simulazione ti convince. |
| *Il ricalcolo riscrive scorta minima e massima di tutti gli articoli delle regole attive. Procedere?* | Archivi: [Calcolo Scorta Ottimale](../archivi/articoli-scorta-ottimale.md) | Stai per applicare tutte le regole. | Conferma. |
| *Il riepilogo si stampa per un agente solo: indicare l'agente.* | Vendite: [Provvigioni](../vendite/provvigioni.md) | I totali vogliono un codice. | Indica l'agente. |
| *Il riepilogo si stampa per un capo area solo: indicare il capo area.* | Vendite: [Provvigioni](../vendite/provvigioni.md) | Come sopra, per il capo area. | Indica il capo area. |
| *Il riporto delle esistenze si fa sull'ultimo esercizio (&lt;anno&gt;).* | Utility: [Ricalcolo](../utility/ricalcolo.md) | Sei in un anno precedente. | Entra nell'ultimo esercizio. |
| *Il risultato non è più disponibile: rilancia l'elaborazione* | Utility: [Elaborazioni e avvisi](../utility/elaborazioni-e-avvisi.md) | Il risultato è scaduto. | Rilancia il lavoro. |
| *Il server non ha restituito la stampa.* | Casse e bilance: [Stampe Bilance](../casse/stampe-bilance.md) | La stampa non è stata prodotta. | Riprova; se si ripete avvisa l'assistenza. |
| *Il server non ha restituito la stampa.* | Utility: [Stampa Etichette](../utility/stampa-etichette.md) | La stampa non è stata prodotta. | Riprova; se si ripete, chiama l'assistenza. |
| *Il sottoconto degli abbuoni non e' impostato o non esiste nei Parametri Contabili della ditta.* | Scadenze: [Distinte Incasso e Distinte Pagamento](../scadenze/distinte.md) | Hai indicato abbuoni senza conto. | Impostalo nella ditta. |
| *Il suo profilo non ha il permesso di cancellare i listini.* | Archivi: [Gestione Listini Fornitori](../archivi/listini-fornitori.md) | Ti manca il permesso. | Chiedi all'amministratore. |
| *Il suo profilo non ha il permesso di cancellare le variazioni di listino.* | Archivi: [Cancellazione Variazioni Listini](../archivi/cancella-variazioni.md) | Ti manca il permesso. | Chiedi all'amministratore. |
| *Il suo profilo non ha il permesso di modificare gli articoli: la griglia è in sola lettura.* | Archivi: [Modifica Articoli da Griglia](../archivi/articoli-modifica-griglia.md) | Ti manca il permesso. | Chiedi all'amministratore. |
| *Il suo profilo non ha il permesso di modificare i listini.* | Archivi: [Copia Listini](../archivi/copia-listini.md), [Gestione Listini di Vendita](../archivi/listini-vendita.md), [Variazione Listini di Vendita](../archivi/varia-listini.md) | Ti manca il permesso. | Chiedi all'amministratore. |
| *Il suo profilo non ha il permesso di modificare i listini: la griglia è in sola lettura.* | Archivi: [Variazioni Listini](../archivi/variazioni-listini.md) | Ti manca il permesso. | Chiedi all'amministratore. |
| *Il Terminal Id è di 8 cifre.* | Utility: [Impostazioni](../utility/impostazioni.md) | Il codice è troppo corto o lungo. | Copialo dal terminale. |
| *Il tipo accettazione è obbligatorio* / *La data e ora di arrivo sono obbligatori* | RENTRI: [Gestione FIR Digitale](../rentri/fir-digitale.md) | **Accettazione** incompleta | Completa i campi |
| *Il tipo di pagamento non e' stato impostato: sara' richiesto al momento della fatturazione.* | Vendite: [Scheda del documento](../vendite/documento.md) | Ordine senza pagamento. | Puoi proseguire; indicalo prima di fatturare. |
| *Il totale d'anno non coincide con la somma dei mesi* | Archivi: [Aliquote Iva](../archivi/aliquote-iva.md) | I totali memorizzati non quadrano fra loro. | Esegui il [ricalcolo](../utility/ricalcolo.md). |
| *Il totale del documento non puo' essere zero.* | Contabilità: [Operazioni Speciali](../contabilita/operazioni-speciali.md) | Importi vuoti. | Compilali. |
| *Il totale delle integrazioni supera il totale dei corrispettivi ! Vuoi Continuare ?* | Contabilità: [Dettagli Corrispettivi](../contabilita/dettagli-corrispettivi.md) | Le integrazioni superano l'incasso. | Controlla gli importi. |
| *Il Totale delle scadenze non corrisponde al Totale previsto.* | Contabilità: [Gestione Prima Nota](../contabilita/prima-nota.md) | In **Dettaglio Scadenze** la somma degli importi non è il totale da pagare. | Correggi gli importi delle rate. |
| *Il tuo profilo non può inserire articoli.* | Archivi: [Articoli](../archivi/articoli.md) | Ti manca il permesso. | Chiedi all'amministratore: vedi [Permessi](../utenti/permessi.md). |
| *I movimenti vanno inviati a Rentri in ordine di progressivo: prima va inviato il progressivo …* | RENTRI: [Gestione Movimenti](../rentri/registro-movimenti.md) | C'è un movimento precedente da inviare | Invia prima quello indicato |
| *Impegno presentazione obbligatorio in presenza del Codice Fiscale Intermediario!* / *Codice Fiscale Intermediario obbligatorio in presenza di impegno presentazione!* / *Data Impegno presentazione obbligatorio in presenza del Codice Fiscale Intermediario!* | Contabilità: [Comunicazione Trimestrale Operaz. IVA](../contabilita/comunicazione-trimestrale-iva.md) | Dati dell'intermediario incompleti. | Compila tutti e tre i campi, o nessuno. |
| *Importazione conclusa con errori: vedere il dettaglio dei file.* | Trasferimenti: [Ricezione Dati](../trasferimenti/ricezione-dati.md) | Alcuni file non sono entrati. | Leggi il dettaglio, correggi e ripeti. |
| *Importo Totale Selezionato Inferiore a Zero!* | Scadenze: [Distinte Incasso e Distinte Pagamento](../scadenze/distinte.md) | Le detrazioni superano gli importi. | Controlla le righe. |
| *Impossibile acquisire i dati!* | Archivi: [Gestione Clienti](../archivi/clienti.md) | Il testo letto non è un codice QR dell'Agenzia delle Entrate. | Ripeti la lettura, o compila a mano. |
| *Impossibile acquisire i dati!* | Archivi: [Gestione Fornitori](../archivi/fornitori.md) | Il codice letto non è un QR dell'Agenzia delle Entrate. | Ripeti la lettura. |
| *Impossibile aprire il file excel!* | Magazzino: [Importa Movimenti da Excel](../magazzino/importa-movimenti.md) | Il file è rovinato o non è un foglio Excel. | Salvalo di nuovo da Excel. |
| *Impossibile aprire il file excel!* | Inventario: [Acquisizione ed Esportazione](../inventario/acquisizione.md) | Il file è rovinato o di altro tipo. | Salvalo di nuovo da Excel. |
| *Impossibile connettersi al server di conservazione* | RENTRI: [Conservazione Registro Cronologico](../rentri/conservazione-registro.md) | Il servizio non risponde | Riprova; se continua, chiama l'assistenza |
| *Impossibile contattare l'Authorization Server. Attendere qualche minuto e riprovare.* | Vendite: [Cruscotto fatture elettroniche](../vendite/cruscotto-fatture.md) | Servizio non raggiungibile. | Riprova più tardi. |
| *Impossibile continuare.* dopo l'avviso sul fido | Vendite: [Vendita al banco](../vendite/vendita-al-banco.md) | Il cliente ha superato il fido, cioè il credito massimo che gli concedi. | Fai incassare o chiedi a un amministratore, che può proseguire. |
| *Impossibile generare l'Excel dei movimenti.* | Contabilità: [Esportazione Movimenti](../contabilita/esportazione-movimenti.md) | Esportazione non riuscita. | Riprova. |
| *Impossibile generare l'Excel dei rapporti.* | Contabilità: [Stampa Rapporti](../contabilita/rapporti-contabili.md) | Esportazione non riuscita. | Riprova. |
| *Impossibile generare l'Excel della statistica.* | Contabilità: [Statistiche Vendite e Acquisti](../contabilita/statistiche-contabili.md) | Esportazione non riuscita. | Riprova. |
| *Impossibile generare l'Excel delle schede.* | Contabilità: [Stampa Scheda Clienti, Fornitori e Conti](../contabilita/stampa-schede.md) | L'esportazione non è riuscita. | Riprova con un intervallo più piccolo. |
| *Impossibile generare l'Excel delle squadrature.* | Contabilità: [Squadrature Movimenti](../contabilita/squadrature-movimenti.md) | L'esportazione non è riuscita. | Riprova. |
| *Impossibile leggere il file.* | Archivi: [Importazione Listino](../archivi/importazione-listino.md) | Il file è rovinato o aperto altrove. | Chiudilo e riprova. |
| *Impossibile selezionare Clienti o Fornitori.* | Contabilità: [Statistiche Vendite e Acquisti](../contabilita/statistiche-contabili.md) | Scelto il mastro clienti o fornitori. | Scegli un altro mastro. |
| *Impossibile trovare il cliente in archivio!* | Vendite: [Liste di prelievo](../vendite/liste-di-prelievo.md) | Il cliente del documento non esiste più. | Controlla i [Clienti](../archivi/clienti.md). |
| *Impostare la gestione delle matricole a OPZIONALE sulla Causale &lt;codice&gt;.* | Inventario: [Chiusura Inventario](../inventario/chiusura.md) | La ditta gestisce le matricole ma la causale no. | Correggi la causale. |
| *Impostare la partita iva sulla ditta!* / *Impostare codice nazione sulla ditta (IT - Italia)!* / *Codice Fiscale ditta non impostato o non valido!* | Contabilità: [Comunicazione Trimestrale Operaz. IVA](../contabilita/comunicazione-trimestrale-iva.md) | Dati della ditta incompleti. | Completali nella [ditta](../archivi/ditte.md). |
| *Impostare Listino a 1 per eseguire la stampa.* | Archivi: [Stampe Articoli](../archivi/articoli-stampe.md) | Il formato funziona solo con il listino 1. | Metti 1 o cambia formato. |
| *Impostare tipo documento sulla causale contabile* / *Tipo documento non ammissibile* | Contabilità: [Spesometro](../contabilita/spesometro.md) | La causale non dice che tipo di documento è. | Correggi la [causale contabile](../archivi/causali-contabili.md). |
| *In archivio esiste già un record con lo stesso codice.* | Archivi: [Agenti](../archivi/agenti.md) | Il codice è di un altro agente. | Scrivine un altro. |
| *In archivio esiste già un record con lo stesso codice.* | Archivi: [Altre tabelle](../archivi/altre-tabelle.md), [Tabelle di magazzino](../archivi/tabelle-magazzino.md), [Tabelle generali](../archivi/tabelle-generali.md) | Il codice è già usato. | Scegline un altro. |
| *In archivio esiste già un record con lo stesso codice.* | Archivi: [Banche](../archivi/banche.md), [Causali Magazzino](../archivi/causali-magazzino.md), [Depositi](../archivi/depositi.md), [Gestione Clienti](../archivi/clienti.md), [Gestione Fornitori](../archivi/fornitori.md), [Pagamenti](../archivi/pagamenti.md) | Hai scritto un codice già usato. | Scegline un altro. |
| *In archivio esiste già un record con lo stesso codice.* | Archivi: [Buoni Pasto / Celiachia](../archivi/buoni-pasto.md), [Capi Area](../archivi/capi-area.md), [Rubrica](../archivi/rubrica.md), [Sconti e gruppi fornitori](../archivi/sconti-e-gruppi-fornitori.md) | Il codice è già usato. | Scrivine un altro. |
| *In archivio esiste già un record con lo stesso codice.* | Archivi: [Scheda dell'articolo](../archivi/articolo-scheda.md) | Il codice è già di un altro articolo, o è un suo codice a barre. | Usane un altro. |
| *In archivio esiste già un record con lo stesso codice.* | Vendite: [Gestione dei documenti](../vendite/gestione-documenti.md) | Il numero scelto è già usato. | Metti **Numero** a zero. |
| *In attesa di firma* | RENTRI: [Gestione FIR Digitale](../rentri/fir-digitale.md) | Il programma aspetta il dispositivo | Conferma sul dispositivo |
| *Indica le date: «Al» non può precedere «Dal».* / *Indica le date: «Al» non può precedere «Generati Dal».* | Moduli di settore: [Gestione Farmaceutica](../settori/farmaceutica.md) | Date mancanti o invertite | Correggile |
| *Indicare almeno una riga IVA.* | Contabilità: [Gestione Prima Nota](../contabilita/prima-nota.md) | Causale IVA senza righe IVA. | Compila la griglia **IVA**. |
| *Indicare almeno un tipo di documento da contare.* | Vendite: [Riepiloghi e statistiche](../vendite/riepiloghi-documenti.md) | Nessun documento spuntato. | Spunta almeno **Fatture**. |
| *Indicare anche la data finale del documento.* | Magazzino: [Stampa Riepilogo Carichi](../magazzino/riepilogo-carichi.md) | Hai scritto solo la data iniziale. Lo stesso vale per la fattura. | Completa la coppia o svuotala. |
| *Indicare il bancone (da 1 a 99).* | Casse e bilance: [Bilance](../casse/bilance.md) | Manca il bancone ELGA. | Indicalo. |
| *Indicare il cliente.* | Archivi: [Agganci Trasf. Documenti](../archivi/agganci-documenti.md), [Associazione Gruppi](../archivi/associazione-gruppi.md), [Giri agenti](../archivi/giri-agenti.md) | Manca il cliente. | Sceglilo con la lente. |
| *Indicare il cliente.* | Magazzino: [Banchi Conservatori](../magazzino/banchi-conservatori.md) | Manca il cliente: serve per ogni operazione, anche per la rottamazione. | Sceglilo. |
| *Indicare il cliente a cui è intestata l'aggregazione.* / *Indicare il fornitore a cui è intestata l'aggregazione.* | Contabilità: [Gestione Aggregazioni](../contabilita/aggregazioni.md) | Manca l'intestatario. | Sceglilo. |
| *Indicare il cliente concessionario.* | Vendite: [Emissione fatture](../vendite/emissione-fatture.md) | Nota di credito senza concessionario. | Indicalo in **Cliente**. |
| *Indicare il cliente concessionario.* | Trasferimenti: [Ricezione Dati](../trasferimenti/ricezione-dati.md) | Manca il concessionario. | Indicalo. |
| *Indicare il cliente.* / *Indicare il conto.* | Contabilità: [Scheda Cliente](../contabilita/scheda-cliente.md) | Filtro incompleto. | Sceglilo. |
| *Indicare il cliente.* / *Indicare il fornitore.* | Contabilità: [Gestione Prima Nota](../contabilita/prima-nota.md) · Scadenze: [Scheda della scadenza](../scadenze/scadenza.md) | Manca l'intestatario. | Sceglilo. |
| *Indicare il cliente.* / *Indicare il fornitore.* | Contabilità: [Operazioni Speciali](../contabilita/operazioni-speciali.md) · Scadenze: [Distinte Incasso e Distinte Pagamento](../scadenze/distinte.md) | Intestatario mancante. | Sceglilo. |
| *Indicare il cliente, oppure marcare il gestore come Buoni Celiachia.* | Archivi: [Buoni Pasto / Celiachia](../archivi/buoni-pasto.md) | Manca il cliente. | Sceglilo, o metti la spunta se sono buoni celiachia. |
| *Indicare il codice articolo.* | Archivi: [Caricamento Prezzi](../archivi/articoli-caricamento-prezzi.md) | Manca il codice. | Scrivilo. |
| *Indicare il Codice Cerved.* | Trasferimenti: [Esportazione Documenti](../trasferimenti/esportazione-documenti.md) | Il codice non è né configurato né scritto nel campo. | Compila **Codice Cerved**. |
| *Indicare il codice cliente oppure il codice fornitore.* | Archivi: [Agganci Trasf. Documenti](../archivi/agganci-documenti.md) | L'aggancio non ha nessun codice. | Scrivine almeno uno. |
| *Indicare il codice con cui il fornitore identifica l'articolo.* | Archivi: [Prezzi e fornitori dell'articolo](../archivi/articolo-prezzi.md) | Manca il **Codice Fornitore**. | Scrivilo. |
| *Indicare il codice dell'aggregazione.* | Contabilità: [Gestione Aggregazioni](../contabilita/aggregazioni.md) | **Codice** è vuoto. | Compilalo. |
| *Indicare il codice della registrazione.* | Contabilità: [Operazioni Speciali](../contabilita/operazioni-speciali.md) | Codice mancante. | Scrivilo. |
| *Indicare il Codice Destinatario o la PEC.* | Vendite: [Scheda del documento](../vendite/documento.md) | Manca il recapito elettronico. | Compila uno dei due. |
| *Indicare il Conto Bilancio di Apertura.* | Utility: [Chiusura Esercizio](../utility/chiusura-esercizio.md) | Manca il conto. | Indicalo. |
| *Indicare il Conto Rimanenze Finali completo, o lasciare vuoti tutti e due i conti delle rimanenze.* | Utility: [Chiusura Esercizio](../utility/chiusura-esercizio.md) | Come sopra. | Come sopra. |
| *Indicare il Conto Rimanenze Iniziali completo, o lasciare vuoti tutti e due i conti delle rimanenze.* | Utility: [Chiusura Esercizio](../utility/chiusura-esercizio.md) | Hai compilato solo uno dei due conti. | Completa l'altro o svuotali tutti e due. |
| *Indicare il conto su cui fare la statistica.* | Contabilità: [Statistiche Vendite e Acquisti](../contabilita/statistiche-contabili.md) | Nessun conto. | Scegli almeno il mastro. |
| *Indicare il deposito.* | Archivi: [Stampe Articoli](../archivi/articoli-stampe.md) | La stampa lo richiede. | Sceglilo. |
| *Indicare il deposito.* | Ordini: [Generazione ordini](../ordini/generazione-ordini.md) | Manca il deposito nella stampa. | Sceglilo. |
| *Indicare il deposito.* | Magazzino: [Fabbisogno di Produzione](../magazzino/fabbisogno-produzione.md) · Utility: [Stampa Etichette](../utility/stampa-etichette.md) | Manca il deposito. | Sceglilo. |
| *Indicare il deposito.* | Inventario: [Stampe Letture e Articoli](../inventario/stampe.md) | Manca negli articoli non inventariati. | Sceglilo. |
| *Indicare il deposito in cui registrare le letture.* | Inventario: [Acquisizione ed Esportazione](../inventario/acquisizione.md) | Manca il deposito. | Sceglilo. |
| *Indicare il deposito in cui scaricare le vendite.* | Casse e bilance: [Casse](../casse/casse.md) | **Deposito** è vuoto. | Scegli il deposito. |
| *Indicare il File ID da annullare!* | Contabilità: [Spesometro](../contabilita/spesometro.md) | Annullamento senza identificativo. | Scrivi quello ricevuto alla trasmissione. |
| *Indicare il fornitore.* | Archivi: [Prezzi e fornitori dell'articolo](../archivi/articolo-prezzi.md) · Magazzino: [Promozioni Sellin](../magazzino/promozioni-sellin.md) | Manca il fornitore. | Sceglilo. |
| *Indicare il fornitore.* / *Indicare il conto.* | Contabilità: [Scheda Fornitore](../contabilita/scheda-fornitore.md) | Filtro incompleto. | Sceglilo. |
| *Indicare il giro.* | Archivi: [Giri agenti](../archivi/giri-agenti.md) | Manca il giro. | Sceglilo con la lente. |
| *Indicare il giro agente.* | Ordini: [Ordini ricorrenti](../ordini/ordini-ricorrenti.md) | Manca il giro. | Sceglilo. |
| *Indicare il gruppo.* | Archivi: [Associazione Gruppi](../archivi/associazione-gruppi.md) | Manca il gruppo. | Sceglilo con la lente. |
| *Indicare il listino.* | Archivi: [Stampe Articoli](../archivi/articoli-stampe.md) | Manca il listino. | Sceglilo. |
| *Indicare il listino da confrontare.* | Magazzino: [Stampa Magazzino Cliente](../magazzino/stampe-magazzino-clienti.md) | Manca **Listino** nel raffronto con i prezzi. | Sceglilo. |
| *Indicare il lotto.* | Utility: [Stampa Etichette](../utility/stampa-etichette.md) | Manca il lotto. | Scrivilo o clicca un lotto aperto. |
| *Indicare il &lt;conto&gt;.* | Utility: [Chiusura Esercizio](../utility/chiusura-esercizio.md) | Manca uno dei conti. | Compilalo per intero. |
| *Indicare il mastro.* / *Indicare il conto.* / *Indicare il sottoconto.* | Contabilità: [Scheda Conto](../contabilita/scheda-conto.md) | Conto incompleto. | Completa i tre codici. |
| *Indicare il mese.* | Vendite: [Riepiloghi e statistiche](../vendite/riepiloghi-documenti.md) | Manca il mese del fatturato mensile. | Sceglilo. |
| *Indicare il numero del DAS nuovo.* | Moduli di settore: [Documenti Accompagnatori Semplificati](../settori/energy.md) | Manca il numero | Scrivilo |
| *Indicare il numero della richiesta offerta da trasformare.* | Ordini: [Richieste d'offerta](../ordini/richieste-offerta.md) | Manca il numero. | Scrivilo o cercalo con la lente. |
| *Indicare il numero di etichette.* | Utility: [Stampa Etichette](../utility/stampa-etichette.md) | Il numero di copie è zero. | Scrivi almeno 1. |
| *Indicare il Pairing Code che compare sul lettore.* | Utility: [Impostazioni](../utility/impostazioni.md) | Manca il codice. | Leggilo sul lettore. |
| *Indicare il periodo.* | Casse e bilance: [Gestione e Stampa Frontalini](../casse/frontalini.md) | Mancano le date dei filtri. | Compila **Data Iniziale** e **Data Finale**. |
| *Indicare il periodo da stampare.* | Archivi: [Stampe Articoli](../archivi/articoli-stampe.md) | Mancano le date. | Compilale. |
| *Indicare il periodo dei documenti da trasmettere!* / *Indicare il tipo di documenti da trasmettere!* | Contabilità: [Spesometro](../contabilita/spesometro.md) | Scelta mancante. | Completala. |
| *Indicare il periodo delle variazioni in Data Iniziale e Data Finale.* | Casse e bilance: [Gestione e Stampa Frontalini](../casse/frontalini.md) | Hai scelto **Data Variazione Listino** senza date. | Compila le due date nei filtri. |
| *Indicare il punto vendita da riassortire.* | Ordini: [Generazione ordini](../ordini/generazione-ordini.md) | Manca il negozio. | Sceglilo. |
| *Indicare il Terminal Id, o sceglierlo con Cerca.* | Utility: [Impostazioni](../utility/impostazioni.md) | Manca il terminale DOJO. | Premi **Cerca**. |
| *Indicare il tipo di pagamento !* | Vendite: [Scheda del documento](../vendite/documento.md) | Manca il pagamento. | Compila **Pagamento**. |
| *Indicare il token.* | Utility: [Impostazioni](../utility/impostazioni.md) | Manca il token dei messaggi. | Scrivilo. |
| *Indicare la categoria.* | Archivi: [Rubrica](../archivi/rubrica.md) | Manca la categoria. | Sceglila con la lente. |
| *Indicare la causale di apertura.* | Utility: [Chiusura Esercizio](../utility/chiusura-esercizio.md) | Manca la causale. | Sceglila. |
| *Indicare la causale di chiusura.* | Utility: [Chiusura Esercizio](../utility/chiusura-esercizio.md) | Manca la causale. | Sceglila. |
| *Indicare la causale di magazzino.* | Magazzino: [Movimenti di Magazzino](../magazzino/movimenti.md) | Manca la causale. Messaggi simili chiedono data, deposito e articolo. | Compila il campo. |
| *Indicare la data.* | Contabilità: [Stampa Rapporti](../contabilita/rapporti-contabili.md) | Data vuota. | Scegli la data. |
| *Indicare la data.* | Inventario: [Azzeramenti](../inventario/azzeramenti.md) | Manca la data. | Compilala. |
| *Indicare la data.* | Casse e bilance: [Gestione e Stampa Frontalini](../casse/frontalini.md) | Manca la data di fine promozione. | Indicala. |
| *Indicare la data dei documenti da emettere.* | Vendite: [Emissione fatture](../vendite/emissione-fatture.md) | Manca **Data Documenti**. | Compilala. |
| *Indicare la data del carico.* | Magazzino: [Carico da Ordini](../magazzino/carico-ordini.md) | Manca **Data Carico**. | Compilala. |
| *Indicare la data del documento.* | Magazzino: [Banchi Conservatori](../magazzino/banchi-conservatori.md) | Hai scritto il numero senza la data. | Completa la data o svuota il numero. |
| *Indicare la data del giro.* / *Indicare il fornitore del giro.* | Scadenze: [Scheda della scadenza](../scadenze/scadenza.md) | Giro incompleto. | Indicali entrambi o nessuno. |
| *Indicare la data della distinta.* | Moduli di settore: [Documenti Accompagnatori Semplificati](../settori/energy.md) | Manca la data | Indicala |
| *Indicare la data della distinta.* / *Indicare la sezione del movimento.* | Scadenze: [Distinte Incasso e Distinte Pagamento](../scadenze/distinte.md) | Dato mancante. | Compilalo. |
| *Indicare la data della scadenza.* / *Indicare la data di emissione.* | Scadenze: [Scheda della scadenza](../scadenze/scadenza.md) | Data mancante. | Compilala. |
| *Indicare la data delle vendite.* | Casse e bilance: [Casse](../casse/casse.md) | Manca la data, con Custom Retail. | Indica il giorno delle vendite. |
| *Indicare la data dello scontrino.* | Vendite: [Scontrini](../vendite/scontrini.md) | Manca la data. | Compilala. |
| *Indicare la data di azzeramento.* | Archivi: [Bollini](../archivi/bollini.md) | Manca la data. | Scrivila. |
| *Indicare la data di inizio e quella di fine.* | Vendite: [Trasfert e concessionari](../vendite/trasfert-e-concessionari.md) | Periodo incompleto. | Compila le date. |
| *Indicare la data di riferimento.* | Archivi: [Stampe Articoli](../archivi/articoli-stampe.md) | Manca la data per gli invenduti. | Scrivila. |
| *Indicare la data di riferimento.* | Magazzino: [Stampe di Magazzino](../magazzino/stampe-magazzino.md) | Manca la data nel valore di magazzino. | Compilala. |
| *Indicare la data iniziale.* | Archivi: [Piano dei conti](../archivi/piano-dei-conti.md) | Data mancante nelle stampe. | Scrivila. |
| *Indicare la data iniziale.* | Archivi: [Stampe Articoli](../archivi/articoli-stampe.md) | Manca la prima data. | Scrivila. |
| *Indicare la data iniziale.* | Archivi: [Stampe clienti](../archivi/stampe-clienti.md), [Stampe fornitori](../archivi/stampe-fornitori.md) | Manca l'inizio del periodo. | Scrivi la data. |
| *Indicare la data iniziale.* | Contabilità: [Squadrature Movimenti](../contabilita/squadrature-movimenti.md), [Stampa Scheda Clienti, Fornitori e Conti](../contabilita/stampa-schede.md) | Data mancante. | Compilala. |
| *Indicare la data iniziale.* | Contabilità: [Statistiche Vendite e Acquisti](../contabilita/statistiche-contabili.md) | Data mancante. | Scegli la data. |
| *Indicare la data iniziale.* | Vendite: [Provvigioni](../vendite/provvigioni.md) | Manca una data. | Compilala. |
| *Indicare la data iniziale.* | Magazzino: [Anomalie](../magazzino/anomalie.md) | Manca il periodo del riepilogo. | Compilalo. |
| *Indicare la data iniziale.* | Magazzino: [Stampa Magazzino Cliente](../magazzino/stampe-magazzino-clienti.md), [Stampe di Magazzino](../magazzino/stampe-magazzino.md) · Casse e bilance: [Stampa Scarti da Ricezione](../casse/stampa-scarti-ricezione.md) · Utility: [Ricalcolo](../utility/ricalcolo.md) | Manca la data. | Compilala. |
| *Indicare la data iniziale del periodo.* | Magazzino: [Stampa Riepilogo Carichi](../magazzino/riepilogo-carichi.md) | Manca la prima data; un messaggio uguale esiste per quella finale. | Compilala. |
| *Indicare la data iniziale e la data finale.* / *La data finale e' anteriore a quella iniziale.* | Vendite: [Emissione fatture](../vendite/emissione-fatture.md) | Periodo errato. | Correggi le date. |
| *Indicare la data iniziale.* / *Indicare la data finale.* | Archivi: [Bollini](../archivi/bollini.md) | Periodo incompleto. | Completa il periodo. |
| *Indicare la data iniziale.* / *Indicare la data finale.* | Contabilità: [Scheda Cliente](../contabilita/scheda-cliente.md), [Scheda Conto](../contabilita/scheda-conto.md), [Scheda Fornitore](../contabilita/scheda-fornitore.md) | Data mancante. | Compilala. |
| *Indicare la data iniziale.* / *Indicare la data finale.* | Analisi dati: [Venduto](../analisi-dati/venduto.md) | Manca una data. | Compilala. |
| *Indicare la data iniziale.* / *La data finale deve essere maggiore o uguale a quella iniziale.* | Vendite: [Contabilizza e controllo](../vendite/contabilizza.md), [Riepiloghi e statistiche](../vendite/riepiloghi-documenti.md) | Periodo errato. | Correggi le date. |
| *Indicare la data iniziale.* / *La data finale non puo' essere precedente a quella iniziale.* | Contabilità: [Cointestatari Fatture](../contabilita/cointestatari-fatture.md) | Periodo di stampa errato. | Correggilo. |
| *Indicare la descrizione.* | Archivi: [Caricamento Prezzi](../archivi/articoli-caricamento-prezzi.md) | Manca la descrizione. | Scrivila. |
| *Indicare la descrizione.* | Utility: [Impostazioni](../utility/impostazioni.md) | Il terminale non ha un nome. | Scrivilo. |
| *Indicare la descrizione dell'aggregazione.* | Contabilità: [Gestione Aggregazioni](../contabilita/aggregazioni.md) | **Descrizione** è vuota. | Compilala. |
| *Indicare la descrizione della promozione.* | Magazzino: [Promozioni Sellin](../magazzino/promozioni-sellin.md) | Manca la descrizione. | Compilala. |
| *Indicare la descrizione della regola.* | Archivi: [Calcolo Scorta Ottimale](../archivi/articoli-scorta-ottimale.md) | Manca la descrizione. | Scrivila. |
| *Indicare la descrizione della scadenza.* | Scadenze: [Scheda della scadenza](../scadenze/scadenza.md) | Manca la descrizione. | Scrivila. |
| *Indicare l'agente.* | Archivi: [Giri agenti](../archivi/giri-agenti.md) | Manca l'agente. | Sceglilo con la lente. |
| *Indicare l'agente.* / *Indicare la data.* | Scadenze: ["Incassi degli agenti"](../scadenze/incassi-agente.md) | Dato mancante. | Compilalo. |
| *Indicare l'agente: una provvigione senza agente non si puo' salvare.* | Vendite: [Provvigioni](../vendite/provvigioni.md) | Manca l'agente. | Indicalo. |
| *Indicare l'aliquota IVA.* | Archivi: [Caricamento Prezzi](../archivi/articoli-caricamento-prezzi.md) | Manca l'aliquota. | Sceglila. |
| *Indicare l'aliquota IVA.* | Magazzino: [Carico Merci](../magazzino/carico-merci.md) | Manca l'IVA dell'articolo nuovo. Messaggi simili chiedono descrizione e reparto. | Compila il campo. |
| *Indicare la modalità di pagamento.* | Contabilità: [Gestione Prima Nota](../contabilita/prima-nota.md) | Registrazione di un fornitore senza pagamento. | Scegli il **Pagamento**. |
| *Indicare l'anno.* | Contabilità: [Liquidazione IVA](../contabilita/liquidazione-iva.md) | Manca l'anno. | Scrivilo. |
| *Indicare la pagina iniziale.* | Magazzino: [Stampa Registro Sostanze Zuccherine](../magazzino/registro-zuccheri.md) | Manca la pagina; un messaggio uguale esiste per il rigo. | Compilala. |
| *Indicare la porta TCP.* | Utility: [Impostazioni](../utility/impostazioni.md) | Manca la porta. | Leggila nelle impostazioni del terminale. |
| *Indicare la quantità del canone.* / *Indicare il prezzo unitario del canone.* / *Indicare il deposito del canone.* / *Indicare l'articolo da fatturare.* | Vendite: [Fatture ricorrenti](../vendite/fatture-ricorrenti.md) | Canone incompleto. | Compila il campo. |
| *Indicare la quota obiettivo.* | Archivi: [Stampe clienti](../archivi/stampe-clienti.md) | Buoni sconto senza importo minimo. | Scrivi la **Quota Obiettivo**. |
| *Indicare l'articolo.* | Utility: [Stampa Etichette](../utility/stampa-etichette.md) | Manca l'articolo. | Indicalo. |
| *Indicare l'articolo da associare.* | Archivi: [Magazzino, documenti e contenuti dell'articolo](../archivi/articolo-linguette.md) | Manca l'articolo da collegare. | Sceglilo con la lente. |
| *Indicare l'articolo da produrre.* | Magazzino: [Distinte di Produzione](../magazzino/distinte.md) | Manca il prodotto. | Sceglilo. |
| *Indicare l'articolo regalo oppure il paniere articoli!* | Vendite: [Promozioni Sellout](../vendite/promozioni-sellout.md) | L'offerta con regalo non dice che cosa si regala. | Indica l'articolo o il paniere. |
| *Indicare la sezione.* | Scadenze: [Scheda della scadenza](../scadenze/scadenza.md) | Manca la sezione. | Sceglila. |
| *Indicare la sezione.* / *Indicare la data di registrazione.* | Contabilità: [Gestione Prima Nota](../contabilita/prima-nota.md) | Campo mancante. | Compilalo. |
| *Indicare le due date.* | Analisi dati: [Analisi Vendite](../analisi-dati/analisi-vendite.md), [Venduto Agenti](../analisi-dati/venduto-agenti.md), [Venduto Cliente](../analisi-dati/venduto-cliente.md) | Manca una data. | Compila il periodo. |
| *Indicare l'importo da assegnare a questo SAL.* | Archivi: [Commesse di contabilità analitica](../archivi/commesse.md) | Importo a zero. | Scrivi quanto assegnare. |
| *Indicare l'importo dell'integrazione.* | Contabilità: [Dettagli Corrispettivi](../contabilita/dettagli-corrispettivi.md) | Importo a zero. | Scrivilo. |
| *Indicare l'intervallo delle date di inizio vendita.* | Archivi: [Chiusura Lotti](../archivi/articoli-chiusura-lotti.md) | Mancano le date. | Compilale. |
| *Indicare l'intervallo di date.* | Vendite: [Cruscotto fatture elettroniche](../vendite/cruscotto-fatture.md) | Date mancanti. | Compilale. |
| *Indicare l'intervallo di date.* | Magazzino: [Controllo Merci in Entrata](../magazzino/controllo-merci.md) | Manca una delle due date. | Compilale. |
| *Indicare &lt;campo&gt;.* | Utility: [Impostazioni](../utility/impostazioni.md) | Manca un dato del sistema di pagamento. | Compilalo. |
| *Indicare mastro, conto e sottoconto.* | Contabilità: [Scheda Conto](../contabilita/scheda-conto.md) | Stampa senza conto. | Scegli il conto. |
| *Indicare prima il deposito.* | Archivi: [Aggiornamento Ubicazione](../archivi/articoli-ubicazione.md) | Hai letto un articolo senza deposito. | Sceglilo. |
| *Indicare solo uno tra articolo regalo e paniere articoli!* | Vendite: [Promozioni Sellout](../vendite/promozioni-sellout.md) | Li hai indicati tutti e due. | Lasciane uno. |
| *Indicare una data dell’esercizio &lt;anno&gt;.* | Inventario: [Chiusura Inventario](../inventario/chiusura.md) | La data è di un altro anno. | Correggila o cambia anno di lavoro. |
| *Indicare un articolo esistente.* | Archivi: [Aggiornamento Ubicazione](../archivi/articoli-ubicazione.md) | L'articolo non è in archivio. | Controlla il codice. |
| *Indicare un intervallo di clienti valido: "A Cliente" non puo' essere vuoto o minore di "Da Cliente".* | Vendite: [Riepiloghi e statistiche](../vendite/riepiloghi-documenti.md) | Intervallo errato. | Correggi i codici. |
| *Indichi due listini diversi fra loro.* | Archivi: [Confronto Differenze Listini](../archivi/confronto-listini.md) | Ne manca uno, o sono uguali. | Sceglili. |
| *Indichi il campo «&lt;campo&gt;».* | Trasferimenti: [Esportazione Documenti](../trasferimenti/esportazione-documenti.md) | Un campo obbligatorio è vuoto. | Compilalo. |
| *Indichi il codice con cui il fornitore chiama l’articolo.* | Archivi: [Gestione Listini Fornitori](../archivi/listini-fornitori.md) | Manca **Cod. Fornitore**. | Scrivilo. |
| *Indichi il codice SIA della ditta.* / *Indichi la banca della ditta.* | Scadenze: [Stampe dello scadenziario](../scadenze/stampe-scadenziario.md) | Dati per il flusso mancanti. | Compilali. |
| *Indichi il deposito.* | Inventario: [Stampe Letture e Articoli](../inventario/stampe.md) | Manca il deposito nel tabulato. | Sceglilo. |
| *Indichi il listino.* | Archivi: [Variazioni Listini](../archivi/variazioni-listini.md) | Manca il listino. | Sceglilo. |
| *Indichi il listino da confermare.* | Archivi: [Conferma Listini](../archivi/conferma-listini.md) | Manca il listino. | Sceglilo. |
| *Indichi il listino da variare.* | Archivi: [Variazione Listini di Vendita](../archivi/varia-listini.md) | Manca il listino. | Sceglilo. |
| *Indichi il listino di partenza.* | Archivi: [Copia Listini](../archivi/copia-listini.md) | Manca il primo listino. | Sceglilo. |
| *Indichi il listino di vendita.* | Archivi: [Analisi Listino da Vendite/Esistenza](../archivi/analisi-listino.md) | Manca il listino. | Sceglilo. |
| *Indichi il listino su cui importare.* | Archivi: [Importazione Listino](../archivi/importazione-listino.md) | Manca il listino. | Sceglilo. |
| *Indichi il listino su cui variare gli sconti.* | Archivi: [Variazione Sconti](../archivi/varia-sconti.md) | Manca il listino. | Sceglilo. |
| *Indichi il listino su cui variare le provvigioni.* | Archivi: [Variazione Provvigioni](../archivi/varia-provvigioni.md) | Manca il listino. | Sceglilo. |
| *Indichi il numero finale dei movimenti da esportare.* / *Il numero finale non può essere minore di quello iniziale.* | Contabilità: [Esportazione Movimenti](../contabilita/esportazione-movimenti.md) | Intervallo di numeri errato. | Correggilo. |
| *Indichi la causale contabile.* / *La causale contabile deve essere del Libro Giornale.* / *La causale contabile deve essere riferita ai clienti.* | Scadenze: [Stampe dello scadenziario](../scadenze/stampe-scadenziario.md) | Causale mancante o non adatta. | Scegline un'altra. |
| *Indichi la data.* | Vendite: [Stampe vendite](../vendite/stampe-vendite.md) | Manca la data del rapporto. | Compilala. |
| *Indichi la data di riferimento.* | Scadenze: [Stampe dello scadenziario](../scadenze/stampe-scadenziario.md) | Data mancante. | Compilala. |
| *Indichi la data iniziale.* | Vendite: [Stampe vendite](../vendite/stampe-vendite.md) | Manca la data. | Compilala. |
| *Indichi la data iniziale di scadenza.* / *Indichi la data iniziale di emissione.* / *Indichi la data iniziale.* | Scadenze: [Stampe dello scadenziario](../scadenze/stampe-scadenziario.md) | Data mancante. | Compilala. |
| *Indichi la Data Iniziale.* / *Indichi la Data Finale.* | Trasferimenti: [Invio Dati 730 Precompilati](../trasferimenti/invio-dati-730.md) | Manca una data. | Compilala. |
| *Indichi la data iniziale.* / *Indichi la data finale.* / *La data finale non può essere minore di quella iniziale.* | Contabilità: [Esportazione Movimenti](../contabilita/esportazione-movimenti.md) | Periodo errato. | Correggilo. |
| *Indichi la data iniziale.* / *La data finale non può essere minore di quella iniziale.* | Contabilità: [Stampe Contabili](../contabilita/stampe-contabili.md) | Periodo errato. | Correggi le date. |
| *Indichi la descrizione.* | Archivi: [Gestione Listini Fornitori](../archivi/listini-fornitori.md) | Manca la descrizione. | Scrivila. |
| *Indichi l’anno.* / *Indichi il foglio iniziale.* / *Indichi quanti fogli numerare.* | Contabilità: [Stampe Contabili](../contabilita/stampe-contabili.md) | Intestazione Fogli incompleta. | Compila il campo. |
| *Indichi la variazione da applicare.* | Archivi: [Variazione Listini di Vendita](../archivi/varia-listini.md) | La variazione è zero. | Scrivila. |
| *Indichi una data dell'esercizio &lt;anno&gt;.* | Inventario: [Stampe Letture e Articoli](../inventario/stampe.md) | La data è di un altro anno. | Correggila. |
| *Indichi un listino di arrivo diverso da quello di partenza.* | Archivi: [Copia Listini](../archivi/copia-listini.md) | Manca il secondo, o sono uguali. | Scegline un altro. |
| *Indirizzo e Città non impostati.* | Archivi: [Gestione Clienti](../archivi/clienti.md) | Hai premuto **Mappa** senza un indirizzo. | Compila **Indirizzo** e **Città**. |
| *Indirizzo e Città non impostati.* | Archivi: [Gestione Fornitori](../archivi/fornitori.md) | Hai premuto **Mappa** senza un indirizzo. | Compila la sede. |
| *Indirizzo IP non valido.* | Utility: [Impostazioni](../utility/impostazioni.md) | L'indirizzo è scritto male. | Usa quattro numeri separati da punti. |
| *Inserire il Codice Blocco per Aggiungere un Fir* | RENTRI: [Gestione FIR Digitale](../rentri/fir-digitale.md) | Manca il **Blocco** nei filtri | Sceglilo |
| *Inserire il registro* | RENTRI: [Gestione FIR Emessi](../rentri/fir-emessi.md) | **REGISTRO C/S** senza registro | Sceglilo |
| *Interrotta: il servizio è stato riavviato durante l'elaborazione.* | Utility: [Elaborazioni e avvisi](../utility/elaborazioni-e-avvisi.md) | Il server si è riavviato. | Premi **Riprova**. |
| *Intervallo di date non valido* | Archivi: [Magazzino, documenti e contenuti dell'articolo](../archivi/articolo-linguette.md) | La data finale precede quella iniziale. | Correggi le date. |
| *Intervallo di mastri non valido.* (o *di conti*, *di sottoconti*) | Contabilità: [Stampe Contabili](../contabilita/stampe-contabili.md) | Libro Mastro con intervallo invertito. | Correggi i codici. |
| *Inviare un numero di email elevato in poco tempo puo' causare il blocco temporaneo del server di posta o la marcatura dei messaggi come spam da parte dei provider destinatari. Vuoi continuare?* | Scadenze: ["Calcolo e Invio Estratti Conto"](../scadenze/estratti-conto.md) | Più di trenta destinatari. | Meglio dividere l'invio in gruppi. |
| *Inviate &lt;numero&gt; email, &lt;numero&gt; in errore.* | Archivi: [Liste di Mailing](../archivi/liste-di-mailing.md) | Esito dell'invio. Per gli SMS: *Inviati &lt;numero&gt; messaggi, &lt;numero&gt; in errore.* | Guarda le righe con **ERR** e correggi il recapito. |
| *Invio al server FTP non riuscito.* | Trasferimenti: [Generazione Dati](../trasferimenti/generazione-dati.md) | Il file è pronto ma non è partito. | Scaricalo dall'esito e controlla i dati FTP della ditta. |
| *Invio dell'email non riuscito.* | Utility: [Email e SMS](../utility/email-e-sms.md) | Il server di posta non ha accettato il messaggio. | Controlla l'indirizzo e i dati della posta nella ditta. |
| *Invio interrotto.* | Scadenze: ["Calcolo e Invio Estratti Conto"](../scadenze/estratti-conto.md) | Hai premuto **Interrompi**. | Riprendi quando vuoi: chi manca è ancora spuntato. |
| *I protocolli dei registri scelti di tutte le sezioni vengono riassegnati da capo per l'anno &lt;anno&gt;. L'operazione non si puo' annullare. Procedere?* | Contabilità: [Rinumerazione Protocolli](../contabilita/rinumerazione-protocolli.md) | Conferma (con una sezione scelta la frase la nomina). | **Rinumera** o **Lascia stare**. |
| *I saldi delle banche sono dell'esercizio &lt;anno&gt;, le scadenze sono calcolate da oggi.* | Scadenze: ["Cruscotto Scadenze"](../scadenze/cruscotto-scadenze.md) | Lavori in un esercizio diverso dall'anno corrente. | Tienine conto leggendo i saldi. |
| *La cancellazione puo' compromettere il corretto funzionamento sugli altri esercizi! Vuoi continuare?* | Archivi: [Gestione Clienti](../archivi/clienti.md) | Hai premuto **Elimina** nella scheda. | Premi **Elimina** solo se sei certo che il cliente non serva in nessun anno. |
| *La cancellazione puo' compromettere il corretto funzionamento sugli altri esercizi! Vuoi continuare?* | Archivi: [Gestione Fornitori](../archivi/fornitori.md) | Hai premuto **Elimina** nella scheda. | Conferma solo se il fornitore non serve in nessun anno. |
| *La Cassa deve essere compresa fra 1 e 4.* | Trasferimenti: [Generazione Dati](../trasferimenti/generazione-dati.md) | Il numero della cassa non è valido. | Correggilo. |
| *La causale contabile non e' in relazione con i clienti.* / *La causale deve essere una causale iva!* | Contabilità: [Fatture Elettroniche Attive](../contabilita/fatture-elettroniche-attive.md) | Causale non adatta. | Scegline un'altra o correggila. |
| *La causale contabile non e' in relazione con i fornitori.* / *La causale deve essere una causale iva!* | Contabilità: [Fatture Elettroniche Passive](../contabilita/fatture-elettroniche-passive.md) | Causale non adatta. | Scegline un'altra o correggila. |
| *La causale del trasbordo parziale è obbligatoria* | RENTRI: [Gestione FIR Digitale](../rentri/fir-digitale.md) | Manca **Causale** nel trasbordo parziale | Compilala |
| *La Causale deve essere di Carico e in Relazione con Fornitori.* | Magazzino: [Carico Merci](../magazzino/carico-merci.md) | La causale scelta serve ad altro. | Scegli una causale di carico da fornitore. |
| *La Causale deve essere di tipo CARICO!* | Utility: [Ricalcolo](../utility/ricalcolo.md) | La causale scelta non carica il magazzino. | Correggi la [causale](../archivi/causali-magazzino.md) o scegline un'altra. |
| *La Causale deve essere in relazione con Fornitori!* | Utility: [Ricalcolo](../utility/ricalcolo.md) | La causale non è legata ai fornitori. | Come sopra. |
| *La causale di apertura dev'essere del registro 1, senza cliente/fornitore, IVA, rivalsa e conti proposti.* | Utility: [Chiusura Esercizio](../utility/chiusura-esercizio.md) | Come sopra, per l'apertura. | Come sopra. |
| *La causale di chiusura dev'essere del registro 1, senza cliente/fornitore, IVA, rivalsa e conti proposti.* | Utility: [Chiusura Esercizio](../utility/chiusura-esercizio.md) | La causale scelta non è adatta. | Scegline un'altra o creane una apposta. |
| *La causale di impegno produzione richiede le matricole: dal web non si possono indicare.* | Magazzino: [Avanzamento Produzione](../magazzino/produzione.md) | La causale di impegno gestisce le matricole. | Usa una causale di impegno senza matricole. |
| *La causale di magazzino non deve essere indicata* | Vendite: [Scheda del documento](../vendite/documento.md) | Autofattura con causale di magazzino. | Svuota il campo. |
| *La Causale di Magazzino non è in Relazione corretta con i Clienti o i Fornitori.* | Vendite: [Scheda del documento](../vendite/documento.md) | Causale per fornitori su un documento a cliente, o viceversa. | Scegli un'altra causale. |
| *La Causale di Magazzino non è in Relazione corretta con i Clienti o i Fornitori.* | Magazzino: [Movimenti di Magazzino](../magazzino/movimenti.md) | Causale e soggetto non corrispondono. | Cambia causale o soggetto. |
| *La causale &lt;codice&gt; delle vendite deve avere la relazione CLIENTI e il tipo SCARICO.* | Casse e bilance: [Casse](../casse/casse.md) | La causale è di un altro tipo. | Correggila in [Causali di magazzino](../archivi/causali-magazzino.md) o scegline un'altra. |
| *La Causale per l' inventario non è impostata o non è valida.* | Archivi: [Chiusura Lotti](../archivi/articoli-chiusura-lotti.md) | Manca la causale. | Sceglila in **Causale**. |
| *La data degli ordini deve essere dentro l'esercizio &lt;anno&gt;.* | Ordini: [Ordini ricorrenti](../ordini/ordini-ricorrenti.md) | La data è di un altro anno. | Entra nell'esercizio giusto. |
| *La data degli ordini non puo' essere nel passato.* | Ordini: [Ordini ricorrenti](../ordini/ordini-ricorrenti.md) | La data è già passata. | Indica oggi o un giorno successivo. |
| *La data della distinta non appartiene all'esercizio in uso.* | Scadenze: [Distinte Incasso e Distinte Pagamento](../scadenze/distinte.md) | Data fuori esercizio. | Cambiala. |
| *La data della fattura da rettificare e' obbligatoria !* | Contabilità: [Operazioni Speciali](../contabilita/operazioni-speciali.md) | Nota di variazione incompleta. | Indica la data. |
| *La data della fattura da rettificare non puo' essere dello stesso anno o successiva alla data di registrazione !* | Contabilità: [Operazioni Speciali](../contabilita/operazioni-speciali.md) | Qui si rettificano solo fatture di anni precedenti. | Controlla le date. |
| *La data delle fatture non appartiene all'esercizio in corso* | Vendite: [Emissione fatture](../vendite/emissione-fatture.md) | Data di un altro anno. | Correggila o cambia esercizio. |
| *La data delle fatture non e' compatibile con le date indicate nella ricerca. Deve ricadere nello stesso mese o nel mese successivo.* | Vendite: [Emissione fatture](../vendite/emissione-fatture.md) | Stesso controllo. | Correggi **Data Documenti**. |
| *La data delle fatture non puo' essere anteriore alla data finale della ricerca* | Vendite: [Emissione fatture](../vendite/emissione-fatture.md) | Fattura datata prima dell'ultimo DDT cercato. | Sposta la data in avanti. |
| *La data delle fatture non puo' essere anteriore alla data finale della ricerca* | Ordini: [Ordini clienti](../ordini/ordini-clienti.md) | **Data Documenti** è troppo vecchia. | Correggila. |
| *La data dell'incasso non appartiene all'esercizio in uso.* (o *del pagamento*) | Scadenze: ["Scadenziario Clienti e Fornitori"](../scadenze/scadenziario.md) | Data di un altro anno. | Cambia la data. |
| *La data deve appartenere all'esercizio &lt;anno&gt;.* | Moduli di settore: [Documenti Accompagnatori Semplificati](../settori/energy.md) | Data di un altro anno | Usa una data dell'esercizio |
| *La data di chiusura deve essere nell'esercizio in corso.* | Archivi: [Chiusura Lotti](../archivi/articoli-chiusura-lotti.md) | La data è di un altro anno. | Usa una data dell'anno di lavoro. |
| *La data di chiusura non può essere successiva a oggi.* | Archivi: [Chiusura Lotti](../archivi/articoli-chiusura-lotti.md) | La data è futura. | Correggila. |
| *La data di consegna non puo' essere precedente alla data del documento.* | Vendite: [Scheda del documento](../vendite/documento.md) | Data **Consegna** errata. | Correggila. |
| *La data di contabilizzazione non appartiene all'esercizio in corso.* | Vendite: [Contabilizza e controllo](../vendite/contabilizza.md) | Data di un altro anno. | Cambiala o lasciala vuota. |
| *La data di fine precede quella di inizio.* | Vendite: [Trasfert e concessionari](../vendite/trasfert-e-concessionari.md) | Periodo errato. | Correggi le date. |
| *La data di fine validita' precede quella di inizio* | Vendite: [Promozioni Sellout](../vendite/promozioni-sellout.md) | Periodo rovesciato. | Correggi le date. |
| *La data di inizio esportazione deve essere immediatamente successiva l'ultima esportazione effettuata.* | RENTRI: [Conservazione Registro Cronologico](../rentri/conservazione-registro.md) | I periodi devono essere consecutivi | Parti dal giorno dopo la fine dell'ultimo file |
| *La data d'incasso dell'assegno non può essere uguale o antecedente a quella della distinta di incasso!* | Scadenze: [Stampe dello scadenziario](../scadenze/stampe-scadenziario.md) | Data errata. | Indica una data successiva. |
| *La data d'incasso deve appartenere all'esercizio &lt;anno&gt;.* | Scadenze: [Stampe dello scadenziario](../scadenze/stampe-scadenziario.md) | Data fuori esercizio. | Correggila. |
| *La data di registrazione deve essere del &lt;anno&gt;.* | Utility: [Chiusura Esercizio](../utility/chiusura-esercizio.md) | La data cade in un altro anno. | Correggi la data. |
| *La data di registrazione non appartiene all'esercizio corrente.* | Contabilità: [Gestione Prima Nota](../contabilita/prima-nota.md) | La ditta lavora su un solo esercizio. | Usa una data dell'esercizio. |
| *La data di registrazione non può essere precedente alla data del documento.* | Contabilità: [Gestione Prima Nota](../contabilita/prima-nota.md) | Date incoerenti. | Correggi una delle due. |
| *La data di riferimento deve essere dell'anno &lt;anno&gt;.* | Magazzino: [Stampe di Magazzino](../magazzino/stampe-magazzino.md) | La data non è dell'anno di lavoro. | Correggila, o cambia anno di lavoro. |
| *La data di validità è già arrivata. Confermi la variazione dei Listini?* | Archivi: [Importazione Listino](../archivi/importazione-listino.md) | I prezzi Angaisa sono già in vigore. | **Apporta** per applicarli subito, **Più tardi** per farlo dopo. |
| *La data e' esterna all'esercizio corrente.* | Archivi: [Bollini](../archivi/bollini.md) | La data non è nell'anno di lavoro. | Correggi la data, o cambia anno di lavoro. |
| *La data e ora di inizio trasporto è obbligatoria* | RENTRI: [Gestione FIR Digitale](../rentri/fir-digitale.md) | Manca **Inizio Trasporto** | Indicala |
| *La data finale degli ordini è anteriore a quella iniziale.* | Magazzino: [Fabbisogno di Produzione](../magazzino/fabbisogno-produzione.md) | Date invertite. Lo stesso vale per la consegna. | Correggile. |
| *La data finale del periodo è precedente alla data iniziale.* | Magazzino: [Stampa Riepilogo Carichi](../magazzino/riepilogo-carichi.md) | Le date sono invertite. | Correggile. |
| *La data finale deve essere maggiore o uguale a quella iniziale.* | Vendite: [Provvigioni](../vendite/provvigioni.md) | Periodo rovesciato. | Correggi le date. |
| *La data finale deve essere maggiore o uguale a quella iniziale.* | Magazzino: [Anomalie](../magazzino/anomalie.md) | Le date sono invertite. | Correggile. |
| *La data finale deve essere maggiore o uguale a quella iniziale.* | Magazzino: [Promozioni Sellin](../magazzino/promozioni-sellin.md) | Periodo invertito. | Correggi **Dal** e **Al**. |
| *La data finale deve essere maggiore o uguale a quella iniziale.* | Magazzino: [Stampa Registro Sostanze Zuccherine](../magazzino/registro-zuccheri.md) | Date invertite. | Correggile. |
| *La data finale di scadenza non può precedere quella iniziale.* (e simili per emissione e documento) | Scadenze: [Stampe dello scadenziario](../scadenze/stampe-scadenziario.md) | Periodo rovesciato. | Correggilo. |
| *La data finale non può essere minore di quella iniziale.* | Vendite: [Stampe vendite](../vendite/stampe-vendite.md) | Periodo rovesciato. | Correggi le date. |
| *La Data Finale non può essere minore di quella Iniziale.* | Trasferimenti: [Invio Dati 730 Precompilati](../trasferimenti/invio-dati-730.md) | Le date sono invertite. | Correggile. |
| *La data finale non può precedere quella iniziale.* | Contabilità: [Dettagli Corrispettivi](../contabilita/dettagli-corrispettivi.md) | Date invertite. | Correggile. |
| *La data finale non può precedere quella iniziale.* | Casse e bilance: [Stampa Scarti da Ricezione](../casse/stampa-scarti-ricezione.md) | Le date sono invertite. | Correggile. |
| *La data finale non può precedere quella iniziale.* | Utility: [Ricalcolo](../utility/ricalcolo.md) | Il periodo è invertito. | Correggi le date. |
| *La data finale precede quella iniziale.* | Archivi: [Bollini](../archivi/bollini.md) | Periodo scambiato. | Correggilo. |
| *La data finale precede quella iniziale.* | Archivi: [Stampe clienti](../archivi/stampe-clienti.md) | Le date sono scambiate. Nella scheda clienti il testo è *La data finale è precedente alla data iniziale.* | Correggi il periodo. |
| *La data finale precede quella iniziale.* | Archivi: [Stampe fornitori](../archivi/stampe-fornitori.md) | Le date sono scambiate. Nella scheda fornitori il testo è *La data finale è precedente alla data iniziale.* | Correggi il periodo. |
| *La data finale precede quella iniziale.* | Vendite: [Analisi Commessa](../vendite/analisi-commessa.md) | Periodo rovesciato. | Correggi le date. |
| *La data finale è anteriore a quella iniziale.* | Magazzino: [Stampa Magazzino Cliente](../magazzino/stampe-magazzino-clienti.md), [Stampe di Magazzino](../magazzino/stampe-magazzino.md) | Le date sono invertite o manca la seconda. | Correggile. |
| *La data finale è anteriore a quella iniziale.* | Analisi dati: [Analisi Vendite](../analisi-dati/analisi-vendite.md), [Venduto](../analisi-dati/venduto.md), [Venduto Agenti](../analisi-dati/venduto-agenti.md), [Venduto Cliente](../analisi-dati/venduto-cliente.md) | Le date sono invertite. | Correggile. |
| *La data finale è precedente alla data iniziale.* | Archivi: [Cancellazione Variazioni Listini](../archivi/cancella-variazioni.md), [Stampe Articoli](../archivi/articoli-stampe.md) | Le date sono invertite. | Correggile. |
| *La data finale è precedente alla data iniziale.* | Archivi: [Gestione Compleanni](../archivi/compleanni.md) | Periodo scambiato. | Correggilo. |
| *La data finale è precedente alla data iniziale.* | Archivi: [Liste di Mailing](../archivi/liste-di-mailing.md) | Periodo scambiato nel filtro. | Correggilo. |
| *La data finale è precedente alla data iniziale.* | Contabilità: [Scheda Cliente](../contabilita/scheda-cliente.md), [Scheda Conto](../contabilita/scheda-conto.md), [Scheda Fornitore](../contabilita/scheda-fornitore.md), [Squadrature Movimenti](../contabilita/squadrature-movimenti.md), [Stampa Scheda Clienti, Fornitori e Conti](../contabilita/stampa-schede.md), [Statistiche Vendite e Acquisti](../contabilita/statistiche-contabili.md) | Date invertite. | Correggile. |
| *La data finale è precedente alla data iniziale.* / *Il mastro finale è precedente a quello iniziale.* | Archivi: [Piano dei conti](../archivi/piano-dei-conti.md) | Intervallo rovesciato. | Correggilo. |
| *La Data Incasso Assegno deve essere successiva alla data della distinta.* | Scadenze: [Distinte Incasso e Distinte Pagamento](../scadenze/distinte.md) | Data errata. | Correggila. |
| *La data indicata e' antecedente alla data odierna!* | Archivi: [Prezzi e fornitori dell'articolo](../archivi/articolo-prezzi.md) | La decorrenza è passata. | Continua solo se è voluto. |
| *La data indicata ricade in un esercizio con chiusura effettuata!* | Scadenze: [Distinte Incasso e Distinte Pagamento](../scadenze/distinte.md) | Esercizio chiuso. | Conferma solo se sei sicuro. |
| *La data indicata ricade in un esercizio con chiusura effettuata! Vuoi continuare?* | Contabilità: [Gestione Prima Nota](../contabilita/prima-nota.md) | L'esercizio è già chiuso. | Vedi [Chiusura esercizio](../utility/chiusura-esercizio.md). |
| *La data iniziale deve appartenere all'esercizio &lt;anno&gt;.* (o *finale*) | Scadenze: [Stampe dello scadenziario](../scadenze/stampe-scadenziario.md) | Periodo fuori esercizio. | Correggilo. |
| *La data iniziale deve precedere la data finale.* | Archivi: [Analisi Listino da Vendite/Esistenza](../archivi/analisi-listino.md), [Variazioni Listini](../archivi/variazioni-listini.md) | Le date sono invertite. | Correggile. |
| *La data iniziale non può essere antecedente al 01/07/2011 !* | Contabilità: [Dettagli Corrispettivi](../contabilita/dettagli-corrispettivi.md) | Stampa di un periodo troppo vecchio. | Cambia la data. |
| *La data iniziale è obbligatoria.* | Vendite: [Analisi Commessa](../vendite/analisi-commessa.md) | Manca la data nella stampa. | Compilala. |
| *La data non appartiene all'anno di esercizio (&lt;anno&gt;).* | Contabilità: [Stampa Rapporti](../contabilita/rapporti-contabili.md) | Data di un altro anno. | Cambia data. |
| *La data non appartiene all'esercizio in uso.* | Scadenze: ["Incassi degli agenti"](../scadenze/incassi-agente.md) | Data di un altro anno. | Cambiala. |
| *La data è esterna all'esercizio corrente. Vuoi continuare?* | Contabilità: [Gestione Prima Nota](../contabilita/prima-nota.md) | Data di un altro anno. | **Sì, continua** solo se è voluto. |
| *La data è fuori dall'esercizio &lt;anno&gt;.* | Vendite: [Stampe vendite](../vendite/stampe-vendite.md) | La data è di un altro anno. | Entra nell'esercizio giusto. |
| *La data è successiva a oggi: verrà registrata una variazione di listino, il listino attuale non cambia.* | Archivi: [Prezzi e fornitori dell'articolo](../archivi/articolo-prezzi.md) | La decorrenza è futura. | Il prezzo cambierà quando userai [Apporta Variazioni](../archivi/apporta-variazioni.md). |
| *La descrizione della causale è obbligatoria.* | Contabilità: [Gestione Prima Nota](../contabilita/prima-nota.md) | Descrizione vuota. | Scrivila. |
| *La descrizione dell'articolo è obbligatoria.* | Archivi: [Scheda dell'articolo](../archivi/articolo-scheda.md) | Manca la **Descrizione Articolo**. | Scrivila. |
| *La descrizione e' obbligatoria.* | Archivi: [Tassonomie](../archivi/tassonomie.md) | Manca il nome della voce. | Scrivilo. |
| *La descrizione non può essere vuota.* | Archivi: [Modifica Articoli da Griglia](../archivi/articoli-modifica-griglia.md) | Hai svuotato la descrizione. | Riscrivila. |
| *La descrizione è obbligatoria.* | Utenti: [Gruppi Utenti](../utenti/gruppi-utenti.md) | Descrizione vuota. | Scrivila. |
| *La destinazione non appartiene al cliente indicato.* | Archivi: [Agganci Trasf. Documenti](../archivi/agganci-documenti.md), [Associazione Gruppi](../archivi/associazione-gruppi.md), [Giri agenti](../archivi/giri-agenti.md) | La destinazione è di un altro cliente. | Sceglila dall'elenco del cliente. |
| *La dimensione del file supera il limite consentito (10Mb). Suddividere il periodo per procedere alla conservazione* | RENTRI: [Conservazione Registro Cronologico](../rentri/conservazione-registro.md) | Troppi movimenti | Accorcia il periodo |
| *La distinta di &lt;articolo&gt; viene copiata su &lt;articolo&gt;, al posto di quella che ha adesso. Confermi ?* | Magazzino: [Distinte di Produzione](../magazzino/distinte.md) | L'articolo di arrivo ha già una distinta. | Conferma solo se la vecchia non serve. |
| *La ditta usa gli operatori: indicare l'operatore* | Vendite: [Emissione fatture](../vendite/emissione-fatture.md) | Manca l'**Operatore**. | Sceglilo. |
| *La fattura risulta già consegnata: un nuovo invio sarà scartato come duplicato. Per correggerla emetti una nota di credito.* | Vendite: [Invio massivo fatture elettroniche](../vendite/invio-massivo-fatture.md) | Fattura già arrivata al cliente. | **Salta**. |
| *La fattura risulta già consegnata: un nuovo invio sarà scartato come duplicato. Per correggerla emetti una nota di credito.* | Vendite: [Scheda del documento](../vendite/documento.md) | Fattura già arrivata al cliente. | Premi **Annulla**. |
| *La fattura scelta non ha nessun file XML in archivio.* | Vendite: [Cruscotto fatture elettroniche](../vendite/cruscotto-fatture.md) | Il file non è stato generato o salvato. | Scegli un'altra fattura. |
| *La fattura è già stata inviata e l'esito non è ancora arrivato: un nuovo invio sarà quasi certamente scartato come duplicato.* | Vendite: [Invio massivo fatture elettroniche](../vendite/invio-massivo-fatture.md) | Fattura già trasmessa. | **Salta** e attendi l'esito. |
| *La fattura è già stata inviata e l'esito non è ancora arrivato: un nuovo invio sarà quasi certamente scartato come duplicato.* | Vendite: [Scheda del documento](../vendite/documento.md) | Risposta non ancora ricevuta. | Premi **Annulla** e attendi l'esito. |
| *La fine cessione deve essere maggiore o uguale all’inizio.* | Magazzino: [Promozioni Sellin](../magazzino/promozioni-sellin.md) | Periodo di cessione invertito. | Correggilo. |
| *L'albo gestori ambientali deve avere : 2 Lettere / 6 numeri* | Archivi: [Tabelle generali](../archivi/tabelle-generali.md) | Formato errato nel trasportatore. | Scrivi, per esempio, `MI/123456`. |
| *La liquidazione annuale non si salva* | Contabilità: [Liquidazione IVA](../contabilita/liquidazione-iva.md) | Il riepilogo annuale è di sola consultazione. | Stampalo o esportalo. |
| *La liquidazione periodica non è nel formato richiesto! Annullare la liquidazione e rifarla.* | Contabilità: [Comunicazione Trimestrale Operaz. IVA](../contabilita/comunicazione-trimestrale-iva.md) | Liquidazione salvata con un formato superato. | In [Liquidazione IVA](../contabilita/liquidazione-iva.md) eliminala e salvala di nuovo. |
| *La lista di prelievo si fa sugli ordini stampati o parzialmente evasi: fra quelli selezionati non ce ne sono.* | Ordini: [Ordini clienti](../ordini/ordini-clienti.md) | Hai spuntato solo ordini salvati. | Stampali prima. |
| *La lista non contiene ancora nessun cliente.* | Archivi: [Liste di Mailing](../archivi/liste-di-mailing.md) | La lista è vuota. | Usa **Aggiungi** o **Gruppo**. |
| *L'anno della comunicazione deve cadere fra l'anno di apertura e quello di chiusura.* | Contabilità: [Gestione Aggregazioni](../contabilita/aggregazioni.md) | Anno incoerente. | Correggi **Anno Comunicazione**. |
| *L'anno della data registrazione (…) non coincide con l'anno del registro (…)!* | RENTRI: [Gestione Movimenti](../rentri/registro-movimenti.md) | Data e anno del registro non corrispondono | Correggi la data |
| *L'anno di apertura non può essere precedente al 2010.* | Contabilità: [Gestione Aggregazioni](../contabilita/aggregazioni.md) | **Anno Apertura** mancante o errato. | Correggilo. |
| *L'anno di chiusura non può essere precedente a quello di apertura.* | Contabilità: [Gestione Aggregazioni](../contabilita/aggregazioni.md) | Anni invertiti. | Correggi **Anno Chiusura**. |
| *L'annullamento della ventilazione dei corrispettivi è stato concluso regolarmente.* | Contabilità: [Ventilazione Corrispettivi](../contabilita/ventilazione-corrispettivi.md) | Operazione riuscita. | Nessuna azione. |
| *La nuova password e' uguale a quella attuale.* | Utenti: [Il mio profilo](../utenti/il-mio-profilo.md) | Hai scelto la stessa password. | Scegline un'altra. |
| *La nuova password non rispetta ancora tutti i requisiti.* | Utenti: [Gestione Utenti](../utenti/utenti.md) | Servono da 8 a 30 caratteri, almeno una lettera e un numero, e le due password uguali. | Correggila. |
| *La pagina non è in un contesto sicuro: la porta seriale si può usare solo da https:// o da http://localhost.* | Casse e bilance: [Bilance](../casse/bilance.md) | L'indirizzo di Facile Next non è protetto. | Usa l'indirizzo che comincia con `https://` o chiedi all'assistenza. |
| *La partita IVA è già di &lt;codice&gt; - &lt;nome&gt;. Salvare lo stesso?* (anche *Il codice fiscale è*, *La partita IVA e il codice fiscale sono*) | Archivi: [Gestione Clienti](../archivi/clienti.md) | Un altro cliente ha gli stessi dati. | **Annulla** e usa la scheda esistente, oppure **Salva** se ne servono due. |
| *La partita IVA è già di &lt;codice&gt; - &lt;nome&gt;. Salvare lo stesso?* (anche *Il codice fiscale è*, *La partita IVA e il codice fiscale sono*) | Archivi: [Gestione Fornitori](../archivi/fornitori.md) | Un altro fornitore ha gli stessi dati. | **Annulla** e usa la scheda esistente, oppure **Salva** se ne servono due. |
| *La password attuale non e' corretta.* | Utenti: [Il mio profilo](../utenti/il-mio-profilo.md) | Password attuale sbagliata. | Riscrivila. Se l'hai dimenticata, chiedi a un amministratore una password temporanea. |
| *La percentuale di sconto deve stare fra 0 e 100.* | Archivi: [Stampe clienti](../archivi/stampe-clienti.md) | **% Sconto** vuota o fuori misura. | Correggi la percentuale. |
| *La procedura lavora su un cliente solo: indicare il cliente.* | Vendite: [Provvigioni](../vendite/provvigioni.md) | Manca il cliente. | Indicalo. |
| *La procedura non è reversibile. Procedere?* | Archivi: [Cancellazione Articoli](../archivi/articoli-cancellazione.md) | Seconda conferma. | **Cancella definitivamente**. |
| *La produzione e' chiusa: non si possono aggiungere righe.* | Magazzino: [Avanzamento Produzione](../magazzino/produzione.md) | Il ciclo è terminato. | Non si riapre: rettifica con un [movimento](../magazzino/movimenti.md). |
| *La quantita da produrre deve essere maggiore di zero.* | Magazzino: [Avanzamento Produzione](../magazzino/produzione.md) | Quantità mancante. | Scrivila. |
| *La quantita non puo essere zero.* | Magazzino: [Movimenti di Magazzino](../magazzino/movimenti.md) | Quantità a zero. | Scrivila. |
| *La quantita prodotta deve essere maggiore di zero.* | Magazzino: [Distinte di Produzione](../magazzino/distinte.md) | **Q.tà Prodotta** è zero. | Scrivila. |
| *La quantità deve essere maggiore di zero.* | Archivi: [Magazzino, documenti e contenuti dell'articolo](../archivi/articolo-linguette.md) | Manca la **Quantità**. | Scrivila: di solito 1. |
| *La quantità indicata deve essere obbligatoriamente pari a uno!* | Inventario: [Letture Inventario](../inventario/letture.md) | Con una matricola la quantità è sempre 1. | Fai una lettura per matricola. |
| *La Ragione Sociale 1 non può essere vuota* | Archivi: [Gestione Clienti](../archivi/clienti.md) | Come sopra, premendo **Salva** da un'altra linguetta. | Compila **Rag. Sociale 1 / Cognome** in **Generale**. |
| *La Ragione Sociale 1 non può essere vuota* | Archivi: [Gestione Fornitori](../archivi/fornitori.md) | Come sopra, salvando un fornitore nuovo da un'altra linguetta. | Compila **Rag. Sociale 1 / Cognome** in **Generale**. |
| *La registrazione n. &lt;numero&gt; è salvata, ma le sue scadenze non sono state confermate: vanno inserite nello scadenzario.* | Contabilità: [Gestione Prima Nota](../contabilita/prima-nota.md) | Hai aperto un'altra registrazione, o chiuso la scheda, prima di confermare **Dettaglio Scadenze**. | Inserisci le rate nello [Scadenziario](../scadenze/scadenziario.md). |
| *La registrazione non è stata salvata: il ricalcolo dei totali non è riuscito. Riprova con Salva.* / *La registrazione non è stata salvata: il ricalcolo dei totali non risponde. Riprova con Salva.* | Contabilità: [Gestione Prima Nota](../contabilita/prima-nota.md) | Hai premuto **Salva** mentre i totali si ricalcolavano, e il ricalcolo si è interrotto o non ha risposto entro 10 secondi. Se la registrazione è nuova il messaggio dice *La registrazione nuova*; se intanto ne hai aperta un'altra, ne riporta il numero. | Premi di nuovo **Salva**: il ricalcolo si ripete da solo. Se il messaggio torna, controlla la connessione. |
| *La regola e' disabilitata.* | Archivi: [Calcolo Scorta Ottimale](../archivi/articoli-scorta-ottimale.md) | Hai provato ad applicarla da sola. | Spegni **Disabilitata**. |
| *La regola prende gli articoli da un file Excel: dal web non si puo' eseguire.* | Archivi: [Calcolo Scorta Ottimale](../archivi/articoli-scorta-ottimale.md) | La regola usa un elenco che qui non si può leggere. | Crea una regola con i filtri. |
| *La ricevuta fiscale selezionata non ha un cliente intestatario.* | Vendite: [Gestione dei documenti](../vendite/gestione-documenti.md) | Ricevuta senza cliente. | Indicalo nella scheda. |
| *La richiesta verra' poi CANCELLATA dall'archivio.* | Ordini: [Richieste d'offerta](../ordini/richieste-offerta.md) | È accesa **Rimuovi la richiesta offerta**. | Annulla se vuoi conservarla. |
| *La riga e' gia' al limite del suo livello.* | Archivi: [Tassonomie](../archivi/tassonomie.md) | La voce è già la prima o l'ultima. | Niente. |
| *La riga non è stata salvata: i dati dell'articolo non sono arrivati. Controlla il prezzo e premi di nuovo Salva.* | Vendite: [Scheda del documento](../vendite/documento.md) · Magazzino: [Carico Merci](../magazzino/carico-merci.md) | L'articolo c'è, ma il suo prezzo non è arrivato. | Controlla prezzo e sconti, scrivili se mancano e premi di nuovo **Salva**: la riga si registra come la vedi. |
| *La riga non è stata salvata: l'articolo &lt;codice&gt; non è stato letto. Premi di nuovo Salva per riprovare.* | Vendite: [Scheda del documento](../vendite/documento.md) · Magazzino: [Carico Merci](../magazzino/carico-merci.md) | Hai premuto **Salva** sulla riga, ma l'articolo non si è potuto leggere: la connessione si è interrotta o non c'è stata risposta entro 10 secondi. | Premi di nuovo **Salva**: l'articolo si rilegge. Se il messaggio torna, controlla la connessione. |
| *La riga scelta non ha un movimento di magazzino da correggere: è una riga che la fattura ha in più.* | Magazzino: [Controllo Merci in Entrata](../magazzino/controllo-merci.md) | L'articolo è in fattura ma non è stato caricato. | Aggiungilo al carico, se è arrivato, o lascia l'anomalia. |
| *L'articolo e' gia' eliminato: lo cancelli definitivamente?* | Archivi: [Scheda dell'articolo](../archivi/articolo-scheda.md) | Hai premuto **Elimina** su un articolo già eliminato. | Conferma solo se non ti serve più. |
| *L'articolo fa parte di un Gruppo Mix. Vuole inserire in promozione anche gli altri articoli del gruppo?* | Archivi: [Analisi Listino da Vendite/Esistenza](../archivi/analisi-listino.md) | Stai creando una promozione su un articolo di un gruppo. | **Sì** per tutto il gruppo, **No** solo per questo. |
| *L'articolo &lt;codice&gt; esiste già.* | Archivi: [Articoli](../archivi/articoli.md) | Il codice è occupato. | Scegline un altro. |
| *L'articolo «&lt;codice&gt;» non esiste.* | Utility: [Stampa Etichette](../utility/stampa-etichette.md) | Il codice non è in archivio. | Controlla codice o codice a barre. |
| *L'articolo &lt;codice&gt; è soggetto a tracciabilità ma non ha un Codice Minsan valido.* | Moduli di settore: [Gestione Farmaceutica](../settori/farmaceutica.md) | Riga ferma | Correggi l'articolo |
| *L'articolo non ha una distinta base: non c'e' niente da impegnare.* | Magazzino: [Avanzamento Produzione](../magazzino/produzione.md) | Manca la distinta. | Creala in [Distinte](../magazzino/distinte.md). |
| *L'Articolo selezionato ha raggiunto il Sottoscorta !* | Vendite: [Pos TouchScreen](../vendite/pos-touchscreen.md) | L'esistenza è sotto la scorta minima. | Avviso: puoi vendere, ma va riordinato. |
| *L'articolo è già eliminato: vuoi cancellarlo definitivamente? L'operazione non si può annullare.* | Archivi: [Articoli](../archivi/articoli.md) | Hai premuto **Elimina** su un articolo in grigio. | Conferma solo se non serve più. |
| *L'articolo è già stato eliminato: premi di nuovo Elimina per cancellarlo definitivamente.* | Archivi: [Articoli](../archivi/articoli.md) | Un collega lo ha eliminato mentre rispondevi. | Se vuoi cancellarlo del tutto, ripeti **Elimina**. |
| *L'articolo è stato recuperato: non è più segnato come eliminato e non è stato cancellato.* | Archivi: [Articoli](../archivi/articoli.md) | Un collega lo ha recuperato mentre rispondevi. | Chiedigli se serve ancora. |
| *La scadenza n. &lt;n&gt; risulta gia' pagata.* / *La scadenza n. &lt;n&gt; non esiste piu'.* | Scadenze: [Distinte Incasso e Distinte Pagamento](../scadenze/distinte.md) | Qualcun altro l'ha modificata. | Riscegli il cliente. |
| *La scadenza n. &lt;numero&gt; è già incassata: torna da incassare. Il movimento di Prima Nota già registrato non viene cancellato: va tolto a mano se serve.* | Scadenze: ["Scadenziario Clienti e Fornitori"](../scadenze/scadenziario.md) | Hai premuto **Incassa** su una scadenza chiusa. Per i fornitori: *pagata*, *da pagare*. | **Procedi** solo se vuoi riaprirla. |
| *La soglia quantita' n. &lt;numero&gt; non supera la precedente* | Vendite: [Promozioni Sellout](../vendite/promozioni-sellout.md) | Le soglie non sono in ordine crescente. | Riordinale. |
| *La tabella è usata da uno o più articoli e non può essere eliminata.* | Archivi: [Provvigioni per sconto](../archivi/provvigioni-per-sconto.md) | Ci sono articoli che la usano. | Toglila prima dagli articoli. |
| *L'attivazione e la disattivazione del reso si possono fare solo con la griglia vuota.* | Vendite: [Vendita al banco](../vendite/vendita-al-banco.md) | Ci sono righe in griglia. | Chiudi la vendita o usa un'altra scheda. |
| *La valorizzazione è stata conclusa regolarmente.* | Vendite: [Trasfert e concessionari](../vendite/trasfert-e-concessionari.md) | Lavoro finito. | Nessuna azione. |
| *Le date devono appartenere all'anno di esercizio (&lt;anno&gt;).* | Vendite: [Trasfert e concessionari](../vendite/trasfert-e-concessionari.md) | Date di un altro anno. | Correggile o cambia esercizio. |
| *Le date devono stare dentro l'anno di esercizio &lt;anno&gt;.* | Contabilità: [Statistiche Vendite e Acquisti](../contabilita/statistiche-contabili.md) | Acquisti su conto fuori dall'anno. | Cambia le date. |
| *Le due date devono essere dell'esercizio &lt;anno&gt;.* | Analisi dati: [Venduto](../analisi-dati/venduto.md) | Una data è di un altro anno. | Correggila, o entra nell'esercizio che ti serve. |
| *Le due date devono essere dell'esercizio &lt;anno&gt;.* | Analisi dati: [Venduto Agenti](../analisi-dati/venduto-agenti.md), [Venduto Cliente](../analisi-dati/venduto-cliente.md) | Una data è di un altro anno. | Correggila. |
| *Le due date devono ricadere nello stesso anno!* | Trasferimenti: [Invio Dati 730 Precompilati](../trasferimenti/invio-dati-730.md) | Il periodo è a cavallo di due anni. | Fai due invii. |
| *Le due password non sono uguali.* | Utenti: [Il mio profilo](../utenti/il-mio-profilo.md) | La conferma è diversa. | Riscrivila. |
| *Le fatture trovate non sono ancora state emesse: accendere "Includi Documenti non Stampati" per emetterle e ristamparle.* | Vendite: [Riepiloghi e statistiche](../vendite/riepiloghi-documenti.md) | Fatture solo salvate. | Confermale una per una, oppure accendi la spunta. |
| *Le integrazioni superano il totale del corrispettivo* | Contabilità: [Dettagli Corrispettivi](../contabilita/dettagli-corrispettivi.md) | Avviso in fondo alla schermata. | Controlla gli importi. |
| *L'elaborazione è già in corso: la trovi nell'icona Elaborazioni in alto.* | Utility: [Elaborazioni e avvisi](../utility/elaborazioni-e-avvisi.md) | Hai già lanciato lo stesso lavoro. | Aspetta che finisca. |
| *L'email "&lt;email&gt;" e' il nome utente di un altro: scrivine un'altra.* | Utenti: [Gestione Utenti](../utenti/utenti.md) | Un altro utente entra con quell'indirizzo come nome utente. | Scrivi un'altra email. |
| *Le modifiche non salvate andranno perse. Continuare?* | Utility: [Impostazioni](../utility/impostazioni.md) | Cambi voce senza aver salvato. | **Resta qui** per salvare, **Continua** per lasciar perdere. |
| *Le notifiche di Windows sono bloccate nel browser per questo sito.* | Utility: [Chat](../utility/chat.md) | Le hai rifiutate in passato. | Riattivale nelle impostazioni del browser. |
| *Le opzioni per l' emissione dei documenti con IVA Esclusa e con Sconti IVA Esclusa non possono essere impostate contemporaneamente.* | Archivi: [Ditte](../archivi/ditte.md) | Sono accese entrambe. | Lasciane una. |
| *Le righe da estrarre sono &lt;numero&gt;. Potrebbe volerci parecchio tempo.* | Archivi: [Confronto Differenze Listini](../archivi/confronto-listini.md) | Le differenze sono molte. | **Solo le prime 5000**, **Estraile tutte** o **Annulla**. |
| *Le righe mostrate sono del listino &lt;numero&gt;: rimetta quel listino, oppure prema Carica per leggere i prezzi del nuovo.* | Archivi: [Conferma Listini](../archivi/conferma-listini.md) | Hai cambiato **Listino** dopo **Carica**. | Premi **Carica**: i prezzi scritti e non salvati si perdono. |
| *Le righe usano più di quattro aliquote IVA diverse: un documento ne può contenere al massimo quattro. Dividi la vendita in più documenti.* | Vendite: [Vendita al banco](../vendite/vendita-al-banco.md) | Hai premuto **Documenti** con cinque o più aliquote in riga. | Emetti due documenti, oppure fai lo scontrino. |
| *L’esercizio della data di contabilizzazione risulta chiuso. Vuoi contabilizzare lo stesso?* | Scadenze: [Stampe dello scadenziario](../scadenze/stampe-scadenziario.md) | Esercizio chiuso. | Conferma solo se sei sicuro. |
| *Lettura dello stato non riuscita.* | Utility: [Impostazioni WhatsApp](../utility/whatsapp.md) | Il servizio non risponde. | Riprova con **Aggiorna**; se si ripete, chiama l'assistenza. |
| *Le ubicazioni scritte valgono per il deposito &lt;numero&gt; e non sono ancora salvate. Salvare le modifiche e poi cambiare deposito?* | Archivi: [Modifica Articoli da Griglia](../archivi/articoli-modifica-griglia.md) | Hai cambiato **Deposito** con ubicazioni ancora da salvare. | **Salva e cambia** le registra sul deposito giusto; **Annulla** torna al deposito di prima. |
| *L'IBAN non supera il controllo del carattere di verifica: potrebbe esserci un errore di battitura. Vuoi salvare lo stesso?* | Archivi: [Banche](../archivi/banche.md) | L'IBAN contiene quasi certamente un errore. | Premi **Correggi** e confrontalo con quello della banca. **Salva** lo registra com'è. |
| *L'ID credenziali RENTRI deve essere di 9 caratteri.* | Utenti: [Gestione Utenti](../utenti/utenti.md) | Hai scritto un **ID Credenziali** di lunghezza diversa. | Lascialo vuoto: il campo non viene salvato. |
| *L'importo deve avere lo stesso segno dell'imponibile della fattura.* | Archivi: [Commesse di contabilità analitica](../archivi/commesse.md) | Importo positivo su una nota di credito, o il contrario. | Usa il segno del documento. |
| *L'importo incassato non copre il totale dello scontrino.* | Vendite: [Vendita al banco](../vendite/vendita-al-banco.md) | I pagamenti sono inferiori al totale. | Completa gli importi. |
| *L'importo indicato è superiore al totale delle scadenze!* | Scadenze: [Distinte Incasso e Distinte Pagamento](../scadenze/distinte.md) | Avanza del denaro dopo la distribuzione. | Controlla l'importo. |
| *L'importo supera la parte della fattura ancora da assegnare.* | Archivi: [Commesse di contabilità analitica](../archivi/commesse.md) | La fattura è già in parte assegnata altrove. | Riduci l'importo. |
| *L'importo supera quanto previsto per questa milestone. Collegare lo stesso?* | Archivi: [Commesse di contabilità analitica](../archivi/commesse.md) | Il fatturato supera la percentuale prevista. | **Sì** per collegare lo stesso, **No** per correggere. |
| *L'intervallo di date selezionato non sembra congruo con la data di emissione delle fatture. Vuoi continuare?* | Vendite: [Emissione fatture](../vendite/emissione-fatture.md) | Date insolite. | **Continua** solo se sono giuste. |
| *Liquidazione da inviare non trovata in archivio! Fare la liquidazione periodica.* | Contabilità: [Comunicazione Trimestrale Operaz. IVA](../contabilita/comunicazione-trimestrale-iva.md) | Manca la liquidazione di un mese o del trimestre. | Salvala in [Liquidazione IVA](../contabilita/liquidazione-iva.md). |
| *Listino di vendita non impostato: saranno utilizzati i prezzi di acquisto.* | Vendite: [Vendita al banco](../vendite/vendita-al-banco.md) | La vendita non ha un listino. | Scegli il **Listino**. |
| *Listino inesistente.* | Archivi: [Gestione Listini di Vendita](../archivi/listini-vendita.md) | Il codice non esiste. | Usa la lente. |
| *Livello Importazioni non Valido! Va impostato nella Ditta.* | Trasferimenti: [Ricezione Dati](../trasferimenti/ricezione-dati.md) | Manca il **Livello Importaz.** | Chiedi all'amministratore di indicarlo in **Impostazioni Protette**. |
| *L' opzione per l' emissione dei documenti con IVA Esclusa è valida solo per archivi con IVA inclusa.* | Archivi: [Ditte](../archivi/ditte.md) | In **Impostazioni Protette** c'è **Documenti con IVA Esclusa** senza **Prezzi Ivati**. | Spegni l'opzione. |
| *L' opzione per l' emissione dei documenti con sconti IVA Esclusa è valida solo per archivi con IVA inclusa.* | Archivi: [Ditte](../archivi/ditte.md) | Come sopra, per **Documenti con Sconti IVA Esclusa**. | Spegni l'opzione. |
| *L'ora finale precede quella iniziale.* | Vendite: [Scontrini](../vendite/scontrini.md) | Fascia oraria rovesciata. | Correggi le ore. |
| *L'ora finale precede quella iniziale.* | Moduli di settore: [Documenti Accompagnatori Semplificati](../settori/energy.md) | Orari invertiti | Correggili |
| *L'ordine e' di un altro fornitore.* | Magazzino: [Carico da Ordini](../magazzino/carico-ordini.md) | Ordine e fornitore non corrispondono. | Scegli il fornitore giusto. |
| *L'ordine non e' stato ancora confermato!* | Ordini: [Ordini clienti](../ordini/ordini-clienti.md) | L'ordine è solo salvato. | Stampalo per confermarlo. |
| *Lo scontrino non ha righe da fatturare.* | Vendite: [Scontrini](../vendite/scontrini.md) | Lo scontrino non ha movimenti di vendita. | Emetti la fattura a mano da [Gestione documenti](../vendite/gestione-documenti.md). |
| *Lo scontrino non ha un cliente: non e' possibile emettere la fattura.* | Vendite: [Scontrini](../vendite/scontrini.md) | Manca il cliente. | Indicalo e salva. |
| *Lo scontrino scelto e' gia' un reso.* | Vendite: [Vendita al banco](../vendite/vendita-al-banco.md) | Hai indicato uno scontrino di reso. | Indica quello di vendita. |
| *Lo storico ha già tanti movimenti quanti il magazzino.* | Utility: [Storico Movimenti](../utility/storico-movimenti.md) | Lo storico è già in pari. | Non serve ripetere la copia. |
| *&lt;cosa manca&gt; Completare la scadenza dalla scheda.* | Scadenze: ["Scadenziario Clienti e Fornitori"](../scadenze/scadenziario.md) | La scadenza è incompleta. | Aprila con **Modifica** e completala. |
| *&lt;documento&gt; n. &lt;numero&gt;: Conferma non riuscita* / *&lt;documento&gt; n. &lt;numero&gt;: Annullamento non riuscito* | Vendite: [Scheda del documento](../vendite/documento.md) | L'operazione su un documento che non è più a video non è andata a buon fine. | Riapri quel documento, leggi il motivo nella finestra e ripeti. |
| *&lt;intestatario&gt;: con il tipo movimento &lt;tipo&gt; il committente SSN è obbligatorio.* | Moduli di settore: [Gestione Farmaceutica](../settori/farmaceutica.md) | Riga ferma | Compila il committente nel cliente |
| *&lt;intestatario&gt; non ha il tipo destinatario ministeriale.* / *&lt;intestatario&gt; non ha il codice ministeriale.* | Moduli di settore: [Gestione Farmaceutica](../settori/farmaceutica.md) | Riga ferma | Compilali nel cliente, nel fornitore o nella destinazione |
| *&lt;nome&gt; dovrà inquadrare un nuovo codice QR al prossimo accesso. Continuare?* | Utenti: [Gestione Utenti](../utenti/utenti.md) | Conferma di **Azzera due fattori**. | **Azzera** o **Annulla**. |
| *&lt;nome&gt;: Formato File non Valido! (atteso plu3NN.tot)* | Casse e bilance: [Bilance](../casse/bilance.md) | Il file OMEGA ha un altro nome. | Scegli il file `plu3NN.tot`. |
| *&lt;nome&gt; non ha numeri di cellulare.* | Utility: [Email e SMS](../utility/email-e-sms.md) | La voce della rubrica ha solo numeri fissi. | Aggiungi il cellulare nella [rubrica](../archivi/rubrica.md). |
| *&lt;nome&gt; è già nell'elenco.* | Utility: [Impostazioni](../utility/impostazioni.md) | La stampante c'è già. | Non serve aggiungerla. |
| *&lt;nome&gt; è impostata in &lt;numero&gt; campi, che torneranno alla stampante predefinita. Continuare?* | Utility: [Impostazioni](../utility/impostazioni.md) | Togli una stampante in uso. | **Togli** per confermare. |
| *&lt;numero&gt; bollini verranno cancellati e non si potranno recuperare. Procedere?* | Archivi: [Bollini](../archivi/bollini.md) | Seconda domanda. | Premi **Azzera** solo se sei certo. |
| *&lt;numero&gt; clienti hanno già ricevuto oggi un invio. Inviare di nuovo anche a loro?* | Scadenze: ["Calcolo e Invio Estratti Conto"](../scadenze/estratti-conto.md) | Doppio invio nella stessa giornata. | **No** li salta, **Sì** invia di nuovo, **Annulla** non invia niente. |
| *&lt;numero&gt; documenti non ancora contabilizzati: non archiviati.* | Contabilità: [Fatture Elettroniche Attive](../contabilita/fatture-elettroniche-attive.md) | Si archiviano solo i documenti contabilizzati. | Contabilizzali prima. |
| *&lt;numero&gt; documenti non ancora contabilizzati o caricati: non archiviati.* | Contabilità: [Fatture Elettroniche Passive](../contabilita/fatture-elettroniche-passive.md) | Si archiviano solo i documenti lavorati. | Contabilizzali prima. |
| *&lt;numero&gt; documenti riemessi, &lt;numero&gt; non riemessi. L'elenco è a video.* | Utility: [Ricalcolo](../utility/ricalcolo.md) | Alcuni documenti hanno un errore. | Correggi quelli in **Documenti da controllare** e ripeti. |
| *&lt;numero&gt; record saltati perché senza descrizione.* | Archivi: [Rubrica](../archivi/rubrica.md) | Alcune schede non hanno il nome. | Completa la ragione sociale nell'archivio di partenza. |
| *&lt;numero&gt; scontrini rinumerati, &lt;numero&gt; no. L'elenco è a video.* | Utility: [Rinumerazione Scontrini](../utility/rinumerazione-scontrini.md) | Alcuni scontrini hanno un errore. | Leggi il motivo in **Non rinumerati**. |
| *&lt;numero&gt; variazioni apportate, &lt;numero&gt; non sono state apportate.* | Archivi: [Apporta Variazioni](../archivi/apporta-variazioni.md) | Alcune sono state rifiutate. | Leggi il motivo in **Variazioni non apportate**. |
| *&lt;numero&gt; variazioni di listino cancellate.* | Archivi: [Cancellazione Variazioni Listini](../archivi/cancella-variazioni.md) | L'operazione è riuscita. | Niente. |
| *&lt;voce&gt;: indicare il conto.* / *&lt;voce&gt;: indicare il sottoconto.* | Vendite: [Contabilizza e controllo](../vendite/contabilizza.md) | Imputazione incompleta. | Completa la riga. |
| *L'utente non ha credenziali associate.* | RENTRI: [Gestione FIR Digitale](../rentri/fir-digitale.md) | In **FIRMA CON CREDENZIALI** hai premuto **Firma** senza scegliere la persona | Sceglila. Se l'elenco è vuoto, sul portale RENTRI non ci sono credenziali valide per la tua azienda |
| *Manca Causale Magazzino* / *Manca Causale Contabile* | Vendite: [Scheda del documento](../vendite/documento.md) | Causale vuota. | Indicala in **Generale**. |
| *Manca Codice Struttura! Deve essere omesso solo dai professionisti. Vuoi continuare?* | Trasferimenti: [Invio Dati 730 Precompilati](../trasferimenti/invio-dati-730.md) | Nella configurazione non c'è il codice della struttura. | **Continua** se sei un professionista; altrimenti **Annulla** e chiedi all'assistenza. |
| *Manca il codice del cliente: scrivi un numero maggiore di zero.* | Archivi: [Gestione Clienti](../archivi/clienti.md) | Il **Codice** è vuoto o zero. | Scrivi un codice. |
| *Manca il codice del fornitore: scrivi un numero maggiore di zero.* | Archivi: [Gestione Fornitori](../archivi/fornitori.md) | Il **Codice** è vuoto o zero. | Scrivi un codice. |
| *MANCA IL CODICE FISCALE* / *CODICE FISCALE NON VALIDO* | Contabilità: [Elenco Clienti e Fornitori](../contabilita/elenco-clienti-fornitori.md) | Dato assente o errato. | Correggi l'anagrafica. |
| *Manca il Giro Agente* | Vendite: [Scheda del documento](../vendite/documento.md) | Ordine ricorrente senza giro. | Indica il **Giro Agente**. |
| *Manca Intestatario Documento* | Vendite: [Scheda del documento](../vendite/documento.md) | Nessun intestatario. | Scegli cliente o fornitore. |
| *Manca la categoria rubrica &lt;numero&gt; (&lt;nome&gt;): va creata in Archivi &gt; Altre Tabelle &gt; Categorie Rubrica prima di importare.* | Archivi: [Rubrica](../archivi/rubrica.md) | Per l'importazione serve quella categoria. | Creala con il numero indicato e ripeti. |
| *Manca la causale di magazzino «Vendite Senza Documenti»: va impostata nella scheda della ditta, Parametri Magazzino.* | Casse e bilance: [Bilance](../casse/bilance.md) | La ditta non ha la causale per scaricare le vendite. | Impostala nella scheda della [ditta](../archivi/ditte.md) e ripeti la ricezione. |
| *Manca la data di scadenza della rata &lt;numero&gt;.* | Contabilità: [Gestione Prima Nota](../contabilita/prima-nota.md) | Rata senza data. | Inserisci la data. |
| *Manca la ragione sociale (o il cognome) del cliente.* | Archivi: [Gestione Clienti](../archivi/clienti.md) | **Rag. Sociale 1 / Cognome** è vuoto. | Compila il campo. |
| *Manca la ragione sociale (o il cognome) del fornitore.* | Archivi: [Gestione Fornitori](../archivi/fornitori.md) | **Rag. Sociale 1 / Cognome** è vuoto. | Compila il campo. |
| *Manca l'email: scrivila nel tab Generale e salva.* / *Prima abilita l'accesso web nel tab Generale e salva.* | Utenti: [Gestione Utenti](../utenti/utenti.md) | Non si può mandare la password. | Completa la scheda e riprova. |
| *Manca l'utente del Sistema Tessera Sanitaria: contattare l'assistenza.* (o *l'indirizzo*, *la password*, *il pincode*) | Trasferimenti: [Invio Dati 730 Precompilati](../trasferimenti/invio-dati-730.md) | Manca una credenziale per l'invio. | Chiedi all'assistenza. |
| *Mancano i dati del titolare/legale rappresentante!* | Archivi: [Gestione Clienti](../archivi/clienti.md) | Serve per il modulo di fidejussione. | Inseriscilo nella linguetta **Titolare/Rappr. Legale**. |
| *Mancano la partita IVA e il codice Fiscale* / *Manca la partita IVA* / *Partita IVA non valida* / *Codice Fiscale non valido* / *Codice Nazione non valido* / *Manca la provincia* (colonna **Stato**) | Contabilità: [Spesometro](../contabilita/spesometro.md) | Anagrafica incompleta. | Correggi il cliente o il fornitore. |
| *Mancano le causali di produzione nelle impostazioni della ditta.* | Magazzino: [Avanzamento Produzione](../magazzino/produzione.md) | Una o più causali non sono impostate. | Completa la scheda della [ditta](../archivi/ditte.md). |
| *Manca Numero documento* / *Data documento non valida* / *Data Registrazione non valida* | Contabilità: [Spesometro](../contabilita/spesometro.md) | Registrazione incompleta. | Correggi la registrazione. |
| *Manca Numero scontrino Fiscale!* | Trasferimenti: [Invio Dati 730 Precompilati](../trasferimenti/invio-dati-730.md) | Un documento non riporta lo scontrino. | Completa il documento indicato. |
| *MANCA PARTITA IVA* / *PARTITA IVA NON VALIDA* | Contabilità: [Elenco Clienti e Fornitori](../contabilita/elenco-clienti-fornitori.md) | Dato assente o errato. | Correggi l'anagrafica. |
| *Marcati cancellati: &lt;numero&gt; - rimossi: &lt;numero&gt; - non rimovibili: &lt;numero&gt;.* | Archivi: [Cancellazione Articoli](../archivi/articoli-cancellazione.md) | È l'esito. | Per i non rimovibili leggi il motivo nell'elenco. |
| *Mastro clienti non impostato nei parametri della ditta* / *Mastro fornitori non impostato nei parametri della ditta* | Archivi: [Piano dei conti](../archivi/piano-dei-conti.md) | Manca il mastro in [Ditte](../archivi/ditte.md). | Indicalo nella scheda **Generale**. |
| *Mastro e conto della Cassa non impostati nei Parametri Contabili della ditta.* (o *delle Banche*) | Scadenze: [Distinte Incasso e Distinte Pagamento](../scadenze/distinte.md) | Conti mancanti. | Completali nella ditta. |
| *Messaggio non inviato. Riprova.* | Utility: [Chat](../utility/chat.md) | La rete non ha risposto. | Premi di nuovo **Invia**. |
| *Mettere tutti i &lt;numero&gt; articoli in assortimento sul deposito &lt;deposito&gt;?* | Archivi: [Assortimento Depositi](../archivi/articoli-assortimento.md) | Hai cliccato il nome del deposito. | Conferma. |
| *Nel documento ci sono troppe aliquote Iva.* | Vendite: [Pos TouchScreen](../vendite/pos-touchscreen.md) | Hai scelto **Doc.** con più di quattro aliquote IVA in riga. | Dividi la vendita in due documenti. |
| *Nel documento sono presenti &lt;numero&gt; righi senza prezzo. Vuoi continuare?* | Ordini: [Ordini clienti](../ordini/ordini-clienti.md) | Mancano dei prezzi. | Rinuncia e completa l'ordine. |
| *Nel file non ci sono righe con un articolo e una quantità.* | Utility: [Stampa Etichette](../utility/stampa-etichette.md) | Il file è vuoto o non è quello giusto. | Rifai il file da Carico Merci. |
| *Nel foglio non c'e' nessuna cella "TOTALE": non si sa quale colonna sommare.* | Scadenze: ["Cruscotto Scadenze"](../scadenze/cruscotto-scadenze.md) | Foglio senza la cella **TOTALE**. | Aggiungila sopra gli importi. |
| *Nell'anno &lt;anno&gt; non ci sono movimenti di magazzino.* | Utility: [Ricalcolo](../utility/ricalcolo.md) | L'anno è vuoto. | Controlla l'esercizio aperto. |
| *Nell'archivio ci sono già degli articoli. Cambiando «Prezzi Ivati» i prezzi già registrati (articoli, listini e movimenti) non vengono convertiti, e l'archivio avrebbe prezzi in due modalità diverse. Confermi la modifica?* | Archivi: [Ditte](../archivi/ditte.md) | Cambi il significato dei prezzi con articoli già inseriti. | Premi **Annulla**, salvo indicazione dell'assistenza. |
| *Nello storico non ci sono movimenti degli ultimi dieci anni: non c'è niente da confrontare.* | Analisi dati: [Grafici Pluriennali](../analisi-dati/grafici-pluriennali.md) | Non ci sono dati da disegnare. | Il grafico si potrà usare quando ci saranno movimenti. |
| *Nello storico non ci sono movimenti del &lt;anno&gt;.* | Utility: [Storico Movimenti](../utility/storico-movimenti.md) | L'anno non è nello storico. | Non c'è nulla da togliere. |
| *Nel &lt;anno&gt; non ci sono movimenti di magazzino da copiare.* | Utility: [Storico Movimenti](../utility/storico-movimenti.md) | L'anno è vuoto. | Controlla l'esercizio aperto. |
| *Nel mese scelto ci sono dati mancanti:* … *Vuoi creare lo stesso i file?* | Moduli di settore: [Gestione Farmaceutica](../settori/farmaceutica.md) | Mancano Codice Minsan, CAP o fornitore; ne vengono elencati al massimo venti | **No** per completarli; **Sì** per creare i file così. Le righe senza fornitore restano fuori |
| *Nel mese scelto non ci sono DDT trasfert né resi da cliente.* / *Nel mese scelto non ci sono DDT trasfert né resi da cliente per questo fornitore.* | Moduli di settore: [Gestione Farmaceutica](../settori/farmaceutica.md) | Niente da riportare | Controlla mese e fornitore |
| *Nel periodo indicato non ci sono scontrini con bollini.* | Archivi: [Bollini](../archivi/bollini.md) | Il ricalcolo non trova nulla. | Controlla il periodo. |
| *Nel periodo non ci sono acquisti di beni destinati alla rivendita: impossibile calcolare il coefficiente di ventilazione.* | Contabilità: [Ventilazione Corrispettivi](../contabilita/ventilazione-corrispettivi.md) | Mancano gli acquisti. | Controlla le registrazioni e le causali. |
| *Nel periodo non c'è niente da mandare al Ministero.* | Moduli di settore: [Gestione Farmaceutica](../settori/farmaceutica.md) | È tutto già comunicato | Niente |
| *Nel periodo scelto non ci sono documenti trasfert o centro servizi da valorizzare.* | Vendite: [Trasfert e concessionari](../vendite/trasfert-e-concessionari.md) | Nessun documento adatto. | Controlla il **Tipo Vendita** dei DDT. |
| *Nel registro &lt;registro&gt; non ci sono fatture dell'anno &lt;anno&gt;: non c'e' niente da contabilizzare.* | Vendite: [Contabilizza e controllo](../vendite/contabilizza.md) | Registro senza documenti. | Cambia registro. |
| *Nessuna causale contabile d'acquisto impostata.* | Contabilità: [Fatture Elettroniche Passive](../contabilita/fatture-elettroniche-passive.md) | Manca una causale proposta. | Scegli la causale. |
| *Nessuna causale contabile di vendita impostata.* | Contabilità: [Fatture Elettroniche Attive](../contabilita/fatture-elettroniche-attive.md) | Manca la causale. | Scegli la causale. |
| *Nessun acquisto dell'articolo in questo deposito.* | Archivi: [Prezzi e fornitori dell'articolo](../archivi/articolo-prezzi.md) | Non ci sono acquisti da mostrare. | Niente. |
| *Nessuna destinazione per questo cliente* | Archivi: [Le altre linguette del cliente](../archivi/cliente-linguette.md) | Non ci sono ancora indirizzi di consegna. | Premi **Aggiungi** se te ne serve uno. |
| *Nessuna distinta da confermare per questo agente.* | Scadenze: ["Incassi degli agenti"](../scadenze/incassi-agente.md) | Tutto già confermato. | Nessuna azione. |
| *Nessuna distinta di incasso e' stata selezionata!* | Scadenze: ["Incassi degli agenti"](../scadenze/incassi-agente.md) | Nessuna spunta. | Spunta le distinte. |
| *Nessuna distinta di produzione in archivio: non c'è niente di cui calcolare il fabbisogno.* | Magazzino: [Fabbisogno di Produzione](../magazzino/fabbisogno-produzione.md) | Non esistono distinte. | Creane una. |
| *Nessuna distinta importata: erano tutte gia’ presenti in archivio o sono state scartate.* | Scadenze: ["Incassi degli agenti"](../scadenze/incassi-agente.md) | Distinte già ricevute o non valide. | Leggi la colonna **Motivo**. |
| *Nessuna fattura contabilizzata.* | Vendite: [Contabilizza e controllo](../vendite/contabilizza.md) | Niente da registrare. | Controlla periodo e stato dei documenti. |
| *Nessuna fattura da ristampare con questi filtri.* | Vendite: [Riepiloghi e statistiche](../vendite/riepiloghi-documenti.md) | Nessuna fattura trovata. | Allarga i filtri. |
| *Nessuna fattura emessa.* | Vendite: [Fatture ricorrenti](../vendite/fatture-ricorrenti.md) | Nessun canone da fatturare. | Leggi le segnalazioni. |
| *Nessuna fattura selezionata.* | Vendite: [Cruscotto fatture elettroniche](../vendite/cruscotto-fatture.md) | Nessuna spunta. | Seleziona le fatture. |
| *Nessuna fattura trasmessa nel periodo indicato.* | Vendite: [Cruscotto fatture elettroniche](../vendite/cruscotto-fatture.md) | Niente da mostrare. | Cambia periodo o stato. |
| *Nessun agente ha lasciato distinte sul server FTP.* | Scadenze: ["Incassi degli agenti"](../scadenze/incassi-agente.md) | Niente da ricevere. | Controlla che l'agente abbia inviato gli incassi. |
| *Nessun agente ha lasciato documenti sul server FTP.* | Vendite: [Ricezione fatture e DDT](../vendite/ricezione-documenti.md) | Niente da ricevere. | Verifica che l'agente abbia trasmesso. |
| *Nessun agente ha lasciato documenti sul server FTP.* | Ordini: [Ordini clienti](../ordini/ordini-clienti.md) | Non c'è niente da ricevere. | Riprova dopo l'invio dell'agente. |
| *Nessun agente è abilitato a Facile Mobile: contattare l'assistenza.* | Trasferimenti: [Generazione Dati](../trasferimenti/generazione-dati.md) | Nessun agente può ricevere i dati. | Chiedi all'assistenza di abilitarli. |
| *Nessun aggiornamento Rilevato...* | Trasferimenti: [Ricezione Dati](../trasferimenti/ricezione-dati.md) | Non ci sono listini nuovi. | Nessuna azione. |
| *Nessuna lettura nel file. Il formato scelto si aspetta un file tipo "&lt;file&gt;".* | Magazzino: [Carico da Ordini](../magazzino/carico-ordini.md) | File vuoto o di un altro lettore. | Controlla lettore e file. |
| *Nessuna lettura nel file. Per questo lettore il file e' di solito "&lt;file&gt;".* | Magazzino: [Carico Merci](../magazzino/carico-merci.md) | Il file è vuoto o è di un altro lettore. | Controlla modello e file. |
| *Nessuna matricola attiva per l'articolo.* | Inventario: [Letture Inventario](../inventario/letture.md) | In archivio non ci sono matricole di quell'articolo. | Scrivi la matricola a mano o controlla l'articolo. |
| *Nessuna provvigione nel periodo.* | Archivi: [Agenti](../archivi/agenti.md) | Nessun documento con provvigioni. | Cambia **Periodo**. |
| *Nessuna quantità di prodotto inserita !* | Magazzino: [Fabbisogno di Produzione](../magazzino/fabbisogno-produzione.md) | La colonna **Q.tà da Produrre** è vuota. | Scrivi almeno una quantità. |
| *Nessuna regola impostata: usa «Nuova».* | Archivi: [Calcolo Scorta Ottimale](../archivi/articoli-scorta-ottimale.md) | L'elenco è vuoto. | Crea la prima regola. |
| *Nessuna RI.BA. corrisponde ai filtri: il file non è stato generato.* | Scadenze: [Stampe dello scadenziario](../scadenze/stampe-scadenziario.md) | Nessuna ricevuta. | Controlla i filtri. |
| *Nessuna ricevuta trovata* | RENTRI: [Gestione Movimenti](../rentri/registro-movimenti.md) | Per quel movimento non c'è una ricevuta | Premi **Scarica Esiti** e riprova |
| *Nessuna ricevuta trovata* | RENTRI: [Invio Massivo Rentri](../rentri/invio-massivo.md) | La ricevuta non è disponibile | Riprova dopo aver letto l'esito |
| *Nessuna riga con un articolo in archivio.* | Archivi: [Gestione Listini Fornitori](../archivi/listini-fornitori.md) | La spunta nasconde tutto. | Spegni **Solo Articoli esistenti in archivio**. |
| *Nessuna riga corrisponde al testo cercato.* | Archivi: [Assortimento Depositi](../archivi/articoli-assortimento.md) | **Trova** non ha risultati. | Cambia testo. |
| *Nessuna riga da importare sotto l'intestazione.* | Archivi: [Gestione Listini di Vendita](../archivi/listini-vendita.md) | C'è solo l'intestazione. | Aggiungi le righe. |
| *Nessuna riga da stampare.* | Utility: [Stampa Etichette](../utility/stampa-etichette.md) | L'elenco è vuoto o tutte le quantità sono a zero. | Ricarica l'elenco o correggi le quantità. |
| *Nessuna riga di listino è stata variata nel periodo indicato.* | Archivi: [Variazioni Listini](../archivi/variazioni-listini.md) | Nessun prezzo è cambiato. | Allarga le date. |
| *Nessuna riga selezionata.* | Archivi: [Gestione Compleanni](../archivi/compleanni.md) | Nessuna spunta. | Seleziona almeno un cliente. |
| *Nessuna riga selezionata.* | Archivi: [Gestione Panieri](../archivi/panieri.md) | **Togli** senza selezione. | Clicca le righe. |
| *Nessuna riga selezionata.* | Archivi: [Liste di Mailing](../archivi/liste-di-mailing.md) | Il comando lavora sui clienti con la spunta. | Metti la spunta o premi **Selez.** |
| *Nessuna riga selezionata!* | Casse e bilance: [Gestione e Stampa Frontalini](../casse/frontalini.md) | Hai premuto un comando senza selezionare righe. | Seleziona le righe. |
| *Nessuna riga selezionata per la stampa!* | Casse e bilance: [Gestione e Stampa Frontalini](../casse/frontalini.md) | Come sopra, per la stampa. | Seleziona le righe. |
| *Nessuna riga spuntata da allineare.* | Archivi: [Confronto Differenze Listini](../archivi/confronto-listini.md) | Nessuna spunta. | Spunta le righe. |
| *Nessuna risposta da FacileWebApiService! Verificare che il servizio sia in esecuzione.* | Utility: [Impostazioni](../utility/impostazioni.md) | Il servizio è fermo o la rete non funziona. | Controlla la rete, poi chiama l'assistenza. |
| *Nessun articolo da etichettare (articoli con "Non stampare etichette").* | Casse e bilance: [Gestione e Stampa Frontalini](../casse/frontalini.md) | Gli articoli scelti sono esclusi dalle etichette. | Togli il segno nella scheda dell'articolo. |
| *Nessun articolo da trasferire alle bilance.* | Casse e bilance: [Bilance](../casse/bilance.md) | Nessun articolo ha PLU e bancone validi. | Compila **Num. PLU** e **Bancone** nella scheda dell'articolo. |
| *Nessun articolo del filtro ha esistenza nel deposito.* | Utility: [Stampa Etichette](../utility/stampa-etichette.md) | Nessuna giacenza positiva. | Cambia deposito o allarga il filtro. |
| *Nessun articolo del filtro ha una riga sul listino &lt;listino&gt;: non c'è niente da variare.* | Archivi: [Variazione Sconti](../archivi/varia-sconti.md) | Gli articoli non hanno un prezzo su quel listino. | Crea prima i prezzi con [Varia Listini](../archivi/varia-listini.md). |
| *Nessun articolo del filtro ha una riga sul listino &lt;numero&gt;: non c'è niente da variare.* | Archivi: [Variazione Provvigioni](../archivi/varia-provvigioni.md) | Il filtro è troppo stretto o gli articoli non hanno prezzo su quel listino. | Cambia filtro o listino. |
| *Nessun articolo e' collegato a tutte le tassonomie spuntate.* | Archivi: [Tassonomie](../archivi/tassonomie.md) | Nessun articolo sta in tutte le voci. | Togli qualche spunta. |
| *Nessun articolo ha il flag variazioni acceso.* | Casse e bilance: [Flag Variazioni Articoli](../casse/flag-variazioni-articoli.md) | Non ci sono articoli in attesa. | Nessuna azione. |
| *Nessun articolo in griglia: usare "Seleziona articoli".* | Archivi: [Assortimento Depositi](../archivi/articoli-assortimento.md) | La tabella è vuota. | Scegli gli articoli. |
| *Nessun articolo nuovo da aggiungere con questi criteri.* | Archivi: [Gestione Panieri](../archivi/panieri.md) | Il filtro non trova articoli nuovi. | Cambia criteri. |
| *Nessun articolo selezionato.* | Archivi: [Impostazioni Dati Web](../archivi/articoli-dati-web.md) | L'elenco è vuoto. | Cambia filtro. |
| *Nessun articolo soddisfa i criteri impostati.* | Archivi: [Cancellazione Articoli](../archivi/articoli-cancellazione.md), [Esportazioni su Excel](../archivi/articoli-esportazioni-excel.md) | I filtri sono troppo stretti. | Allargali. |
| *Nessun articolo soddisfa il filtro.* | Archivi: [Analisi Listino da Vendite/Esistenza](../archivi/analisi-listino.md) | La selezione è troppo stretta. | Allargala. |
| *Nessun articolo soddisfa il filtro.* | Archivi: [Gestione Listini di Vendita](../archivi/listini-vendita.md) | Il filtro è troppo stretto. | Allargalo. |
| *Nessun articolo soddisfa il filtro.* | Archivi: [Modifica Articoli da Griglia](../archivi/articoli-modifica-griglia.md) | I filtri sono troppo stretti. | Allargali. |
| *Nessun articolo venduto dal punto vendita nel periodo indicato.* | Ordini: [Generazione ordini](../ordini/generazione-ordini.md) | Nessuna vendita. | Allarga il periodo. |
| *Nessuna Scadenza Selezionata!* | Scadenze: [Distinte Incasso e Distinte Pagamento](../scadenze/distinte.md) | Nessun importo sulle righe. | Spunta le scadenze. |
| *Nessuna schermata corrisponde alla ricerca.* | Utenti: [Permessi](../utenti/permessi.md) | La ricerca non trova nulla. | Cambia testo. |
| *Nessuna schermata in archivio.* | Utenti: [Permessi](../utenti/permessi.md) | L'elenco delle schermate è vuoto. | Contatta l'assistenza. |
| *Nessuna sezione contabile da mostrare.* | Archivi: [Piano dei conti](../archivi/piano-dei-conti.md) | Non ci sono sezioni. | Creale in [Sezioni](../archivi/sezioni.md). |
| *Nessuna sezione da esportare per il periodo.* | Contabilità: [Liquidazione IVA](../contabilita/liquidazione-iva.md) | Non ci sono dati. | Controlla periodo e registrazioni. |
| *Nessuna variazione da esportare nel periodo.* | Trasferimenti: [Generazione Dati](../trasferimenti/generazione-dati.md) | Non è cambiato nulla. | Se ti aspettavi dei dati, allarga il **Tipo Esportazione**. |
| *Nessuna variazione di listino in attesa a questa data.* | Archivi: [Apporta Variazioni](../archivi/apporta-variazioni.md) | Non c'è niente da applicare. | Controlla la data. |
| *Nessuna vendita nell'esercizio &lt;anno&gt;.* | Analisi dati: [Analisi Vendite](../analisi-dati/analisi-vendite.md) | L'analisi multidimensionale non trova vendite. | Controlla di essere nell'esercizio giusto. |
| *Nessun carico con lotto nel periodo.* | Analisi dati: [Analisi Vendite](../analisi-dati/analisi-vendite.md) | Non ci sono carichi con lotto. | Allarga il periodo o cambia deposito. |
| *Nessun carico selezionato.* | Magazzino: [Controllo Merci in Entrata](../magazzino/controllo-merci.md) | Non hai spuntato carichi. | Spuntane almeno uno. |
| *Nessun cliente con tessera fidelity da trasferire.* | Casse e bilance: [Casse](../casse/casse.md) | Nessun cliente ha la tessera. | Assegna la tessera nella scheda del [cliente](../archivi/clienti.md). |
| *Nessun cliente da esportare.* | Archivi: [Gestione Clienti](../archivi/clienti.md) | La ricerca o il filtro non trovano clienti. | Allarga la ricerca. |
| *Nessun cliente in archivio con questa partita IVA o codice fiscale.* | Contabilità: [Fatture Elettroniche Attive](../contabilita/fatture-elettroniche-attive.md) | Cliente nuovo. | **Crea dai dati della fattura** o sceglilo a mano. |
| *Nessun codice iva in archivio per l'aliquota &lt;aliquota&gt; con natura &lt;natura&gt;.* | Contabilità: [Fatture Elettroniche Passive](../contabilita/fatture-elettroniche-passive.md) | Manca il codice IVA. | Crealo in [Aliquote IVA](../archivi/aliquote-iva.md). |
| *Nessun contratto: creane uno nella linguetta Contratti prima di gestire il piano di fatturazione.* | Archivi: [Commesse di contabilità analitica](../archivi/commesse.md) | La commessa non ha contratti. | Aggiungine uno. |
| *Nessun dato da esportare.* | Contabilità: [Elenco Clienti e Fornitori](../contabilita/elenco-clienti-fornitori.md) | Elenco vuoto. | Controlla l'anno della ditta. |
| *Nessun dato da esportare con i filtri indicati.* | Archivi: [Stampe clienti](../archivi/stampe-clienti.md) | Nessun cliente nell'elenco IVA. | Allarga i filtri. |
| *Nessun dato da esportare con i filtri indicati.* | Archivi: [Stampe fornitori](../archivi/stampe-fornitori.md) | Nessun fornitore nell'elenco IVA. | Allarga i filtri. |
| *Nessun documento con questi criteri.* | Vendite: [Emissione fatture](../vendite/emissione-fatture.md) | Niente da fatturare. | Controlla periodo, registri e stato dei documenti. |
| *Nessun documento con questi criteri.* | Ordini: [Ordini clienti](../ordini/ordini-clienti.md) | Nessun ordine stampato nel periodo. | Allarga il periodo. |
| *Nessun documento da esportare con i filtri scelti.* | Trasferimenti: [Esportazione Documenti](../trasferimenti/esportazione-documenti.md) | Non ci sono documenti nel periodo, oppure sono ancora da emettere. | Controlla periodo, cliente o fornitore e lo stato dei documenti. |
| *Nessun documento da selezionare!* | Vendite: [Invio massivo fatture elettroniche](../vendite/invio-massivo-fatture.md) | Elenco vuoto. | Cambia periodo. |
| *Nessun documento di tipo "&lt;tipo&gt;" per questo articolo nel periodo indicato.* | Archivi: [Magazzino, documenti e contenuti dell'articolo](../archivi/articolo-linguette.md) | Non ci sono documenti di quel tipo. | Cambia tipo o allarga le date. |
| *Nessun documento gia' contabilizzato da selezionare.* | Contabilità: [Fatture Elettroniche Attive](../contabilita/fatture-elettroniche-attive.md) | Niente di lavorato. | Contabilizza prima i documenti. |
| *Nessun documento gia' contabilizzato o caricato da selezionare.* | Contabilità: [Fatture Elettroniche Passive](../contabilita/fatture-elettroniche-passive.md) | Niente di lavorato. | Contabilizza prima i documenti. |
| *Nessun documento maturato nel periodo.* | Archivi: [Agenti](../archivi/agenti.md) | Nessun incasso con provvigione. | Cambia **Periodo**. |
| *Nessun documento nel periodo indicato.* | Archivi: [Conferma Listini](../archivi/conferma-listini.md) | Il periodo o lo stato escludono tutto. | Allarga le date. |
| *Nessun documento nel periodo indicato.* | Magazzino: [Controllo Merci in Entrata](../magazzino/controllo-merci.md) | I filtri non trovano nulla. | Allarga periodo o tipo. |
| *Nessun documento selezionato.* | Contabilità: [Fatture Elettroniche Passive](../contabilita/fatture-elettroniche-passive.md) | **Archivia** o esportazione senza selezione. | Spunta i documenti. |
| *Nessun documento è spuntato: la stampa comprenderà tutte le righe non ancora evase dell'esercizio. Procedere?* | Vendite: [Liste di prelievo](../vendite/liste-di-prelievo.md) | Non hai spuntato niente. | **Stampa tutto** solo se vuoi davvero tutto l'anno; altrimenti **Annulla**. |
| *Nessun effetto corrisponde ai filtri: non è stato scritto nessun movimento.* | Scadenze: [Stampe dello scadenziario](../scadenze/stampe-scadenziario.md) | Niente da contabilizzare. | Controlla i filtri. |
| *Nessun errore riscontrato: tutti i &lt;numero&gt; documenti contabilizzati hanno la loro registrazione, con i totali che coincidono.* | Vendite: [Contabilizza e controllo](../vendite/contabilizza.md) | Il controllo è a posto. | Nessuna azione. |
| *Nessun evento da rielaborare.* | Utility: [Impostazioni WhatsApp](../utility/whatsapp.md) | Non ci sono errori. | Non serve fare nulla. |
| *Nessun File da Elaborare!* | Casse e bilance: [Casse](../casse/casse.md) | Il file scelto non è fra quelli attesi. | Controlla nome e tipo del file nella nota in basso. |
| *Nessun formato di stampa disponibile!* | Casse e bilance: [Gestione e Stampa Frontalini](../casse/frontalini.md) | Non ci sono modelli di etichetta installati. | Chiedi all'assistenza. |
| *Nessun fornitore in archivio con questa partita IVA o codice fiscale.* | Contabilità: [Fatture Elettroniche Passive](../contabilita/fatture-elettroniche-passive.md) | Fornitore nuovo. | **Crea dai dati della fattura** o sceglilo a mano. |
| *Nessun frontalino nel periodo: usa Acquisisci o Aggiungi.* | Casse e bilance: [Gestione e Stampa Frontalini](../casse/frontalini.md) | L'elenco è vuoto. | Aggiungi gli articoli, o allarga il periodo. |
| *Nessun indirizzo trovato.* | Utility: [Email e SMS](../utility/email-e-sms.md) | L'elenco non ha email per quella ricerca. | Cerca un altro nome o scrivi l'indirizzo a mano. |
| *Nessun invio registrato per questo cliente.* | Scadenze: ["Calcolo e Invio Estratti Conto"](../scadenze/estratti-conto.md) | Nessun invio precedente. | Nessuna azione. |
| *Nessun listino impostato sulla ditta* | Archivi: [Caricamento Prezzi](../archivi/articoli-caricamento-prezzi.md) | Manca il listino predefinito. | Impostalo in [Ditte](../archivi/ditte.md). |
| *Nessun lotto aperto con questi criteri.* | Archivi: [Chiusura Lotti](../archivi/articoli-chiusura-lotti.md) | Nessun lotto trovato. | Allarga i criteri. |
| *Nessun lotto chiuso in questa data.* | Archivi: [Chiusura Lotti](../archivi/articoli-chiusura-lotti.md) | Non ci sono lotti da riaprire. | Cambia data. |
| *Nessun lotto selezionato.* | Archivi: [Chiusura Lotti](../archivi/articoli-chiusura-lotti.md) | Nessuna spunta. | Spunta almeno un lotto. |
| *Nessun luogo di carico per questo cliente* | Archivi: [Le altre linguette del cliente](../archivi/cliente-linguette.md) | Non ci sono ancora luoghi di carico. | Premi **Aggiungi** se te ne serve uno. |
| Nessun messaggio, il cursore torna su un campo | Moduli di settore: [Gruppi Taglie](../settori/taglie.md), [Vuoti](../settori/vuoti.md) | Manca il **Codice** o la **Descrizione** | Compila il campo |
| Nessun messaggio, il cursore torna su un campo | Moduli di settore: [Tabelle CRM](../settori/crm.md) | Manca il **Codice** o la **Descrizione**, oppure marchio o tipo non esistono | Compila il campo |
| *Nessun movimento da esportare.* | Contabilità: [Gestione Prima Nota](../contabilita/prima-nota.md) | I filtri non trovano registrazioni. | Allarga i filtri. |
| *Nessun movimento da esportare con i filtri indicati.* | Archivi: [Stampe clienti](../archivi/stampe-clienti.md), [Stampe fornitori](../archivi/stampe-fornitori.md) | Nessuna scheda contabile nel periodo. | Allarga il periodo o i filtri. |
| *Nessun movimento da esportare con i filtri scelti.* | Contabilità: [Esportazione Movimenti](../contabilita/esportazione-movimenti.md) | Periodo vuoto o già esportato. | Controlla i filtri. |
| *Nessun movimento da importare: guardare le righe scartate.* | Magazzino: [Importa Movimenti da Excel](../magazzino/importa-movimenti.md) | Tutte le righe hanno un errore. | Leggi i motivi nella tabella. |
| *Nessun movimento di sostanze zuccherine nel periodo indicato.* | Magazzino: [Stampa Registro Sostanze Zuccherine](../magazzino/registro-zuccheri.md) | Nessun articolo contrassegnato ha movimenti. | Controlla periodo e articoli. |
| *Nessun movimento nel periodo indicato.* | Contabilità: [Scheda Conto](../contabilita/scheda-conto.md), [Scheda Fornitore](../contabilita/scheda-fornitore.md) | Niente da mostrare. | Allarga il periodo. |
| *Nessun Movimento nel periodo selezionato* | RENTRI: [Conservazione Registro Cronologico](../rentri/conservazione-registro.md) | Il portale non ha movimenti in quelle date | Controlla date e registro |
| *Nessun movimento per il cliente nel periodo indicato.* | Contabilità: [Scheda Cliente](../contabilita/scheda-cliente.md) | Niente da mostrare. | Allarga il periodo. |
| *Nessuno dei clienti selezionati ha un indirizzo email: non c'e' niente da inviare.* / *Nessuno dei clienti selezionati ha un indirizzo PEC: non c'è niente da inviare.* | Scadenze: ["Calcolo e Invio Estratti Conto"](../scadenze/estratti-conto.md) | Indirizzi mancanti. | Completa le anagrafiche. |
| *Nessuno dei depositi scelti ha dati* | Archivi: [Distribuzione Automatica Scorte e Riordino](../archivi/articoli-distribuzione-riordino.md) | L'articolo non è mai passato dai depositi scelti. | Aggiungi altri depositi. |
| *Nessun ordine cliente in archivio per l'esercizio.* | Magazzino: [Fabbisogno di Produzione](../magazzino/fabbisogno-produzione.md) | Non ci sono ordini nell'anno. | Scrivi le quantità a mano. |
| *Nessun ordine da consegnare nel periodo indicato.* | Magazzino: [Fabbisogno di Produzione](../magazzino/fabbisogno-produzione.md) | Il filtro non trova ordini. | Allarga le date. |
| *Nessun ordine da ricevere per questo fornitore.* | Magazzino: [Carico da Ordini](../magazzino/carico-ordini.md) | Non ci sono ordini aperti. | Controlla il fornitore e lo stato dell'ordine. |
| *Nessun ordine generato.* | Ordini: [Ordini ricorrenti](../ordini/ordini-ricorrenti.md) | Nessun modello è stato elaborato. | Controlla i modelli del giro. |
| *Nessun PLU da trasferire.* | Casse e bilance: [Casse](../casse/casse.md) | Nessun articolo ha un codice breve da mandare. | Se non usi i PLU, ignora l'avviso. |
| *Nessun prezzo trovato per &lt;codice&gt;.* | Vendite: [Vendita al banco](../vendite/vendita-al-banco.md) | L'articolo non ha un prezzo. | Scrivi il prezzo sulla riga o completa il listino. |
| *Nessun prezzo è stato cambiato: non c'è niente da scrivere.* | Archivi: [Conferma Listini](../archivi/conferma-listini.md) | Non hai cambiato prezzi. | Se vanno bene così, esci: il documento resta da confermare. |
| *Nessun progressivo nel periodo indicato.* | Archivi: [Magazzino, documenti e contenuti dell'articolo](../archivi/articolo-linguette.md) | L'articolo non si è mosso. | Allarga le date. |
| *Nessun provider SMS configurato: impossibile procedere.* | Archivi: [Gestione Compleanni](../archivi/compleanni.md) | Manca il servizio SMS. | Vedi [Email e SMS](../utility/email-e-sms.md). |
| *Nessun provider SMS configurato: impossibile procedere.* | Archivi: [Liste di Mailing](../archivi/liste-di-mailing.md) | Manca il servizio SMS. | Impostalo: vedi [Email e SMS](../utility/email-e-sms.md). |
| *Nessun rapporto ha prodotto risultati.* | Contabilità: [Stampa Rapporti](../contabilita/rapporti-contabili.md) | Niente da stampare. | Controlla data e conti. |
| *Nessun soggetto che sia insieme cliente e fornitore con saldi da compensare.* | Contabilità: [Saldi Compensazione Clienti/Fornitori](../contabilita/saldi-compensazione.md) | Nessun collegamento fra clienti e fornitori, oppure saldi a zero. | Controlla il collegamento nelle anagrafiche. |
| *Nessun soggetto da esportare.* | Contabilità: [Saldi Compensazione Clienti/Fornitori](../contabilita/saldi-compensazione.md) | L'elenco è vuoto. | Nessuna azione. |
| *Nessun terminale associato al conto.* | Utility: [Impostazioni](../utility/impostazioni.md) | Il conto DOJO non ha terminali. | Chiedi a DOJO di associarli. |
| *Nessun tipo di movimento selezionato!* | Contabilità: [Esportazione Movimenti](../contabilita/esportazione-movimenti.md) | Nessun registro spuntato. | Spuntane almeno uno. |
| *Nessun totale da mostrare per questo codice IVA.* | Archivi: [Aliquote Iva](../archivi/aliquote-iva.md) | Nel periodo non ci sono registrazioni con questo codice. | Cambia **Periodo**. |
| *Non c'e' abbastanza merce per effettuare la vendita:* | Vendite: [Vendita al banco](../vendite/vendita-al-banco.md) | La ditta non permette di vendere più dell'esistenza. | Riduci la quantità o carica la merce. |
| *Non c'e' nessun agente in archivio.* | Vendite: [Riepiloghi e statistiche](../vendite/riepiloghi-documenti.md) | Stampa per agente senza agenti. | Togli **Una stampa per ogni agente**. |
| *Non c'e' nessuna stampante fiscale configurata. Vuoi registrare lo scontrino senza stamparlo?* | Vendite: [Vendita al banco](../vendite/vendita-al-banco.md) | Manca il registratore. | Configuralo fra le [Casse](../casse/casse.md). |
| *Non ci sono agganci da stampare.* | Archivi: [Agganci Trasf. Documenti](../archivi/agganci-documenti.md) | I filtri della stampa non trovano nulla. | Allarga i filtri. |
| *Non ci sono anomalie in archivio per l'anno &lt;anno&gt;: la stampa uscirebbe vuota.* | Magazzino: [Anomalie](../magazzino/anomalie.md) | Nessuna anomalia nell'anno. Per quelle interne il testo dice *anomalie interne*. | Controlla l'anno di lavoro. |
| *Non ci sono cointestatari da stampare.* | Contabilità: [Cointestatari Fatture](../contabilita/cointestatari-fatture.md) | Archivio vuoto. | Nessuna azione. |
| *Non ci sono dati da esportare!* | Inventario: [Acquisizione ed Esportazione](../inventario/acquisizione.md) | Non ci sono letture. | Acquisiscile prima. |
| *Non ci sono dati da trasmettere nel periodo indicato!* | Trasferimenti: [Invio Dati 730 Precompilati](../trasferimenti/invio-dati-730.md) | Nessuna spesa detraibile. | Controlla il periodo e **730 Precompilato** negli articoli. |
| *Non ci sono DDT né bolle con la merce in transito nell'anno.* | Utility: [Ricalcolo](../utility/ricalcolo.md) | Nessun trasferimento in sospeso. | Non serve fare nulla. |
| *Non ci sono distinte incasso da stampare.* (o *distinte pagamento*) | Scadenze: [Distinte Incasso e Distinte Pagamento](../scadenze/distinte.md) | Archivio vuoto. | Nessuna azione. |
| *Non ci sono Frontalini da stampare !* | Magazzino: [Carico Merci](../magazzino/carico-merci.md) | Nessuna riga richiede un frontalino. | Con **Frontalini - Solo Variazioni** è normale se nessun prezzo è cambiato. |
| *Non ci sono letture da chiudere.* | Inventario: [Chiusura Inventario](../inventario/chiusura.md) | Nessuna lettura, o nessuna per il deposito scelto. | Controlla le letture e il deposito. |
| *Non ci sono letture da eliminare.* | Inventario: [Azzeramenti](../inventario/azzeramenti.md) | L'archivio delle letture è vuoto. | Puoi cominciare a contare. |
| *Non ci sono listini di vendita da stampare.* | Archivi: [Tabella Listini](../archivi/tabella-listini.md) | La tabella è vuota. | Crea un listino. |
| *Non ci sono movimenti contabili per l'anno selezionato!* | Utility: [Chiusura Esercizio](../utility/chiusura-esercizio.md) | L'anno è vuoto. | Controlla l'anno. |
| *Non ci sono operazioni speciali da stampare.* | Contabilità: [Operazioni Speciali](../contabilita/operazioni-speciali.md) | Nessuna operazione nell'archivio. | Nessuna azione. |
| *Non ci sono ordini a fornitore in archivio per l'anno &lt;anno&gt;: la stampa uscirebbe vuota.* | Ordini: [Ordini fornitori](../ordini/ordini-fornitori.md) | Nessun ordine nell'esercizio. | Controlla in quale esercizio lavori. |
| *Non ci sono ordini clienti in archivio per l'anno &lt;anno&gt;: la stampa uscirebbe vuota.* | Ordini: [Ordini clienti](../ordini/ordini-clienti.md) | Nessun ordine nell'esercizio. | Controlla in quale esercizio lavori. |
| *Non ci sono ordini da ricevere per questo fornitore.* | Magazzino: [Carico Merci](../magazzino/carico-merci.md) | Hai premuto **Da Ordine** ma non ci sono ordini aperti. | Controlla il fornitore o inserisci le righe a mano. |
| *Non ci sono ordini evasi da cancellare.* | Vendite: [Gestione dei documenti](../vendite/gestione-documenti.md) | Nessun ordine evaso. | Nessuna azione. |
| *Non ci sono ordini evasi da cancellare.* | Ordini: [Ordini clienti](../ordini/ordini-clienti.md) | Nessun ordine concluso. | Niente da fare. |
| *Non ci sono ordini in ricezione.* | Ordini: [Ordini fornitori](../ordini/ordini-fornitori.md) | Non aspetti merce. | Niente da fare. |
| *Non ci sono ordini ricevuti da cancellare.* | Ordini: [Ordini fornitori](../ordini/ordini-fornitori.md) | Nessun ordine concluso. | Niente da fare. |
| *Non ci sono richieste offerta in archivio per l'anno &lt;anno&gt;: la stampa uscirebbe vuota.* | Ordini: [Richieste d'offerta](../ordini/richieste-offerta.md) | Nessuna richiesta nell'esercizio. | Controlla in quale esercizio lavori. |
| *Non ci sono righe non selezionate.* | Archivi: [Liste di Mailing](../archivi/liste-di-mailing.md) | Hai premuto **Rim. non sel.** con tutte le spunte messe. | Togli la spunta a chi vuoi rimuovere. |
| *Non ci sono righe valide.* | Magazzino: [Distinte di Produzione](../magazzino/distinte.md) | Nessun componente ha codice e quantità. | Completa almeno una riga. |
| *Non ci sono scontrini in archivio per l'anno &lt;anno&gt;: la stampa uscirebbe vuota.* | Vendite: [Scontrini](../vendite/scontrini.md) | Nessuno scontrino nell'esercizio. | Controlla in quale esercizio stai lavorando. |
| *Non ci sono sezioni in archivio: non c'e' niente da rinumerare.* / *Non ci sono sezioni su cui rinumerare i protocolli.* | Contabilità: [Rinumerazione Protocolli](../contabilita/rinumerazione-protocolli.md) | Mancano le sezioni. | Controlla le [Sezioni](../archivi/sezioni.md). |
| *Non confermate:* | Scadenze: ["Incassi degli agenti"](../scadenze/incassi-agente.md) | Alcune distinte hanno un problema, spiegato accanto. | Apri la distinta e correggi. |
| *Non c'è nessuna lettura d'inventario da stampare.* | Inventario: [Stampe Letture e Articoli](../inventario/stampe.md) | Non ci sono letture. | Registrale o acquisiscile. |
| *Non c'è nessun gruppo utenti: creane uno in Gruppi Utenti.* | Utenti: [Permessi](../utenti/permessi.md) | Non ci sono gruppi. | Creane uno. |
| *Non c'è niente da mandare alla cassa.* | Casse e bilance: [Casse](../casse/casse.md) | Nessun articolo è cambiato. | Per mandare tutto usa **Invio Globale Articoli**. |
| *Non e' impostata la causale di lettura inventario.* | Archivi: [Analisi Listino da Vendite/Esistenza](../archivi/analisi-listino.md) | Hai corretto l'esistenza, ma la ditta non ha la causale. | Impostala in [Ditte](../archivi/ditte.md). |
| *Non e' impostata la causale di lettura inventario nelle impostazioni della ditta.* | Inventario: [Chiusura Inventario](../inventario/chiusura.md) | Manca la causale. | Impostala nella scheda della ditta. |
| *Non e' impostata la causale di magazzino delle vendite nelle impostazioni della ditta.* | Casse e bilance: [Casse](../casse/casse.md) | Manca la causale **Vendite**. | Impostala nella scheda della ditta, **Parametri Magazzino**. |
| *Non e' possibile contabilizzare il documento nell'anno corrente!* | Contabilità: [Fatture Elettroniche Attive](../contabilita/fatture-elettroniche-attive.md), [Fatture Elettroniche Passive](../contabilita/fatture-elettroniche-passive.md) | Il documento non è registrabile nell'esercizio in corso. | Controlla la data e l'esercizio della ditta. |
| *Non e' possibile eliminare la ditta corrente* | Archivi: [Ditte](../archivi/ditte.md) | Stai eliminando la ditta su cui lavora il programma. | Non è consentito. |
| *Non e' possibile selezionare le tassonomie!* | Archivi: [Tassonomie](../archivi/tassonomie.md) | Hai spuntato una voce di primo livello, che non si assegna. | Spunta una voce al suo interno. |
| *Non e' possibile selezionare piu' di un'opzione per l'IVA per Cassa!* | Archivi: [Causali Contabili](../archivi/causali-contabili.md) | Hai acceso due opzioni di IVA per cassa. | Lasciane una. |
| *Non e' stata inserita nessuna quantita'!* | Magazzino: [Carico da Ordini](../magazzino/carico-ordini.md) | La colonna **In Ricezione** è vuota. | Scrivi almeno una quantità. |
| *Non e' stata selezionata nessuna riga!* | Ordini: [Generazione ordini](../ordini/generazione-ordini.md) | Nessun ordine spuntato. | Spuntane almeno uno. |
| *Non e' stata selezionata nessuna riga per l'archiviazione.* | Contabilità: [Fatture Elettroniche Attive](../contabilita/fatture-elettroniche-attive.md) | **Archivia** senza selezione. | Spunta i documenti. |
| *Non e' stato generato nessun Ordine a fornitore!* | Ordini: [Generazione ordini](../ordini/generazione-ordini.md) | Nessuna riga era da comprare. | Controlla disponibilità e fornitori. |
| *Non e' stato modificato alcun dato!* | Archivi: [Prezzi e fornitori dell'articolo](../archivi/articolo-prezzi.md) | Hai salvato senza cambiare nulla. | Cambia il prezzo o chiudi. |
| *Non e' stato possibile esportare l'estratto conto di: &lt;clienti&gt;.* | Scadenze: ["Calcolo e Invio Estratti Conto"](../scadenze/estratti-conto.md) | Alcuni PDF non sono stati prodotti. | Ripeti per quei clienti. |
| *Non e' stato selezionato nessun Banco!* | Magazzino: [Banchi Conservatori](../magazzino/banchi-conservatori.md) | Nessuna riga spuntata. | Spunta almeno un banco. |
| *Non e' stato selezionato nessun cliente per l'invio!* | Scadenze: ["Calcolo e Invio Estratti Conto"](../scadenze/estratti-conto.md) | Nessuna spunta. | Spunta almeno un cliente. |
| *Non e' stato selezionato nessun documento!* | Vendite: [Emissione fatture](../vendite/emissione-fatture.md) | Nessuna spunta. | Spunta almeno un documento. |
| *Non e' stato trovato nessun articolo con la gestione bilancia attiva!* | Casse e bilance: [Bilance](../casse/bilance.md) | Come sopra. | Come sopra. |
| *Non fai più parte di questa chat: puoi solo leggerla* | Utility: [Chat](../utility/chat.md) | Sei uscito dal gruppo, o ti hanno tolto. | Chiedi a chi è nel gruppo di aggiungerti. |
| *Non hai il permesso di eliminare un utente. Chiedilo a chi amministra il programma.* / *Un amministratore lo può eliminare solo un altro amministratore.* | Utenti: [Gestione Utenti](../utenti/utenti.md) | Ti manca **Eliminazione** su *GESTIONE UTENTI*, o l'utente è un amministratore. | Chiedi a un amministratore. |
| *Non inviate: &lt;numero&gt; (restano selezionate).* | Scadenze: ["Calcolo e Invio Estratti Conto"](../scadenze/estratti-conto.md) | Alcuni invii non sono riusciti. | Leggi il motivo in **Invii** e ripeti. |
| *Non lasciare righe vuote fra una fascia e l'altra.* | Archivi: [Provvigioni per sconto](../archivi/provvigioni-per-sconto.md) | Hai saltato una riga. | Sposta le fasce in alto. |
| *Non più ordinabile: niente da ordinare* | Archivi: [Distribuzione Automatica Scorte e Riordino](../archivi/articoli-distribuzione-riordino.md) | L'articolo è segnato **Non più Ordinabile**. | Niente. |
| *Non possono essere mischiate operazioni di Ritiro da Comodati con Ritiro da Riparazioni!* | Magazzino: [Banchi Conservatori](../magazzino/banchi-conservatori.md) | Hai spuntato banchi in comodato e banchi in riparazione. | Fai due ritiri distinti. |
| *Non puoi modificare i dati di &lt;nome&gt;. Chiedilo a chi amministra il programma.* | Utenti: [Gestione Utenti](../utenti/utenti.md) | Ti manca il permesso, l'utente può più di te, oppure hai cambiato una tua abilitazione. | Chiedi a un amministratore. Sulla tua scheda premi **Ricarica** e cambia solo i tuoi dati. |
| *Non puoi modificare i dati di &lt;nome&gt;. Chiedilo a chi amministra il programma.* | Utenti: [Gruppi Utenti](../utenti/gruppi-utenti.md) | Hai aggiunto o tolto un amministratore senza esserlo. Il salvataggio si ferma lì: gli utenti già registrati prima restano. | Controlla l'elenco e chiedi a un amministratore. |
| *Non si possono inserire conti sul Mastro Clienti o sul Mastro Fornitori* | Archivi: [Piano dei conti](../archivi/piano-dei-conti.md) | Stai creando una voce sotto un mastro riservato. | Inserisci il cliente o il fornitore nella sua anagrafica. |
| *Non si può eliminare il movimento: ci sono movimenti con progressivo successivo già trasmessi a Rentri.* | RENTRI: [Gestione Movimenti](../rentri/registro-movimenti.md) | Resterebbe un vuoto nella numerazione | Correggi il movimento invece di eliminarlo |
| *Non sono presenti letture in archivio!* | Magazzino: [Carico da Ordini](../magazzino/carico-ordini.md) · Inventario: [Acquisizione ed Esportazione](../inventario/acquisizione.md) | Il palmare non ha mandato letture. | Mandale dal palmare e riprova. |
| *Non viene specificata la Data Iniziale* / *Non viene specificata la Data Finale* / *Non viene specificato il Registro* | RENTRI: [Gestione Movimenti](../rentri/registro-movimenti.md) | In **Movimenti Acquisiti Rentri** manca un filtro | Compila tutti e tre |
| *Non è definito nessun listino di vendita in tabella.* | Archivi: [Gestione Listini di Vendita](../archivi/listini-vendita.md) | Non hai ancora creato listini. | Creane uno in [Tabella Listini](../archivi/tabella-listini.md). |
| *Non è possibile eliminare il record.* | Archivi: [Agenti](../archivi/agenti.md) | L'agente è assegnato a clienti, documenti, movimenti, scadenze o provvigioni. | Lascialo in archivio. |
| *Non è possibile eliminare il record.* | Archivi: [Aliquote Iva](../archivi/aliquote-iva.md) | Il codice è già stato usato. | Lascialo in archivio. |
| *Non è possibile eliminare il record.* | Archivi: [Altre tabelle](../archivi/altre-tabelle.md) | La voce è già usata. | Lasciala in archivio. |
| *Non è possibile eliminare il record.* | Archivi: [Articoli](../archivi/articoli.md) | L'articolo in grigio è usato in movimenti o documenti. | Lascialo segnato come eliminato. |
| *Non è possibile eliminare il record.* | Archivi: [Banche](../archivi/banche.md) | La banca è usata da clienti, fornitori, scadenze o documenti. | Lasciala in archivio. |
| *Non è possibile eliminare il record.* | Archivi: [Buoni Pasto / Celiachia](../archivi/buoni-pasto.md) | Ci sono scontrini pagati con i buoni di questo gestore. | Lascialo in archivio. |
| *Non è possibile eliminare il record.* | Archivi: [Capi Area](../archivi/capi-area.md) | Il capo area è collegato ad agenti o a provvigioni. | Lascialo in archivio, oppure togli prima il collegamento dagli agenti. |
| *Non è possibile eliminare il record.* | Archivi: [Causali Contabili](../archivi/causali-contabili.md) | La causale è usata in prima nota, documenti, clienti o fornitori. | Lasciala in archivio. |
| *Non è possibile eliminare il record.* | Archivi: [Causali Magazzino](../archivi/causali-magazzino.md) | La causale è usata in movimenti, documenti, scontrini, carichi, clienti o altre causali. | Lasciala in archivio. |
| *Non è possibile eliminare il record.* | Archivi: [Centri di Costo/Ricavo](../archivi/centri-di-costo.md) | Il centro è già usato. | Lascialo in archivio. |
| *Non è possibile eliminare il record.* | Archivi: [Commesse di contabilità analitica](../archivi/commesse.md) | La commessa è usata in documenti, movimenti, prima nota o scadenze. | Lasciala in archivio. |
| *Non è possibile eliminare il record.* | Archivi: [Depositi](../archivi/depositi.md) | Il deposito compare in movimenti, documenti o causali. | Lascialo in archivio. |
| *Non è possibile eliminare il record.* | Archivi: [Gestione Clienti](../archivi/clienti.md) | Il cliente è usato in documenti, movimenti, scadenze o altri archivi. | Lascialo in archivio e compila la **Data Cessazione**. |
| *Non è possibile eliminare il record.* | Archivi: [Gestione Fornitori](../archivi/fornitori.md) | Il fornitore ha documenti, movimenti, scadenze, registrazioni o articoli collegati. | Lascialo in archivio. |
| *Non è possibile eliminare il record.* | Archivi: [Giri agenti](../archivi/giri-agenti.md) | Il giro ha clienti assegnati o è scritto su qualche documento. | Togli i clienti dal giro; se è usato nei documenti, lascialo in archivio. |
| *Non è possibile eliminare il record.* | Archivi: [Pagamenti](../archivi/pagamenti.md) | Il pagamento è usato da clienti, fornitori, documenti, prima nota o scadenze. | Lascialo in archivio. |
| *Non è possibile eliminare il record.* | Archivi: [Scheda dell'articolo](../archivi/articolo-scheda.md) | L'articolo ha movimenti o documenti. | Lascialo segnato come eliminato. |
| *Non è possibile eliminare il record.* | Archivi: [Sconti e gruppi fornitori](../archivi/sconti-e-gruppi-fornitori.md) | Il gruppo è ancora usato. | Toglilo prima dai fornitori che lo usano. |
| *Non è possibile eliminare il record.* | Archivi: [Sezioni](../archivi/sezioni.md) | La sezione è già usata. | Lasciala in archivio. |
| *Non è possibile eliminare il record.* | Archivi: [Tabelle di magazzino](../archivi/tabelle-magazzino.md) | La voce è assegnata ad articoli o documenti. | Lasciala, oppure cambia prima gli articoli che la usano. |
| *Non è possibile eliminare il record.* | Archivi: [Tabelle generali](../archivi/tabelle-generali.md) | La voce è usata da clienti, fornitori o documenti. | Lasciala in archivio. |
| *Non è possibile eliminare il record.* | Utenti: [Gestione Utenti](../utenti/utenti.md) | Stai eliminando il primo utente, quello principale. | Non è consentito. |
| *Non è possibile eliminare il record.* | Moduli di settore: [Gruppi Taglie](../settori/taglie.md) | Il gruppo è già usato | Lascialo in archivio |
| *Non è possibile eliminare il record.* | Moduli di settore: [Tabelle CRM](../settori/crm.md) | La voce è già usata | Lasciala in archivio |
| *Non è possibile eliminare il record.* | Moduli di settore: [Vuoti](../settori/vuoti.md) | Il vuoto è già usato | Lascialo in archivio |
| *Non è possibile eliminare il record: è ancora usato in Clienti (&lt;codice&gt;).* | Archivi: [Gestione Clienti](../archivi/clienti.md) | È il **Cliente Precedente** di quello fra parentesi. | Lascialo in archivio, oppure togli il collegamento dall'altro cliente. |
| *Non è possibile eliminare il record: è ancora usato in &lt;archivio&gt; (&lt;codice&gt;).* | Archivi: [Tabelle generali](../archivi/tabelle-generali.md) | La nazione è usata da quell'anagrafica. | Lasciala e accendi **Non Attiva**. |
| *Non è possibile eliminare la copia in quanto è stata confermata da uno o più soggetti coinvolti* | RENTRI: [Copie dei FIR cartacei](../rentri/copie-fir-cartaceo.md) | Qualcuno l'ha già confermata | La copia resta |
| *Non è possibile eseguire operazioni in questo momento!* | RENTRI: [Invio Massivo Rentri](../rentri/invio-massivo.md) | Un invio è in corso | Attendi che finisca |
| *Non è presente alcun allegato PDF per le righe elencate.* | Archivi: [Commesse di contabilità analitica](../archivi/commesse.md) | Le registrazioni non hanno PDF. | Allegali in prima nota. |
| *Non è presente il numero del FIR sulla riga selezionata* | RENTRI: [Gestione FIR Digitale](../rentri/fir-digitale.md) | La riga non ha ancora un numero | Scegline un'altra |
| *Non è stata guardata nessuna anteprima: verranno scritti tutti gli articoli che soddisfano il filtro.* | Archivi: [Variazione Listini di Vendita](../archivi/varia-listini.md) | Fa parte della domanda di conferma. | **Annulla** se vuoi prima controllare. |
| *Non è stata scelta nessuna riga in anteprima.* | Archivi: [Variazione Listini di Vendita](../archivi/varia-listini.md) | Nessuna riga selezionata. | Selezionale. |
| *Non è stata trovata in archivio nessuna ricevuta che soddisfa i filtri richiesti!* | Trasferimenti: [Invio Dati 730 Precompilati](../trasferimenti/invio-dati-730.md) | Nessun documento nel periodo. | Controlla le date. |
| *Non è stato impostato nessun destinatario!* | Utility: [Email e SMS](../utility/email-e-sms.md) | Manca il numero. | Scrivilo o prendilo dalla rubrica. |
| *Non è stato impostato nessun testo da inviare!* | Archivi: [Liste di Mailing](../archivi/liste-di-mailing.md) | SMS vuoto. | Scrivi il messaggio. |
| *Non è stato impostato nessun testo da inviare!* | Utility: [Email e SMS](../utility/email-e-sms.md) | Il messaggio è vuoto. | Scrivi il testo. |
| *Non è stato impostato nulla da ordinare!* | Ordini: [Generazione ordini](../ordini/generazione-ordini.md) | Le quantità sono tutte a zero. | Scrivine almeno una. |
| *Non è stato possibile avviare l'elaborazione.* | Utility: [Elaborazioni e avvisi](../utility/elaborazioni-e-avvisi.md) | Il servizio non ha risposto. | Riprova; se si ripete, chiama l'assistenza. |
| *Non è stato possibile identificare il dispositivo!* | Utility: [Impostazioni](../utility/impostazioni.md) | Il codice è sbagliato o scaduto. | Fanne comparire uno nuovo sul lettore. |
| *Non è stato riconosciuto nessun codice articolo.* | Archivi: [Modifica Articoli da Griglia](../archivi/articoli-modifica-griglia.md) | Il testo incollato non contiene codici. | Incolla solo la colonna dei codici. |
| *Non è stato scritto nulla.* | Archivi: [Gestione Listini di Vendita](../archivi/listini-vendita.md) | Nessun valore era diverso. | Niente. |
| *Non è stato scritto nulla.* | Archivi: [Prezzi e fornitori dell'articolo](../archivi/articolo-prezzi.md) | Nel ricarico nessun listino è cambiato. | Cambia almeno un valore. |
| *Non è stato trovato nessun articolo con PLU per il bancone &lt;numero&gt;.* | Casse e bilance: [Bilance](../casse/bilance.md) | Il bancone indicato non ha articoli. | Controlla il numero e la scheda degli articoli. |
| *Numero documento iniziale non valido* / *Sezione non impostata* | Vendite: [Emissione fatture](../vendite/emissione-fatture.md) | Parametro mancante. | Compilalo. |
| *Numero Fir non indicato* / *Data inizio trasporto assente o non valida* | RENTRI: [Gestione Movimenti](../rentri/registro-movimenti.md) | Mancano i dati del formulario | Completa **Integrazioni FIR** |
| *Numero FIR non valido per l'acquisizione della visibilità* | RENTRI: [Gestione FIR Digitale](../rentri/fir-digitale.md) | Il filtro **Numero Fir** è vuoto o sbagliato | Scrivi il numero completo |
| *Num. Iscrizione Albo Gest. Ambientale assente. (…)* / *Num. Autorizzazione assente. (…)* | RENTRI: [Gestione Movimenti](../rentri/registro-movimenti.md) | Il dato manca nella scheda del soggetto fra parentesi | Compilalo in [Clienti](../archivi/clienti.md) |
| *Obbligo subtotale* | Vendite: [Pos TouchScreen](../vendite/pos-touchscreen.md) | Hai toccato un pagamento senza **Subtotale**. | Tocca **Subtotale**. |
| *Operatore non abilitato come supervisore.* | Vendite: [Pos TouchScreen](../vendite/pos-touchscreen.md) | Il tasto è riservato. | Fatti aiutare da un supervisore. |
| *Operazione Annullata* | Contabilità: [Esportazione Movimenti](../contabilita/esportazione-movimenti.md) | Esportazione interrotta. | Leggi le segnalazioni e ripeti. |
| *Operazione non consentita per lo stato dell'Ordine!* | Ordini: [Ordini clienti](../ordini/ordini-clienti.md) | Si scompone solo un ordine **SALVATO**. | Scomponilo prima di stamparlo. |
| *Operazione non consentita su Ordine parzialmente evaso!* | Ordini: [Ordini clienti](../ordini/ordini-clienti.md) | Vuoi cambiare i prezzi di un ordine già consegnato in parte. | Correggi i prezzi sul documento. |
| *Ordine N. &lt;numero&gt;: non risulta piu' evaso, non cancellato.* | Vendite: [Gestione dei documenti](../vendite/gestione-documenti.md) | L'ordine è cambiato nel frattempo. | Premi **Aggiorna** e controllalo. |
| *Ordini evasi in parte e non frazionabili, esclusi dall'elenco: &lt;numeri&gt;* | Vendite: [Emissione fatture](../vendite/emissione-fatture.md) | Il cliente non accetta consegne parziali: il resto di quegli ordini non è più atteso. | Se la merce va comunque consegnata, registra un ordine nuovo. |
| *Partita Iva/Codice fiscale della fattura non corrispondenti a quelli della ditta. Vuoi continuare?* | Magazzino: [Controllo Merci in Entrata](../magazzino/controllo-merci.md) | Il file è di un'altra azienda. | Scegli il file giusto. |
| *Partita Iva Ditta non impostata!* / *Codice Abilitazione Invio Fatture Elettroniche non impostato!* | Vendite: [Cruscotto fatture elettroniche](../vendite/cruscotto-fatture.md) | Ditta incompleta. | Completa la [ditta](../archivi/ditte.md). |
| *PARTITA IVA DUPLICATA CON &lt;tipo&gt; &lt;codice&gt; - RIGO &lt;numero&gt;* | Contabilità: [Elenco Clienti e Fornitori](../contabilita/elenco-clienti-fornitori.md) | Due anagrafiche con la stessa partita IVA. | Controlla quale è giusta. |
| *Password temporanea impostata, ma l'email a &lt;email&gt; non e' partita*, seguito dalla password | Utenti: [Gestione Utenti](../utenti/utenti.md) | L'invio non è riuscito. | Comunica tu la password e controlla l'email in uscita. |
| *Per calcolare la cifra di controllo scrivi 7 o 12 cifre.* | Archivi: [Magazzino, documenti e contenuti dell'articolo](../archivi/articolo-linguette.md) | **Check** aggiunge l'ultima cifra a un codice di 7 o 12. | Scrivi il codice senza l'ultima cifra. |
| *Per cambiare la relazione, eliminarla e reinserirla.* | Archivi: [Magazzino, documenti e contenuti dell'articolo](../archivi/articolo-linguette.md) | Hai provato a cambiare articolo su una riga salvata. | Elimina la riga e aggiungila di nuovo. |
| *Per il deposito selezionato l' esportazione risulta disabilitata !* | Trasferimenti: [Generazione Dati](../trasferimenti/generazione-dati.md) | Il deposito è escluso dagli invii. | Controlla la scheda in [Depositi](../archivi/depositi.md). |
| *Per il documento risultano già incassi (o pagamenti) per &lt;importo&gt; Euro. Se continui con l' operazione e non ristampi il documento, devi correggere manualmente lo scadenzario.* | Vendite: [Scheda del documento](../vendite/documento.md) | Annulli un documento già incassato. | **Annulla comunque** solo se poi correggi lo scadenzario. |
| *Per il documento risultano già incassi per &lt;importo&gt; Euro. Se continui con l' operazione devi correggere manualmente lo scadenzario.* | Vendite: [Gestione dei documenti](../vendite/gestione-documenti.md) | Elimini un documento già incassato. | Premi **Annulla**, oppure correggi poi lo [scadenziario](../scadenze/scadenziario.md). |
| *Per inviare gli SMS manca il campo &lt;campo&gt;: compilalo nella scheda della ditta, linguetta Comunicazioni, riquadro SMS.* | Utility: [Email e SMS](../utility/email-e-sms.md) | Manca **Email Provider**, **Utente**, **Password** o **Token**, secondo il fornitore scelto. | Compila il campo indicato. |
| *Per inviare il testo inserito è necessario inviare più di un messaggio!* | Utility: [Email e SMS](../utility/email-e-sms.md) | Il testo supera la lunghezza di un SMS. | Conferma, o annulla e accorcia il testo. |
| *Per inviare il testo inserito è necessario inviare più di un messaggio! Confermi l'invio di &lt;numero&gt; SMS per ognuno dei &lt;numero&gt; numeri?* | Archivi: [Liste di Mailing](../archivi/liste-di-mailing.md) | Il testo supera la lunghezza di un SMS. | Accorcialo, o conferma il costo maggiore. |
| *Periodo non valido.* / *Indichi la pagina iniziale.* / *Indichi il rigo iniziale.* | Contabilità: [Stampe Contabili](../contabilita/stampe-contabili.md) | Dato mancante. | Compilalo. |
| *Per IPSOA e PROFIS si esporta il solo Registro Vendite.* | Contabilità: [Esportazione Movimenti](../contabilita/esportazione-movimenti.md) | Altri registri spuntati. | Lascia solo **Registro Vendite**. |
| *Per questo Articolo deve essere indicato il Lotto!* | Vendite: [Pos TouchScreen](../vendite/pos-touchscreen.md) | L'articolo è gestito a lotti. | Indica il lotto. |
| *Per questo Articolo non e' stato Impostato il Reparto Cassa!* | Vendite: [Pos TouchScreen](../vendite/pos-touchscreen.md) | Manca il reparto di cassa. | Completa l'articolo o la sua aliquota IVA. |
| *Premi prima «Anteprima»: si variano solo gli articoli mostrati.* | Archivi: [Variazione Provvigioni](../archivi/varia-provvigioni.md) | Hai premuto **Applica** senza anteprima. | Premi **Anteprima**, controlla e riprova. |
| *Primo esito = 0* | Vendite: [Promozioni Sellout](../vendite/promozioni-sellout.md) | La prima soglia non dà nessun vantaggio. | Scrivi lo sconto, o conferma se è voluto. |
| *Problema su contabilita' analitica alla riga n. &lt;numero&gt;* | Contabilità: [Gestione Prima Nota](../contabilita/prima-nota.md) | Ripartizione su centri di costo o commesse non valida. | Riapri il dettaglio della riga. |
| *Produttore non indicato o non valido* / *Luogo di produzione non indicato.* / *Trasportatore non indicato o non valido* / *Destinatario non indicato o non valido* | RENTRI: [Gestione Movimenti](../rentri/registro-movimenti.md) | Manca un soggetto richiesto dalla causale | Completa **Generale** |
| *Progressivi non consecutivi: eseguire l'attribuzione dei progressivi prima dell'invio. Manca il progressivo …* | RENTRI: [Gestione Movimenti](../rentri/registro-movimenti.md) | C'è un vuoto nella numerazione | Premi **Assegna Progressivi** |
| *Punti rientrati superiori ai punti erogati!* | Vendite: [Scontrini](../vendite/scontrini.md) | Sono rientrati più punti di quelli dati. | I punti sono già registrati: controlla di non aver letto due volte lo stesso scontrino. |
| *Quantità a zero* | Magazzino: [Importa Movimenti da Excel](../magazzino/importa-movimenti.md) | Quantità vuota o zero. | Correggi la riga. |
| *Quantità non valida.* / *Unità di misura non indicata.* / *Descrizione Codice EER vuota.* | RENTRI: [Gestione Movimenti](../rentri/registro-movimenti.md) | Dati del rifiuto incompleti | Completali |
| *Questa importazione non è disponibile sul server a cui è collegato.* | Trasferimenti: [Ricezione Dati](../trasferimenti/ricezione-dati.md) | Il server non ha questa importazione. | Chiedi all'assistenza di aggiornarlo. |
| *Questa è la prima distinta.* / *Questa è l'ultima distinta.* | Scadenze: [Distinte Incasso e Distinte Pagamento](../scadenze/distinte.md) | Fine dello scorrimento. | Nessuna azione. |
| *Questi articoli non si trovano più in archivio e non sono entrati nel reso:* | Vendite: [Pos TouchScreen](../vendite/pos-touchscreen.md) | Lo scontrino contiene articoli eliminati. | Rendi a parte il loro importo: il totale a video non lo comprende. |
| *Questo browser non gestisce la porta seriale (Web Serial API): usare Google Chrome o Microsoft Edge sul PC collegato alla bilancia.* | Casse e bilance: [Bilance](../casse/bilance.md) | Stai usando un altro browser. | Apri Facile Next con Chrome o Edge. |
| *Questo documento non ha nessuna registrazione di prima nota: e' proprio quello che il controllo segnala.* | Vendite: [Contabilizza e controllo](../vendite/contabilizza.md) | Manca la registrazione. | Registrala in [prima nota](../contabilita/prima-nota.md). |
| *Questo fornitore non ha articoli a listino collegati all'anagrafica.* | Archivi: [Analisi Fornitore](../archivi/analisi-fornitore.md) | Il listino manca, o le righe non hanno un tuo articolo. | Collegale in [Listini Fornitori](../archivi/listini-fornitori.md). |
| *Questo fornitore non ha ordini da ricevere.* | Ordini: [Ordini fornitori](../ordini/ordini-fornitori.md) | Il filtro esclude tutto. | Premi **Ricarica**. |
| *Questo fornitore non ha un listino.* | Archivi: [Gestione Listini Fornitori](../archivi/listini-fornitori.md) | Non ci sono righe. | Importalo o aggiungile. |
| *Questo giro non ha ordini ricorrenti nell’esercizio &lt;anno&gt;.* | Ordini: [Ordini ricorrenti](../ordini/ordini-ricorrenti.md) | Nessun modello per quel giro. | Controlla il giro sui modelli. |
| *Questo ordine non ha righe da ordinare.* | Ordini: [Generazione ordini](../ordini/generazione-ordini.md) | Le righe non sono segnate da ordinare o sono già evase. | Controlla l'ordine del cliente. |
| *Questo tracciato non è disponibile sul server a cui è collegato.* | Trasferimenti: [Esportazione Documenti](../trasferimenti/esportazione-documenti.md) | Il server non ha questa esportazione. | Chiedi all'assistenza di aggiornarlo. |
| *Raggiunto limite massimo di righe nella promozione!* | Vendite: [Promozioni Sellout](../vendite/promozioni-sellout.md) | La promozione ha già 2.500 righe. | Creane un'altra. |
| *Record non identificato* | Inventario: [Acquisizione ed Esportazione](../inventario/acquisizione.md) | Motivo di scarto: la riga non ha il formato del terminale scelto. | Controlla **Origine**. |
| *Registrare la lettura con quantità zero?* | Inventario: [Letture Inventario](../inventario/letture.md) | Quantità a zero. | Premi **Registra** se l'articolo è finito davvero, altrimenti **No**. |
| *Registro Fatture PA non impostato sulla Ditta!* e avvisi simili | Vendite: [Invio massivo fatture elettroniche](../vendite/invio-massivo-fatture.md) | Fattura a un ente pubblico con registro, causale o sezione da controllare. | Completa la [ditta](../archivi/ditte.md) o conferma. |
| *Relazione gia' presente.* | Archivi: [Magazzino, documenti e contenuti dell'articolo](../archivi/articolo-linguette.md) | L'articolo è già in elenco. | Niente. |
| *Rentri non ha ancora dato l'esito di questo movimento: riprova fra qualche minuto.* | RENTRI: [Gestione Movimenti](../rentri/registro-movimenti.md) | Hai premuto **ESITO** nella scheda e il portale sta ancora elaborando | Riprova più tardi |
| *Reparto Cassa … non impostato correttamente. Articolo …* | Casse e bilance: [Casse](../casse/casse.md) | Il reparto o l'aliquota IVA dell'articolo non ha il reparto cassa. | Completa la tabella indicata nel messaggio e ripeti l'invio. |
| *Ricerca troppo ampia, aggiungi una parola* | Utility: [Chat](../utility/chat.md) | Ci sono troppi risultati. | Precisa la ricerca. |
| *Ricevuta non presente!* | RENTRI: [Conservazione Registro Cronologico](../rentri/conservazione-registro.md) | Il servizio non l'ha ancora rilasciata | Riprova più tardi |
| *Riga IVA n. &lt;numero&gt;: indicare il codice IVA per l'imponibile/imposta digitati.* | Contabilità: [Gestione Prima Nota](../contabilita/prima-nota.md) | Importo senza codice IVA. | Scegli il codice. |
| *Riga &lt;numero&gt;: manca il conto.* / *Riga &lt;numero&gt;: manca il sottoconto.* | Archivi: [Causali Contabili](../archivi/causali-contabili.md) | Riga incompleta. | Completa il conto. Il conto banche può restare senza sottoconto. |
| *Riga &lt;numero&gt;: manca l'imputazione.* / *Riga &lt;numero&gt;: manca Dare / Avere.* | Archivi: [Causali Contabili](../archivi/causali-contabili.md) | Riga incompleta. | Scegli il valore mancante. |
| *Riga movimento n. &lt;numero&gt;: indicare il conto.* (oppure *indicare il sottoconto.*, *indicare Dare/Avere.*) | Contabilità: [Gestione Prima Nota](../contabilita/prima-nota.md) | Riga incompleta. | Completa la riga. |
| *Righe rifiutate* | Archivi: [Gestione Listini di Vendita](../archivi/listini-vendita.md) | Alcune righe non sono valide. | Leggi il motivo accanto a ciascuna. |
| *Salva il SAL per poter collegare i movimenti di prima nota.* | Archivi: [Commesse di contabilità analitica](../archivi/commesse.md) | L'avanzamento non è ancora salvato. | Premi **Salva** e riaprilo. |
| *Salva il SAL per poter collegare le fatture passive.* | Archivi: [Commesse di contabilità analitica](../archivi/commesse.md) | Il SAL del subappaltatore non è ancora salvato. | Premi **Salva** e riaprilo. |
| *Salvare la scheda contratto per poterci aggiungere i canoni da fatturare.* | Vendite: [Fatture ricorrenti](../vendite/fatture-ricorrenti.md) | Contratto nuovo. | Salva, poi aggiungi i canoni. |
| *Salvare prima i dati del documento: le righe si appoggiano al numero di carico, che nasce con il salvataggio della testata.* | Magazzino: [Carico Merci](../magazzino/carico-merci.md) | Hai chiesto una riga su un carico non ancora salvato. | Premi **Salva**, poi aggiungi le righe. |
| *Salvati &lt;numero&gt; articoli; &lt;numero&gt; restano da salvare.* | Archivi: [Modifica Articoli da Griglia](../archivi/articoli-modifica-griglia.md) | Il salvataggio si è fermato su un articolo. | Leggi l'errore, correggi e salva di nuovo. |
| *Scadenza n. &lt;n&gt;: importo selezionato inferiore a zero!* | Scadenze: [Distinte Incasso e Distinte Pagamento](../scadenze/distinte.md) | Importo negativo. | Correggilo. |
| *Scadenza n. &lt;n&gt;: importo selezionato maggiore dell'importo della scadenza!* | Scadenze: [Distinte Incasso e Distinte Pagamento](../scadenze/distinte.md) | Importo troppo alto. | Riducilo. |
| *Scegliere i file DCnn-AAAAMMGG.TXT scaricati dalle casse.* | Casse e bilance: [Casse](../casse/casse.md) | Come sopra, per le casse Ditron. | Scegli i file. |
| *Scegliere il cliente: un documento e' intestato a qualcuno.* | Vendite: [Vendita al banco](../vendite/vendita-al-banco.md) | Hai premuto **Documenti** senza cliente. | Indica il **Cliente**. |
| *Scegliere il deposito prima di mettere in riga un articolo.* | Vendite: [Vendita al banco](../vendite/vendita-al-banco.md) | Manca il deposito. | Indicalo in **Deposito**. |
| *Scegliere il file delle etichette.* | Utility: [Stampa Etichette](../utility/stampa-etichette.md) | Non hai caricato il file. | Scegli il file. |
| *Scegliere il file delle vendite prodotto dalla cassa.* | Casse e bilance: [Casse](../casse/casse.md) | Non hai scelto il file. | Sceglilo in **File Vendite (anche più d’uno)**. |
| *Scegliere il file delle vendite prodotto dalle bilance.* | Casse e bilance: [Bilance](../casse/bilance.md) | Non hai scelto il file. | Scegli il file. |
| *Scegliere il file (o i file) scaricati dal terminale.* | Inventario: [Acquisizione ed Esportazione](../inventario/acquisizione.md) | Non hai scelto file. | Sceglili. |
| *Scegliere il formato del listino.* | Archivi: [Stampe Articoli](../archivi/articoli-stampe.md) | Manca il formato. | Sceglilo. |
| *Scegliere l'operatore prima di mettere in riga un articolo.* | Vendite: [Vendita al banco](../vendite/vendita-al-banco.md) | La ditta usa gli operatori. | Indica l'operatore. |
| *Scegliere prima il cliente della scheda contratto.* | Vendite: [Fatture ricorrenti](../vendite/fatture-ricorrenti.md) | Manca il cliente. | Indicalo. |
| *Scegliere prima la riga di cui aprire il movimento.* | Vendite: [Contabilizza e controllo](../vendite/contabilizza.md) | Nessuna riga scelta. | Clicca una riga. |
| *Scegliere prima una lista.* | Archivi: [Liste di Mailing](../archivi/liste-di-mailing.md) | Nessuna lista scelta. | Sceglila o creane una. |
| *Scegliere prima un paniere.* | Archivi: [Gestione Panieri](../archivi/panieri.md) | Nessun paniere scelto. | Sceglilo o creane uno. |
| *Scegliere un fornitore.* | Magazzino: [Carico da Ordini](../magazzino/carico-ordini.md) | Manca il fornitore. | Indicalo. |
| *Scegli un gruppo utenti per vederne i permessi.* | Utenti: [Permessi](../utenti/permessi.md) | Nessun gruppo scelto. | Sceglilo. |
| *Scelga almeno un deposito.* | Archivi: [Analisi Listino da Vendite/Esistenza](../archivi/analisi-listino.md) | Nessun deposito scelto. | Spuntane uno. |
| *Scelga il file da importare.* | Archivi: [Importazione Listino](../archivi/importazione-listino.md) · Trasferimenti: [Ricezione Dati](../trasferimenti/ricezione-dati.md) | Manca il file. | Sceglilo. |
| *Scontrino in corso...* *Chiudere o annullare lo scontrino per uscire!* | Vendite: [Pos TouchScreen](../vendite/pos-touchscreen.md) | Stai uscendo con uno scontrino aperto. | Chiudilo o tocca **Annulla Scontr.** |
| *Scontrino non trovato in archivio.* | Vendite: [Vendita al banco](../vendite/vendita-al-banco.md) | Lo scontrino del reso non esiste. | Controlla numero e registro. |
| *Scorta minima a zero: niente da proporre* | Archivi: [Distribuzione Automatica Scorte e Riordino](../archivi/articoli-distribuzione-riordino.md) | L'articolo non ha scorta minima. | Impostala. |
| *Scorte già coperte* | Archivi: [Distribuzione Automatica Scorte e Riordino](../archivi/articoli-distribuzione-riordino.md) | Nessun deposito è sotto scorta. | Niente. |
| *Scrivi almeno due caratteri da cercare* | Utility: [Chat](../utility/chat.md) | La parola cercata è troppo corta. | Scrivi almeno due lettere. |
| *Scrivi il codice a barre.* | Archivi: [Magazzino, documenti e contenuti dell'articolo](../archivi/articolo-linguette.md) | Hai premuto **Salva** senza codice. | Scrivilo o premi **Genera**. |
| *Scrivi il codice del nuovo articolo.* | Archivi: [Articoli](../archivi/articoli.md) | Il codice è vuoto. | Scrivilo. |
| *Scrivi il nome utente nel tab Generale: e' il nome con cui si entra nel programma.* | Utenti: [Gestione Utenti](../utenti/utenti.md) | Manca il nome utente. | Scrivilo. |
| *Scrivi il numero col prefisso internazionale, per esempio +39 333 1234567.* | Utility: [Impostazioni WhatsApp](../utility/whatsapp.md) | Manca il prefisso. | Aggiungi `+39`. |
| *Scrivi la descrizione del nuovo articolo.* | Archivi: [Articoli](../archivi/articoli.md) | La descrizione è vuota. | Scrivila. |
| *Scrivi la password attuale.* / *La password attuale non e' corretta.* | Utenti: [Gestione Utenti](../utenti/utenti.md) | Cambio della tua password. | Riscrivila. |
| *Scrivi l'email dell'utente: gli arriva li' la password temporanea per il primo accesso.* | Utenti: [Gestione Utenti](../utenti/utenti.md) | Manca l'email. | Scrivila. |
| *Scrivi l'esito del portale.* / *Scegli nell'elenco i record scartati dal portale.* | Moduli di settore: [Gestione Farmaceutica](../settori/farmaceutica.md) | **Segna Scartato** senza esito o senza righe | Completa e ripeti |
| *Scrivi l'ID di caricamento del portale.* / *Scegli nell'elenco almeno un record del file caricato.* | Moduli di settore: [Gestione Farmaceutica](../settori/farmaceutica.md) | **Segna Caricato** senza ID o senza righe | Completa e ripeti |
| *Scrivi solo il nome dell'indirizzo pubblico, per esempio rossi.rsasoftware.cloud, senza https:// né percorso.* | Utility: [Impostazioni WhatsApp](../utility/whatsapp.md) | L'indirizzo non è scritto bene. | Lascia solo il nome. |
| *Se il movimento e' di tipo SCARICO impostare ESISTENZA - sulla causale.* | Inventario: [Chiusura Inventario](../inventario/chiusura.md) | La causale non diminuisce l'esistenza. Un messaggio uguale esiste per il carico. | Correggi la causale. |
| *Se il movimento è di tipo CARICO impostare ESISTENZA +* | Magazzino: [Importa Movimenti da Excel](../magazzino/importa-movimenti.md) | La causale di carico non aggiunge all'esistenza. | Correggi la causale. |
| *Se il movimento è di tipo SCARICO impostare ESISTENZA -* | Magazzino: [Importa Movimenti da Excel](../magazzino/importa-movimenti.md) | La causale di scarico non toglie dall'esistenza. | Correggi la [causale](../archivi/causali-magazzino.md). |
| *Seleziona nella griglia l'articolo da duplicare.* | Archivi: [Articoli](../archivi/articoli.md) | Nessuna riga è selezionata. | Clicca una riga e riprova. |
| *Seleziona prima un documento nell'elenco.* | Contabilità: [Fatture Elettroniche Attive](../contabilita/fatture-elettroniche-attive.md), [Fatture Elettroniche Passive](../contabilita/fatture-elettroniche-passive.md) | Nessun documento scelto. | Clicca una riga. |
| *Selezionare almeno una riga da stampare.* | Contabilità: [Scheda Conto](../contabilita/scheda-conto.md), [Scheda Fornitore](../contabilita/scheda-fornitore.md) | Nessuna riga spuntata. | Premi **Seleziona**. |
| *Selezionare almeno una riga da stampare.* / *Nessuna riga spuntata da esportare.* | Contabilità: [Scheda Cliente](../contabilita/scheda-cliente.md) | Nessuna riga spuntata. | Premi **Seleziona**. |
| *Selezionare almeno un deposito.* | Archivi: [Distribuzione Automatica Scorte e Riordino](../archivi/articoli-distribuzione-riordino.md) | Nessun deposito spuntato. | Spuntane uno. |
| *Selezionare almeno un movimento.* | Contabilità: [Gestione Aggregazioni](../contabilita/aggregazioni.md) | Nessuna riga selezionata. | Seleziona i movimenti. |
| *Selezionare almeno un rapporto da stampare.* (o *da esportare.*) | Contabilità: [Stampa Rapporti](../contabilita/rapporti-contabili.md) | Nessuna casella spuntata. | Spunta un rapporto. |
| *Selezionare almeno un registro.* | Contabilità: [Rinumerazione Protocolli](../contabilita/rinumerazione-protocolli.md) | Nessun registro spuntato. | Spunta un registro. |
| *Selezionare il periodo!* | Contabilità: [Spesometro](../contabilita/spesometro.md) | Periodo non scelto. | Scegli il **Periodo**. |
| *Selezionare prima un articolo.* | Archivi: [Impostazioni Dati Web](../archivi/articoli-dati-web.md) | Non c'è un articolo aperto. | Sceglilo. |
| *Selezionare una causale contabile.* | Contabilità: [Gestione Prima Nota](../contabilita/prima-nota.md) | Manca la causale. | Sceglila. |
| *Selezionare una lettura nella griglia.* | Inventario: [Letture Inventario](../inventario/letture.md) | Non hai scelto una riga. | Cliccane una. |
| *Selezionare una nota di variazione legata all' aggregazione !* | Contabilità: [Gestione Aggregazioni](../contabilita/aggregazioni.md) | La riga non è una nota di variazione collegata. | Scegline una collegata. |
| *Selezionare un canone.* | Vendite: [Fatture ricorrenti](../vendite/fatture-ricorrenti.md) | Nessun canone scelto. | Clicca una riga. |
| *Selezionare un movimento.* / *Selezionare un'integrazione.* | Contabilità: [Dettagli Corrispettivi](../contabilita/dettagli-corrispettivi.md) | Niente di selezionato. | Fai la scelta. |
| *Selezioni prima una distinta.* | Scadenze: [Stampe dello scadenziario](../scadenze/stampe-scadenziario.md) | Nessun assegno scelto. | Clicca la riga. |
| *Senza numero e data del documento ne viene generato uno nuovo: indicare la causale di trasporto.* | Magazzino: [Banchi Conservatori](../magazzino/banchi-conservatori.md) | Manca **Cau. Trasporto**. | Sceglila. |
| *Sequenza errata* | Vendite: [Pos TouchScreen](../vendite/pos-touchscreen.md) | Il tasto non vale in quel momento. | Tocca **C** e ricomincia l'operazione. |
| *Server SMTP non impostato: impossibile procedere.* | Archivi: [Gestione Compleanni](../archivi/compleanni.md) | Manca la posta in uscita. | Vedi [Email e SMS](../utility/email-e-sms.md). |
| *Server SMTP non impostato: impossibile procedere.* | Archivi: [Liste di Mailing](../archivi/liste-di-mailing.md) | Manca la posta in uscita. | Impostala: vedi [Email e SMS](../utility/email-e-sms.md). |
| *Se viene indicato il Codice Fiscale e' necessario indicare la carica!* | Contabilità: [Spesometro](../contabilita/spesometro.md) | Dichiarante senza carica. | Scegli la **Carica**. |
| *Sezione non valida: indicare un valore da 0 a 10.* | Contabilità: [Esportazione Movimenti](../contabilita/esportazione-movimenti.md) | Sezione errata. | Correggila. |
| *Si e' in presenza di resto superiore ai 100,00 €. Vuoi proseguire?* | Vendite: [Vendita al banco](../vendite/vendita-al-banco.md) | Forse hai scritto un importo sbagliato. | Controlla prima di confermare. |
| *Sincronizzati &lt;numero&gt; file su &lt;numero&gt;: connessione persa, i rimanenti saranno scaricati alla prossima sincronizzazione.* | Vendite: [Cruscotto fatture elettroniche](../vendite/cruscotto-fatture.md) | Collegamento interrotto. | Premi di nuovo **Sincronizza**. |
| *Si possono associare al massimo 50 depositi.* | Vendite: [Promozioni Sellout](../vendite/promozioni-sellout.md) | Troppi negozi scelti. | Usa **Abilita su Tutti i Depositi**. |
| *Si può allegare solo un file .rtf.* | Utenti: [Gestione Utenti](../utenti/utenti.md) | Firma in un altro formato. | Salvala in formato .rtf. |
| *Solo un amministratore puo' azzerare il secondo fattore* / *Solo un amministratore gestisce i filtri dei dati degli utenti* | Utenti: [Gestione Utenti](../utenti/utenti.md) | Non sei amministratore. | Chiedi a chi lo è. |
| *Sono state selezionate troppe variazioni di listino. Estratte le ultime &lt;numero&gt; di &lt;numero&gt;.* | Archivi: [Variazioni Listini](../archivi/variazioni-listini.md) | Su più giorni il limite è 5000. | Restringi il periodo. |
| *Sono stati riscontrati &lt;numero&gt; errori* | Vendite: [Invio massivo fatture elettroniche](../vendite/invio-massivo-fatture.md) | I dati non superano i controlli. | **Salta** e correggi. **Forza Invio** trasmette lo stesso, con il rischio di uno scarto. **Abbandona** ferma il lavoro. |
| *Sono stati riscontrati &lt;numero&gt; errori* | Vendite: [Scheda del documento](../vendite/documento.md) | I dati della fattura non superano i controlli. | Leggi l'elenco e correggi. **Forza Export** e **Forza Invio** proseguono lo stesso, con il rischio di uno scarto. |
| *Sono stati spuntati sia carichi sia ordini: si guardano solo i carichi, gli ordini vengono ignorati.* | Archivi: [Conferma Listini](../archivi/conferma-listini.md) | Hai spuntato documenti dei due tipi. | Per gli ordini ripeti l'operazione da soli. |
| *Spuntare almeno un anno.* | Analisi dati: [Grafici Pluriennali](../analisi-dati/grafici-pluriennali.md) | Non hai scelto nessun anno. | Spuntane almeno uno. |
| *Spuntare nell'albero gli elementi di cui vedere gli articoli.* | Archivi: [Tassonomie](../archivi/tassonomie.md) | Nessuna voce spuntata. | Spuntane una. |
| *Spuntare prima le tassonomie a cui collegare gli articoli.* | Archivi: [Tassonomie](../archivi/tassonomie.md) | Hai premuto **Aggiungi** senza voci spuntate. | Spuntane una. |
| *Spunti almeno un documento da confermare.* | Archivi: [Conferma Listini](../archivi/conferma-listini.md) | Nessun documento spuntato. | Spuntane uno. |
| *Stampa definitiva: data, ultima pagina, ultimo rigo e progressivi verranno salvati sulla ditta, e la prossima stampa ripartira' da li'. Continuare?* | Magazzino: [Stampa Registro Sostanze Zuccherine](../magazzino/registro-zuccheri.md) | Hai spuntato **Stampa Definitiva**. | Conferma solo dopo aver controllato la prova. |
| *Stanno per essere prodotti &lt;numero&gt; file, uno per fattura. Vuoi continuare?* | Vendite: [Riepiloghi e statistiche](../vendite/riepiloghi-documenti.md) | Ristampa numerosa. | Conferma o restringi i filtri. |
| *Sugli stessi articoli le provvigioni di &lt;elenco&gt; verranno azzerate.* | Archivi: [Variazione Provvigioni](../archivi/varia-provvigioni.md) | Fa parte della domanda di conferma. | **Annulla** se usi quelle provvigioni. |
| *Su nessuna riga e' stata inserita la quantita' da ordinare!* | Ordini: [Generazione ordini](../ordini/generazione-ordini.md) | **Da Ordinare** è vuota ovunque. | Scrivi le quantità. |
| *Superato limite battuta* | Vendite: [Pos TouchScreen](../vendite/pos-touchscreen.md) | L'importo supera il limite impostato. | Controlla la battuta o le impostazioni. |
| *Su questo articolo non c’è una promozione da modificare.* | Archivi: [Analisi Listino da Vendite/Esistenza](../archivi/analisi-listino.md) | Hai scritto **Data Fine** senza promozione. | Scrivi prima il **Prezzo Vendita**. |
| *Su un ordine evaso o annullato le righe non si segnano da ordinare.* | Vendite: [Scheda del documento](../vendite/documento.md) | Ordine concluso. | Nessuna azione. |
| *Tipo di destinazione rifiuto (Recupero/ Smaltimento) non indicata* | RENTRI: [Gestione Movimenti](../rentri/registro-movimenti.md) | Manca **Op. Recupero** | Indicala |
| *Togliere tutti i &lt;numero&gt; articoli in assortimento sul deposito &lt;deposito&gt;?* | Archivi: [Assortimento Depositi](../archivi/articoli-assortimento.md) | Come sopra, quando la prima riga ha già la spunta. | Conferma. |
| *Trovati &lt;numero&gt; clienti, aggiunti alla lista &lt;numero&gt;.* | Archivi: [Liste di Mailing](../archivi/liste-di-mailing.md) | Esito dell'aggiunta. Chi era già in lista non si ripete. | Niente. |
| *Tutte le righe hanno 0 etichette.* | Casse e bilance: [Gestione e Stampa Frontalini](../casse/frontalini.md) | Hai messo 0 ovunque. | Indica almeno un'etichetta. |
| *Tutte le righe selezionate sono già state annullate!* | RENTRI: [Gestione FIR Digitale](../rentri/fir-digitale.md) | Le righe spuntate non risultano inviate | Scegli una riga inviata |
| *Tutte le righe selezionate sono già state inviate!* | RENTRI: [Gestione FIR Digitale](../rentri/fir-digitale.md) | In **Trasmissione xFIR** non c'è niente da inviare fra le righe spuntate | Scegli altre righe |
| *Tutti i giorni della settimana sono stati esclusi dalla promozione!* | Vendite: [Promozioni Sellout](../vendite/promozioni-sellout.md) | Nessun giorno è spuntato. | Spuntane almeno uno. |
| *Un articolo non puo' essere in relazione con se stesso.* | Archivi: [Magazzino, documenti e contenuti dell'articolo](../archivi/articolo-linguette.md) | Hai scelto lo stesso articolo. | Scegline un altro. |
| *Un componente non puo' essere l'articolo prodotto.* | Magazzino: [Distinte di Produzione](../magazzino/distinte.md) | Hai messo il prodotto fra i suoi componenti. | Togli la riga. |
| *Valori ammessi da 1 a 12, 13 e 99!* | Contabilità: [Comunicazione Trimestrale Operaz. IVA](../contabilita/comunicazione-trimestrale-iva.md) | **Ultimo Mese** errato. | Correggilo. |
| *Valuta Listino diversa dall'Euro! Impossibile importare il listino.* | Archivi: [Importazione Listino](../archivi/importazione-listino.md) | Il file Angaisa non è in euro. | Chiedi al fornitore un file in euro. |
| *Vendita + reso non ammessa* | Vendite: [Pos TouchScreen](../vendite/pos-touchscreen.md) | Vendita e reso nello stesso scontrino. | Fai due scontrini. |
| *Verifica chiusa: nessuna anomalia.* | Magazzino: [Controllo Merci in Entrata](../magazzino/controllo-merci.md) | Tutto quadra. | Puoi contabilizzare. |
| *Verifica effettuata con Successo* | RENTRI: [Gestione FIR Ricevuti](../rentri/fir-ricevuti.md) | Il portale conosce il numero | Controlla che **Annullato** sia **NO** |
| *Verranno scritti &lt;numero&gt; articoli.* | Archivi: [Variazione Listini di Vendita](../archivi/varia-listini.md) | Fa parte della domanda di conferma. | Controlla che il numero sia quello atteso. |
| *Vuoi annullare l'invio del FIR …?* / *Vuoi annullare l'invio dei … FIR selezionati?* | RENTRI: [Gestione FIR Digitale](../rentri/fir-digitale.md) | Conferma di **Annulla** in **Trasmissione xFIR** | **Annulla l'invio** ritira la trasmissione, **Indietro** la lascia |
| *Vuoi attribuire "&lt;voce&gt;" a tutti i &lt;numero&gt; articoli elencati?* | Archivi: [Tassonomie](../archivi/tassonomie.md) | Hai spuntato una voce con articoli in griglia. | **Conferma**, o **No** per cambiare solo la selezione. |
| *Vuoi azzerare la Data Ultimo Inventario sugli articoli?* | Inventario: [Azzeramenti](../inventario/azzeramenti.md) | Conferma per togliere le date. | Dopo, tutti gli articoli risultano non inventariati. |
| *Vuoi cancellare il listino di questo articolo?* | Archivi: [Prezzi e fornitori dell'articolo](../archivi/articolo-prezzi.md) | Hai premuto **Cancella**. | Conferma per togliere il prezzo. |
| *Vuoi cancellare la distinta di &lt;articolo&gt; ? Vanno via tutti i suoi componenti.* | Magazzino: [Distinte di Produzione](../magazzino/distinte.md) | Hai premuto **Elimina**. | Conferma o annulla. |
| *Vuoi chiudere &lt;numero&gt; lotti ?* | Archivi: [Chiusura Lotti](../archivi/articoli-chiusura-lotti.md) | Hai premuto **Chiudi**. | Conferma. |
| *Vuoi chiudere &lt;numero&gt; lotti e azzerarne il residuo con la causale &lt;causale&gt; ?* | Archivi: [Chiusura Lotti](../archivi/articoli-chiusura-lotti.md) | Come sopra, con l'azzeramento. | Conferma. |
| *Vuoi continuare con gli altri documenti?* | Vendite: [Invio massivo fatture elettroniche](../vendite/invio-massivo-fatture.md) | Un documento è stato fermato. | Conferma per passare al successivo. |
| *Vuoi eliminare dal palmare le &lt;numero&gt; letture acquisite?* | Inventario: [Acquisizione ed Esportazione](../inventario/acquisizione.md) | L'acquisizione è riuscita. | Premi **Elimina** per non acquisirle di nuovo. |
| *Vuoi eliminare il formulario selezionato? L'operazione non si può annullare.* | RENTRI: [Gestione FIR Emessi](../rentri/fir-emessi.md), [Gestione FIR Ricevuti](../rentri/fir-ricevuti.md) | Conferma di **Elimina** nell'elenco | **Elimina** cancella il formulario, **Annulla** lo lascia dov'è |
| *Vuoi eliminare il movimento &lt;anno/numero&gt; ?* | Magazzino: [Movimenti di Magazzino](../magazzino/movimenti.md) | Hai premuto **Elimina**. | Conferma: l'esistenza torna com'era. |
| *Vuoi eliminare il movimento selezionato? L'operazione non si può annullare.* | RENTRI: [Gestione Movimenti](../rentri/registro-movimenti.md) | Conferma di **Elimina** | **Elimina** cancella il movimento, **Annulla** lo lascia dov'è |
| *Vuoi eliminare il record selezionato? L'operazione non si può annullare.* | Vendite: [Gestione dei documenti](../vendite/gestione-documenti.md) | Conferma dell'eliminazione. | **Elimina** o **Annulla**. |
| *Vuoi eliminare la copia selezionata dal portale RENTRI? L'operazione non si può annullare.* | RENTRI: [Copie dei FIR cartacei](../rentri/copie-fir-cartaceo.md) | Conferma di **Elimina** in **Copie Caricate** | **Elimina** toglie la copia dal portale, **Annulla** la lascia |
| *Vuoi eliminare la fattura &lt;numero&gt; dall'archivio?* | Contabilità: [Fatture Elettroniche Attive](../contabilita/fatture-elettroniche-attive.md), [Fatture Elettroniche Passive](../contabilita/fatture-elettroniche-passive.md) | Conferma di cancellazione. | Conferma solo se sei sicuro. |
| *Vuoi eliminare l'allegato? L'operazione non si può annullare.* | Archivi: [Gestione Clienti](../archivi/clienti.md) | Hai premuto il cestino su un allegato. | **Elimina** lo cancella, **Annulla** lo conserva. |
| *Vuoi eliminare l'allegato "&lt;nome&gt;"?* | Archivi: [Magazzino, documenti e contenuti dell'articolo](../archivi/articolo-linguette.md) | Stai togliendo un file. | Conferma. |
| *Vuoi eliminare l'allegato selezionato?* | RENTRI: [Gestione FIR Emessi](../rentri/fir-emessi.md), [Gestione FIR Ricevuti](../rentri/fir-ricevuti.md) | Conferma di **Elimina** in **Allegati FIR** | **Elimina** toglie l'allegato, **Annulla** lo lascia |
| *Vuoi eliminare la registrazione n. &lt;numero&gt;?* | Contabilità: [Gestione Prima Nota](../contabilita/prima-nota.md) | Conferma di cancellazione dalla scheda. | Conferma solo se sei sicuro. |
| *Vuoi eliminare l'articolo?* | Archivi: [Scheda dell'articolo](../archivi/articolo-scheda.md) | Hai premuto **Elimina** su un articolo attivo. | Conferma: potrai recuperarlo. |
| *Vuoi eliminare l'articolo? Resta in elenco, in grigio, e puoi recuperarlo dalla sua scheda.* | Archivi: [Articoli](../archivi/articoli.md) | Hai premuto **Elimina** su un articolo attivo. | Conferma: potrai recuperarlo. |
| *Vuoi eliminare la scadenza n. &lt;numero&gt;?* | Scadenze: ["Scadenziario Clienti e Fornitori"](../scadenze/scadenziario.md) | Conferma di cancellazione. | Conferma solo se sei sicuro. |
| *Vuoi eliminare "&lt;voce&gt;"?* | Archivi: [Tassonomie](../archivi/tassonomie.md) | Hai premuto **Elimina**. | Conferma: il messaggio dice quanti collegamenti si perdono. |
| *Vuoi eliminare questa immagine?* | Archivi: [Magazzino, documenti e contenuti dell'articolo](../archivi/articolo-linguette.md) | Stai togliendo una foto. | Conferma. |
| *Vuoi importare i dati della rubrica dai Clienti, Fornitori e Agenti?* | Archivi: [Rubrica](../archivi/rubrica.md) | Hai premuto **Importa**. | Conferma con **Importa**. |
| *Vuoi inserire l'incasso della Fattura?* | Vendite: [Scheda del documento](../vendite/documento.md) | Hai confermato una fattura con pagamento immediato. | **Sì** apre la distinta d'incasso già compilata. |
| *Vuoi interrompere la cancellazione?* | Archivi: [Gestione Listini Fornitori](../archivi/listini-fornitori.md) | Seconda domanda, al contrario della prima. | **Interrompi** per non cancellare, **Continua** per cancellare. |
| *Vuoi inviare di nuovo la conservazione?* | RENTRI: [Conservazione Registro Cronologico](../rentri/conservazione-registro.md) | Il file è già stato inviato | Rispondi **Si** solo se l'invio precedente non è andato a buon fine |
| *Vuoi riaprire &lt;numero&gt; lotti chiusi il &lt;data&gt; ?* | Archivi: [Chiusura Lotti](../archivi/articoli-chiusura-lotti.md) | È il secondo passo. | Conferma. |
| *Vuoi rimandare la Fattura n. &lt;numero&gt; alla prossima sincronizzazione?* | Vendite: [Gestione dei documenti](../vendite/gestione-documenti.md) | Conferma di **Forza Invio**. | Conferma solo se il documento non è arrivato sugli altri dispositivi. |
| *Vuoi rimandare l'anomalia n. &lt;numero&gt; alla prossima sincronizzazione?* | Magazzino: [Anomalie](../magazzino/anomalie.md) | Hai premuto **Forza Invio**. | Conferma se l'altra sede non l'ha ricevuta. |
| *Vuoi spegnere il flag variazioni su &lt;numero&gt; articoli? L’operazione non si può annullare.* | Casse e bilance: [Flag Variazioni Articoli](../casse/flag-variazioni-articoli.md) | Conferma dell'azzeramento. | **Azzera** per procedere, **No** per lasciare tutto com'è. |
| *Vuoi stampare la terza pagina?* | RENTRI: [Gestione FIR Emessi](../rentri/fir-emessi.md) | Domanda prima della stampa | Rispondi secondo le copie che ti servono |
| *Vuoi svuotare la scheda corrente? Le righe non ancora scaricate vanno perse.* | Vendite: [Vendita al banco](../vendite/vendita-al-banco.md) | Hai premuto **Azzera**. | Conferma solo se vuoi rinunciare alla vendita. |
| *Vuoi togliere l'articolo &lt;codice&gt; dalla promozione?* | Magazzino: [Promozioni Sellin](../magazzino/promozioni-sellin.md) | Stai eliminando una riga. | Conferma o annulla. |
| *Vuoi togliere &lt;numero&gt; articoli dalla tassonomia?* | Archivi: [Tassonomie](../archivi/tassonomie.md) | Hai premuto **Rimuovi**. | Conferma: gli articoli restano in archivio. |
| *Vuoi togliere "&lt;voce&gt;" da tutti i &lt;numero&gt; articoli elencati?* | Archivi: [Tassonomie](../archivi/tassonomie.md) | Hai tolto una spunta. | Come sopra. |
| *Vuoi veramente eliminare il PDF acquisito?* | Contabilità: [Fatture Elettroniche Attive](../contabilita/fatture-elettroniche-attive.md), [Fatture Elettroniche Passive](../contabilita/fatture-elettroniche-passive.md) | Conferma di cancellazione del PDF. | Conferma o annulla. |
| *È necessario selezionare una registrazione!* | Contabilità: [Gestione Prima Nota](../contabilita/prima-nota.md) | **Allegati** senza una riga scelta. | Clicca una riga. |
| *È stato generato il documento di Anomalie N. &lt;numero&gt;* | Magazzino: [Controllo Merci in Entrata](../magazzino/controllo-merci.md) | La verifica è chiusa con differenze. | Gestiscilo in [Anomalie](../magazzino/anomalie.md). |
| *È stato selezionato un carico dove non è indicato il numero della fattura.* | Magazzino: [Controllo Merci in Entrata](../magazzino/controllo-merci.md) | Alla verifica serve la fattura. | Usa **Num. Fattura**. |
| *È stato selezionato un carico già verificato e con anomalie.* | Magazzino: [Controllo Merci in Entrata](../magazzino/controllo-merci.md) | La verifica è già stata chiusa. | Apri il documento con **Anomalia**. |
