---
title: Gestione dei documenti
description: "Gli elenchi di fatture, DDT, bolle, buoni, ricevute, ordini, preventivi e resi: cercare, stampare, duplicare, eliminare."
percorso: "Vendite ▸ (il tipo di documento) ▸ Gestione"
pagina: GestioneFattureView.vue
---

# Gestione dei documenti

Ogni tipo di documento ha il suo elenco, e tutti funzionano allo stesso modo: da qui crei, cerchi, stampi, duplichi ed elimini i documenti.

!!! info "In sintesi"

    - **Dove si trova:** Vendite ▸ Fatture ▸ Gestione Fatture, e la voce **Gestione** di ogni altro documento.
    - **Quando si usa:** ogni volta che cerchi un documento o ne inizi uno nuovo.

---

## A cosa serve

Un cliente chiede una copia della fattura di marzo: scegli il periodo, scrivi il suo nome in **Cerca**, clicca la fattura e premi **Stampa** o **Email**.

Gli elenchi sono: fatture, DDT clienti e fornitori, bolle clienti e fornitori, buoni di consegna, fatture pro forma, ricevute fiscali, autofatture e integrazioni, ordini clienti, preventivi, resi da clienti e DDT consegne terzi.

## La schermata

![Gestione dei documenti: la schermata](../assets/img/vendite/gestione-documenti.png)

In alto i comandi, il periodo, il registro e gli stati con il numero di documenti di ciascuno; al centro l'elenco; in fondo **Documenti estratti:** e **Totale:**, che contano tutti i documenti trovati. L'uso generale degli elenchi è in [La finestra di lavoro](../introduzione/finestra-di-lavoro.md).

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| Periodo | All'apertura **Ultimi 30 giorni**. Puoi scegliere oggi, settimana, mese, anno o **Personalizzato**. |
| **Registro** | La lettera della numerazione. |
| Stati | TUTTE, SALVATE, STAMPATE, ANNULLATE e lo stato finale del tipo: CONTABILIZZATE, FATTURATI, EVASI, CONFERMATI, NOTE CREDITO. Sulle fatture anche INVIATE. |
| **Filtri** | Finestra con **Dal**, **Al**, clienti, agenti, commesse, operatori, causali di magazzino e **Contiene**, che cerca un testo nelle righe. |
| **Tot. da Pagare** | Il totale meno abbuoni, acconto, ritenuta d'acconto, Enasarco e detrazioni. |
| **Incassi** | Solo sulle fatture: l'icona **Mostra le scadenze della fattura** apre le rate con stato e importo. |
| **Split P.** | Fattura in split payment: l'IVA la versa il cliente, di solito un ente pubblico. |
| Documento in rosso | Nota di credito, con importo negativo. |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Nuovo** / **Nuova**, **Modifica** | Aprono la [scheda del documento](documento.md). |
| **Duplica** | Crea una copia del documento scelto. |
| **Nota Credito** | Su fatture e DDT clienti: emette una nota di credito dal documento scelto. |
| **Stampa** | Produce il PDF. |
| **Email** | Spedisce il PDF al cliente. |
| **Elimina** | Cancella il documento. |
| **Mod. Cliente** / **Mod. Fornitore** | Apre la scheda dell'intestatario. |
| **Esp. Excel** | Esporta i documenti di un periodo in un foglio di calcolo. |
| **Forza Invio** | Rimanda il documento alla prossima sincronizzazione con gli altri dispositivi. |
| **Dashboard Fat. El.** | Su fatture e autofatture: apre il sito di verifica delle fatture elettroniche. |

## Come si fa

### Duplicare un documento

1. Clicca il documento e premi **Duplica**.
2. In **Nuovo Documento** lascia **Numero** a zero per far assegnare il numero al programma; scegli **Registro** e **Deposito**.
3. Spunta **Rimuovi Documento di Riferimento** solo se vuoi che l'originale venga cancellato.
4. Premi **Duplica**: la copia nasce SALVATA e si può modificare.

### Emettere una nota di credito

1. Nell'elenco delle fatture clicca quella da stornare e premi **Nota Credito**.
2. Controlla **Registro** e **Deposito**.
3. Premi **Emetti Nota di Credito**: nasce un documento con le stesse righe, la data di oggi e le causali dei resi.
4. Aprilo, togli le righe che non vanno accreditate e premi **Conferma**.

### Stampare con o senza importi

