---
title: Stampe clienti
description: "Elenchi, etichette, schede contabili, saldi, elenco IVA, condizioni contrattuali e buoni sconto dei clienti."
percorso: Archivi ▸ Clienti
pagina: StampaClienti.vue
---

# Stampe clienti

Sei stampe che partono dall'archivio dei clienti: dagli elenchi e dalle etichette fino alla scheda contabile e ai buoni sconto.

!!! info "In sintesi"

    - **Dove si trova:** Archivi ▸ Clienti, voci **Stampa Clienti**, **Stampa Scheda Clienti**, **Stampa Saldi**, **Elenco Iva Clienti**, **Stampa Condizioni Contrattuali**, **Stampa Buoni Sconto**
    - **Quando si usa:** per avere su carta o in PDF i dati di più clienti insieme

---

## Come funzionano

1. Scegli la stampa dal menu.
2. Limita i clienti con i filtri. Un filtro vuoto, dove leggi **TUTTI** o **TUTTE**, non esclude nessuno.
3. Premi **Stampa**. Il documento si apre in PDF: da lì lo stampi o lo salvi.

I clienti si scelgono con un codice iniziale e uno finale. Nei campi collegati a una tabella puoi scrivere il codice oppure usare la lente.

!!! warning "Il filtro senza asterisco cerca il testo esatto"

    Nei filtri su descrizione e città scrivi `*ROSSI*` per trovare chi **contiene** ROSSI e `ROSSI*` per chi comincia così. Scrivendo solo `ROSSI` trovi unicamente chi si chiama ROSSI e basta. Il punto interrogativo sta per un carattere qualsiasi. Lo ricorda anche la scritta sotto il campo.

![Stampe clienti: la schermata](../assets/img/archivi/stampe-clienti.png)

## Stampa Clienti

L'elenco anagrafico, in nove formati.

| Elemento | Descrizione |
|---|---|
| **Formato** | **Elenco Clienti** (tre impaginazioni diverse), **Etichette Clienti**, **Destinazioni**, **Richiesta Dati Fiscali** (la lettera con cui chiedi al cliente di confermare i suoi dati), **Clienti con Bollini**, **Clienti per Listino**, **Clienti Inattivi**. |
| **Ordinamento** | Codice, Descrizione, oppure CAP e Descrizione. |
| **Codice da**, **Codice a** | L'intervallo di clienti. |
| **Filtro Descrizione**, **Città** | Limitano per nome o per città, con l'asterisco come spiegato sopra. |
| **Tabelle Collegate** | **Agente**, **Zona**, **Pagamento**, **Categoria Economica**, **Banca**, **Trasportatore**, **Gruppo Azienda**, **Tipo Attività**, **Deposito Acquisizione**. |
| **Tipo Soggetto** | Tutti, persone fisiche (anche divise fra maschi e femmine) o persone giuridiche. |
| **Attività** | Tutte, solo attive o solo cessate. |
| **Escludi Fatturazione** | Tutti, solo i clienti esclusi, solo i non esclusi. |

**Etichette Clienti** usa il modello di etichetta scelto nei dati della [ditta](ditte.md). **Clienti con Bollini** elenca solo chi ha bollini nella campagna attuale.

## Stampa Scheda Clienti

La scheda contabile: tutti i movimenti del cliente in un periodo, con il saldo che si aggiorna riga per riga. È la stampa da mandare a un cliente che vuole controllare i conti.

