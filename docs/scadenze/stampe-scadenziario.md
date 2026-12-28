---
title: Stampe dello scadenziario
description: "Tutte le stampe e le elaborazioni sulle scadenze di clienti e fornitori."
percorso: "Scadenze ▸ Scadenziario Clienti ▸ Stampe; Scadenze ▸ Scadenziario Fornitori ▸ Stampe"
pagina: StampeScadenziarioClienti.vue
---

# Stampe dello scadenziario

Raccoglie le stampe delle scadenze, i solleciti, le ricevute bancarie (RI.BA.) e la contabilizzazione degli effetti.

!!! info "In sintesi"

    - **Dove si trova:** Scadenze ▸ **Scadenziario Clienti** ▸ **Stampe** oppure **Scadenziario Fornitori** ▸ **Stampe**
    - **Quando si usa:** per controllare crediti e debiti, sollecitare, presentare effetti in banca.

---

## A cosa serve

Devi sollecitare i clienti in ritardo: scegli **Stampa Solleciti**, indichi i periodi e premi **Stampa**.

## Prima di cominciare

- Devono esserci [scadenze](scadenziario.md) registrate.

## La schermata

![Stampe dello scadenziario: la schermata](../assets/img/scadenze/stampe-scadenziario.png)

A sinistra l'elenco delle voci con la ricerca **Cerca una voce…**; a destra i filtri della voce scelta.

## Campi e indicatori

### Clienti

| Voce | Cosa produce | Filtri principali |
|---|---|---|
| **Stampa** | Scadenziario per data, cliente, agente o in estratto conto | Anagrafiche, sezioni, tipo di pagamento, **Escludi Scadenze Incassate**, periodi, registro, raggruppamento |
| **Stampa Sintesi** | Saldi da incassare per cliente | Data di riferimento, **Stampa Indirizzo**, zona, gruppo, pagamento, agente, sezione |
| **Stampa Solleciti** | Lettera di sollecito con interessi di mora | Come **Stampa**, più **Giorni Preavviso** |
| **Stampa Interessi di Mora** | Interessi sui ritardi al tasso della ditta | Da Cliente, A Cliente, periodo dei documenti, periodo di calcolo, sezione |
| **Stampa Estratto Conto per Documento** | Scadenze e incassi per documento | Periodo, cliente, sezione |
| **Stampa Controllo Crediti** | Esposizione dei clienti | Data di riferimento, agente, zona, categoria, sezione, ordinamento, formato |
| **Stampa Ritardi Medi di Incasso** | Ritardo medio per cliente (dal 2002) | Agente, zona, categoria, sezione, ordinamento |
| **Stampa Situazione Crediti per Agente** | Scadenze per agente | Periodo dentro l'esercizio |
| **Stampa Portafoglio Effetti** | Effetti non incassati | Periodo, cliente, tipo |
| **Stampa RI.BA.** | Ricevute bancarie su modulo o tabulato | Periodi, numeri di scadenza, banca, cliente, formato, **Includi RI.BA. Stampate** |
| **Credito Circolante** | Assegni in attesa di versamento | Ricerca per numero, assegno o cliente |
| **Contabilizza Effetti** | Un movimento di Prima Nota per ogni effetto | Periodi, numeri, tipo di effetto, causale, data, **Includi già Contabilizzate** |
| **Generazione File Flusso RI.BA.** | File per l'home banking | Periodi, numeri, cliente, **Banca Ditta**, **Codice SIA Ditta**, **Codice ABI Banca Gateway** |

Nei raggruppamenti di **Stampa** trovi: DATA SCADENZA, CLIENTE, CLIENTE + AGENTE, ESTRATTO CONTO (per codice o descrizione, TAB o PAG), SITUAZIONE CLIENTE, TABULATO, TIPO PAGAMENTO, CLIENTE + DESTINAZIONE.

### Fornitori

| Voce | Cosa produce | Filtri principali |
|---|---|---|
| **Stampa** | Scadenziario per data o per fornitore | Anagrafiche, sezioni, tipo di pagamento, **Escludi Scadenze Pagate**, periodi |
| **Stampa Sintesi** | Saldi da pagare per fornitore | Data di riferimento, zona, pagamento, sezione |
| **Stampa Estratto Conto per Documento** | Scadenze e pagamenti per documento | Periodo, fornitore, sezione |
| **Stampe Esposizione Verso Fornitori** | Debiti, compresi i documenti di trasporto da fatturare | Data di riferimento, zona, categoria, sezione, ordinamento |
| **Stampa Effetti Passivi** | Effetti non pagati | Periodo, fornitore, tipo |

