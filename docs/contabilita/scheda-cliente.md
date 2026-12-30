---
title: Scheda Cliente
description: "I movimenti contabili di un cliente, con dare, avere e saldo."
percorso: "Contabilità ▸ Scheda Cliente"
pagina: SchedaClienteView.vue
---

# Scheda Cliente

Mostra i movimenti di prima nota di un cliente nel periodo, con il saldo progressivo.

!!! info "In sintesi"

    - **Dove si trova:** Contabilità ▸ Scheda Cliente.
    - **Quando si usa:** quando un cliente chiede il suo estratto conto o devi controllare quanto ti deve.

---

## A cosa serve

Vedi fatture e incassi di un cliente in ordine di data. Per esempio, ROSSI SRL contesta il saldo: scegli il cliente, spunta **Calcola Saldo Iniziale** e stampi la scheda del periodo da inviarle.

## Prima di cominciare

- Il mastro clienti deve essere impostato nei dati della [ditta](../archivi/ditte.md).
- Le registrazioni si fanno in [Prima nota](prima-nota.md).

## La schermata

![Scheda Cliente: la schermata](../assets/img/contabilita/scheda-cliente.png)

In alto il titolo **Scheda Cliente**, con il conto scelto, e i comandi; poi i filtri, la griglia **Movimenti** e in fondo i totali **Dare**, **Avere** e **Saldo**.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Data Iniziale**, **Data Finale** | Periodo; in partenza dal primo all'ultimo movimento registrato. |
| **Sezione** | Vuota = tutte. Se il tuo utente è legato a una sezione, è già compilata e bloccata. |
| **Calcola Saldo Iniziale** | Porta nei totali quanto maturato prima del periodo. |
| **Aggiornamento Automatico** | Rilegge la scheda a ogni cambio di filtro. |
| **Mastro**, **Conto** | Il mastro clienti è fisso; il conto (Italia o estero) si imposta in base al cliente. |
| **Cliente** | Il cliente di cui vedere la scheda. |
| **Sel.** | La riga spuntata entra nei totali, nella stampa e in Excel. |
| **Data**, **Numero Doc.**, **Data Doc.**, **Descrizione**, **Dare**, **Avere**, **Saldo**, **Sez.**, **Verific.**, **Codice**, **Commessa** | Colonne dei movimenti. |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Filtra** | Rilegge i movimenti. |
| **Modifica** (o doppio clic) | Apre la registrazione della riga. |
| **Stampa** | Stampa le righe spuntate. |
| **Esp. Excel** | Esporta le righe spuntate con i totali. |
| **Seleziona** / **Deseleziona** | Spunta o toglie la spunta a tutte le righe. |

## Come si fa

### Stampare la scheda di un cliente

1. Scegli il **Cliente**.
2. Controlla il periodo e, se serve, spunta **Calcola Saldo Iniziale**.
3. Premi **Filtra**: compaiono i movimenti e i totali.
4. Togli la spunta alle righe che non vuoi.
5. Premi **Stampa**: si apre la stampa.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Il mastro clienti non è impostato nei dati della ditta.* | Manca l'impostazione. | Completa i dati della ditta. |
| *Indicare il cliente.* / *Indicare il conto.* | Filtro incompleto. | Sceglilo. |
| *Indicare la data iniziale.* / *Indicare la data finale.* | Data mancante. | Compilala. |
| *La data finale è precedente alla data iniziale.* | Date invertite. | Correggile. |
| *Nessun movimento per il cliente nel periodo indicato.* | Niente da mostrare. | Allarga il periodo. |
| *Selezionare almeno una riga da stampare.* / *Nessuna riga spuntata da esportare.* | Nessuna riga spuntata. | Premi **Seleziona**. |
| *Il report non ha prodotto alcun risultato.* | La stampa è vuota. | Controlla i filtri. |

## Note

Le righe senza spunta escono dai totali in fondo, ma la colonna **Saldo** continua a considerarle.

## Vedi anche

- [Stampa delle schede contabili](stampa-schede.md)
- [Scadenziario](../scadenze/scadenziario.md)
