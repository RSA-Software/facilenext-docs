---
title: Vendita al banco
description: "Vendere al banco da tastiera o con il lettore: scontrino, scarico di magazzino o documento."
percorso: Vendite ▸ Vendite al Banco
pagina: VenditeAlBancoView.vue
---

# Vendita al banco

Qui metti in riga gli articoli che il cliente compra e scegli come chiudere la vendita: scontrino, documento o semplice scarico di magazzino.

!!! info "In sintesi"

    - **Dove si trova:** Vendite ▸ Vendite al Banco.
    - **Quando si usa:** per vendere a chi hai davanti, con la tastiera e il lettore di codici a barre. Per lo schermo tattile c'è il [Pos TouchScreen](pos-touchscreen.md).

---

## A cosa serve

La stessa schermata serve il privato che vuole lo scontrino e il cliente con partita IVA che vuole la fattura: prima metti gli articoli in riga, poi decidi con che cosa uscire. Puoi tenere aperte fino a cinque vendite insieme: se un cliente torna indietro a prendere un articolo, ne servi un altro in una scheda diversa.

## Prima di cominciare

- Gli [Articoli](../archivi/articoli.md) con i prezzi nei [Listini di vendita](../archivi/listini-vendita.md) e almeno un [Deposito](../archivi/depositi.md).
- Nella [Ditta](../archivi/ditte.md) le causali di magazzino delle vendite e delle vendite senza documenti: la causale dice al programma se la merce entra o esce.
- Per lo scontrino, una stampante fiscale fra le [Casse](../casse/casse.md).
- Se la ditta usa gli operatori, il tuo codice operatore.

## La schermata

![Vendita al banco: la schermata](../assets/img/vendite/vendita-al-banco.png)

In alto ci sono cinque schede, da **Cliente 1** a **Cliente 5**: ognuna è una vendita a sé. Quando indichi il cliente, la scheda prende il suo nome; accanto c'è il numero delle righe.

Sotto, il riquadro **Cliente** dice a chi vendi e il riquadro **Cassa** serve a cercare gli articoli. Al centro c'è la griglia delle righe, in fondo i totali. I comandi che non entrano nella barra stanno nel menu ⋮.

## Campi e indicatori

### Testata

| Elemento | Descrizione |
|---|---|
| **Cliente** | Il codice del cliente. Vuoto vuol dire vendita anonima, **BANCO**. |
| **Indirizzo** | L'indirizzo del cliente. |
| **Tipo Vendita** | **N - Normale**, **T - Trasfert**, **C - Conto Servizi**, **D - Delivery**. |
| **Listino**, **% Sconto** | Listino e sconto della vendita. Li propone il cliente. |
| **Data** | La data della vendita; deve cadere nell'esercizio in corso. |
| **Operatore** | Chi sta vendendo. Compare solo se la ditta usa gli operatori. |
| **Deposito** | Il magazzino da cui esce la merce. |
| **Articolo** | Codice, codice a barre o codice del fornitore. Accetta anche i codici della bilancia e la tessera fedeltà, che seleziona il cliente. |
| **RESI ATTIVO** | Compare quando la scheda registra un reso. |

### Griglia

| Elemento | Descrizione |
|---|---|
| **Dep.**, **Codice**, **Descrizione**, **Mis.** | Deposito, articolo e unità di misura. |
| **Quantità**, **Colli** | Quanto vendi. |
| **Prezzo Unit.**, **%Sc.1** … **%Sc.7**, **Sco. €**, **Sco. Merce** | Prezzo e sconti della riga. Gli sconti in percentuale si applicano uno dopo l'altro. |
| **Vendita** | **Vendita** oppure **Sostituzione**: la merce sostituita non aumenta il totale. |
| **Importo** | Il totale della riga. |

Clicca su una cella per modificarla. Le colonne che non vedi compaiono solo sugli schermi larghi: tutti i dati sono comunque nella scheda della riga. Se la ditta blocca i prezzi di vendita, chi non è amministratore cambia solo **Quantità** e **Colli**.

### Scheda della riga

| Elemento | Descrizione |
|---|---|
| **Articolo** | **Deposito**, **Codice**, **Cod. Fornitore** e **Descrizione**. ++f10++ nella descrizione apre le note particolari. |
| **Quantità e Prezzo** | **Unità di Misura**, **Colli**, **Quantità**, **Prezzo Unitario**, **Codice IVA**. |
| **Sconti** | I sette sconti, **Sconto €**, **Sconto Merce**, **% Provvigione**, **% Capo area** e il tipo di riga. |
| **Ultime Vendite** | A che prezzo l'articolo è stato venduto le ultime volte. |
| **Magazzino** | **Esistenza** è la merce che c'è; **Disponibilità** è quella che resta tolti gli ordini e gli impegni. |
| **Peso e Lotto** | Peso, lotto e scadenza. |

