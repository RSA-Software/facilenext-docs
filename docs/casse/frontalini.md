---
title: Gestione e Stampa Frontalini
description: "Preparazione e stampa dei cartellini prezzo dello scaffale, anche in promozione."
percorso: Casse e Bilance ▸ Gestione e Stampa Frontalini
pagina: StampaFrontalini.vue
---

# Gestione e Stampa Frontalini

Raccoglie gli articoli di cui serve il frontalino, cioè il cartellino con il prezzo da mettere sullo scaffale, e ne stampa le etichette.

!!! info "In sintesi"

    - **Dove si trova:** menu **Casse e Bilance** ▸ **Gestione e Stampa Frontalini**
    - **Quando si usa:** quando cambiano i prezzi, all'inizio e alla fine di una promozione

---

## A cosa serve

Il lavoro ha due tempi: prima riempi l'elenco, a mano o facendoti proporre gli articoli cambiati; poi scegli le righe e le stampi. Le righe restano in elenco anche dopo la stampa, con la data in **Ultima Stampa**.

## La schermata

![Gestione e Stampa Frontalini: la schermata](../assets/img/casse/frontalini.png)

La griglia mostra i frontalini del periodo scelto nei filtri, in partenza quelli di oggi. In fondo ci sono il numero dei frontalini e quello dei **Selezionati**.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **N.** | Il numero del frontalino. |
| **Codice** e **Descrizione** | L'articolo. |
| **Cod. Etichetta** | Il codice stampato sull'etichetta. |
| **Prezzo** | Il prezzo di vendita. |
| **Prezzo Promo**, **Inizio Promo**, **Fine Promo** | Il prezzo in promozione e il periodo in cui vale. |
| **Data** | Il giorno in cui la riga è entrata in elenco. |
| **Ultima Stampa** | Data e ora dell'ultima stampa. Con il formato `ETICHETTE` si aggiorna solo quando confermi il numero di etichette, e solo per gli articoli stampati. |

### Filtri

| Elemento | Descrizione |
|---|---|
| **Data Iniziale** e **Data Finale** | Il periodo dei frontalini da mostrare. |
| **Cat. Merc.** e **Reparto** | Limitano l'elenco a una categoria merceologica o a un reparto. |
| **Formato** | Il modello di etichetta. Parte da quello scelto nella scheda della [ditta](../archivi/ditte.md). |
| **Ordine** | `NUMERO ACQUISIZIONE`, `DATA ACQUISIZIONE` o `CATEGORIA MERCEOLOGICA`. |

### Scheda del frontalino

| Elemento | Descrizione |
|---|---|
| **Articolo** | Codice o codice a barre. Descrizione e prezzi si compilano da soli. |
| **Codice su Etichetta** | Il codice da stampare, se diverso da quello dell'articolo. |
| **Quantità su Barcode** | La quantità da scrivere nel codice a barre. |
| **Prezzo** | Prezzo IVA compresa. |
| **Miglior Prezzo 30 gg** | Il prezzo più basso degli ultimi 30 giorni, da esporre quando annunci una riduzione. |
| **Prezzo Promozione**, **Inizio Promozione**, **Fine Promozione** | I dati della promozione, IVA compresa. |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Aggiungi** | Apre una scheda vuota. Dopo ogni salvataggio la scheda si svuota per il frontalino successivo. |
| **Apri** | Apre il frontalino selezionato. |
| **Elimina** | Toglie dall'elenco i frontalini selezionati. |
| **Stampa** | Prepara le etichette dei frontalini selezionati. |
| **Seleziona** | Seleziona **Tutti**, quelli **In Promozione** o quelli **Fuori Promozione**. |
| **Deseleziona Tutti** | Toglie la selezione. |
| **Acquisisci** | Aggiunge gli articoli all'elenco secondo uno dei criteri qui sotto. |

| Criterio di **Acquisisci** | Quali articoli aggiunge |
|---|---|
| **Data Variazione Listino** | Quelli con il prezzo cambiato nel periodo dei filtri. |
| **Flag Variazione Listino** | Quelli segnati per variazione di listino. Dopo l'acquisizione il segno si spegne. |
| **Flag Variazione Frontalini** | Quelli segnati per il frontalino. |
| **Flag Variazione Articoli** | Quelli in attesa di essere mandati alle casse. |
| **Selezione Multipla Articoli** | Quelli che scegli tu da un elenco. |
| **Articoli a Fine Promozione** | Quelli la cui promozione è finita il giorno prima della data che indichi. |

## Come si fa

### Stampare i cartellini dei prezzi cambiati

1. Apri i filtri con l'imbuto e indica **Data Iniziale** e **Data Finale** delle variazioni.
2. Scegli il **Formato** e premi **Applica**.
3. Premi **Acquisisci** e scegli **Data Variazione Listino**. Compare *Acquisiti &lt;numero&gt; frontalini.*
4. Premi **Seleziona** ▸ **Tutti**, o clicca le righe che ti servono.
5. Premi **Stampa**.
6. Controlla quante etichette stampare per ogni articolo. Il programma propone la quantità in magazzino, almeno una; con 0 l'articolo non si stampa.
7. Conferma: si apre l'anteprima delle etichette.

### Rimettere il prezzo pieno a fine promozione

1. Premi **Acquisisci** e scegli **Articoli a Fine Promozione**.
2. Indica la **Data** da cui la promozione non vale più.
3. Seleziona le righe aggiunte e premi **Stampa**.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Nessun frontalino nel periodo: usa Acquisisci o Aggiungi.* | L'elenco è vuoto. | Aggiungi gli articoli, o allarga il periodo. |
| *Indicare il periodo.* | Mancano le date dei filtri. | Compila **Data Iniziale** e **Data Finale**. |
| *Indicare il periodo delle variazioni in Data Iniziale e Data Finale.* | Hai scelto **Data Variazione Listino** senza date. | Compila le due date nei filtri. |
| *Indicare la data.* | Manca la data di fine promozione. | Indicala. |
| *Nessuna riga selezionata!* | Hai premuto un comando senza selezionare righe. | Seleziona le righe. |
| *Nessuna riga selezionata per la stampa!* | Come sopra, per la stampa. | Seleziona le righe. |
| *Nessun formato di stampa disponibile!* | Non ci sono modelli di etichetta installati. | Chiedi all'assistenza. |
| *Nessun articolo da etichettare (articoli con "Non stampare etichette").* | Gli articoli scelti sono esclusi dalle etichette. | Togli il segno nella scheda dell'articolo. |
| *Tutte le righe hanno 0 etichette.* | Hai messo 0 ovunque. | Indica almeno un'etichetta. |
| *Articolo &lt;codice&gt; non trovato.* | Il codice non esiste. | Controlla codice o codice a barre. |

## Note

- Gli articoli non si possono leggere da un terminalino e le etichette non si possono mandare direttamente a un'etichettatrice: si passa sempre dall'anteprima di stampa.

## Vedi anche

- [Stampa Etichette](../utility/stampa-etichette.md)
- [Listini di vendita](../archivi/listini-vendita.md)
- [Flag Variazioni Articoli](flag-variazioni-articoli.md)
