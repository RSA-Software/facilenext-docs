---
title: Spesometro
description: "I dati delle fatture emesse e ricevute di un periodo, con il file per l'Agenzia delle Entrate."
percorso: "Contabilità ▸ Comunicazione Operaz. ▸ Spesometro"
pagina: Spesometro.vue
---

# Spesometro

Raccoglie i documenti emessi e ricevuti di un periodo, segnala quelli con dati fiscali incompleti e prepara il file della comunicazione dei dati delle fatture.

!!! info "In sintesi"

    - **Dove si trova:** Contabilità ▸ Comunicazione Operaz. ▸ Spesometro.
    - **Quando si usa:** solo per gli anni precedenti al 2019, per controllare i dati fiscali dei documenti e preparare il file.

---

!!! warning "Solo per gli anni fino al 2018"

    La comunicazione dei dati delle fatture è stata abolita dal 2019. Questa schermata serve solo per gli anni precedenti; il programma non blocca gli anni successivi.

## A cosa serve

Per esempio, scegli il primo trimestre: l'elenco mostra tutte le fatture emesse e ricevute, con in rosso quelle di un cliente senza partita IVA. Correggi l'anagrafica, ricalcoli e generi il file.

Il programma prepara il file ma non lo invia.

## Prima di cominciare

- Le fatture del periodo registrate in [Gestione Prima Nota](prima-nota.md).
- Codice fiscale e nazione impostati nella [ditta](../archivi/ditte.md).

## La schermata

![Spesometro: la schermata](../assets/img/contabilita/spesometro.png)

In alto il periodo; al centro le pagine **Doc. Emessi (DTE)** e **Doc. Ricevuti (DTR)**; in fondo il numero dei documenti inclusi ed esclusi e i totali.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Anno** | Quello di esercizio; non si cambia. |
| **Periodo** | Trimestre o semestre (per il 2017 solo i semestri). |
| **Sel.** | SI se il documento entra nel file, NO se è escluso. |
| **Codice**, **Descrizione**, **Partita IVA**, **Codice Fiscale** | Il cliente o il fornitore. |
| **Imponibile**, **Imposta**, **Totale**, **Data Reg.**, **Num. Doc.**, **Data Doc.**, **Tipo Doc.** | Dati del documento. |
| **Stato** | Che cosa manca o non è valido. |
| **Mov. Prima Nota** | Il numero della registrazione. |
| Riga barrata | Documento escluso. |
| Riga rossa | Documento con una segnalazione. |
| **Documenti Inclusi**, **Esclusi**, **Imponibile**, **Imposta**, **Totale** | Riepilogo in fondo. |

Su schermi stretti alcune colonne non compaiono.

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Calcola** | Rilegge i documenti del periodo; parte da solo quando cambi periodo. |
| **File Agenzia** | Apre la finestra per generare il file. |
| **Cliente** / **Fornitore** | Apre l'anagrafica della riga. |
| **Prima Nota** | Apre la registrazione della riga. |
| **Esporta** | Esporta l'elenco. |
| Doppio clic su una riga | Esclude il documento, o lo include di nuovo. |

## Come si fa

### Controllare i documenti

1. Scegli il **Periodo**: gli elenchi si riempiono.
2. Cerca le righe rosse e leggi la colonna **Stato**.
3. Premi **Cliente**, **Fornitore** o **Prima Nota** e correggi il dato.
4. Premi **Calcola**: la segnalazione sparisce.

### Generare il file

1. Premi **File Agenzia**.
2. Compila **Cod. Fisc. Dichiarante** e **Carica**, se servono.
3. Scegli il **Periodo** e il **Tipo**: fatture emesse, fatture ricevute o annullamento di una trasmissione già fatta (in questo caso indica **File ID da Annullare**).
4. Premi **Genera File**: il browser scarica il file. Se ci sono dati da correggere si apre anche l'elenco delle segnalazioni.

Con delle segnalazioni il file viene prodotto lo stesso, ma il **Progressivo** non avanza: correggi i dati e generalo di nuovo prima di trasmetterlo.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Selezionare il periodo!* | Periodo non scelto. | Scegli il **Periodo**. |
| *File correttamente generato!* | Operazione riuscita. | Trasmetti il file. |
| *Se viene indicato il Codice Fiscale e' necessario indicare la carica!* | Dichiarante senza carica. | Scegli la **Carica**. |
| *Indicare il periodo dei documenti da trasmettere!* / *Indicare il tipo di documenti da trasmettere!* | Scelta mancante. | Completala. |
| *Indicare il File ID da annullare!* | Annullamento senza identificativo. | Scrivi quello ricevuto alla trasmissione. |
| *Codice Nazione Ditta non valido!* / *Manca codice fiscale ditta!* / *Codice fiscale ditta non valido!* | Dati della ditta incompleti. | Correggili nella [ditta](../archivi/ditte.md). |
| *Mancano la partita IVA e il codice Fiscale* / *Manca la partita IVA* / *Partita IVA non valida* / *Codice Fiscale non valido* / *Codice Nazione non valido* / *Manca la provincia* (colonna **Stato**) | Anagrafica incompleta. | Correggi il cliente o il fornitore. |
| *Impostare tipo documento sulla causale contabile* / *Tipo documento non ammissibile* | La causale non dice che tipo di documento è. | Correggi la [causale contabile](../archivi/causali-contabili.md). |
| *Manca Numero documento* / *Data documento non valida* / *Data Registrazione non valida* | Registrazione incompleta. | Correggi la registrazione. |

## Note

Restano fuori le registrazioni con **Escludi da Spesometro**, le [sezioni](../archivi/sezioni.md) escluse e i clienti e fornitori esclusi dagli elenchi IVA.

## Vedi anche

- [Gestione Prima Nota](prima-nota.md)
- [Gestione Aggregazioni](aggregazioni.md)
