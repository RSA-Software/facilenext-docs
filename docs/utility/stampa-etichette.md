---
title: Stampa Etichette
description: "Etichette con codice a barre e prezzo, ristampa per giacenza ed etichette di tracciabilità dei colli."
percorso: Utility ▸ Stampa Etichette
pagina: StampaEtichette.vue
---

# Stampa Etichette

Stampa le etichette degli articoli, con codice a barre e prezzo, e quelle dei colli con lotto e numero di serie.

!!! info "In sintesi"

    - **Dove si trova:** menu **Utility** ▸ **Stampa Etichette**
    - **Quando si usa:** per etichettare la merce appena arrivata, rifare le etichette rovinate, preparare i colli da spedire

---

## Prima di cominciare

- Il modello dell'etichetta si sceglie nella scheda della [ditta](../archivi/ditte.md), fra i moduli di stampa.
- L'articolo deve avere un codice a barre nella sua [scheda](../archivi/articoli.md), se vuoi che lo scanner lo legga.
- **Stampa Etichette Tracciabilità** compare solo se la ditta gestisce i lotti.

## La schermata

![Stampa Etichette: la schermata](../assets/img/utility/stampa-etichette.png)

A sinistra scegli il tipo di etichetta, a destra compili i dati.

| Voce | Che cosa stampa |
|---|---|
| **Stampa Etichette Barcode** | Le etichette di un solo articolo. |
| **Stampa Etichette Barcode da File** | Le etichette elencate nel file che [Carico Merci](../magazzino/carico-merci.md) salva con **Etichette su File**. |
| **Ristampa Globale Etichette Barcode** | Un'etichetta per ogni pezzo in giacenza, per tutti gli articoli del filtro. |
| **Stampa Etichette Tracciabilità** | L'etichetta di un collo, con lotto, date, peso e numero di serie. |

## Campi e indicatori

### Un solo articolo

| Elemento | Descrizione |
|---|---|
| **Deposito** | Il magazzino di cui mostrare l'esistenza. |
| **Articolo** | Codice dell'articolo o codice a barre. |
| **Esistenza** | La quantità presente nel deposito. |
| **Codice su Stampa** | Da compilare solo se vuoi un codice diverso. Vuoto, si stampa il codice dell'articolo se è già un codice EAN, altrimenti il suo codice a barre più recente. |
| **Codici a barre** | I codici dell'articolo: clicca quello da stampare. |
| **N. Etichette** | Quante copie. |
| **N. Movimento**, **Data Movimento** | Il carico di provenienza, se vuoi riportarlo sull'etichetta. |

### Foglio Etichette

Vale per le tre stampe con il codice a barre.

| Elemento | Descrizione |
|---|---|
| **Listino** | Il listino da cui prendere il prezzo. |
| **Riga Iniziale**, **Colonna** | La prima etichetta libera del foglio: serve a finire un foglio già iniziato. |
| **N. Colonne** | Quante etichette ci sono in ogni riga del foglio. |
| **Stampa Prezzo** | Con la spunta il prezzo compare sull'etichetta. |

### Tracciabilità

| Elemento | Descrizione |
|---|---|
| **N. Serie** | Il numero progressivo del collo, da 1 a 9999999. Dopo la stampa avanza da solo. |
| **SSCC** | Il codice internazionale che identifica il collo. Lo calcola il programma. |
| **GTIN** | Il codice EAN-8, EAN-13 o GTIN-14 dell'articolo. |
| **Lotto**, **Data Produzione**, **Data Scadenza** | I dati del lotto. Se l'articolo gestisce i lotti, clicca uno dei **Lotti aperti**. |
| **Peso**, **U.M.**, **Quantità**, **Colli** | Il contenuto del collo. |
| **N. Etichette** | Quante copie, tutte uguali. |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Elenca** | Solo nella ristampa: mostra gli articoli del filtro con esistenza, per correggere le quantità prima di stampare. |
| **Azzera campi** | Svuota la schermata. |
| **Stampa** | Prepara le etichette e apre l'anteprima. |

## Come si fa

### Etichettare un articolo

1. Scegli **Stampa Etichette Barcode**.
2. Indica il **Deposito** e l'**Articolo**.
3. Scrivi il **N. Etichette**.
4. Controlla **Listino** e **Stampa Prezzo**.
5. Premi **Stampa**: si apre l'anteprima.

### Etichettare la merce arrivata

1. In [Carico Merci](../magazzino/carico-merci.md) salva il file con **Etichette su File**.
2. Qui scegli **Stampa Etichette Barcode da File**.
3. In **File etichette (.csv)** scegli il file appena salvato: compare l'elenco degli articoli.
4. Correggi il numero di etichette dove serve.
5. Se alcune righe sono in errore, premi **Togli le righe in errore**.
6. Premi **Stampa**: si apre l'anteprima.

### Rietichettare un reparto

1. Scegli **Ristampa Globale Etichette Barcode**.
2. Indica il **Deposito** e filtra gli articoli.
3. Premi **Elenca**: compaiono gli articoli con giacenza, con un'etichetta per pezzo.
4. Ritocca le quantità e premi **Stampa**: si apre l'anteprima.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *L'articolo «&lt;codice&gt;» non esiste.* | Il codice non è in archivio. | Controlla codice o codice a barre. |
| *Indicare l'articolo.* | Manca l'articolo. | Indicalo. |
| *Indicare il numero di etichette.* | Il numero di copie è zero. | Scrivi almeno 1. |
| *Indicare il deposito.* | Manca il deposito. | Sceglilo. |
| *Nessun articolo del filtro ha esistenza nel deposito.* | Nessuna giacenza positiva. | Cambia deposito o allarga il filtro. |
| *Scegliere il file delle etichette.* | Non hai caricato il file. | Scegli il file. |
| *Nel file non ci sono righe con un articolo e una quantità.* | Il file è vuoto o non è quello giusto. | Rifai il file da Carico Merci. |
| *Nessuna riga da stampare.* | L'elenco è vuoto o tutte le quantità sono a zero. | Ricarica l'elenco o correggi le quantità. |
| *Il numero di serie va da 1 a 9999999.* | **N. Serie** fuori dai limiti. | Correggi il numero. |
| *Indicare il lotto.* | Manca il lotto. | Scrivilo o clicca un lotto aperto. |
| *Il server non ha restituito la stampa.* | La stampa non è stata prodotta. | Riprova; se si ripete, chiama l'assistenza. |

## Vedi anche

- [Gestione e Stampa Frontalini](../casse/frontalini.md)
- [Carico Merci](../magazzino/carico-merci.md)
- [Listini di vendita](../archivi/listini-vendita.md)