La spunta **Escludi** accanto a un campo rovescia il filtro: entra tutto tranne quello scelto. Se il tuo utente è legato a una sezione, le stampe restano su quella.

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Stampa** | Compone la stampa. |
| **Azzera** | Riporta i campi ai valori di partenza. |
| **Contabilizza** | Solo per **Contabilizza Effetti**. |
| **Genera File** | Solo per il flusso RI.BA. |
| **Aggiorna**, **Apri**, **Incassa** | Solo per i clienti e solo con **Credito Circolante** scelto. |

## Come si fa

### Stampare

1. Scegli la voce.
2. Completa i filtri.
3. Premi **Stampa**: compare il PDF.

### Stampare le RI.BA.

1. Scegli **Stampa RI.BA.** e i filtri.
2. In **Formato Stampa** scegli MODULO o TABULATO.
3. Premi **Stampa**.

!!! warning

    Con MODULO le ricevute vengono segnate come stampate e non escono più, salvo spuntare **Includi RI.BA. Stampate**. Il TABULATO non segna niente.

### Versare un assegno

1. Scegli **Credito Circolante**. In rosso gli assegni già incassabili.
2. Clicca la riga e premi **Incassa**.
3. Conferma, indica la **Data Incasso** e premi **Incassa**.

Viene registrato il movimento di Prima Nota e chiuse le scadenze della distinta.

### Contabilizzare gli effetti

1. Scegli **Contabilizza Effetti**, i periodi, il tipo e la **Causale Contabile**.
2. In **Data Contabilizzazione** scegli **Data Diversa**, **Data Emissione** o **Data Scadenza**.
3. Premi **Contabilizza**.
4. Rispondi a *Vuoi marcare come incassate le scadenze contabilizzate ?*

!!! warning

    Vengono scritti movimenti di Prima Nota: controlla bene i filtri prima di confermare.

L'effetto di una ricevuta chiude il conto su cui la ricevuta è contabilizzata, di solito i *crediti da ricevute fiscali*, e non quello del cliente,
come [in una distinta](distinte.md).

### Creare il file RI.BA. per la banca

1. Scegli **Generazione File Flusso RI.BA.**
2. Controlla **Banca Ditta** e **Codice SIA Ditta**.
3. Premi **Genera File**: viene scaricato il file *riba.txt*.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Indichi la data iniziale di scadenza.* / *Indichi la data iniziale di emissione.* / *Indichi la data iniziale.* | Data mancante. | Compilala. |
| *La data finale di scadenza non può precedere quella iniziale.* (e simili per emissione e documento) | Periodo rovesciato. | Correggilo. |
| *"Escludi" è spuntato: indichi &lt;cosa&gt; da escludere.* | **Escludi** senza codice. | Indica il codice o togli la spunta. |
| *Indichi la data di riferimento.* | Data mancante. | Compilala. |
| *Il cliente finale non può precedere quello iniziale.* | Intervallo errato. | Correggilo. |
| *La data iniziale deve appartenere all'esercizio &lt;anno&gt;.* (o *finale*) | Periodo fuori esercizio. | Correggilo. |
| *Il numero di scadenza finale non può precedere quello iniziale.* | Numeri errati. | Correggili. |
| *Indichi la causale contabile.* / *La causale contabile deve essere del Libro Giornale.* / *La causale contabile deve essere riferita ai clienti.* | Causale mancante o non adatta. | Scegline un'altra. |
| *L’esercizio della data di contabilizzazione risulta chiuso. Vuoi contabilizzare lo stesso?* | Esercizio chiuso. | Conferma solo se sei sicuro. |
| *La ricevuta &lt;numero&gt; del &lt;anno&gt; non si è potuta leggere nell'archivio del suo esercizio: l'incasso è andato sul conto del cliente. Se era contabilizzata su un altro conto, chiudilo con un movimento di Prima Nota.* (o *Le ricevute …*, se sono più di una) | L'archivio di quell'esercizio non c'è più, non si apre o non contiene la ricevuta. Gli effetti sono contabilizzati lo stesso. | Se la ricevuta era sui *crediti da ricevute*, spostaci l'avere con un movimento di Prima Nota. |
| *Nessun effetto corrisponde ai filtri: non è stato scritto nessun movimento.* | Niente da contabilizzare. | Controlla i filtri. |
| *Indichi il codice SIA della ditta.* / *Indichi la banca della ditta.* | Dati per il flusso mancanti. | Compilali. |
| *Nessuna RI.BA. corrisponde ai filtri: il file non è stato generato.* | Nessuna ricevuta. | Controlla i filtri. |
| *Selezioni prima una distinta.* | Nessun assegno scelto. | Clicca la riga. |
| *La data d'incasso dell'assegno non può essere uguale o antecedente a quella della distinta di incasso!* | Data errata. | Indica una data successiva. |
| *La data d'incasso deve appartenere all'esercizio &lt;anno&gt;.* | Data fuori esercizio. | Correggila. |

## Vedi anche

- [Scadenziario](scadenziario.md)
- [Distinte](distinte.md)
