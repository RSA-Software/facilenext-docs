---
title: Carico Merci
description: "Registrazione della merce arrivata dai fornitori: testata, righe, lotti, prezzi di vendita ed etichette."
percorso: Magazzino ▸ Carico Merci
pagina: CaricoMerciView.vue
---

# Carico Merci

Registra la merce arrivata da un fornitore e aumenta l'esistenza degli articoli. Dalla stessa scheda aggiorni i prezzi di vendita e stampi etichette e frontalini.

!!! info "In sintesi"

    - **Dove si trova:** menu **Magazzino** ▸ **Carico Merci**
    - **Quando si usa:** a ogni consegna, con il DDT o la fattura del fornitore in mano

---

## A cosa serve

Un carico è un documento con una testata (fornitore, causale, estremi del DDT o della fattura) e una riga per ogni articolo ricevuto. Ogni riga diventa un movimento di magazzino: alza l'esistenza nel deposito e aggiorna l'ultimo prezzo d'acquisto.

Esempio: BIANCHI SPA consegna 10 cartoni con il DDT 125. Crei un carico con quel fornitore e quel DDT, inserisci gli articoli con quantità e prezzo, e la merce è disponibile per la vendita. Quando arriva la fattura ne attribuisci il numero dal [Controllo Merci in Entrata](controllo-merci.md).

## Prima di cominciare

- Il [fornitore](../archivi/fornitori.md) e il [deposito](../archivi/depositi.md) devono esistere.
- Serve una [causale di magazzino](../archivi/causali-magazzino.md), cioè il codice che dice che cosa fa il movimento: qui dev'essere di carico e riferita ai fornitori. Il programma propone quella impostata nella scheda della [ditta](../archivi/ditte.md).

## La schermata

![Carico Merci: la schermata](../assets/img/magazzino/carico-merci.png)

La voce di menu apre l'elenco dei carichi. Aprendone uno, o creandone uno nuovo, compare la scheda, con i comandi in alto e quattro linguette: **Righe**, **Totali**, **Note** e **Allegati**. **Totali** e **Allegati** si aprono solo dopo il primo salvataggio.

La fascia **Dati del Documento** si apre e si chiude per lasciare spazio alle righe. In basso restano sempre visibili **Righe**, **Q.ta**, **Colli**, **Imponibile**, **IVA** e **Totale**.

Accanto al titolo i contrassegni dicono se il carico è **Chiuso**, contabilizzato (**Cont.** con il numero) o **Verificato**.

## Campi e indicatori

### Elenco

| Elemento | Descrizione |
|---|---|
| **Data Inizio** e **Data Fine** | Il periodo mostrato: in partenza l'ultimo mese. |
| **Registro** | La serie di numerazione dei carichi, indicata da una lettera. Ogni registro ha numeri propri. Un carico nuovo prende il registro scelto qui, oppure `A` se hai lasciato `TUTTI`. |
| **Fornitore** | Limita l'elenco a un fornitore. |

### Dati del documento

| Elemento | Descrizione |
|---|---|
| **Numero**, **Registro**, **Data** | Il numero lo assegna il programma al salvataggio. |
| **Sezione** | Il ramo o punto vendita della ditta a cui si riferisce il carico. |
| **Stato** | L'esito della consegna, per esempio `NORMALE`, `PREZZI DA CONTROLLARE`, `MERCE ACCETTATA CON RISERVA` o `CONFEZIONI DANNEGGIATE`. |
| **Gruppo** | Un codice libero per raggruppare i carichi. |
| **Verificato** | Segna il carico come controllato con la fattura. Lo modifica solo l'amministratore. |
| **Fornitore**, **Causale**, **Operatore** | Chi consegna, il tipo di movimento e chi registra. |
| **Commessa**, **Centro di Costo** | Compaiono solo se la causale li gestisce. |
| **Fattura** e **Data Fattura** | Gli estremi della fattura del fornitore, se c'è già. |
| **DDT/Bolla** e **Data DDT** | Gli estremi del documento di trasporto. |
| **Ordine Fornitore** e **Data Ordine** | L'ordine da cui nasce la consegna. |
| **%Sconto** e **%Spese** | Sconto e spese applicati a tutte le righe. |
| **Num. Pedane**, **Costo Pedane**, **Vettore** | I dati del trasporto. |

Il deposito non è in testata: il programma usa quello dell'utente o quello attivo della ditta, e su ogni riga lo puoi cambiare.

### Scheda della riga

