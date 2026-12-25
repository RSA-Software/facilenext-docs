---
title: Magazzino, documenti e contenuti dell'articolo
description: "Contatori, codici a barre, articoli collegati, documenti, immagini, allegati e testi web di un articolo."
percorso: Archivi ▸ Articoli ▸ Gestione Articoli ▸ scheda dell'articolo
pagina: ArticoliEdit.vue
---

# Magazzino, documenti e contenuti dell'articolo

Le sezioni dei gruppi **Magazzino**, **Relazioni**, **Documenti** e **Contenuti** della scheda.

!!! info "In sintesi"

    - **Dove si trova:** Archivi ▸ Articoli ▸ Gestione Articoli ▸ scheda dell'articolo
    - **Quando si usa:** per sapere come si muove un articolo o completarlo con codici a barre, foto e collegamenti

---

## A cosa serve

Alcune sezioni si compilano: codici a barre, articoli collegati, foto, allegati, testi per il negozio online. Le altre si consultano e si riempiono da sole con movimenti e documenti.

Esempio: BIANCHI SPA chiede quando ha comprato l'ultima volta un prodotto. Apri **Documenti**, scegli **Fatture** e allarghi le date.

## Prima di cominciare

- L'articolo deve essere già salvato.

## La schermata

![Magazzino, documenti e contenuti dell'articolo: la schermata](../assets/img/archivi/articolo-linguette.png)

Premi **Mostra menu** nella [scheda dell'articolo](articolo-scheda.md) e scegli la sezione.

## Campi e indicatori

### Contatori

Le quantità e i valori dell'articolo, divisi in riquadri: esistenza, rimanenza iniziale, carichi, vendite, resi, impegnato e ordinato, acquisti, cali e scarti. **Sezione** restringe i numeri a una [sezione](sezioni.md), cioè a una gestione separata della ditta. Non si modificano: nascono dai movimenti.

### Statistici

Prezzi medi e ricarico, **Giorni di giacenza**, indici di rotazione (quante volte il magazzino si è rinnovato), valore del magazzino e rimanenze iniziali degli ultimi dieci anni.

### Progressivi

Giorno per giorno: **Acquistato**, **Venduto**, **Caricato**, **Scaricato** e **Saldo**. **Rimanenza** è la quantità all'apertura del giorno. Parte dal primo gennaio a oggi.

### Andamento

Si apre da **Altri** ▸ **Andamento**: l'esistenza iniziale e, mese per mese, quantità e valore di carichi e scarichi.

### Barcode

| Elemento | Descrizione |
|---|---|
| **Barcode** | Il codice a barre. Un articolo può averne più di uno. |
| **Quantità** | Quanti pezzi vale quel codice, per esempio 6 per la confezione da sei. Obbligatoria. |

### Alternativi, Collegati e Componenti

| Elemento | Descrizione |
|---|---|
| **Alternativi** | Articoli da proporre se questo manca. |
| **Collegati** | Articoli da proporre insieme a questo. |
| **Componenti** | Gli articoli che lo formano, ognuno con la sua **Quantità**. |
| **Articolo** | Accetta codice, codice a barre o codice del fornitore. |

### Documenti

I documenti in cui compare l'articolo, per tipo: **Movimenti**, **Fatture**, **D.D.T.**, **Pro Forma**, **Bolle**, **Buoni Cons.**, **Ric. Fiscali**, **Scontrini**. Parte dagli ultimi 30 giorni. Con **Movimenti** la colonna **Saldo** parte da zero all'inizio del periodo.

### Contenuti

| Elemento | Descrizione |
|---|---|
| **Immagini** | Foto .jpg o .png. Trascinale per ordinarle: la prima è quella principale. |
| **Allegati** | File di qualsiasi tipo, al massimo 150 MB l'uno, con una descrizione modificabile. |
| **Tassonomie** | Le categorie del negozio online a cui appartiene l'articolo: vedi [Tassonomie](tassonomie.md). |
| **Web** | **Nome Prodotto**, **Descrizione Breve**, **Descrizione Estesa** e le parole per i motori di ricerca (**META Tag**, **META Key**, separate da virgola). |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Filtra** | In **Progressivi** e **Documenti**, applica date e sezione. |
| **Aggiorna** | Rilegge i dati. |
| **Salva** (Barcode) | Aggiunge o aggiorna il codice a barre. |
| **Check** | Aggiunge la cifra di controllo a un codice di 12 o 7 cifre. |
| **Genera** | Crea un codice a barre nuovo con il prefisso della ditta. |
| **Cancella** (Barcode) | Svuota i campi. Per eliminare un codice usa il cestino sulla riga. |
| **Aggiungi**, **Elimina** | Nelle relazioni, collegano o tolgono un articolo. |

## Come si fa

### Aggiungere un codice a barre

1. Apri la sezione **Barcode**.
2. Leggi il codice con il lettore, oppure premi **Genera**.
3. Scrivi la **Quantità**.
4. Premi **Salva**: il codice compare nell'elenco.

### Aprire un documento dell'articolo

1. Apri la sezione **Documenti** e scegli il tipo.
2. Indica **Data Inizio** e **Data Fine**.
3. Premi **Filtra**.
4. Clicca due volte la riga: si apre il documento. Movimenti e scontrini non si aprono da qui.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Codice a Barre vuoto* | Hai premuto **Check** senza codice. | Scrivi o leggi il codice. |
| *Scrivi il codice a barre.* | Hai premuto **Salva** senza codice. | Scrivilo o premi **Genera**. |
| *La quantità deve essere maggiore di zero.* | Manca la **Quantità**. | Scrivila: di solito 1. |
| *Il codice a barre deve contenere solo cifre.* | Hai premuto **Check** su un codice con lettere o altri segni. | Correggi il codice. |
| *Per calcolare la cifra di controllo scrivi 7 o 12 cifre.* | **Check** aggiunge l'ultima cifra a un codice di 7 o 12. | Scrivi il codice senza l'ultima cifra. |
| *Il prefisso della nazione deve essere inferiore a 1000!* | Il prefisso nelle impostazioni della ditta non è valido. | Correggilo in [Ditte](ditte.md). |
| *Indicare l'articolo da associare.* | Manca l'articolo da collegare. | Sceglilo con la lente. |
| *Un articolo non puo' essere in relazione con se stesso.* | Hai scelto lo stesso articolo. | Scegline un altro. |
| *Relazione gia' presente.* | L'articolo è già in elenco. | Niente. |
| *Per cambiare la relazione, eliminarla e reinserirla.* | Hai provato a cambiare articolo su una riga salvata. | Elimina la riga e aggiungila di nuovo. |
| *Eliminare la relazione con &lt;codice&gt;?* | Hai premuto **Elimina**. | Conferma. |
| *Intervallo di date non valido* | La data finale precede quella iniziale. | Correggi le date. |
| *Nessun progressivo nel periodo indicato.* | L'articolo non si è mosso. | Allarga le date. |
| *Nessun documento di tipo "&lt;tipo&gt;" per questo articolo nel periodo indicato.* | Non ci sono documenti di quel tipo. | Cambia tipo o allarga le date. |
| *Vuoi eliminare questa immagine?* | Stai togliendo una foto. | Conferma. |
| *Vuoi eliminare l'allegato "&lt;nome&gt;"?* | Stai togliendo un file. | Conferma. |
| *Caricamento non riuscito* | Il file non è stato caricato. | Controlla la dimensione e riprova. |

## Note

- Immagini, allegati, relazioni e tassonomie si registrano subito; i testi di **Web** con **Salva**.
- Lotti e matricole dell'articolo non si gestiscono da questa scheda.

## Vedi anche

- [Scheda dell'articolo](articolo-scheda.md)
- [Interrogazione articolo](../magazzino/interrogazione-articolo.md)
- [Stampa etichette](../utility/stampa-etichette.md)
