---
title: Gestione Clienti
description: "L'elenco dei clienti e la scheda con i dati anagrafici, fiscali e commerciali che finiscono in documenti, scadenze e contabilità."
percorso: Archivi ▸ Clienti ▸ Gestione Clienti
pagina: ClientiView.vue
---

# Gestione Clienti

Qui registri le persone e le aziende a cui vendi e ne tieni aggiornati i dati. Ogni cliente ha una scheda, che raccoglie anche i suoi documenti, le scadenze e la contabilità.

!!! info "In sintesi"

    - **Dove si trova:** Archivi ▸ Clienti ▸ Gestione Clienti
    - **Quando si usa:** prima di emettere il primo documento a un cliente, e ogni volta che un suo dato cambia

---

## A cosa serve

Quello che scrivi nella scheda viene proposto da solo nei documenti: intestazione, pagamento, listino, sconto, agente, trasportatore. Se la scheda è completa, per fare una fattura basta scegliere il cliente e inserire gli articoli.

Esempio: in ROSSI SRL indichi pagamento a 60 giorni, listino 2 e codice destinatario per la fattura elettronica. Da quel momento ogni documento di ROSSI SRL nasce con quel pagamento e quei prezzi, e la fattura elettronica sa dove essere recapitata.

Dalla stessa scheda controlli poi quanto il cliente ti deve, che cosa ha comprato e quali ordini sono aperti.

## Prima di cominciare

- I [tipi di pagamento](pagamenti.md): a un cliente nuovo viene proposto il pagamento con codice 1.
- Se li usi: [banche](banche.md), [agenti](agenti.md), [listini di vendita](listini-vendita.md), e le zone, le categorie economiche e i trasportatori descritti in [Tabelle generali](tabelle-generali.md).

## La schermata

![Gestione Clienti: la schermata](../assets/img/archivi/clienti.png)

**L'elenco.** Mostra codice, immagine, ragione sociale, indirizzo, città, provincia, telefono, email e partita IVA. Se la finestra è abbastanza larga compaiono anche **Cellulare**, **Cod. Fiscale** e **Fidelity**. Con l'imbuto filtri per **Categoria Economica**. Il doppio clic apre la scheda.

![Gestione Clienti: la schermata](../assets/img/archivi/clienti-scheda.png)

**La scheda.** In alto la fascia blu porta il nome del cliente e i comandi. Il pulsante **Mostra menu**, a destra nella fascia, apre il menu laterale con l'immagine del cliente e le linguette raccolte in gruppi:

| Gruppo | Linguette |
|---|---|
| **Anagrafica** | Generale, Impostazioni, Note, Allegati |
| **Fidelizzazione** | Fidelity |
| **Indirizzi** | Destinazioni, Luoghi Carico |
| **Persone** | Titolare/Rappr. Legale, Collaboratori, Delegati (solo con la licenza Fiscali) |
| **Contabilità** | Totali, Scadenze, Contabilità, Acconti |
| **Documenti** | Fatture, D.D.T., Pro Forma, Bolle, Buoni Cons., Ric. Fiscali, Scontrini, Ordini, Preventivi |
| **Attività** | Articoli, Banchi, Commesse, Cond. Contr. |
| **Rentri** | Rentri, Unità Locali, Luogo Produzione, Autista, Targa |

Su un cliente nuovo trovi solo **Generale** e **Impostazioni**: le altre linguette compaiono dopo il primo salvataggio.

Questa pagina descrive il gruppo **Anagrafica**. Per gli altri vedi [Le altre linguette del cliente](cliente-linguette.md).

## Campi e indicatori

### Linguetta Generale