Dall'elenco, **Stampa** chiede *Vuoi stampare gli importi?* su DDT, bolle, ordini e consegne terzi: scegli **Con importi** o **Senza importi**. La stessa domanda compare con **Esp. PDF** nella scheda del documento.

### Esportare in Excel

1. Premi **Esp. Excel**.
2. Indica **Data Inizio** e **Data Fine**: *Con le date vuote non si filtra per periodo.*
3. Se serve, scegli il cliente, il **Gruppo Clienti**, le fatture pagate o non pagate e lo **Split Payment**.
4. Premi **Esporta** (++f2++): il foglio viene scaricato.

### Eliminare un documento

1. Clicca il documento e premi **Elimina**.
2. Conferma con **Elimina**: il documento sparisce dall'elenco.

!!! warning "Eliminare o annullare?"

    L'eliminazione è definitiva e storna magazzino e scadenze. Se il numero deve restare in archivio usa **Annulla Doc.** dalla [scheda del documento](documento.md).

### Duplicazione Fatture

Vendite ▸ Fatture ▸ Duplicazione Fatture duplica una fattura di cui conosci il numero, senza cercarla nell'elenco.

1. In **Documento di Riferimento** indica **Anno**, **Numero** e **Registro**.
2. In **Nuovo Documento** scegli **Registro** e **Deposito** e, se vuoi, il **Nuovo Numero**.
3. Premi **Duplica**: la nuova fattura nasce SALVATA.

Con **Rimuovi Documento di Riferimento** la fattura d'origine viene cancellata.

### Cancellazione Ordini Evasi

Vendite ▸ Ordini Clienti ▸ Cancellazione Ordini Evasi (anche nel menu Ordini) toglie dall'archivio gli ordini clienti già consegnati per intero.

1. Premi **Aggiorna** e controlla **Ordini che Verranno Cancellati** e **Totale ordini**.
2. Premi **Cancella Ordini Evasi**.
3. Rispondi **Continua**, poi **Cancella definitivamente**: un messaggio dice quanti ordini sono stati cancellati.

!!! warning "Cancella tutto, di ogni data"

    Vengono cancellati tutti gli ordini EVASO, di qualunque data e registro, e non si recuperano. Gli ordini parzialmente evasi restano.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Vuoi eliminare il record selezionato? L'operazione non si può annullare.* | Conferma dell'eliminazione. | **Elimina** o **Annulla**. |
| *Per il documento risultano già incassi per &lt;importo&gt; Euro. Se continui con l' operazione devi correggere manualmente lo scadenzario.* | Elimini un documento già incassato. | Premi **Annulla**, oppure correggi poi lo [scadenziario](../scadenze/scadenziario.md). |
| *Vuoi rimandare la Fattura n. &lt;numero&gt; alla prossima sincronizzazione?* | Conferma di **Forza Invio**. | Conferma solo se il documento non è arrivato sugli altri dispositivi. |
| *La ricevuta fiscale selezionata non ha un cliente intestatario.* | Ricevuta senza cliente. | Indicalo nella scheda. |
| *In archivio esiste già un record con lo stesso codice.* | Il numero scelto è già usato. | Metti **Numero** a zero. |
| *Il codice della Causale di Magazzino richiesto non è valido o disponibile. Impostare la Causale di Magazzino dei resi da cliente nei parametri della Ditta (scheda Magazzino, "Resi da Cliente").* | Manca la causale per le note di credito. | Completa la [ditta](../archivi/ditte.md). |
| *Il codice della Causale Contabile non è valido o disponibile. Impostare la Causale Contabile delle note di credito nei parametri della Ditta (scheda Contabilita', "Note Credito Clienti").* | Manca la causale contabile delle note di credito. | Completa la [ditta](../archivi/ditte.md). |
| *Non ci sono ordini evasi da cancellare.* | Nessun ordine evaso. | Nessuna azione. |
| *Ordine N. &lt;numero&gt;: non risulta piu' evaso, non cancellato.* | L'ordine è cambiato nel frattempo. | Premi **Aggiorna** e controllalo. |

## Note

L'elenco delle fatture pro forma ha una disposizione diversa, ma gli stessi comandi principali.

## Vedi anche

- [Scheda del documento](documento.md)
- [Emissione fatture](emissione-fatture.md)
- [Riepiloghi e statistiche](riepiloghi-documenti.md)
- [Ordini clienti](../ordini/ordini-clienti.md)
