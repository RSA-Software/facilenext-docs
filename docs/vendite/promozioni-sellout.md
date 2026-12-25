---
title: Promozioni Sellout
description: "Creare le promozioni di vendita: periodo, depositi, articoli e tipo di offerta."
percorso: Vendite ▸ Promozioni Sellout
pagina: PromozioniSellOutView.vue
---

# Promozioni Sellout

Qui prepari le offerte sulle vendite: quali articoli, con quale sconto, da quando a quando e in quali negozi.

!!! info "In sintesi"

    - **Dove si trova:** Vendite ▸ Promozioni Sellout.
    - **Quando si usa:** prima di un volantino, di un'offerta o di una raccolta punti.

---

## A cosa serve

«Sellout» è la vendita al cliente finale. Nel periodo della promozione il prezzo o il premio si applica da solo; finito il periodo, l'articolo torna al prezzo di listino. Per esempio: caffè a 2,99 euro da lunedì a sabato, solo nel negozio del centro.

## Prima di cominciare

- Gli [Articoli](../archivi/articoli.md) con il prezzo nel [Listino di vendita](../archivi/listini-vendita.md).
- I [Depositi](../archivi/depositi.md): ogni negozio è un deposito.

## La schermata

![Promozioni Sellout: la schermata](../assets/img/vendite/promozioni-sellout.png)

L'elenco mostra le promozioni; il doppio clic ne apre la scheda. La scheda ha in alto la testata, che dice quando e dove vale la promozione, e sotto le righe, una per articolo.

## Campi e indicatori

### Filtri dell'elenco

| Elemento | Descrizione |
|---|---|
| **Data Riferimento** | Il giorno su cui si giudica se una promozione è attiva o scaduta. |
| **Seleziona** | **TUTTE**, **ATTIVE**, **SCADUTE**. |
| **Registro**, **Descrizione Contiene**, **Solo Abilitate** | Restringono l'elenco. |

### Testata

| Elemento | Descrizione |
|---|---|
| **Registro**, **Codice** | Identificano la promozione. |
| **Descrizione** | Il nome dell'offerta. Obbligatoria. |
| **Liv. Clienti** | Il livello di clienti a cui è riservata; -1 vale per tutti. |
| **Abilitata** | Spenta, la promozione resta in archivio ma non si applica. |
| **Inizio Validità**, **Fine Validità** | Giorno e ora. Una promozione nuova propone da oggi a domani. |
| **Giorni di Validità** | I giorni della settimana in cui vale. Almeno uno. |
| **Deposito**, **Listino** | Il negozio e il listino di partenza. Obbligatori. |
| **Abilita su Tutti i Depositi** | Estende la promozione a tutti i depositi. |

**Registro**, **Codice**, **Deposito** e **Listino** non si cambiano dopo il primo salvataggio.

### Riga: Articolo in Promozione

| Elemento | Descrizione |
|---|---|
| **Codice** | L'articolo. Un asterisco vale per tutti gli articoli del listino. |
| **Tipo Offerta** | Che cosa ottiene il cliente: vedi sotto. |
| **Offerta Cumulativa** | Come si contano gli articoli: **(Si)** insieme agli altri della stessa offerta, **(No)** ognuno per conto suo, **(Set)** più articoli nella stessa quantità, **(Pan)** a paniere. |
| **Applicabilità** | Quante volte scatta: **Contingentata**, **Una Volta nello Scontrino**, **Sempre**, **In Continuo dopo la Soglia**, **n Volte Nello Scontrino**. |
| **Limite Minimo**, **Limite Massimo** | Entro quali limiti vale. |
| **Frontalino** | Il formato del cartellino da scaffale: **PICCOLO**, **MEDIO**, **GRANDE**, **NESSUNO**. |
| **Codice Mix** | Lega fra loro gli articoli di un'offerta mista. |
| **Sconto Aggiuntivo** | La percentuale si aggiunge agli altri sconti. Solo con **04 - Percentuale Articolo** e prezzi senza IVA. |
| **Art. Regalo**, **Paniere** | Per le offerte con regalo: indicane uno solo. |
| Soglie | Fino a dieci scaglioni: da quale quantità o importo, e che cosa si ottiene. |