### Finestra Emissione Scontrino Fiscale

| Elemento | Descrizione |
|---|---|
| **Da Pagare**, **Rimanente**, **Resto** | Seguono gli importi che scrivi. |
| **Fidelity** | Tessera, bollini della vendita, bollini disponibili e abbuono del premio. |
| **Totale Scontrino**, **Abbuono**, **Arrotondamento** | L'arrotondamento ai 5 centesimi vale solo sui contanti. |
| **Contante**, **Pagamento Elettronico**, **Assegni**, **Credito** | Come paga il cliente. Il pulsante accanto scrive l'importo rimanente. |
| **Codice Fiscale**, **Codice Lotteria** | Dati facoltativi dello scontrino. Il codice lotteria ha 8 caratteri e vale solo con un pagamento elettronico. |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Scarica** | Scarica il magazzino senza emettere niente. Apre il **Riepilogo Scarico**, con l'IVA per aliquota. |
| **Scontrino** | Apre il pagamento e stampa lo scontrino sul registratore. |
| **Documenti** | Trasforma la vendita in un documento. |
| **Preconto** | Stampa un conto provvisorio, che non ha valore fiscale. |
| **Dati** | Porta in riga articoli presi da altrove: **Foglio Excel**, **Ordine Cliente**, **Preventivo**, **DDT Conto Vendita**, **Lettori e Palmare**, **Esistenza Magazzino**. |
| **Cerca** | Cerca gli articoli e ne porta in riga più d'uno. |
| **Interroga Art.** | Apre l'[Interrogazione Articolo](../magazzino/interrogazione-articolo.md). |
| **Contr. Ordine** | Confronta quello che hai in riga con un ordine del cliente. |
| **Resi** | Passa ai resi: le quantità diventano negative. Il pulsante diventa **Resi Attivo**. |
| **Modifica Riga**, **Elimina Riga** | Lavorano sulla riga selezionata. |
| **Azzera** | Svuota la scheda corrente. |

## Come si fa

### Vendere con lo scontrino

1. Lascia vuoto **Cliente**, oppure indicalo se vuoi il suo listino.
2. Leggi gli articoli con il lettore nella casella **Articolo**, oppure scrivi il codice e premi **Aggiungi**. Con la casella vuota si apre la ricerca.
3. Correggi quantità e prezzo cliccando sulla cella.
4. Premi **Scontrino**.
5. Scrivi quanto paga il cliente accanto al mezzo di pagamento.
6. Premi **Emetti Scontrino**: lo scontrino esce dal registratore, la merce viene scaricata e la scheda si svuota.

Lo stesso articolo passato due volte alle stesse condizioni si somma su una riga sola.

### Emettere una fattura o un altro documento

1. Indica il **Cliente** e metti gli articoli in riga.
2. Premi **Documenti** e scegli il tipo: **Fattura**, **Fattura Accompagnatoria**, **Fattura Ricevuta Fiscale**, **Documento di Trasporto**, **Bolla di Accompagnamento**, **Buono di Consegna**, **Ricevuta Fiscale**, **Nota di Credito**, **Fattura Pro Forma**, **Ordine** o **Preventivo**.
3. Controlla **Registro**, **Sezione** e **Causale Cont.**: vuote, valgono quelle predefinite.
4. Premi **Emetti**: si apre la [scheda del documento](documento.md) già compilata.

### Registrare un reso

1. Con la griglia vuota, premi **Resi**.
2. Alla domanda *Vuoi riprendere le righe da uno scontrino gia' emesso?* rispondi sì se il cliente ha lo scontrino; altrimenti leggi gli articoli.
3. Premi **Scarica**: la merce rientra in magazzino. Il registratore non accetta scontrini con righe negative da questa schermata.

Per rendere la merce a un cliente con partita IVA premi invece **Documenti** e scegli **Nota di Credito**.

### Prelevare da un ordine, da un preventivo o da un DDT in conto vendita

1. Indica il **Cliente**.
2. Premi **Dati** e scegli il tipo di documento.
3. Clicca sul documento in **Documenti del Cliente**.
4. In **Righe da Prelevare** scrivi la quantità in **Da Prelevare**, oppure premi **Tutto il residuo**.
5. Premi **Preleva**: le righe arrivano nella vendita.

!!! warning "Il prelievo segna subito il documento come evaso"

    Quando premi **Preleva**, le quantità risultano già evase sul documento di partenza. Se poi svuoti la scheda senza vendere, il documento resta evaso.

### Controllare la merce preparata per un ordine

