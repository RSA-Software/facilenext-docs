---
title: Stampe fornitori
description: "Elenco ed etichette, schede contabili, saldi ed elenco IVA dei fornitori."
percorso: Archivi ▸ Fornitori
pagina: StampaFornitori.vue
---

# Stampe fornitori

Quattro stampe sui fornitori: l'elenco anagrafico e tre stampe contabili.

!!! info "In sintesi"

    - **Dove si trova:** Archivi ▸ Fornitori, voci **Stampa Fornitori**, **Stampa Scheda Fornitori**, **Stampa Saldi**, **Elenco Iva Fornitori**
    - **Quando si usa:** per avere in PDF i dati di più fornitori insieme

---

## Come funzionano

1. Scegli la stampa dal menu.
2. Limita i fornitori con i filtri: dove leggi **TUTTI** o **TUTTE** non c'è nessun limite.
3. Premi **Stampa**. Il documento si apre in PDF.

!!! warning "Il filtro senza asterisco cerca il testo esatto"

    Nei filtri su descrizione e città scrivi `*ROSSI*` per trovare chi **contiene** ROSSI e `ROSSI*` per chi comincia così. Scrivendo solo `ROSSI` trovi unicamente chi si chiama ROSSI e basta. Il punto interrogativo sta per un carattere qualsiasi. Lo ricorda anche la scritta sotto il campo.

![Stampe fornitori: la schermata](../assets/img/archivi/stampe-fornitori.png)

## Stampa Fornitori

| Elemento | Descrizione |
|---|---|
| **Formato** | **Elenco Fornitori**, **Etichette Fornitori** o **Richiesta Dati Fiscali** (la lettera con cui chiedi la conferma dei dati). |
| **Ordinamento** | Codice o Descrizione. |
| **Codice da**, **Codice a**, **Filtro Descrizione** | Quali fornitori. |
| **Tipo Fornitore** | *Tutti*, oppure un tipo solo: *GENERICO*, *MATERIE* o *SERVIZI*. |
| **Tabelle Collegate** | **Banca**, **Trasportatore**, **Pagamento**, **Categoria Economica**. |

## Stampa Scheda Fornitori

Tutti i movimenti contabili del fornitore in un periodo, con il saldo riga per riga.

| Elemento | Descrizione |
|---|---|
| **Data Iniziale**, **Data Finale** | Il periodo. All'apertura sono la prima e l'ultima data registrate in contabilità. |
| **Calcola Saldo Iniziale** | Riporta il saldo maturato prima del periodo. |
| **Salto Pagina** | Una pagina nuova per ogni fornitore. |
| **Da Fornitore**, **A Fornitore** | All'apertura il primo e l'ultimo dell'archivio. |
| **Zona**, **Cat. Economica** | Filtri sull'anagrafica. |
| **Sezioni** | Le sezioni da comprendere (le suddivisioni dell'attività con numerazione propria). Nessuna spunta vuol dire tutte. Se il tuo utente è legato a una sezione, è già compilata e bloccata. |

**Esp. Excel** esporta gli stessi movimenti in un file Excel.

## Stampa Saldi

Quanto devi a ogni fornitore: una riga ciascuno.

| Elemento | Descrizione |
|---|---|
| **Da Fornitore**, **A Fornitore**, **Filtro** | Quali fornitori. |
| **Data Iniziale**, **Data Finale** | Il periodo. |
| **Saldi**, **Importo** | Tiene solo i saldi maggiori o minori dell'importo. Con **Tutti** l'importo è spento. |
| **Ordinamento** | Codice o alfabetico. |
| **Filtri Anagrafici** | **Banca**, **Vettore**, **Pagamento**, **Cat. Economica**. |

La stampa parte anche con ++f2++.

## Elenco Iva Fornitori

Il riepilogo di imponibili e imposta per fornitore nell'anno di lavoro, sulle sole registrazioni con causale IVA. I fornitori con **Escludi da Comunicazioni IVA** non entrano.

| Elemento | Descrizione |
|---|---|
| **Da Fornitore**, **A Fornitore**, **Filtro Descrizione** | Quali fornitori. |
| **Filtri Anagrafici** | **Banca**, **Trasportatore**, **Pagamento**, **Cat. Economica**. |
| **Stampa in ordine alfabetico** | Altrimenti l'ordine è per codice. |

**Aggiorna** rilegge il primo e l'ultimo codice, **Azzera** riporta i filtri ai valori di partenza, **Esp. Excel** esporta gli stessi dati.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Il fornitore finale non è valido.* | Nella scheda fornitori **A Fornitore** è vuoto o viene prima di **Da Fornitore**. | Correggi l'intervallo. |
| *Il fornitore finale precede quello iniziale.* | Lo stesso, nei saldi. | Correggi l'intervallo. |
| *Il codice finale non può essere minore di quello iniziale.* | Lo stesso, nell'elenco IVA. | Correggi l'intervallo. |
| *Indicare la data iniziale.* | Manca l'inizio del periodo. | Scrivi la data. |
| *La data finale precede quella iniziale.* | Le date sono scambiate. Nella scheda fornitori il testo è *La data finale è precedente alla data iniziale.* | Correggi il periodo. |
| *Nessun movimento da esportare con i filtri indicati.* | Nessuna scheda contabile nel periodo. | Allarga il periodo o i filtri. |
| *Nessun dato da esportare con i filtri indicati.* | Nessun fornitore nell'elenco IVA. | Allarga i filtri. |
| *Il report non ha prodotto alcun risultato.* | Nessun fornitore risponde ai filtri. | Allarga i filtri; in quelli di testo controlla l'asterisco. |

## Note

Se il tuo utente è legato a una sezione, **Stampa Saldi** e le stampe delle schede riportano solo quella.

La **Stampa Scheda Fornitori** è la stessa che trovi in Contabilità.

## Vedi anche

- [Gestione Fornitori](fornitori.md)
- [Stampe clienti](stampe-clienti.md)
- [Scheda fornitore contabile](../contabilita/scheda-fornitore.md)
