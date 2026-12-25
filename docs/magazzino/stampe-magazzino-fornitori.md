---
title: Stampa Magazzino Fornitore
description: "Schede, sintesi e riepiloghi della merce acquistata dai fornitori e di quella resa."
percorso: Magazzino ▸ Stampa Magazzino Fornitore
pagina: StampaMagazzinoFornitore.vue
---

# Stampa Magazzino Fornitore

Stampa la merce entrata dai fornitori e quella resa.

!!! info "In sintesi"

    - **Dove si trova:** menu **Magazzino** ▸ **Stampa Magazzino Fornitore**
    - **Quando si usa:** per sapere che cosa hai comprato da un fornitore, quanto e a che prezzo

---

## A cosa serve

| Stampa | Contenuto |
|---|---|
| **Scheda Movimenti Fornitore** | Ogni riga acquistata o resa. |
| **Sintesi Movimenti Fornitore** | I totali invece delle singole righe. |
| **Riepilogo Totali Movimenti Fornitori** | Un totale per fornitore. |

## La schermata

![Stampa Magazzino Fornitore: la schermata](../assets/img/magazzino/stampe-magazzino-fornitori.png)

A sinistra scegli la stampa, a destra compili i campi.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Data Iniziale**, **Data Finale** | Il periodo. Puoi partire anche da un anno precedente. |
| **Tipo Vendita** | `TUTTE`, `NORMALE`, `TRASFERT`, `C. SERVIZI` o `DELIVERY`. |
| **Sezione** | Nessuna spunta vuol dire tutte. |
| **Deposito**, **Causale**, **Operatore**, **Agente** | Vuoti prendono tutto. |
| **Tipo Movimento** | `TUTTI`, `CARICHI`, `SCARICHI` o `ACQUISTI + RESI A FORNITORI`, che è il valore proposto. |
| **Gruppo** (in alto) | Il gruppo scritto sul movimento, non quello dell'articolo. |
| **Lotto** | Se la ditta usa i lotti. |
| **Fornitore**, **Destinazione** | Da chi arriva la merce e la sua sede. |
| **Filtri su Articolo** | Codice, descrizione, IVA, reparto, categoria, marchio, stagione, fornitore abituale, gruppo mix, gruppo e sottogruppo. Le tabelle libere compaiono se la ditta le usa. |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Stampa** | Compone la stampa scelta e la apre. |

## Come si fa

### Vedere gli acquisti da un fornitore

1. Clicca **Scheda Movimenti Fornitore**.
2. Indica il periodo.
3. Scegli il **Fornitore**, per esempio BIANCHI SPA.
4. Premi **Stampa**: si apre l'elenco degli acquisti e dei resi.

## Vedi anche

- [Stampa Magazzino Cliente](stampe-magazzino-clienti.md)
- [Stampa Riepilogo Carichi](riepilogo-carichi.md)
- [Carico Merci](carico-merci.md)
