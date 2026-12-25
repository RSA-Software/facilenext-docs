---
title: Venduto Cliente
description: "Per ogni cliente, il venduto per articolo, reparto o categoria merceologica, a confronto con l'anno prima."
percorso: Analisi Dati ▸ Venduto Cliente
pagina: VendutoClientiView.vue
---

# Venduto Cliente

Stampa che cosa ha comprato ogni cliente, a confronto con lo stesso periodo dell'anno prima.

!!! info "In sintesi"

    - **Dove si trova:** menu **Analisi Dati** ▸ **Venduto Cliente**
    - **Quando si usa:** prima di trattare condizioni con un cliente, o per scoprire chi compra di meno

---

## La schermata

![Venduto Cliente: la schermata](../assets/img/analisi-dati/venduto-cliente.png)

A sinistra scegli il dettaglio: **Venduto Cliente/Articolo**, **Venduto Cliente/Reparto** o **Venduto Cliente/Categoria Merceologica**.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Data Iniziale** e **Data Finale** | Il periodo, dentro l'esercizio. La stampa riporta anche il venduto dal 1° gennaio. |
| **Sezioni** | Senza spunte valgono tutte. |
| Filtri su Clienti | **Cliente**, **Cat. Economica**, **Agente**, **Gruppo Azienda**, **Zona**, **Tipo Attività**, **Banca**, **Vettore**, **Pagamento**, **Canale**. |
| Filtri su Articoli | **Depositi**, codice, descrizione, reparto, marchio e altri dati della scheda articolo. |
| **Ordine** | `CODICE` o `ALFABETICO`. |
| **Escludi Resi e Note di Credito** | Conta solo le vendite, senza togliere i resi. |
| **Salto Pagina dopo ogni Cliente** | Comincia ogni cliente su una pagina nuova. |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Stampa** | Prepara la stampa scelta e ne apre l'anteprima. |

## Come si fa

### Vedere che cosa ha comprato un cliente

1. Scegli **Venduto Cliente/Articolo**.
2. Indica il cliente, per esempio ROSSI SRL.
3. Controlla il periodo.
4. Premi **Stampa**: trovi gli articoli acquistati, con il confronto sull'anno prima.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Indicare le due date.* | Manca una data. | Compila il periodo. |
| *Le due date devono essere dell'esercizio &lt;anno&gt;.* | Una data è di un altro anno. | Correggila. |
| *La data finale è anteriore a quella iniziale.* | Le date sono invertite. | Correggile. |

## Vedi anche

- [Venduto](venduto.md)
- [Clienti](../archivi/clienti.md)
