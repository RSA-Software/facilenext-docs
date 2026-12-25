---
title: Confronto Differenze Listini
description: "Trovare gli articoli con prezzi diversi su due listini e allinearli."
percorso: Archivi ▸ Listini Vendita ▸ Confronto Differenze Listini
pagina: ConfrontaListiniView.vue
---

# Confronto Differenze Listini

Mette a confronto due listini e mostra solo gli articoli con prezzo diverso.

!!! info "In sintesi"

    - **Dove si trova:** Archivi ▸ Listini Vendita ▸ Confronto Differenze Listini
    - **Quando si usa:** quando due listini dovrebbero coincidere, o vuoi sapere dove differiscono

---

## A cosa serve

Esempio: il listino del secondo negozio dovrebbe essere uguale al primo. Li confronti, spunti le righe diverse e le allinei.

## Prima di cominciare

- Due listini nella [Tabella Listini](tabella-listini.md).
- Il permesso di modificare i listini, per allinearli.

## La schermata

![Confronto Differenze Listini: la schermata](../assets/img/archivi/confronto-listini.png)

In alto i due listini e i filtri; sotto, le differenze, con quante sono in tutto, quante a video e quante spuntate.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Listino di Riferimento** | Quello giusto, da cui copiare. |
| **Listino da Aggiornare** | Quello da correggere. |
| **Reparto**, **Categoria Merceologica** | Restringono il confronto. |
| **Mostra prezzo e sconti** | Aggiunge prezzo e sconti al netto. |
| Colonne **Rif.** e **da Agg.** | I valori dei due listini. Quelle **da Agg.** si possono scrivere. |
| **Differenza** | Verde o rossa secondo il segno. |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Cerca** | Estrae le differenze. |
| **Seleziona tutti**, **Deseleziona tutti** | Spuntano o tolgono la spunta alle righe. |
| **Salva** | Copia prezzo, sconti e netto del riferimento sulle righe spuntate. |
| **Esporta Excel** | Salva l'elenco in un foglio. |

## Come si fa

### Allineare un listino all'altro

1. Scegli i due listini.
2. Premi **Cerca**.
3. Spunta gli articoli da allineare.
4. Premi **Salva**, poi **Allinea**: un messaggio dice quanti articoli sono stati allineati.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Indichi due listini diversi fra loro.* | Ne manca uno, o sono uguali. | Sceglili. |
| *I due listini non hanno differenze, coi filtri indicati.* | I prezzi coincidono. | Niente. |
| *Le righe da estrarre sono &lt;numero&gt;. Potrebbe volerci parecchio tempo.* | Le differenze sono molte. | **Solo le prime 5000**, **Estraile tutte** o **Annulla**. |
| *Nessuna riga spuntata da allineare.* | Nessuna spunta. | Spunta le righe. |

## Note

- Quello che scrivi nelle colonne **da Agg.** si registra subito, senza **Salva**.
- Se scrivi il netto, gli sconti di quell'articolo si azzerano.

## Vedi anche

- [Copia Listini](copia-listini.md)
