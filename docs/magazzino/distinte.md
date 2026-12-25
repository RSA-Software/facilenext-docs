---
title: Distinte di Produzione
description: "Elenco dei componenti di ogni articolo prodotto, con quantità, scarti e costi."
percorso: Magazzino ▸ Produzione ▸ Distinta di Produzione
pagina: DistintaView.vue
---

# Distinte di Produzione

La distinta è la ricetta di un articolo: quali componenti servono, in che quantità e con quale costo.

!!! info "In sintesi"

    - **Dove si trova:** menu **Magazzino** ▸ **Produzione** ▸ **Distinta di Produzione**
    - **Quando si usa:** prima di produrre un articolo per la prima volta, e quando cambia la composizione

---

## A cosa serve

La distinta indica i componenti per una certa quantità di prodotto. Esempio: per 10 confezioni regalo servono 10 scatole, 30 vasetti e 5 metri di nastro. [Avanzamento Produzione](produzione.md) e [Fabbisogno](fabbisogno-produzione.md) partono da qui.

Un componente può avere a sua volta una distinta: nella griglia è in grassetto.

## Prima di cominciare

- Il prodotto e i componenti devono essere [articoli](../archivi/articoli.md) in archivio.

## La schermata

![Distinte di Produzione: la schermata](../assets/img/magazzino/distinte.png)

L'elenco mostra un articolo per riga con numero di componenti e costo. Nella scheda, in alto c'è l'**Articolo Prodotto** e sotto i **Componenti** con il **Totale**.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Codice**, **Descrizione** | Il prodotto. Il codice non si cambia su una distinta già salvata. |
| **Q.tà Prodotta** | La quantità di prodotto a cui si riferiscono i componenti. |
| **Cod. Art. Fornitore**, **Mis.** | Codice del fornitore e unità di misura del componente. |
| **Quantità** | Quanto componente serve. |
| **Sfrido** | Quanto se ne perde nella lavorazione, nella stessa unità. |
| **Costo Unitario** | Il costo del componente. |
| **Costo Totale** | Il costo unitario per la somma di quantità e sfrido. |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Nuova Distinta**, **Modifica**, **Elimina** | Gestiscono la distinta. |
| **Aggiungi Componente** | Aggiunge una riga. |
| **Costi da Acquisto** | Riporta su ogni componente l'ultimo prezzo d'acquisto. |
| **Duplica** | Copia la distinta su un altro articolo. |
| **Stampa** | Stampa la distinta, con o senza i costi. |
| **Stampa Elenco** | Dall'elenco, apre la stampa di tutte le distinte. |

## Come si fa

### Creare una distinta

1. Premi **Nuova Distinta**.
2. Scegli il **Codice** del prodotto.
3. Scrivi la **Q.tà Prodotta**.
4. Premi **Aggiungi Componente** e indica articolo, **Quantità** e, se c'è, **Sfrido**.
5. Ripeti per ogni componente.
6. Premi **Costi da Acquisto** per compilare i costi.
7. Premi **Salva**: la distinta compare in elenco con il suo costo.

### Copiare una distinta

1. Apri la distinta di partenza.
2. Premi **Duplica**.
3. Scegli l'articolo di destinazione.
4. Se ha già una distinta, conferma la sostituzione: la nuova distinta contiene gli stessi componenti.

### Stampa Elenco Distinte di Produzione

1. Apri **Magazzino** ▸ **Produzione** ▸ **Stampa Elenco Distinte**.
2. Lascia o togli la spunta **Stampa anche i costi**.
3. Premi **Stampa**: si apre l'elenco delle distinte con i componenti.

### Aggiornamento Costi delle Distinte

1. Apri **Magazzino** ▸ **Produzione** ▸ **Aggiornamento Costi**.
2. Premi **Aggiorna i Costi** e conferma.
3. Leggi quante righe di distinta sono state aggiornate.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Indicare l'articolo da produrre.* | Manca il prodotto. | Sceglilo. |
| *La quantita prodotta deve essere maggiore di zero.* | **Q.tà Prodotta** è zero. | Scrivila. |
| *Un componente non puo' essere l'articolo prodotto.* | Hai messo il prodotto fra i suoi componenti. | Togli la riga. |
| *Non ci sono righe valide.* | Nessun componente ha codice e quantità. | Completa almeno una riga. |
| *Ci sono componenti con il costo a zero. Continuare ?* | Qualche costo manca. | Premi **Costi da Acquisto** o prosegui. |
| *La distinta di &lt;articolo&gt; viene copiata su &lt;articolo&gt;, al posto di quella che ha adesso. Confermi ?* | L'articolo di arrivo ha già una distinta. | Conferma solo se la vecchia non serve. |
| *Vuoi cancellare la distinta di &lt;articolo&gt; ? Vanno via tutti i suoi componenti.* | Hai premuto **Elimina**. | Conferma o annulla. |
| *Confermi l'aggiornamento dei costi delle distinte di produzione ?* | Avvii l'aggiornamento di tutti i costi. | Leggi l'avviso qui sotto. |

## Note

!!! warning "L'aggiornamento dei costi non si annulla"

    **Aggiorna i Costi** riscrive il costo di tutti i componenti di tutte le distinte con l'ultimo prezzo d'acquisto. I costi scritti a mano si perdono e i componenti mai acquistati, come i semilavorati, vanno a zero.

- Le righe senza codice, o con quantità e sfrido entrambi a zero, non vengono salvate.

## Vedi anche

- [Avanzamento Produzione](produzione.md)
- [Fabbisogno di Produzione](fabbisogno-produzione.md)
- [Articoli](../archivi/articoli.md)
