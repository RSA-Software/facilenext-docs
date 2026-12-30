---
title: Stampe Contabili
description: "Intestazione fogli, brogliaccio, libro mastro e giornale, registri IVA, bilancio di verifica, elenchi IVA."
percorso: "Contabilità ▸ Stampe Contabili"
pagina: StampeContabili.vue
---

# Stampe Contabili

Un'unica schermata per tutte le stampe della contabilità: scegli la stampa a sinistra e imposta i filtri a destra.

!!! info "In sintesi"

    - **Dove si trova:** Contabilità ▸ Stampe Contabili.
    - **Quando si usa:** per i controlli periodici e per le stampe definitive.

---

## A cosa serve

Per esempio, a fine mese controlli il **Brogliaccio Movimenti**, poi stampi il **Registro Acquisti** e il **Registro Corrispettivi** del mese e, a fine anno, il **Bilancio di Verifica**.

## Prima di cominciare

- Le registrazioni in [Prima nota](prima-nota.md).
- Per i registri IVA, se serve, la [Rinumerazione protocolli](rinumerazione-protocolli.md).

## La schermata

![Stampe Contabili: la schermata](../assets/img/contabilita/stampe-contabili.png)

A sinistra **Quale stampa**, con la casella **Cerca una stampa…** e le voci raggruppate; a destra i filtri della stampa scelta; in basso la spiegazione di cosa esce.

## Campi e indicatori

| Stampa | Cosa imposti |
|---|---|
| **Intestazione Fogli** | **Anno**, **Foglio Iniziale**, **Fogli da Numerare**; righe della ditta, **Intestazione**, **Partita IVA**, **Codice Fiscale**. |
| **Brogliaccio Movimenti** | **Da Num. Reg.** / **A Num. Reg.**, **Da Data Reg.** / **A Data Reg.**, **Sezione**, **Causale**, **Registro**, **Ordinamento** (numero o data), **Stato** (tutti, esportati, non esportati, verificati, da verificare). |
| **Libro Mastro** | Intervallo di mastro, conto e sottoconto, periodo, **Sezione**, **Stampa Intestazione**. |
| **Libro Giornale** | Periodo, numeri, **Pagina Iniziale**, **Rigo Iniziale**, riporto **D A R E** e **A V E R E**, **Sezione** (anche più di una), opzioni e aggiornamenti. |
| Registri IVA: **Acquisti**, **Fatture Emesse**, **Corrispettivi**, **Fatture in Sospensione**, **Acquisti CEE**, **Fatture Emesse CEE** | **Mese** o **Trimestre**, **Sezione**, periodo, **Pagina Iniziale**, **Stampa Riferimento Interno**, **Stampa Intestazione**, **Stampa Compatta**, aggiornamenti. |
| **Bilancio di Verifica** | **Data Inizio Calcolo**, **Data Fine Calcolo**, **Data Stampa Bilancio**, **Mastri - Analitica**, **Dettaglio Clienti/Fornitori**, **Formato Stampa** (normale o sezioni contrapposte), **Sezione**. |
| **Elenco IVA Clienti** / **Fornitori** | **Da Cliente** / **A Cliente** (o fornitore), **Filtro Descrizione**, **Città** (clienti), filtri anagrafici, **Stampa in ordine alfabetico**. |

Le caselle **Aggiorna Progressivo Pagine**, **Aggiorna Data Stampa Bollato**, **Aggiorna Progressivo Righi** e **Aggiorna Totali Libro Giornale** scrivono i progressivi sulla ditta a stampa fatta.

Se il tuo utente è legato a una sezione, **Sezione** è già compilata e bloccata: stampe ed Excel riportano solo quella. Gli elenchi IVA non hanno questo limite.

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Aggiorna** | Rilegge estremi e progressivi. |
| **Azzera** | Riporta i campi ai valori di partenza. |
| **Stampa** | Compone la stampa. |
| **Esp. Excel** | Esporta i dati con gli stessi filtri (non per **Intestazione Fogli**). |

## Come si fa

### Stampare un registro IVA

1. Scegli il registro a sinistra.
2. Scegli **Mese** o **Trimestre** e la **Sezione**.
3. Controlla **Pagina Iniziale**.
4. Spunta gli aggiornamenti **solo** per la stampa definitiva.
5. Premi **Stampa**.

### Stampare il libro giornale

1. Scegli **Libro Giornale**.
2. Controlla periodo, **Pagina Iniziale**, **Rigo Iniziale** e riporto.
3. Per la stampa definitiva spunta gli aggiornamenti che ti servono.
4. Premi **Stampa**.
5. Se hai chiesto di aggiornare righi o totali, compare **Aggiornamento Progressivi**: inserisci **Rigo**, **Dare** e **Avere** letti dall'ultima pagina stampata e premi **Aggiorna**.

### Preparare il bilancio di verifica

1. Scegli **Bilancio di Verifica** e controlla le date e le opzioni.
2. Premi **Stampa**: compare **Elaborazione avviata**; il calcolo prosegue mentre lavori.
3. Scegli **Chiudi la scheda** o **Resta qui**. Finché è in corso, **Stampa** resta spento.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Indichi l’anno.* / *Indichi il foglio iniziale.* / *Indichi quanti fogli numerare.* | Intestazione Fogli incompleta. | Compila il campo. |
| *Il numero finale non può essere minore di quello iniziale.* | Numeri invertiti. | Correggili. |
| *Indichi la data iniziale.* / *La data finale non può essere minore di quella iniziale.* | Periodo errato. | Correggi le date. |
| *Intervallo di mastri non valido.* (o *di conti*, *di sottoconti*) | Libro Mastro con intervallo invertito. | Correggi i codici. |
| *Data esterna all’esercizio corrente!* | Libro Mastro fuori dall'anno. | Usa date dell'esercizio. |
| *Periodo non valido.* / *Indichi la pagina iniziale.* / *Indichi il rigo iniziale.* | Dato mancante. | Compilalo. |
| *Il codice finale non può essere minore di quello iniziale.* | Elenco IVA con intervallo invertito. | Correggi i codici. |

## Note

!!! warning

    Usa le caselle di aggiornamento solo sulla stampa definitiva: cambiano i progressivi della ditta.

Il saldo del **Libro Mastro** parte sempre dal 1° gennaio dell'esercizio. Gli elenchi IVA non comprendono le anagrafiche escluse dagli elenchi IVA.

## Vedi anche

- [Liquidazione IVA](liquidazione-iva.md)
- [Rapporti contabili](rapporti-contabili.md)
