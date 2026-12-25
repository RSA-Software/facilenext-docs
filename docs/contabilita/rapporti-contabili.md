---
title: Stampa Rapporti
description: "Stampe di cassa, banca, saldi e scadenze a una data."
percorso: "Contabilità ▸ Stampa Rapporti"
pagina: StampaRapportiContabili.vue
---

# Stampa Rapporti

Produce a una data scelta i movimenti di cassa e banca, i saldi delle scadenze e il credito e debito nati nel giorno.

!!! info "In sintesi"

    - **Dove si trova:** Contabilità ▸ Stampa Rapporti.
    - **Quando si usa:** a fine giornata o a fine mese, per la situazione finanziaria.

---

## A cosa serve

La schermata **Stampa Rapporti** raccoglie in un colpo solo i fogli per la direzione. Per esempio, a fine mese spunti cassa, banche e saldi fornitori e premi **Stampa**.

## Prima di cominciare

- I conti di cassa e banca impostati sulla [ditta](../archivi/ditte.md).

## La schermata

![Stampa Rapporti: la schermata](../assets/img/contabilita/rapporti-contabili.png)

La data **Alla Data** e tre gruppi di caselle: **Movimenti**, **Saldi**, **Scadenze del giorno**.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Alla Data** | Obbligatoria, nell'anno di esercizio. |
| **Movimenti Cassa**, **Movimenti Banche** | Schede dei conti di cassa e banca fino alla data. |
| **Saldi Clienti**, **Saldi Fornitori** | Scadenze non pagate emesse fino alla data. |
| **Credito Generato**, **Debito Generato** | Scadenze clienti o fornitori non pagate emesse quel giorno. |

In partenza sono spuntati cassa e banche.

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Stampa** | Un PDF per ogni rapporto scelto. |
| **Esp. Excel** | Un foglio per rapporto. |
| **Seleziona Tutti** / **Deseleziona Tutti** | Spunta o toglie tutte le caselle. |

## Come si fa

### Stampare i rapporti

1. Scegli la data.
2. Spunta i rapporti.
3. Premi **Stampa**.
4. Con un solo rapporto si apre subito; con più rapporti aprili uno per volta da **Rapporti Prodotti**.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Indicare la data.* | Data vuota. | Scegli la data. |
| *Selezionare almeno un rapporto da stampare.* (o *da esportare.*) | Nessuna casella spuntata. | Spunta un rapporto. |
| *La data non appartiene all'anno di esercizio (&lt;anno&gt;).* | Data di un altro anno. | Cambia data. |
| *Nessun rapporto ha prodotto risultati.* | Niente da stampare. | Controlla data e conti. |
| *Impossibile generare l'Excel dei rapporti.* | Esportazione non riuscita. | Riprova. |

## Note

Nessuna nota.

## Vedi anche

- [Scadenziario](../scadenze/scadenziario.md)
- [Scheda conto](scheda-conto.md)
