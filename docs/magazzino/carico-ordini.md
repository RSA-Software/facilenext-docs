---
title: Carico da Ordini
description: "Ricevimento della merce partendo dagli ordini a fornitore, con il confronto fra ordinato e ricevuto."
percorso: Magazzino ▸ Carico Ordini
pagina: CaricoOrdiniView.vue
---

# Carico da Ordini

Confronta la merce arrivata con l'ordine mandato al fornitore e ne crea il carico, senza riscrivere gli articoli.

!!! info "In sintesi"

    - **Dove si trova:** menu **Magazzino** ▸ **Carico Ordini**
    - **Quando si usa:** quando arriva la merce di un ordine registrato in Facile Next

---

## A cosa serve

Scegli il fornitore, poi l'ordine, e per ogni riga scrivi quanto è arrivato. Il programma mostra la differenza con l'ordinato, crea il [carico merci](carico-merci.md) e aggiorna lo stato dell'ordine.

Esempio: hai ordinato 100 pezzi a BIANCHI SPA e ne arrivano 80. Scrivi 80, crei il carico, e l'ordine resta aperto per i 20 che mancano.

## Prima di cominciare

- L'[ordine a fornitore](../ordini/ordini-fornitori.md) dev'essere registrato e non ancora ricevuto del tutto.

## La schermata

![Carico da Ordini: la schermata](../assets/img/magazzino/carico-ordini.png)

Dopo la scelta del **Fornitore** vedi gli **Ordini da Ricevere**; scegliendone uno compaiono le **Righe dell'Ordine**.

Lo stesso pannello si apre con il comando **Da Ordine** della scheda [Carico Merci](carico-merci.md), con il titolo **Seleziona Ordine**: lì le righe entrano nel carico aperto invece di crearne uno nuovo.

## Campi e indicatori

### Righe dell'Ordine

| Elemento | Descrizione |
|---|---|
| **Codice**, **Descrizione**, **U.M.** | L'articolo ordinato. |
| **Q.tà Ord.** | La quantità ordinata. |
| **Q.tà Ric.** | Quanto è già arrivato con i carichi precedenti. |
| **In Ricezione** | Quanto arriva adesso: è la colonna da compilare. |
| **Differenza** | Quanto manca, o quanto è di troppo. |
| **Prezzo**, **Sc.**, **Totale** | Le condizioni dell'ordine. |

Una riga *fuori ordine* è un articolo letto ma non ordinato: prende il prezzo dal listino del fornitore o dall'ultimo acquisto. Una riga con *codice sconosciuto* resta fuori dal carico.

### Nuovo Carico Merci

| Elemento | Descrizione |
|---|---|
| **Registro**, **Numero**, **Data Carico** | La numerazione e la data del carico che nasce. |
| **%Sconto Ord.** | Lo sconto dell'ordine. |
| **Deposito**, **Causale** | Dove entra la merce e con quale tipo di movimento. |
| **DDT/Bolla**, **Data DDT**, **Fattura**, **Data Fattura** | Gli estremi dei documenti del fornitore. |
| **Ordine Fornitore**, **Data Ordine** | L'ordine di partenza. |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Ricevi Tutto** (++f3++) | Porta in ricezione tutto ciò che manca. |
| **Azzera** (++f4++) | Toglie le quantità in ricezione. |
| **Esporta Differenze** | Scarica un file con le righe che non coincidono. |
| **Cerca** (++f6++) | Cerca un articolo fra le righe. |
| **Crea Carico** (++f2++) | Apre **Nuovo Carico Merci**. |
| **Aggiorna** | Rilegge ordini e righe. |

C'è inoltre un comando per ogni lettore portatile, compreso il palmare Android.

## Come si fa

### Ricevere un ordine

1. Scegli il **Fornitore**.
2. Clicca l'ordine in **Ordini da Ricevere**.
3. Premi **Ricevi Tutto**, oppure scrivi le quantità nella colonna **In Ricezione**.
4. Controlla la colonna **Differenza**.
5. Premi **Crea Carico**.
6. Indica gli estremi del DDT o della fattura.
7. Premi **Crea Carico**: vedi *Carico n. &lt;numero&gt; creato* e puoi scegliere **Apri il carico** o **Resta qui**.

### Contare con un lettore

1. Scegli fornitore e ordine.
2. Premi il comando del tuo lettore e scegli il file, oppure il palmare.
3. Controlla le quantità riportate in **In Ricezione**.
4. Con il palmare, alla domanda *Vuoi eliminare le letture dal palmare?* premi **Elimina** se non ti servono più, altrimenti **Conserva**.
5. Prosegui con **Crea Carico**: il carico contiene le quantità contate.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Nessun ordine da ricevere per questo fornitore.* | Non ci sono ordini aperti. | Controlla il fornitore e lo stato dell'ordine. |
| *Scegliere un fornitore.* | Manca il fornitore. | Indicalo. |
| *L'ordine e' di un altro fornitore.* | Ordine e fornitore non corrispondono. | Scegli il fornitore giusto. |
| *Non e' stata inserita nessuna quantita'!* | La colonna **In Ricezione** è vuota. | Scrivi almeno una quantità. |
| *Indicare la data del carico.* | Manca **Data Carico**. | Compilala. |
| *Non sono presenti letture in archivio!* | Il palmare non ha mandato letture. | Mandale dal palmare e riprova. |
| *Nessuna lettura nel file. Il formato scelto si aspetta un file tipo "&lt;file&gt;".* | File vuoto o di un altro lettore. | Controlla lettore e file. |
| *Il carico n. &lt;numero&gt; e' gia' stato creato ma le righe non ci sono arrivate: confermando si riprova su quello, senza crearne un altro.* | Il collegamento si è interrotto a metà. | Premi **Riprova**. |

## Note

- Dopo il carico l'ordine risulta `RICEVUTO` o `PARZ. RICEVUTO`.
- Se l'ordine è segnato come non frazionabile e ne arriva solo una parte, il resto non rimane in attesa: viene tolto dall'ordinato.

## Vedi anche

- [Carico Merci](carico-merci.md)
- [Ordini a fornitori](../ordini/ordini-fornitori.md)
- [Controllo Merci in Entrata](controllo-merci.md)