| Elemento | Descrizione |
|---|---|
| **Codice** | Numero che identifica il cliente. Il programma propone il primo libero e puoi scriverne un altro; dopo il primo salvataggio non cambia più. |
| **Rag. Sociale 1 / Cognome** | Obbligatorio, fino a 45 caratteri. Per una persona fisica è il cognome. Viene salvato in maiuscolo. |
| **Rag. Sociale 2 / Nome** | Il seguito della ragione sociale, oppure il nome della persona. Fino a 45 caratteri. |
| **Tipo Persona** | FISICA per privati e ditte individuali, GIURIDICA per le società. |
| **Sesso**, **Data di Nascita** | Solo per le persone fisiche. |
| **Natura Azienda**, **Regime Fiscale** | Dati per la fattura elettronica e gli adempimenti fiscali. |
| **P. IVA**, **Codice Fiscale** | Almeno uno dei due è necessario per la fattura elettronica. |
| **% Sconto** | Sconto abituale del cliente. |
| **List. Vendita** | Listino da cui si prendono i prezzi. |
| **List. Trasfer.** | Listino per i trasferimenti di merce. |
| **Livello** | Numero da 0 a 99 che raggruppa i clienti, per esempio per riservare loro una promozione. |
| **Ditta Individuale** | Per le persone fisiche con partita IVA. Spento per le persone giuridiche. |
| **Partita IVA di Gruppo** | Per le società che liquidano l'IVA in gruppo. Spento per le persone fisiche. |
| **Aggiungi ai preferiti** | Mette il cliente fra i preferiti delle app di vendita. |
| **Indirizzo**, **Città**, **CAP**, **Prov.**, **Naz.** | La sede. Se scrivi un comune presente in archivio e passi al campo dopo, CAP, provincia e **ISTAT** si compilano da soli. |
| **ISTAT** | Codice del comune, in sola lettura. |
| **Telefono** (quattro), **Cellulare**, **Fax** | I recapiti. Il cellulare serve anche per gli SMS. |
| **Email**, **PEC**, **Sito Web** | La PEC può essere usata per recapitare la fattura elettronica. |
| **Riferimento**, **Note** | La persona con cui parli e un'annotazione breve, fino a 50 caratteri. Per testi lunghi c'è la linguetta **Note**. |
| **Pagamento**, **Banca** | Condizioni e banca proposte nei documenti. |
| **Categoria Economica** | Classifica il cliente per settore: serve per filtrare elenchi e stampe. |
| **Trasportatore**, **Agente**, **Zona** | Chi consegna, chi segue il cliente e in quale area si trova. |
| **Gruppo Azienda** | Il gruppo a cui l'azienda appartiene, per riunire più clienti nelle stampe. |
| **Tipo Attività**, **Natura Giuridica** | Altre classificazioni, da tabelle tue. |
| **Causale Contabile** | La causale (il tipo di registrazione contabile) abituale del cliente. |

Nei campi collegati a una tabella scrivi il codice, oppure premi la lente, la barra spaziatrice o fai doppio clic per scegliere dall'elenco. Un codice che non esiste viene azzerato.

### Linguetta Impostazioni

