---
title: Ditte
description: "I dati della tua azienda e le impostazioni che valgono per tutto il programma."
percorso: Archivi ▸ Ditte
pagina: DitteView.vue
---

# Ditte

Contiene i dati fiscali della tua azienda e i valori che il programma usa da solo: depositi, listini, causali, registri, collegamenti.

!!! info "In sintesi"

    - **Dove si trova:** Archivi ▸ Ditte
    - **Quando si usa:** nella prima configurazione; poi di rado, con attenzione

---

## A cosa serve

È la scheda da completare per prima. Per esempio, qui indichi la causale **Vendite**: da quel momento ogni vendita scarica il magazzino con quella regola senza chiederla. Partita IVA e regime fiscale finiscono sulle fatture elettroniche.

Ogni ditta ha una scheda per **anno** di esercizio: l'elenco può mostrare più volte la stessa azienda, con anni diversi.

## Prima di cominciare

- I dati della visura camerale e il regime fiscale.
- [Depositi](depositi.md), [causali di magazzino](causali-magazzino.md), [causali contabili](causali-contabili.md) e [piano dei conti](piano-dei-conti.md): si possono indicare anche in un secondo momento.

## La schermata

![Ditte: la schermata](../assets/img/archivi/ditte.png)

L'elenco mostra **Codice**, **Anno**, **Ragione Sociale**, **Città**, **Prov.**, **Partita IVA**, **Codice Fiscale** e **Telefono**. La scheda si apre in una linguetta propria, con la testata sempre visibile (**Codice**, **Anno**, **Ragione Sociale 1**, **Ragione Sociale 2**). Le sezioni stanno nel menu laterale, che si apre con **Mostra menu**, raccolte in gruppi:

| Gruppo | Sezioni |
|---|---|
| **Anagrafica** | **Generale**, **Domicilio - Titolare**, **Destinazioni** |
| **Magazzino** | **Parametri Magazzino**, **Codici Articoli** |
| **Contabilità** | **Parametri Contabili**, **Progressivi**, **Date Bollati**, **Bolli - Spese** |
| **Documenti** | **Modulistica**, **Fatture Elettroniche** |
| **Vendite** | **Fidelity - Buoni Sconto**, **E-Commerce**, **Rivendita Tabacchi** |
| **Sistema** | **Comunicazioni**, **Impostazioni Protette** (solo amministratori) |
| **Moduli** | **Parametri Ristorazione**, **Parametri Hotel** (solo con la licenza relativa) |

**Destinazioni** e **Progressivi** compaiono solo su una ditta già salvata.

## Campi e indicatori

### Generale

| Elemento | Descrizione |
|---|---|
| **Persona** | Fisica o giuridica. |
| **Codice Fiscale**, **Partita IVA**, **Natura Giuridica**, **Attività** | I dati fiscali. |
| **Socio Unico** / **Ditta Individuale**, **In Liquidazione** | Condizioni riportate nei dati fiscali. |
| **Regime Fiscale** | Il codice richiesto dalla fattura elettronica. |
| **Regime IVA** | **M - Mensile** o **T - Trimestrale**: ogni quanto liquidi l'IVA. |
| **Limite Contanti** | La soglia per i pagamenti in contanti. |
| **IVA per cassa**, **IVA per cassa dal**, **Al** | Se versi l'IVA quando incassi, e da quando. |
| Riquadri **Sede** e **Contatti** | Indirizzo, telefoni e PEC. |
| **Mastro Clienti**, **Mastro Fornitori**, **Mastro Banche**, **Mastro Casse** | Dove il piano dei conti raccoglie clienti, fornitori, banche e casse. |

Il riquadro **Carburanti** compare solo con la licenza per i distributori.

### Domicilio - Titolare

Domicilio fiscale, dati della Camera di Commercio (**CCIAA**, **Numero REA**, **Capitale Sociale**), dati per le ritenute d'acconto e dati del titolare o legale rappresentante.

### Destinazioni

Gli indirizzi della tua azienda a cui far consegnare la merce.

### Parametri Magazzino

| Elemento | Descrizione |
|---|---|
| **Deposito Principale** | Il deposito usato se non ne indichi un altro. |
| **Deposito CE.DI.** | Il centro di distribuzione che rifornisce gli altri. |
| **Listino Principale** | Il listino di vendita proposto. |
| **Listino Trasferimenti** | Il listino dei trasferimenti. Con la licenza ristorazione c'è **Listino Ristorante**. |
| **Unità di Misura**, **Codice IVA** | Proposti sugli articoli nuovi. |
| **Aggiornamento Listino** | Se e quando il carico merci propone di aggiornare i prezzi. |
| **Controlla Scadenze** | Se avvisare delle partite scadute quando scegli il cliente: **NO**, **BANCO** (solo alla vendita al banco), **BANCO+DOC.** (anche nei documenti). |
| **Causali di Magazzino** | La causale da usare per ogni operazione automatica: **Vendite**, **Acquisti**, **Resi da Cliente**, **Inventario da Lettore**, produzione e altre. |
| **Causali di Trasporto** | Le causali proposte sui documenti di trasporto. |
| **Prezzi Ivati** | I prezzi degli articoli comprendono l'IVA. |
| **Sconti Articolo**, **Conferma Dati**, **Messaggi Scorta**, **Obbligo Reparto Articoli** e le altre caselle di **Comportamento** | Opzioni di lavoro: accendile solo se ti servono. |

