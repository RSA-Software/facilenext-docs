---
title: Riepiloghi e statistiche
description: "Ristampa delle fatture, riepiloghi per tipo di documento, statistiche e fatturato mensile."
percorso: "Vendite ▸ Fatture ▸ Stampa Fatture"
pagina: StampaFatture.vue
---

# Riepiloghi e statistiche

Raccoglie le stampe di controllo sui documenti emessi: ristampe, riepiloghi di periodo, statistiche, ordini da consegnare.

!!! info "In sintesi"

    - **Dove si trova:** Vendite ▸ Fatture ▸ Stampa Fatture, e la voce di riepilogo o stampa di ogni altro documento.
    - **Quando si usa:** a fine periodo, per controllare quanto hai emesso o per vedere l'andamento.

---

## A cosa serve

A fine mese stampi il riepilogo dei DDT con **Stato** STAMPATI e scopri quali non hai ancora fatturato. A fine anno le **Statistiche Mensili** mostrano come è andato ogni cliente.

I riepiloghi servono al controllo interno: non sono registri fiscali e si rifanno quante volte vuoi.

## La schermata

![Riepiloghi e statistiche: la schermata](../assets/img/vendite/riepiloghi-documenti.png)

Dove le stampe sono più d'una, le scegli dall'elenco a sinistra; a destra compaiono solo i campi che servono, in basso la spiegazione della stampa scelta.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Da Data**, **A Data**, **Registro** | Proposti dal primo e dall'ultimo documento dell'anno. |
| **Gruppo** | L'etichetta scritta sul documento. |
| **Cliente**, **Destinazione**, **Cat. Econom.**, **Agente**, **Operatore** | Filtri facoltativi: vuoti prendono tutto. |
| **Stato** | TUTTI, SALVATI, STAMPATI, ANNULLATI e lo stato finale del tipo di documento. |
| **Tipo Vendita** | Normale, trasfert o centro servizi. |
| **Raggruppam.** | Come sommare le righe: per esempio per cliente o per giorno. |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Aggiorna** | Rilegge numeri e date del primo e dell'ultimo documento. |
| **Azzera** | Riporta i campi al valore di partenza. |
| **Stampa** | Compone la stampa e la apre in PDF. |

## Come si fa

### Stampa Fatture

| Stampa | Che cosa dà |
|---|---|
| **Ristampa** | Le fatture già emesse, un file per ciascuna, per numero, data, cliente, agente o trasportatore. |
| **Riepilogo** | Una riga per fattura con imponibile, imposta e totale. |
| **Statistiche** | Ricavi e margini, per documento, cliente, agente o mese. |
| **Statistiche Mensili** | Il fatturato mese per mese di ogni cliente. **Escludi Note di Credito** le lascia fuori. |
| **Fatturato Mensile per …** | Il fatturato di un solo mese per Gruppo, Sottogruppo, Reparto, Cod. Iva, Fornitore, Marchio o Cat. Merceologica. Scegli quali documenti contare; **Una stampa per ogni agente** le separa. |

Le statistiche contano solo fatture emesse o contabilizzate, ed escludono i clienti che nella loro scheda sono esclusi dalle statistiche.

!!! warning "Includi Documenti non Stampati"

    Nella **Ristampa** questa spunta **emette** le fatture ancora SALVATE prima di stamparle, con i loro movimenti di magazzino e scadenze. Accendila solo se è quello che vuoi.

### Riepilogo Documenti

Vendite ▸ Doc. di Trasporto ▸ Riepilogo Documenti: DDT emessi a clienti, a fornitori o a entrambi. Per i clienti puoi raggruppare per cliente.

### Pro forma

Vendite ▸ Fatture Pro Forma ▸ Stampa Riepilogo e Statistiche: come per le fatture, sulle sole pro forma.

### Altri riepiloghi

Bolle, buoni, ricevute fiscali, preventivi, resi e consegne terzi hanno ciascuno la voce **Stampa Riepilogo**; autofatture e integrazioni hanno **Riepilogo Autofatture** (documenti a fornitori) e **Riepilogo Integrazioni** (documenti a clienti). Cambiano pochi campi:

- buoni di consegna: **Stato Pagam.**, per distinguere pagati e non pagati;
- preventivi: **Esito**, APERTI, NEGATIVI o POSITIVI;
- consegne terzi: **Cli. Concess.**, il concessionario, al posto dell'agente.

### Stampe Ordini Clienti

Vendite ▸ Ordini Clienti ▸ Stampe (anche nel menu Ordini).

| Stampa | Che cosa dà |
|---|---|
| **Stampa Riepilogo** | Un ordine per riga con imponibile, imposta e totale. |
| **Stampa Ordini per Cliente** | La merce ordinata da ogni cliente. Con lo stesso cliente in **Da Cliente** e **A Cliente** ne dà il dettaglio. |
| **Stampa Ordini per Articolo** | Quanto è ordinato di ogni articolo. Con **Tipo Stampa** SINTETICA aggiunge le esistenze. |
| **Stampa Ordini per Fornitore** | La merce ordinata dai clienti, divisa per fornitore: utile per decidere che cosa riordinare. |

**Includi Ordini Totalmente Evasi** aggiunge gli ordini già consegnati. Nelle stampe per cliente, articolo e fornitore gli ordini salvati e annullati non entrano.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Nessuna fattura da ristampare con questi filtri.* | Nessuna fattura trovata. | Allarga i filtri. |
| *Le fatture trovate non sono ancora state emesse: accendere "Includi Documenti non Stampati" per emetterle e ristamparle.* | Fatture solo salvate. | Confermale una per una, oppure accendi la spunta. |
| *Stanno per essere prodotti &lt;numero&gt; file, uno per fattura. Vuoi continuare?* | Ristampa numerosa. | Conferma o restringi i filtri. |
| *Indicare il mese.* | Manca il mese del fatturato mensile. | Sceglilo. |
| *Indicare almeno un tipo di documento da contare.* | Nessun documento spuntato. | Spunta almeno **Fatture**. |
| *Non c'e' nessun agente in archivio.* | Stampa per agente senza agenti. | Togli **Una stampa per ogni agente**. |
| *Indicare la data iniziale.* / *La data finale deve essere maggiore o uguale a quella iniziale.* | Periodo errato. | Correggi le date. |
| *Indicare un intervallo di clienti valido: "A Cliente" non puo' essere vuoto o minore di "Da Cliente".* | Intervallo errato. | Correggi i codici. |

## Vedi anche

- [Stampe vendite](stampe-vendite.md)
- [Analisi vendite](../analisi-dati/analisi-vendite.md)
- [Gestione dei documenti](gestione-documenti.md)
