---
title: Trasfert e concessionari
description: "Ricalcola prezzi e competenze dei DDT trasfert e del centro servizi e ne stampa il riepilogo."
percorso: "Vendite ▸ Doc. di Trasporto ▸ Valorizza Doc. Trasfert e Conc."
pagina: ValorizzaDocTrasfert.vue
---

# Trasfert e concessionari

Calcola quanto ti spetta sulla merce che consegni per conto di un fornitore.

!!! info "In sintesi"

    - **Dove si trova:** Vendite ▸ Doc. di Trasporto ▸ Valorizza Doc. Trasfert e Conc. e Riepiloghi Competenze Doc. Trasfert e Conc.
    - **Quando si usa:** a fine mese, prima di regolare i conti con il fornitore.

---

## A cosa serve

In un **trasfert** consegni al cliente merce di un fornitore, e in cambio il fornitore ti riconosce una **competenza**, cioè un compenso. La valorizzazione ricalcola il prezzo di cessione e la competenza di tutti i DDT del periodo; il riepilogo li stampa.

## Prima di cominciare

- I DDT devono essere intestati a clienti e avere **Tipo Vendita** T, C o D. Vendite normali, documenti annullati e già fatturati non entrano.
- Nelle schede di [fornitori](../archivi/fornitori.md) e [articoli](../archivi/articoli.md) devono esserci i dati per calcolare la competenza.

## La schermata

![Trasfert e concessionari: la schermata](../assets/img/vendite/trasfert-e-concessionari.png)

In alto il periodo; sotto, i pulsanti **Documenti** e **Segnalazioni** cambiano l'elenco mostrato, con il numero di righe di ciascuno.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Da Data**, **A Data** | Il periodo, dentro l'esercizio in corso. |
| **Segnalazione** | *Valorizzato a zero*: manca il costo dell'articolo. *Commissione a zero*: manca il compenso del fornitore. |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Elenca** | Mostra i documenti del periodo, senza modificarli. |
| **Valorizza** | Ricalcola prezzi e competenze. |

## Come si fa

### Valorizzare un mese

1. Indica **Da Data** e **A Data** e premi **Elenca**.
2. Controlla i documenti.
3. Premi **Valorizza** e conferma con **Valorizza**.
4. Apri **Segnalazioni**: se ci sono righe, completa le schede di articoli e fornitori e ripeti.

!!! warning "I prezzi vengono riscritti"

    Prezzi e competenze scritti a mano sui DDT del periodo vengono sostituiti, e i documenti tornano STAMPATO. L'operazione non si può annullare.

### Riepiloghi Competenze Doc. Trasfert e Conc.

1. Apri Vendite ▸ Doc. di Trasporto ▸ Riepiloghi Competenze Doc. Trasfert e Conc.
2. Indica **Da Data** e **A Data** e, se vuoi, cliente, fornitore e agente.
3. Premi **Stampa**: si apre il PDF con le competenze del periodo.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Indicare la data di inizio e quella di fine.* | Periodo incompleto. | Compila le date. |
| *La data di fine precede quella di inizio.* | Periodo errato. | Correggi le date. |
| *Le date devono appartenere all'anno di esercizio (&lt;anno&gt;).* | Date di un altro anno. | Correggile o cambia esercizio. |
| *Nel periodo scelto non ci sono documenti trasfert o centro servizi da valorizzare.* | Nessun documento adatto. | Controlla il **Tipo Vendita** dei DDT. |
| *La valorizzazione è stata conclusa regolarmente.* | Lavoro finito. | Nessuna azione. |

## Vedi anche

- [Scheda del documento](documento.md)
- [Emissione fatture](emissione-fatture.md)
- [Fornitori](../archivi/fornitori.md)
