---
title: Scheda della scadenza
description: "La scheda di una scadenza cliente o fornitore: inserirla, correggerla e consultarla."
percorso: "Scadenze ▸ Scadenziario Clienti ▸ Scadenziario Clienti ▸ Nuova o Modifica"
pagina: ScadenzeClientiEdit.vue
---

# Scheda della scadenza

La scheda di una singola scadenza cliente o fornitore.

!!! info "In sintesi"

    - **Dove si trova:** [Scadenziario](scadenziario.md) di clienti o fornitori ▸ **Nuova** o **Modifica**
    - **Quando si usa:** per inserire o correggere una scadenza.

---

## A cosa serve

Concordi con un cliente di spostare il pagamento: apri la scadenza, cambi **Data Scadenza** e salvi. Per incassarla usa **Incassa** nell'[elenco](scadenziario.md).

## Prima di cominciare

- Il [cliente](../archivi/clienti.md) o il [fornitore](../archivi/fornitori.md) deve essere registrato.

## La schermata

![Scheda della scadenza: la schermata](../assets/img/scadenze/scadenza.png)

La testata con numero e stato, poi i riquadri dell'intestatario, **Documento**, **Scadenza** e, quando serve, **Giro a Fornitore**.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| Etichette in testata | *nuova*, **INCASSATA** o **PAGATA** con la data, **CONTABILIZZATA**, **IN ATTESA ASSEGNO** (incassata con un assegno non ancora versato), **INSOLUTO**. |
| **Numero**, **Descrizione** | La descrizione è obbligatoria. |
| **Cliente** / **Fornitore** | Obbligatorio; propone il suo pagamento e la sua banca. |
| **Agente** | Solo per i clienti. |
| **Destinazione** | Con indirizzo e città. |
| **N. Documento**, **Data**, **Protocollo**, **Importo Documento** | Il documento di origine. |
| **Pagamento**, **Tipo**, **Banca Appog.** | Modalità e banca. |
| **Data Scadenza**, **Emessa il**, **Sezione** | Obbligatori. |
| **Rata** … **di** | Numero della rata e totale delle rate. |
| **Tipo** | ACCONTO o SALDO. |
| **Importo**, **Data Originale** | Importo da incassare o pagare. |
| **Insoluto** | Segna la scadenza come insoluta. |
| **Fornitore Giro**, **Data Giro** | Solo per i clienti con tratta o assegno: si indicano insieme. |

Una scadenza incassata o pagata è in sola lettura, tranne il numero della rata.

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Elenco** | Torna allo scadenziario. |
| **Ricarica** | Rilegge scartando le modifiche. |
| **Nuova** | Nuova scadenza. |
| **Salva** | Salva. |

## Come si fa

### Inserire una scadenza

1. Nell'elenco premi **Nuova**.
2. Scrivi la **Descrizione** e scegli il cliente o il fornitore.
3. Indica **Data Scadenza**, **Emessa il**, **Sezione** e **Importo**.
4. Premi **Salva**: compare la conferma e la scheda torna vuota per la successiva.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Indicare la descrizione della scadenza.* | Manca la descrizione. | Scrivila. |
| *Indicare il cliente.* / *Indicare il fornitore.* | Manca l'intestatario. | Sceglilo. |
| *Indicare la data della scadenza.* / *Indicare la data di emissione.* | Data mancante. | Compilala. |
| *Indicare la sezione.* | Manca la sezione. | Sceglila. |
| *Il numero della rata supera il totale delle rate.* | Rate incoerenti. | Correggi **Rata**. |
| *Indicare la data del giro.* / *Indicare il fornitore del giro.* | Giro incompleto. | Indicali entrambi o nessuno. |
| *Il cliente selezionato risulta cessato: non si possono inserire scadenze.* | Cliente cessato su scadenza nuova. | Scegline un altro. |
| *Il cliente selezionato risulta cessato!* … *Vuoi continuare?* | Modifica di un cliente cessato. | **Sì** per salvare. |
| *Il record è stato modificato da un altro nodo della rete.* | Un altro utente l'ha cambiata. | Premi **Ricarica** e ripeti. |

## Note

Nessuna nota.

## Vedi anche

- [Scadenziario](scadenziario.md)
- [Distinte](distinte.md)
