---
title: Ricalcolo
description: "Ricostruire dai movimenti saldi contabili, giacenze, costi e merce in transito."
percorso: Utility ▸ Ricalcolo
pagina: Ricalcolo.vue
---

# Ricalcolo

Ricostruisce i totali del programma, cioè saldi, giacenze e costi, rileggendo uno per uno i movimenti che li hanno generati.

!!! info "In sintesi"

    - **Dove si trova:** menu **Utility** ▸ **Ricalcolo**
    - **Quando si usa:** quando un totale non torna con i movimenti, e a inizio anno per riportare le giacenze

---

## A cosa serve

Il programma aggiorna i totali a ogni registrazione, quindi di solito non serve ricalcolare. Se però il saldo di un conto non corrisponde alla sua scheda, o la giacenza di un articolo ai suoi movimenti, il ricalcolo rimette in pari i due dati.

## Prima di cominciare

- Fai una copia degli archivi.
- Fai uscire gli altri utenti: i movimenti registrati durante il ricalcolo possono falsarne il risultato.
- Controlla di essere nell'anno giusto: ogni procedura lavora sull'esercizio aperto.

## La schermata

![Ricalcolo: la schermata](../assets/img/utility/ricalcolo.png)

A sinistra, sotto **Quale ricalcolo**, scegli la procedura. A destra compili le scelte e, alla fine, leggi l'esito.

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Esegui** | Chiede conferma e avvia la procedura. |

I lavori lunghi mostrano l'avanzamento o proseguono da soli: li segui da [Elaborazioni](elaborazioni-e-avvisi.md).

## Come si fa

### Ricalcolo Saldi Contabili

Azzera i saldi dei conti e i totali IVA dell'anno, poi registra di nuovo tutta la prima nota.

1. Scegli **Ricalcolo Saldi Contabili**.
2. Premi **Esegui** e conferma con **Esegui**.
3. Nella finestra **Elaborazione avviata** scegli **Resta qui** per vedere l'esito in questa schermata.
4. A fine lavoro controlla **Movimenti in errore**. Se non è zero, apri in [Prima Nota](../contabilita/prima-nota.md) i **Movimenti da correggere**, sistemali e ripeti il ricalcolo.

!!! warning "Non interromperlo a metà"

    Se annulli il ricalcolo, saldi e totali IVA restano parziali finché non lo ripeti.

### Riporto Esistenze Magazzino Anno Precedente

Porta le giacenze di fine anno al primo gennaio dell'anno nuovo. Toglie i movimenti di apertura già presenti, ne crea uno per ogni articolo con esistenza e ricalcola il magazzino. Se correggi i movimenti dell'anno vecchio, puoi ripeterlo.

1. Entra nell'ultimo esercizio.
2. Scegli **Riporto Esistenze Magazzino Anno Precedente**.
3. Indica il **Deposito**, o lascia **TUTTI**.
4. Scegli il **Tipo Calcolo Valore**, secondo la tabella.
5. Spunta **Riporta Colli** se gestisci anche i colli.
6. Premi **Esegui** e conferma con **Esegui**.
7. Compare *Riporto delle esistenze e ricalcolo del magazzino conclusi.*

| Tipo Calcolo Valore | Quanto vale la merce riportata |
|---|---|
| **Costo Medio Ponderato** | La media dei costi di acquisto, pesata sulle quantità. |
| **Metodo LIFO** | Si considera uscita per prima la merce entrata per ultima. |
| **Metodo FIFO** | Si considera uscita per prima la merce entrata per prima. |
| **Ultimo Prezzo di Acquisto** | Il costo dell'ultimo acquisto. |

### Ricalcolo Movimenti di Magazzino

Ricostruisce esistenze, quantità ordinate e impegni di produzione dai movimenti.

1. Scegli **Ricalcolo Movimenti di Magazzino**.
2. Indica il **Deposito**, o lascia **TUTTI**, e il periodo in **Da Data** e **A Data**.
3. Lascia le spunte proposte, o cambiale secondo la tabella.
4. Premi **Esegui** e conferma con **Esegui**.
5. Compare *Ricalcolo Magazzino concluso regolarmente.*

