---
title: Scheda Fornitore
description: "I movimenti contabili di un fornitore, con dare, avere e saldo."
percorso: "Contabilità ▸ Scheda Fornitore"
pagina: SchedaFornitoreView.vue
---

# Scheda Fornitore

Mostra i movimenti di prima nota di un fornitore nel periodo, con il saldo progressivo.

!!! info "In sintesi"

    - **Dove si trova:** Contabilità ▸ Scheda Fornitore.
    - **Quando si usa:** per controllare fatture e pagamenti verso un fornitore.

---

## A cosa serve

Vedi cosa hai registrato a un fornitore e quanto resta da pagare. Per esempio, prima di saldare BIANCHI SPA confronti la sua richiesta con la scheda del trimestre.

## Prima di cominciare

- Il mastro fornitori deve essere impostato nei dati della [ditta](../archivi/ditte.md).

## La schermata

![Scheda Fornitore: la schermata](../assets/img/contabilita/scheda-fornitore.png)

Titolo e comandi in alto, poi i filtri, i movimenti e i totali **Dare**, **Avere** e **Saldo**.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Data Iniziale**, **Data Finale** | Periodo; la data finale è obbligatoria. |
| **Sezione** | Restringe a una sezione. Se il tuo utente è legato a una sezione, è già compilata e bloccata. |
| **Calcola Saldo Iniziale** | Porta nei totali quanto maturato prima del periodo. |
| **Aggiornamento Automatico** | Rilegge a ogni cambio di filtro. |
| **Mastro**, **Conto**, **Fornitore** | Il mastro fornitori è fisso; il conto si imposta in base al fornitore. |
| **Sel.** | Le righe spuntate entrano nei totali, nella stampa e in Excel. |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Filtra** | Rilegge i movimenti. |
| **Modifica** (o doppio clic) | Apre la registrazione della riga. |
| **Stampa** | Stampa la scheda con le righe spuntate. |
| **Esp. Excel** | Esporta le righe spuntate con i totali. |
| **Seleziona** / **Deseleziona** | Spunta o toglie la spunta a tutte le righe. |

## Come si fa

### Controllare un fornitore

1. Scegli il **Fornitore**.
2. Indica il periodo e, se serve, spunta **Calcola Saldo Iniziale**.
3. Premi **Filtra**: compaiono movimenti e saldo.
4. Premi **Stampa** o **Esp. Excel** se ti serve una copia.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Il mastro fornitori non è impostato nei dati della ditta.* | Manca l'impostazione. | Completa i dati della ditta. |
| *Indicare il fornitore.* / *Indicare il conto.* | Filtro incompleto. | Sceglilo. |
| *Indicare la data iniziale.* / *Indicare la data finale.* | Data mancante. | Compilala. |
| *La data finale è precedente alla data iniziale.* | Date invertite. | Correggile. |
| *Nessun movimento nel periodo indicato.* | Niente da mostrare. | Allarga il periodo. |
| *Selezionare almeno una riga da stampare.* | Nessuna riga spuntata. | Premi **Seleziona**. |
| *Il report non ha prodotto alcun risultato.* | La stampa è vuota. | Controlla i filtri. |

## Note

Nessuna nota.

## Vedi anche

- [Scheda cliente](scheda-cliente.md)
- [Stampa delle schede contabili](stampa-schede.md)
- [Fornitori](../archivi/fornitori.md)
