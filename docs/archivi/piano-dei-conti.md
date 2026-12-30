---
title: Piano dei conti
description: "Mastri, conti e sottoconti della contabilità, la loro riclassificazione e le stampe."
percorso: Archivi ▸ Contabilità ▸ Mastri, Conti, Sottoconti
pagina: MastriView.vue
---

# Piano dei conti

Il piano dei conti è l'elenco ordinato delle voci su cui si registra in contabilità. Qui trovi i tre livelli, la riclassificazione e le stampe.

!!! info "In sintesi"

    - **Dove si trova:** Archivi ▸ Contabilità ▸ **Mastri**, **Conti**, **Sottoconti**, **Conti di Riclassificazione**, **Riclassificazione** e le voci di stampa
    - **Quando si usa:** nella prima configurazione, quando serve una voce nuova e per controllare i saldi

---

## A cosa serve

Le voci hanno tre livelli: il **mastro** raggruppa i **conti**, il conto raggruppa i **sottoconti**. Le registrazioni si fanno sui sottoconti. Per esempio: mastro *SPESE GENERALI*, conto *UTENZE*, sottoconto *ENERGIA ELETTRICA*. **Dare** e **avere** sono le due colonne di ogni registrazione; il **saldo** è la loro differenza.

## Prima di cominciare

- Il piano dei conti concordato con il commercialista.
- Le [sezioni](sezioni.md) e, se li usi, i [centri di costo](centri-di-costo.md).

## La schermata

![Piano dei conti: la schermata](../assets/img/archivi/piano-dei-conti.png)

Mastri, conti e sottoconti sono tre elenchi, ciascuno con **Dare**, **Avere** e **Saldo** dell'anno. La scheda si apre in una finestra e in basso ha il riquadro **Saldi per sezione**.

## Mastri

Il primo livello. Campi: **Codice** e **Descrizione**, obbligatori. In alcune installazioni c'è anche la casella **Iva Esente**.

I clienti e i fornitori hanno ciascuno un mastro dedicato, indicato in [Ditte](ditte.md): sotto quei mastri non si creano conti, perché le voci sono le anagrafiche stesse.

## Conti

Il secondo livello. Scegli prima il **Mastro** con la lente: il programma propone il primo **Codice** libero sotto quel mastro. Poi scrivi la **Descrizione**.

## Sottoconti

Il terzo livello, quello su cui si registra.

| Elemento | Descrizione |
|---|---|
| **Mastro**, **Conto**, **Codice**, **Descrizione** | La posizione e il nome. Il codice viene proposto. |
| **Tipo** | ATTIVITÀ, PASSIVITÀ, COSTI, RICAVI o TRANSITORI (conti di passaggio). Decide dove il sottoconto finisce in bilancio. |
| **Centro di Costo Obbligatorio**, **Commessa Obbligatoria**, **Dettaglio Obbligatorio** | Il dato va indicato in ogni registrazione. |
| **Centro di Costo Pref.** | Il centro proposto. |
| **Codice per Trasferimento** | Mastro, conto e sottoconto corrispondenti in un altro archivio. |
| **Riclassificazione** | La voce del bilancio riclassificato, da **Liv. 1** a **Liv. 5**. |

## Saldi per sezione

In tutte e tre le schede il riquadro mostra dare, avere e saldo di ogni sezione, per l'esercizio e per quello precedente. Dare e avere si possono correggere, il saldo si calcola da solo. Senza il permesso di modifica sono in sola lettura.

!!! warning "Sono i totali della prima nota"

    I saldi li aggiorna ogni registrazione. Correggili a mano solo per inserire i valori di partenza: una modifica sbagliata fa divergere i saldi dai movimenti.

## Conti di Riclassificazione

Lo schema alternativo con cui leggere il bilancio: per esempio *Capitale circolante* al posto dei mastri di tutti i giorni. Ogni voce ha un codice su cinque livelli e una **Descrizione**. Il primo livello è obbligatorio e i livelli si compilano in ordine.

I **Totali dell'ultima riclassificazione** sono in sola lettura. Dopo un inserimento i livelli restano compilati, per scrivere in fretta la voce successiva.

## Riclassificazione