| Spunta | Effetto |
|---|---|
| **Un deposito alla volta (consigliato per archivi di grandi dimensioni)** | Lavora un magazzino per volta. |
| **Azzeramento Esistenza Iniziale** | Azzera anche l'esistenza di partenza. Accende da sola la spunta sui contatori. |
| **Azzeramento Contatori Articoli** | Azzera i totali di carico e scarico prima di rifarli. |
| **Ricalcolo Dati Supplementari** | Rifà anche ultimi acquisti, ultime vendite e sconti. |
| **Assegnazione Costi Mancanti** | Scrive il costo dove manca, su documenti e movimenti. |
| **Riassegnazione Tutti i Costi** | Riscrive tutti i costi, anche quelli già presenti. |

### Valorizzazione Costi Movimenti

Ricalcola il costo dei movimenti di magazzino e delle righe dei documenti. Serve quando i margini delle [analisi](../analisi-dati/analisi-vendite.md) non sono credibili. Le esistenze non cambiano.

1. Scegli **Valorizzazione Costi Movimenti**.
2. Indica **Data Iniziale**, **Data Finale** e **Deposito**.
3. Scegli il **Metodo**: è proposto **ULTIMO PREZZO ACQUISTO**.
4. Spunta **Solo costi mancanti** se non vuoi toccare i costi già presenti.
5. Premi **Esegui** e conferma con **Esegui**.
6. A fine lavoro l'esito dice quanti movimenti e quante righe sono stati rivalorizzati.

### Merce in Transito

La voce si chiama **Rimozione flag Merce in Transito per Bolle e DDT**. Riguarda i trasferimenti fra depositi partiti ma non ancora caricati a destinazione: li riemette senza l'indicazione di transito, così la merce entra nel deposito di arrivo.

1. Scegli la voce e leggi quanti sono i **DDT in Transito** e le **Bolle in Transito**.
2. Premi **Esegui** e conferma con **Esegui**.
3. Compare *&lt;numero&gt; documenti riemessi senza il flag in transito.*

!!! warning "Vale per tutti i trasferimenti dell'anno"

    Non puoi scegliere i singoli documenti. Usala solo quando tutta la merce è arrivata.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Il riporto delle esistenze si fa sull'ultimo esercizio (&lt;anno&gt;).* | Sei in un anno precedente. | Entra nell'ultimo esercizio. |
| *Causale Mag. Riporto Esistenze non valida o non impostata!* | Nella ditta manca la causale del riporto. | Impostala nella scheda della [ditta](../archivi/ditte.md). |
| *La Causale deve essere di tipo CARICO!* | La causale scelta non carica il magazzino. | Correggi la [causale](../archivi/causali-magazzino.md) o scegline un'altra. |
| *La Causale deve essere in relazione con Fornitori!* | La causale non è legata ai fornitori. | Come sopra. |
| *Indicare la data iniziale.* | Manca la data. | Compilala. |
| *La data finale non può precedere quella iniziale.* | Il periodo è invertito. | Correggi le date. |
| *Nell'anno &lt;anno&gt; non ci sono movimenti di magazzino.* | L'anno è vuoto. | Controlla l'esercizio aperto. |
| *Non ci sono DDT né bolle con la merce in transito nell'anno.* | Nessun trasferimento in sospeso. | Non serve fare nulla. |
| *&lt;numero&gt; documenti riemessi, &lt;numero&gt; non riemessi. L'elenco è a video.* | Alcuni documenti hanno un errore. | Correggi quelli in **Documenti da controllare** e ripeti. |
| *Elaborazione già in corso, lanciata da &lt;utente&gt;.* | Un collega sta già facendo lo stesso lavoro. | Aspetta che finisca. |

## Vedi anche

- [Elaborazioni e avvisi](elaborazioni-e-avvisi.md)
- [Chiusura Esercizio](chiusura-esercizio.md)
- [Movimenti di magazzino](../magazzino/movimenti.md)
