---
title: Acquisizione ed Esportazione
description: "Letture d'inventario da terminali portatili, palmari, carichi merci e fogli Excel, ed esportazione delle letture."
percorso: Inventario ▸ Acquisizione ed Esportazione
pagina: AcquisizioneEsportazioneInventario.vue
---

# Acquisizione ed Esportazione

Porta nell'inventario molte letture insieme, senza scriverle a mano, e le esporta in Excel.

!!! info "In sintesi"

    - **Dove si trova:** menu **Inventario** ▸ **Acquisizione ed Esportazione**
    - **Quando si usa:** quando conti con un terminale o un palmare, o hai le quantità in un foglio

---

## A cosa serve

A sinistra, in **Quale operazione**, scegli da dove arrivano i dati.

| Operazione | Che cosa fa |
|---|---|
| **Lettori Portatili o Files** | Legge i file di un terminale o le letture del palmare Android. |
| **Da Carico Merci** | Trasforma in letture le righe di un [carico](../magazzino/carico-merci.md), utile per la merce appena arrivata. |
| **Da File Excel** | Legge un foglio con codici e quantità. |
| **Esporta in File Excel** | Scarica le letture già registrate. |

## Prima di cominciare

- Per i terminali: scarica prima il file sul computer con il programma del terminale.
- Per Excel: la riga di intestazione dev'essere nel primo foglio e serve il deposito principale nella scheda della [ditta](../archivi/ditte.md).

## La schermata

![Acquisizione ed Esportazione: la schermata](../assets/img/inventario/acquisizione.png)

A destra ci sono i campi dell'operazione scelta e, dopo l'esecuzione, l'esito con le righe non acquisite.

## Campi e indicatori

### Lettori Portatili o Files

| Elemento | Descrizione |
|---|---|
| **Origine** | Il palmare Android o il modello di terminale: Datalogic, Meteor, Unitech, Zebex, Eia, Symbol, Tysso o Denso. |
| **Deposito**, **Sezione** | Dove registrare le letture. Se il tuo utente è legato a una sezione, la sezione è fissa. |
| **Palmare** | Compare con il palmare Android. |
| **File del terminale** | Compare con i terminali. Puoi scegliere più file. |

### Da Carico Merci

| Elemento | Descrizione |
|---|---|
| **Numero**, **Registro** | Il carico da acquisire. |
| **Esercizio** | L'anno di lavoro, in cui il carico viene cercato. |

### Da File Excel

| Elemento | Descrizione |
|---|---|
| `CODICE`, `QUANTITA` | Colonne obbligatorie. Le righe a quantità zero non si acquisiscono. |
| `DEPOSITO`, `SEZIONE` | Facoltative. Senza deposito vale quello principale della ditta, senza sezione la 1. |

### Esporta in File Excel

| Elemento | Descrizione |
|---|---|
| **Lettura Iniziale**, **Lettura Finale** | I numeri della prima e dell'ultima lettura da esportare. |
| **Formato** | Il tipo di file: `.xlsx`, oppure `.xls` per le versioni di Excel fino alla 2003. |

### Esito

| Elemento | Descrizione |
|---|---|
| **Righe Lette**, **Acquisite**, **Scartate** | Quante righe c'erano, quante sono diventate letture e quante no. |
| **Totale Quantità** | La somma delle quantità acquisite, da confrontare con il terminale. |
| **Righe non acquisite** | Riga, codice, quantità e motivo. **Cod. Precedente** è l'articolo letto subito prima: aiuta a ritrovare il pezzo sullo scaffale. |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Acquisisci** | Registra le letture. |
| **Anteprima** | Mostra il carico scelto prima di acquisirlo. |
| **Esporta** | Scarica il foglio delle letture. |
| **Esporta queste letture** | Nell'esito, scarica solo le letture appena acquisite. |
| **Azzera** | Svuota i campi. |

## Come si fa

### Acquisire da un terminale

1. Clicca **Lettori Portatili o Files**.
2. Scegli l'**Origine**.
3. Indica **Deposito** e **Sezione**.
4. Scegli i file in **File del terminale**.
5. Premi **Acquisisci**: l'esito dice quante righe sono entrate.
6. Se ci sono scarti, registra a mano quegli articoli in [Letture Inventario](letture.md).

### Acquisire dal palmare Android

1. Clicca **Lettori Portatili o Files** e lascia `PALMARE ANDROID` in **Origine**.
2. Indica **Deposito**, **Sezione** e **Palmare**.
3. Premi **Acquisisci**.
4. Alla domanda sulle letture del palmare premi **Elimina** per svuotarlo o **Conserva** per lasciarle: l'esito mostra le letture acquisite.

### Acquisire un carico merci

1. Clicca **Da Carico Merci**.
2. Scrivi **Numero** e **Registro**.
3. Premi **Anteprima** e controlla fornitore, righe e quantità.
4. Premi **Acquisisci**: ogni riga del carico diventa una lettura.

### Acquisire da Excel

1. Clicca **Da File Excel**.
2. Scegli il file.
3. Premi **Acquisisci** e conferma: l'esito mostra le righe acquisite e quelle scartate.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Acquisite &lt;numero&gt; righe, scartate &lt;numero&gt;: il dettaglio è nell’esito.* | Alcuni codici non sono stati riconosciuti. | Leggi il motivo di ogni scarto. |
| *Indicare il deposito in cui registrare le letture.* | Manca il deposito. | Sceglilo. |
| *Scegliere il file (o i file) scaricati dal terminale.* | Non hai scelto file. | Sceglili. |
| *Non sono presenti letture in archivio!* | Il palmare non ha mandato letture. | Mandale dal palmare e riprova. |
| *Vuoi eliminare dal palmare le &lt;numero&gt; letture acquisite?* | L'acquisizione è riuscita. | Premi **Elimina** per non acquisirle di nuovo. |
| *Carico Merci n. &lt;numero&gt;/&lt;registro&gt; non trovato in archivio !* | Il carico non esiste nell'anno di lavoro. | Controlla numero, registro e anno. |
| *Il carico non ha righe di magazzino da acquisire.* | Il carico è vuoto. | Scegline un altro. |
| *Deposito principale non impostato o non valido !* | Manca nella scheda della ditta. | Impostalo. |
| *Impossibile aprire il file excel!* | Il file è rovinato o di altro tipo. | Salvalo di nuovo da Excel. |
| *Codice Articolo non valido : &lt;codice&gt;* | Motivo di scarto: il codice non esiste. | Correggilo nel foglio. |
| *Record non identificato* | Motivo di scarto: la riga non ha il formato del terminale scelto. | Controlla **Origine**. |
| *Non ci sono dati da esportare!* | Non ci sono letture. | Acquisiscile prima. |

## Note

!!! warning "Acquisire due volte raddoppia le quantità"

    Le letture si sommano. Se ripeti un file o un foglio già acquisito il conteggio raddoppia senza avvisi. Solo per i carichi merci il programma riconosce le righe già presenti e ti chiede se continuare.

- Il foglio esportato ha le stesse colonne che l'acquisizione sa rileggere, più la descrizione.
- Gli articoli a matricola non entrano da qui: registrali in [Letture Inventario](letture.md).

## Vedi anche

- [Letture Inventario](letture.md)
- [Stampe Letture e Articoli](stampe.md)
- [Carico Merci](../magazzino/carico-merci.md)
