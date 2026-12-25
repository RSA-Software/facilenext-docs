---
title: Articoli
description: "L'elenco degli articoli: ricerca, inserimento, duplicazione ed eliminazione."
percorso: Archivi ▸ Articoli ▸ Gestione Articoli
pagina: ArticoliView.vue
---

# Articoli

Elenca tutto quello che compri, vendi o tieni in magazzino, compresi i servizi.

!!! info "In sintesi"

    - **Dove si trova:** Archivi ▸ Articoli ▸ Gestione Articoli
    - **Quando si usa:** per cercare un articolo, aprirne la scheda o crearne uno nuovo

---

## A cosa serve

L'articolo è la voce che metti nelle righe di documenti, ordini e movimenti. Da qui lo cerchi, lo apri, lo crei o lo copi da uno simile.

Esempio: vendi una vite in dieci misure. Crei la prima, con aliquota, conto e listini, poi la duplichi nove volte cambiando solo codice e descrizione.

## Prima di cominciare

- Le [aliquote IVA](aliquote-iva.md) e il [piano dei conti](piano-dei-conti.md): aliquota e conto sono obbligatori su ogni articolo.
- Gruppi, marchi, reparti e unità di misura, se li usi: vedi [Tabelle di magazzino](tabelle-magazzino.md).

## La schermata

![Articoli: la schermata](../assets/img/archivi/articoli.png)

L'elenco occupa tutta la finestra. Clicca due volte una riga per aprire la [scheda dell'articolo](articolo-scheda.md).

La ricerca lavora su codice, descrizione e codice del fornitore. Gli articoli in grigio sono segnati come eliminati.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Codice** | Il codice dell'articolo, con la foto accanto se c'è. |
| **Descrizione** | La descrizione. |
| **Cod. Art. Forn.** | Il codice con cui lo chiama il fornitore. |
| **Gruppo**, **Fornitore** | Il gruppo e il fornitore abituale. |
| **Marchio**, **Cat. Merceologica** | Si vedono solo sugli schermi larghi. |

### Finestra Duplica Articolo

| Elemento | Descrizione |
|---|---|
| **Articolo da duplicare** | L'articolo selezionato nell'elenco. |
| **Nuovo articolo** | Il **Codice**, al massimo 15 caratteri senza spazi, e le due righe di descrizione. |

### Finestra di ricerca degli articoli

È la finestra che si apre con la lente in tutte le schermate. Mostra anche **Esistenza**, **Disponibilità**, **Listino** e **Ubicazione** del deposito indicato nel titolo. In **Codice** puoi scrivere anche un codice a barre; in **Descrizione** bastano alcune parole.

## Pulsanti e comandi

I comandi comuni a tutti gli elenchi sono descritti in [Finestra di lavoro](../introduzione/finestra-di-lavoro.md).

| Comando | Effetto |
|---|---|
| **Duplica** | Crea un articolo nuovo copiando quello selezionato. |
| **Stampa** | Apre le [stampe degli articoli](articoli-stampe.md). |
| **Elimina** | Segna l'articolo selezionato come eliminato; se lo è già, lo cancella del tutto. |

## Come si fa

### Creare un articolo

1. Premi **Aggiungi**.
2. Compila almeno **Codice**, **Descrizione Articolo**, **Codice Conto** e **Codice IVA**.
3. Premi **Salva**: nel menu laterale compaiono le altre sezioni della scheda.

### Duplicare un articolo

1. Clicca l'articolo da copiare.
2. Premi **Duplica**.
3. Scrivi **Codice** e **Descrizione** del nuovo articolo.
4. Premi **Duplica** ++f2++.
5. Premi **Apri** per completare la scheda, oppure **Chiudi** per restare nell'elenco.

Si copiano anagrafica e listini. Date, prezzi e sconti d'acquisto ripartono da zero.

### Eliminare un articolo

1. Clicca l'articolo, premi **Elimina** e conferma: la riga diventa grigia.
2. Per cancellarlo del tutto, selezionalo di nuovo, premi **Elimina** e conferma: la riga sparisce dall'elenco.

Per recuperare un articolo in grigio usa **Ripristino Record Eliminato** nella sua [scheda](articolo-scheda.md).

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Vuoi eliminare l'articolo? Resta in elenco, in grigio, e puoi recuperarlo dalla sua scheda.* | Hai premuto **Elimina** su un articolo attivo. | Conferma: potrai recuperarlo. |
| *L'articolo è già eliminato: vuoi cancellarlo definitivamente? L'operazione non si può annullare.* | Hai premuto **Elimina** su un articolo in grigio. | Conferma solo se non serve più. |
| *L'articolo è già stato eliminato: premi di nuovo Elimina per cancellarlo definitivamente.* | Un collega lo ha eliminato mentre rispondevi. | Se vuoi cancellarlo del tutto, ripeti **Elimina**. |
| *L'articolo è stato recuperato: non è più segnato come eliminato e non è stato cancellato.* | Un collega lo ha recuperato mentre rispondevi. | Chiedigli se serve ancora. |
| *Non è possibile eliminare il record.* | L'articolo in grigio è usato in movimenti o documenti. | Lascialo segnato come eliminato. |
| *Il tuo profilo non può inserire articoli.* | Ti manca il permesso. | Chiedi all'amministratore: vedi [Permessi](../utenti/permessi.md). |
| *Seleziona nella griglia l'articolo da duplicare.* | Nessuna riga è selezionata. | Clicca una riga e riprova. |
| *Scrivi il codice del nuovo articolo.* | Il codice è vuoto. | Scrivilo. |
| *Il codice non può contenere spazi.* | C'è uno spazio nel codice. | Toglilo, o usa il trattino. |
| *Il codice non può contenere il carattere &lt;carattere&gt;* | Il codice ha uno fra `/ . ? _ % *` o una barra rovesciata. | Togli il carattere. |
| *Il nuovo codice è uguale a quello di partenza.* | Non hai cambiato il codice. | Scrivine un altro. |
| *Scrivi la descrizione del nuovo articolo.* | La descrizione è vuota. | Scrivila. |
| *L'articolo &lt;codice&gt; esiste già.* | Il codice è occupato. | Scegline un altro. |

## Note

!!! warning "Il secondo Elimina è definitivo"

    Su un articolo in grigio **Elimina** lo cancella dall'archivio e non si torna indietro. Vale lo stesso nella [scheda](articolo-scheda.md).

Nel codice di un articolo non puoi usare `/ . ? _ % *` né la barra rovesciata.

## Vedi anche

- [Scheda dell'articolo](articolo-scheda.md)
- [Modifica da griglia](articoli-modifica-griglia.md)
- [Cancellazione articoli](articoli-cancellazione.md)
- [Il primo articolo](../come-si-fa/primo-articolo.md)
