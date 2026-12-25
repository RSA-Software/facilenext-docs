---
title: Cancellazione Variazioni Listini
description: "Eliminare le variazioni di prezzo di un periodo, applicate o in attesa."
percorso: Archivi ▸ Listini Vendita ▸ Cancella Variazioni Listini
pagina: CancellaVariazioniListiniView.vue
---

# Cancellazione Variazioni Listini

Toglie dall'archivio le variazioni di listino con decorrenza nel periodo indicato.

!!! info "In sintesi"

    - **Dove si trova:** Archivi ▸ Listini Vendita ▸ Cancella Variazioni Listini
    - **Quando si usa:** per annullare prezzi preparati per errore, o ripulire quelli vecchi

---

## A cosa serve

Esempio: hai importato un listino con la decorrenza sbagliata. Indichi quel giorno, cancelli le variazioni e ripeti l'importazione.

I prezzi già scritti sui listini non cambiano.

## Prima di cominciare

- Il permesso di cancellare i listini.

## La schermata

![Cancellazione Variazioni Listini: la schermata](../assets/img/archivi/cancella-variazioni.png)

In alto listino, periodo e filtri sugli articoli. Nel titolo c'è il numero di variazioni trovate, che si aggiorna a ogni modifica. Sotto, le **Variazioni non cancellate**.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Listino** | Parte da quello della ditta. Vuoto indica le variazioni di costo. |
| **Dal**, **Al** | Il periodo di decorrenza. |
| **Codice**, **Gruppo**, **Sottogruppo**, **Classificazione** | Restringono agli articoli scelti. |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Cancella variazioni** | Elimina le variazioni trovate. È spento se non ce ne sono. |

## Come si fa

### Cancellare le variazioni di un giorno

1. Scegli il **Listino** e scrivi il giorno in **Dal** e **Al**.
2. Controlla il numero nel titolo.
3. Premi **Cancella variazioni**.
4. Rileggi il riepilogo e premi **Cancella**: un messaggio dice quante sono state cancellate.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Il suo profilo non ha il permesso di cancellare le variazioni di listino.* | Ti manca il permesso. | Chiedi all'amministratore. |
| *La data finale è precedente alla data iniziale.* | Le date sono invertite. | Correggile. |
| *&lt;numero&gt; variazioni di listino cancellate.* | L'operazione è riuscita. | Niente. |

## Note

!!! warning "Si cancellano tutte"

    Anche quelle già applicate, di cui si perde la traccia. L'operazione non si annulla.

## Vedi anche

- [Apporta Variazioni](apporta-variazioni.md)
- [Variazioni Listini](variazioni-listini.md)
