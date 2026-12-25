---
title: Elaborazioni e avvisi
description: "Seguire i lavori lunghi che proseguono da soli e leggere gli avvisi del programma."
percorso: Barra in alto ▸ Elaborazioni, Avvisi
pagina: ElaborazioniMenu.vue
---

# Elaborazioni e avvisi

Due icone della barra in alto: una segue i lavori lunghi, l'altra raccoglie gli avvisi del programma.

!!! info "In sintesi"

    - **Dove si trova:** icone **Elaborazioni** (ingranaggio) e **Avvisi** (campanella) nella barra in alto a destra
    - **Quando si usa:** dopo aver lanciato un ricalcolo o un altro lavoro lungo, e quando compare un numero sull'icona

---

## A cosa serve

I lavori lunghi, come i ricalcoli, non ti obbligano ad aspettare: proseguono in background, cioè per conto loro, anche se chiudi la scheda o il browser. L'icona **Elaborazioni** gira finché ce n'è uno in corso; il numero dice quanti sono finiti senza che tu li abbia ancora visti.

## La schermata

![Elaborazioni e avvisi: la schermata](../assets/img/utility/elaborazioni-e-avvisi.png)

Il menu **Elaborazioni** ha due parti: **In corso**, con l'avanzamento, e **Concluse**, con quelle degli ultimi 7 giorni. L'icona **Avvisi** compare solo quando hai almeno un avviso.

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Manda in background** | Chiude il riquadro di avanzamento. Il lavoro prosegue. |
| **Annulla** | Ferma il lavoro al termine del passo in corso. Non tutti i lavori si possono annullare. |
| **Vedi** | Apre la schermata con l'esito. |
| **Scarica** | Scarica il file prodotto. |
| **Riprova** | Rilancia un lavoro non completato. |
| **Segna tutti come letti** | Azzera il numero degli avvisi. |
| **Elimina** | Toglie l'avviso dall'elenco. |

## Come si fa

### Lanciare un lavoro lungo e continuare a lavorare

1. Avvia il lavoro dalla sua schermata, per esempio da [Ricalcolo](ricalcolo.md).
2. Se compare il riquadro di avanzamento, premi **Manda in background**.
3. Nella finestra **Elaborazione avviata** scegli **Chiudi la scheda**, o **Resta qui** per tenere aperta la schermata.
4. Quando il lavoro finisce compare un messaggio in alto a destra e il numero sull'icona aumenta.
5. Premi **Elaborazioni**, poi **Vedi** o **Scarica**.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *L'elaborazione è già in corso: la trovi nell'icona Elaborazioni in alto.* | Hai già lanciato lo stesso lavoro. | Aspetta che finisca. |
| *Elaborazione già in corso, lanciata da &lt;utente&gt;.* | Lo sta facendo un collega. | Aspetta che finisca. |
| *Annullamento in corso: si fermerà al termine del passo attuale* | Hai premuto **Annulla**. | Attendi. |
| *Interrotta: il servizio è stato riavviato durante l'elaborazione.* | Il server si è riavviato. | Premi **Riprova**. |
| *Il risultato non è più disponibile: rilancia l'elaborazione* | Il risultato è scaduto. | Rilancia il lavoro. |
| *Non è stato possibile avviare l'elaborazione.* | Il servizio non ha risposto. | Riprova; se si ripete, chiama l'assistenza. |

## Note

- Annullare un ricalcolo può lasciare i dati a metà: la domanda di conferma dice che cosa resta. In quel caso ripeti il lavoro.

## Vedi anche

- [Ricalcolo](ricalcolo.md)
- [Chat](chat.md)
