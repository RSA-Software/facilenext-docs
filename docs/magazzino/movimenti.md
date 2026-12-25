---
title: Movimenti di Magazzino
description: "Elenco dei movimenti di carico e scarico e inserimento di un movimento singolo."
percorso: Magazzino ▸ Movimenti di Magazzino
pagina: MovimentiView.vue
---

# Movimenti di Magazzino

Mostra ogni entrata e uscita di merce e permette di registrarne una a mano.

!!! info "In sintesi"

    - **Dove si trova:** menu **Magazzino** ▸ **Movimenti di Magazzino**
    - **Quando si usa:** per capire com'è cambiata l'esistenza di un articolo, o per una rettifica, un consumo interno, un trasferimento fra depositi

---

## A cosa serve

Quasi tutti i movimenti nascono da soli: li scrivono i carichi merci, i documenti di vendita, gli scontrini, la produzione e l'inventario. Qui li vedi tutti insieme e ne inserisci uno singolo quando non c'è un documento. Per esempio, scarichi due pezzi rotti con una causale di scarico.

La **causale** decide tutto: se il movimento aggiunge o toglie, se è una vendita, un reso o un trasferimento, e se riguarda un cliente o un fornitore.

## Prima di cominciare

- Serve la [causale di magazzino](../archivi/causali-magazzino.md) adatta all'operazione.

## La schermata

![Movimenti di Magazzino: la schermata](../assets/img/magazzino/movimenti.png)

L'elenco mostra i movimenti dal 1° gennaio dell'anno di lavoro. Nella scheda i riquadri raccolgono documento, tabelle collegate, articolo, quantità e valori, sconti e note; in fondo ci sono il deposito e il totale calcolato.

## Campi e indicatori

### Filtri dell'elenco

| Elemento | Descrizione |
|---|---|
| **Dal**, **Al** | Il periodo. |
| **Causale**, **Deposito**, **Articolo** | In partenza prendono tutto. |

### Documento e tabelle collegate

| Elemento | Descrizione |
|---|---|
| **Anno**, **Numero** | Li assegna il programma. |
| **Data** | Il giorno del movimento. |
| **Num. Documento**, **Data Documento**, **Num. Fattura**, **Data Fattura** | Gli estremi del documento, se c'è. |
| **Gruppo** | Un codice libero con cui raggruppare i movimenti nelle stampe. |
| **Causale** | Il tipo di movimento. |
| **Deposito** | In partenza quello preferito dell'utente. |
| **Cliente** o **Fornitore** | L'etichetta segue la causale. Se la causale non prevede un soggetto il campo è disattivato. |
| **Destinazione**, **Agente**, **Operatore** | L'agente c'è solo con le causali riferite ai clienti. |
| **Commessa**, **Cen. Costo/Ricavo** | Con l'asterisco se la causale li rende obbligatori. |
| **Al Deposito**, **Causale 2** | Il deposito di arrivo e la causale del secondo movimento, nelle causali di trasferimento. Si vedono solo su un movimento nuovo. |

### Articolo, quantità e valori

| Elemento | Descrizione |
|---|---|
| **Codice**, **Descrizione**, **Misure** | L'articolo movimentato. |
| **Coef. Convers.** | Quante unità di magazzino vale l'unità indicata. |
| **Listino 1**, **2**, **3**, **Ult. Prezzo Acq.**, **Esistenza**, **Ultimo Acquisto**, **Ultima Vendita** | Dati dell'articolo, solo da leggere. L'esistenza è quella del deposito scelto. |
| **Quantità**, **Prezzo**, **Colli** | Il prezzo proposto è l'ultimo d'acquisto per un carico, quello del listino del cliente per uno scarico. |
| **Sconto Merce**, **Sconto €**, **%Sc. 1** … **8** | Omaggio, sconto in valore e sconti in cascata. |
| **Spese** o **Costo** | Le spese su un carico, il costo della merce su uno scarico. |
| **Sostituzione** | Nel riquadro **Reso**, solo per gli scarichi a cliente: segna la merce data in cambio di un reso. |
| **Lotto**, **SSCC**, **GTIN**, **Scadenza** | Se la ditta e l'articolo usano i lotti. |

**Partita** e le tare compaiono solo con la licenza per l'ortofrutta; i contributi solo con quelle per supermercati e bevande.

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Nuovo**, **Modifica**, **Elimina** | Gestiscono il movimento. |
| **Esp. Excel** | Scarica l'elenco. |
| **Elenco** | Dalla scheda torna ai movimenti. |
| **Salva** | Registra il movimento. |

## Come si fa

### Registrare un movimento

1. Premi **Nuovo**.
2. Controlla la **Data**.
3. Scegli la **Causale**.
4. Se il campo è attivo, indica il cliente o il fornitore.
5. Scegli l'articolo e scrivi la **Quantità**.
6. Controlla il **Prezzo**.
7. Premi **Salva**: la scheda mostra il numero assegnato e l'esistenza cambia.

### Trasferire merce fra due depositi

1. Premi **Nuovo**.
2. Scegli una causale di trasferimento: compaiono **Al Deposito** e **Causale 2**.
3. Indica il **Deposito** di partenza, l'articolo e la quantità.
4. Premi **Salva**: oltre al movimento di uscita nasce quello di entrata nell'altro deposito.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Indicare la causale di magazzino.* | Manca la causale. Messaggi simili chiedono data, deposito e articolo. | Compila il campo. |
| *La quantita non puo essere zero.* | Quantità a zero. | Scrivila. |
| *Il coefficiente di conversione deve essere maggiore di zero.* | **Coef. Convers.** è zero. | Metti 1 se non c'è conversione. |
| *Data fuori dall'esercizio corrente. Vuoi continuare ?* | La data è di un altro anno. | Correggila, o premi **Continua** se è voluto. |
| *Commessa obbligatoria per questa causale.* | La causale la richiede. Lo stesso vale per il centro di costo. | Indicala. |
| *La Causale di Magazzino non è in Relazione corretta con i Clienti o i Fornitori.* | Causale e soggetto non corrispondono. | Cambia causale o soggetto. |
| *Il lotto non è valido o disponibile.* | Il lotto non esiste per l'articolo. | Controlla il lotto. |
| *Vuoi eliminare il movimento &lt;anno/numero&gt; ?* | Hai premuto **Elimina**. | Conferma: l'esistenza torna com'era. |

## Note

!!! warning "I trasferimenti già salvati"

    Il secondo movimento nasce solo al primo salvataggio. Se poi correggi o elimini il primo, sistema a mano anche l'altro.

- Un movimento inserito qui non scrive nulla in contabilità.
- Per correggere la merce di un carico o di un documento, modifica quel documento.
- Se cambi la causale con una riferita a un soggetto diverso, il programma svuota cliente o fornitore, destinazione, agente e sconto.

## Vedi anche

- [Importa Movimenti da Excel](importa-movimenti.md)
- [Interrogazione Articolo](interrogazione-articolo.md)
- [Stampe di Magazzino](stampe-magazzino.md)
