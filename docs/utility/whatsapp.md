---
title: Impostazioni WhatsApp
description: "Collegare il numero WhatsApp dell'azienda, assegnarlo ai depositi e controllare che tutto funzioni."
percorso: Utility ▸ Impostazioni WhatsApp
pagina: ImpostazioniWhatsApp.vue
---

# Impostazioni WhatsApp

Collega al programma l'account WhatsApp Business dell'azienda e mostra se il collegamento funziona.

!!! info "In sintesi"

    - **Dove si trova:** menu **Utility** ▸ **Impostazioni WhatsApp**
    - **Quando si usa:** una volta, per collegare il numero; poi solo se i messaggi non partono

---

## Prima di cominciare

- La voce compare solo a chi ha il permesso di lettura su **COLLEGAMENTO WHATSAPP** o su **DIAGNOSTICA WHATSAPP**, nei [permessi](../utenti/permessi.md). Per collegare e scollegare serve il permesso di modifica sul primo.
- Serve l'accesso all'account WhatsApp Business dell'azienda, presso Meta, la società che gestisce WhatsApp.
- Serve l'indirizzo pubblico del servizio: te lo dà chi ha installato il programma.
- L'invio dei messaggi richiede il canone di assistenza attivo.

## La schermata

![Impostazioni WhatsApp: la schermata](../assets/img/utility/whatsapp.png)

Dall'alto in basso trovi **Collegamento**, **Numeri e depositi** e **Diagnostica**. L'ultima parte si vede solo con il permesso sulla diagnostica. Durante il collegamento la pagina si aggiorna da sola ogni 15 secondi.

## Campi e indicatori

### Collegamento

| Elemento | Descrizione |
|---|---|
| **Stato** | A che punto è il collegamento: da **Non collegato** ad **Attivo**. **Da ricollegare** vuol dire che va rifatto. |
| **Passo successivo** | Che cosa fare adesso. |
| **Account WhatsApp Business** | L'account collegato. |
| **Indirizzo pubblico del servizio** | L'indirizzo a cui Meta consegna i messaggi in arrivo. |
| **Porta di ricezione** | Un dato per chi ha installato il servizio. |
| **Autorizzazione di Meta** | `presente` quando l'accesso è stato concesso. |

### Numeri e depositi

| Elemento | Descrizione |
|---|---|
| **Numero**, **Nome** | I numeri dell'account. |
| **Stato**, **Qualità** | Se il numero si può usare e come lo valuta Meta. |
| **Deposito** | Il punto vendita a cui appartiene il numero, oppure **Nessun deposito**. |
| **Principale** | Il numero da cui partono i messaggi che non ne indicano un altro. |

### Diagnostica

| Elemento | Descrizione |
|---|---|
| **Canone di assistenza** | Se il canone risulta attivo. |
| **Invio dei messaggi** | **Invio consentito**, oppure **Invio bloccato** con il motivo. |
| **Ultimo evento ricevuto** | Quando è arrivata l'ultima notizia da Meta. |
| **Ricezione dei messaggi** | Se il servizio è in ascolto. |
| **Eventi ricevuti**, **Messaggi in uscita**, **Contatori** | Quanti messaggi sono in coda, elaborati o in errore. |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Aggiorna** | Rilegge lo stato. |
| **Salva indirizzo** | Registra l'indirizzo pubblico del servizio. |
| **Collega** | Apre la pagina di accesso a WhatsApp Business. Mentre il collegamento è in attesa diventa **Riapri il collegamento**. |
| **Scollega** | Interrompe il collegamento e libera i numeri. |
| **Conferma numeri** | Registra depositi e numero principale, e attiva WhatsApp. |
| **Riafferma** | Reimposta presso Meta l'indirizzo di ricezione di ogni numero. |
| **Ruota segreto** | Cambia la chiave che protegge l'indirizzo di ricezione. Quella vecchia vale ancora 24 ore. |
| **Rielabora eventi** | Riprova gli eventi finiti in errore. |
| **Messaggio di prova** | Manda un messaggio di prova al numero indicato. |

!!! warning "Scollegare ferma tutti i messaggi"

    Dopo **Scollega** il programma non manda e non riceve più nulla. Per ripartire va rifatto tutto il collegamento.

## Come si fa

### Collegare il numero dell'azienda

1. In **Indirizzo pubblico del servizio (nome del tunnel)** scrivi l'indirizzo ricevuto, senza `https://`.
2. Premi **Collega**: si apre in un'altra scheda la pagina di accesso a WhatsApp Business. Se non si apre, usa il collegamento **aprila da qui**, che vale 15 minuti.
3. Completa l'accesso e torna su questa pagina.
4. Aspetta che lo **Stato** diventi **Indirizzo impostato presso Meta**: compaiono i numeri.
5. Scegli il **Deposito** di ogni numero e segna quello **Principale**.
6. Premi **Conferma numeri**. Compare *Numeri confermati: WhatsApp è attivo.*

### Provare l'invio

1. Dal telefono di prova manda un messaggio al numero dell'azienda.
2. Scrivi il numero del telefono con il prefisso, per esempio `+39 333 1234567`.
3. Premi **Messaggio di prova**: il messaggio arriva sul telefono e nella diagnostica cambia **Ultimo messaggio di prova**.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Scrivi solo il nome dell'indirizzo pubblico, per esempio rossi.rsasoftware.cloud, senza https:// né percorso.* | L'indirizzo non è scritto bene. | Lascia solo il nome. |
| *Il collegamento resta su «Accesso a Meta completato» finché manca l'indirizzo pubblico del servizio: scrivilo qui sotto e premi «Salva indirizzo».* | Manca l'indirizzo. | Scrivilo e premi **Salva indirizzo**. |
| *Scrivi il numero col prefisso internazionale, per esempio +39 333 1234567.* | Manca il prefisso. | Aggiungi `+39`. |
| *Il numero deve avere da 8 a 15 cifre, senza lettere.* | Il numero di prova non è valido. | Correggilo. |
| *Il file dei segreti di WhatsApp di questo servizio è di un'altra installazione: questo servizio non elabora i messaggi di WhatsApp. Per sistemare serve l'intervento di R.S.A.* | Il programma è stato copiato da un altro server. | Chiama l'assistenza. |
| *Nessun evento da rielaborare.* | Non ci sono errori. | Non serve fare nulla. |
| *Lettura dello stato non riuscita.* | Il servizio non risponde. | Riprova con **Aggiorna**; se si ripete, chiama l'assistenza. |

## Note

- Meta accetta il messaggio di prova solo se quel numero ha scritto all'azienda nelle ultime 24 ore.
- Se il programma viene spostato su un altro server il collegamento va rifatto: premi **Collega** e conferma con **Ricrea e collega**.
- Facile Next non ha una casella in cui leggere i messaggi WhatsApp ricevuti.

## Vedi anche

- [Email e SMS](email-e-sms.md)
- [Permessi](../utenti/permessi.md)
- [Impostazioni](impostazioni.md)
