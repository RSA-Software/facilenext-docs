---
title: Storico Movimenti
description: "Aggiungere o togliere i movimenti di magazzino di un anno dallo storico."
percorso: Utility ▸ Storico Movimenti
pagina: StoricoMovimenti.vue
---

# Storico Movimenti

Aggiorna lo storico, cioè la raccolta dei movimenti di magazzino di tutti gli anni.

!!! info "In sintesi"

    - **Dove si trova:** menu **Utility** ▸ **Storico Movimenti**
    - **Quando si usa:** quando nelle analisi del venduto mancano i dati di un anno, o sono doppi

---

## A cosa serve

Le [analisi del venduto](../analisi-dati/venduto.md) leggono lo storico. Se i suoi numeri non corrispondono ai movimenti dell'anno, qui lo rimetti in pari.

## La schermata

![Storico Movimenti: la schermata](../assets/img/utility/storico-movimenti.png)

La schermata lavora sull'esercizio aperto e mostra due numeri: **Movimenti di Magazzino** e **Movimenti nello Storico**. Se sono uguali, lo storico è completo.

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Esegui** | Chiede conferma e avvia l'operazione scelta. |

## Come si fa

### Rimettere in pari lo storico

1. Entra nell'esercizio da sistemare.
2. Scegli **Aggiungi Movimenti dell'Anno allo Storico**.
3. Confronta i due numeri.
4. Premi **Esegui** e conferma con **Esegui**. I movimenti dell'anno già presenti si tolgono e si ricopiano tutti.
5. A fine lavoro i due numeri sono uguali.

### Togliere un anno dallo storico

1. Entra nell'esercizio da togliere.
2. Scegli **Rimuovi Movimenti dell'Anno dallo Storico**.
3. Premi **Esegui** e conferma con **Esegui**. **Movimenti nello Storico** va a zero.

I movimenti di magazzino restano dove sono: puoi ricopiarli quando vuoi.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Lo storico ha già tanti movimenti quanti il magazzino.* | Lo storico è già in pari. | Non serve ripetere la copia. |
| *Nel &lt;anno&gt; non ci sono movimenti di magazzino da copiare.* | L'anno è vuoto. | Controlla l'esercizio aperto. |
| *Nello storico non ci sono movimenti del &lt;anno&gt;.* | L'anno non è nello storico. | Non c'è nulla da togliere. |

## Note

- Il lavoro può durare parecchio: lo segui da [Elaborazioni](elaborazioni-e-avvisi.md). Se lo annulli, lo storico resta com'era.

## Vedi anche

- [Venduto](../analisi-dati/venduto.md)
- [Ricalcolo](ricalcolo.md)
