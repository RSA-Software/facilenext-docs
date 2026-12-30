---
title: Gestione Fornitori
description: "L'elenco dei fornitori e la scheda con dati fiscali, condizioni di acquisto, ordini e contabilità."
percorso: Archivi ▸ Fornitori ▸ Gestione Fornitori
pagina: FornitoriView.vue
---

# Gestione Fornitori

Qui registri le aziende da cui compri merce e servizi. La scheda raccoglie i dati anagrafici, le condizioni di acquisto e la situazione contabile.

!!! info "In sintesi"

    - **Dove si trova:** Archivi ▸ Fornitori ▸ Gestione Fornitori
    - **Quando si usa:** prima del primo ordine o carico di merce da un fornitore, e quando un suo dato cambia

---

## A cosa serve

I dati della scheda vengono proposti negli ordini, nei carichi di merce e nelle registrazioni contabili: pagamento, banca, causale, conto di costo.

Esempio: per il fornitore dell'energia elettrica indichi in **Contropartita abituale** il conto *Energia elettrica*. Quando ne contabilizzi le fatture, il costo va da solo su quel conto.

## Prima di cominciare

- I [tipi di pagamento](pagamenti.md) e le [banche](banche.md).
- Se vuoi la registrazione automatica del costo, il [piano dei conti](piano-dei-conti.md) e le [causali contabili](causali-contabili.md).

## La schermata

![Gestione Fornitori: la schermata](../assets/img/archivi/fornitori.png)

**L'elenco** mostra codice, immagine, ragione sociale, sede, telefono e, se la finestra è abbastanza larga, partita IVA, email e codice fiscale. Il doppio clic apre la scheda.

**La scheda** ha in alto la fascia con i comandi. **Mostra menu** apre il menu laterale con le linguette:

| Gruppo | Linguette |
|---|---|
| **Anagrafica** | Generale, Impostazioni, Note, Allegati |
| **Indirizzi** | Destinazioni |
| **Persone** | Titolare/Rappr. Legale |
| **Contabilità** | Totali, Scadenze, Contabilità |
| **Documenti** | D.D.T., Ordini, Rich. Offerta |
| **Attività** | Gruppi, Vendite |
| **Rentri** | Rentri |

Su un fornitore nuovo trovi solo **Generale** e **Impostazioni**: le altre compaiono dopo il primo salvataggio.

## Campi e indicatori

### Linguetta Generale

| Elemento | Descrizione |
|---|---|
| **Codice** | Il programma propone il primo libero e puoi scriverne un altro; dopo il primo salvataggio non cambia. |
| **Rag. Sociale 1 / Cognome** | Obbligatorio, fino a 45 caratteri. |
| **Rag. Sociale 2 / Nome** | Il seguito della ragione sociale, o il nome. |
| **Tipo Persona**, **Sesso** | FISICA o GIURIDICA; il sesso vale solo per le persone fisiche. |
| **Tipo** | GENERICO, MATERIE o SERVIZI: che cosa ti fornisce. |
| **Partita IVA**, **Codice Fiscale** | I dati fiscali. |
| **Albo Rentri** | L'iscrizione all'albo per chi tratta rifiuti. |
| **Ditta Individuale**, **In Liquidazione** | La situazione dell'azienda. |
| **Indirizzo**, **Città**, **CAP**, **Prov.**, **Naz.** | La sede. Con un comune presente in archivio CAP e provincia si compilano da soli. |
| **% Sconto** | Lo sconto abituale che ti riconosce. |
| **% Provvig. 1**, **% Provvig. 2** | Le percentuali di competenza sui trasferimenti di merce. |
| **Listino** | Il [listino fornitore](listini-fornitori.md) da cui si prendono i costi. |
| **Agg. Cliente** | Il codice con cui la stessa azienda è registrata fra i [clienti](clienti.md): serve per compensare crediti e debiti. |
| **Registro DDT** | Il registro atteso sui documenti di trasporto con merce di questo fornitore. Se nel documento ne usi un altro compare un avviso. |
| Telefoni, **Cellulare**, **Fax**, **Email**, **PEC**, **Sito Web** | I recapiti. |
| **Riferimento**, **Note** | La persona di contatto e un'annotazione breve. |
| **Pagamento**, **Banca**, **Trasportatore** | Le condizioni proposte nei documenti. |
| **Categoria Economica**, **Zona**, **Tipo Attività**, **Natura Giuridica** | Classificazioni per filtri e stampe. |
| **Nota Trasferimento** | Una descrizione fissa riportata nei documenti che contengono articoli di questo fornitore. |

