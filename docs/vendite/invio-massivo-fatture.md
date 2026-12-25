---
title: Invio massivo fatture elettroniche
description: "Trasmettere in una volta sola più fatture elettroniche al Sistema di Interscambio."
percorso: "Vendite ▸ Fatture ▸ Invio Massivo Fatture Elettroniche"
pagina: InvioMassivoFattureView.vue
---

# Invio massivo fatture elettroniche

Trasmette al Sistema di Interscambio (SdI), il servizio dell'Agenzia delle Entrate che consegna le fatture elettroniche, tutte le fatture che spunti.

!!! info "In sintesi"

    - **Dove si trova:** Vendite ▸ Fatture ▸ Invio Massivo Fatture Elettroniche
    - **Quando si usa:** dopo aver emesso le fatture, entro i termini di legge.

---

## A cosa serve

Dopo la fatturazione di fine mese spunti le nuove fatture e premi **Invia allo SdI**: il programma le controlla e le trasmette una dopo l'altra, e si ferma solo se una ha bisogno di una tua decisione.

## Prima di cominciare

- La [ditta](../archivi/ditte.md) deve avere partita IVA e codice di abilitazione all'invio.
- Serve credito per l'invio: si legge nel [Cruscotto fatture elettroniche](cruscotto-fatture.md).
- Le fatture devono essere stampate o contabilizzate.
- Il [cliente](../archivi/clienti.md) deve avere codice destinatario, PEC o, per gli enti pubblici, codice IPA.

## La schermata

![Invio massivo fatture elettroniche: la schermata](../assets/img/vendite/invio-massivo-fatture.png)

In alto comandi, periodo (ultimi 30 giorni), registro e stato; al centro le fatture; in fondo la legenda dei colori, quante sono selezionate e il loro totale. Durante l'invio compare l'avanzamento, con completate, saltate ed errori.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Visualizza anche quelle inviate** | Mostra anche le fatture già trasmesse. |
| **Esito** | Passa il mouse sull'icona: da trasmettere, file generato, trasmessa, cliente senza recapito elettronico. |
| **Termini** | Verde: nei termini. Giallo: mancano 3 giorni o meno. Rosso: termine superato, o trasmessa in ritardo. Azzurro: trasmessa, in attesa dell'esito. |
| Riga blu | *File generato, non trasmesso*. |
| Riga rossa | *Trasmesso*. |
| Riga rossa in corsivo | *Senza destinatario elettronico*. |
| **Totale selezionati** | Le note di credito si sottraggono. |

Il termine è di 12 giorni dalla data del documento; per una fattura scartata, 5 giorni dalla notifica dello scarto.

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Seleziona Tutte** / **Deseleziona Tutte** | Mette o toglie tutte le spunte. |
| **Invia allo SdI** | Trasmette le fatture selezionate. |
| **Esporta XML** | Scarica i file delle fatture selezionate, senza inviarli. |
| **Modifica Documento** | Apre la fattura scelta. |
| **Modifica Cliente** | Apre il cliente, per esempio per indicare la PEC. |
| **Email** | Manda al cliente il PDF della fattura scelta. |
| **Dashboard Fat. El.** | Apre il sito di verifica delle fatture elettroniche. |

## Come si fa

### Inviare le fatture

1. Scegli il periodo e, se serve, il registro.
2. Spunta le fatture da inviare, o premi **Seleziona Tutte**.
3. Premi **Invia allo SdI**.
4. Se compare una domanda, scegli come continuare: riguarda solo la fattura indicata.
5. Alla fine l'elenco si aggiorna e le fatture trasmesse non sono più da inviare.

!!! warning "L'invio non si annulla"

    Una fattura trasmessa non si può ritirare: per correggerla serve una nota di credito. Controlla la selezione prima di premere **Invia allo SdI**.

### Sistemare un cliente senza destinatario

1. Spunta la fattura in corsivo rosso.
2. Premi **Modifica Cliente** e indica codice destinatario o PEC.
3. Salva, torna qui e invia la fattura.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Codice abilitazione per l'invio e il controllo esiti delle Fatture PA non impostato.* | La ditta non è abilitata all'invio. | Contatta la R.S.A. ai recapiti indicati nel messaggio. |
| *E' necessario selezionare almeno una riga!* | Nessuna fattura spuntata. | Spunta le fatture. |
| *Nessun documento da selezionare!* | Elenco vuoto. | Cambia periodo. |
| *Bisogna stampare il documento &lt;numero&gt; prima di procedere all'invio!* | Fattura solo salvata. | Confermala, poi riprova. |
| *Il documento &lt;numero&gt; risulta annullato e non puo' essere inviato!* | Fattura annullata. | Toglila dalla selezione. |
| *Vuoi continuare con gli altri documenti?* | Un documento è stato fermato. | Conferma per passare al successivo. |
| *La fattura è già stata inviata e l'esito non è ancora arrivato: un nuovo invio sarà quasi certamente scartato come duplicato.* | Fattura già trasmessa. | **Salta** e attendi l'esito. |
| *La fattura risulta già consegnata: un nuovo invio sarà scartato come duplicato. Per correggerla emetti una nota di credito.* | Fattura già arrivata al cliente. | **Salta**. |
| *Sono stati riscontrati &lt;numero&gt; errori* | I dati non superano i controlli. | **Salta** e correggi. **Forza Invio** trasmette lo stesso, con il rischio di uno scarto. **Abbandona** ferma il lavoro. |
| *Errori di Comunicazione Fattura n. &lt;numero&gt;* | Il collegamento non è riuscito. | Leggi il dettaglio e riprova. |
| *Registro Fatture PA non impostato sulla Ditta!* e avvisi simili | Fattura a un ente pubblico con registro, causale o sezione da controllare. | Completa la [ditta](../archivi/ditte.md) o conferma. |

## Vedi anche

- [Cruscotto fatture elettroniche](cruscotto-fatture.md)
- [Gestione dei documenti](gestione-documenti.md)
- [Fatture elettroniche attive](../contabilita/fatture-elettroniche-attive.md)
