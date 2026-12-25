---
title: Gestione FIR Emessi
description: "I formulari cartacei preparati dalla tua azienda: compilazione, vidimazione, stampa, copia firmata e registrazione nel registro."
percorso: Rentri ▸ Fir Cartaceo ▸ Gestione FIR Emessi
pagina: FirView.vue
---

# Gestione FIR Emessi

Prepara i formulari cartacei che accompagnano i rifiuti, chiede al portale il numero ufficiale e li stampa.

!!! info "In sintesi"

    - **Dove si trova:** menu **Rentri** ▸ **Fir Cartaceo** ▸ **Gestione FIR Emessi**. Serve la licenza RENTRI
    - **Quando si usa:** prima che il rifiuto parta, e al ritorno della copia firmata dal destinatario

---

## A cosa serve

Esempio: ROSSI SRL trasporta i rifiuti di BIANCHI SPA a un impianto. Compila il formulario con produttore, trasportatore, destinatario e rifiuto, ottiene il numero dal portale (la **vidimazione**), stampa il formulario e lo consegna al conducente. Al rientro riporta l'accettazione e crea il movimento nel registro.

## Prima di cominciare

- Scarica i [Blocchi](anagrafiche.md): da lì il portale prende il numero.
- In [Clienti](../archivi/clienti.md) servono i dati di produttore, trasportatore e destinatario, con le loro unità locali.

## La schermata

<!-- SCHERMATA: rentri/fir-emessi -->

In alto **Data Inizio**, **Data Fine** (dagli ultimi sette giorni a domani) e **Blocco**. I formulari senza data di emissione compaiono sempre. Il simbolo a inizio riga dice lo stato: matita da vidimare, clessidra vidimazione richiesta, spunta vidimato, X annullato.

### Scheda del formulario

Si apre con **Aggiungi**, **Modifica** o doppio clic e ha quattro parti: **Generale**, **Trasporto**, **Allegati FIR** e **Allegati**. In un formulario nuovo sono già proposti il trasportatore, se la tua azienda è fra i clienti, la provenienza e lo stato fisico.

## Campi e indicatori

### Generale

| Elemento | Descrizione |
|---|---|
| **Blocco** | La serie da cui prendere il numero. Obbligatorio |
| **Numero FIR**, **Data Emissione** | Il numero lo assegna la vidimazione |
| **No Registro** | Da spuntare se il formulario non va riportato nel registro |
| **Registro C / S**, **Nr. Registrazione** | Il movimento creato dal formulario |
| **Produttore/Detentore** | Codice, codice fiscale, iscrizione all'albo, autorizzazione, **Unità Locale** e **Luogo di Produzione**. **Detentore** va spuntato se chi consegna non è il produttore |
| **Destinatario** | L'impianto, con **Destinazione** (l'operazione di recupero o smaltimento) |
| **Trasportatore** | **Targa Automezzo**, **Targa Rimorchio**, **Percorso**, **Conducente**, **Data Inizio Trasporto** |
| **Allegato Microraccolta**, **Allegato Intermodale** | Da spuntare se al formulario si unisce quell'allegato |
| **Intermediario o Commerciante** | Se presente |
| **Caratteristiche del Rifiuto** | **EER**, **Provenienza**, **Stato Fisico**, **Quantità**, **Unità di Misura**, **Peso Verificato in Partenza**, **Nr. Colli / Contenitori**, **Alla Rinfusa**, **Caratteristiche di Pericolo**. La **Descrizione** si modifica solo per i codici che finiscono in 99 |
| **Caratteristiche Chimico - Fisiche** | Documento di analisi o di classificazione, **Trasporto ADR/ RID**, **Classe Pericolo**, **Nr. Onu**, **Note** |
| **Riservato al Destinatario** | **Il Carico è stato** accettato per intero, accettato in parte o respinto; **Quantità accettata**, **Quantità respinta**, **Causali Respingimento**, **Motivazione**, **In attesa di verifica analitica**, **Data Arrivo** |

### Trasporto e Allegati FIR