| Elemento | Descrizione |
|---|---|
| **Articolo** | Il codice, anche letto dal codice a barre. Se non esiste puoi crearlo qui. |
| **Ultimi Acquisti** | Gli ultimi quattro acquisti dell'articolo, per confrontare il prezzo. |
| **Quantità**, **Prezzo**, **Colli** | Quantità ricevuta, prezzo unitario di acquisto e numero di colli. |
| **Spese Un.** | Le spese da aggiungere al costo di ogni unità. |
| **%Sconto 1** … **7** | Sconti in cascata: ognuno si applica a ciò che resta dopo il precedente. |
| **Sc. Merce** | La quantità ricevuta in omaggio. |
| **Sconto €** | Uno sconto in valore. |
| **%Sc. Testata** | Lo sconto della testata. Non si modifica qui. |
| **Deposito**, **Commessa**, **Centro di Costo**, **Riferimento** | La destinazione della riga. |
| **Lotto**, **SSCC**, **GTIN**, **Scadenza** | I dati di tracciabilità: partita di produzione, codice del pallet, codice della confezione e scadenza. Compaiono solo se la ditta usa i lotti. |
| **Seriali** | Le matricole, per gli articoli che le gestiscono. |

Quando scrivi un codice, anche con il lettore di codici a barre, il programma legge descrizione, IVA, unità di misura e prezzo dell'articolo. Puoi premere subito **Salva**: aspetta che arrivino. Se scrivi un altro codice vale l'ultimo. Un prezzo che scrivi tu dopo il codice resta. Se cambi l'articolo, anche in una riga già salvata, prezzo e sconti diventano quelli proposti per il nuovo articolo; lotto, SSCC, GTIN, scadenza e numeri di serie si svuotano: riscrivili. Se in una riga già salvata torni all'articolo di prima, tornano com'erano; se intanto ne hai scritto uno a mano, resta solo quello.

Nella griglia delle righe le colonne **Spese**, **Lotto**, **SSCC**, **GTIN**, **Scadenza**, **Riferimento**, **Deposito**, **Commessa** e **Cen. Costo** compaiono solo se almeno una riga le usa.

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Salva** (++f2++) | Salva la testata. La prima volta assegna il numero e rende possibile inserire le righe. |
| **Aggiungi Riga** (++f3++) | Apre la scheda **Inserimento Articolo**. |
| **Da Ordine** | Riporta nel carico le righe di un ordine a fornitore. Vedi [Carico da Ordini](carico-ordini.md). |
| **Da Lettore** | Legge il file di un lettore portatile. |
| **Movimento** | Stampa il carico. |
| **Ricarichi** | Stampa i ricarichi, cioè la differenza fra costo e prezzo di vendita. |
| **Etichette** e **Etichette su File** | Preparano le etichette degli articoli, in stampa o in un file. |
| **Frontalini - Tutti** e **Frontalini - Solo Variazioni** | Stampano i cartellini prezzo, per tutte le righe o solo per i prezzi cambiati. |
| **Confronto Ult. Prezzo Acquisto** | Stampa il confronto fra il prezzo del carico e l'acquisto precedente. |
| **Codici Seriali Articoli** | Stampa le matricole. Compare solo se il carico ne contiene. |

Nella scheda della riga, **Ricarico** apre i prezzi dei listini di vendita e **Barcode** legge i codici a barre di confezione che contengono anche lotto e scadenza. **Barcode** compare solo se la ditta usa i lotti.

## Come si fa

### Registrare un carico

1. Nell'elenco premi **Aggiungi**.
2. Indica **Fornitore**, **DDT/Bolla** e **Data DDT**.
3. Se hai già la fattura, compila **Fattura** e **Data Fattura**.
4. Premi **Salva**.
5. Premi **Aggiungi Riga**.
6. Indica l'articolo, la quantità e il prezzo.
7. Premi **Salva**: la riga entra nel carico e la scheda resta aperta per la successiva.
8. Finite le righe premi **Annulla**: nella griglia vedi gli articoli e in basso i totali da confrontare con il documento.

### Creare un articolo durante il carico

1. Nella scheda della riga scrivi il codice nuovo.
2. Alla domanda *Vuoi crearlo?* conferma.
3. Compila almeno **Descrizione**, **Cod. IVA** e **Reparto**.
4. Completa quantità e prezzo.
5. Premi **Salva**: l'articolo entra in archivio insieme alla riga.

### Caricare da un lettore portatile

