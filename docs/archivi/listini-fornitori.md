---
title: Gestione Listini Fornitori
description: "I prezzi d'acquisto di ogni fornitore, da compilare a mano o importare da file."
percorso: Archivi ▸ Listini Fornitori ▸ Gestione
pagina: GestioneListiniFornitoreView.vue
---

# Gestione Listini Fornitori

Contiene il listino di un fornitore, con il suo codice per ogni prodotto e il prezzo che ti fa.

!!! info "In sintesi"

    - **Dove si trova:** Archivi ▸ Listini Fornitori ▸ Gestione
    - **Quando si usa:** quando un fornitore ti manda i suoi prezzi

---

## A cosa serve

Con i listini dei fornitori in archivio sai chi vende a meno e gli ordini si compilano con il prezzo giusto. Il listino può contenere anche prodotti che non hai ancora in archivio.

Esempio: BIANCHI SPA ti manda il listino in un foglio. Lo salvi in formato CSV, lo importi e vedi quali prodotti corrispondono ai tuoi articoli.

## Prima di cominciare

- Il [fornitore](fornitori.md).

## La schermata

![Gestione Listini Fornitori: la schermata](../assets/img/archivi/listini-fornitori.png)

In alto scegli il **Fornitore**; sotto compaiono le sue righe. Il colore giallo segnala le righe in cui l'articolo è stato riconosciuto solo per somiglianza, dal codice del fornitore: controllale e conferma il collegamento.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Solo Articoli esistenti in archivio** | Nasconde le righe senza un tuo articolo. |
| **Cod. Fornitore** | Il codice che usa il fornitore. Obbligatorio, non si cambia su una riga salvata. |
| **Cod. Articolo** | Il tuo articolo collegato. |
| **Barcode**, **Descrizione** | La descrizione è quella del tuo articolo, se è riconosciuto; altrimenti quella del fornitore. |
| **Prezzo**, **Sc.1** … **Sc.7**, **Netto** | Prezzo, sconti in cascata e risultato, calcolato dal programma. |
| **Pz/Conf.** | I pezzi per confezione. |

### File da importare

Un file .csv con i nomi delle colonne nella prima riga; l'ordine delle colonne è libero.

| Colonna | Contenuto |
|---|---|
| CODICE, BARCODE | Devono esserci sempre. |
| DESCRIZIONE | Serve su ogni riga: quelle senza codice, codice a barre o descrizione si saltano. |
| PREZZO, SCO1 … SCO7 | Prezzo e sconti. |
| PEZZICONF | Pezzi per confezione. |
| MARCHIO, GRUPPO, SOTTOG | Il nome. Se non esiste viene creato. |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Modifica** ++f2++ | Apre la riga selezionata. |
| **Nuovo** ++f3++ | Aggiunge una riga. |
| **Elimina** ++f6++ | Cancella l'**intero listino** del fornitore. Per una sola riga, aprila e premi **Elimina** nella finestra. |
| **Stampa** ++f7++ | Stampa il listino, nell'ordine della griglia. |
| **Importa** ++f8++ | Carica il listino da un file. |
| **Articolo** | Apre l'articolo della riga; se la riga non ne ha uno, lo fa scegliere e lo collega. |

## Come si fa

### Importare il listino di un fornitore

1. Salva il foglio del fornitore in formato CSV, con i nomi delle colonne indicati sopra.
2. Scegli il **Fornitore**.
3. Premi **Importa** e scegli il file.
4. Conferma con **Importa**: il riepilogo dice quante righe sono state inserite, aggiornate, saltate e scartate. Sotto trovi il motivo delle prime venti segnalazioni.

### Collegare una riga a un tuo articolo

1. Clicca una riga senza **Cod. Articolo**.
2. Premi **Articolo** e scegli il tuo articolo: compare *Articolo agganciato*.

### Aggiungere una riga a mano

1. Premi **Nuovo**.
2. Scrivi **Cod. Fornitore** e **Descrizione**, e scegli l'articolo se c'è.
3. Scrivi prezzo e sconti.
4. Premi **Salva**: la riga compare nell'elenco.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Fornitore non trovato.* | Il codice non esiste. | Usa la lente. |
| *Questo fornitore non ha un listino.* | Non ci sono righe. | Importalo o aggiungile. |
| *Nessuna riga con un articolo in archivio.* | La spunta nasconde tutto. | Spegni **Solo Articoli esistenti in archivio**. |
| *Colonna CODICE non trovata nel documento* | Manca il nome della colonna. | Correggi la prima riga del file. |
| *Colonna BARCODE non trovata nel documento* | Come sopra. | Aggiungi la colonna. |
| *Il file non ha righe da importare* | C'è solo l'intestazione. | Controlla il file. |
| *Indichi il codice con cui il fornitore chiama l’articolo.* | Manca **Cod. Fornitore**. | Scrivilo. |
| *Indichi la descrizione.* | Manca la descrizione. | Scrivila. |
| *Eliminare la riga &lt;codice&gt; dal listino?* | Stai togliendo una riga. | Conferma. |
| *Confermi la cancellazione dell’intero listino del fornitore &lt;fornitore&gt;?* | Hai premuto **Elimina** nell'elenco. | **Cancella** solo se vuoi togliere tutte le righe. |
| *Vuoi interrompere la cancellazione?* | Seconda domanda, al contrario della prima. | **Interrompi** per non cancellare, **Continua** per cancellare. |
| *Il suo profilo non ha il permesso di cancellare i listini.* | Ti manca il permesso. | Chiedi all'amministratore. |

## Note

- L'importazione non legge direttamente i file di Excel: vanno salvati come CSV.
- Dai codici a barre si riconoscono i tuoi articoli e si completano marchio, gruppo, sottogruppo e pezzi per confezione, solo se erano vuoti.
- Codice e codice a barre si tagliano a 15 caratteri.
- Le righe del listino che il file non contiene restano: per ripartire da zero cancella prima il listino.

## Vedi anche

- [Fornitori](fornitori.md)
- [Analisi Fornitore](analisi-fornitore.md)
- [Prezzi e fornitori dell'articolo](articolo-prezzi.md)