| Elemento | Descrizione |
|---|---|
| **Trasbordo Parziale**, **Trasbordo Totale** | Il passaggio del carico a un altro mezzo |
| **Frazionamento del Carico su più Veicoli** | Il carico diviso fra più mezzi |
| **Sosta Tecnica** | Fino a tre sospensioni del viaggio |
| **Secondo Destinatario** | Se il primo ha respinto il carico |
| **Allegati FIR** | I soggetti del trasporto intermodale, cioè con più mezzi diversi: **Vettore**, **Terminalista**, **Intermediario**, **Gestore Marittimo**, **Gestore Ferroviario**, ciascuno con la sua tratta. Si sceglie in **Tipo Soggetto** |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **SALVA** | Salva il formulario. Vale anche ++f2++ |
| **RICHIEDI VIDIMAZIONE** | Chiede il numero al portale |
| **COMPLETA VIDIMAZIONE** | Prende il suo posto dopo la richiesta e ritira il numero |
| **PDF** | Scarica il formulario vidimato |
| **STAMPA** | Stampa il formulario compilato |
| **REGISTRO C/S** | Crea il movimento nel registro e ne apre la scheda. Compare finché il formulario non ne ha uno |
| **4° COPIA** | Carica sul portale la copia firmata, in formato png, jpg o pdf |
| **ANNULLA** | Annulla il formulario |

## Come si fa

### Emettere un formulario

1. Premi **Aggiungi** e scegli il **Blocco**.
2. Compila produttore, destinatario, trasportatore e rifiuto, poi premi **SALVA**.
3. Premi **RICHIEDI VIDIMAZIONE**.
4. Premi **COMPLETA VIDIMAZIONE**: compaiono il numero e la data.
5. Premi **STAMPA** e rispondi alla domanda sulla terza pagina: si apre il documento da consegnare al conducente.

### Chiudere il formulario al rientro

1. Apri il formulario e compila **Riservato al Destinatario**.
2. Premi **SALVA**.
3. Se la tua azienda è il trasportatore, premi **4° COPIA** e scegli il file della copia firmata.
4. Premi **REGISTRO C/S** e scegli il registro: si apre il [movimento](registro-movimenti.md) già compilato. Funziona solo se la tua azienda è il trasportatore o il destinatario.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Il blocco non può essere vuoto* | Manca il **Blocco** | Sceglilo |
| *Il fir per cui è stata richiesta la vidimazione non può essere cancellato.* | Il numero è già stato chiesto | Usa **ANNULLA** |
| *Vuoi stampare la terza pagina?* | Domanda prima della stampa | Rispondi secondo le copie che ti servono |
| *Inserire il registro* | **REGISTRO C/S** senza registro | Sceglilo |
| *Data emissione documento assente.* | Il formulario non ha data | Compila **Data Emissione** e salva |
| *Confermi l'annullamento del fir?* | Conferma di **ANNULLA** | Conferma solo se il trasporto non si fa |
| *Il movimento non è stato creato: la tua azienda non è né il trasportatore né il destinatario di questo FIR. Controlla il codice fiscale dei due soggetti.* | **REGISTRO C/S** lavora solo se la tua azienda è uno dei due | Controlla i soggetti del formulario e il loro codice fiscale in [Clienti](../archivi/clienti.md) |
| *Vuoi eliminare il formulario selezionato? L'operazione non si può annullare.* | Conferma di **Elimina** nell'elenco | **Elimina** cancella il formulario, **Annulla** lo lascia dov'è |
| *Vuoi eliminare l'allegato selezionato?* | Conferma di **Elimina** in **Allegati FIR** | **Elimina** toglie l'allegato, **Annulla** lo lascia |
| *Fir già annullato* | L'annullamento è già avvenuto | Emetti un nuovo formulario |

## Vedi anche

- [Copie dei FIR cartacei](copie-fir-cartaceo.md)
- [Gestione FIR Ricevuti](fir-ricevuti.md)
- [Gestione Movimenti](registro-movimenti.md)
