---
title: Fatture Elettroniche Passive
description: "Le fatture elettroniche ricevute dai fornitori: consultarle, contabilizzarle, archiviarle."
percorso: "Contabilità ▸ Fatture Elettroniche Passive"
pagina: FattureElettronichePassive.vue
---

# Fatture Elettroniche Passive

Raccoglie le fatture elettroniche dei fornitori: le leggi, le registri in prima nota e archivi quelle già lavorate.

!!! info "In sintesi"

    - **Dove si trova:** Contabilità ▸ Fatture Elettroniche Passive.
    - **Quando si usa:** quando arrivano le fatture dei fornitori e vanno registrate.

---

## A cosa serve

Ogni fattura ricevuta compare in elenco con il suo stato. Per esempio, la fattura di BIANCHI SPA arriva con lo stato **Da fare**: la apri per controllarla, premi **Contabilizza**, scegli fornitore e causale e ti trovi la registrazione di prima nota già compilata, con il file allegato.

## Prima di cominciare

- Le [Causali contabili](../archivi/causali-contabili.md) del registro acquisti in relazione con i fornitori.
- Le [Aliquote IVA](../archivi/aliquote-iva.md) usate dai fornitori.

## La schermata

![Fatture Elettroniche Passive: la schermata](../assets/img/contabilita/fatture-elettroniche-passive.png)

A sinistra l'elenco dei documenti; a destra il dettaglio di quello scelto, nelle linguette **Fornitore**, **Dettaglio Iva**, **Dettaglio Linee**, **Pagamenti** e **Allegati**. In fondo ci sono periodo, conteggi e totali. All'apertura sono mostrati gli ultimi 15 giorni di acquisizione.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Stato** | **Da fare**; **P.N.** = contabilizzato in prima nota; **Car.** = presente sui carichi merce; **Arch.** = archiviato. |
| **Numero**, **Data Doc.**, **Fornitore**, **Partita IVA** | Estremi del documento. |
| **Imponibile**, **IVA**, **Totale** | Importi. |
| **Ricevuta**, **Acquisito**, **Tipo Documento**, **Div.**, **Anno**, **File** | Dati di ricezione e del file. |
| Riga in grassetto | Già contabilizzata in prima nota. |
| Riga verde | Già presente sui carichi merce. |
| Riga grigia | Archiviata. |
| Riga rossa | File non leggibile: la riga mostra solo i dati registrati. |
| **Periodo**, **Documenti**, **Da lavorare**, **Contabilizzati**, **Sui carichi**, **Selezionati** | Riepilogo in fondo. |

## Pulsanti e comandi

Se lo spazio non basta, parte dei comandi sta nel menu **⋮**.

| Comando | Effetto |
|---|---|
| **Carica** | Importa file XML o P7M dal computer. |
| **Contabilizza** | Prepara la registrazione di prima nota del documento scelto. |
| **Sincronizza** | Scarica le fatture nuove; richiede il permesso e può impiegare circa un minuto. |
| **Filtra** | **Seleziona Periodo Acquisizione**, con **Mostra anche i documenti archiviati**. All'apertura l'elenco mostra gli ultimi 15 giorni più le fatture arrivate negli ultimi 7; se scegli un periodo mostra solo quello. **Togli Filtro** lo riporta com'era all'apertura. |
| **Aggiorna** | Rilegge l'elenco. |
| **Vedi PDF** | Mostra il PDF, o la versione leggibile del file XML. |
| **Visualizza** | Mostra la fattura impaginata dal file XML, con **Scarica** e **Stampa**. |
| **Archivia** | Archivia i documenti selezionati già lavorati. |
| **Sel. Lavorate** / **Deseleziona** | Seleziona i documenti già contabilizzati o caricati / toglie la selezione. |
| **Esporta XML**, **Esporta Originale** | Salva il file del documento scelto. |
| **Esporta Selezionati XML**, **Esporta Selezionati Originali** | Salva i file dei documenti selezionati. |
| **Elimina PDF** | Toglie il PDF acquisito. |
| **Elimina** | Cancella il documento dall'archivio. |

## Come si fa

### Contabilizzare una fattura