I tipi di offerta più usati:

| Elemento | Descrizione |
|---|---|
| **02 - Ammontare Articolo** | Sconto in euro sull'articolo: scrivilo in **Sconto €**; **Prezzo Netto** mostra il prezzo che resta. |
| **04 - Percentuale Articolo** | Sconto in percentuale: scrivilo in **Sconto %**. |
| **05 - MxN** | Prendi M paghi N: scrivi **Valore M** e **Valore N**. |
| **06 - Regalo Articolo** | Regala un articolo o uno a scelta di un paniere. |
| **07 - Bollino** | Assegna **Bollini**. |
| **20**, **21**, **22** | Percentuale, ammontare e regalo a più soglie. |

## Pulsanti e comandi

### Elenco

| Comando | Effetto |
|---|---|
| **Nuova**, **Modifica** | Aprono la scheda. |
| **Duplica** | Copia la promozione con le sue righe e apre la copia. |
| **Stampa** | Stampa l'elenco delle promozioni, ordinato per codice, inizio o fine validità. |
| **Elimina** | Cancella la promozione. |

### Scheda

| Comando | Effetto |
|---|---|
| **Salva** | Registra la testata. |
| **Nuova Riga**, **Modifica Riga**, **Elimina Riga** | Lavorano sugli articoli. |
| **Seleziona Depositi** | Sceglie i negozi in cui vale, fino a 50 oltre a quello della promozione. |
| **Stampa** | Stampa la promozione. |

## Come si fa

### Creare una promozione

1. Nell'elenco premi **Nuova**.
2. Scrivi **Descrizione**, periodo, giorni, **Deposito** e **Listino**.
3. Scegli i negozi: lascia **Abilita su Tutti i Depositi**, oppure toglilo e premi **Seleziona Depositi**.
4. Premi **Salva**: ora puoi aggiungere gli articoli.
5. Premi **Nuova Riga**, indica l'articolo e il **Tipo Offerta**.
6. Compila la prima soglia e salva la riga: la finestra resta pronta per l'articolo successivo.
7. Chiudi la finestra: gli articoli sono in elenco.

Le righe si registrano subito, una per una. **Salva** sulla testata riporta su tutte le righe periodo, giorni, livello clienti e abilitazione.

### Ripetere una promozione

1. Seleziona la promozione e premi **Duplica**.
2. Conferma *Confermi la duplicazione della promozione ?*.
3. Nella copia cambia il periodo e premi **Salva**.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Primo esito = 0* | La prima soglia non dà nessun vantaggio. | Scrivi lo sconto, o conferma se è voluto. |
| *Tutti i giorni della settimana sono stati esclusi dalla promozione!* | Nessun giorno è spuntato. | Spuntane almeno uno. |
| *La data di fine validita' precede quella di inizio* | Periodo rovesciato. | Correggi le date. |
| *Descrizione della promozione mancante* | Manca il nome. | Scrivilo. |
| *Indicare l'articolo regalo oppure il paniere articoli!* | L'offerta con regalo non dice che cosa si regala. | Indica l'articolo o il paniere. |
| *Indicare solo uno tra articolo regalo e paniere articoli!* | Li hai indicati tutti e due. | Lasciane uno. |
| *La soglia quantita' n. &lt;numero&gt; non supera la precedente* | Le soglie non sono in ordine crescente. | Riordinale. |
| *Raggiunto limite massimo di righe nella promozione!* | La promozione ha già 2.500 righe. | Creane un'altra. |
| *Si possono associare al massimo 50 depositi.* | Troppi negozi scelti. | Usa **Abilita su Tutti i Depositi**. |

## Note

Nessuna nota.

## Vedi anche

- [Listini di vendita](../archivi/listini-vendita.md)
- [Pos TouchScreen](pos-touchscreen.md)
- [Frontalini](../casse/frontalini.md)
