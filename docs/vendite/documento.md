---
title: Scheda del documento
description: "La scheda unica in cui si compilano, si confermano e si annullano fatture, DDT, ordini, preventivi e tutti gli altri documenti."
percorso: "Vendite ▸ (il tipo di documento) ▸ Gestione ▸ Nuovo o Modifica"
pagina: GestioneFattureEdit.vue
---

# Scheda del documento

Qui compili, controlli ed emetti un singolo documento. La scheda è la stessa per fatture, DDT, ordini, preventivi e tutti gli altri tipi: cambiano solo alcuni campi, descritti in fondo alla pagina.

!!! info "In sintesi"

    - **Dove si trova:** si apre dall'elenco di ogni documento, con **Nuovo** (sulle fatture **Nuova**), **Modifica** o doppio clic. Gli elenchi sono in [Gestione dei documenti](gestione-documenti.md).
    - **Quando si usa:** per scrivere un documento a mano, completarlo, confermarlo, spedirlo o annullarlo.

---

## A cosa serve

ROSSI SRL compra dieci scatole di viti: crei la fattura, scegli il cliente, salvi, aggiungi la riga, controlli i totali e premi **Conferma**. Da quel momento la merce risulta uscita dal magazzino, le scadenze di pagamento sono nello scadenzario e la fattura si può stampare e trasmettere.

Ogni documento attraversa degli **stati**, scritti nella pastiglia accanto al titolo:

| Stato | Significato |
|---|---|
| **SALVATO** / **SALVATA** | Scritto ma non emesso: si modifica liberamente e non ha ancora effetti su magazzino e scadenze. |
| **STAMPATO** / **STAMPATA** | Confermato: ha movimentato magazzino e scadenze. |
| **CONTABILIZZATA**, **FATTURATO**, **EVASO**, **RICEVUTO** | Concluso: registrato in contabilità, trasformato in fattura, consegnato per intero. |
| **PARZIAL. EVASO**, **PARZ. RICEVUTO** | Ordine consegnato o ricevuto solo in parte. |
| **ANNULLATO** / **ANNULLATA** | Senza effetti, ma ancora in archivio con il suo numero. |
| **ORDINE WEB** | Ordine arrivato dal negozio in linea. |

## Prima di cominciare

- Devono esistere il [cliente](../archivi/clienti.md) o il [fornitore](../archivi/fornitori.md), gli [articoli](../archivi/articoli.md) e i [pagamenti](../archivi/pagamenti.md).
- Le [causali di magazzino](../archivi/causali-magazzino.md) (dicono se la merce entra o esce) e le [causali contabili](../archivi/causali-contabili.md) (dicono come si registra il documento in contabilità) arrivano già compilate se sono indicate nella scheda della [ditta](../archivi/ditte.md).

## La schermata

![Scheda del documento: la schermata](../assets/img/vendite/documento.png)

In alto il titolo, con il tipo e il numero del documento, lo stato e i comandi. **Mostra menu** apre a destra le sezioni:

