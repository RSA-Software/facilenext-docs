---
title: Copia Listini
description: "Copiare i prezzi da un listino a un altro."
percorso: Archivi ▸ Listini Vendita ▸ Copia Listini
pagina: CopiaListiniView.vue
---

# Copia Listini

Ricopia prezzo, sconti e scaglioni di quantità da un listino a un altro.

!!! info "In sintesi"

    - **Dove si trova:** Archivi ▸ Listini Vendita ▸ Copia Listini
    - **Quando si usa:** per creare un listino partendo da uno esistente

---

## A cosa serve

Esempio: apri un secondo negozio e vuoi partire dagli stessi prezzi. Copi il listino 1 sul 4 e poi ritocchi solo quello che cambia.

## Prima di cominciare

- Il listino di arrivo nella [Tabella Listini](tabella-listini.md).
- Il permesso di modificare i listini.

## La schermata

![Copia Listini: la schermata](../assets/img/archivi/copia-listini.png)

In alto i due listini, poi i filtri sugli articoli; nel titolo, quanti articoli rientrano nel filtro. Sotto, le **Righe non copiate**.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Da Listino** | Il listino da copiare. |
| **A Listino** | Il listino su cui scrivere. |
| **Codice**, **Gruppo**, **Sottogruppo**, **Classificazione** | Senza filtri si copiano tutti gli articoli. |

### Copia Listino da Altra Ditta

La voce **Archivi ▸ Listini Vendita ▸ Copia Listino da Altra Ditta** apre la stessa schermata, ma **non è disponibile**: **Copia listino** risponde *Operazione non necessaria per archivi con gestione comune!* e non copia niente.

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Copia listino** | Copia i prezzi degli articoli del filtro. |

## Come si fa

### Copiare un listino

1. Scegli **Da Listino** e **A Listino**.
2. Controlla nel titolo il numero di articoli.
3. Premi **Copia listino**.
4. Premi **Copia**: un messaggio dice quante righe sono state copiate.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Indichi il listino di partenza.* | Manca il primo listino. | Sceglilo. |
| *Indichi un listino di arrivo diverso da quello di partenza.* | Manca il secondo, o sono uguali. | Scegline un altro. |
| *Il suo profilo non ha il permesso di modificare i listini.* | Ti manca il permesso. | Chiedi all'amministratore. |

## Note

!!! warning "I prezzi del listino di arrivo si perdono"

    Dove c'erano già vengono sovrascritti, e l'operazione non si annulla.

Gli articoli senza prezzo sul listino di partenza restano come sono.

## Vedi anche

- [Varia Listini](varia-listini.md)
- [Confronto Differenze Listini](confronto-listini.md)
