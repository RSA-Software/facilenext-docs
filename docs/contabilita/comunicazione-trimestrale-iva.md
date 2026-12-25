---
title: Comunicazione Trimestrale Operaz. IVA
description: "Prepara il file XML della comunicazione delle liquidazioni periodiche IVA."
percorso: "Contabilità ▸ Comunicazione Operaz. ▸ Comunicazione Trimestrale Operaz. IVA"
pagina: ComunicazioneTrimestraleIva.vue
---

# Comunicazione Trimestrale Operaz. IVA

Prepara il file della comunicazione delle liquidazioni periodiche IVA da trasmettere all'Agenzia delle Entrate.

!!! info "In sintesi"

    - **Dove si trova:** Contabilità ▸ Comunicazione Operaz. ▸ Comunicazione Trimestrale Operaz. IVA.
    - **Quando si usa:** ogni trimestre, dopo aver salvato le liquidazioni IVA del periodo.

---

## A cosa serve

La comunicazione riprende le liquidazioni già salvate, senza ricalcolarle. Per esempio, a maggio scegli il primo trimestre: se le liquidazioni di gennaio, febbraio e marzo sono pronte, premi **Genera XML** e ottieni il file da trasmettere.

Il programma prepara il file ma non lo invia.

## Prima di cominciare

- Le [liquidazioni IVA](liquidazione-iva.md) di tutto il trimestre devono essere salvate.
- Nella [ditta](../archivi/ditte.md) devono esserci partita IVA, codice fiscale e nazione.

## La schermata

![Comunicazione Trimestrale Operaz. IVA: la schermata](../assets/img/contabilita/comunicazione-trimestrale-iva.png)

In alto l'indicazione **Liquidazioni pronte** o **Liquidazioni mancanti**; poi i riquadri del periodo, dell'intestazione, del frontespizio e delle opzioni; in basso la griglia **Moduli della Comunicazione**.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Anno** | Quello di esercizio; non si cambia. |
| **Trimestre** | Il trimestre da comunicare. |
| **Progressivo** | Numero del file; sale di uno a ogni generazione. |
| **Regime** | Mensile (tre moduli) o trimestrale (un modulo), secondo la ditta. |
| **Cod. Fisc. Dichiarante**, **Carica** | Chi firma la comunicazione e in quale veste. Vuoti se dichiara il titolare. |
| **Codice Fiscale Ditta**, **Partita IVA Ditta** | Dalla ditta, in sola lettura. |
| **P.IVA Controllante** | Per le liquidazioni di gruppo. |
| **Ultimo Mese** | Da 1 a 12, 13 o 99. |
| **Cod. Fisc. Società** | Obbligatorio con carica 9. |
| **Cod. Fisc. Intermediario**, **Impegno Presentazione**, **Data Impegno** | Da compilare insieme, se trasmette un intermediario. |
| **Liquidazione di Gruppo**, **Presenza Firma**, **Presenza Firma Intermediario**, **Conferma Anomalia** | Opzioni del modello. |
| Griglia **Moduli della Comunicazione** | Un rigo per periodo, con i righi da **VP2** a **VP14**. La colonna **Liquidazione** dice se è pronta, *MANCANTE* o *FORMATO VECCHIO*. |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Genera XML** | Controlla i dati e scarica il file. |
| **Stampa Liquidazione** | Stampa il modello delle liquidazioni del trimestre. |

## Come si fa

### Preparare il file

1. Scegli il **Trimestre**.
2. Controlla che compaia **Liquidazioni pronte**.
3. Compila dichiarante e, se serve, intermediario.
4. Premi **Genera XML**: il browser scarica il file e il **Progressivo** sale di uno.
5. Trasmetti il file all'Agenzia delle Entrate, direttamente o tramite il consulente.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Liquidazione da inviare non trovata in archivio! Fare la liquidazione periodica.* | Manca la liquidazione di un mese o del trimestre. | Salvala in [Liquidazione IVA](liquidazione-iva.md). |
| *La liquidazione periodica non è nel formato richiesto! Annullare la liquidazione e rifarla.* | Liquidazione salvata con un formato superato. | In [Liquidazione IVA](liquidazione-iva.md) eliminala e salvala di nuovo. |
| *Impostare la partita iva sulla ditta!* / *Impostare codice nazione sulla ditta (IT - Italia)!* / *Codice Fiscale ditta non impostato o non valido!* | Dati della ditta incompleti. | Completali nella [ditta](../archivi/ditte.md). |
| *Codice Fiscale Dichiarante non valido!* | Codice fiscale errato. | Correggilo. |
| *Codice carica obbligatorio se presente il Codice Fiscale Dichiarante!* | Dichiarante senza carica. | Scegli la **Carica**. |
| *Codice Fiscale Dichiarante obbligatorio per i contribuenti diversi dalle persone fisiche!* | La ditta è una società. | Indica il codice fiscale di chi firma. |
| *Codice Fiscale Società obbligatorio in presenza di Codice carica pari a 9!* | Carica 9 senza società. | Compila **Cod. Fisc. Società**. |
| *Impegno presentazione obbligatorio in presenza del Codice Fiscale Intermediario!* / *Codice Fiscale Intermediario obbligatorio in presenza di impegno presentazione!* / *Data Impegno presentazione obbligatorio in presenza del Codice Fiscale Intermediario!* | Dati dell'intermediario incompleti. | Compila tutti e tre i campi, o nessuno. |
| *Valori ammessi da 1 a 12, 13 e 99!* | **Ultimo Mese** errato. | Correggilo. |

## Note

Se salvi una liquidazione mentre questa schermata è già aperta, al ritorno sulla scheda i moduli si aggiornano da soli e i dati che avevi compilato restano.

## Vedi anche

- [Liquidazione IVA](liquidazione-iva.md)
- [Stampe Contabili](stampe-contabili.md)
