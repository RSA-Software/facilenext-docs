---
title: Email e SMS
description: "Scrivere e mandare un'email o un SMS prendendo i destinatari dagli archivi."
percorso: Barra in alto ▸ Email, SMS
pagina: Email.vue
---

# Email e SMS

Manda un messaggio libero a clienti, fornitori o contatti della rubrica, senza uscire dal programma.

!!! info "In sintesi"

    - **Dove si trova:** icone **Email** e **SMS** nella barra in alto a destra
    - **Quando si usa:** per una comunicazione che non riguarda un documento già aperto

---

## Prima di cominciare

- L'account di posta e il fornitore degli SMS si impostano nella scheda della [ditta](../archivi/ditte.md).
- Gli SMS sono un servizio a pagamento del fornitore scelto.
- Per mandare una fattura o un ordine conviene usare il comando di invio del documento, che allega il file da solo.

## La schermata

![Email e SMS: la schermata](../assets/img/utility/email-e-sms.png)

## Come si fa

### Email

1. Premi l'icona **Email** nella barra in alto.
2. In **A** scrivi l'indirizzo, oppure premi **Rubrica**, **Clienti** o **Fornitori** accanto al campo.
3. Se usi un elenco, cerca il nome e clicca la riga: l'indirizzo si aggiunge a quelli già scritti.
4. Compila **Oggetto** e **Messaggio**. La firma del tuo utente è già in fondo al testo.
5. Se serve un allegato, premi **Aggiungi file**.
6. Premi **Invia**. Compare *Il messaggio è stato inviato correttamente.* e la schermata si svuota.

| Elemento | Descrizione |
|---|---|
| **A** | I destinatari, separati da virgola o punto e virgola. È obbligatorio. |
| **CC** | Chi riceve una copia, visibile a tutti. |
| **CCN** | Chi riceve una copia senza che gli altri lo vedano. |
| **Allegati** | I file aggiunti. La crocetta li toglie. |
| **Svuota** | Cancella tutto e ricomincia. |

### SMS

1. Premi l'icona **SMS** nella barra in alto.
2. In **Destinatari** scrivi i cellulari separati da virgola, oppure premi **Rubrica** e scegli una voce: si aggiungono tutti i suoi cellulari.
3. Scrivi il **Messaggio**. Sotto leggi i caratteri usati e quanti SMS servono per ogni destinatario.
4. Per mandarlo più tardi cambia **Data e ora di invio**. Con una data passata o l'ora attuale parte subito.
5. Premi **Invia** e conferma con **Invia**.
6. Compare *Messaggio inviato correttamente.*, oppure *Messaggio programmato correttamente.*

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Nessun indirizzo trovato.* | L'elenco non ha email per quella ricerca. | Cerca un altro nome o scrivi l'indirizzo a mano. |
| *Invio dell'email non riuscito.* | Il server di posta non ha accettato il messaggio. | Controlla l'indirizzo e i dati della posta nella ditta. |
| *Non è stato impostato nessun destinatario!* | Manca il numero. | Scrivilo o prendilo dalla rubrica. |
| *Non è stato impostato nessun testo da inviare!* | Il messaggio è vuoto. | Scrivi il testo. |
| *&lt;nome&gt; non ha numeri di cellulare.* | La voce della rubrica ha solo numeri fissi. | Aggiungi il cellulare nella [rubrica](../archivi/rubrica.md). |
| *Per inviare il testo inserito è necessario inviare più di un messaggio!* | Il testo supera la lunghezza di un SMS. | Conferma, o annulla e accorcia il testo. |
| *Il messaggio è partito, ma questi numeri non sono validi e sono stati scartati: &lt;numeri&gt;* | Alcuni numeri sono sbagliati. | Correggili e rimanda solo a quelli. |
| *Il Provider SMS non è impostato: sceglilo nella scheda della ditta, linguetta Comunicazioni, riquadro SMS.* | Nella ditta non è scelto il fornitore degli SMS. | Sceglilo nella scheda della [ditta](../archivi/ditte.md). |
| *Per inviare gli SMS manca il campo &lt;campo&gt;: compilalo nella scheda della ditta, linguetta Comunicazioni, riquadro SMS.* | Manca **Email Provider**, **Utente**, **Password** o **Token**, secondo il fornitore scelto. | Compila il campo indicato. |

## Vedi anche

- [Rubrica](../archivi/rubrica.md)
- [Il mio profilo](../utenti/il-mio-profilo.md)
- [Chat](chat.md)