- **Generale**: intestatario, numero, date, pagamento, causali;
- **Righe**: gli articoli;
- **Piede**: trasporto, colli, note (non c'è su preventivi, ricevute fiscali e autofatture, che hanno le note in **Generale**);
- **Totali**: spese, IVA, abbuoni, acconto;
- **Allegati**: i file collegati al documento;
- **Allegati DigitHub** e **Allegati SDI**: solo su fatture e fatture accompagnatorie, i file della fattura elettronica.

Su un documento nuovo alcune sezioni compaiono dopo il primo salvataggio.

## Campi e indicatori

### Generale

| Elemento | Descrizione |
|---|---|
| **Intestatario** | A chi è intestato il documento. Scrivi il codice, oppure cercalo con la lente, il doppio clic o la barra spaziatrice. |
| **Destinatario** | Il luogo di consegna, se diverso dall'intestatario. |
| **Registro** | La lettera della numerazione. Si sceglie solo prima del primo salvataggio; cambiandola, numero e data si ricalcolano. |
| **Nr.** e **Data** | Il numero è proposto e si modifica solo su un documento nuovo. |
| **%Sconto** | Sconto sull'intero documento. |
| **Gruppo** | Un'etichetta libera, utile per filtrare i riepiloghi. |
| **Data Diversa** | La data da cui far decorrere le scadenze, se diversa da quella del documento. |
| **Tipo Vendita** | **N** vendita normale, **T** trasfert, **C** centro servizi, **D** delivery. Per T, C e D vedi [Trasfert e concessionari](trasfert-e-concessionari.md). |
| **Add. Bolli**, **Add. Spese** | Se addebitare al cliente bolli e spese d'incasso. |
| **Tipo Documento** | Sulle fatture il codice per la fattura elettronica: TD01 fattura, TD04 nota di credito, TD24 fattura differita e così via. |
| **Inviata Digithub il**, **Inviata Email il** | Compaiono quando il documento è già stato trasmesso o spedito. |
| **Sezione** | La sezione dei registri IVA, cioè il registro in cui la contabilità annota il documento. |
| **Pagamento**, **Banca**, **Agente** | Proposti dalla scheda del cliente. |
| **Causale Magazzino**, **Causale Contabile** | Decidono i movimenti di magazzino e la registrazione contabile. |
| **Commessa**, **Cen. Costo/Ricavo** | Il lavoro e il centro a cui attribuire il documento. Con **Conferma** passano ai movimenti di magazzino, se la causale di magazzino li gestisce; quelli indicati sulla riga hanno la precedenza. |
| **Raggruppa**, **Pagato**, **Frazionabile**, **Ric. Fiscale**, **Stampa Totali** | È la stessa casella, con un nome diverso secondo il documento: **Raggruppa** su DDT, bolle, consegne terzi e resi, **Pagato** sui buoni di consegna, **Frazionabile** sugli ordini, **Ric. Fiscale** sulle fatture, **Stampa Totali** sui preventivi. |

Quando scegli il cliente il programma propone pagamento, banca, agente e listino. Se la ditta controlla le scadenze sui documenti e il cliente ha rate scadute, si apre la finestra **Scaduto del cliente**.

### Righe

La griglia mostra codice, descrizione, IVA, quantità, colli, prezzo, sconti, totale, lotto e scadenza. Nella finestra di una riga trovi:

| Elemento | Descrizione |
|---|---|
| **Articolo** | Accetta il codice, il codice a barre o il codice del fornitore. |
| **Deposito** | Il magazzino da cui esce la merce. È proposto il tuo deposito preferito. |
| **Descrizione** | ++enter++ va a capo, ++ctrl+enter++ passa al campo dopo, ++f10++ apre le note particolari. |
| **Esistenza** | La giacenza dell'articolo, in sola lettura. |
| **Prezzo** | Proposto dal listino. ++f4++ apre **Listini Articolo**, con tutti i prezzi fra cui scegliere. |
| **% Sc. 1** … **% Sc. 7** | Sconti applicati uno dopo l'altro. |
| **Sc. Merce** | Quantità data in sconto merce, cioè senza farla pagare. |
| **% Provv. Agente**, **% Provv. Capoarea** | Le provvigioni della riga. |
| **Ultime Vendite** | Gli ultimi prezzi fatti al cliente per l'articolo. |
| **Lotto**, **Numeri di Serie** | Per gli articoli che li gestiscono. |
| **Importo** | Il totale della riga. |
| **Commessa**, **Cen. Costo/Ricavo** | Il lavoro e il centro di quella riga, se diversi da quelli del documento. Compaiono solo se la causale di magazzino del documento li gestisce. |

### Piede

| Elemento | Descrizione |
|---|---|
| **Porto**, **Trasporto a Cura**, **Causale Trasporto**, **Aspetto Merci**, **Trasportatore** | I dati di trasporto. **Trasporto a Cura** ammette VETTORE, MITTENTE, DESTINATARIO. |
| **Data Trasporto**, **Ora Trasporto** | L'inizio del trasporto. |
| **N. Spedizione** | Il numero della spedizione del corriere. Si può scrivere anche dopo l'emissione. |
| **Colli**, **Peso**, **U.M.** | Colli e peso della spedizione. |
| **Escludi dall'invio**, **Tipo Invio 730** | Solo sulle fatture: le spese sanitarie da comunicare per il 730 precompilato. |
| **Scadenza Effetti**, **Annotazioni**, **Varie** | Note del documento. |

### Totali

In alto **Totale Documento**, **Tot. da Pagare**, **Imponibile** e **Totale IVA**. Puoi modificare **% Sconto**, **Trasp. Imballo**, **Varie**, **Inc. Effetti**, **Spese (Art. 15)** (spese anticipate per il cliente, senza IVA), **Bolli Effetti**, **Abbuoni** e **Acconto**. Il resto è calcolato: riepilogo IVA, omaggi, ritenuta d'acconto, cassa previdenziale, margini e provvigioni.

## Pulsanti e comandi

Compaiono solo i comandi adatti al tipo e allo stato del documento.

| Comando | Effetto |
|---|---|
| **Salva** | Salva il documento. |
| **Aggiungi Riga** | Inserisce una riga; solo su un documento salvato e non ancora emesso. |
| **Conferma** | Emette il documento: lo porta a STAMPATO, movimenta il magazzino e genera le scadenze. |
| **Esp. PDF** | Produce il PDF. Su DDT, bolle e ordini chiede prima se mostrare gli importi. |
| **Email** | Spedisce il PDF. |
| **Integrazioni FE** | Dati aggiuntivi della fattura elettronica: ordine d'acquisto, contratto, convenzione, CUP e CIG. |
| **Esporta FE** | Solo su fatture e autofatture: scarica il file della fattura elettronica senza trasmetterlo. |
| **Invio FE** | Solo su fatture e autofatture: trasmette la fattura al Sistema di Interscambio (SdI), il servizio dell'Agenzia delle Entrate che la consegna al cliente. |
| **Controlla Esiti** | Mostra le risposte ricevute sulla fattura trasmessa. |
| **Lista Prelievo** | Sugli ordini clienti: l'elenco della merce da preparare. Vedi [Liste di prelievo](liste-di-prelievo.md). |
| **Chiudi Ordine** | Chiude un ordine consegnato in parte e libera la merce ancora impegnata. |
| **Recupera** | Riporta l'ordine a SALVATO. |
| **Annulla Doc.** / **Ripristina** | Annulla il documento, o lo riporta a SALVATO. Spento sui documenti contabilizzati, fatturati o evasi. |

Mentre il programma salva, conferma o annulla il documento, i comandi della scheda restano spenti, compreso **Aggiungi** delle righe: si riaccendono quando ha finito. Intanto puoi aprire un altro documento e lavorarci.

Dopo il primo **Salva** la linguetta in alto prende il nome dell'intestatario. Da quel momento **Nuovo**, nell'elenco, apre un documento vuoto.

Nella sezione **Righe**:

| Comando | Effetto |
|---|---|
| **Aggiungi**, **Modifica**, **Elimina** | Lavorano sulla riga scelta. Su un documento già emesso **Modifica** diventa **Dettagli** e la riga si può solo leggere. |
| **Da Ordinare** | Sugli ordini clienti: segna le righe da ordinare al fornitore. |

Quando scrivi un codice, anche con il lettore di codici a barre, il programma legge descrizione, IVA, unità di misura e prezzo dell'articolo. Puoi premere subito **Salva**: aspetta che arrivino. Se scrivi un altro codice vale l'ultimo. Un prezzo che scrivi tu dopo il codice resta. Se cambi l'articolo, lotto, SSCC, GTIN, scadenza e numeri di serie si svuotano: riscrivili. Se in una riga già salvata torni all'articolo di prima, tornano com'erano; se intanto ne hai scritto uno a mano, resta solo quello.

## Come si fa

### Creare ed emettere un documento

1. Dall'elenco premi **Nuovo** (sulle fatture **Nuova**).
2. In **Generale** scegli l'**Intestatario** e controlla data, pagamento e causali.
3. Premi **Salva**.
4. Premi **Aggiungi Riga**, indica articolo, quantità e prezzo, poi premi **Salva** (++f2++). Ripeti per ogni articolo.
5. Controlla la sezione **Totali**.
6. Premi **Conferma**: lo stato diventa STAMPATO.

Se la ditta contabilizza in automatico, la fattura diventa subito CONTABILIZZATA. Se il pagamento è immediato, il programma ti chiede se registrare l'incasso.

### Correggere un documento già emesso

1. Premi **Annulla Doc.** e conferma: i movimenti di magazzino, le scadenze e le provvigioni vengono stornati.
2. Premi **Ripristina** e conferma: il documento torna SALVATO.
3. Correggi testata e righe e premi **Salva**.
4. Premi **Conferma**: il documento è di nuovo STAMPATO e i movimenti sono rifatti.

!!! warning "Fatture già trasmesse"

    Una fattura elettronica già consegnata non si corregge così: serve una nota di credito, che crei dall'[elenco delle fatture](gestione-documenti.md).

### Spedire un documento per email

1. Apri il documento confermato e premi **Email**.
2. Controlla destinatario, oggetto e testo.
3. Invia: sulle fatture compare la fascia **Inviata Email il** con la data.

### Trasmettere la fattura elettronica

1. Apri la fattura confermata e premi **Invio FE**.
2. Controlla **Formato** e destinatario: serve il **Codice Destinatario** (7 caratteri), l'**Univoco IPA** (6 caratteri, per gli enti pubblici) o la **PEC**. Su un'autofattura il programma propone quelli della tua ditta.
3. Premi **Invia** (++f2++): compare la fascia **Inviata Digithub il** con la data.
4. Più tardi premi **Controlla Esiti** per leggere la risposta.

!!! warning "La trasmissione non si annulla"

    Una fattura trasmessa non si può ritirare. Per spedirne molte insieme usa [Invio massivo fatture elettroniche](invio-massivo-fatture.md).

### Aggiungere CIG, CUP o il riferimento a un ordine

1. Apri la fattura e premi **Integrazioni FE**.
2. Premi **Nuova Integrazione** e scegli il **Tipo**, per esempio **Ordine Acquisto**, **Contratto**, **Convenzione**, **Doc. di Trasporto** o **Causale**.
3. Compila i campi, fra cui **Codice CUP** e **Codice CIG**.
4. Premi **Salva** (++f2++): l'integrazione compare nell'elenco ed entrerà nel file della fattura.

### Leggere gli esiti

1. Premi **Controlla Esiti**: si apre **Esiti Fattura Elettronica**, con data, stato e messaggio di ogni risposta.
2. Se l'elenco è vuoto premi **Sincronizza** (solo per gli utenti autorizzati): scarica le risposte, può servire un minuto.
3. Premi **Visualizza Esito** per leggere il file scelto, o **Salva Esito** per scaricarlo.

### Annullare un documento

1. Premi **Annulla Doc.**
2. Leggi la domanda e conferma: lo stato diventa ANNULLATO.

!!! warning "Se ci sono già incassi"

    L'annullamento storna magazzino, scadenze e provvigioni, ma non gli incassi già registrati: devi correggere tu lo [scadenziario](../scadenze/scadenziario.md), a meno di confermare di nuovo il documento.

### Chiudere un ordine consegnato in parte

1. Apri l'ordine. Deve essere parzialmente evaso e avere la spunta **Frazionabile**.
2. Premi **Chiudi Ordine** e conferma con **Chiudi**: la merce non consegnata non risulta più impegnata.

### Fattura { #fattura }

Il **Tipo Documento** decide se è una fattura, una nota di credito, una parcella o un'autofattura. In più rispetto agli altri tipi: le spese sanitarie nel **Piede**, i comandi della fattura elettronica e la spunta **Ric. Fiscale**. Si trasforma in registrazione contabile con [Contabilizza](contabilizza.md).

### Fattura accompagnatoria { #fattura-accompagnatoria }

È una fattura che viaggia con la merce e fa anche da documento di trasporto: nel **Piede** trovi i dati di trasporto e **N. Spedizione**. Non ha i comandi **Esporta FE** e **Invio FE**.

### DDT { #ddt }

Il documento di trasporto accompagna la merce, che si fattura dopo. Può essere intestato a un cliente o a un fornitore: sul documento salvato puoi passare dall'uno all'altro con **C/F**. **Raggruppa** permette di riunirlo ad altri DDT in un'unica fattura. Si fattura con [Emissione fatture](emissione-fatture.md). **Esp. PDF** chiede se mostrare gli importi.

### Bolla di accompagnamento { #bolla }

Si compila come il DDT e si fattura allo stesso modo. In fattura elettronica però non viene riportato il suo riferimento, come accade invece per i DDT.

### Buono di consegna { #buono }

Registra una consegna veloce. Può diventare una fattura o un DDT, sempre da [Emissione fatture](emissione-fatture.md).

### Fattura pro forma { #pro-forma }

È un'anticipazione della fattura, senza valore fiscale. **Tipo Documento** ammette FATTURA PRO FORMA, NOTA CREDITO PRO FORMA, FATTURA ACC. PRO FORMA, NOTA DEBITO PRO FORMA, PARCELLA ACC. PRO FORMA e PARCELLA PRO FORMA. Movimenta magazzino e scadenze solo se la ditta è impostata così.

### Ricevuta fiscale { #ricevuta }

Non ha **Piede**: le note stanno in **Generale**, nel riquadro **Note Varie**. Si registra in contabilità con [Contabilizza](contabilizza.md).

### Preventivo { #preventivo }

Non movimenta nulla e non ha causali. Ha **Data Apertura**, **Scadenza**, **Tipo Offerta** (VENDITA, RIPARAZIONE, MANUTENZIONE, INSTALLAZIONE), **Esito** (APERTO, NEGATIVO, POSITIVO), **Prez. iva inclusa** e **Stampa Totali**. Nel riquadro **Dati del Preventivo** scrivi **All'attenzione**, **Oggetto**, **Consegna**, **Imballo**, **Resa**, **Garanzia** e **Note**. Non ha **Piede**. L'email parte solo dopo la conferma.

### Ordine cliente { #ordine }

La conferma impegna la merce: resta in magazzino, ma risulta promessa al cliente. Ha **Consegna** (la data prevista) e **Frazionabile**, che permette di consegnare in più volte. Non ha la causale contabile. In più trovi **Lista Prelievo**, **Chiudi Ordine**, **Recupera** e, nelle righe, **Da Ordinare**. Diventa fattura con [Emissione fatture](emissione-fatture.md). Vedi anche [Ordini clienti](../ordini/ordini-clienti.md).

### Ordine a fornitore { #offerta-fornitore }

È intestato a un fornitore e si consegna a un indirizzo della tua ditta. **Frazionabile** arriva dalla scheda del fornitore. Gli stati finali sono RICEVUTO e PARZ. RICEVUTO. Vedi [Ordini a fornitori](../ordini/ordini-fornitori.md).

### Richiesta d'offerta { #richiesta-offerta }

Chiede un prezzo a un fornitore. Ha **V/S Offerta**, con numero e data dell'offerta ricevuta, la data **Ricevuta** e **Condizioni**; non ha la causale contabile. Vedi [Richieste d'offerta](../ordini/richieste-offerta.md).

