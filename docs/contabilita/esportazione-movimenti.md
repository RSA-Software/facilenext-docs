---
title: Esportazione Movimenti
description: "Prepara i file dei movimenti contabili per il programma del consulente."
percorso: "Contabilità ▸ Esportazione Movimenti"
pagina: EsportazioneMovimenti.vue
---

# Esportazione Movimenti

Prepara i file dei movimenti di prima nota nel formato del programma usato dal consulente: SISPAC, TeamSystem, IPSOA o PROFIS SQL.

!!! info "In sintesi"

    - **Dove si trova:** Contabilità ▸ Esportazione Movimenti.
    - **Quando si usa:** quando il consulente ti chiede i movimenti del mese o del trimestre.

---

## A cosa serve

Per esempio, a inizio mese scegli **TeamSystem**, indichi il mese precedente e consegni al consulente il file prodotto. I movimenti esportati vengono segnati, così la volta dopo partono solo quelli nuovi.

## Prima di cominciare

- Chiedi al consulente quale formato gli serve.
- Controlla le [Squadrature Movimenti](squadrature-movimenti.md) del periodo.
- Per PROFIS SQL servono i codici dell'attività e del piano dei conti nella configurazione, e partita IVA e codice fiscale nella [ditta](../archivi/ditte.md).

## La schermata

![Esportazione Movimenti: la schermata](../assets/img/contabilita/esportazione-movimenti.png)

A sinistra l'elenco dei formati, con la casella **Cerca uno studio…**; a destra i filtri e, dopo l'esportazione, l'esito con i file da scaricare.

## Campi e indicatori

| Formato | Che cosa esce |
|---|---|
| **SISPAC** | Un file compresso. Se c'è anche una sola segnalazione non esce niente. |
| **TeamSystem** | Un file compresso per sezione. Con sezione zero lavora sulle sezioni da 1 a 10 e si ferma alla prima con una segnalazione. |
| **IPSOA** | Due file di testo, clienti e movimenti. Solo Registro Vendite; i fornitori non escono. |
| **PROFIS SQL** | Due file di testo, anagrafiche e movimenti. Solo Registro Vendite. |

| Elemento | Descrizione |
|---|---|
| **Dal Numero**, **Al Numero** | Intervallo di registrazioni. |
| **Data Iniziale**, **Data Finale** | Periodo. |
| **Causale**, **Sezione** | Restringono l'esportazione. |
| **Registri da Esportare** | **Registro Acquisti**, **Registro Vendite**, **Registro Corrispettivi**, **Giornale**. |
| **Includi Movimenti già esportati** | Rimanda anche i movimenti già consegnati. Disponibile solo in assistenza. |
| **Marca i movimenti come esportati** | Toglila per un giro di prova. |
| **Movimenti letti**, **Esportati**, **Marcati** | Esito dell'esportazione. |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Esporta** | Produce i file. |
| **Esp. Excel** | Esporta in Excel gli stessi movimenti, senza segnarli. |
| **Aggiorna** | Rilegge numeri e date proposti. |
| **Azzera** | Riporta i filtri ai valori di partenza. |
| **Scarica** | Salva sul computer un file prodotto. |

## Come si fa

### Esportare i movimenti del mese

1. Scegli il formato.
2. Indica il periodo e spunta i registri.
3. Premi **Esporta** e conferma.
4. Leggi le segnalazioni, se ce ne sono.
5. Premi **Scarica** accanto a ogni file: lo trovi fra i file scaricati dal browser.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Indichi il numero finale dei movimenti da esportare.* / *Il numero finale non può essere minore di quello iniziale.* | Intervallo di numeri errato. | Correggilo. |
| *Indichi la data iniziale.* / *Indichi la data finale.* / *La data finale non può essere minore di quella iniziale.* | Periodo errato. | Correggilo. |
| *Nessun tipo di movimento selezionato!* | Nessun registro spuntato. | Spuntane almeno uno. |
| *Confermi l’Esportazione?* | Conferma prima di partire. | Conferma se i filtri sono giusti. |
| *Nessun movimento da esportare con i filtri scelti.* | Periodo vuoto o già esportato. | Controlla i filtri. |
| *Sezione non valida: indicare un valore da 0 a 10.* | Sezione errata. | Correggila. |
| *Per IPSOA e PROFIS si esporta il solo Registro Vendite.* | Altri registri spuntati. | Lascia solo **Registro Vendite**. |
| *Operazione Annullata* | Esportazione interrotta. | Leggi le segnalazioni e ripeti. |
| *Impossibile generare l'Excel dei movimenti.* | Esportazione non riuscita. | Riprova. |

## Note

!!! warning

    Il segno di movimento esportato non si toglie. Se poi correggi una di quelle registrazioni il programma ti avvisa: comunica la modifica al consulente.

## Vedi anche

- [Gestione Prima Nota](prima-nota.md)
- [Squadrature Movimenti](squadrature-movimenti.md)
