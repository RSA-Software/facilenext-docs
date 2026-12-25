---
title: Scontrini
description: "Ritrovare gli scontrini emessi, correggerli, fatturarli, stamparne i riepiloghi e controllare i punti rientrati."
percorso: Vendite ▸ Scontrini
pagina: ScontriniView.vue
---

# Scontrini

Qui ritrovi gli scontrini già emessi, ne correggi i dati, ne ricavi la fattura e stampi i riepiloghi.

!!! info "In sintesi"

    - **Dove si trova:** Vendite ▸ Scontrini ▸ Gestione Scontrini, Stampe Scontrini, Controllo Conferimento.
    - **Quando si usa:** dopo la vendita, quando un cliente chiede la fattura, quando vanno controllati gli incassi o i punti fedeltà.

---

## A cosa serve

Gli scontrini nascono dalla [Vendita al banco](vendita-al-banco.md) e dal [Pos TouchScreen](pos-touchscreen.md): da qui non se ne creano. Si consultano, si completano (per esempio con il codice fiscale) e si trasformano in fattura.

## Prima di cominciare

- Almeno uno scontrino emesso.
- Per la fattura, il cliente nei [Clienti](../archivi/clienti.md).

## La schermata

![Scontrini: la schermata](../assets/img/vendite/scontrini.png)

**Gestione Scontrini** apre l'elenco **Scontrini** con gli scontrini di oggi. In fondo ci sono **Scontrini estratti** e **Totale**. Il doppio clic su una riga apre la scheda dello scontrino, con le righe vendute, i pagamenti e l'IVA.

## Campi e indicatori

### Filtri

| Elemento | Descrizione |
|---|---|
| **Data Iniziale**, **Data Finale** | Il periodo; in partenza è oggi. |
| **Registro**, **Operatore**, **Cliente** | Restringono l'elenco. |
| **Matricola** | La matricola del registratore. L'asterisco sta per qualunque testo, il punto interrogativo per un carattere. |
| **Tipologia** | **TUTTI**, **CON FATTURA**, **CON GIFT CARD**, **NON TRASMESSI**. |

### Elenco

| Elemento | Descrizione |
|---|---|
| **S.F.**, **Azz.** | Numero dello scontrino fiscale e numero dell'azzeramento, cioè della chiusura giornaliera del registratore. |
| **Fidelity** | La tessera fedeltà. |
| **Sync** | Se lo scontrino è già stato trasmesso alla sede. |
| **Fattura** | La fattura emessa da quello scontrino. |

### Scheda dello scontrino

| Elemento | Descrizione |
|---|---|
| **Data**, **Ora**, **Cliente**, **Operatore**, **Causale**, **Agente** | I dati generali. L'operatore può essere bloccato dalla ditta. |
| **Tipo Inv. 730** | Operazione per il sistema Tessera Sanitaria: **INS** inserimento, **VAR** variazione, **RIMB** rimborso, **CANC** cancellazione. |
| **Parlante** | Scontrino con il codice fiscale del cliente. |
| **Esc. Invio 730** | Esclude lo scontrino dall'invio al sistema Tessera Sanitaria. |
| **Matricola**, **Num. S.F.**, **Num. Azzer.** | Gli estremi sul registratore. |
| **Cod. Fiscale**, **Cod. Lotteria**, **Tessera N.** | Dati del cliente. |
| **Punti Erogati**, **Punti Detratti** | Punti fedeltà dati e usati. |

## Pulsanti e comandi

### Elenco

| Comando | Effetto |
|---|---|
| **Modifica** | Apre la scheda dello scontrino. |
| **Esp. Excel** | Esporta l'elenco. |
| **Forza Invio** | Rimanda lo scontrino alla prossima sincronizzazione. |

### Scheda

| Comando | Effetto |
|---|---|
| **Salva** | Registra le modifiche. |
| **Note** | Apre una nota libera. |
| **Stampa** | Stampa lo scontrino in PDF. |
| **Fattura** | Emette la fattura. |
| **Forza Invio** | Come nell'elenco. |
| **Elimina** | Cancella lo scontrino. Solo per l'amministratore. |
| **Movimento** | Su una riga, apre il movimento di magazzino corrispondente. |

## Come si fa

### Emettere la fattura di uno scontrino

