---
title: Giri agenti
description: "I giri di visita degli agenti: crearli, assegnarvi i clienti, stampare elenco ed etichette."
percorso: Archivi ▸ Agenti - Capi Area
pagina: GiriAgentiView.vue
---

# Giri agenti

Un giro è l'itinerario di visita di un agente in un giorno della settimana. Qui crei i giri, vi metti i clienti e li stampi.

!!! info "In sintesi"

    - **Dove si trova:** Archivi ▸ Agenti - Capi Area, voci **Giri Agenti**, **Associazione Giri**, **Stampa Giro Agente**, **Stampa Etichette Giri Agenti**
    - **Quando si usa:** per organizzare le visite di chi gira per clienti

---

Le quattro schermate si usano in quest'ordine: prima crei i giri, poi vi assegni i clienti, infine stampi. Servono gli [agenti](agenti.md) e i [clienti](clienti.md) già in archivio.

## Giri Agenti

![Giri agenti: la schermata](../assets/img/archivi/giri-agenti.png)

| Elemento | Descrizione |
|---|---|
| **Codice** | Numero che identifica il giro. |
| **Descrizione** | Il nome, obbligatorio: per esempio *COSTA NORD*. |
| **Giorno** | Il giorno della settimana in cui si fa. |

**Stampa** produce l'elenco dei giri in PDF.

## Associazione Giri

![Giri agenti: la schermata](../assets/img/archivi/associazione-giri.png)

Dice in quali giri dell'agente passa un cliente, o una sua destinazione, e in quale ordine. Scelto il cliente, in alto leggi se l'associazione esiste già o è nuova.

| Elemento | Descrizione |
|---|---|
| **Agente**, **Cliente** | Obbligatori. |
| **Destinazione** | Solo se l'agente visita un indirizzo diverso dalla sede. |
| **Giro**, **Giro 2**, **Giro 3** | Fino a tre giri. Il primo è obbligatorio. |
| **Sequenza** | La posizione del cliente nel giro: 1 è il primo da visitare. |

| Comando | Effetto |
|---|---|
| **Salva** (++f2++) | Registra l'associazione. |
| **Elimina** (++f6++) | Cancella quella a video, dopo una conferma. |

### Mettere un cliente in un giro

1. Scegli il **Cliente**: se è già in un giro si caricano i suoi dati, agente compreso.
2. Scegli o correggi l'**Agente**.
3. Scegli il **Giro** e scrivi la **Sequenza**.
4. Premi **Salva**. In alto compare **Associazione esistente**.

## Stampa Giro Agente

L'elenco dei clienti che l'agente visita in un giro. Scegli **Agente** e **Giro** e premi **Stampa**, o ++f2++.

Il giro viene cercato fra tutti e tre quelli del cliente: entra anche chi lo ha come secondo o terzo.

## Stampa Etichette Giri Agenti

Le etichette dei clienti del giro, con gli stessi campi e le stesse regole della stampa precedente.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Indicare l'agente.* | Manca l'agente. | Sceglilo con la lente. |
| *Indicare il cliente.* | Manca il cliente. | Sceglilo con la lente. |
| *Indicare il giro.* | Manca il giro. | Sceglilo con la lente. |
| *La destinazione non appartiene al cliente indicato.* | La destinazione è di un altro cliente. | Sceglila dall'elenco del cliente. |
| *Eliminare l'associazione del cliente &lt;cliente&gt;?* | Hai premuto **Elimina**. | Conferma se il cliente non va più visitato. |
| *Non è possibile eliminare il record.* | Il giro ha clienti assegnati o è scritto su qualche documento. | Togli i clienti dal giro; se è usato nei documenti, lascialo in archivio. |
| *Il report non ha prodotto alcun risultato.* | Nel giro non ci sono clienti di quell'agente. | Controlla **Agente** e **Giro**. |

## Note

Per lo stesso cliente e la stessa destinazione c'è una sola associazione: scegliendo un altro agente e salvando, il cliente passa a lui. Per dividere un cliente fra più agenti usa l'[Associazione Gruppi](associazione-gruppi.md).

## Vedi anche

- [Agenti](agenti.md)
- [Associazione Gruppi](associazione-gruppi.md)