### Codici Articoli

Come generare i codici degli articoli. **Formato Codice**: NESSUN CODICE, EAN13 (con **Prefisso Nazione** e **Codice Produttore**), SERIALE DA ARTICOLI, SERIALE DA CONTATORE (con **Prefisso**, **Cifre**, **Suffisso**, **Codice Iniziale**, **Codice Finale**), CAT.MERC. + SERIALE 6 CIFRE, DATA + FORN + SERIALE 5 CIFRE.

Quando cambi **Cifre**, il programma ricalcola il **Codice Finale**. Vedi anche le voci non ancora attive nelle note.

### Parametri Contabili

| Elemento | Descrizione |
|---|---|
| **Conto Ricavi Vendite**, **Conto Acconti Clienti**, **Conto Abbuoni Attivi**, **Conto Abbuoni Passivi** | I sottoconti delle registrazioni automatiche. |
| **Aggancio Clienti**, **Aggancio Fornitori**, **Aggancio Ditta** | Codici per lo scambio con altri programmi. |
| **Ventilazione Corrispettivi** | Gli incassi si ripartiscono fra le aliquote secondo gli acquisti. |
| **Più Esercizi in Linea** | Tiene aperti più anni insieme. |
| **Contabilizzazione Immediata Documenti** | Il documento va in contabilità appena emesso. |
| **Nota Split Payment** | Il testo sui documenti con IVA versata dal cliente. |
| **Causali Contabili** | La causale per ogni operazione automatica: **Fatturazione**, **Acquisti**, **Note Credito Clienti**, incassi, pagamenti, titoli insoluti e altre. |

### Progressivi

Per ogni sezione, l'ultimo protocollo IVA e l'ultima pagina stampata di ciascun registro. Sotto, i progressivi del libro giornale, dei registri degli articoli fiscali e delle sostanze zuccherine.

### Date Bollati

La data dell'ultima stampa definitiva di ciascun registro.

### Bolli - Spese

Le spese di fatturazione, le percentuali (per esempio **% Interessi Mora**), la **Banca Ditta** con il **Codice SIA** per le ricevute bancarie, l'**Autorizzazione Bollo Virtuale** e i massimali **Enasarco**, il contributo previdenziale degli agenti. La fattura che arriva al massimale trattiene solo quanto manca.

### Modulistica

Per ogni documento, il numero del **modulo** di stampa e il **registro**, cioè la numerazione. In più **Copie Documenti**, **Suffisso Documenti** (come scrivere il numero, per esempio REGISTRO/ANNO), gli **Ordini Clienti Frazionabili** e **Ordini Fornitori Frazionabili** (evadibili in più volte) e il riquadro **Fatture Elettroniche — PA / Privati** con registri, causali e **Codice Destinatario**.

### Fatture Elettroniche

Il collegamento al servizio che trasmette le fatture: **Indirizzo Server**, **Porta**, **Password** e opzioni. I dati li fornisce l'assistenza.

### Fidelity - Buoni Sconto

La raccolta punti: **Soglia Erogazione Bollino** (ogni quanta spesa si dà un punto), **Valore Bollino**, **Minimo Bollini per Premio**, il trattamento nel giorno del compleanno (MOLTIPLICA o SOMMA) e il moltiplicatore per giorno della settimana. Sotto, i codici del circuito dei buoni sconto.

### E-Commerce

Il collegamento al negozio online, il **Deposito** e il **Listino** da pubblicare, il **Registro Ordini** e quali classificazioni degli articoli esportare.

### Rivendita Tabacchi

Titolare, numero e comune della rivendita, codice cliente del deposito fiscale e **Fido Ordine Tabacchi**.

### Comunicazioni

| Riquadro | Descrizione |
|---|---|
| **Posta in Uscita (SMTP)** | Il server con cui il programma spedisce le email. |
| **FTP** | Il server per lo scambio di file. |
| **SMS** | Il fornitore del servizio (**Provider SMS**), le credenziali e il mittente. I campi cambiano secondo il fornitore: **Email Provider**, **Utente** e **Password**, oppure **Token**. Fallo impostare dall'assistenza. |
| **Posta Certificata (PEC)** | Il server della PEC. |