1. Indica il **Cliente** e passa in riga la merce preparata.
2. Premi **Contr. Ordine**, scrivi **Anno**, **Numero** e **Registro** dell'ordine e premi **Confronta**.
3. Guarda la colonna **Differenza** fra **Ordinato** e **Venduto**.
4. Se va bene, premi **Evadi e Documenta** e scegli il documento da emettere.

L'ordine viene evaso prima di emettere il documento: se rinunci all'emissione, l'ordine resta evaso.

### Caricare righe da un foglio o da un lettore

1. Premi **Dati** e scegli **Foglio Excel** oppure **Lettori e Palmare**.
2. Per il foglio, incolla le celle o premi **Scegli un .csv**. Serve la riga delle intestazioni con **CODICE** e almeno una fra **QUANTITA** e **COLLI**. Facoltative: **CODDEP**, **DESCRIZIONE**, **PREZZO**, **SCO**, da **SCO1** a **SCO6**, **SCO_VAL**.
3. Per un lettore, scegli il modello e il file che ha scaricato.
4. Controlla l'anteprima e premi **Porta in vendita**.

Se il foglio contiene **PREZZO**, quel prezzo vale al posto del listino.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Scegliere il deposito prima di mettere in riga un articolo.* | Manca il deposito. | Indicalo in **Deposito**. |
| *Scegliere l'operatore prima di mettere in riga un articolo.* | La ditta usa gli operatori. | Indica l'operatore. |
| *Nessun prezzo trovato per &lt;codice&gt;.* | L'articolo non ha un prezzo. | Scrivi il prezzo sulla riga o completa il listino. |
| *Listino di vendita non impostato: saranno utilizzati i prezzi di acquisto.* | La vendita non ha un listino. | Scegli il **Listino**. |
| *Il cliente &lt;codice&gt; e' cessato.* | Il cliente è segnato come cessato. | Scegline un altro o correggi l'anagrafica. |
| *Impossibile continuare.* dopo l'avviso sul fido | Il cliente ha superato il fido, cioè il credito massimo che gli concedi. | Fai incassare o chiedi a un amministratore, che può proseguire. |
| *L'attivazione e la disattivazione del reso si possono fare solo con la griglia vuota.* | Ci sono righe in griglia. | Chiudi la vendita o usa un'altra scheda. |
| *Scontrino non trovato in archivio.* | Lo scontrino del reso non esiste. | Controlla numero e registro. |
| *Lo scontrino scelto e' gia' un reso.* | Hai indicato uno scontrino di reso. | Indica quello di vendita. |
| *Non c'e' abbastanza merce per effettuare la vendita:* | La ditta non permette di vendere più dell'esistenza. | Riduci la quantità o carica la merce. |
| *Il numero di serie &lt;numero&gt; e' gia' stato indicato.* | Il seriale è doppio: ne serve uno per pezzo. | Indica l'altro seriale. |
| *Il registratore non emette vendite con righe in negativo: per un reso usare Scarica.* | Hai chiesto lo scontrino di un reso. | Premi **Scarica**. |
| *Non c'e' nessuna stampante fiscale configurata. Vuoi registrare lo scontrino senza stamparlo?* | Manca il registratore. | Configuralo fra le [Casse](../casse/casse.md). |
| *L'importo incassato non copre il totale dello scontrino.* | I pagamenti sono inferiori al totale. | Completa gli importi. |
| *Si e' in presenza di resto superiore ai 100,00 €. Vuoi proseguire?* | Forse hai scritto un importo sbagliato. | Controlla prima di confermare. |
| *Il codice fiscale (o la partita IVA) non e' valido.* | Il codice è scritto male. | Correggilo o svuota la casella. |
| *Scegliere il cliente: un documento e' intestato a qualcuno.* | Hai premuto **Documenti** senza cliente. | Indica il **Cliente**. |
| *Le righe usano più di quattro aliquote IVA diverse: un documento ne può contenere al massimo quattro. Dividi la vendita in più documenti.* | Hai premuto **Documenti** con cinque o più aliquote in riga. | Emetti due documenti, oppure fai lo scontrino. |
| *Colonna CODICE non trovata nel documento.* | Nel foglio manca l'intestazione. | Aggiungi la riga delle intestazioni. |
| *Vuoi svuotare la scheda corrente? Le righe non ancora scaricate vanno perse.* | Hai premuto **Azzera**. | Conferma solo se vuoi rinunciare alla vendita. |

## Note

- Se la registrazione fallisce dopo la stampa dello scontrino, premi di nuovo **Emetti Scontrino**: lo scontrino non viene ristampato.
- Lo scontrino e lo scarico accettano quante aliquote IVA vuoi. Una fattura o un altro documento ne contiene al massimo quattro.

## Vedi anche

- [Pos TouchScreen](pos-touchscreen.md)
- [Scontrini](scontrini.md)
- [Documento di vendita](documento.md)
- [Articoli](../archivi/articoli.md)
