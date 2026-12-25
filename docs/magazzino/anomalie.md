---
title: Anomalie
description: "Documenti di anomalia sulla merce: contestazioni ai fornitori e anomalie sui documenti interni."
percorso: Magazzino ▸ Anomalie Carichi Merci su Punti Vendita
pagina: GestioneAnomalieCarichiView.vue
---

# Anomalie

Raccoglie le differenze fra ciò che doveva arrivare e ciò che è arrivato: con i fornitori, per i carichi, e con i clienti, per i documenti interni.

!!! info "In sintesi"

    - **Dove si trova:** menu **Magazzino** ▸ **Anomalie Carichi Merci su Punti Vendita** o **Anomalie Documenti Interni**
    - **Quando si usa:** per seguire una contestazione finché non è risolta

---

## A cosa serve

Un'anomalia è un documento con le righe che non tornano, per esempio 5 pezzi fatturati ma non consegnati. Ha uno **Stato Anomalia** che dice se la questione è ancora aperta.

- Le **anomalie sui carichi** sono intestate a un fornitore. Nascono chiudendo la verifica in [Controllo Merci in Entrata](controllo-merci.md), oppure a mano.
- Le **anomalie interne** sono intestate a un cliente, si inseriscono solo a mano e non si contabilizzano.

## La schermata

![Anomalie: la schermata](../assets/img/magazzino/anomalie.png)

Le due voci **Gestione** aprono lo stesso tipo di elenco, uno per i carichi e uno per i documenti interni. In alto ci sono i filtri per stato, con il numero di documenti di ciascuno; in basso i **Documenti estratti** e il **Totale**. Una riga gialla è un'anomalia contabilizzata ma ancora da risolvere.

La scheda dell'anomalia è quella dei [documenti di vendita](../vendite/documento.md).

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Dal**, **Al** | Il periodo: in partenza gli ultimi 30 giorni. |
| **Contiene** | Cerca un testo nei documenti. |
| **Numero**, **Anno**, **Data** | Gli estremi dell'anomalia. |
| **Fornitore** o **Cliente**, **Rag. Sociale** | L'intestatario. |
| **Oggetto** | L'argomento. |
| **Tot. da Pagare**, **Totale** | Gli importi. |
| **Commessa** (carichi) o **Agente** (interne) | Il riferimento del documento. |
| **Stato Anomalia** | `DA RISOLVERE`, `PARZIALMENTE RISOLTA`, `RISOLTA`. |
| **Stato** | `SALVATA`, `STAMPATA`, `ANNULLATA`, `CONTABIL.` |
| **Sync** | Se il documento è già passato alla sincronizzazione con le altre sedi. |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Nuova**, **Modifica**, **Elimina** | Gestiscono il documento. |
| **Stampa**, **Email** | Stampano l'anomalia o la mandano per email. |
| **Mod. Fornitore** o **Mod. Cliente** | Apre la scheda dell'intestatario. |
| **Esp. Excel** | Scarica l'elenco. |
| **Forza Invio** | Rimette l'anomalia fra quelle da sincronizzare, dopo conferma. |

## Come si fa

### Contestare una differenza al fornitore

1. Apri **Magazzino** ▸ **Anomalie Carichi Merci su Punti Vendita** ▸ **Gestione**.
2. Clicca l'anomalia nata dalla verifica, oppure premi **Nuova** e compilala.
3. Controlla le righe.
4. Premi **Email** o **Stampa** per mandarla al fornitore.
5. Quando la questione è chiusa premi **Modifica** e cambia **Stato Anomalia** in `RISOLTA`: l'elenco mostra il nuovo stato.

### Riepilogo

1. Apri **Riepilogo** nel menu delle anomalie sui carichi o in quello delle anomalie interne.
2. Indica **Da Data** e **A Data**.
3. Restringi con **Stato Documento**, **Stato Anomalia**, **Registro**, **Fornitore** o **Cliente**, **Destinazione**, **Cat. Econom.**, **Agente**, **Operatore** e **Gruppo**. **Gruppo** accetta i caratteri jolly `*` e `?`.
4. Premi **Stampa**: si apre l'elenco delle anomalie.

### Contabilizza

La voce **Contabilizza** c'è solo per le anomalie sui carichi. Trasforma i documenti in registrazioni di prima nota e funziona come [Contabilizza](../vendite/contabilizza.md) dei documenti di vendita.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Vuoi rimandare l'anomalia n. &lt;numero&gt; alla prossima sincronizzazione?* | Hai premuto **Forza Invio**. | Conferma se l'altra sede non l'ha ricevuta. |
| *Non ci sono anomalie in archivio per l'anno &lt;anno&gt;: la stampa uscirebbe vuota.* | Nessuna anomalia nell'anno. Per quelle interne il testo dice *anomalie interne*. | Controlla l'anno di lavoro. |
| *Indicare la data iniziale.* | Manca il periodo del riepilogo. | Compilalo. |
| *La data finale deve essere maggiore o uguale a quella iniziale.* | Le date sono invertite. | Correggile. |

## Vedi anche

- [Controllo Merci in Entrata](controllo-merci.md)
- [Documento di vendita](../vendite/documento.md)