### Linguetta Impostazioni

| Elemento | Descrizione |
|---|---|
| **Cod. Aggancio** | Il codice che identifica il fornitore negli scambi con altri programmi. |
| **Destinazione Diversa** | Un indirizzo scelto fra le destinazioni del fornitore. |
| **Lingua Doc.** | La nazione che decide la lingua dei documenti. |
| **Template Ordini**, **Tipo Ordine** | Il numero del modello e il formato del file con cui mandi gli ordini. |
| **Causale Contabile** | Il tipo di registrazione usato per le sue fatture. |
| **Contropartita abituale** | Il conto di costo delle sue fatture: mastro, conto e sottoconto. |
| **Dati Societari** | Natura giuridica, regime fiscale, iscrizione al Registro delle Imprese, capitale sociale. |
| **Passaporto Fitosanitario** | Il numero del passaporto delle piante, per chi vende prodotti ortofrutticoli e vivai. |
| **Persona Fisica** | Luogo e data di nascita, documento d'identità. |
| **Codici Aggancio Fatture Elettroniche** | Fino a tre righe: in **Tipo Codice XML** il nome che il fornitore dà al codice nelle sue fatture, in **Codice Facile** a quale codice dei tuoi articoli corrisponde (PRINCIPALE, CODICE A BARRE, CODICE ARTICOLO FORNITORE). |
| **Escludi da Comunicazioni IVA** | Toglie il fornitore dagli elenchi IVA. |
| **Forza Esportazione** | Comprende sempre il fornitore nelle esportazioni. |
| **Ordine Frazionabile** | L'ordine può essere consegnato in più volte. |
| **Non Iscritto R.E.A.** | Il fornitore non è iscritto al repertorio economico della Camera di Commercio. |

Se nella ditta è attiva la gestione farmaceutica compaiono **Tipo Destinatario** e **Cod. Ministeriale**.

### Le altre linguette

