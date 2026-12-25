---
title: Distribuzione Automatica Scorte e Riordino
description: "Proporre quali articoli spostare fra depositi e quali ordinare."
percorso: Archivi ▸ Articoli ▸ Distribuzione Automatica Scorte e Riordino
pagina: DistribuzioneRiordino.vue
---

# Distribuzione Automatica Scorte e Riordino

Confronta le esistenze dei depositi con le scorte minime e propone spostamenti e ordini.

!!! info "In sintesi"

    - **Dove si trova:** Archivi ▸ Articoli ▸ Distribuzione Automatica Scorte e Riordino
    - **Quando si usa:** quando un deposito è sotto scorta e un altro ha merce in più

---

## A cosa serve

Prima di comprare conviene usare quello che c'è. La schermata cerca nei depositi con merce in eccesso ciò che manca agli altri; per il resto propone un ordine al fornitore più conveniente.

Esempio: *NEGOZIO* ha 2 pezzi e una scorta minima di 10, *SEDE* ne ha 15 con scorta minima 10. Propone di spostarne 5 dalla sede e di ordinarne 3.

## Prima di cominciare

- La scorta minima sugli articoli, per ogni deposito: a mano nella [scheda](articolo-scheda.md) o con il [Calcolo Scorta Ottimale](articoli-scorta-ottimale.md).
- I [listini fornitori](listini-fornitori.md), per sapere chi è più conveniente.

## La schermata

![Distribuzione Automatica Scorte e Riordino: la schermata](../assets/img/archivi/articoli-distribuzione-riordino.png)

A sinistra ci sono i depositi e gli articoli in elaborazione, ognuno con il suo esito. A destra le due proposte: articoli da prelevare e articoli da ordinare.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Depositi, in ordine di priorità** | Spunta quelli da considerare e ordinali con le frecce. |
| **Articoli in elaborazione** | Gli articoli scelti e l'esito di ciascuno. |
| **Articoli da prelevare** | **Articolo**, deposito di partenza (**Da**), di arrivo (**A**) e **Q.tà**. |
| **Articoli da ordinare** | **Articolo**, deposito, **Q.tà**, **Fornitore** e prezzo **Netto**. |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Scegli articoli** | Cerca gli articoli e li elabora subito. |
| **Esporta CSV** | Salva le proposte in un file che si apre con un foglio di calcolo. |
| **Pulisci** | Svuota articoli e proposte. |

## Come si fa

### Ottenere le proposte

1. Spunta i depositi e mettili in ordine.
2. Premi **Scegli articoli** e seleziona quelli da controllare.
3. Leggi le due tabelle a destra.
4. Premi **Esporta CSV** per conservare le proposte.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Selezionare almeno un deposito.* | Nessun deposito spuntato. | Spuntane uno. |
| *Scorta minima a zero: niente da proporre* | L'articolo non ha scorta minima. | Impostala. |
| *Scorte già coperte* | Nessun deposito è sotto scorta. | Niente. |
| *Non più ordinabile: niente da ordinare* | L'articolo è segnato **Non più Ordinabile**. | Niente. |
| *Nessuno dei depositi scelti ha dati* | L'articolo non è mai passato dai depositi scelti. | Aggiungi altri depositi. |
| *Articolo non trovato* | L'articolo è stato cancellato. | Toglilo dall'elenco. |

## Note

- È solo una proposta: ordini e trasferimenti vanno registrati da te.
- Se cambi i depositi, premi **Pulisci** e scegli di nuovo gli articoli: quelli già elaborati non si ricalcolano.

## Vedi anche

- [Calcolo Scorta Ottimale](articoli-scorta-ottimale.md)
- [Ordini a fornitori](../ordini/ordini-fornitori.md)