### Ordine ricorrente { #ordine-ricorrente }

È il modello da cui nascono ordini uguali a scadenze fisse. Il **Giro Agente** è obbligatorio; non ha la causale contabile. Vedi [Ordini ricorrenti](../ordini/ordini-ricorrenti.md).

### Autofattura e integrazione { #autofattura }

L'**autofattura**, a un fornitore, è una fattura che emetti tu al posto suo. L'**integrazione** è lo stesso documento intestato a un cliente. La causale di magazzino deve restare vuota e manca il **Piede**. Si registra con [Contabilizza](contabilizza.md).

### Reso da cliente { #reso }

La merce che il cliente restituisce. Si chiude con una nota di credito, emessa da [Emissione fatture](emissione-fatture.md).

### DDT consegne terzi { #ddt-conto-terzi }

Merce consegnata al tuo cliente da un concessionario per conto tuo. Si fattura al cliente e dà luogo a una nota di credito al concessionario, sempre da [Emissione fatture](emissione-fatture.md).

## Controlli e messaggi

Se qualcosa non va, il programma apre una finestra che dice che il documento non è stato salvato o confermato, con gli elenchi *Da correggere prima di procedere:* e *Da verificare:*. Vanno sistemati tutti: non si può proseguire lo stesso.

Se nel frattempo hai aperto un altro documento, il titolo della finestra comincia con il documento a cui si riferisce, per esempio *Fattura n. 5/A: Conferma non riuscita*. Vale anche per la domanda sull'incasso, *Fattura n. 5/A: Incasso*.

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Manca Intestatario Documento* | Nessun intestatario. | Scegli cliente o fornitore. |
| *Manca il Giro Agente* | Ordine ricorrente senza giro. | Indica il **Giro Agente**. |
| *Manca Causale Magazzino* / *Manca Causale Contabile* | Causale vuota. | Indicala in **Generale**. |
| *La causale di magazzino non deve essere indicata* | Autofattura con causale di magazzino. | Svuota il campo. |
| *La Causale di Magazzino non è in Relazione corretta con i Clienti o i Fornitori.* | Causale per fornitori su un documento a cliente, o viceversa. | Scegli un'altra causale. |
| *Il registro della Causale Contabile non è Valido* | Causale contabile non adatta. | Scegli una causale delle vendite. |
| *Indicare il tipo di pagamento !* | Manca il pagamento. | Compila **Pagamento**. |
| *Il tipo di pagamento non e' stato impostato: sara' richiesto al momento della fatturazione.* | Ordine senza pagamento. | Puoi proseguire; indicalo prima di fatturare. |
| *Il cliente selezionato risulta non più attivo !* | Cliente disattivato. | Controlla la scheda del cliente. |
| *E' stato superato il Fido concesso al Cliente (&lt;fido&gt;) per l' importo di &lt;importo&gt;* | Il cliente ha superato il credito che gli concedi. | Incassa, oppure alza il fido nella scheda del cliente. |
| *Deposito &lt;numero&gt;  Articolo &lt;codice&gt; - Esistenza insufficiente per poter effettuare la vendita!* | Nella scheda della ditta è attivo **Blocca Scarico senza Giacenza** e nel deposito della riga non c'è abbastanza merce. Il documento non viene confermato. | Riduci la quantità, cambia deposito o registra prima il carico. |
| *La data di consegna non puo' essere precedente alla data del documento.* | Data **Consegna** errata. | Correggila. |
| *E' necessario indicare prima l'articolo!* | Riga senza articolo. | Indica l'articolo. |
| *E' necessario selezionare una riga!* | Nessuna riga scelta. | Clicca una riga. |
| *Il Codice Iva non è valido o disponibile.* / *Il codice del Deposito non è valido o disponibile.* | Codice inesistente nella riga. | Sceglilo con la lente. |
| *I Dati del documento non possono essere modificati.* | Documento già emesso. | Annullalo e ripristinalo, poi correggi. |
| *La riga non è stata salvata: l'articolo &lt;codice&gt; non è stato letto. Premi di nuovo Salva per riprovare.* | Hai premuto **Salva** sulla riga, ma l'articolo non si è potuto leggere: la connessione si è interrotta o non c'è stata risposta entro 10 secondi. | Premi di nuovo **Salva**: l'articolo si rilegge. Se il messaggio torna, controlla la connessione. |
| *La riga non è stata salvata: i dati dell'articolo non sono arrivati. Controlla il prezzo e premi di nuovo Salva.* | L'articolo c'è, ma il suo prezzo non è arrivato. | Controlla prezzo e sconti, scrivili se mancano e premi di nuovo **Salva**: la riga si registra come la vedi. |
| *Il documento non è stato salvato: il ricalcolo dei totali non è riuscito. Riprova con Salva.* / *Il documento non è stato salvato: il ricalcolo dei totali non risponde. Riprova con Salva.* | Hai premuto **Salva** mentre i totali si ricalcolavano, e il ricalcolo si è interrotto o non ha risposto entro 10 secondi. | Premi di nuovo **Salva**: il ricalcolo si ripete da solo. Se il messaggio torna, controlla la connessione. |
| *Il documento è bloccato. Per eseguire la stampa il documento deve essere sbloccato!* | Il documento è in uso. | Attendi che venga chiuso e riprova. |
| *Il record è stato modificato da un altro nodo della rete.* | Un collega lo ha salvato mentre lo avevi aperto. | Riaprilo e ripeti la modifica. |
| *Il documento non e' ancora stato stampato: non puo' essere inviato per email.* | Documento non confermato. | Premi prima **Conferma**. |
| *Per il documento risultano già incassi (o pagamenti) per &lt;importo&gt; Euro. Se continui con l' operazione e non ristampi il documento, devi correggere manualmente lo scadenzario.* | Annulli un documento già incassato. | **Annulla comunque** solo se poi correggi lo scadenzario. |
| *&lt;documento&gt; n. &lt;numero&gt;: Conferma non riuscita* / *&lt;documento&gt; n. &lt;numero&gt;: Annullamento non riuscito* | L'operazione su un documento che non è più a video non è andata a buon fine. | Riapri quel documento, leggi il motivo nella finestra e ripeti. |
| *Vuoi inserire l'incasso della Fattura?* | Hai confermato una fattura con pagamento immediato. | **Sì** apre la distinta d'incasso già compilata. |
| *Su un ordine evaso o annullato le righe non si segnano da ordinare.* | Ordine concluso. | Nessuna azione. |
| *Indicare il Codice Destinatario o la PEC.* | Manca il recapito elettronico. | Compila uno dei due. |
| *La fattura risulta già consegnata: un nuovo invio sarà scartato come duplicato. Per correggerla emetti una nota di credito.* | Fattura già arrivata al cliente. | Premi **Annulla**. |
| *La fattura è già stata inviata e l'esito non è ancora arrivato: un nuovo invio sarà quasi certamente scartato come duplicato.* | Risposta non ancora ricevuta. | Premi **Annulla** e attendi l'esito. |
| *Sono stati riscontrati &lt;numero&gt; errori* | I dati della fattura non superano i controlli. | Leggi l'elenco e correggi. **Forza Export** e **Forza Invio** proseguono lo stesso, con il rischio di uno scarto. |

## Note

Su un trasfert (**Tipo Vendita** T) gli articoli devono avere un fornitore in comune: se manca, il programma avvisa con *DDT Trasfert*.

## Vedi anche

- [Gestione dei documenti](gestione-documenti.md)
- [Emissione fatture](emissione-fatture.md)
- [La prima fattura](../come-si-fa/prima-fattura.md)
- [Dall'ordine alla fattura](../come-si-fa/dall-ordine-alla-fattura.md)