1. Apri **Vendite ▸ Scontrini ▸ Gestione Scontrini** e trova lo scontrino.
2. Aprilo con il doppio clic.
3. Se manca, indica il **Cliente** e premi **Salva**.
4. Premi **Fattura** e conferma *Confermi l'emissione della fattura?*.
5. Alla domanda finale rispondi sì per aprire la fattura appena emessa.

La merce non viene scaricata di nuovo: è già uscita con lo scontrino.

### Eliminare uno scontrino

1. Apri lo scontrino.
2. Premi **Elimina** e conferma.

!!! warning "Si cancellano anche i movimenti"

    Insieme allo scontrino spariscono i suoi movimenti di magazzino e l'operazione non si annulla. Quello che il registratore ha già trasmesso all'Agenzia delle Entrate non cambia.

### Stampe Scontrini

1. Apri **Vendite ▸ Scontrini ▸ Stampe Scontrini**.
2. Scegli la stampa: **Stampa Punti**, i punti dei clienti nel periodo; **Riepilogo Scontrini**, uno scontrino per riga; **Riepilogo IVA Scontrini**, gli imponibili per aliquota.
3. Indica il periodo e, se servono, ore, registro, cliente, operatore, agente e causale. Un codice vuoto non filtra.
4. In **Filtro** scegli **TUTTI**, **SENZA EMISSIONE FATTURA** o **CON EMISSIONE FATTURA**.
5. Premi **Stampa**: si apre il PDF.

**Aggiorna** rilegge le date dall'archivio, **Azzera** riporta i campi ai valori di partenza. Nella **Stampa Punti** gli scontrini senza cliente restano sempre fuori.

### Controllo Conferimento

Serve quando il cliente restituisce gli scontrini per riscuotere i punti: leggendo il codice a barre stampato sullo scontrino registri quanti punti sono rientrati.

1. Apri **Vendite ▸ Scontrini ▸ Controllo Conferimento**: la schermata si intitola **Controllo Rientro Punti**.
2. Leggi il codice in **Codice a Barre**: i punti si registrano subito.
3. Controlla **Ultimo Conferimento** e i totali **Punti Erogati** e **Totale Rientrati**.
4. Continua con gli altri scontrini.

**Azzera** svuota i totali a video, non i punti già registrati.

### Vedere gli scontrini di un articolo

La schermata **Scontrini Articoli** elenca gli scontrini in cui compare un articolo: indichi **Articolo**, **Data Iniziale** e **Data Finale**. Il doppio clic su una riga apre il movimento. Non ha una voce di menu.

<!-- DA VERIFICARE: da dove si apre oggi la schermata Scontrini Articoli, che non ha voce di menu né un collegamento dalle altre schermate? -->

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *E' necessario selezionare una riga!* | Nessuno scontrino selezionato. | Clicca sulla riga. |
| *Indicare la data dello scontrino.* | Manca la data. | Compilala. |
| *Codice Fiscale non valido!* | Il codice è scritto male. | Correggilo. |
| *Lo scontrino non ha un cliente: non e' possibile emettere la fattura.* | Manca il cliente. | Indicalo e salva. |
| *Lo scontrino non ha righe da fatturare.* | Lo scontrino non ha movimenti di vendita. | Emetti la fattura a mano da [Gestione documenti](gestione-documenti.md). |
| *Non ci sono scontrini in archivio per l'anno &lt;anno&gt;: la stampa uscirebbe vuota.* | Nessuno scontrino nell'esercizio. | Controlla in quale esercizio stai lavorando. |
| *L'ora finale precede quella iniziale.* | Fascia oraria rovesciata. | Correggi le ore. |
| *Codice a barre non valido!* | Il codice letto non è di uno scontrino. | Rileggilo. |
| *Punti rientrati superiori ai punti erogati!* | Sono rientrati più punti di quelli dati. | I punti sono già registrati: controlla di non aver letto due volte lo stesso scontrino. |
| *Cliente sul barcode diverso da cliente su Conferimento!* | Il cliente non è quello dello scontrino. | I punti sono già registrati: verifica lo scontrino. |

## Note

Nessuna nota.

## Vedi anche

- [Vendita al banco](vendita-al-banco.md)
- [Pos TouchScreen](pos-touchscreen.md)
- [Gestione documenti](gestione-documenti.md)
