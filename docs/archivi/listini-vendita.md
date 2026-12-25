---
title: Gestione Listini di Vendita
description: "Vedere e cambiare i prezzi di vendita, con tre listini a confronto e l'importazione da foglio."
percorso: Archivi ▸ Listini Vendita ▸ Gestione Listini
pagina: GestioneListiniView.vue
---

# Gestione Listini di Vendita

Mostra gli articoli con costo, prezzo, ricarico e margine su tre listini affiancati.

!!! info "In sintesi"

    - **Dove si trova:** Archivi ▸ Listini Vendita ▸ Gestione Listini
    - **Quando si usa:** per controllare e ritoccare i prezzi articolo per articolo

---

## A cosa serve

Un listino è un insieme di prezzi: puoi averne uno per il pubblico, uno per i rivenditori, uno per l'ingrosso. Al [cliente](clienti.md) si assegna il suo e nei documenti il prezzo arriva da solo.

Esempio: carichi gli articoli di un fornitore, guardi il margine sul primo listino e correggi quelli troppo bassi.

Per cambiare molti prezzi con una percentuale usa [Varia Listini](varia-listini.md).

## Prima di cominciare

- Almeno un listino nella [Tabella Listini](tabella-listini.md).
- Il permesso sui listini: senza, la schermata si consulta soltanto.

## La schermata

![Gestione Listini di Vendita: la schermata](../assets/img/archivi/listini-vendita.png)

La schermata si apre sul filtro, che poi si riapre con l'imbuto. Il riquadro **Listini affiancati** dice quali tre listini vedere: parte da 1, 2 e 3. Sotto c'è la griglia, che carica al massimo 2000 articoli.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **1° Listino**, **2° Listino**, **3° Listino** | I tre listini da mostrare. |
| Filtri sugli articoli | Codice, descrizione, gruppo, sottogruppo e classificazione. |
| **Pubblicati sul web** | **TUTTI**, **SOLO PUBBLICATI** o **SOLO NON PUBBLICATI**. |
| **Solo con esistenza maggiore di** | Tiene gli articoli con più pezzi di quelli indicati nel **Deposito** scelto. |
| **Somma Esistenza Depositi** | Considera tutti i depositi insieme. |
| **Mostra i sette sconti** | Aggiunge le colonne degli sconti. |
| **Ult. Prezzo Acq.** | L'ultimo costo. |
| **Prezzo**, **Netto** | Il prezzo e quello che resta dopo gli sconti. |
| **%Ric** | Il ricarico: guadagno in percentuale sul costo. |
| **%Mar** | Il margine: guadagno in percentuale sul prezzo di vendita. |
| **Provv.** | La provvigione dell'agente. |
| Righe in rosso | Articoli fuori assortimento. |

### Importazione da foglio

La prima riga deve contenere i nomi delle colonne.

| Colonna | Contenuto |
|---|---|
| CODICE | Il codice dell'articolo. Obbligatoria. |
| COD_LIS | Il listino della riga. |
| PREZZO, SCONTO1 … SCONTO7 | Prezzo e sconti. |
| MINRIORD, SCORTAMIN | Quantità minima di riordino e scorta minima. |
| DATA | La decorrenza, scritta gg/mm/aaaa. Se è futura si registra una variazione in attesa. |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| Imbuto ++f2++ | Apre o chiude il filtro. |
| **Carica** | Cerca gli articoli. |
| **Azzera filtro** | Svuota i criteri. |
| **Tutti Listini** ++f3++ | Apre [Ricarico Articoli](articolo-prezzi.md) sul primo articolo selezionato. |
| **Listino** ++f4++ | Apre il prezzo dell'articolo su un listino. Vale anche il doppio clic sulla colonna del listino. |
| **Apri scheda** | Apre la scheda dell'articolo. |
| **Esporta Excel** ++f5++ | Salva la griglia in un foglio. |
| **Importa** ++f6++ | Apre l'importazione. **Scarica modello** dà un file .csv già pronto da compilare. |

## Come si fa

### Cambiare un prezzo

1. Imposta il filtro e premi **Carica**.
2. Clicca due volte il prezzo da cambiare.
3. Scrivi il prezzo nella riga **Nuovo** e premi **Salva**: la riga si aggiorna.

### Aggiornare i prezzi da un foglio

1. Premi **Importa**, poi **Scarica modello**.
2. Compila il foglio.
3. Incolla le righe, intestazione compresa, oppure scegli il file .csv, .txt o .tsv.
4. Premi **Importa** e conferma: un messaggio riassume che cosa è stato aggiornato.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Nessun articolo soddisfa il filtro.* | Il filtro è troppo stretto. | Allargalo. |
| *Il filtro seleziona più di &lt;numero&gt; articoli: sono stati caricati i primi &lt;numero&gt;, restringa la selezione.* | Il limite è 2000. | Restringi il filtro. |
| *Non è definito nessun listino di vendita in tabella.* | Non hai ancora creato listini. | Creane uno in [Tabella Listini](tabella-listini.md). |
| *Listino inesistente.* | Il codice non esiste. | Usa la lente. |
| *Il suo profilo non ha il permesso di modificare i listini.* | Ti manca il permesso. | Chiedi all'amministratore. |
| *Il foglio è vuoto.* | Non hai incollato niente. | Incolla righe e intestazione. |
| *Formato foglio non valido: manca la colonna CODICE nell'intestazione.* | Manca il nome della colonna. | Aggiungi l'intestazione, o parti dal modello. |
| *Nessuna riga da importare sotto l'intestazione.* | C'è solo l'intestazione. | Aggiungi le righe. |
| *Non è stato scritto nulla.* | Nessun valore era diverso. | Niente. |
| *Righe rifiutate* | Alcune righe non sono valide. | Leggi il motivo accanto a ciascuna. |

## Note

!!! warning "Rendi non ordinabili gli assenti dal foglio"

    Con questa spunta, gli articoli in griglia che il foglio non nomina diventano **Non più Ordinabili** e la loro descrizione prende davanti il segno `^`. Accendila solo se il foglio è l'elenco completo del fornitore e la griglia contiene solo i suoi articoli.

## Vedi anche

- [Prezzi e fornitori dell'articolo](articolo-prezzi.md)
- [Varia Listini](varia-listini.md)
- [Conferma Listini](conferma-listini.md)
- [Copia Listini](copia-listini.md)
