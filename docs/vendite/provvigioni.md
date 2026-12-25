---
title: Provvigioni
description: "Controllare, calcolare e stampare le provvigioni di agenti e capi area."
percorso: Vendite ▸ Provvigioni Agenti - Capi Area
pagina: ProvvigioniView.vue
---

# Provvigioni

Qui controlli quanto spetta agli agenti e ai capi area sulle vendite, ne correggi gli importi e stampi le distinte.

!!! info "In sintesi"

    - **Dove si trova:** Vendite ▸ Provvigioni Agenti - Capi Area ▸ Gestione Provvigioni, Stampe Provvigioni, Procedure Provvigioni.
    - **Quando si usa:** a fine mese o trimestre, quando si pagano gli agenti.

---

## A cosa serve

La provvigione è la percentuale sulla vendita che spetta all'agente. Il capo area, che coordina più agenti, può averne una sua sullo stesso documento. La parte **maturata** è quella che l'agente ha diritto di riscuotere, perché il cliente ha pagato.

Per esempio: una fattura a ROSSI SRL di 1.000 euro con provvigione al 5% dà 50 euro.

## Prima di cominciare

- Gli [Agenti](../archivi/agenti.md), assegnati ai clienti o ai documenti.
- Le percentuali di provvigione, sull'agente o nei listini.

## La schermata

![Provvigioni: la schermata](../assets/img/vendite/provvigioni.png)

**Gestione Provvigioni** è l'elenco **Provvigioni**, una riga per documento, dal 1° gennaio a oggi. Il doppio clic apre la scheda della provvigione.

## Campi e indicatori

### Elenco e filtri

| Elemento | Descrizione |
|---|---|
| **Data Iniziale**, **Data Finale**, **Registro**, **Num. Doc.**, **Tipo Doc.** | Restringono l'elenco per documento. |
| **Agente**, **Capo Area**, **Cliente** | Restringono per persona. |
| **Saldati** | Documenti pagati dal cliente, non pagati o tutti. |
| **Totale Doc.**, **Totale Merce**, **Imponibile** | Gli importi del documento. |
| **Provv. Agente**, **Provv. C. Area** | La provvigione che spetta. |
| **Maturato Agente**, **Maturato C. Area** | La parte già maturata. |
| **Ult. Incasso** | La data dell'ultimo pagamento del cliente. |

### Scheda della provvigione

| Elemento | Descrizione |
|---|---|
| **Agente** | Obbligatorio. |
| **Capo Area**, **Cliente**, **Data Doc.** | I dati del documento. |
| **Num. Doc.**, **Registro**, **Tipo Doc.** | Non si cambiano dopo il primo salvataggio. |
| **Totale Merce** | La base su cui si calcola la provvigione. |
| **% Provvigione**, **Totale Provvig.** | Scrivi l'una e il programma calcola l'altra. Ci sono per l'agente e per il capo area. |
| **Saldato** | Il documento è stato pagato. |
| **Maturato**, **Imponibile Doc.**, **Ultimo Incasso** | Si leggono soltanto. |

## Pulsanti e comandi

### Procedure Provvigioni

| Comando | Effetto |
|---|---|
| **Attribuzione Automatica Provvigioni Mancanti** | Nel periodo scelto dà la percentuale del listino alle righe rimaste a zero. |
| **Attribuzione Provvigioni per Cliente** | Riscrive la provvigione su tutte le righe con articolo dei documenti di un cliente, anche quelle già compilate. |
| **Ricalcolo Provvigioni** | Rifà le provvigioni partendo dai documenti. |
| **Calcolo Maturato Agenti / Capi Area** | Aggiorna il maturato in base agli incassi. Legge tutto l'archivio: può durare diversi minuti. |

## Come si fa

### Preparare i conteggi di fine periodo

1. Apri **Vendite ▸ Provvigioni Agenti - Capi Area ▸ Stampe Provvigioni** e scegli **Controllo Provvigioni Anomale**: elenca le righe dei documenti con provvigione a zero o quasi.
2. Se ce ne sono, apri **Procedure Provvigioni** ed esegui **Attribuzione Automatica Provvigioni Mancanti**.
3. Esegui **Calcolo Maturato Agenti / Capi Area**.
4. Torna alle stampe e scegli **Distinta Provvigioni Agenti**.
5. Indica periodo e agente e premi **Stampa**: si apre il PDF da consegnare.

### Correggere una provvigione

1. In **Gestione Provvigioni** apri la riga con il doppio clic.
2. Cambia la percentuale o l'importo.
3. Salva: la riga dell'elenco mostra il nuovo valore.

### Stampe Provvigioni

| Stampa | Che cosa contiene |
|---|---|
| **Distinta Provvigioni Agenti**, **Distinta Provvigioni Capi Area** | Le provvigioni del periodo. Senza codice escono tutti. |
| **Totali Provvigioni Agenti**, **Totali Provvigioni Capi Area** | Il riepilogo dell'anno di una sola persona: il codice è obbligatorio. |
| **Controllo Provvigioni Anomale** | Le righe di documento con provvigione inferiore all'1%. |

Il **Formato** decide il dettaglio della distinta: **SINTETICO** una riga per documento, **DETTAGLIATO** le righe dei documenti, **RAGGRUPPATO x AGENTE** (o **RAGGRUPPATO x CAPO AREA**) un blocco per persona. Le date di saldo filtrano per giorno di pagamento.

### Eseguire una procedura

1. Apri **Vendite ▸ Provvigioni Agenti - Capi Area ▸ Procedure Provvigioni**.
2. Scegli la procedura e compila i campi. Per **Attribuzione Provvigioni per Cliente** indica il cliente e le percentuali di **Vendite Normali**, **Vendite Trasfert**, **Conto Servizi** e **Delivery**.
3. Premi **Esegui** e conferma.
4. Leggi l'esito: quanti documenti sono stati letti e quanti aggiornati.

!!! warning "Le procedure scrivono in archivio"

    I valori precedenti non si recuperano. In particolare **Attribuzione Provvigioni per Cliente** sostituisce anche le percentuali corrette a mano, e una percentuale lasciata a zero azzera le righe di quel tipo di vendita.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Indicare l'agente: una provvigione senza agente non si puo' salvare.* | Manca l'agente. | Indicalo. |
| *Il riepilogo si stampa per un agente solo: indicare l'agente.* | I totali vogliono un codice. | Indica l'agente. |
| *Il riepilogo si stampa per un capo area solo: indicare il capo area.* | Come sopra, per il capo area. | Indica il capo area. |
| *Indicare la data iniziale.* | Manca una data. | Compilala. |
| *La data finale deve essere maggiore o uguale a quella iniziale.* | Periodo rovesciato. | Correggi le date. |
| *La procedura lavora su un cliente solo: indicare il cliente.* | Manca il cliente. | Indicalo. |
| *Confermi il ricalcolo delle provvigioni?* | Stai per riscrivere le provvigioni. | Conferma solo se vuoi sostituirle. |

## Note

Il maturato non si aggiorna da solo: dopo aver registrato gli incassi esegui il calcolo del maturato.

## Vedi anche

- [Agenti](../archivi/agenti.md)
- [Listini di vendita](../archivi/listini-vendita.md)
- [Scadenziario](../scadenze/scadenziario.md)
