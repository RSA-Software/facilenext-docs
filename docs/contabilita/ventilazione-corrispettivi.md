---
title: Ventilazione Corrispettivi
description: "Ripartisce i corrispettivi del periodo fra le aliquote in proporzione agli acquisti."
percorso: "Contabilità ▸ Ventilazione Corrispettivi"
pagina: VentilazioneCorrispettiviPeriodica.vue
---

# Ventilazione Corrispettivi

Ripartisce i corrispettivi del periodo fra le aliquote IVA, in proporzione agli acquisti di beni destinati alla rivendita fatti dall'inizio dell'anno.

!!! info "In sintesi"

    - **Dove si trova:** Contabilità ▸ Ventilazione Corrispettivi.
    - **Quando si usa:** prima della liquidazione IVA, se la tua attività usa la ventilazione.

---

## A cosa serve

I corrispettivi sono gli incassi al pubblico, registrati a totale. Se vendi beni con aliquote diverse senza distinguerle nei corrispettivi, la ventilazione stabilisce quanta IVA spetta a ciascuna. Per esempio, a fine mese premi **Calcola** e il risultato entra nei totali IVA delle sezioni elencate.

## Prima di cominciare

- Gli acquisti per la rivendita e i corrispettivi registrati in [Prima nota](prima-nota.md); gli acquisti con una [causale](../archivi/causali-contabili.md) che ha l'opzione **Bene Dest.to Rivendita**.
- Il regime (mensile o trimestrale) è quello della [ditta](../archivi/ditte.md).

## La schermata

![Ventilazione Corrispettivi: la schermata](../assets/img/contabilita/ventilazione-corrispettivi.png)

In alto il periodo, sotto il **Prospetto di Ventilazione** con una riga per sezione; in fondo i totali e **Totale Iva Vendite**.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Anno**, **Mese** / **Trimestre** | Il periodo da calcolare. |
| **Sezione**, **Descrizione** | Le sezioni che partecipano. |
| **Imponibile Acquisti**, **Iva Acquisti**, **Tot. Acquisti** | Acquisti considerati. |
| **Tot. Vendite** | Corrispettivi del periodo. |
| **Totale Iva Vendite** | IVA risultante. |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Calcola** | Calcola e scrive il risultato sui totali IVA. |
| **Elimina** | Annulla la ventilazione del periodo, dopo conferma. |

## Come si fa

### Calcolare la ventilazione

1. Scegli **Anno** e **Mese** o **Trimestre**.
2. Premi **Calcola**: compare *La ventilazione dei corrispettivi è stata conclusa regolarmente.* e il prospetto si riempie.

### Annullare un calcolo

1. Scegli lo stesso periodo.
2. Premi **Elimina**.
3. Conferma con **Annulla la ventilazione** (con **Lascia stare** non cambia nulla).

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Nel periodo non ci sono acquisti di beni destinati alla rivendita: impossibile calcolare il coefficiente di ventilazione.* | Mancano gli acquisti. | Controlla le registrazioni e le causali. |
| *Annullare la ventilazione di &lt;periodo&gt;?* | Conferma di annullamento. | Scegli secondo il caso. |
| *L'annullamento della ventilazione dei corrispettivi è stato concluso regolarmente.* | Operazione riuscita. | Nessuna azione. |

## Note

Cambiando periodo gli importi si azzerano a video finché non premi **Calcola**. Le sezioni escluse dalla ventilazione non compaiono.

## Vedi anche

- [Liquidazione IVA](liquidazione-iva.md)
- [Stampe Contabili](stampe-contabili.md)
