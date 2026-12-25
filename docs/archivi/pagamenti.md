---
title: Pagamenti
description: "Le condizioni di pagamento: tipo, numero di rate e calcolo delle scadenze."
percorso: Archivi ▸ Pagamenti
pagina: PagamentiView.vue
---

# Pagamenti

Definisce le condizioni di pagamento da usare con clienti e fornitori. Da qui il programma calcola le scadenze.

!!! info "In sintesi"

    - **Dove si trova:** Archivi ▸ Pagamenti
    - **Quando si usa:** nella prima configurazione e quando concordi una condizione nuova

---

## A cosa serve

Per «RI.BA. 30/60 giorni fine mese» crei un pagamento con **Tipo Pagamento** *RI.BA.*, **Tipo Scadenza** *FINE MESE*, **N° Rate** 2, **Inizio Scadenza** 30 e **Periodicità** 30. Ogni fattura con quel codice genera da sola due scadenze.

## Prima di cominciare

*Nessun prerequisito.*

## La schermata

![Pagamenti: la schermata](../assets/img/archivi/pagamenti.png)

L'elenco mostra **Codice**, **Descrizione**, **Tipo Pagamento**, **Tipo Scadenza**, **Rate**, **Giorni Inizio Scad.** e **Periodicità**. La scheda si apre in una finestra.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Codice**, **Descrizione** | Obbligatori. La descrizione compare sui documenti. |
| **Cod. Aggancio** | Codice di riconoscimento negli scambi di dati con altri archivi. |
| **Tipo Pagamento** | Lo strumento: per esempio RIMESSA DIRETTA, RI.BA., ASSEGNO, CONTANTI, BONIFICO, CARTA DI PAGAMENTO, SEPA DIRECT DEBIT, PAGO PA. |
| **Tipo Scadenza** | Da dove si contano i giorni: DATA FATTURA, FINE MESE o DATA DIVERSA. |
| **N° Rate** | Quante scadenze generare. |
| **Inizio Scadenza** | Giorni dalla fattura alla prima rata. |
| **Periodicità** | Giorni fra una rata e l'altra. |
| **1° Mese Escluso**, **2° Mese Escluso**, **3° Mese Escluso** | I mesi in cui il cliente non paga, per esempio agosto. |
| **Tratta IVA** | Come dividere l'IVA fra le rate: vedi la nota in fondo. |
| **Nota "Assolve agli obblighi di cui all'art. 62 co. 1 D.L. 24/1/2012 n. 1, convertito con..."** | Riporta la nota sui documenti: serve per la cessione di prodotti agricoli e alimentari. |
| **Spese Bolli**, **Commissioni Bancarie** | Le spese legate al pagamento. |
| **Addebita in fattura** | Accanto a ciascuna spesa: la mette a carico del cliente. |

## Pulsanti e comandi

I comandi dell'elenco sono descritti in [Finestra di lavoro](../introduzione/finestra-di-lavoro.md).

| Comando | Effetto |
|---|---|
| **Salva** ++f2++ | Registra il pagamento. Dopo un inserimento la finestra resta aperta con il codice successivo. |
| **Annulla** | Chiude senza salvare. |

## Come si fa

### Creare una condizione di pagamento

1. Premi **Aggiungi** e scrivi la **Descrizione**.
2. Scegli **Tipo Pagamento** e **Tipo Scadenza**.
3. Compila **N° Rate**, **Inizio Scadenza** e **Periodicità**.
4. Se serve, indica i mesi esclusi.
5. Premi **Salva**: il pagamento si può scegliere in clienti, fornitori e documenti.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *In archivio esiste già un record con lo stesso codice.* | Hai scritto un codice già usato. | Scegline un altro. |
| *Il codice &lt;numero&gt; non era più disponibile: i dati sono stati salvati con il codice &lt;numero&gt;.* | Mentre compilavi, un altro utente ha usato il codice proposto. | Prendi nota del codice nuovo. |
| *Non è possibile eliminare il record.* | Il pagamento è usato da clienti, fornitori, documenti, prima nota o scadenze. | Lascialo in archivio. |

## Note

Con una fattura di 1.000 euro più 220 di IVA e due rate, **Tratta IVA** dà questi importi:

| Scelta | Rate |
|---|---|
| **No Tratta** | 610 + 610: il totale diviso in parti uguali. |
| **Prima Rata** | 720 + 500: l'IVA tutta sulla prima. |
| **Si Tratta** | 220 + 500 + 500: una rata in più, per prima, con la sola IVA. |

- Cambiando un pagamento, le scadenze già generate restano come sono.

## Vedi anche

- [Scadenziario](../scadenze/scadenziario.md)
- [Clienti](clienti.md)
- [Banche](banche.md)
