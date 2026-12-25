---
title: "Controllo Scadenze ↔ Schede Contabili"
description: "Confronta il saldo contabile di clienti e fornitori con le loro scadenze aperte."
percorso: "Scadenze ▸ Scadenziario Clienti ▸ Controllo Scadenze ↔ Schede Contabili; Scadenze ▸ Scadenziario Fornitori ▸ Controllo Scadenze ↔ Schede Contabili"
pagina: ControlloSchedeContabili.vue
---

# Controllo Scadenze ↔ Schede Contabili

Confronta, per ogni cliente o fornitore, il saldo della scheda contabile con il totale delle scadenze aperte.

!!! info "In sintesi"

    - **Dove si trova:** Scadenze ▸ Scadenziario Clienti ▸ Controllo Scadenze ↔ Schede Contabili, oppure la stessa voce sotto Scadenziario Fornitori.
    - **Quando si usa:** di tanto in tanto, e prima di sollecitare i clienti.

---

## A cosa serve

I due importi dovrebbero coincidere. Per esempio, se ROSSI SRL risulta a zero in contabilità ma ha ancora 500 euro di scadenze aperte, probabilmente hai registrato l'incasso in prima nota senza chiudere la scadenza.

## Prima di cominciare

*Nessun prerequisito.*

## La schermata

![Controllo Scadenze ↔ Schede Contabili: la schermata](../assets/img/scadenze/controllo-scadenze.png)

Una riga per soggetto, con la differenza in rosso quando i conti non tornano; in fondo i totali delle righe visibili.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Codice**, **Descrizione**, **Cat. Econ.** | Il cliente o il fornitore. |
| **Saldo Contab.** | Il saldo della scheda contabile. |
| **Fatt. Emesse** | Solo clienti: fatture emesse ma non ancora contabilizzate. |
| **Fatt. PROFORMA** | Solo clienti e solo se la ditta gestisce le scadenze delle pro forma. |
| **Saldo Scad.** | Il totale delle scadenze aperte. |
| **Differenza** | Per i clienti saldo contabile più fatture emesse meno scadenze; per i fornitori saldo contabile meno scadenze. |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Aggiorna** | Ricalcola saldi e differenze. |
| **Solo Differenze** | Mostra solo le righe che non tornano. |
| **Stampa** | Stampa l'elenco com'è filtrato. |
| **Esp. CSV** | Lo esporta in un file CSV, che si apre con Excel. |

## Come si fa

### Trovare la causa di una differenza

1. Premi **Solo Differenze**.
2. Apri la [scheda contabile](../contabilita/scheda-cliente.md) del soggetto e confrontala con il suo [scadenziario](scadenziario.md).
3. Cerca un incasso registrato in un solo posto, o una scadenza cancellata o modificata a mano, e correggi.
4. Premi **Aggiorna**: la riga sparisce.

## Note

Chi ha tutti gli importi a zero non compare.

## Vedi anche

- [Scadenziario Clienti e Fornitori](scadenziario.md)
- [Scheda Cliente](../contabilita/scheda-cliente.md)
- [Scheda Fornitore](../contabilita/scheda-fornitore.md)
