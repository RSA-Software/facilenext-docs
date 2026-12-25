---
title: Emissione fatture
description: "Trasforma in blocco DDT, bolle, buoni, pro forma, ordini e resi in fatture, DDT o note di credito."
percorso: "Vendite ▸ Doc. di Trasporto ▸ Emissione Fatture"
pagina: EmissioneDocumenti.vue
---

# Emissione fatture

Prende i documenti di un periodo e ne ricava le fatture in una volta sola. La stessa schermata serve per DDT, bolle, buoni, pro forma, ordini, consegne terzi e resi.

!!! info "In sintesi"

    - **Dove si trova:** Vendite ▸ Doc. di Trasporto ▸ Emissione Fatture, e la voce di emissione degli altri documenti.
    - **Quando si usa:** di solito a fine mese, per la fatturazione differita (la merce è già partita con i DDT, la fattura arriva dopo).

---

## A cosa serve

A fine mese ROSSI SRL ha ricevuto otto DDT. Cerchi i documenti del mese, li lasci spuntati e premi **Emetti Fatture**: nasce una sola fattura con le righe di tutti e otto, e i DDT diventano FATTURATO.

| Voce di menu | Da | Nasce |
|---|---|---|
| Doc. di Trasporto ▸ Emissione Fatture | DDT a clienti | Fatture |
| Bolle di Accompagnamento ▸ Emissione Fatture | Bolle | Fatture |
| Buoni di Consegna ▸ Emissione Fatture e DDT | Buoni | Fatture o DDT |
| Fatture Pro Forma ▸ Emissione Fatture | Pro forma | Fatture |
| Fatture Pro Forma ▸ Pro Forma da Ordini | Ordini clienti | Fatture pro forma |
| Ordini Clienti ▸ Fatturazione da Ordini | Ordini clienti | Fatture |
| Doc. di Trasporto Consegne Terzi ▸ Emissioni | DDT consegne terzi | Fatture, o note di credito ai concessionari |
| Resi da Clienti ▸ Emissione Note di Credito | Resi | Note di credito |

## Prima di cominciare

- I documenti di partenza devono essere intestati a clienti, STAMPATI e con **Tipo Vendita** N.
- Sono esclusi i DDT con una causale di trasporto che non si fattura.
- Nella [ditta](../archivi/ditte.md) devono esserci le causali di vendita.

## La schermata

![Emissione fatture: la schermata](../assets/img/vendite/emissione-fatture.png)

- **Quale Emissione**, solo dove c'è più di una scelta.
- **Documenti da Lavorare**: cliente, periodo, registri.
- **Parametri di Emissione**: numero, data e opzioni dei documenti che nasceranno.
- L'elenco dei documenti trovati, tutti già spuntati. In rosso quelli aperti da un altro utente.
- **Esito dell'Emissione**, dopo il lavoro.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Cliente** | Vuoto significa TUTTI. |
| **Data Iniziale**, **Data Finale** | All'apertura il mese in corso, fino a oggi. |
| **Registri** | Una o più lettere separate da virgola; vuoto significa TUTTI. |
| **Operatore** | Chi emette. È fisso se il tuo utente ne ha uno. |
| **N. Doc. Iniziale** | Proposto il primo numero libero. |
| **Registro**, **Sezione** | Numerazione e sezione IVA dei nuovi documenti. |
| **Data Documenti** | La data delle fatture. |
| **Tipo Documento** | TD01 fattura; TD24 fattura differita, quella usata per i DDT; TD25 fattura differita per le cessioni con consegna diretta da un terzo. |
| **Raggruppamento** | **NUMERO DOCUMENTO** riporta le righe documento per documento; **ARTICOLI** somma gli articoli uguali. |
| **Accorpa Lotti** | Con ARTICOLI, somma anche lotti diversi. Solo se la ditta gestisce i lotti. |
| **Controlla Date DDT** | Verifica che le date rispettino le regole della fattura differita. |
| **Emetti Documenti IVA Esente** | Solo per le pro forma da ordini: usa il codice IVA esente della ditta. |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Cerca Documenti** | Riempie l'elenco. |
| **Emetti Fatture** (o **Emetti DDT**, **Emetti Pro Forma**, **Emetti Note di Credito**) | Crea i documenti da quelli spuntati. |
| **Seleziona Tutti** / **Deseleziona Tutti** | Mette o toglie tutte le spunte. |
| **Da Singola Pro Forma** | Trasforma una sola pro forma di cui conosci il numero. |
| **Azzera** | Riporta i campi ai valori iniziali. |