| Elemento | Descrizione |
|---|---|
| **Data Iniziale**, **Data Finale** | Il periodo. All'apertura sono la prima e l'ultima data registrate in contabilità. |
| **Calcola Saldo Iniziale** | Riporta all'inizio il saldo maturato prima del periodo. |
| **Salto Pagina** | Comincia una pagina nuova per ogni cliente. |
| **Stampa Indirizzo** | Aggiunge l'indirizzo, per poter spedire la scheda. |
| **Da Cliente**, **A Cliente** | All'apertura il primo e l'ultimo dell'archivio. |
| **Zona**, **Cat. Economica**, **Gruppo Aziende** | Filtri sull'anagrafica. |
| **Sezioni** | Le sezioni da comprendere (le suddivisioni dell'attività con numerazione propria). Nessuna spunta vuol dire tutte. Se il tuo utente è legato a una sezione, è già compilata e bloccata. |

Premendo **Stampa** il programma chiede *Vuoi la stampa in ordine alfabetico?*: con **No** l'ordine è per codice. **Esp. Excel** esporta gli stessi movimenti in un file Excel.

## Stampa Saldi

Quanto ti deve ogni cliente in un periodo: una riga per cliente.

| Elemento | Descrizione |
|---|---|
| **Da Cliente**, **A Cliente**, **Filtro** | Quali clienti. Il filtro lavora sulla descrizione, con l'asterisco. |
| **Data Iniziale**, **Data Finale** | Il periodo. |
| **Saldi**, **Importo** | Tiene solo i saldi maggiori o minori dell'importo indicato. Con **Tutti** l'importo è spento. |
| **Ordinamento** | Codice o alfabetico. |
| **Filtri Anagrafici** | **Banca**, **Vettore**, **Zona**, **Pagamento**, **Cat. Economica**, **Agente**, **Gruppo Aziende**. Senza codice puoi filtrare sulla descrizione, con l'asterisco. |

Esempio: per l'elenco dei clienti che ti devono più di 1.000 euro scegli **Saldi** *Maggiore di* e **Importo** 1.000.

## Elenco Iva Clienti

Il riepilogo di imponibili e imposta per cliente nell'anno di lavoro. Comprende solo le registrazioni che hanno una causale IVA; i clienti con **Escludi da Comunicazione IVA** non entrano.

| Elemento | Descrizione |
|---|---|
| **Da Cliente**, **A Cliente** | L'intervallo: vuoti, dal primo all'ultimo. |
| **Filtro Descrizione**, **Città** | Limitano per nome o per città, con l'asterisco come spiegato sopra. |
| **Filtri Anagrafici** | **Banca**, **Trasportatore**, **Pagamento**, **Cat. Economica**, **Zona**, **Agente**, **Gruppo**, **Tipo Attività**, **Deposito**. |
| **Stampa in ordine alfabetico** | Altrimenti l'ordine è per codice. |

**Aggiorna** rilegge dall'archivio il primo e l'ultimo codice, **Azzera** riporta i filtri ai valori di partenza, **Esp. Excel** esporta gli stessi dati.

## Stampa Condizioni Contrattuali

Gli sconti e i prezzi concordati, cliente per cliente: sono quelli che vedi nella linguetta **Cond. Contr.** della [scheda del cliente](cliente-linguette.md).

| Elemento | Descrizione |
|---|---|
| **Da Cliente**, **A Cliente**, **Filtro Descrizione** | Quali clienti. |
| **Ordinamento** | Codice o alfabetico. |
| Filtri | **Pagamento**, **Banca**, **Cat. Economica**, **Vettore**, **Agente**, **Zona**, **Gruppo Aziende**, **Tipo Attività**. |

## Stampa Buoni Sconto

Prepara un buono per ogni cliente che nel periodo ha comprato almeno una certa cifra.

| Elemento | Descrizione |
|---|---|
| **Da Cliente**, **A Cliente** | Quali clienti. |
| **Data Inizio**, **Data Fine** | Il periodo degli acquisti. Scritta la data iniziale, quella finale viene proposta a fine trimestre. |
| **Quota Obiettivo** | L'importo minimo di acquisti per avere il buono. |
| **% Sconto** | La percentuale di sconto del buono. |
| **Ordinamento** | Codice, alfabetico o importo. |
| **Formato** | **Elenco** per il controllo interno, **Lettera** da consegnare al cliente. |
| Filtri | **Banca**, **Pagamento**, **Vettore**, **Cat. Economica**, **Zona**, **Agente**. |

Conviene stampare prima l'**Elenco**, controllare chi ha diritto al buono e poi la **Lettera** con gli stessi filtri.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Il cliente finale precede quello iniziale.* | I due codici sono scambiati. | Correggi l'intervallo. |
| *Il cliente finale non è valido.* | Nella scheda clienti **A Cliente** è vuoto o viene prima di **Da Cliente**. | Correggi l'intervallo. |
| *Il codice finale non può essere minore di quello iniziale.* | Lo stesso, nell'elenco IVA. | Correggi l'intervallo. |
| *Indicare la data iniziale.* | Manca l'inizio del periodo. | Scrivi la data. |
| *La data finale precede quella iniziale.* | Le date sono scambiate. Nella scheda clienti il testo è *La data finale è precedente alla data iniziale.* | Correggi il periodo. |
| *Indicare la quota obiettivo.* | Buoni sconto senza importo minimo. | Scrivi la **Quota Obiettivo**. |
| *La percentuale di sconto deve stare fra 0 e 100.* | **% Sconto** vuota o fuori misura. | Correggi la percentuale. |
| *Nessun movimento da esportare con i filtri indicati.* | Nessuna scheda contabile nel periodo. | Allarga il periodo o i filtri. |
| *Nessun dato da esportare con i filtri indicati.* | Nessun cliente nell'elenco IVA. | Allarga i filtri. |
| *Il report non ha prodotto alcun risultato.* | Nessun cliente risponde ai filtri. | Allarga i filtri; in quelli di testo controlla l'asterisco. |

## Note

Se il tuo utente è legato a una sezione, **Stampa Saldi** e le stampe delle schede riportano solo quella.

- Nelle stampe **Saldi**, **Condizioni Contrattuali** e **Buoni Sconto** la stampa parte anche con ++f2++.
- La **Stampa Scheda Clienti** è la stessa che trovi in Contabilità.

## Vedi anche

- [Gestione Clienti](clienti.md)
- [Stampe fornitori](stampe-fornitori.md)
- [Scheda cliente contabile](../contabilita/scheda-cliente.md)
- [Estratti conto](../scadenze/estratti-conto.md)
