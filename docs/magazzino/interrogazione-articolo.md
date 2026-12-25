---
title: Interrogazione Articolo
description: "Esistenza, vendite, ordini e scorte di un articolo, deposito per deposito."
percorso: Magazzino ▸ Interrogazione Articolo
pagina: InterrogazioneArticolo.vue
---

# Interrogazione Articolo

Dice quanto c'è di un articolo in ogni deposito, quanto ne hai venduto e quanto ne è in ordine.

!!! info "In sintesi"

    - **Dove si trova:** menu **Magazzino** ▸ **Interrogazione Articolo**
    - **Quando si usa:** quando un cliente chiede se un articolo è disponibile, o prima di riordinarlo

---

## A cosa serve

Scrivi il codice e hai la situazione in una schermata. Se l'articolo scarseggia puoi chiederlo subito al fornitore per email.

## La schermata

![Interrogazione Articolo: la schermata](../assets/img/magazzino/interrogazione-articolo.png)

In alto l'articolo e il periodo, poi i riquadri con i totali e la griglia **Situazione per Deposito**, che si chiude con la riga dei totali.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Codice** | Il codice dell'articolo o il codice a barre. |
| **Periodo Movimentato** | **Dal** e **Al**: in partenza l'anno che finisce con l'ultimo movimento dell'articolo. |
| **Esistenza**, **Ord. Clienti**, **Ord. Fornitori**, **In assortimento** | La situazione di oggi: il periodo non li cambia. |
| **Venduta**, **Caricata**, **Scaricata** | Le quantità del periodo. |
| **Scorta Minima** | La quantità sotto la quale conviene riordinare. |
| **Differenza** | Quanto l'esistenza si scosta dalla scorta minima. |
| **Assort.** | Se il deposito tiene l'articolo in assortimento. |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Aggiorna** | Rilegge i dati. |
| **Email** (++f2++) | Prepara la **Richiesta Articolo**, proposta all'indirizzo del fornitore abituale. |
| **Esp. Excel** | Scarica la griglia. |

++f10++ apre la ricerca degli articoli.

## Come si fa

### Controllare la disponibilità

1. Scrivi o leggi il codice.
2. Premi ++enter++.
3. Leggi l'**Esistenza** di ogni deposito nella griglia.

### Chiedere l'articolo al fornitore

1. Cerca l'articolo.
2. Premi **Email**.
3. Controlla destinatario e testo.
4. Invia: il fornitore riceve la richiesta.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Articolo &lt;codice&gt; non trovato.* | Il codice non esiste. | Cercalo con ++f10++. |

## Note

- Se il tuo utente è legato a una sezione vedi solo l'esistenza di quella sezione.

## Vedi anche

- [Movimenti di Magazzino](movimenti.md)
- [Articoli](../archivi/articoli.md)
