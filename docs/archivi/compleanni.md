---
title: Gestione Compleanni
description: "Chi compie gli anni in un periodo, con gli auguri per email o SMS."
percorso: Archivi ▸ Clienti ▸ Gestione Compleanni
pagina: Compleanni.vue
---

# Gestione Compleanni

Elenca i clienti che compiono gli anni in un periodo e permette di mandare loro gli auguri per email o per SMS.

!!! info "In sintesi"

    - **Dove si trova:** Archivi ▸ Clienti ▸ Gestione Compleanni
    - **Quando si usa:** ogni mattina, o una volta alla settimana per i giorni seguenti

---

## A cosa serve

Cerca le date di nascita sia nelle schede dei clienti sia nelle loro tessere fidelity, che nell'elenco sono scritte in corsivo. Conta solo giorno e mese: un periodo dal 28 dicembre al 5 gennaio funziona.

Esempio: il lunedì metti come periodo la settimana intera, programmi gli SMS e ognuno arriva nel giorno giusto.

## Prima di cominciare

- La **Data di Nascita** nella [scheda del cliente](clienti.md) o nella tessera fidelity.
- La posta in uscita o il servizio SMS: vedi [Email e SMS](../utility/email-e-sms.md).

## La schermata

![Gestione Compleanni: la schermata](../assets/img/archivi/compleanni.png)

Un elenco con una spunta per riga. L'imbuto apre il periodo, che in partenza è la giornata di oggi. Il doppio clic apre la scheda del cliente.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Data Iniziale**, **Data Finale** | Il periodo in cui cercare i compleanni. |
| **Compleanno**, **Anno** | Il giorno del compleanno e l'anno di nascita. |
| **SMS**, **Mail** | L'esito dell'invio, **OK** o **ERR**. Si vede solo finché resti sulla schermata. |
| **Fidelity** | Il codice della tessera. |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Seleziona** (++f2++), **Deseleziona** (++f3++) | Mette o toglie tutte le spunte. |
| **Email** (++f4++) | Manda gli auguri per email ai selezionati. |
| **SMS** (++f5++) | Programma gli auguri per SMS ai selezionati. |
| **Stampa** (++f6++) | Stampa l'elenco. |

## Come si fa

### Mandare gli auguri

1. Apri i filtri con l'imbuto e scegli il periodo.
2. Lascia la spunta a chi vuoi salutare.
3. Premi **Email** oppure **SMS**. Oggetto, testo e firma sono già pronti: cambiali se vuoi.
4. Conferma. Le email partono subito, gli SMS il giorno del compleanno; nella riga compare l'esito.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *La data finale è precedente alla data iniziale.* | Periodo scambiato. | Correggilo. |
| *Nessuna riga selezionata.* | Nessuna spunta. | Seleziona almeno un cliente. |
| *Server SMTP non impostato: impossibile procedere.* | Manca la posta in uscita. | Vedi [Email e SMS](../utility/email-e-sms.md). |
| *Nessun provider SMS configurato: impossibile procedere.* | Manca il servizio SMS. | Vedi [Email e SMS](../utility/email-e-sms.md). |
| *Confermi l'invio dell'SMS ai &lt;numero&gt; destinatari selezionati?* | Conferma prima di spedire. | Controlla il numero e conferma. |

## Note

Le email partono nel momento in cui confermi: per salutare tutti nel giorno giusto, usa il periodo di un solo giorno.

## Vedi anche

- [Gestione Clienti](clienti.md)
- [Liste di Mailing](liste-di-mailing.md)
