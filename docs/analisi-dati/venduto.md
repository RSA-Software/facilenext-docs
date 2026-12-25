---
title: Venduto
description: "Venduto per deposito, agente, operatore, articolo, reparto, categoria, marchio e fornitore, a confronto con l'anno prima."
percorso: Analisi Dati ▸ Venduto
pagina: VendutoView.vue
---

# Venduto

Stampa quanto hai venduto, raggruppato come scegli tu e messo a confronto con lo stesso periodo dell'anno prima.

!!! info "In sintesi"

    - **Dove si trova:** menu **Analisi Dati** ▸ **Venduto**
    - **Quando si usa:** a fine mese, o quando vuoi sapere quale parte dell'assortimento cresce

---

## La schermata

![Venduto: la schermata](../assets/img/analisi-dati/venduto.png)

A sinistra scegli la stampa, a destra il periodo e i filtri.

| Gruppo | Stampe |
|---|---|
| **Vendita** | **Venduto per Deposito**, **Venduto per Agente**, **Venduto per Operatore** |
| **Articolo** | **Venduto per Articolo**, **Venduto per Reparto**, **Venduto per Categoria Merceologica**, **Venduto per Marchio**, **Venduto per Stagione**, **Venduto per Fornitore**, **Venduto per Codice IVA**, **Venduto per Gruppo** |

Se la ditta usa le tabelle libere degli articoli, per esempio famiglia o settore, c'è una stampa anche per ognuna di quelle.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Data Iniziale** e **Data Finale** | Il periodo, dentro l'esercizio in cui stai lavorando. La stampa riporta anche il venduto dal 1° gennaio alla data finale. |
| **Deposito** | Un deposito solo, o tutti. |
| **Sezioni** | Le sezioni da considerare. Senza spunte valgono tutte. |
| Filtri su Articolo | I dati della scheda articolo. In **Codice**, **Descrizione**, **Gruppo** e **Sottogruppo** puoi usare `*` e `?`. |
| **Ordine** | `CODICE` o `DESCRIZIONE`. |
| **Stampa Pagina con Riepilogo** | Aggiunge una pagina con i totali. C'è solo in alcune stampe. |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Stampa** | Prepara la stampa scelta e ne apre l'anteprima. |

## Come si fa

### Confrontare il venduto dei reparti con l'anno prima

1. Scegli **Venduto per Reparto**.
2. Indica il periodo.
3. Accendi **Stampa Pagina con Riepilogo**, se vuoi i totali in una pagina.
4. Premi **Stampa**: per ogni reparto trovi il venduto di quest'anno accanto a quello dell'anno prima.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Indicare la data iniziale.* / *Indicare la data finale.* | Manca una data. | Compilala. |
| *Le due date devono essere dell'esercizio &lt;anno&gt;.* | Una data è di un altro anno. | Correggila, o entra nell'esercizio che ti serve. |
| *La data finale è anteriore a quella iniziale.* | Le date sono invertite. | Correggile. |

## Note

- Non entrano nel conto gli articoli esclusi dalle statistiche e i clienti esclusi dal fatturato nella loro scheda.

## Vedi anche

- [Venduto Cliente](venduto-cliente.md)
- [Venduto Agenti](venduto-agenti.md)
- [Analisi Vendite](analisi-vendite.md)
