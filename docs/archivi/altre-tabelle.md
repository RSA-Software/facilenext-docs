---
title: Altre tabelle
description: "Banchi conservatori, note, causali di trasporto, canali di vendita, operatori e le altre tabelle minori."
percorso: Archivi ▸ Banchi Conservatori e Archivi ▸ Altre Tabelle
pagina: BanchiView.vue
---

# Altre tabelle

Le attrezzature date in uso ai clienti e le tabelle di servizio usate da documenti, anagrafiche e casse.

!!! info "In sintesi"

    - **Dove si trova:** Archivi ▸ Banchi Conservatori e Archivi ▸ Altre Tabelle
    - **Quando si usa:** nella prima configurazione e quando manca una voce in un elenco a scelta

---

## A cosa serve

Sono gli elenchi da cui scegli nelle altre schermate. Per esempio, sul documento di trasporto indichi la causale *VENDITA* e l'aspetto dei beni *CARTONI* senza scriverli ogni volta.

## Prima di cominciare

Per l'anagrafica dei banchi crea prima marche, categorie e modelli.

## La schermata

![Altre tabelle: la schermata](../assets/img/archivi/altre-tabelle.png)

Ogni tabella è un elenco; la scheda si apre in una finestra. Dove non è indicato altro ci sono solo **Codice** e **Descrizione**, entrambi obbligatori.

## Anagrafica Banchi

I **banchi conservatori** sono frigoriferi, vetrine e altre attrezzature che la tua azienda possiede e spesso presta ai clienti (**comodato**, prestito gratuito).

| Elemento | Descrizione |
|---|---|
| **Matricola** | Obbligatoria. |
| **Tipo Banco** | Conservatore frigorifero, vetrina, forno, ombrellone e altri. |
| **Ubicazione** | Dove si trova. |
| **Marca**, **Categoria**, **Modello** | Dalle tre tabelle seguenti. |
| **Anno Fabbr.**, **Anno Acq.**, **Mese Acq.** | L'età dell'attrezzatura. |
| **Canale**, **Stato** | Il mercato a cui è destinata e le condizioni: nuovo, usato, rottamato, venduto, in riparazione. |
| **Ns. proprietà** | È della tua azienda. |
| **Cliente**, **Destinatario** | Chi l'ha in comodato e in quale sede. |
| **Numero Documento**, **Data Documento** | Il documento di consegna. |
| **Penale** | Quanto addebitare se non viene restituita. |

La **Stampa** ha i suoi filtri: per esempio solo i banchi presso i clienti, di una zona o di un agente.

## Marche Banchi

I costruttori delle attrezzature.

## Categorie Banchi

Le categorie delle attrezzature.

## Modelli Banchi

I modelli delle attrezzature.

## Note Particolari

Frasi ricorrenti da richiamare, anche lunghe.

## Aspetto Esteriore Merci

Come si presenta la merce sul documento di trasporto: *CARTONI*, *BANCALI*, *SFUSO*.

## Causali Trasporto Merci

Il motivo del trasporto: *VENDITA*, *CONTO VISIONE*, *RESO*. Con **Escludi da Fatturazione Differita** i documenti di trasporto con quella causale non entrano nella fattura riepilogativa: accendila per il conto visione e le riparazioni.

## Causali Cessazione Rapporto

Perché si è chiuso il rapporto con un cliente o un fornitore.

## Origini Merci

Da dove proviene la merce.

## Canali di Vendita

I mercati a cui vendi: *INGROSSO*, *BAR*, *GRANDE DISTRIBUZIONE*.

| Elemento | Descrizione |
|---|---|
| **Sotto Canale 1** … **Sotto Canale 6** | Sei livelli di dettaglio. |
| **Cess. da Costo** | Da quale costo partire per calcolare il prezzo di cessione. |
| **del Canale Specifico** | Prende il costo di questo canale invece di quello generale. |
| **No Agg. se in offerta** | Non aggiorna il prezzo degli articoli in offerta. |
| **Ribalt. Sconti F.Ft.** | Ribalta sulle righe gli sconti di fine fattura. Accesa, mostra **Totale**. |
| Riquadro **Trasferimenti** | I codici del canale negli scambi con alcune case fornitrici. |

## Operatori

Chi lavora alla cassa.

| Elemento | Descrizione |
|---|---|
| **Tessera** | Il codice della tessera con cui si identifica. |
| **Password** | Il codice da digitare in cassa. Lo vede solo un amministratore. |
| **Supervisore** | Può usare le funzioni riservate della cassa. |

Gli operatori non sono gli utenti del programma: per quelli vedi [Gestione Utenti](../utenti/utenti.md).

## Uffici Provinciali IVA

Gli uffici, con **Indirizzo**, **Città**, **CAP** e **Prov.**

## Tipi di Attività

Che cosa fa il cliente o il fornitore: *RISTORANTE*, *OFFICINA*.

## Gruppi Aziende

Per riunire anagrafiche che fanno capo allo stesso gruppo.

## Nature Giuridiche

La forma giuridica: *S.R.L.*, *S.P.A.*, *DITTA INDIVIDUALE*.

## Categorie Rubrica

Come dividere i contatti della [Rubrica](rubrica.md).

## Mezzi di Trasporto

I veicoli usati per le consegne, con il **Peso a Vuoto**.

## Autisti

Chi guida i mezzi: **Cognome**, obbligatorio, e **Nome**.

## Pulsanti e comandi

I comandi degli elenchi sono descritti in [Finestra di lavoro](../introduzione/finestra-di-lavoro.md). Nella finestra: **Salva** ++f2++ e **Annulla**.

## Come si fa

### Dare un frigorifero in comodato

1. In **Anagrafica Banchi** apri la scheda dell'attrezzatura.
2. Nel riquadro **Comodato** scegli **Cliente** e **Destinatario** con la lente.
3. Scrivi numero e data del documento e la **Penale**.
4. Premi **Salva**: nell'elenco compare il cliente.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *In archivio esiste già un record con lo stesso codice.* | Il codice è già usato. | Scegline un altro. |
| *Dati campo obbligatorio assenti*, seguito dal dato | Nell'anagrafica banchi: marca, categoria o modello mancanti o inesistenti. | Sceglili con la lente. |
| *Non è possibile eliminare il record.* | La voce è già usata. | Lasciala in archivio. |

## Note

Nessuna nota.

## Vedi anche

- [Tabelle generali](tabelle-generali.md)
- [Tabelle di magazzino](tabelle-magazzino.md)
