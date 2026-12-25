---
title: Analisi Fornitore
description: "Confrontare i prezzi di un fornitore con l'ultimo acquisto e con il prezzo migliore degli altri."
percorso: Archivi ▸ Listini Fornitori ▸ Analisi Fornitore
pagina: AnalisiFornitoreView.vue
---

# Analisi Fornitore

Mostra, articolo per articolo, se un fornitore è conveniente.

!!! info "In sintesi"

    - **Dove si trova:** Archivi ▸ Listini Fornitori ▸ Analisi Fornitore
    - **Quando si usa:** prima di un ordine o di una trattativa

---

## A cosa serve

Esempio: ROSSI SRL ti propone un ordine. Apri l'analisi e vedi quali prodotti altri ti vendono a meno e di quanto.

## Prima di cominciare

- Il [listino del fornitore](listini-fornitori.md), con le righe collegate ai tuoi articoli.

## La schermata

![Analisi Fornitore: la schermata](../assets/img/archivi/analisi-fornitore.png)

In alto il fornitore; sotto, i suoi articoli. I contatori dicono quanti sono, quanti hanno il prezzo migliore in promozione (**da promozione**) e quanti costano di più che altrove (**più cari del migliore**).

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Listino** | Il prezzo netto del fornitore scelto. |
| **Ultimo Prezzo Acq.**, **Ultimo Acq.**, **Fornitore Ult. Acq.** | Quanto l'hai pagato l'ultima volta, quando e da chi. |
| **% Scost. Acq/Lis** | La differenza fra il listino e l'ultimo acquisto. |
| **Fornitore Migliore**, **Listino Migliore** | Chi lo vende a meno, contando anche le offerte in corso. |
| **% Scost. Mig/Lis** | La differenza fra il listino e il prezzo migliore. |

Colori: scostamento rosso se il fornitore scelto è più caro, verde se conviene; prezzo migliore in verde grassetto se viene da un'offerta.

**Barcode**, **Esistenza** e **Ultimo Acq.** si vedono solo sugli schermi larghi.

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Cerca fornitore** | Sceglie il fornitore. |
| **Aggiorna** | Rilegge i dati. |
| **Esporta Excel** ++f2++ | Salva l'analisi in un foglio. |

## Come si fa

### Controllare un fornitore

1. Premi **Cerca fornitore** e scegli.
2. Clicca il titolo **% Scost. Mig/Lis** per mettere in fila gli articoli.
3. Guarda le righe in rosso: sono quelle su cui trattare o da ordinare altrove.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Fornitore non trovato.* | Il codice non esiste. | Usa la lente. |
| *Questo fornitore non ha articoli a listino collegati all'anagrafica.* | Il listino manca, o le righe non hanno un tuo articolo. | Collegale in [Listini Fornitori](listini-fornitori.md). |

## Note

Le righe di listino senza un tuo articolo non compaiono.

## Vedi anche

- [Listini Fornitori](listini-fornitori.md)
- [Ordini a fornitori](../ordini/ordini-fornitori.md)