| Elemento | Descrizione |
|---|---|
| **Cod. Univoco P.A.** | Il codice dell'ufficio, 6 caratteri: serve per fatturare alla Pubblica Amministrazione. |
| **Cod. Destinatario** | Il codice di 7 caratteri con cui aziende e professionisti ricevono le fatture elettroniche. |
| **Formato** | STANDARD, oppure il formato chiesto da alcune catene della grande distribuzione. |
| **Ufficio U.R.I.**, **Numero R.E.A.**, **Capitale Sociale**, **In Liquidazione** | I dati di iscrizione al Registro delle Imprese. |
| **Data Acquisizione** | Quando è diventato tuo cliente. Su una scheda nuova è proposta la data di oggi: puoi cambiarla. |
| **Data Cessazione**, **Causale Cessazione** | Quando e perché il rapporto è finito. |
| **Tipo Doc. Predefinito** | Il documento che emetti di solito a questo cliente. |
| **Trasporto a Cura** | VETTORE, MITTENTE o DESTINATARIO. |
| **Lingua Doc.** | La nazione che decide la lingua delle descrizioni nei documenti. |
| **Causale Magazzino DDT** | La causale di magazzino (il tipo di movimento della merce) da proporre nei documenti di trasporto. |
| **Canale Vendita** | Il canale con cui il cliente compra. |
| **Codice IVA** | L'aliquota o l'esenzione propria del cliente, per esempio per chi ha una dichiarazione d'intento. |
| **Scoperto** | Il credito massimo che gli concedi; zero vuol dire nessun limite. È lo stesso dato di **Max. Fido** nella linguetta **Totali**. |
| **Anticipi**, **Fatturato Previsto** | Somme anticipate e fatturato atteso nell'anno. |
| **Bollini Camp. Att.**, **Bollini Camp. Prec.**, **Data Bollini** | I bollini della raccolta punti nella campagna attuale e in quella precedente, e la data dell'ultimo azzeramento. |
| **Cliente Precedente** | Il cliente che questo ha sostituito, per esempio perché ha cambiato partita IVA. |
| **Cod. Aggancio**, **Password** | Codice e password che identificano il cliente negli scambi con altri programmi. |
| **Aggancio Fornitore** | Il codice con cui la stessa azienda è registrata fra i [fornitori](fornitori.md). |
| **Stoccaggio**, **Trasporto**, **Altre Spese** | Importi fissi, non percentuali, aggiunti da soli quando emetti un DDT dalla Vendita al Banco: **Trasporto** va in **Trasp. Imballo**, gli altri due in **Varie**. |
| **Lavorazione** | Per le oreficerie: il costo di lavorazione che si somma alla quotazione del metallo per ottenere il prezzo. |
| **Provv. Normale**, **Provv. Transf.**, **Provv. C.S. Vend.**, **Provv. C.S. Trasf.** | Provvigioni legate al cliente. L'agente le usa se nella sua scheda **Provvigioni da** vale *Cliente*. |
| **Scaglione** | Quale delle 15 percentuali dell'agente si applica, se nella sua scheda **Provvigioni da** vale *Scaglione cliente*. |
| **Raggruppa DDT in Fatturazione Differita** | Più documenti di trasporto finiscono in una sola fattura. Attivo sui clienti nuovi. |
| **Nota Credito PA in negativo** | Scrive in negativo gli importi delle note di credito alla Pubblica Amministrazione. |
| **Non Iscritto R.E.A.** | Il cliente non è iscritto al repertorio economico della Camera di Commercio. |
| **Addebita Bolli**, **Addebita Spese**, **Addebita Cauzioni** | Aggiungono queste voci ai documenti del cliente. |
| **Escludi Stat. Fatturato - Vendite** | Toglie il cliente dalle statistiche. |
| **Escludi da Comunicazione IVA** | Toglie il cliente dagli elenchi IVA. |
| **Escludi da esportazione Cerved Payline** | Non trasmette i dati di pagamento del cliente. |
| **Blocca Emissione Bollini** | Il cliente non raccoglie bollini. |

Se nella ditta è attiva la gestione farmaceutica compare anche il riquadro **Gestione Farmaceutica**, con **Tipo Destinatario**, **Cod. Ministeriale**, **Tipo Committente**, **Cod. Committente**, **Tipo Intestatario** e **Cod. Intestatario**.

### Linguette Note e Allegati