Elenca i sottoconti da agganciare allo schema. All'apertura sono accese **Solo Conti Non Riclassificati** ed **Escludi Conti Transitori**.

Fai doppio clic su un sottoconto, indica i livelli nel riquadro **Riclassificazione** e premi **Salva**: la riga sparisce dall'elenco. Quando l'elenco è vuoto, tutto è agganciato.

## Stampa Schede Conti

Stampa i movimenti di uno o più sottoconti nel periodo.

| Elemento | Descrizione |
|---|---|
| **Data Iniziale**, **Data Finale** | Il periodo. |
| **Calcola Saldo Iniziale** | Parte dal saldo alla data iniziale. Già accesa. |
| **Mastro**, **Conto**, **Sottoconto** | Zero significa tutti. I mastri di clienti e fornitori non si possono scegliere: per quelli usa [Stampe Contabili](../contabilita/stampe-contabili.md). |
| **Sezioni** | Le sezioni da includere. |

Premi **Stampa** o **Esp. Excel**. La stessa schermata si apre anche dal menu **Contabilità**.

## Stampa Piano dei Conti

Stampa l'elenco delle voci, senza importi. **Solo Mastri** si ferma al primo livello; **Includi Clienti** e **Includi Fornitori**, già accese, aggiungono le anagrafiche.

## Stampa Piano dei Conti con Totali

Aggiunge dare, avere e saldo e chiude con i totali di attività, passività, costi e ricavi.

| Elemento | Descrizione |
|---|---|
| **Includi solo conti movimentati** | Toglie i conti con saldo zero. |
| **Ordinamento Cli/For** | CODICE o ALFABETICO. |
| **Data Iniziale**, **Data Finale** | Proposte dal 1° gennaio dell'esercizio a oggi. |
| **Mastro Iniziale**, **Mastro Finale** | L'intervallo da stampare. |
| **Sezione** | Zero significa tutte. Se il tuo utente è legato a una sezione, è già compilata e bloccata. |

## Pulsanti e comandi

I comandi degli elenchi sono descritti in [Finestra di lavoro](../introduzione/finestra-di-lavoro.md). Nelle finestre: **Salva** ++f2++ e **Annulla**.

## Come si fa

### Aggiungere una voce di spesa

1. Apri **Sottoconti** e premi **Aggiungi**.
2. Scegli **Mastro** e **Conto** con la lente: compare il **Codice** proposto.
3. Scrivi la **Descrizione** e scegli il **Tipo** *COSTI*.
4. Premi **Salva**: il sottoconto si può usare in [prima nota](../contabilita/prima-nota.md).

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Il codice del Mastro non é valido o disponibile.* | Il mastro non esiste. | Sceglilo con la lente. |
| *Il codice del Conto non è valido o disponibile.* | Il conto non esiste sotto quel mastro. | Sceglilo con la lente. |
| *Non si possono inserire conti sul Mastro Clienti o sul Mastro Fornitori* | Stai creando una voce sotto un mastro riservato. | Inserisci il cliente o il fornitore nella sua anagrafica. |
| *Il codice del centro di Costo non è valido o disponibile.* | Il centro di costo non esiste. | Sceglilo con la lente. |
| *Il codice del conto di riclassificazione non é valido o disponibile.* | La combinazione di livelli non esiste. | Creala in **Conti di Riclassificazione**. |
| *Nessuna sezione contabile da mostrare.* | Non ci sono sezioni. | Creale in [Sezioni](sezioni.md). |
| *Indicare la data iniziale.* | Data mancante nelle stampe. | Scrivila. |
| *La data finale è precedente alla data iniziale.* / *Il mastro finale è precedente a quello iniziale.* | Intervallo rovesciato. | Correggilo. |
| *Mastro clienti non impostato nei parametri della ditta* / *Mastro fornitori non impostato nei parametri della ditta* | Manca il mastro in [Ditte](ditte.md). | Indicalo nella scheda **Generale**. |

## Note

Una voce già movimentata non si può eliminare.

## Vedi anche

- [Causali contabili](causali-contabili.md)
- [Prima nota](../contabilita/prima-nota.md)
- [Scheda conto](../contabilita/scheda-conto.md)