## Come si fa

### Fatturare i DDT del mese

1. Apri Vendite ▸ Doc. di Trasporto ▸ Emissione Fatture.
2. Controlla **Data Iniziale** e **Data Finale** e premi **Cerca Documenti**.
3. Togli la spunta ai DDT da non fatturare.
4. Controlla **Data Documenti** e **Tipo Documento** (TD24).
5. Premi **Emetti Fatture** e conferma con **Emetti**.
6. In **Esito dell'Emissione** vedi le fatture nate; **Anteprima** le mostra una per una.

!!! warning "Le fatture nascono già emesse"

    Sono subito STAMPATE, o CONTABILIZZATE se la ditta contabilizza in automatico. Controlla le spunte prima di confermare.

### Fatturare da ordini

L'elenco propone gli ordini stampati e quelli già consegnati in parte; la colonna **Stato** li distingue (STAMPATO o PARZ. EVASO). La merce esce dal magazzino con la fattura, l'ordine passa a EVASO e l'impegno si libera.

Di un ordine PARZ. EVASO si fattura solo il resto. Esempio: ordine di 10 sedie, 4 già vendute al banco. La fattura ne riporta 6, con colli e sconto a valore ridotti in proporzione; le righe già consegnate per intero non compaiono.

Il resto si fattura solo se l'ordine ha la spunta **Frazionabile** (vedi [Scheda del documento](documento.md)). Gli altri restano fuori, e un avviso sotto l'elenco ne riporta i numeri.

### Trasformare una sola pro forma

1. Apri Vendite ▸ Fatture Pro Forma ▸ Emissione Fatture e premi **Da Singola Pro Forma**.
2. Indica **Num. Pro Forma**, **Registro** e **Anno**. Con **Num. Fattura** a zero il programma prende il primo numero libero.
3. Se la ditta movimenta magazzino e scadenze con le pro forma, spunta **Cancella la Pro Forma di riferimento**: altrimenti la merce risulta uscita due volte.
4. Premi **Emetti Fattura**: un messaggio riporta il numero della fattura.

### Emettere le note di credito dai resi

1. Apri Vendite ▸ Resi da Clienti ▸ Emissione Note di Credito.
2. Premi **Cerca Documenti**, controlla le spunte e premi **Emetti Note di Credito**: nascono note di credito di tipo TD04 con le causali dei resi.

### Emettere la nota di credito a un concessionario

Il concessionario ha consegnato merce ai tuoi clienti per conto tuo: gliela riconosci con una nota di credito.

