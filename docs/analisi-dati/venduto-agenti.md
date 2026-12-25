---
title: Venduto Agenti
description: "Per ogni agente, il venduto per articolo, cliente, reparto o categoria, e la comparazione fra due anni."
percorso: Analisi Dati ▸ Venduto Agenti
pagina: VendutoAgentiView.vue
---

# Venduto Agenti

Stampa il venduto di ogni agente nel dettaglio, o mette a confronto due anni interi.

!!! info "In sintesi"

    - **Dove si trova:** menu **Analisi Dati** ▸ **Venduto Agenti**
    - **Quando si usa:** per valutare il lavoro degli agenti e preparare gli obiettivi

---

## La schermata

![Venduto Agenti: la schermata](../assets/img/analisi-dati/venduto-agenti.png)

| Gruppo | Stampe |
|---|---|
| **Dettaglio per Agente** | **Venduto Agente/Articolo**, **Venduto Agente/Cliente**, **Venduto Agente/Reparto**, **Venduto Agente/Categoria Merceologica** |
| **Confronto** | **Comparazione Venduto Agenti su Due Anni** |

Per il solo totale di ogni agente usa **Venduto per Agente** in [Venduto](venduto.md).

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Data Iniziale** e **Data Finale** | Il periodo, dentro l'esercizio, per le stampe di dettaglio. |
| **Anno** e **Anno di Confronto** | I due anni interi da confrontare, nella comparazione. |
| **Sezioni** | Senza spunte valgono tutte. |
| Cliente e Agente | Filtri per **Cliente**, **Cat. Economica**, **Agente**, **Gruppo Azienda**, **Zona** e **Tipo Attività**. |
| **Ordine** | `CODICE` o `ALFABETICO`. |
| **Salto Pagina dopo ogni Cliente** | Comincia ogni cliente su una pagina nuova. |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Stampa** | Prepara la stampa scelta e ne apre l'anteprima. |

## Come si fa

### Confrontare gli agenti su due anni

1. Scegli **Comparazione Venduto Agenti su Due Anni**.
2. Indica **Anno** e **Anno di Confronto**.
3. Premi **Stampa**: per ogni agente leggi i due anni uno accanto all'altro.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Gli anni da confrontare vanno dal 2002 in poi.* | Un anno manca o è troppo vecchio. | Correggilo. |
| *Indicare le due date.* | Manca una data. | Compila il periodo. |
| *Le due date devono essere dell'esercizio &lt;anno&gt;.* | Una data è di un altro anno. | Correggila. |
| *La data finale è anteriore a quella iniziale.* | Le date sono invertite. | Correggile. |

## Vedi anche

- [Provvigioni](../vendite/provvigioni.md)
- [Agenti](../archivi/agenti.md)