1. Scarica sul computer il file del lettore.
2. Nella scheda del carico premi **Da Lettore**.
3. Scegli il modello: Meteor Eco 486, BCP8000 - ET8000, Meteor PT10, Unitech PT630D, Zebex 2030, Eia Thunder, DENSO N661 o Inateck P6 - P7.
4. Scegli il file: le righe lette compaiono nella griglia. I codici non trovati ti vengono elencati e restano fuori.

### Aggiornare i prezzi di vendita

1. Salva la riga: se la ditta aggiorna i listini dal carico, compare *Vuoi aggiornare i listini?*.
2. Conferma.
3. Controlla i prezzi proposti e correggili se serve.
4. Salva: i listini di vendita prendono i nuovi prezzi.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Salvare prima i dati del documento: le righe si appoggiano al numero di carico, che nasce con il salvataggio della testata.* | Hai chiesto una riga su un carico non ancora salvato. | Premi **Salva**, poi aggiungi le righe. |
| *Il codice del Fornitore non è valido o disponibile.* | Il fornitore manca o non esiste. | Sceglilo dalla lente. |
| *Il codice della Causale di Magazzino richiesto non è valido o disponibile.* | La causale manca o non esiste. | Sceglila dalla lente. |
| *La Causale deve essere di Carico e in Relazione con Fornitori.* | La causale scelta serve ad altro. | Scegli una causale di carico da fornitore. |
| *Data fuori dell'esercizio corrente! Vuoi continuare?* | La data del carico non è nell'anno di lavoro. | Premi **Correggi**, oppure **Continua** se è voluto. |
| *Anomala differenza tra data carico e data documento. Si prega di verificarne la correttezza. Vuoi continuare?* | Fra le due date passano più di 60 giorni. Un avviso uguale esiste per la data della fattura. | Controlla l'anno e correggi. |
| *Articolo Inesistente!* | Il codice non è in archivio. | Correggilo, oppure conferma *Vuoi crearlo?*. |
| *La riga non è stata salvata: l'articolo &lt;codice&gt; non è stato letto. Premi di nuovo Salva per riprovare.* | Hai premuto **Salva** sulla riga, ma l'articolo non si è potuto leggere: la connessione si è interrotta o non c'è stata risposta entro 10 secondi. | Premi di nuovo **Salva**: l'articolo si rilegge. Se il messaggio torna, controlla la connessione. |
| *La riga non è stata salvata: i dati dell'articolo non sono arrivati. Controlla il prezzo e premi di nuovo Salva.* | L'articolo c'è, ma il suo prezzo non è arrivato. | Controlla prezzo e sconti, scrivili se mancano e premi di nuovo **Salva**: la riga si registra come la vedi. |
| *Il codice articolo contiene un carattere non ammesso ( ? _ % * \ / . ).* | Il codice nuovo ha un carattere vietato. | Toglilo. |
| *Indicare l'aliquota IVA.* | Manca l'IVA dell'articolo nuovo. Messaggi simili chiedono descrizione e reparto. | Compila il campo. |
| *Nessuna lettura nel file. Per questo lettore il file e' di solito "&lt;file&gt;".* | Il file è vuoto o è di un altro lettore. | Controlla modello e file. |
| *Codici non trovati in archivio, non riportati: &lt;codici&gt;* | Il lettore ha letto codici sconosciuti. | Crea gli articoli e inserisci le righe a mano. |
| *Non ci sono Frontalini da stampare !* | Nessuna riga richiede un frontalino. | Con **Frontalini - Solo Variazioni** è normale se nessun prezzo è cambiato. |
| *Non ci sono ordini da ricevere per questo fornitore.* | Hai premuto **Da Ordine** ma non ci sono ordini aperti. | Controlla il fornitore o inserisci le righe a mano. |
| *Il record è stato modificato da un altro nodo della rete.* | Un collega ha cambiato lo stesso carico. | Riapri il carico e ripeti la modifica. |

## Note

!!! warning "La testata comanda sulle righe"

    Se cambi date, fornitore, sconto, spese o causale di un carico già compilato, il salvataggio aggiorna tutte le righe.

!!! warning "Eliminare un carico"

    Con il carico spariscono i suoi movimenti di magazzino, le note e gli allegati: l'esistenza degli articoli scende.

- Alcuni modelli di etichetta e di frontalino usano comandi diretti della stampante e dal browser non si possono stampare: il programma te lo dice.

## Vedi anche

- [Carico da Ordini](carico-ordini.md)
- [Controllo Merci in Entrata](controllo-merci.md)
- [Caricare la merce](../come-si-fa/caricare-la-merce.md)
- [Movimenti di Magazzino](movimenti.md)