1. Apri Vendite ▸ Doc. di Trasporto Consegne Terzi ▸ Emissioni e scegli **Emissione Note di Credito Concessionari**.
2. Indica il concessionario, il periodo e i registri. Qui non c'è un elenco da spuntare.
3. Premi **Emetti Nota di Credito** e conferma: nasce una sola nota di credito con tutti i DDT del periodo.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Nessun documento con questi criteri.* | Niente da fatturare. | Controlla periodo, registri e stato dei documenti. |
| *Indicare la data iniziale e la data finale.* / *La data finale e' anteriore a quella iniziale.* | Periodo errato. | Correggi le date. |
| *Non e' stato selezionato nessun documento!* | Nessuna spunta. | Spunta almeno un documento. |
| *Indicare la data dei documenti da emettere.* | Manca **Data Documenti**. | Compilala. |
| *La data delle fatture non puo' essere anteriore alla data finale della ricerca* | Fattura datata prima dell'ultimo DDT cercato. | Sposta la data in avanti. |
| *La data delle fatture non appartiene all'esercizio in corso* | Data di un altro anno. | Correggila o cambia esercizio. |
| *Data Iniziale e Data Finale sul filtro di ricerca non possono ricadere in due mesi diversi!* | Controllo di **Controlla Date DDT**. | Fattura un mese per volta. |
| *La data delle fatture non e' compatibile con le date indicate nella ricerca. Deve ricadere nello stesso mese o nel mese successivo.* | Stesso controllo. | Correggi **Data Documenti**. |
| *L'intervallo di date selezionato non sembra congruo con la data di emissione delle fatture. Vuoi continuare?* | Date insolite. | **Continua** solo se sono giuste. |
| *Numero documento iniziale non valido* / *Sezione non impostata* | Parametro mancante. | Compilalo. |
| *La ditta usa gli operatori: indicare l'operatore* | Manca l'**Operatore**. | Sceglilo. |
| *Il campo Registri puo' contenere solo lettere e virgole.* | Registri scritti male. | Scrivi per esempio `A,B`. |
| *Codice IVA esente non impostato o non valido nei parametri della Ditta: impossibile continuare.* | Manca il codice IVA esente. | Completa la [ditta](../archivi/ditte.md). |
| *Emesse &lt;numero&gt; fatture da &lt;numero&gt; documenti.* | Esito. | Leggi le eventuali segnalazioni. |
| *Documento N. &lt;numero&gt;: in uso da un altro posto di lavoro.* | Documento aperto da un collega. | Fallo chiudere e ripeti. |
| *Ordini evasi in parte e non frazionabili, esclusi dall'elenco: &lt;numeri&gt;* | Il cliente non accetta consegne parziali: il resto di quegli ordini non è più atteso. | Se la merce va comunque consegnata, registra un ordine nuovo. |
| *Documento N. &lt;numero&gt;: evaso in parte e non frazionabile, il resto non si fattura.* | L'ordine è cambiato dopo la ricerca. | Come sopra. |
| *Documento N. &lt;numero&gt;: non e' piu' da emettere, lo stato e' cambiato.* | Un collega l'ha già fatturato o annullato. | Premi di nuovo **Cerca Documenti**. |
| *Documento N. &lt;numero&gt;: non resta niente da fatturare.* | Tutte le righe dell'ordine sono già state consegnate. | Apri l'ordine e controlla le righe. |
| *Fattura N. &lt;numero&gt;: emessa ma non contabilizzata (&lt;motivo&gt;)* | La registrazione contabile non è riuscita. | Correggi e usa [Contabilizza](contabilizza.md). |
| *Indicare il cliente concessionario.* | Nota di credito senza concessionario. | Indicalo in **Cliente**. |
| *I documenti del periodo usano piu' di quattro codici IVA diversi: la nota di credito non puo' essere composta.* | Troppe aliquote insieme. | Riduci il periodo. |

## Note

**Quando più documenti finiscono in una fattura sola.** Devono avere la spunta **Raggruppa** (proposta dalla scheda del cliente; per i buoni non serve) e coincidere per cliente, sconto, sezione, causali, agente, banca, pagamento, commessa, centro di costo e destinazione. Per agente e destinazione la ditta può decidere diversamente. Una fattura contiene al massimo quattro codici IVA.

**Che cosa trovi nella fattura.** Ogni gruppo di righe è preceduto dal riferimento al documento di partenza. I DDT sono riportati anche nella fattura elettronica, le bolle no.

**Righe a prezzo zero.** L'esito le segnala: controllale prima di trasmettere.

## Vedi anche

- [Scheda del documento](documento.md)
- [Contabilizza](contabilizza.md)
- [Invio massivo fatture elettroniche](invio-massivo-fatture.md)
- [Dall'ordine alla fattura](../come-si-fa/dall-ordine-alla-fattura.md)
