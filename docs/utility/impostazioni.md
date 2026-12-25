---
title: Impostazioni
description: "Impostazioni della postazione, stampanti, collegamento al servizio, pagamenti elettronici, terminali POS e messaggi."
percorso: Utility ▸ Impostazioni
pagina: Impostazioni.vue
---

# Impostazioni

Raccoglie le impostazioni tecniche: alcune valgono solo per il PC da cui lavori, altre per tutta l'azienda.

!!! info "In sintesi"

    - **Dove si trova:** menu **Utility** ▸ **Impostazioni**
    - **Quando si usa:** quando prepari una postazione nuova, o attivi un sistema di pagamento

---

## A cosa serve

| Voce | Per chi vale |
|---|---|
| **Impostazioni Postazione** | Solo per il browser che stai usando. |
| **Impostazioni Stampanti** | Solo per il browser che stai usando. |
| **Impostazione FacileWebApiService** | Sola consultazione. |
| **Impostazioni Sistemi di Pagamento Elettronico** | Per tutti. |
| **Impostazioni EFT Pos** | Per tutti. |
| **Impostazioni Messaggi SMS e WhatsApp** | Per tutti. |

Le prime due vanno ripetute su ogni PC, e anche su ogni browser dello stesso PC. Se cancelli i dati di navigazione, si perdono.

## La schermata

![Impostazioni: la schermata](../assets/img/utility/impostazioni.png)

A sinistra, sotto **Quali impostazioni**, scegli la voce; a destra ne compili i dati.

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Salva** | Registra le modifiche della voce aperta. |
| **Annulla modifiche** | Rimette i valori salvati. |
| **Test** | Solo per il servizio: controlla che risponda. |

## Come si fa

### Impostazioni Postazione

1. Scegli **Impostazioni Postazione**.
2. In **Stampante Fiscale** scrivi la **Matricola** e il **N. Cassa** di questa postazione.
3. Premi **Salva**. Il numero di cassa compare in alto nel [POS TouchScreen](../vendite/pos-touchscreen.md).

| Elemento | Descrizione |
|---|---|
| **Matricola** | La matricola del registratore. Va sullo scontrino quando il registratore non la comunica da solo. |
| **N. Cassa** | Il numero della cassa. Compare nel POS TouchScreen e resta scritto su prelievi e versamenti. |
| **Abilita Scelta Tipo Vendita** | Mostra il tipo di vendita negli ordini in lavorazione. |

Le altre caselle, cioè display cliente, bilancia, cassa automatica e opzioni della vendita, si possono compilare e salvare, ma le schermate di Facile Next non le usano.

### Impostazioni Stampanti

1. Scegli **Impostazioni Stampanti**.
2. In **Stampanti di questo PC** scrivi il nome della stampante come compare in Windows e premi **Aggiungi**.
3. Nelle tendine scegli la stampante di ogni documento. Vuota vuol dire **Predefinita**.
4. Premi **Salva**.

L'elenco resta memorizzato, ma non decide dove esce la stampa: Facile Next apre sempre l'anteprima, e la stampante la scegli lì.

### Impostazione FacileWebApiService

Mostra **Nome Servizio**, **Utente** e **URL Servizio**, cioè il servizio che fa da tramite fra il browser e gli archivi. I dati non si cambiano da qui.

1. Scegli **Impostazione FacileWebApiService**.
2. Premi **Test**: se il servizio risponde compare *Test OK!* con versione, ditta e anno.

### Sistemi di Pagamento Elettronico

Qui si registrano le credenziali che ti dà il gestore del pagamento: DOJO, FABRICK, KLARNA, NEXI XPAY, PAYPAL, REVOLUT, SATISPAY, SCALAPAY, SUMUP.

1. Scegli **Impostazioni Sistemi di Pagamento Elettronico**.
2. Clicca il sistema: accanto al nome leggi **Configurato** o **Non configurato**.
3. Scrivi l'indirizzo e le chiavi ricevute dal gestore.
4. Premi **Salva**: il sistema risulta **Configurato**.

