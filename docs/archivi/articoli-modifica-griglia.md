---
title: Modifica Articoli da Griglia
description: "Cambiare i dati di molti articoli in una tabella, anche partendo da un elenco di codici."
percorso: Archivi ▸ Articoli ▸ Modifica da Griglia
pagina: ModificaGriglia.vue
---

# Modifica Articoli da Griglia

Mostra gli articoli scelti in una griglia e ne cambia i dati cella per cella.

!!! info "In sintesi"

    - **Dove si trova:** Archivi ▸ Articoli ▸ Modifica da Griglia
    - **Quando si usa:** per correggere lo stesso dato su molti articoli

---

## A cosa serve

Evita di aprire una scheda alla volta. Scegli gli articoli, scrivi nelle celle, controlli e salvi tutto insieme.

Esempio: hai ricevuto da un fornitore l'elenco dei prodotti che non farà più. Incolli i codici, accendi **Non più ord.** sulle righe e premi **Salva modifiche**.

## Prima di cominciare

- Gli [articoli](articoli.md) da modificare.
- Il permesso di modificare gli articoli: senza, la griglia si consulta soltanto.

## La schermata

![Modifica Articoli da Griglia: la schermata](../assets/img/archivi/articoli-modifica-griglia.png)

In testata ci sono **Deposito** e **Listino**: decidono quali esistenze, ubicazioni e prezzi si vedono. Accanto, **Cerca nella griglia** e i contatori degli articoli in griglia, selezionati e da salvare.

I pannelli **Selezione** e **Importa** si aprono con i loro comandi. Sotto c'è la griglia, che contiene al massimo 2000 articoli.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| Colonne modificabili | **Descrizione**, **Descrizione 2**, **Ubicazione**, aliquota, unità di misura, reparto, categoria, marchio, stagione, fornitore, gruppo mix, tabelle della ditta, **Cod. Fornitore**, **Gruppo**, **Sottogruppo**, **Fuori Ass.**, **Non più ord.** |
| **Codice**, **Esistenza**, **Prezzo Listino** | Si leggono soltanto. |
| Righe grigie | Articoli segnati come eliminati. |
| **Solo Articoli con Esistenza Positiva** | Nel pannello **Selezione**: esclude gli articoli a zero. |
| **Includi Fuori Assortimento** | Nel pannello **Selezione**: carica anche gli articoli fuori assortimento. |
| **Codici articolo** | Nel pannello **Importa**: incolla qui una colonna di codici, uno per riga. |
| **Oppure da file** | Un file .csv o .txt: si legge la prima colonna. |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Selezione** ++f5++ | Apre i filtri. **Carica in griglia** li applica, **Azzera** li svuota. |
| **Aggiungi** | Cerca uno o più articoli e li aggiunge. |
| **Importa codici** | Apre il pannello per incollare o caricare un elenco. |
| **Pulisci** ++f6++ | Svuota la griglia. L'archivio non cambia. |
| **Salva modifiche** | Scrive in archivio tutte le modifiche. |
| **Annulla modifiche** | Rilegge i valori e scarta le modifiche non salvate. |
| **Apri scheda** ++f2++ | Apre la [scheda](articolo-scheda.md) dell'articolo selezionato. |
| **Listini** ++f8++ | Apre la finestra del prezzo sul listino indicato in testata. |
| **Togli dalla griglia** | Toglie le righe selezionate dalla griglia, non dall'archivio. |
| **Esporta Excel** | Salva la griglia in un foglio. |

## Come si fa

### Modificare un gruppo di articoli

1. Premi **Selezione** e imposta i filtri.
2. Premi **Carica in griglia**.
3. Clicca due volte una cella e scrivi. Dove c'è un archivio collegato, come marchio o fornitore, si apre la ricerca; ++delete++ svuota il campo.
4. Premi **Salva modifiche**: un messaggio dice quanti articoli sono stati salvati.

### Partire da un elenco di codici

1. Premi **Importa codici**.
2. Incolla la colonna dei codici, o scegli il file.
3. Premi **Aggiungi in griglia**: gli articoli trovati compaiono in elenco.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Nessun articolo soddisfa il filtro.* | I filtri sono troppo stretti. | Allargali. |
| *Il filtro seleziona più di &lt;numero&gt; articoli: sono stati caricati i primi &lt;numero&gt;, restringa la selezione.* | Il limite è 2000. | Lavora a gruppi. |
| *La descrizione non può essere vuota.* | Hai svuotato la descrizione. | Riscrivila. |
| *Salvati &lt;numero&gt; articoli; &lt;numero&gt; restano da salvare.* | Il salvataggio si è fermato su un articolo. | Leggi l'errore, correggi e salva di nuovo. |
| *Aggiunti &lt;numero&gt; articoli su &lt;numero&gt; codici letti: gli altri non esistono in anagrafica.* | Alcuni codici sono sconosciuti. | Controlla l'elenco. |
| *Non è stato riconosciuto nessun codice articolo.* | Il testo incollato non contiene codici. | Incolla solo la colonna dei codici. |
| *Ci sono &lt;numero&gt; articoli modificati e non ancora salvati. Vuole proseguire perdendo le modifiche?* | Stai per svuotare o ricaricare la griglia. | **Annulla** per tornare a salvare. |
| *Le ubicazioni scritte valgono per il deposito &lt;numero&gt; e non sono ancora salvate. Salvare le modifiche e poi cambiare deposito?* | Hai cambiato **Deposito** con ubicazioni ancora da salvare. | **Salva e cambia** le registra sul deposito giusto; **Annulla** torna al deposito di prima. |
| *Il suo profilo non ha il permesso di modificare gli articoli: la griglia è in sola lettura.* | Ti manca il permesso. | Chiedi all'amministratore. |

## Note

- I testi si registrano in maiuscolo.

## Vedi anche

- [Articoli](articoli.md)
- [Aggiornamento ubicazione](articoli-ubicazione.md)
- [Gestione Listini](listini-vendita.md)
