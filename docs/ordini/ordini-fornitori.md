---
title: Ordini fornitori
description: "Registrare gli ordini ai fornitori, controllare la merce in arrivo e stampare i riepiloghi."
percorso: Ordini ▸ Ordini Fornitori
pagina: GestioneOrdiniFornitoriView.vue
---

# Ordini fornitori

Qui registri la merce che ordini ai fornitori e controlli che cosa deve ancora arrivare.

!!! info "In sintesi"

    - **Dove si trova:** Ordini ▸ Ordini Fornitori.
    - **Quando si usa:** per riordinare la merce e per sollecitare le consegne in ritardo.

---

## A cosa serve

L'ordine dice al fornitore che cosa vuoi e a te che cosa aspettarti. Quando la merce arriva, il carico si fa partendo dall'ordine e il programma tiene il conto di quello che manca.

## Prima di cominciare

- Il fornitore nei [Fornitori](../archivi/fornitori.md) e gli [Articoli](../archivi/articoli.md).
- I [Listini fornitori](../archivi/listini-fornitori.md), se vuoi i prezzi proposti.

## La schermata

![Ordini fornitori: la schermata](../assets/img/ordini/ordini-fornitori.png)

**Gestione Ordini - Fornitori** è fatta come quella degli [ordini clienti](ordini-clienti.md): stati in alto, elenco, totali in fondo. Il doppio clic apre la [scheda del documento](../vendite/documento.md).

**Ordini in Ricezione** mostra invece solo gli ordini non ancora arrivati del tutto, di qualunque anno. Il colore della riga segue la legenda: **Salvato, mai stampato**, **Salvato e stampato**, **Stampato, in attesa di merce**, **Parzialmente ricevuto**.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Fornitore**, **Rag. Sociale** | A chi hai ordinato. |
| **Commessa** | Il lavoro per cui hai ordinato la merce. |
| **Stato** | **SALVATO**, **STAMPATO**, **ANNULLATO**, **RICEVUTO**, **PARZ. RICEVUTO**. |
| **Arrivo** | In **Ordini in Ricezione**, la data prevista. |
| **Totale** | In **Ordini in Ricezione** resta a zero finché l'ordine è solo salvato. |
| **Totale ordinato** | La somma degli ordini in elenco. |

## Pulsanti e comandi

### Comandi di Gestione Ordini Fornitori

| Comando | Effetto |
|---|---|
| **Nuovo**, **Modifica**, **Duplica**, **Elimina** | Lavorano sull'ordine, come per i clienti. |
| **Stampa** | Stampa l'ordine, con o senza importi. La stampa lo conferma. |
| **Email** | Invia al fornitore l'ordine già stampato. |
| **Mod. Fornitore** | Apre la scheda del fornitore. |
| **Esp. Excel** | Esporta l'elenco. |

### Comandi degli Ordini in Ricezione

| Comando | Effetto |
|---|---|
| **Apri** | Apre l'ordine; anche con il doppio clic. |
| **Stampa** | Stampa l'ordine selezionato, con o senza importi. |
| **Ricarica** | Toglie il filtro sul fornitore e rilegge l'elenco. |

## Come si fa

### Inserire un ordine

1. Apri **Ordini ▸ Ordini Fornitori ▸ Gestione Ordini Fornitori** e premi **Nuovo**.
2. Compila il documento come spiegato nella [scheda del documento](../vendite/documento.md) e salva.
3. Premi **Stampa**: l'ordine diventa **STAMPATO** e la merce risulta in arrivo.
4. Premi **Email** per mandarlo al fornitore.

### Ordini in Ricezione

1. Apri **Ordini ▸ Ordini Fornitori ▸ Ordini in Ricezione**.
2. Scegli il fornitore per vedere solo i suoi ordini.
3. Confronta la colonna **Arrivo** con la data di oggi: gli ordini scaduti sono da sollecitare.

Quando la merce arriva, registrala da [Carico da ordini](../magazzino/carico-ordini.md): è il carico che porta l'ordine a **PARZ. RICEVUTO** o **RICEVUTO**.

### Cancellazione Ordini Ricevuti

1. Apri **Ordini ▸ Ordini Fornitori ▸ Cancellazione Ordini Ricevuti**: l'elenco mostra tutti gli ordini ricevuti.
2. Premi **Cancella Ordini Ricevuti**.
3. Conferma le due domande; la seconda si conferma con **Cancella definitivamente**.

!!! warning "Non si torna indietro"

    Vengono tolti dall'archivio tutti gli ordini in elenco, con le loro righe. Quelli ricevuti in parte restano.

### Stampe Ordini Fornitori

1. Apri **Ordini ▸ Ordini Fornitori ▸ Stampe**.
2. Scegli la stampa e compila i campi; un codice vuoto non filtra.
3. Premi **Stampa**: si apre il PDF.

| Stampa | Che cosa contiene |
|---|---|
| **Stampa Riepilogo** | Un ordine per riga. Gli annullati restano fuori. |
| **Stampa Riepilogo con Dettaglio Articoli e Commesse** | Come sopra, con gli articoli e le commesse. |
| **Stampa Ordini per Fornitore** | Gli ordini divisi per fornitore. |
| **Stampa Ordini per Articolo** | Quanto è in ordine di ogni articolo. |

**Includi Ordini Totalmente Ricevuti** aggiunge quelli conclusi.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *E' necessario selezionare una riga!* | Nessun ordine selezionato. | Clicca su un ordine. |
| *Non ci sono ordini in ricezione.* | Non aspetti merce. | Niente da fare. |
| *Questo fornitore non ha ordini da ricevere.* | Il filtro esclude tutto. | Premi **Ricarica**. |
| *Non ci sono ordini ricevuti da cancellare.* | Nessun ordine concluso. | Niente da fare. |
| *Non ci sono ordini a fornitore in archivio per l'anno &lt;anno&gt;: la stampa uscirebbe vuota.* | Nessun ordine nell'esercizio. | Controlla in quale esercizio lavori. |

## Note

Nessuna nota.

## Vedi anche

- [Generazione ordini](generazione-ordini.md)
- [Richieste d'offerta](richieste-offerta.md)
- [Carico da ordini](../magazzino/carico-ordini.md)
- [Fornitori](../archivi/fornitori.md)