Le chiavi già salvate non si rivedono. Al loro posto leggi *Impostato: lasciare vuoto per conservarlo, scrivere per sostituirlo.*

### EFT Pos

Sono i terminali per le carte: puoi registrarne sei.

1. Scegli **Impostazioni EFT Pos**.
2. Clicca uno dei sei posti.
3. Scegli il **Tipo** e scrivi una **Descrizione**, per esempio `CASSA 1`.
4. Compila i dati del tipo scelto, secondo la tabella.
5. Premi **Salva**: il terminale compare nel posto scelto.

| Tipo | Che cosa serve |
|---|---|
| **PROTOCOLLO INGENICO 17** | **Terminal Id** di 8 cifre, **Indirizzo IP** e **Porta TCP** del terminale. |
| **SUMUP** | Il **Pairing Code** che compare sul lettore: scrivilo e premi **Associa**. **Dissocia** lo libera. |
| **DOJO** | Prima registra DOJO nei sistemi di pagamento, poi premi **Cerca** e scegli fra i **Terminali Associati**. |
| **NON CONNESSO** | Un terminale su cui l'importo si batte a mano. |
| **NESSUNO** | Libera il posto. |

Le schermate di vendita di Facile Next non mandano l'importo al terminale: battilo sul POS e registra l'incasso nella vendita.

### Messaggi SMS e WhatsApp

1. Scegli **Impostazioni Messaggi SMS e WhatsApp**.
2. Scrivi il **Token**, cioè la chiave del servizio che manda ai clienti i link di pagamento.
3. Premi **Salva**.

Per collegare il numero WhatsApp dell'azienda serve invece [Impostazioni WhatsApp](whatsapp.md).

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Le modifiche non salvate andranno perse. Continuare?* | Cambi voce senza aver salvato. | **Resta qui** per salvare, **Continua** per lasciar perdere. |
| *&lt;nome&gt; è già nell'elenco.* | La stampante c'è già. | Non serve aggiungerla. |
| *&lt;nome&gt; è impostata in &lt;numero&gt; campi, che torneranno alla stampante predefinita. Continuare?* | Togli una stampante in uso. | **Togli** per confermare. |
| *Nessuna risposta da FacileWebApiService! Verificare che il servizio sia in esecuzione.* | Il servizio è fermo o la rete non funziona. | Controlla la rete, poi chiama l'assistenza. |
| *Indicare &lt;campo&gt;.* | Manca un dato del sistema di pagamento. | Compilalo. |
| *Indicare la descrizione.* | Il terminale non ha un nome. | Scrivilo. |
| *Il Terminal Id è di 8 cifre.* | Il codice è troppo corto o lungo. | Copialo dal terminale. |
| *Indirizzo IP non valido.* | L'indirizzo è scritto male. | Usa quattro numeri separati da punti. |
| *Indicare la porta TCP.* | Manca la porta. | Leggila nelle impostazioni del terminale. |
| *Associare il lettore SumUp con il suo Pairing Code.* | Salvi senza aver associato il lettore. | Premi prima **Associa**. |
| *Indicare il Pairing Code che compare sul lettore.* | Manca il codice. | Leggilo sul lettore. |
| *Non è stato possibile identificare il dispositivo!* | Il codice è sbagliato o scaduto. | Fanne comparire uno nuovo sul lettore. |
| *Indicare il Terminal Id, o sceglierlo con Cerca.* | Manca il terminale DOJO. | Premi **Cerca**. |
| *Nessun terminale associato al conto.* | Il conto DOJO non ha terminali. | Chiedi a DOJO di associarli. |
| *Indicare il token.* | Manca il token dei messaggi. | Scrivilo. |

## Vedi anche

- [Impostazioni WhatsApp](whatsapp.md)
- [Ditte](../archivi/ditte.md)
- [POS TouchScreen](../vendite/pos-touchscreen.md)
