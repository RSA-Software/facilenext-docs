---
title: Fabbisogno di Produzione
description: "Calcolo dei componenti che servono per produrre certe quantità, con quello che manca in magazzino."
percorso: Magazzino ▸ Produzione ▸ Fabbisogno di Produzione
pagina: FabbisognoProduzione.vue
---

# Fabbisogno di Produzione

Calcola quali componenti servono per una produzione e quanti ne mancano.

!!! info "In sintesi"

    - **Dove si trova:** menu **Magazzino** ▸ **Produzione** ▸ **Fabbisogno di Produzione**
    - **Quando si usa:** prima di avviare una produzione o di ordinare i materiali

---

## A cosa serve

Scrivi quanto vuoi produrre, o fallo ricavare dagli ordini dei clienti, e il programma somma i componenti di tutte le distinte e li confronta con l'esistenza. Se un componente ha a sua volta una distinta (un semilavorato) scende anche nei suoi componenti.

È solo un calcolo: non impegna merce e non crea ordini.

## Prima di cominciare

- Gli articoli da produrre devono avere una [distinta](distinte.md).

## La schermata

![Fabbisogno di Produzione: la schermata](../assets/img/magazzino/fabbisogno-produzione.png)

In alto il **Deposito**; poi la griglia **Cosa Produrre**, con gli articoli che hanno una distinta, e la griglia **Fabbisogno** con il risultato. In fondo ci sono i totali e il **Costo Previsto**.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Q.tà da Produrre** | La quantità: è l'unica colonna che si scrive. |
| **Lotto Distinta** | La quantità di prodotto a cui si riferisce la distinta. |
| **Costo Previsto** | Il costo secondo la distinta. |
| **Q.tà** | Quanto componente serve. |
| **Sfrido** | Lo scarto previsto dalla distinta. |
| **Esistenza** | Quanto ce n'è nel deposito. |
| **Fabbisogno** | Quanto manca. |
| **Origine** | `Semilavorato` se si produce, `Acquisto` se si compra. |
| **Liv.** | La profondità: 1 per i componenti diretti, 2 per i componenti di un semilavorato e così via. |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Calcola** (++f4++) | Calcola il fabbisogno. |
| **Da Ordini** (++f5++) | Riporta le quantità dagli ordini dei clienti. |
| **Azzera** (++f6++) | Toglie tutte le quantità. |
| **Stampa** (++f2++) | Stampa il fabbisogno; se le quantità sono cambiate lo ricalcola. |
| **Esp. Excel** | Scarica il risultato. |

## Come si fa

### Calcolare il fabbisogno dagli ordini

1. Scegli il **Deposito**.
2. Premi **Da Ordini**.
3. Indica **Data Ordine** o **Data Consegna**. I periodi vuoti non filtrano; gli ordini senza data di consegna entrano sempre.
4. Premi **Applica**: le quantità ordinate si sommano nella colonna **Q.tà da Produrre**.
5. Premi **Calcola**: nella griglia **Fabbisogno** vedi che cosa manca.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Indicare il deposito.* | Manca il deposito. | Sceglilo. |
| *Nessuna quantità di prodotto inserita !* | La colonna **Q.tà da Produrre** è vuota. | Scrivi almeno una quantità. |
| *Nessun ordine da consegnare nel periodo indicato.* | Il filtro non trova ordini. | Allarga le date. |
| *Nessun ordine cliente in archivio per l'esercizio.* | Non ci sono ordini nell'anno. | Scrivi le quantità a mano. |
| *La data finale degli ordini è anteriore a quella iniziale.* | Date invertite. Lo stesso vale per la consegna. | Correggile. |
| *Nessuna distinta di produzione in archivio: non c'è niente di cui calcolare il fabbisogno.* | Non esistono distinte. | Creane una. |

## Vedi anche

- [Distinte di Produzione](distinte.md)
- [Avanzamento Produzione](produzione.md)
- [Ordini a fornitori](../ordini/ordini-fornitori.md)