| Elemento | Descrizione |
|---|---|
| **Note** | Un testo formattato, senza limiti pratici di lunghezza. Accanto trovi la data dell'ultimo aggiornamento. |
| **Allegati** | I file legati al cliente (contratti, documenti d'identità, moduli firmati), con **Descrizione**, **Data** e **Dimensione**. Si accettano immagini, PDF, documenti Word ed Excel e file di testo, fino a 150 MB. |

## Pulsanti e comandi

### Nell'elenco

| Comando | Effetto |
|---|---|
| **Aggiungi** | Apre una scheda vuota. |
| **Modifica** | Apre la scheda del cliente selezionato. |
| **Elimina** | Cancella il cliente selezionato, dopo una conferma. |
| **Stampa** | Apre la [Stampa Clienti](stampe-clienti.md). |
| **Esp. Excel** | Crea un file Excel con tutti i clienti che rispondono alla ricerca e al filtro in uso, non solo quelli della pagina a video. |

### Nella scheda

| Comando | Effetto |
|---|---|
| **Salva** | Registra i dati del cliente. Vale anche ++ctrl+s++. |
| **Cerca** | Cerca un altro cliente e lo apre al posto di questo. |
| **Elimina** | Cancella il cliente e passa al successivo. |
| **Altri** | Apre un menu con **Note**, **Collaboratori** e **Titolare/Rappr. Legale** (e **Delegati** con la licenza Fiscali), più le stampe **Autorizzazione Trattamento Dati** e **Modulo Fidejussione** già compilate. |
| **Mappa** | Mostra l'indirizzo su Google Maps, in un'altra scheda del browser. |
| **QrCode** | Compila la scheda dal codice QR dell'Agenzia delle Entrate. |
| **Elenco** | Torna all'elenco dei clienti. |

**Cerca**, **Elimina**, **Altri** e **Mappa** compaiono solo su un cliente già salvato.

## Come si fa

### Inserire un cliente

1. Nell'elenco premi **Aggiungi**.
2. Scegli **Tipo Persona** e scrivi la ragione sociale, oppure cognome e nome.
3. Scrivi **P. IVA** e **Codice Fiscale**.
4. Compila la sede: scrivi la **Città** e passa al campo dopo, così CAP e provincia arrivano da soli.
5. Scegli **Pagamento**, **List. Vendita** e, se li usi, **Agente** e **Banca**.
6. Premi **Salva**. Compare *I dati sono stati correttamente salvati!* e nel menu laterale si aggiungono le altre linguette.

Se la partita IVA o il codice fiscale sono già di un altro cliente, prima di salvare il programma mostra chi è e chiede conferma. Premi **Annulla** se è un doppione, **Salva** se vuoi davvero una seconda scheda, per esempio per un'altra sede.

### Inserire un cliente dal codice QR

L'Agenzia delle Entrate rilascia a ogni partita IVA un codice QR con i dati per la fatturazione. Serve un lettore di codici collegato al computer.

1. Apri una scheda nuova e premi **QrCode**.
2. Con il cursore in **Contenuto del QrCode** leggi il codice del cliente.
3. Premi **Acquisisci**. Si compilano ragione sociale, partita IVA, codice fiscale, indirizzo, codice destinatario e PEC.
4. Controlla i dati e premi **Salva**: finché non salvi, nulla è registrato.

### Preparare un cliente per la fattura elettronica

1. In **Generale** controlla **Tipo Persona**, ragione sociale (per una persona fisica anche il nome) e almeno uno fra **P. IVA** e **Codice Fiscale**.
2. Completa la sede: indirizzo, città, CAP di cinque cifre, provincia e nazione.
3. Apri **Impostazioni**.
4. Scrivi il **Cod. Destinatario**; per un ufficio pubblico il **Cod. Univoco P.A.**; se il cliente riceve per posta certificata, compila la **PEC** in **Generale**.
5. Premi **Salva**. Il cliente è pronto per la [fattura](../vendite/emissione-fatture.md).

### Collegare un cliente che ha cambiato partita IVA

1. Inserisci il cliente nuovo e salvalo.
2. In **Impostazioni** indica in **Cliente Precedente** quello vecchio.
3. Premi **Salva**. Nei documenti il controllo del fido e il saldo del cliente nuovo comprendono anche ciò che era rimasto aperto sul vecchio.

### Scrivere una nota

1. Apri la linguetta **Note**, dal menu laterale o da **Altri**.
2. Scrivi il testo e, se vuoi, formattalo.
3. Premi il pulsante **Salva** della nota. La data di aggiornamento cambia.

!!! warning "La nota ha un salvataggio suo"

    Il **Salva** nella fascia blu registra i dati del cliente, non il testo della nota.

### Allegare un documento

1. Apri la linguetta **Allegati**.
2. Trascina il file nel riquadro, oppure sceglilo dal computer.
3. Con la matita scrivi una **Descrizione** e salvala. Il file compare nell'elenco con la sua data.

Per riaverlo sul computer premi il pulsante **Scarica** sulla riga del file.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *I dati sono stati correttamente salvati!* | Il salvataggio è riuscito. | Niente. |
| *Manca il codice del cliente: scrivi un numero maggiore di zero.* | Il **Codice** è vuoto o zero. | Scrivi un codice. |
| *Manca la ragione sociale (o il cognome) del cliente.* | **Rag. Sociale 1 / Cognome** è vuoto. | Compila il campo. |
| *La Ragione Sociale 1 non può essere vuota* | Come sopra, premendo **Salva** da un'altra linguetta. | Compila **Rag. Sociale 1 / Cognome** in **Generale**. |
| *La partita IVA è già di &lt;codice&gt; - &lt;nome&gt;. Salvare lo stesso?* (anche *Il codice fiscale è*, *La partita IVA e il codice fiscale sono*) | Un altro cliente ha gli stessi dati. | **Annulla** e usa la scheda esistente, oppure **Salva** se ne servono due. |
| *In archivio esiste già un record con lo stesso codice.* | Hai scritto un codice già usato. | Scegline un altro. |
| *Il codice &lt;numero&gt; non si può usare: per questa ditta i codici vanno da &lt;numero&gt; a &lt;numero&gt;.* | Nella ditta è impostato un intervallo per i codici dei clienti. | Scrivi un codice compreso nell'intervallo, o lascia quello proposto. |
| *Il codice &lt;numero&gt; non era più disponibile: i dati sono stati salvati con il codice &lt;numero&gt;.* | Mentre compilavi, un altro utente ha usato il codice proposto. | Prendi nota del codice nuovo. |
| *Il codice del Tipo di Pagamento non è valido o disponibile.* | Il pagamento indicato non esiste più. Messaggi simili riguardano banca, trasportatore, agente, zona e le altre tabelle. | Scegli il codice dall'elenco con la lente. |
| *Il codice della tessera fidelity è già presente in archivio* | La tessera indicata è di un altro cliente. | Controlla il codice della tessera. |
| *Il formato dell'Albo Gestori Ambientali non è corretto* | Il numero di iscrizione nella linguetta **Rentri** non ha la forma richiesta. | Scrivi due lettere maiuscole, la barra e sei cifre. |
| *Il cliente indicato come precedente non esiste.* | Il codice in **Cliente Precedente** non corrisponde a nessuno. | Scegli il cliente dall'elenco o svuota il campo. |
| *Il cliente indicato come precedente è già collegato a questo cliente.* | I due clienti si indicherebbero a vicenda. | Indica il cliente giusto o svuota il campo. |
| *Il record è stato modificato da un altro nodo della rete.* | Un altro utente ha salvato lo stesso cliente mentre lo modificavi. | Torna all'elenco, riapri il cliente e ripeti la modifica. |
| *La cancellazione puo' compromettere il corretto funzionamento sugli altri esercizi! Vuoi continuare?* | Hai premuto **Elimina** nella scheda. | Premi **Elimina** solo se sei certo che il cliente non serva in nessun anno. |
| *Non è possibile eliminare il record.* | Il cliente è usato in documenti, movimenti, scadenze o altri archivi. | Lascialo in archivio e compila la **Data Cessazione**. |
| *Non è possibile eliminare il record: è ancora usato in Clienti (&lt;codice&gt;).* | È il **Cliente Precedente** di quello fra parentesi. | Lascialo in archivio, oppure togli il collegamento dall'altro cliente. |
| *Indirizzo e Città non impostati.* | Hai premuto **Mappa** senza un indirizzo. | Compila **Indirizzo** e **Città**. |
| *Impossibile acquisire i dati!* | Il testo letto non è un codice QR dell'Agenzia delle Entrate. | Ripeti la lettura, o compila a mano. |
| *Codice Fiscale Cliente non impostato!* | Manca un dato per l'autorizzazione al trattamento dei dati. Messaggi simili riguardano indirizzo, città e i dati della tua azienda. | Completa il dato indicato: quelli dell'azienda stanno in [Ditte](ditte.md). |
| *Mancano i dati del titolare/legale rappresentante!* | Serve per il modulo di fidejussione. | Inseriscilo nella linguetta **Titolare/Rappr. Legale**. |
| *Vuoi eliminare l'allegato? L'operazione non si può annullare.* | Hai premuto il cestino su un allegato. | **Elimina** lo cancella, **Annulla** lo conserva. |
| *Nessun cliente da esportare.* | La ricerca o il filtro non trovano clienti. | Allarga la ricerca. |

## Note

!!! warning "Che cosa si perde eliminando un cliente"

    Con il cliente spariscono anche note, destinazioni, condizioni contrattuali, allegati, immagini e tessere fidelity. Non si può tornare indietro.

- Se nelle impostazioni è previsto un SMS di benvenuto, parte al primo salvataggio dei clienti che hanno il **Cellulare**.
- Cambiando **Tipo Persona** si azzerano **Ditta Individuale** e **Partita IVA di Gruppo**.
- Una nota scritta in un formato vecchio si legge come solo testo, e la schermata lo dice.

## Vedi anche

- [Le altre linguette del cliente](cliente-linguette.md)
- [Stampe clienti](stampe-clienti.md)
- [Inserire il primo cliente](../come-si-fa/primo-cliente.md)
- [Scheda cliente contabile](../contabilita/scheda-cliente.md)
- [Fornitori](fornitori.md)
