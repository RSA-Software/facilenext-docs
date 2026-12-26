---
title: Gestione FIR Digitale
description: "I formulari digitali: partenza, trasporto, accettazione, firma, trasmissione al RENTRI e copie."
percorso: Rentri ▸ Fir Digitale ▸ Gestione FIR Digitale
pagina: FirDigitaleView.vue
---

# Gestione FIR Digitale

Compila, firma e segue i formulari digitali, che vivono sul portale RENTRI e non su carta.

!!! info "In sintesi"

    - **Dove si trova:** menu **Rentri** ▸ **Fir Digitale**. Serve la licenza RENTRI
    - **Quando si usa:** al posto del formulario cartaceo, dalla partenza all'accettazione del carico

---

## A cosa serve

Il formulario passa di mano in mano: produttore, trasportatore e destinatario compilano ciascuno la propria parte e la firmano. Lo **stato** dice che cosa si aspetta, per esempio **Firma Produttore** o **Inserimento Accettazione**. L'**xFIR** è il file ufficiale del formulario digitale.

## Prima di cominciare

- Scarica i [Blocchi](anagrafiche.md).
- Per firmare con le credenziali, chi firma deve averne di valide sul portale RENTRI, intestate alla tua azienda. Il programma le legge da lì: nella scheda dell'utente non c'è niente da compilare.
- Per creare i movimenti dal formulario prepara almeno una [Causale Movimenti](anagrafiche.md).

## La schermata

<!-- SCHERMATA: rentri/fir-digitale -->

L'elenco mostra i formulari letti dal portale. I filtri sono **Data Creazione Da** e **A** (all'apertura gli ultimi trenta giorni), **Data Emissione Da** e **A**, **Stato**, **Blocco**, **Numero Fir**. Le righe verdi sono già trasmesse, quelle rosse hanno avuto un errore di invio.

### Scheda del formulario

È divisa in tre passi: **Partenza**, **Trasporto** e **Accettazione**. Il secondo e il terzo si aprono solo quando lo stato lo permette. Un formulario nuovo porta la scritta *In compilazione: non ancora emesso*.

### Trasmissione xFIR

Voce di menu a parte. Elenca solo i formulari di rifiuti pericolosi già accettati, o respinti e accettati in parte: sono quelli da trasmettere. Ha i comandi **Invio** e **Annulla**. Agiscono su tutte le righe spuntate; **Annulla** ritira la trasmissione dopo una conferma.

### Copie Caricate

Le copie che hai caricato con **4° COPIA**, con **Tipo Accettazione** e **Confermata**. I comandi **Scarica** ed **Elimina** funzionano come per le [copie cartacee](copie-fir-cartaceo.md).

### Copie Disponibili

Le copie caricate da altri: **Conferma**, **Annulla** e **Scarica** funzionano come per le [copie cartacee](copie-fir-cartaceo.md).

## Campi e indicatori

### Partenza

| Elemento | Descrizione |
|---|---|
| **Produttore** | Chi consegna, con indirizzo e **Indirizzo di Produzione**. **Detentore** va spuntato se non è lui ad aver prodotto il rifiuto |
| **Destinatario** | L'impianto, con **Operazione R/D** (recupero o smaltimento) |
| **Trasportatori** | Almeno uno, con **Tipo Trasporto**: **TERRESTRE**, **FERROVIARIO**, **MARITTIMO** |
| **Intermediario** | Se presente |
| **Caratteristiche del Rifiuto** | Codice EER, **Provenienza**, **Stato Fisico**, **Quantità**, **UM**, **Peso verificato**, **Nr. Colli / Contenitori**, **Alla Rinfusa**, **Caratteristiche di Pericolo** |
| **Caratteristiche Chimico - Fisiche** | Documento di analisi o classificazione, **Trasporto ADR/ RID**, **Classe Pericolo**, **Nr. Onu** |
| **Origine Trasbordo Parziale** | Se il carico viene da un altro formulario: **Numero Fir Origine**, produttore e **Causale** |

### Trasporto

| Elemento | Descrizione |
|---|---|
| **Nome**, **Cognome**, **Targa Automezzo**, **Targa Rimorchio** | Conducente e mezzo, per il trasporto terrestre. Serve almeno una targa |
| **Treno**, **Nave**, **Tratta** | Per gli altri tipi di trasporto |
| **Inizio Trasporto**, **Percorso**, **Annotazioni** | La partenza |

### Accettazione

| Elemento | Descrizione |
|---|---|
| **Tipo Accettazione** | Accettato per intero, accettato in parte o respinto |
| **Quantità accettata**, **Data Arrivo** | La data è obbligatoria; la quantità lo è se il carico è accettato, anche in parte |
| **Causali Respingimento**, **Motivo Respingimento** | Obbligatori se il carico non è accettato per intero |
| **In attesa di verifica analitica** | Se il destinatario deve ancora analizzare il rifiuto |

## Pulsanti e comandi

### Elenco

| Comando | Effetto |
|---|---|
| **Aggiungi** | Apre un formulario nuovo sul **Blocco** scelto nei filtri |
| **Acquisizione Visibilità** | Rende visibile alla tua azienda il formulario scritto nel filtro **Numero Fir** |
| **Rilascio Visibilità** | Rinuncia a vedere il formulario selezionato |

### Scheda

I comandi compaiono solo quando lo stato li ammette.

