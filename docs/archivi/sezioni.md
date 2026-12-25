---
title: Sezioni
description: "Le partizioni della contabilità, ciascuna con i propri saldi e protocolli IVA."
percorso: Archivi ▸ Contabilità ▸ Sezioni
pagina: SezioniView.vue
---

# Sezioni

Divide la contabilità in parti separate dentro la stessa ditta.

!!! info "In sintesi"

    - **Dove si trova:** Archivi ▸ Contabilità ▸ Sezioni
    - **Quando si usa:** nella prima configurazione, prima delle causali contabili

---

## A cosa serve

Ogni registrazione di prima nota appartiene a una **sezione**. Per esempio, un'azienda con vendita all'ingrosso e negozio usa due sezioni e tiene distinti registri, protocolli IVA e saldi. Se non hai questa esigenza basta una sezione.

## Prima di cominciare

*Nessun prerequisito.*

## La schermata

![Sezioni: la schermata](../assets/img/archivi/sezioni.png)

L'elenco mostra **Codice**, **Descrizione**, **Esc. Liq. IVA**, **Esc. Ventilazione**, **Esc. Stampe Contabili** ed **Esc. Spesometro**. La scheda si apre in una finestra.

## Campi e indicatori

Le caselle stanno nel riquadro **Escludi da**.

| Elemento | Descrizione |
|---|---|
| **Codice**, **Descrizione** | Obbligatori. |
| **Liquidazioni IVA** | La sezione non entra nelle liquidazioni IVA. |
| **Ventilazione Corrispettivi** | Non entra nella ventilazione, il calcolo che ripartisce gli incassi fra le aliquote in proporzione agli acquisti. |
| **Stampe Contabili** | Non entra nelle stampe contabili. |
| **Spesometro** | Non entra nell'elenco delle operazioni con clienti e fornitori. |

## Pulsanti e comandi

I comandi dell'elenco sono descritti in [Finestra di lavoro](../introduzione/finestra-di-lavoro.md). Nella finestra: **Salva** ++f2++ e **Annulla**.

## Come si fa

### Aggiungere una sezione

1. Premi **Aggiungi** e scrivi la **Descrizione**.
2. Accendi le esclusioni solo se la sezione serve a registrazioni interne.
3. Premi **Salva**: la sezione compare nell'elenco e nei saldi del piano dei conti.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Non è possibile eliminare il record.* | La sezione è già usata. | Lasciala in archivio. |

## Note

I progressivi dei registri IVA di ogni sezione si vedono in [Ditte](ditte.md), scheda **Progressivi**.

## Vedi anche

- [Causali contabili](causali-contabili.md)
- [Prima nota](../contabilita/prima-nota.md)
