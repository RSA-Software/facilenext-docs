---
title: Fatture Elettroniche Attive
description: "I file delle fatture elettroniche emesse: caricarli, leggerli, contabilizzarli, archiviarli."
percorso: "Contabilità ▸ Fatture Elettroniche Attive"
pagina: FattureElettronicheAttive.vue
---

# Fatture Elettroniche Attive

Raccoglie i file delle fatture elettroniche emesse dalla ditta con un altro programma: li leggi, li registri in prima nota e li archivi.

!!! info "In sintesi"

    - **Dove si trova:** Contabilità ▸ Fatture Elettroniche Attive.
    - **Quando si usa:** quando hai i file di fatture emesse con un altro programma e vuoi portarle in contabilità.

---

## A cosa serve

Per esempio, un punto vendita della ditta fattura con un altro programma: carichi qui i suoi file, premi **Contabilizza** e trovi la registrazione di prima nota già compilata, con il file allegato.

Questa schermata non invia nulla. Per trasmettere le fatture fatte in Facile Next usa [Invio massivo fatture elettroniche](../vendite/invio-massivo-fatture.md).

## Prima di cominciare

- La [ditta](../archivi/ditte.md) deve avere nazione, partita IVA e codice fiscale.
- Le [Causali contabili](../archivi/causali-contabili.md) del registro fatture emesse, in relazione con i clienti.
- Le [Aliquote IVA](../archivi/aliquote-iva.md) usate nelle fatture.

## La schermata

![Fatture Elettroniche Attive: la schermata](../assets/img/contabilita/fatture-elettroniche-attive.png)

L'elenco dei documenti e il dettaglio di quello scelto, nelle linguette **Cliente**, **Dettaglio Iva**, **Dettaglio Linee**, **Pagamenti** e **Allegati**. Sotto l'elenco ci sono periodo, conteggi e totali. All'apertura sono mostrati gli ultimi 15 giorni.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Stato** | **Da fare**; **P.N.** = contabilizzato in prima nota; **Arch.** = archiviato. |
| **Numero**, **Data Doc.**, **Cliente**, **Partita IVA** | Estremi del documento. |
| **Imponibile**, **IVA**, **Totale** | Importi. |
| **Inviata**, **Acquisito**, **Tipo Documento**, **Div.**, **Anno**, **File** | Date e dati del file. Sugli schermi piccoli non sono mostrati. |
| Riga in grassetto | Già contabilizzata in prima nota. |
| Riga grigia | Archiviata. |
| Riga rossa | File non leggibile: la riga mostra solo i dati registrati. |
| **Periodo**, **Documenti**, **Da contabilizzare**, **Contabilizzati**, **Selezionati** | Riepilogo sotto l'elenco. |

## Pulsanti e comandi

Se lo spazio non basta, parte dei comandi sta nel menu **⋮**.

| Comando | Effetto |
|---|---|
| **Carica** | Importa file XML o P7M dal computer. |
| **Contabilizza** | Prepara la registrazione di prima nota del documento scelto. |
| **Filtra** | Cambia il periodo; si possono mostrare anche i documenti archiviati. All'apertura l'elenco mostra gli ultimi 15 giorni più le fatture arrivate negli ultimi 7; se scegli un periodo mostra solo quello. **Togli Filtro** lo riporta com'era all'apertura. |
| **Aggiorna** | Rilegge l'elenco. |
| **Vedi PDF** | Mostra il PDF; se non c'è, la fattura impaginata dal file XML. |
| **Visualizza** | Mostra la fattura impaginata dal file XML, con **Scarica** e **Stampa**. |
| **Archivia** | Archivia i documenti selezionati già contabilizzati. |
| **Sel. Lavorate** / **Deseleziona** | Seleziona i documenti già contabilizzati / toglie la selezione. |
| **Elimina PDF** | Toglie il PDF acquisito. |
| **Elimina** | Cancella il documento dall'archivio. |

## Come si fa

### Caricare i file

1. Premi **Carica** e scegli i file XML o P7M.
2. Compare *Caricati &lt;numero&gt; documenti.*; i file scartati sono elencati nel riquadro giallo.
3. Se un file risulta emesso da un'altra ditta, il programma chiede se caricarlo lo stesso.

### Contabilizzare una fattura

1. Clicca la fattura nell'elenco e controlla il dettaglio.
2. Premi **Contabilizza**.
3. Controlla i **Dati del cessionario sulla fattura** e il **Cliente**. Se non è in archivio premi **Crea dai dati della fattura**.
4. Scegli la **Causale** e premi **Contabilizza**: si apre la [prima nota](prima-nota.md) già compilata.
5. Controlla e premi **Salva**: il file resta allegato alla registrazione.

### Archiviare le fatture lavorate

1. Premi **Sel. Lavorate**.
2. Premi **Archivia**: compare *Archiviati &lt;numero&gt; documenti.*

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Seleziona prima un documento nell'elenco.* | Nessun documento scelto. | Clicca una riga. |
| *Alcuni file non risultano emessi dalla ditta. Vuoi caricarli lo stesso?* | La partita IVA di chi emette non è quella della ditta. | **Annulla**, salvo casi particolari: le fatture ricevute vanno nelle [passive](fatture-elettroniche-passive.md). |
| *Nessun documento gia' contabilizzato da selezionare.* | Niente di lavorato. | Contabilizza prima i documenti. |
| *Non e' stata selezionata nessuna riga per l'archiviazione.* | **Archivia** senza selezione. | Spunta i documenti. |
| *&lt;numero&gt; documenti non ancora contabilizzati: non archiviati.* | Si archiviano solo i documenti contabilizzati. | Contabilizzali prima. |
| *Il file del documento non e' leggibile: impossibile contabilizzarlo.* | File danneggiato. | Registra a mano dalla prima nota. |
| *Il documento risulta gia' contabilizzato. Vuoi continuare?* | Possibile doppia registrazione. | Controlla la prima nota prima di confermare. |
| *Nessun cliente in archivio con questa partita IVA o codice fiscale.* | Cliente nuovo. | **Crea dai dati della fattura** o sceglilo a mano. |
| *Nessuna causale contabile di vendita impostata.* | Manca la causale. | Scegli la causale. |
| *Il registro della causale contabile non e' valido: serve una causale del registro fatture emesse.* | Causale di un altro registro. | Scegline una di vendita. |
| *La causale contabile non e' in relazione con i clienti.* / *La causale deve essere una causale iva!* | Causale non adatta. | Scegline un'altra o correggila. |
| *Non e' possibile contabilizzare il documento nell'anno corrente!* | Il documento non è registrabile nell'esercizio in corso. | Controlla la data e l'esercizio della ditta. |
| *Vuoi eliminare la fattura &lt;numero&gt; dall'archivio?* | Conferma di cancellazione. | Conferma solo se sei sicuro. |
| *Vuoi veramente eliminare il PDF acquisito?* | Conferma di cancellazione del PDF. | Conferma o annulla. |

## Note

Una fattura risulta contabilizzata quando in prima nota c'è una registrazione con lo stesso numero e lo stesso cliente, riconosciuto dalla partita IVA o dal codice fiscale. Se scegli un cliente con dati diversi da quelli del file, la fattura resta **Da fare**: correggi la partita IVA nella scheda del cliente.

## Vedi anche

- [Fatture elettroniche passive](fatture-elettroniche-passive.md)
- [Invio massivo fatture elettroniche](../vendite/invio-massivo-fatture.md)
- [Prima nota](prima-nota.md)
