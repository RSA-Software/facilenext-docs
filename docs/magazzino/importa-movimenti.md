---
title: Importa Movimenti da Excel
description: "Inserimento di molti movimenti di magazzino da un foglio Excel, con controllo preventivo delle righe."
percorso: Magazzino ▸ Importa Movimenti da Excel
pagina: ImportaMovimentiView.vue
---

# Importa Movimenti da Excel

Legge un foglio Excel e ne ricava un movimento di magazzino per ogni riga.

!!! info "In sintesi"

    - **Dove si trova:** menu **Magazzino** ▸ **Importa Movimenti da Excel**
    - **Quando si usa:** per caricare le esistenze iniziali o i dati di un altro programma

---

## A cosa serve

Inserire a mano centinaia di movimenti è lungo. Qui prepari un foglio con codice, data, quantità e prezzo, lo fai controllare e lo importi in una volta. Il controllo non scrive niente: ti mostra prima quali righe entreranno e quali no.

## Prima di cominciare

- Lavora nell'anno a cui si riferiscono i movimenti: entrano solo le righe di quell'anno.
- Il foglio dev'essere il primo del file, con le intestazioni nella prima riga. L'ordine delle colonne è libero.
- In Excel formatta la colonna dei codici come **Testo**, altrimenti gli zeri iniziali si perdono.

## La schermata

![Importa Movimenti da Excel: la schermata](../assets/img/magazzino/importa-movimenti.png)

Un riquadro con le impostazioni, uno con il **Formato del Foglio** e, dopo il controllo, l'esito con le righe scartate. Accanto al titolo c'è l'esercizio, cioè l'anno di lavoro.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Deposito** | Usato per le righe che non ne indicano uno. In partenza è il deposito attivo della ditta. |
| **Causale** | Usata per le righe che non ne indicano una. In partenza è la causale delle vendite: per un carico va cambiata. |
| **Foglio Excel** | Il file `.xlsx` o `.xls`. |
| **Crea gli articoli mancanti** | Aggiunge in archivio gli articoli che non trova. |

### Colonne del foglio

| Elemento | Descrizione |
|---|---|
| `CODICE` | Obbligatoria. Codice dell'articolo, codice a barre o codice del fornitore; più codici si separano con la virgola. |
| `DATA` | Obbligatoria. |
| `QUANTITA` | Obbligatoria, senza accento e senza segno: carico o scarico lo decide la causale. |
| `PREZZO` | La colonna è obbligatoria, la cella può essere vuota. |
| `DEPOSITO`, `CAUSALE` | Facoltative. Vuote o a zero valgono quelle della schermata. |
| `DESCRIZIONE` | Serve solo per creare gli articoli mancanti. |

### Esito

| Elemento | Descrizione |
|---|---|
| **Righe lette**, **Movimenti da inserire**, **Articoli da creare** | Il risultato del controllo. |
| **Movimenti inseriti**, **Movimenti non inseriti**, **Articoli creati** | Il risultato dell'importazione. |
| **Righe scartate** | Le righe lasciate fuori; la tabella dice riga, codice e motivo. |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Controlla** | Legge il foglio e mostra l'esito, senza scrivere niente. |
| **Importa** | Scrive i movimenti. È attivo solo dopo un controllo con righe da inserire. |
| **Azzera** | Svuota la schermata. |

## Come si fa

### Importare i movimenti

1. Scegli **Deposito** e **Causale**.
2. Scegli il file in **Foglio Excel**.
3. Se gli articoli non sono in archivio, spunta **Crea gli articoli mancanti**.
4. Premi **Controlla**.
5. Leggi le righe scartate e, se serve, correggi il foglio e ripeti il controllo.
6. Premi **Importa** e conferma: vedi quanti movimenti sono stati inseriti.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Deposito non impostato o non valido!* | Deposito mancante. Un messaggio uguale esiste per la causale. | Sceglilo. |
| *Se il movimento è di tipo SCARICO impostare ESISTENZA -* | La causale di scarico non toglie dall'esistenza. | Correggi la [causale](../archivi/causali-magazzino.md). |
| *Se il movimento è di tipo CARICO impostare ESISTENZA +* | La causale di carico non aggiunge all'esistenza. | Correggi la causale. |
| *Impossibile aprire il file excel!* | Il file è rovinato o non è un foglio Excel. | Salvalo di nuovo da Excel. |
| *Colonna CODICE non trovata nel file excel!* | Manca un'intestazione. Lo stesso vale per le altre colonne obbligatorie. | Correggi la prima riga del foglio. |
| *Il foglio non contiene nessuna riga da importare.* | Ci sono solo le intestazioni. | Controlla di aver usato il primo foglio. |
| *Nessun movimento da importare: guardare le righe scartate.* | Tutte le righe hanno un errore. | Leggi i motivi nella tabella. |
| *Data dell'anno &lt;anno&gt;, diverso dall'anno di lavoro &lt;anno&gt;* | La riga è di un altro anno. | Importala lavorando in quell'anno. |
| *Quantità a zero* | Quantità vuota o zero. | Correggi la riga. |
| *Articolo &lt;codice&gt; non trovato* | Il codice non esiste. | Correggilo o spunta **Crea gli articoli mancanti**. |
| *Articolo &lt;codice&gt; non trovato e codice troppo lungo per crearlo (massimo 15 caratteri)* | Il codice supera il limite. | Accorcialo. |
| *Articolo &lt;codice&gt; non trovato e descrizione vuota: articolo non creato* | Manca `DESCRIZIONE`. | Compilala. |

## Note

!!! warning "Non importare due volte lo stesso foglio"

    Il programma non riconosce i movimenti già importati: ripetendo l'operazione le quantità raddoppiano.

- Gli articoli creati hanno solo codice, descrizione, aliquota IVA e unità di misura della ditta: completali in [Articoli](../archivi/articoli.md).
- Se usi il codice a barre di una confezione, la quantità viene moltiplicata per i pezzi che contiene.
- Se cambi un'impostazione o il file dopo il controllo, devi ripeterlo.

## Vedi anche

- [Movimenti di Magazzino](movimenti.md)
- [Causali di magazzino](../archivi/causali-magazzino.md)
