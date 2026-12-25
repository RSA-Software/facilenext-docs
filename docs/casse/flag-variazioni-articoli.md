---
title: Flag Variazioni Articoli
description: "Gli articoli cambiati e non ancora mandati alle casse: elenco e azzeramento del segnale."
percorso: Casse e Bilance ▸ Flag Variazioni Articoli
pagina: FlagVariazioniArticoli.vue
---

# Flag Variazioni Articoli

Mostra gli articoli cambiati dopo l'ultimo invio e permette di spegnere il segnale che li tiene in attesa.

!!! info "In sintesi"

    - **Dove si trova:** menu **Casse e Bilance** ▸ **Flag Variazioni Articoli**; la stessa schermata è nel menu **Trasferimenti**
    - **Quando si usa:** per sapere che cosa partirà con il prossimo invio, o per azzerare il segnale dopo un invio a casse che non lo fanno da sole

---

## A cosa serve

Quando crei un articolo o ne cambi i dati che interessano la cassa, come il prezzo, l'IVA, la descrizione o il codice a barre, il programma accende un segnale sulla sua scheda: il **flag variazioni**. **Invio Variazioni Articoli** prende solo gli articoli con il flag acceso.

## La schermata

![Flag Variazioni Articoli: la schermata](../assets/img/casse/flag-variazioni-articoli.png)

In alto è scritto quanti articoli hanno il flag acceso. A sinistra scegli **Stampa Articoli con Flag Attivo** o **Azzera Flag Variazioni**.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| Filtri sugli articoli | Nella stampa: gli stessi filtri delle [Stampe Bilance](stampe-bilance.md). |
| **Ordinamento** | Nella stampa: `Casuale`, `Codice` o `Descrizione`. |
| **Articoli con Flag Acceso** | Nell'azzeramento: quanti articoli verranno spenti. |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Stampa** | Stampa gli articoli con il flag acceso. |
| **Azzera flag** | Spegne il flag su tutti gli articoli. |

## Come si fa

### Azzerare il flag dopo un invio

1. Controlla che la cassa abbia letto i file.
2. Scegli **Azzera Flag Variazioni** e premi **Azzera flag**.
3. Conferma con **Azzera**: compare *Flag azzerato su &lt;numero&gt; articoli.*

!!! warning "Azzera solo dopo che tutte le casse hanno caricato gli articoli"
    Gli articoli azzerati non partono più con le variazioni: per rimandarli devi fare un invio completo o modificarli di nuovo.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Nessun articolo ha il flag variazioni acceso.* | Non ci sono articoli in attesa. | Nessuna azione. |
| *Vuoi spegnere il flag variazioni su &lt;numero&gt; articoli? L’operazione non si può annullare.* | Conferma dell'azzeramento. | **Azzera** per procedere, **No** per lasciare tutto com'è. |

## Vedi anche

- [Casse](casse.md)
- [Gestione e Stampa Frontalini](frontalini.md)
