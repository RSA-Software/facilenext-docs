---
title: Gestione Aggregazioni
description: "Raccoglie sotto un contratto le fatture di uno stesso cliente o fornitore."
percorso: "Contabilità ▸ Comunicazione Operaz. ▸ Gestione Aggregazioni"
pagina: AggregazioniView.vue
---

# Gestione Aggregazioni

Raccoglie in un'unica aggregazione le fatture e le note di variazione che riguardano lo stesso contratto con un cliente o un fornitore.

!!! info "In sintesi"

    - **Dove si trova:** Contabilità ▸ Comunicazione Operaz. ▸ Gestione Aggregazioni.
    - **Quando si usa:** quando un contratto è fatturato in più documenti e vanno comunicati insieme.

---

## A cosa serve

Per esempio, ROSSI SRL ti ha affidato una fornitura annuale fatturata in quattro rate: crei un'aggregazione intestata al cliente, colleghi le quattro fatture e ne vedi il totale complessivo.

## Prima di cominciare

- Le fatture registrate in [Gestione Prima Nota](prima-nota.md).

## La schermata

![Gestione Aggregazioni: la schermata](../assets/img/contabilita/aggregazioni.png)

L'elenco delle aggregazioni con intestatario, anni, numero di documenti e importo. La scheda ha in alto i dati generali e sotto due linguette: **Impostazioni** e, dopo il primo salvataggio, **Documenti**.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Codice** | Numero dell'aggregazione. |
| **Anno Apertura**, **Anno Chiusura** | Durata. L'anno di chiusura compare dopo il salvataggio; vuoto = ancora aperta. |
| **Intestata a** | Cliente o fornitore. |
| **Descrizione**, **Descrizione (2ª riga)** | Per esempio l'oggetto del contratto. |
| **Controllo Soglia** | *1 - SOGLIA ANNUA MINIMA CONTRATTO*, *2 - IMPORTO COMPLESSIVO AGGREGAZIONE*, *3 - NESSUN CONTROLLO*: come confrontare gli importi con la soglia della comunicazione. |
| **Raggruppa Operazioni** | *1 - SOLARE*, *2 - TUTTI I DOCUMENTI*, *3 - NESSUNO*. |
| **Modalità Pagamento** | Importo non frazionato, frazionato o corrispettivi periodici. |
| **Anno Comunicazione** | Solo raggruppando tutti i documenti: l'anno in cui comunicarli. |
| Fatture, note di variazione e totale | **Imponibile**, **IVA** e **Importo** dei documenti collegati, ricalcolati a ogni salvataggio. |

Dopo il primo salvataggio codice, anno di apertura e intestatario non si cambiano più.

## Pulsanti e comandi

Nella linguetta **Documenti**:

| Comando | Effetto |
|---|---|
| **Collega** | Aggiunge all'aggregazione i movimenti selezionati. |
| **Scollega** | Li toglie. |
| **Accoppia** | Indica la fattura d'origine di una nota di variazione. |
| **Separa** | Toglie quel legame. |

## Come si fa

### Creare un'aggregazione

1. Dall'elenco premi **Aggiungi**.
2. Compila codice, anno, intestatario e **Descrizione**.
3. Controlla la linguetta **Impostazioni** e salva: compare la linguetta **Documenti**.
4. In **Documenti** seleziona i movimenti e premi **Collega**: la colonna **Aggregazione** mostra il codice.

### Accoppiare una nota di variazione

1. In **Documenti** seleziona la nota di variazione collegata.
2. Premi **Accoppia**.
3. Scrivi **Num. Documento** e **Data Documento** della fattura d'origine.
4. Conferma: gli estremi compaiono sulla riga.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Indicare il codice dell'aggregazione.* | **Codice** è vuoto. | Compilalo. |
| *L'anno di apertura non può essere precedente al 2010.* | **Anno Apertura** mancante o errato. | Correggilo. |
| *L'anno di chiusura non può essere precedente a quello di apertura.* | Anni invertiti. | Correggi **Anno Chiusura**. |
| *Indicare la descrizione dell'aggregazione.* | **Descrizione** è vuota. | Compilala. |
| *Indicare il cliente a cui è intestata l'aggregazione.* / *Indicare il fornitore a cui è intestata l'aggregazione.* | Manca l'intestatario. | Sceglilo. |
| *Selezionare almeno un movimento.* | Nessuna riga selezionata. | Seleziona i movimenti. |
| *Selezionare una nota di variazione legata all' aggregazione !* | La riga non è una nota di variazione collegata. | Scegline una collegata. |
| *Deve essere selezionata una Nota di variazione!* | **Separa** con nessuna o più righe. | Seleziona una sola riga. |
| *Il controllo soglia assumerà il valore 2 - IMPORTO COMPLESSIVO AGGREGAZIONE* | Hai scelto di raggruppare tutti i documenti con la soglia annua. | Nessuna azione: il programma ha corretto la scelta. |
| *L'anno della comunicazione deve cadere fra l'anno di apertura e quello di chiusura.* | Anno incoerente. | Correggi **Anno Comunicazione**. |

## Note

!!! warning

    Salvando si scollegano i documenti che non rientrano più nei criteri dell'aggregazione, per esempio dopo aver cambiato l'anno di chiusura.

## Vedi anche

- [Spesometro](spesometro.md)
- [Gestione Prima Nota](prima-nota.md)