Le password di posta e PEC non si rileggono: scrivile solo per cambiarle.

### Impostazioni Protette

Opzioni che cambiano il comportamento del programma: intervalli di codici, casse, tabelle facoltative degli articoli, blocchi sulle vendite, gestione di lotti, matricole e medicinali.

!!! warning "Da toccare solo con l'assistenza"

    In cima alla sezione il programma avverte: *la variazione di queste impostazioni può provocare il blocco del funzionamento del programma. Eseguire l'operazione solo dopo aver contattato l'assistenza al numero 0941/563653.*

### Parametri Ristorazione

I moduli di stampa delle comande per ogni reparto, il **Modulo Preconto** e la **% Maggioraz. Servizio**.

### Parametri Hotel

Dati della struttura ricettiva, moduli, imposta di soggiorno e automatismi.

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Salva** ++f2++ | Registra tutta la scheda. |
| **Elenco** | Torna all'elenco delle ditte. |

I comandi dell'elenco sono descritti in [Finestra di lavoro](../introduzione/finestra-di-lavoro.md).

## Come si fa

### Completare la tua ditta

1. Apri la ditta dall'elenco.
2. In **Generale** controlla dati fiscali, **Regime Fiscale** e **Regime IVA**.
3. In **Parametri Magazzino** indica deposito, listino, codice IVA e causali.
4. In **Parametri Contabili** indica conti e causali contabili.
5. In **Modulistica** scegli moduli e registri dei documenti che emetti.
6. Premi **Salva**: compare *I dati sono stati correttamente salvati!* Le impostazioni della ditta in uso valgono subito.

### Cambiare «Prezzi Ivati»

1. Apri **Parametri Magazzino** e clicca su **Prezzi Ivati**.
2. Se ci sono già articoli compare la richiesta di conferma: leggila.
3. Premi **Annulla** se non sei sicuro, **Conferma** per procedere; poi **Salva**.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Nell'archivio ci sono già degli articoli. Cambiando «Prezzi Ivati» i prezzi già registrati (articoli, listini e movimenti) non vengono convertiti, e l'archivio avrebbe prezzi in due modalità diverse. Confermi la modifica?* | Cambi il significato dei prezzi con articoli già inseriti. | Premi **Annulla**, salvo indicazione dell'assistenza. |
| *L' opzione per l' emissione dei documenti con IVA Esclusa è valida solo per archivi con IVA inclusa.* | In **Impostazioni Protette** c'è **Documenti con IVA Esclusa** senza **Prezzi Ivati**. | Spegni l'opzione. |
| *L' opzione per l' emissione dei documenti con sconti IVA Esclusa è valida solo per archivi con IVA inclusa.* | Come sopra, per **Documenti con Sconti IVA Esclusa**. | Spegni l'opzione. |
| *Le opzioni per l' emissione dei documenti con IVA Esclusa e con Sconti IVA Esclusa non possono essere impostate contemporaneamente.* | Sono accese entrambe. | Lasciane una. |
| *Anno non valido* | Manca l'anno di una ditta nuova. | Scrivilo. |
| *Non e' possibile eliminare la ditta corrente* | Stai eliminando la ditta su cui lavora il programma. | Non è consentito. |

## Note

- Le modifiche valgono per tutti gli utenti.
- Se manca il **Codice** o la **Ragione Sociale 1**, **Salva** non mostra messaggi: porta il cursore sul campo.
- Codice e anno non si cambiano dopo il primo salvataggio.

!!! info "Voci che valgono solo per Facile per Windows"

    Queste voci si compilano e si salvano, ma valgono solo per il programma Facile per Windows, che lavora sullo stesso archivio; in Facile Next non cambiano nulla e accanto si legge **solo Facile per Windows**: **IVA per cassa** con le sue date, **Formato Codice** con **Prefisso**, **Cifre** e **Suffisso**, le sezioni **E-Commerce** e **Rivendita Tabacchi**, **Abilita Emissione Buoni Sconto**, **Deposito CE.DI.** e, nella sezione **Bolli - Spese**, gli scaglioni. Nella sezione **Impostazioni Protette** sono **Documenti di Vendita con Autorizzazione**, **Invio Automatico Fatture**, **Abilita Movimentazione Ordini**, **Filtra Dati Agente**, **Forza Incassi Agente** e **Calcolo Automatico Colli da Quantità per Confezione**.

!!! info "Lavorare su un'altra ditta o su un altro anno"

    Da questa schermata non si cambia la ditta o l'anno su cui lavora il programma: lo fa l'assistenza RSA, nella configurazione del servizio.

## Vedi anche

- [Prima configurazione](../introduzione/prima-configurazione.md)
- [Impostazioni](../utility/impostazioni.md)
- [Chiusura esercizio](../utility/chiusura-esercizio.md)