1. Clicca la fattura nell'elenco e controlla il dettaglio a destra.
2. Premi **Contabilizza**.
3. Controlla i **Dati del cedente sulla fattura** e il **Fornitore**. Se non è in archivio premi **Crea dai dati della fattura**.
4. Scegli la **Causale** (è proposta quella del fornitore).
5. Premi **Contabilizza**: si apre la [prima nota](prima-nota.md) già compilata.
6. Controlla e premi **Salva**: il file resta allegato alla registrazione.

### Caricare un file ricevuto a mano

1. Premi **Carica** e scegli i file XML o P7M.
2. Compare *Caricati &lt;numero&gt; documenti.*; gli eventuali file scartati sono elencati nel riquadro giallo degli avvisi.

### Archiviare le fatture lavorate

1. Premi **Sel. Lavorate**.
2. Premi **Archivia**: compare *Archiviati &lt;numero&gt; documenti.*

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Seleziona prima un documento nell'elenco.* | Nessun documento scelto. | Clicca una riga. |
| *Nessun documento gia' contabilizzato o caricato da selezionare.* | Niente di lavorato. | Contabilizza prima i documenti. |
| *Nessun documento selezionato.* | **Archivia** o esportazione senza selezione. | Spunta i documenti. |
| *&lt;numero&gt; documenti non ancora contabilizzati o caricati: non archiviati.* | Si archiviano solo i documenti lavorati. | Contabilizzali prima. |
| *Il file del documento non e' leggibile: impossibile contabilizzarlo.* | File danneggiato. | Registra a mano dalla prima nota. |
| *Il documento risulta gia' contabilizzato. Vuoi continuare?* | Possibile doppia registrazione. | Controlla la prima nota prima di confermare. |
| *Nessun fornitore in archivio con questa partita IVA o codice fiscale.* | Fornitore nuovo. | **Crea dai dati della fattura** o sceglilo a mano. |
| *La fattura ha una ritenuta d'acconto di € 200,00, ma la causale contabile 5 non ha righe con imputazione 19 - Ritenuta d'acconto: la ritenuta non verrà registrata.* | La causale scelta non prevede la ritenuta. L'importo e il numero della causale sono quelli della fattura che stai registrando. | Annulla e aggiungi le due righe alla [causale](../archivi/causali-contabili.md), oppure prosegui e registra la ritenuta a mano: in questo caso correggi anche la scadenza, che resta al lordo. |
| *La fattura ha anche trattenute previdenziali per € 85,00 (per esempio ENASARCO): vanno registrate a mano e tolte dalla scadenza del fornitore.* | Oltre alla ritenuta d'acconto il fornitore ha indicato dei contributi trattenuti. | Aggiungili a mano alla registrazione e correggi l'importo della scadenza. |
| *Nessuna causale contabile d'acquisto impostata.* | Manca una causale proposta. | Scegli la causale. |
| *Il registro della causale contabile non e' valido: serve una causale del registro acquisti.* | Causale di un altro registro. | Scegline una d'acquisto. |
| *La causale contabile non e' in relazione con i fornitori.* / *La causale deve essere una causale iva!* | Causale non adatta. | Scegline un'altra o correggila. |
| *Non e' possibile contabilizzare il documento nell'anno corrente!* | Il documento non è registrabile nell'esercizio in corso. | Controlla la data e l'esercizio della ditta. |
| *Nessun codice iva in archivio per l'aliquota &lt;aliquota&gt; con natura &lt;natura&gt;.* | Manca il codice IVA. | Crealo in [Aliquote IVA](../archivi/aliquote-iva.md). |
| *Attenzione: e' gia' stata registrata una prima nota (n. &lt;numero&gt;) con lo stesso numero documento.* | Possibile doppione. | Controlla la registrazione indicata. |
| *Vuoi eliminare la fattura &lt;numero&gt; dall'archivio?* | Conferma di cancellazione. | Conferma solo se sei sicuro. |
| *Vuoi veramente eliminare il PDF acquisito?* | Conferma di cancellazione del PDF. | Conferma o annulla. |

## Note

Il documento contabilizzato, caricato o archiviato resta disponibile: per rivedere gli archiviati usa **Filtra** e spunta **Mostra anche i documenti archiviati**.

## Vedi anche

- [Fatture elettroniche attive](fatture-elettroniche-attive.md)
- [Prima nota](prima-nota.md)
- [Fornitori](../archivi/fornitori.md)
