---
title: Gestione Prima Nota
description: "Elenco delle registrazioni contabili e scheda per inserirle e modificarle."
percorso: "Contabilità ▸ Gestione Prima Nota"
pagina: GestionePrimaNotaView.vue
---

# Gestione Prima Nota

Qui si inseriscono, si cercano e si correggono le registrazioni contabili: fatture, corrispettivi, incassi, pagamenti e giroconti.

!!! info "In sintesi"

    - **Dove si trova:** Contabilità ▸ Gestione Prima Nota.
    - **Quando si usa:** ogni volta che un documento o un movimento di denaro va registrato o controllato.

---

## A cosa serve

Ogni registrazione parte da una causale contabile (il tipo di operazione: fattura d'acquisto, incasso, giroconto…), che prepara le righe dei conti e, per le fatture, le righe IVA. Per esempio, scegliendo una causale d'acquisto indichi il fornitore, il numero della fattura, l'imponibile per codice IVA: le righe in dare e avere si compongono da sole e devi solo controllare che la squadratura sia zero.

## Prima di cominciare

- Il piano dei conti: [Piano dei conti](../archivi/piano-dei-conti.md).
- Le [Causali contabili](../archivi/causali-contabili.md).
- Le anagrafiche di [Clienti](../archivi/clienti.md) e [Fornitori](../archivi/fornitori.md), le [Aliquote IVA](../archivi/aliquote-iva.md) e i [Pagamenti](../archivi/pagamenti.md).

## La schermata

![Gestione Prima Nota: la schermata](../assets/img/contabilita/prima-nota.png)

L'elenco **Gestione Prima Nota** ha in alto i comandi, la casella **Cerca** e il pulsante a imbuto che apre i filtri. In fondo alle colonne **Dare** e **Avere** ci sono le somme. Le righe dei fornitori sono in rosso, quelle senza cliente né fornitore in verde.

La scheda della registrazione ha una parte in alto con i dati generali e, sotto, la griglia **Movimenti Contabili**. Dopo il primo salvataggio si aggiunge la linguetta **Allegati**.

## Campi e indicatori

### Elenco

| Elemento | Descrizione |
|---|---|
| **Codice**, **Data** | Numero e data della registrazione. |
| **Numero Doc.**, **Data Doc.**, **Totale Doc.** | Estremi del documento registrato. |
| **Sez.**, **Cau.**, **Descrizione** | Sezione (la suddivisione dei registri IVA, per attività o serie di numerazione), causale e sua descrizione. |
| **Cod.**, **Cliente/Fornitore** | Il cliente o fornitore della registrazione. |
| **Verif.** | Segno verde: *Registrazione verificata*. Bandierina: *Registrazione da verificare*. |
| **Registro** | Il registro fiscale della registrazione. |
| **Analitica** | *Analitica completa*, oppure un avviso *Righe senza centro di costo o commessa: &lt;numero&gt;*. |
| **Rel.** | C = cliente, F = fornitore, N = nessuno. |

Su schermi stretti alcune colonne non compaiono.

### Filtri

| Elemento | Descrizione |
|---|---|
| **Codice Iniziale**, **Codice Finale** | Intervallo dei numeri di registrazione. |
| **Data Iniziale**, **Data Finale** | Periodo; in partenza gli ultimi 7 giorni. |
| **Riferimento** | **DATA REGISTRAZIONE** o **DATA DOCUMENTO**: a quale data si applica il periodo. |
| **Registro**, **Sezione**, **Causale** | Restringono l'elenco. Se il tuo utente è legato a una sezione, **Sezione** è già compilata e bloccata. |

I filtri si applicano appena cambi un valore.

### Scheda della registrazione

| Elemento | Descrizione |
|---|---|
| **Numero** | Assegnato dal programma. |
| **Causale** | Obbligatoria; si cerca con la lente, con doppio clic o con la barra spaziatrice. Non si cambia su una registrazione salvata. |
| **Sezione**, **Protocollo**, **Data** | Il protocollo si propone da solo. |
| **Competenza IVA** | Periodo corrente o precedente. |
| **N. Documento**, **Data Documento** | Estremi del documento. |
| **Registrazione da Verificare** | Segna la registrazione da ricontrollare. |
| **Escludi da Spesometro** | Disponibile con le causali IVA. |
| **Cliente** / **Fornitore**, **Pagamento**, **Decorrenza Pagamento** | Compaiono con le causali in relazione con clienti o fornitori. |
| Griglia **IVA** | **Cod. IVA**, **Imponibile**, **Aliquota**, **Imposta**, **% Inded.** |
| **Totale Dare**, **Totale Avere**, **Totale Documento**, **Totale Arrotondamento** | Totali; il totale documento si può digitare nelle registrazioni con IVA. |
| **Squadratura** | Differenza fra dare e avere, evidenziata se non è zero. |
| **Importo Valuta**, **Descrizione Valuta** | Nei registri CEE. |

Nella griglia **Movimenti Contabili** ogni riga ha **Conto** (mastro, conto, sottoconto), **Descrizione**, **Caus.**, **Integrazione Causale**, **N. Doc.**, **Importo**, **D/A**, **Comp.**, **Ana.**, **C. Costo** e **Commessa**. Le righe in dare sono in rosso.

## Pulsanti e comandi

### Elenco

| Comando | Effetto |
|---|---|
| **Aggiungi** | Nuova registrazione. |
| **Modifica** | Apre la registrazione selezionata. |
| **Elimina** | Cancella la registrazione selezionata, dopo conferma. |
| **Allegati** | Allegati della registrazione selezionata. |
| **Stampa** | Stampa i movimenti scelti dai filtri. |
| **Esp. Excel** | Esporta tutti i movimenti filtrati. |

### Scheda

| Comando | Effetto |
|---|---|
| **Salva** | Registra. |
| **Nuovo** | Passa a una registrazione vuota. |
| **Elimina** | Cancella la registrazione. |
| **Integrazioni** | **Integrazioni Spesometro**: documento riepilogativo, autofattura, reverse charge, noleggio o leasing, tipo di operazione. |
| **Cointestatari** | Sulle fatture emesse salvate: vedi [Cointestatari Fatture](cointestatari-fatture.md). |
| **Corrispettivi** | Sui corrispettivi salvati: **Integrazione Corrispettivi**, vedi [Dettagli Corrispettivi](dettagli-corrispettivi.md). |
| **Elenco** | Torna all'elenco. |

Mentre il programma salva o elimina la registrazione, i comandi della scheda restano spenti: si riaccendono quando ha finito. Resta acceso solo **Elenco**.

Dopo il primo **Salva** la linguetta in alto prende il numero della registrazione. Da quel momento **Nuovo**, o **Aggiungi** nell'elenco, apre una registrazione vuota.

## Come si fa

### Registrare una fattura

1. Premi **Aggiungi**: si apre la scheda vuota.
2. Scegli la **Causale**: compaiono i riquadri previsti e le righe dei conti.
3. Controlla **Data**, **N. Documento** e **Data Documento**.
4. Scegli il **Cliente** o il **Fornitore** e il **Pagamento**.
5. Nella griglia **IVA** inserisci codice e imponibile (oppure digita il **Totale Documento**).
6. Controlla le righe dei movimenti e che la **Squadratura** sia zero.
7. Premi **Salva**.
8. Se il pagamento prevede rate si apre **Dettaglio Scadenze**: controlla **Causale**, **Banca**, date e importi e premi **Salva** prima di aprire un'altra registrazione.
9. Se la causale richiede allegati, rispondi alla domanda *Vuoi inserire allegati?*.

### Completare una riga dei movimenti

1. Clicca la cella da modificare.
2. Con doppio clic o con la barra spaziatrice apri la ricerca di mastro, conto, sottoconto (sotto i mastri clienti e fornitori si cercano le anagrafiche), causale, centro di costo o commessa.
3. Doppio clic su **Integrazione Causale** apre l'integrazione della descrizione; su **Comp.** apre **Dettaglio Competenze** (ratei e risconti); su **Ana.** apre il dettaglio di centri di costo e commesse, se la causale li chiede.

### Ripartire un ricavo o un costo su più periodi

1. Doppio clic sulla cella **Comp.** della riga.
2. Indica **Descrizione**, **Importo**, **Data Inizio**, **Data Fine**, **Tipologia** (rateo o risconto, attivo o passivo) e **Calcolo** (**GIORNI** o **MESI**).
3. Controlla la **Ripartizione per anno** e salva.

### Allegare un file

1. Salva la registrazione.
2. Apri la linguetta **Allegati** (dall'elenco: **Allegati**).
3. Aggiungi il file: compare nella griglia con descrizione, nome, data e dimensione.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Selezionare una causale contabile.* | Manca la causale. | Sceglila. |
| *Il Totale delle scadenze non corrisponde al Totale previsto.* | In **Dettaglio Scadenze** la somma degli importi non è il totale da pagare. | Correggi gli importi delle rate. |
| *La descrizione della causale è obbligatoria.* | Descrizione vuota. | Scrivila. |
| *Indicare la modalità di pagamento.* | Registrazione di un fornitore senza pagamento. | Scegli il **Pagamento**. |
| *Indicare la sezione.* / *Indicare la data di registrazione.* | Campo mancante. | Compilalo. |
| *La data di registrazione non può essere precedente alla data del documento.* | Date incoerenti. | Correggi una delle due. |
| *Anno di registrazione non valido.* | Data con un anno prima del 1980. | Correggi la data. |
| *Indicare il cliente.* / *Indicare il fornitore.* | Manca l'intestatario. | Sceglilo. |
| *Indicare almeno una riga IVA.* | Causale IVA senza righe IVA. | Compila la griglia **IVA**. |
| *Riga IVA n. &lt;numero&gt;: indicare il codice IVA per l'imponibile/imposta digitati.* | Importo senza codice IVA. | Scegli il codice. |
| *Riga movimento n. &lt;numero&gt;: indicare il conto.* (oppure *indicare il sottoconto.*, *indicare Dare/Avere.*) | Riga incompleta. | Completa la riga. |
| *La data di registrazione non appartiene all'esercizio corrente.* | La ditta lavora su un solo esercizio. | Usa una data dell'esercizio. |
| *La data è esterna all'esercizio corrente. Vuoi continuare?* | Data di un altro anno. | **Sì, continua** solo se è voluto. |
| *Il movimento risulta squadrato. Vuoi salvarlo comunque?* | Dare e avere diversi. | **Annulla** e correggi, di norma. |
| *E' gia' stato registrato un documento con lo stesso numero il &lt;data&gt;. Vuoi continuare?* | Possibile registrazione doppia. | Controlla in elenco prima di continuare. |
| *Il cliente selezionato risulta cessato ! Vuoi continuare?* | Cliente cessato. | Verifica l'intestatario. |
| *La data indicata ricade in un esercizio con chiusura effettuata! Vuoi continuare?* | L'esercizio è già chiuso. | Vedi [Chiusura esercizio](../utility/chiusura-esercizio.md). |
| *Il movimento risulta esportato al consulente. Prendere nota delle modifiche apportate e segnalarle.* | La registrazione era già stata passata al consulente. | Comunicagli la modifica. |
| *Problema su contabilita' analitica alla riga n. &lt;numero&gt;* | Ripartizione su centri di costo o commesse non valida. | Riapri il dettaglio della riga. |
| *Vuoi eliminare la registrazione n. &lt;numero&gt;?* | Conferma di cancellazione dalla scheda. | Conferma solo se sei sicuro. |
| *È necessario selezionare una registrazione!* | **Allegati** senza una riga scelta. | Clicca una riga. |
| *Nessun movimento da esportare.* | I filtri non trovano registrazioni. | Allarga i filtri. |
| *Manca la data di scadenza della rata &lt;numero&gt;.* | Rata senza data. | Inserisci la data. |
| *La registrazione n. &lt;numero&gt; è salvata, ma le sue scadenze non sono state confermate: vanno inserite nello scadenzario.* | Hai aperto un'altra registrazione, o chiuso la scheda, prima di confermare **Dettaglio Scadenze**. | Inserisci le rate nello [Scadenziario](../scadenze/scadenziario.md). |
| *La registrazione non è stata salvata: il ricalcolo dei totali non è riuscito. Riprova con Salva.* / *La registrazione non è stata salvata: il ricalcolo dei totali non risponde. Riprova con Salva.* | Hai premuto **Salva** mentre i totali si ricalcolavano, e il ricalcolo si è interrotto o non ha risposto entro 10 secondi. Se la registrazione è nuova il messaggio dice *La registrazione nuova*; se intanto ne hai aperta un'altra, ne riporta il numero. | Premi di nuovo **Salva**: il ricalcolo si ripete da solo. Se il messaggio torna, controlla la connessione. |

## Note

!!! warning

    La cancellazione di una registrazione non si può annullare.

## Vedi anche

- [Fatture elettroniche passive](fatture-elettroniche-passive.md)
- [Scheda cliente](scheda-cliente.md)
- [Scadenziario](../scadenze/scadenziario.md)
- [Causali contabili](../archivi/causali-contabili.md)
