---
title: Gestione Movimenti
description: "I movimenti del registro di carico e scarico dei rifiuti: inserimento, progressivi, invio al RENTRI, esiti, rettifica e annullamento."
percorso: Rentri ▸ Registri Carico / Scarico ▸ Gestione Movimenti
pagina: RegistroMovimentiView.vue
---

# Gestione Movimenti

Elenca i movimenti del registro dei rifiuti, permette di scriverli e li trasmette al portale RENTRI.

!!! info "In sintesi"

    - **Dove si trova:** menu **Rentri** ▸ **Registri Carico / Scarico** ▸ **Gestione Movimenti**. Serve la licenza RENTRI
    - **Quando si usa:** a ogni carico o scarico di rifiuti, e poi per inviare e controllare gli esiti

---

## A cosa serve

Ogni riga è una registrazione del registro. Esempio: ROSSI SRL ritira 500 kg di imballaggi da BIANCHI SPA. Registri un carico con il produttore, il codice del rifiuto (**EER**) e la quantità; quando il materiale esce registri uno scarico.

Il movimento ha due numeri. Il **Codice** lo assegna Facile Next e non cambia. Il **progressivo RENTRI** è il numero d'ordine nel registro: è provvisorio finché il movimento non viene inviato.

## Prima di cominciare

- Scarica [registri, codici EER e causali](anagrafiche.md). Un registro chiuso o a uso locale non accetta invii.
- In [Clienti](../archivi/clienti.md) servono codice fiscale, luogo di produzione, iscrizione all'albo e autorizzazione dei soggetti coinvolti.
- Per correggere un movimento già accettato si usa la rettifica: dopo l'invio la scheda non si modifica più.

## La schermata

<!-- SCHERMATA: rentri/registro-movimenti -->

