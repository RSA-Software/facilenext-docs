---
title: Chiusura Esercizio
description: "Chiudere i conti a fine anno, riaprirli nell'anno nuovo e annullare l'una o l'altra operazione."
percorso: Utility ▸ Chiusura Esercizio
pagina: ChiusuraEsercizio.vue
---

# Chiusura Esercizio

Scrive i movimenti contabili di fine anno che chiudono i conti, e quelli che li riaprono nell'anno nuovo.

!!! info "In sintesi"

    - **Dove si trova:** menu **Utility** ▸ **Chiusura Esercizio**
    - **Quando si usa:** una volta all'anno, quando la contabilità dell'esercizio è completa

---

## A cosa serve

La chiusura porta a zero tutti i conti dell'anno. I conti patrimoniali (cassa, banche, clienti, fornitori) finiscono sul bilancio di chiusura; quelli economici (costi e ricavi) su profitti e perdite, da cui nasce l'utile o la perdita. La riapertura fa il percorso inverso nell'anno nuovo, solo per i conti patrimoniali.

## Prima di cominciare

- Fai una copia degli archivi.
- Controlla che la [prima nota](../contabilita/prima-nota.md) dell'anno sia completa.
- Nel [piano dei conti](../archivi/piano-dei-conti.md) devono esserci i conti di utile, perdite, bilancio di chiusura, bilancio di apertura, profitti e perdite.
- Servono due [causali contabili](../archivi/causali-contabili.md), una di chiusura e una di apertura, del registro 1 e senza cliente o fornitore, IVA e conti proposti.

## La schermata

![Chiusura Esercizio: la schermata](../assets/img/utility/chiusura-esercizio.png)

A sinistra, sotto **Quale procedura**, scegli l'operazione; a destra compili i dati e poi leggi l'esito.

## Campi e indicatori

### Chiusura Conti

| Elemento | Descrizione |
|---|---|
| **Conto Utile**, **Conto Perdite** | Dove va il risultato dell'anno. |
| **Conto Bilancio di Chiusura** | Dove si chiudono i conti patrimoniali, i clienti e i fornitori. |
| **Conto Profitti e Perdite** | Dove si chiudono costi e ricavi. |
| **Codice Causale Chiusura** | La causale dei movimenti. |
| **Anno Chiusura** | L'anno da chiudere. Si cambia solo se l'esercizio copre più anni. |
| **Data Registr. Movimenti** | La data dei movimenti, dentro l'anno da chiudere. |

### Riapertura Conti

| Elemento | Descrizione |
|---|---|
| **Conto Rimanenze Iniziali**, **Conto Rimanenze Finali** | Facoltativi. Se li indichi tutti e due, il saldo delle rimanenze finali passa alle iniziali. |
| **Conto Bilancio di Apertura** | Il conto su cui si riaprono gli altri. |
| **Codice Causale Apertura** | La causale dei movimenti. |
| **Anno Apertura Conti** | L'anno nuovo. |
| **Data Registr. Movimenti** | La data dei movimenti, dentro l'anno nuovo. |

I conti che scegli restano memorizzati per l'anno dopo.

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Esegui** | Chiede conferma e avvia la procedura scelta. |

## Come si fa

### Chiudere i conti

1. Scegli **Chiusura Conti**.
2. Indica i quattro conti e il **Codice Causale Chiusura**.
3. Controlla **Anno Chiusura** e **Data Registr. Movimenti**.
4. Premi **Esegui** e conferma con **Esegui**.
5. Compare *Chiusura conti &lt;anno&gt; eseguita: &lt;numero&gt; movimenti.*

### Riaprire i conti nell'anno nuovo

1. Entra nell'esercizio nuovo.
2. Scegli **Riapertura Conti**.
3. Indica il **Conto Bilancio di Apertura** e il **Codice Causale Apertura**.
4. Se vuoi girare le rimanenze, indica anche i loro due conti.
5. Premi **Esegui** e conferma con **Esegui**.
6. Compare *Riapertura conti &lt;anno&gt; eseguita: &lt;numero&gt; movimenti.*

### Correggere un anno già chiuso

1. Scegli **Annullamento Chiusura Conti**.
2. Controlla l'anno: la schermata dice se la chiusura risulta eseguita.
3. Premi **Esegui**, rispondi **Sì** alla domanda e conferma con **Esegui**. I movimenti di chiusura spariscono.
4. Registra le correzioni in prima nota.
5. Ripeti la **Chiusura Conti**.

Se avevi già riaperto l'anno nuovo, fai lo stesso con **Annullamento Riapertura Conti** e poi ripeti la riapertura.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Indicare il &lt;conto&gt;.* | Manca uno dei conti. | Compilalo per intero. |
| *Indicare la causale di chiusura.* | Manca la causale. | Sceglila. |
| *Indicare la causale di apertura.* | Manca la causale. | Sceglila. |
| *La causale di chiusura dev'essere del registro 1, senza cliente/fornitore, IVA, rivalsa e conti proposti.* | La causale scelta non è adatta. | Scegline un'altra o creane una apposta. |
| *La causale di apertura dev'essere del registro 1, senza cliente/fornitore, IVA, rivalsa e conti proposti.* | Come sopra, per l'apertura. | Come sopra. |
| *La data di registrazione deve essere del &lt;anno&gt;.* | La data cade in un altro anno. | Correggi la data. |
| *Non ci sono movimenti contabili per l'anno selezionato!* | L'anno è vuoto. | Controlla l'anno. |
| *Chiusura Conti eseguita: è necessario annullare la chiusura per continuare.* | L'anno è già chiuso. | Annulla la chiusura e ripetila. |
| *Apertura Conti eseguita: è necessario annullare l'apertura per continuare.* | L'anno è già riaperto. | Annulla la riapertura e ripetila. |
| *Indicare il Conto Bilancio di Apertura.* | Manca il conto. | Indicalo. |
| *Indicare il Conto Rimanenze Iniziali completo, o lasciare vuoti tutti e due i conti delle rimanenze.* | Hai compilato solo uno dei due conti. | Completa l'altro o svuotali tutti e due. |
| *Indicare il Conto Rimanenze Finali completo, o lasciare vuoti tutti e due i conti delle rimanenze.* | Come sopra. | Come sopra. |

## Vedi anche

- [Ricalcolo](ricalcolo.md)
- [Stampe contabili](../contabilita/stampe-contabili.md)
- [Piano dei conti](../archivi/piano-dei-conti.md)
