---
title: Liste di Mailing
description: "Gruppi di clienti a cui mandare email, SMS ed etichette in una volta sola."
percorso: Archivi ▸ Clienti ▸ Liste di Mailing
pagina: MailingList.vue
---

# Liste di Mailing

Qui raccogli i clienti in liste e scrivi a tutti insieme, per email o per SMS, oppure ne stampi le etichette.

!!! info "In sintesi"

    - **Dove si trova:** Archivi ▸ Clienti ▸ Liste di Mailing
    - **Quando si usa:** per promozioni, avvisi di chiusura, comunicazioni a un gruppo di clienti

---

## A cosa serve

Una lista è un elenco di clienti con un nome, che resta in archivio e si riusa. La riempi un cliente alla volta oppure con un filtro, anche sugli acquisti.

Esempio: vuoi avvisare chi nell'ultimo anno ha comprato articoli di un certo marchio. Crei la lista *PROMO MARCHIO*, aggiungi il gruppo filtrando per periodo e marchio, e mandi l'email.

## Prima di cominciare

- I [clienti](clienti.md), con **Email** e **Cellulare** compilati.
- Per scrivere email la posta in uscita, per gli SMS il servizio di invio: vedi [Email e SMS](../utility/email-e-sms.md).

## La schermata

![Liste di Mailing: la schermata](../assets/img/archivi/liste-di-mailing.png)

In alto scegli la **Lista** e trovi i comandi per gestirla. Sotto ci sono i clienti della lista, ciascuno con una spunta: all'apertura sono tutti selezionati. Il doppio clic apre la scheda del cliente.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Lista** | La lista su cui lavori. |
| **SMS**, **Mail** | L'esito dell'ultimo invio: **OK** o **ERR**. Si vede solo finché resti sulla schermata. |
| **Descrizione**, **Telefono**, **Cellulare 1**, **Cellulare 2**, **Cellulare 3**, **Email**, indirizzo | I dati presi dalla scheda del cliente. |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Nuova**, **Modifica** | Crea una lista o ne cambia il nome (30 caratteri). |
| **Duplica** | Crea una copia della lista con gli stessi clienti. |
| **Elimina** | Cancella la lista. I clienti restano in archivio. |
| **Stampa Liste** | Stampa l'elenco delle liste. |
| **Aggiungi** (++f8++) | Aggiunge un cliente scelto dalla ricerca. |
| **Gruppo** (++f9++) | Aggiunge tutti i clienti che rispondono a un filtro. |
| **Scheda** | Apre la scheda del cliente. |
| **Rimuovi** | Toglie dalla lista i clienti selezionati. |
| **Rim. non sel.** | Toglie quelli non selezionati. |
| **Svuota** | Toglie tutti i clienti dalla lista. |
| **Selez.** (++f7++), **Deselez.** (++f6++) | Mette o toglie tutte le spunte. |
| **Email** (++f2++) | Scrive un'email ai clienti selezionati. |
| **SMS** (++f3++) | Manda un SMS ai clienti selezionati. |
| **Esp. Excel** (++f4++) | Esporta le righe selezionate. |
| **Elenco** (++f5++) | Stampa i clienti della lista. |
| **Etichette** | Stampa le etichette con gli indirizzi. |

## Come si fa

### Creare una lista e riempirla con un filtro

1. Premi **Nuova**, scrivi la **Descrizione** e salva.
2. Premi **Gruppo**.
3. In **Generale** scegli i filtri sull'anagrafica: per esempio la zona, e **Solo con email** se vuoi scrivere per posta.
4. Se ti interessano gli acquisti, compila **Movimenti** (periodo, causale, agente) o **Articoli** (gruppo, reparto, fornitore, marchio e altri). Restano solo i clienti che hanno movimenti di quel tipo, e la ricerca dura di più.
5. Premi **Aggiungi alla lista**. Compare quanti clienti sono stati trovati e quanti aggiunti.

### Mandare un'email

1. Scegli la **Lista** e lascia la spunta solo a chi deve ricevere.
2. Premi **Email**.
3. Scrivi **Oggetto** e messaggio: la firma è già in fondo.
4. Premi **Invia**. A fine invio leggi quante email sono partite e quante sono in errore; nella colonna **Mail** vedi l'esito cliente per cliente.

### Mandare un SMS

1. Seleziona i clienti e premi **SMS**.
2. Scrivi il messaggio: un contatore dice quanti caratteri hai usato.
3. Conferma l'invio. Il messaggio parte verso **tutti** i cellulari di ogni cliente, non solo il primo.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Scegliere prima una lista.* | Nessuna lista scelta. | Sceglila o creane una. |
| *La lista non contiene ancora nessun cliente.* | La lista è vuota. | Usa **Aggiungi** o **Gruppo**. |
| *Nessuna riga selezionata.* | Il comando lavora sui clienti con la spunta. | Metti la spunta o premi **Selez.** |
| *Non ci sono righe non selezionate.* | Hai premuto **Rim. non sel.** con tutte le spunte messe. | Togli la spunta a chi vuoi rimuovere. |
| *Trovati &lt;numero&gt; clienti, aggiunti alla lista &lt;numero&gt;.* | Esito dell'aggiunta. Chi era già in lista non si ripete. | Niente. |
| *Il codice cliente finale è minore di quello iniziale.* | Intervallo scambiato nel filtro. | Correggilo. |
| *La data finale è precedente alla data iniziale.* | Periodo scambiato nel filtro. | Correggilo. |
| *Confermi l'eliminazione della lista "&lt;lista&gt;" e dei suoi &lt;numero&gt; clienti?* | Hai premuto **Elimina**. | Conferma: si cancella la lista, non i clienti. |
| *Confermi la rimozione di tutti i &lt;numero&gt; clienti dalla lista?* | Hai premuto **Svuota**. | Conferma solo se vuoi ripartire da zero. |
| *Server SMTP non impostato: impossibile procedere.* | Manca la posta in uscita. | Impostala: vedi [Email e SMS](../utility/email-e-sms.md). |
| *Nessun provider SMS configurato: impossibile procedere.* | Manca il servizio SMS. | Impostalo: vedi [Email e SMS](../utility/email-e-sms.md). |
| *Non è stato impostato nessun testo da inviare!* | SMS vuoto. | Scrivi il messaggio. |
| *Confermi l'invio dell'SMS ai &lt;numero&gt; numeri dei destinatari selezionati?* | Conferma prima di spedire. | Controlla il numero: ogni SMS ha un costo. |
| *Per inviare il testo inserito è necessario inviare più di un messaggio! Confermi l'invio di &lt;numero&gt; SMS per ognuno dei &lt;numero&gt; numeri?* | Il testo supera la lunghezza di un SMS. | Accorcialo, o conferma il costo maggiore. |
| *Inviate &lt;numero&gt; email, &lt;numero&gt; in errore.* | Esito dell'invio. Per gli SMS: *Inviati &lt;numero&gt; messaggi, &lt;numero&gt; in errore.* | Guarda le righe con **ERR** e correggi il recapito. |

## Note

- Una lista fatta con **Gruppo** non si aggiorna da sola: i clienti nuovi vanno aggiunti ripetendo il filtro.
- Un messaggio partito non si può richiamare. Durante l'invio, **Interrompi** ferma quelli non ancora spediti.

## Vedi anche

- [Gestione Clienti](clienti.md)
- [Gestione Compleanni](compleanni.md)
- [WhatsApp](../utility/whatsapp.md)
