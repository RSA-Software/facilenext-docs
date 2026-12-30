---
title: Statistiche Vendite e Acquisti
description: "Statistiche di vendite, acquisti e acquisti su un conto, dai registri IVA."
percorso: "Contabilità ▸ Statistica Vendite / Acquisti / Acquisti su Conto"
pagina: StatisticheVendita.vue
---

# Statistiche Vendite e Acquisti

Tre stampe dai registri IVA: **Statistica Vendite**, **Statistica Acquisti** e **Statistica Acquisti su Conto**.

!!! info "In sintesi"

    - **Dove si trova:** Contabilità ▸ Statistica Vendite / Acquisti / Acquisti su Conto.
    - **Quando si usa:** per analizzare quanto hai venduto o speso in un periodo.

---

## A cosa serve

Per esempio, per sapere quanto hai speso di trasporti quest'anno usi **Statistica Acquisti su Conto** sul conto di quel costo; per vedere le vendite mese per mese usi **Statistica Vendite** con raggruppamento **Mensile**.

## Prima di cominciare

- Le registrazioni IVA in [Prima nota](prima-nota.md).

## La schermata

![Statistiche Vendite e Acquisti: la schermata](../assets/img/contabilita/statistiche-contabili.png)

Ogni statistica ha **Periodo** e **Filtri**; vendite e acquisti hanno il **Raggruppamento**, gli acquisti su conto hanno **Conto** e **Ordinamento**.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Data Iniziale**, **Data Finale** | Periodo nell'anno di esercizio. |
| **Sezione** | Vuota = tutte. Se il tuo utente è legato a una sezione, è già compilata e bloccata. |
| **Cliente** (vendite) / **Fornitore** (acquisti) | Vuoto = tutti. |
| **Raggruppamento** | **Nessuno**, **Mensile**, **Cliente** o **Fornitore**, **Sezione**. |
| **Mastro**, **Conto**, **Sottoconto** | Solo acquisti su conto: il conto da analizzare. |
| **Ordinamento** | Solo acquisti su conto: **Per codice** o **Alfabetico**. |

Le vendite leggono i registri fatture emesse, corrispettivi, fatture in sospensione e fatture emesse CEE; gli acquisti i registri acquisti e acquisti CEE.

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Stampa** | Apre la statistica in PDF. |
| **Esp. Excel** | Esporta i movimenti con i totali. |

## Come si fa

### Statistica delle vendite o degli acquisti

1. Apri **Statistica Vendite** o **Statistica Acquisti**.
2. Controlla il periodo (in partenza dal 1° gennaio a oggi).
3. Se serve, scegli sezione e cliente o fornitore.
4. Scegli il **Raggruppamento**.
5. Premi **Stampa**.

### Acquisti su un conto

1. Apri **Statistica Acquisti su Conto**.
2. Indica il periodo e scegli il **Mastro**, poi se vuoi **Conto** e **Sottoconto**.
3. Scegli l'**Ordinamento**.
4. Premi **Stampa**.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Indicare la data iniziale.* | Data mancante. | Scegli la data. |
| *La data finale è precedente alla data iniziale.* | Date invertite. | Correggile. |
| *Le date devono stare dentro l'anno di esercizio &lt;anno&gt;.* | Acquisti su conto fuori dall'anno. | Cambia le date. |
| *Indicare il conto su cui fare la statistica.* | Nessun conto. | Scegli almeno il mastro. |
| *Impossibile selezionare Clienti o Fornitori.* | Scelto il mastro clienti o fornitori. | Scegli un altro mastro. |
| *Impossibile generare l'Excel della statistica.* | Esportazione non riuscita. | Riprova. |

## Note

Nessuna nota.

## Vedi anche

- [Stampe Contabili](stampe-contabili.md)
- [Piano dei conti](../archivi/piano-dei-conti.md)