| Elemento | Descrizione |
|---|---|
| **Note**, **Allegati** | Un testo libero, con un pulsante **Salva** proprio, e i file legati al fornitore. |
| **Destinazioni** | Gli altri indirizzi del fornitore, per esempio i magazzini. |
| **Titolare/Rappr. Legale** | Chi firma per l'azienda. |
| **Totali** | Dare, avere, saldo, imponibile e imposta per sezione (una suddivisione dell'attività con numerazione propria) e anno. |
| **Scadenze** | Le rate da pagare, con la somma. |
| **Contabilità** | I movimenti contabili, con il saldo riga per riga. |
| **D.D.T.**, **Ordini**, **Rich. Offerta** | I documenti del fornitore. Il doppio clic li apre. |
| **Gruppi** | I gruppi di cui il fornitore fa parte. |
| **Vendite** | Quanto i tuoi clienti hanno comprato, in un periodo, degli articoli che hanno questo fornitore come abituale. Non sono gli acquisti fatti da lui. |
| **Rentri** | **Albo Gestione Ambientale**, numeri e tipo di autorizzazione. |

Se il tuo utente è legato a una sezione, **Totali**, **Scadenze**, **Contabilità** e **Vendite** riportano solo quella.

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Stampa** | Nell'elenco: apre la [Stampa Fornitori](stampe-fornitori.md). |
| **Salva** | Registra il fornitore. |
| **Cerca** | Cerca un altro fornitore e lo apre al posto di questo. |
| **Elimina** | Cancella il fornitore e passa al successivo. |
| **Altri** | **Titolare/Rappr. Legale** e la stampa **Autorizzazione Trattamento Dati**. |
| **Mappa** | Mostra la sede su Google Maps. |
| **QrCode** | Compila la scheda dal codice QR dell'Agenzia delle Entrate. |
| **Elenco** | Torna all'elenco. |

## Come si fa

### Inserire un fornitore

1. Nell'elenco premi **Aggiungi**.
2. Scrivi la ragione sociale, **Partita IVA** e **Codice Fiscale**, oppure premi **QrCode** e leggi il codice del fornitore.
3. Compila la sede e i recapiti.
4. Scegli **Pagamento** e **Banca**.
5. Premi **Salva**. Compare *I dati sono stati correttamente salvati!* e si aggiungono le altre linguette.

### Mandare i costi sempre sullo stesso conto

1. Apri **Impostazioni**.
2. In **Contropartita abituale** scegli mastro, conto e sottoconto.
3. Premi **Salva**. Le prossime fatture del fornitore useranno quel conto di costo.

### Riconoscere gli articoli dalle fatture elettroniche

1. Apri una fattura del fornitore e guarda come chiama il tipo di codice accanto agli articoli (per esempio *EAN*).
2. In **Impostazioni** scrivi quel nome in **Tipo Codice XML 1**.
3. In **Codice Facile** scegli a che cosa corrisponde: per *EAN*, CODICE A BARRE.
4. Premi **Salva**. Nelle [fatture ricevute](../contabilita/fatture-elettroniche-passive.md) gli articoli vengono cercati con quel codice.

### Mettere un fornitore in un gruppo

1. Apri **Attività ▸ Gruppi**.
2. Scegli il gruppo dalla tendina.
3. Premi **Aggiungi**. Il gruppo compare nell'elenco: è già registrato, senza bisogno di **Salva**.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *I dati sono stati correttamente salvati!* | Il salvataggio è riuscito. | Niente. |
| *Manca il codice del fornitore: scrivi un numero maggiore di zero.* | Il **Codice** è vuoto o zero. | Scrivi un codice. |
| *Manca la ragione sociale (o il cognome) del fornitore.* | **Rag. Sociale 1 / Cognome** è vuoto. | Compila il campo. |
| *La Ragione Sociale 1 non può essere vuota* | Come sopra, salvando un fornitore nuovo da un'altra linguetta. | Compila **Rag. Sociale 1 / Cognome** in **Generale**. |
| *La partita IVA è già di &lt;codice&gt; - &lt;nome&gt;. Salvare lo stesso?* (anche *Il codice fiscale è*, *La partita IVA e il codice fiscale sono*) | Un altro fornitore ha gli stessi dati. | **Annulla** e usa la scheda esistente, oppure **Salva** se ne servono due. |
| *In archivio esiste già un record con lo stesso codice.* | Hai scritto un codice già usato. | Scegline un altro. |
| *Il codice &lt;numero&gt; non si può usare: per questa ditta i codici vanno da &lt;numero&gt; a &lt;numero&gt;.* | Nella ditta è impostato un intervallo per i codici dei fornitori. | Scrivi un codice compreso nell'intervallo, o lascia quello proposto. |
| *Il codice &lt;numero&gt; non era più disponibile: i dati sono stati salvati con il codice &lt;numero&gt;.* | Mentre compilavi, un altro utente ha usato il codice proposto. | Prendi nota del codice nuovo. |
| *Il codice del Tipo di Pagamento non è valido o disponibile.* | Il pagamento non esiste più. Messaggi simili riguardano banca, trasportatore, zona e le altre tabelle. | Scegli il codice con la lente. |
| *Il codice del Sottoconto non é valido o disponibile.* | La contropartita è incompleta o non esiste. | Scegli il sottoconto dall'elenco, o svuota i tre campi. |
| *La cancellazione puo' compromettere il corretto funzionamento sugli altri esercizi! Vuoi continuare?* | Hai premuto **Elimina** nella scheda. | Conferma solo se il fornitore non serve in nessun anno. |
| *Non è possibile eliminare il record.* | Il fornitore ha documenti, movimenti, scadenze, registrazioni o articoli collegati. | Lascialo in archivio. |
| *Il record è stato modificato da un altro nodo della rete.* | Un altro utente ha salvato lo stesso fornitore. | Riaprilo dall'elenco e ripeti la modifica. |
| *Indirizzo e Città non impostati.* | Hai premuto **Mappa** senza un indirizzo. | Compila la sede. |
| *Impossibile acquisire i dati!* | Il codice letto non è un QR dell'Agenzia delle Entrate. | Ripeti la lettura. |
| *Il fornitore e' gia' in tutti i gruppi definiti.* | Non ci sono altri gruppi da scegliere. | Creane uno in [Sconti e gruppi fornitori](sconti-e-gruppi-fornitori.md). |

## Note

- Se la partita IVA o il codice fiscale sono già di un altro fornitore, prima di salvare il programma mostra chi è e chiede conferma.
- Eliminando un fornitore si cancellano anche le sue destinazioni.

## Vedi anche

- [Stampe fornitori](stampe-fornitori.md)
- [Sconti e gruppi fornitori](sconti-e-gruppi-fornitori.md)
- [Listini fornitori](listini-fornitori.md)
- [Ordini a fornitori](../ordini/ordini-fornitori.md)
- [Scheda fornitore contabile](../contabilita/scheda-fornitore.md)