| Comando | Effetto |
|---|---|
| **CREA**, **MODIFICA** | Emette il formulario sul portale o ne cambia i dati di partenza |
| **SALVA DATI TRASPORTO** | Registra i dati del trasporto |
| **ACCETTAZIONE** | Registra l'esito dell'arrivo |
| **FIRMA** | Aspetta che tu firmi sul dispositivo di firma e avvisa quando il formulario risulta firmato |
| **FIRMA CON CREDENZIALI** | Apre l'elenco delle credenziali valide sul portale: scegli la persona e premi **Firma** |
| **CORREGGI** | Riporta il formulario allo stato precedente, prima della firma |
| **ROLLBACK** | Annulla l'ultima firma, entro 15 minuti |
| **TRASBORDO PARZIALE**, **TRASBORDO TOTALE** | Registra il passaggio di parte o di tutto il carico a un altro trasportatore |
| **SOSTA TECNICA** | Registra una sosta: luogo, sospensione e ripresa |
| **NUOVO DESTINATARIO** | Indica un altro impianto se il primo ha respinto il carico |
| **ALLEGATI** | Allega documenti PDF |
| **PDF**, **XFIR** | Apre il documento, oppure scarica il file ufficiale |
| **MOVIMENTI** | Crea le registrazioni nel registro secondo una causale movimenti. Compare finché il formulario non ne ha |
| **INVIO**, **ANNULLA INVIO** | Trasmette il formulario concluso, o ritira la trasmissione. Solo per i rifiuti pericolosi |
| **4° COPIA** | Carica la copia finale sul portale. Solo se la tua azienda è il destinatario |
| **ANNULLA** | Annulla il formulario sul portale, dopo una conferma |

## Come si fa

### Emettere e firmare un formulario

1. Nei filtri scegli il **Blocco** e premi **Aggiungi**.
2. Compila il passo **Partenza** e premi **CREA**: il formulario riceve il numero.
3. Apri il passo **Trasporto**, compila conducente e mezzo e premi **SALVA DATI TRASPORTO**.
4. Firma in uno dei due modi:
    - premi **FIRMA** e firma sul dispositivo: compare *Documento firmato correttamente.*;
    - premi **FIRMA CON CREDENZIALI**, scegli la persona e premi **Firma**.

    Lo stato del formulario avanza.

### Accettare un carico in arrivo

1. Se il formulario non è in elenco, scrivi il **Numero Fir** nei filtri e premi **Acquisizione Visibilità**.
2. Apri la scheda al passo **Accettazione**.
3. Indica **Tipo Accettazione**, **Data Arrivo** e **Quantità accettata**.
4. Premi **ACCETTAZIONE** e poi firma: lo stato diventa **Accettato**.
5. Premi **MOVIMENTI** e scegli la causale: i movimenti compaiono in [Gestione Movimenti](registro-movimenti.md).

### Trasmettere i formulari conclusi

1. Apri **Trasmissione xFIR**.
2. Spunta le righe nella colonna **Sel.**
3. Premi **Invio**: nella colonna **Invio** compare **Inviato**.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Inserire il Codice Blocco per Aggiungere un Fir* | Manca il **Blocco** nei filtri | Sceglilo |
| *Numero FIR non valido per l'acquisizione della visibilità* | Il filtro **Numero Fir** è vuoto o sbagliato | Scrivi il numero completo |
| *Non è presente il numero del FIR sulla riga selezionata* | La riga non ha ancora un numero | Scegline un'altra |
| *Deve essere presente almeno un trasportatore* | Nessun trasportatore in **Partenza** | Aggiungilo |
| *I dati del destinatario sono obbligatori* | Manca il destinatario | Compilalo |
| *Il conducente è obbligatorio* | Trasporto terrestre senza conducente | Scrivi nome e cognome |
| *La data e ora di inizio trasporto è obbligatoria* | Manca **Inizio Trasporto** | Indicala |
| *Il tipo accettazione è obbligatorio* / *La data e ora di arrivo sono obbligatori* | **Accettazione** incompleta | Completa i campi |
| *In attesa di firma* | Il programma aspetta il dispositivo | Conferma sul dispositivo |
| *Il processo di firma è fallito.* | Il dispositivo o il portale non hanno risposto | Ricontrolla il dispositivo e riprova |
| *L'utente non ha credenziali associate.* | In **FIRMA CON CREDENZIALI** hai premuto **Firma** senza scegliere la persona | Sceglila. Se l'elenco è vuoto, sul portale RENTRI non ci sono credenziali valide per la tua azienda |
| *Tutte le righe selezionate sono già state inviate!* | In **Trasmissione xFIR** non c'è niente da inviare fra le righe spuntate | Scegli altre righe |
| *Tutte le righe selezionate sono già state annullate!* | Le righe spuntate non risultano inviate | Scegli una riga inviata |
| *Vuoi annullare l'invio del FIR …?* / *Vuoi annullare l'invio dei … FIR selezionati?* | Conferma di **Annulla** in **Trasmissione xFIR** | **Annulla l'invio** ritira la trasmissione, **Indietro** la lascia |
| *Il formulario viene annullato sul portale RENTRI e l'operazione non si può riprendere. Vuoi annullarlo?* | Conferma di **ANNULLA** nella scheda | **Annulla il FIR** procede, **Indietro** lascia tutto com'è |
| *La causale del trasbordo parziale è obbligatoria* | Manca **Causale** nel trasbordo parziale | Compilala |

## Note

!!! warning "L'annullamento non torna indietro"

    Nella scheda, **ANNULLA** annulla il formulario sul portale in modo definitivo. Per tornare indietro di un solo passaggio usa **CORREGGI** o **ROLLBACK**.

In questo elenco non c'è **Elimina**: un formulario digitale si annulla, non si cancella.

## Vedi anche

- [Gestione FIR Emessi](fir-emessi.md)
- [Gestione Movimenti](registro-movimenti.md)
- [Tabelle Rentri](anagrafiche.md)