In alto i filtri: **Data Inizio** (all'apertura il primo giorno del mese precedente), **Data Fine** e **Registro**. L'elenco è intitolato **Movimenti del Registro**. Le righe non ancora inviate sono azzurre, quelle in attesa di esito gialle, quelle respinte o annullate rosse.

### Scheda del movimento

Si apre con **Aggiungi**, **Modifica** o doppio clic. In testa una fascia dice a che punto è: **Da Inviare**, **Accolto**, **Respinto** o **Annullato**, con il progressivo. Le parti della scheda sono:

- **Generale**: riferimenti, soggetti, rifiuto o materiale;
- **Integrazioni FIR**: numero del formulario e trasporto. Compare dopo il primo salvataggio, con le causali aT, T\*aT, T\* e TR;
- **Esito**: l'arrivo a destinazione. Compare con le causali aT e T\*aT.

Dopo l'invio la scheda è in sola lettura, tranne se il movimento è stato respinto.

### Movimenti Acquisiti Rentri

Voce di menu a parte, di sola consultazione: mostra i movimenti letti dal portale invece di quelli scritti in Facile Next. Indica **Data Inizio**, **Data Fine** e **Registro**, tutti obbligatori, e applica i filtri.

### Stampa Movimenti

Voce di menu a parte. Scegli le date, il **Tipo Registro** (**TUTTI**, **INVIATI**, **NON INVIATI**) e il **Registro**, poi premi **STAMPA**: si apre il PDF. Prima di stampare il programma rinumera i movimenti non ancora inviati. Serve il collegamento al portale.

## Campi e indicatori

### Elenco

| Elemento | Descrizione |
|---|---|
| **Esito** | Matita: da inviare. Clessidra: inviato, in attesa. Spunta verde: accettato. X rossa: respinto. **M**: è stato rettificato. **R**: è la rettifica di un altro. **A**: è la registrazione che ne annulla un'altra |
| **Registro**, **Anno**, **Codice** | Identificano il movimento in Facile Next |
| **Progr. Rentri** | Il numero d'ordine nel registro |
| **Data**, **EER**, **Causali Operazioni** | Data della registrazione, codice del rifiuto, tipo di operazione |
| **Produttore / Destinatario** | Il soggetto da cui arriva o a cui va il rifiuto |
| **Car. / Scar.** | Segno del movimento: **+** carico, **−** scarico, **±** entrambi |
| **Quantità**, **Peso Verificato**, **UM** | Quantità registrata, peso riscontrato a destinazione, unità di misura |
| **Numero FIR** | Il formulario collegato |

### Generale

| Elemento | Descrizione |
|---|---|
| **Registro**, **Anno**, **Codice**, **Data Registr.** | L'anno della data deve coincidere con l'anno del registro |
| **Stoccaggio Istant.** | La data in cui è stata calcolata la giacenza del rifiuto nell'impianto, cioè i carichi meno gli scarichi. Va al portale con il movimento. La compila solo l'impianto di trattamento: produttori, trasportatori e intermediari la lasciano vuota |
| **Cau. Operazioni** | La causale dell'operazione: decide quali campi e quali parti della scheda servono |
| **Ret. Anno**, **Ret. Progressivo Rentri** | Il movimento che questo rettifica |
| **Aggiungi Riferimento** | Collega lo scarico ai carichi da cui proviene, con **Riferim. Anno** e **Numero Progressivo Rentri** |
| **Produttore** / **Destinatario** | L'etichetta cambia secondo la causale. Accanto: **Codice Fiscale**, **Num. Autorizzazione**, **Luogo di Produzione** |
| **Trasportatore** | Con il **Numero Iscrizione Albo** |
| **EER**, **Descrizione** | Il rifiuto. La descrizione si modifica solo per i codici che finiscono in 99 |
| **Provenienza**, **Stato Fisico**, **Op. Recupero** | Origine, stato del rifiuto e operazione di recupero o smaltimento |
| **Quantità**, **Unità di Misura** | In **Kg** o **l** |
| **Data Veicolo Fuori Uso**, **Veicolo Fuori Uso**, **Veicolo Fuori Uso Registro Pubblica Sicurezza** | Solo per i veicoli da demolire |
| **Materiali** | Con la causale M sostituisce il rifiuto: materiale ottenuto e quantità |
| **Annotazioni** | Testo libero, trasmesso al portale |

Dopo il primo salvataggio compaiono anche **Caratteristiche Pericolo**, **Classificazioni RAEE** e **Intermediari**: aggiungi le voci con **+**. I campi con un codice si cercano con doppio clic o barra spaziatrice.

### Causali

| Causale | Effetto sul registro |
|---|---|
| **DT**, **NP**, **T\***, **RE** | Carico |
| **I**, **aT**, **M** | Scarico. **aT** è lo scarico a terzi, **I** quello interno, **M** produce materiali |
| **T\*aT** | Carico e scarico insieme |
| **TR** | Scarico registrato dall'intermediario, con i dati del formulario |

Il significato completo è nella tabella [Causali Operazioni](anagrafiche.md).

### Integrazioni FIR ed Esito

| Elemento | Descrizione |
|---|---|
| **Numero FIR**, **Inizio Trasporto** | Il formulario e la partenza |
| **Trasporto Transfrontaliero**, **Tipo Trasporto** | Per i trasporti da o verso l'estero |
| **Fine Trasporto**, **Peso Verificato** | Arrivo e peso riscontrato |
| **Tipi Respingimento**, **Causali Respingimento**, **Quantità**, **Misura** | Se il carico è stato respinto, in tutto o in parte. **Altro** è il testo inviato al portale con la causale A, al massimo 50 caratteri; se resta vuoto parte la descrizione della causale |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Duplica** | Crea una copia con la data di oggi, senza progressivo |
| **Elimina** | Cancella, dopo una conferma, un movimento mai trasmesso o respinto |
| **Invio** | Trasmette il movimento selezionato, anche se era stato respinto |
| **Scarica Esiti** | Legge dal portale gli esiti in attesa del registro scelto, o di tutti i registri. Ne legge al massimo 100 per volta |
| **Ricevuta** | Scarica la ricevuta del movimento |
| **Assegna Progressivi** | Numera, in ordine di data, i movimenti non ancora inviati dell'anno in corso e del precedente |
| **Rettifica** | Prepara la correzione di un movimento accettato |
| **Annulla** | Annulla un movimento accettato |
| **SALVA**, **INVIO**, **RICEVUTA** | Gli stessi comandi, dalla scheda. ++f2++ equivale a **SALVA** |
| **ESITO** | Nella scheda, legge dal portale l'esito di quel solo movimento e aggiorna la fascia in testa |

## Come si fa

### Registrare un movimento

1. Premi **Aggiungi**.
2. Scegli **Registro**, **Data Registr.** e **Cau. Operazioni**.
3. Indica produttore o destinatario e, se richiesto, il trasportatore.
4. Scegli **EER**, stato fisico, quantità e unità di misura.
5. Premi **SALVA**: compaiono le altre parti della scheda.
6. Aggiungi caratteristiche di pericolo, dati del formulario ed esito, poi premi di nuovo **SALVA**.

### Inviare i movimenti

1. Nell'elenco scegli il **Registro** e premi **Assegna Progressivi**: compare quanti ne sono stati attribuiti.
2. Seleziona il movimento con il progressivo più basso e premi **Invio**. Per mandarne molti usa l'[Invio Massivo](invio-massivo.md).
3. Dopo qualche minuto premi **Scarica Esiti**: la clessidra diventa una spunta o una X.

### Correggere un movimento respinto

1. Apri la scheda del movimento con la X rossa.
2. Correggi i dati, anche in **Integrazioni FIR** ed **Esito**, e premi **SALVA**.
3. Premi **INVIO** dalla scheda, oppure **Invio** dall'elenco.

### Rettificare un movimento accettato

1. Seleziona il movimento e premi **Rettifica**: nasce una copia da inviare che richiama l'originale.
2. Apri la copia, correggi e premi **SALVA**.
3. Premi **Assegna Progressivi** e poi **Invio**.

### Annullare un movimento accettato

1. Seleziona il movimento e premi **Annulla**.
2. Scrivi il motivo (massimo 500 caratteri) e premi **Prosegui**.
3. Leggi il riepilogo e premi **Annulla e trasmetti**: nasce la registrazione di annullamento, che viene inviata subito.
4. Premi **Scarica Esiti** per controllare che sia stata accettata.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *E' necessario selezionare una riga!* | Nessun movimento selezionato | Clicca una riga |
| *E' necessario selezionare un registro!* | Il comando lavora su un registro solo | Scegli il **Registro** nei filtri |
| *Deve essere eseguita la numerazione dei Progressivi!* / *Prima dell'invio è necessario attribuire i progressivi.* | Il movimento non ha progressivo | Premi **Assegna Progressivi** |
| *I movimenti vanno inviati a Rentri in ordine di progressivo: prima va inviato il progressivo …* | C'è un movimento precedente da inviare | Invia prima quello indicato |
| *Progressivi non consecutivi: eseguire l'attribuzione dei progressivi prima dell'invio. Manca il progressivo …* | C'è un vuoto nella numerazione | Premi **Assegna Progressivi** |
| *Il movimento è già stato inviato!* | È in attesa di esito o già accettato | Leggi l'esito con **Scarica Esiti**; se è accettato e va corretto, usa **Rettifica** |
| *Rentri non ha ancora dato l'esito di questo movimento: riprova fra qualche minuto.* | Hai premuto **ESITO** nella scheda e il portale sta ancora elaborando | Riprova più tardi |
| *Vuoi eliminare il movimento selezionato? L'operazione non si può annullare.* | Conferma di **Elimina** | **Elimina** cancella il movimento, **Annulla** lo lascia dov'è |
| *Il movimento non è stato inviato!* | Hai chiesto la ricevuta di un movimento da inviare | Invialo |
| *Nessuna ricevuta trovata* | Per quel movimento non c'è una ricevuta | Premi **Scarica Esiti** e riprova |
| *Il movimento non è stato accettato da Rentri!* / *La registrazione non è stata inviata correttamente a Rentri* | Si rettificano e si annullano solo i movimenti accettati | Scarica gli esiti; se è respinto, correggilo |
| *Il movimento è già stato annullato!* / *Non è possibile annullare una registrazione di annullamento!* | L'annullamento non si ripete e non si annulla | Registra un movimento nuovo |
| *Il motivo è obbligatorio* | Manca il motivo dell'annullamento | Scrivilo |
| *L'anno della data registrazione (…) non coincide con l'anno del registro (…)!* | Data e anno del registro non corrispondono | Correggi la data |
| *Il Registro Carico/scarico risulta chiuso.* | Il registro è stato chiuso sul portale | Usa un registro aperto |
| *Il Registro Carico/scarico risulta locale e non può accettare dati tramite interoperabilità.* | È un registro a uso locale | Usa un altro registro |
| *Il movimento è già stato trasmesso a Rentri: non si può eliminare, va annullato.* | Un movimento trasmesso non si cancella | Usa **Annulla** |
| *Non si può eliminare il movimento: ci sono movimenti con progressivo successivo già trasmessi a Rentri.* | Resterebbe un vuoto nella numerazione | Correggi il movimento invece di eliminarlo |
| *Data non valida.* | La data è precedente al 13/02/2025 | Correggi la data |
| *Quantità non valida.* / *Unità di misura non indicata.* / *Descrizione Codice EER vuota.* | Dati del rifiuto incompleti | Completali |
| *Tipo di destinazione rifiuto (Recupero/ Smaltimento) non indicata* | Manca **Op. Recupero** | Indicala |
| *Produttore non indicato o non valido* / *Luogo di produzione non indicato.* / *Trasportatore non indicato o non valido* / *Destinatario non indicato o non valido* | Manca un soggetto richiesto dalla causale | Completa **Generale** |
| *Num. Iscrizione Albo Gest. Ambientale assente. (…)* / *Num. Autorizzazione assente. (…)* | Il dato manca nella scheda del soggetto fra parentesi | Compilalo in [Clienti](../archivi/clienti.md) |
| *Devono essere indicate i riferimenti alle operazioni di carico (Anno e Progressivo Rentri)* | Scarico senza carico di provenienza | Usa **Aggiungi Riferimento** |
| *Numero Fir non indicato* / *Data inizio trasporto assente o non valida* | Mancano i dati del formulario | Completa **Integrazioni FIR** |
| *Data fine trasporto assente o non valida* / *Data inizio trasporto maggiore data fine trasporto.* | Date del trasporto mancanti o invertite | Correggile |
| *Non viene specificata la Data Iniziale* / *Non viene specificata la Data Finale* / *Non viene specificato il Registro* | In **Movimenti Acquisiti Rentri** manca un filtro | Compila tutti e tre |

## Note

!!! warning "L'annullamento non torna indietro"

    Se la trasmissione dell'annullamento non riesce, il movimento originale resta comunque segnato come annullato: trova la nuova registrazione, segnata con **A**, e mandala con **Invio**.

## Vedi anche

- [Invio Massivo Rentri](invio-massivo.md)
- [Conservazione Registro Cronologico](conservazione-registro.md)
- [Tabelle Rentri](anagrafiche.md)
