---
title: Ordini clienti
description: "Registrare gli ordini dei clienti, evaderli, fatturarli, stamparli e scambiarli con altre sedi."
percorso: Ordini ▸ Ordini Clienti
pagina: GestioneOrdiniClientiView.vue
---

# Ordini clienti

Qui registri che cosa ha ordinato il cliente e segui l'ordine fino alla consegna e alla fattura.

!!! info "In sintesi"

    - **Dove si trova:** Ordini ▸ Ordini Clienti. Alcune voci si trovano anche in Vendite ▸ Ordini Clienti.
    - **Quando si usa:** quando il cliente ordina oggi e tu consegni dopo.

---

## A cosa serve

L'ordine impegna la merce per il cliente senza farla uscire dal magazzino. Quando la consegni, ricavi dall'ordine il DDT o la fattura senza riscrivere le righe.

| Voce di menu | A che cosa serve |
|---|---|
| **Gestione Ordini Clienti** | L'elenco di tutti gli ordini, dove se ne inserisce uno nuovo. |
| **Ordini in Lavorazione** | Solo gli ordini ancora da consegnare, di qualunque anno. |
| **Fatturazione da Ordini** | Emette in una volta le fatture di molti ordini. |
| **Cancellazione Ordini Evasi** | Toglie dall'archivio gli ordini conclusi. |
| **Carica Ordini da Files**, **Invio Ordini al Server**, **Ricezione Ordini** | Scambiano ordini con altre sedi e con gli agenti. |
| **Stampe** | Riepiloghi per cliente, articolo e fornitore. |

**Riassortimento Punti Vendita da Vendite** è descritto in [Generazione ordini](generazione-ordini.md).

## Prima di cominciare

- Il cliente nei [Clienti](../archivi/clienti.md) e gli [Articoli](../archivi/articoli.md).
- Un [Listino di vendita](../archivi/listini-vendita.md), se vuoi i prezzi proposti.

## La schermata

![Ordini clienti: la schermata](../assets/img/ordini/ordini-clienti.png)

**Gestione Ordini - Clienti** mostra gli ordini degli ultimi 30 giorni. Sopra l'elenco ci sono gli stati, ognuno con il numero di ordini: clicca su uno stato per vedere solo quelli. In fondo ci sono il numero dei documenti estratti e il totale. Il doppio clic apre la [scheda del documento](../vendite/documento.md).

## Campi e indicatori

### Gestione Ordini

| Elemento | Descrizione |
|---|---|
| **Numero**, **Anno**, **Data** | L'ordine. |
| **Cliente**, **Rag. Sociale** | Chi ha ordinato. |
| **Tot. da Pagare**, **Totale** | Gli importi. |
| **Pagamento**, **Agente**, **Operatore** | I dati dell'ordine. |
| **Stato** | **SALVATO**, **STAMPATO**, **ANNULLATO**, **EVASO**, **PARZ. EVASO**, **ORDINE WEB**. |
| **Sync** | Se l'ordine è già stato trasmesso alla sede. |

### Elenco degli Ordini in Lavorazione

| Elemento | Descrizione |
|---|---|
| Spunta | Gli ordini su cui agiscono i comandi. Si mette e si toglie anche con il doppio clic. |
| Riga in grassetto | L'ordine è già stato stampato. |
| **Totale** | Resta a zero finché l'ordine è **SALVATO**. |
| **Consegna**, **Destinazione**, **Trasportatore** | Quando, dove e con chi va consegnato. |

Un ordine evaso in parte compare solo se il cliente accetta consegne parziali, cioè se l'ordine è frazionabile.

## Pulsanti e comandi

### Comandi di Gestione Ordini Clienti

| Comando | Effetto |
|---|---|
| **Nuovo**, **Modifica** | Aprono la scheda del documento. |
| **Duplica** | Copia l'ordine in uno nuovo. |
| **Stampa** | Stampa l'ordine **Con importi** o **Senza importi**. La stampa conferma l'ordine e impegna la merce. |
| **Email** | Invia l'ordine al cliente. Serve che sia già stampato. |
| **Elimina** | Cancella l'ordine. |
| **Mod. Cliente** | Apre la scheda del cliente. |
| **Esp. Excel** | Esporta gli ordini di un periodo, con filtri per cliente, gruppo, servizio e pagamento. |
| **Forza Invio** | Rimanda l'ordine alla prossima sincronizzazione. |

### Comandi degli Ordini in Lavorazione

| Comando | Effetto |
|---|---|
| **Modifica** | Apre l'ordine su cui hai cliccato. |
| **Sel. Tutti**, **Desel. Tutti** | Mettono e tolgono tutte le spunte. |
| **Documenti** | Emette un documento dall'ordine spuntato. |
| **Prezzi** | Trova le righe vendute sotto un listino e permette di correggerle. |
| **Scomponi** | Divide un ordine in più ordini, uno per fornitore degli articoli. |
| **Stampa Ordine** | Stampa gli ordini spuntati. |
| **Lista di Prelievo** | Stampa la merce da prendere in magazzino. |
| **Ricarica** | Toglie i filtri e rilegge l'elenco. |

## Come si fa

### Inserire un ordine

1. Apri **Ordini ▸ Ordini Clienti ▸ Gestione Ordini Clienti** e premi **Nuovo**.
2. Compila il documento come spiegato nella [scheda del documento](../vendite/documento.md).
3. Salva: l'ordine è **SALVATO**.
4. Stampalo: diventa **STAMPATO** e la merce risulta impegnata.

### Duplicare un ordine

1. Seleziona l'ordine e premi **Duplica**.
2. In **Nuovo Documento** lascia zero in **Numero** per avere il primo libero.
3. Premi **Duplica**: il messaggio finale conferma la copia.

!!! warning "Rimuovi Documento di Riferimento"

    Con questa casella accesa l'ordine di partenza viene cancellato dopo la copia.

### Ordini in Lavorazione

Per consegnare un ordine ed emettere il documento:

1. Apri **Ordini ▸ Ordini Clienti ▸ Ordini in Lavorazione**.
2. Spunta un solo ordine, già stampato.
3. Premi **Documenti**: è già scelto il tipo di documento abituale del cliente.
4. Controlla **Registro**, **Sezione** e **Causale Cont.**: vuote, valgono quelle predefinite.
5. Premi **Emetti**: si apre il documento con le quantità ancora da consegnare e l'ordine diventa **EVASO**.

Per consegnare solo una parte usa il prelievo da ordine nella [Vendita al banco](../vendite/vendita-al-banco.md): lì scegli le quantità riga per riga.

### Correggere i prezzi di un ordine

1. In **Ordini in Lavorazione** spunta l'ordine e premi **Prezzi**.
2. Scegli il **Listino di Confronto** e premi **Verifica**: compaiono le righe vendute sotto quel listino.
3. Correggi prezzo e sconti e controlla **Nuovo Netto**.
4. Premi **Salva**.

### Scomporre un ordine

1. In **Ordini in Lavorazione** spunta un ordine ancora **SALVATO** e premi **Scomponi**.
2. Indica **Registro Nuovi Ordini** e **Criterio Scomposizione**.
3. Conferma *Confermi la Scomposizione dell'Ordine?*: il primo gruppo resta nell'ordine, gli altri passano in ordini nuovi, elencati nel messaggio finale.

### Fatturazione da Ordini

Emette le fatture di tutti gli ordini stampati di un periodo.

1. Apri **Ordini ▸ Ordini Clienti ▸ Fatturazione da Ordini**.
2. Indica **Data Iniziale**, **Data Finale** e, se serve, **Cliente** e **Registri** (**TUTTI**, oppure le lettere separate da virgola).
3. Premi **Cerca Documenti**: gli ordini trovati sono tutti spuntati, in rosso quelli che non si possono fatturare.
4. Togli la spunta a quelli da rimandare.
5. Controlla **N. Doc. Iniziale**, **Registro**, **Sezione** e **Data Documenti**.
6. Premi **Emetti Fatture** e conferma: in **Esito dell'Emissione** trovi le fatture emesse, ciascuna con la sua **Anteprima**.

Ogni fattura prende le quantità ancora da consegnare e scarica il magazzino. **Raggruppamento** decide se le righe seguono l'ordine di provenienza (**NUMERO DOCUMENTO**) o si sommano per articolo (**ARTICOLI**). Gli altri campi sono spiegati in [Emissione fatture](../vendite/emissione-fatture.md).

### Cancellazione Ordini Evasi

1. Apri **Ordini ▸ Ordini Clienti ▸ Cancellazione Ordini Evasi**: l'elenco mostra tutti gli ordini evasi.
2. Premi **Cancella Ordini Evasi**.
3. Conferma le due domande; la seconda si conferma con **Cancella definitivamente**.

!!! warning "Non si torna indietro"

    Vengono tolti dall'archivio tutti gli ordini in elenco, con le loro righe, senza possibilità di sceglierne solo alcuni. Quelli evasi in parte restano.

### Carica Ordini da Files

Serve a caricare ordini esportati da un'altra installazione.

1. Apri **Ordini ▸ Ordini Clienti ▸ Carica Ordini da Files** e scegli il file.
2. Premi **Anteprima**: vedi gli ordini del file e gli eventuali articoli che non hai in archivio. Non viene scritto niente.
3. Premi **Carica**: nella colonna **Esito** vedi quelli caricati.
4. Premi **Apri l'ordine** per controllarne uno.

!!! warning "Lo stesso file due volte crea due ordini"

    Gli ordini caricati prendono un numero nuovo e il programma non riconosce i doppioni. Clienti, fornitori e articoli mancanti non vengono creati: inseriscili prima.

### Invio Ordini al Server

Prepara un file con i documenti da mandare alla sede.

1. Apri **Ordini ▸ Ordini Clienti ▸ Invio Ordini al Server**.
2. Indica **Data inizio** e **Data fine** e lascia accesi i tipi da inviare: **Ordini**, **Fatture**, **D.D.T.**, **Preventivi**.
3. Accendi **Deposita sul server FTP** per spedire il file al server della ditta; spenta, il file si scarica soltanto.
4. Premi **Anteprima** per contare i documenti e poi **Invia**.

L'archivio non cambia: puoi ripetere l'invio. Gli incassi non sono compresi: per trasmetterli alla sede chiedi all'assistenza.

### Ricezione Ordini

Riceve gli ordini lasciati dagli agenti.

1. Apri **Ordini ▸ Ordini Clienti ▸ Ricezione Ordini** e scegli **Ricezione Ordini dal Server FTP**.
2. Scegli se leggere dal server o da un file.
3. Premi **Anteprima** per vedere che cosa c'è.
4. Premi **Importa**: ogni riga dice se il documento è **importato**, **scartato** o in **errore**, e perché.

!!! warning "I file del server si leggono una volta sola"

    Dopo l'importazione i file vengono tolti dal server.

### Stampe Ordini Clienti

1. Apri **Ordini ▸ Ordini Clienti ▸ Stampe**.
2. Scegli la stampa e compila i campi; un codice vuoto non filtra.
3. Premi **Stampa**: si apre il PDF.

| Stampa | Che cosa contiene |
|---|---|
| **Stampa Riepilogo** | Un ordine per riga, con filtri per stato, cliente, agente e altro. |
| **Stampa Ordini per Cliente** | Gli ordini divisi per cliente. Con lo stesso codice in **Da** e **A** esce il dettaglio. |
| **Stampa Ordini per Articolo** | Quanto è ordinato di ogni articolo. **SINTETICA** aggiunge le esistenze. |
| **Stampa Ordini per Fornitore** | La merce ordinata dai clienti, divisa per fornitore. |

Nelle ultime tre gli ordini salvati e annullati restano fuori; **Includi Ordini Totalmente Evasi** aggiunge quelli conclusi.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *E' necessario selezionare una riga!* | Nessun ordine selezionato. | Clicca su un ordine. |
| *Il documento non e' ancora stato stampato o contabilizzato: non puo' essere inviato per email.* | L'ordine è solo salvato. | Stampalo, poi invialo. |
| *Devi selezionare un solo ordine!* | Il comando lavora su un ordine alla volta. | Lascia una sola spunta. |
| *L'ordine non e' stato ancora confermato!* | L'ordine è solo salvato. | Stampalo per confermarlo. |
| *Nel documento sono presenti &lt;numero&gt; righi senza prezzo. Vuoi continuare?* | Mancano dei prezzi. | Rinuncia e completa l'ordine. |
| *E' stato superato il fido concesso al cliente* | Il cliente supera il credito massimo concesso. | Fai incassare; solo un amministratore può proseguire. |
| *Operazione non consentita su Ordine parzialmente evaso!* | Vuoi cambiare i prezzi di un ordine già consegnato in parte. | Correggi i prezzi sul documento. |
| *Operazione non consentita per lo stato dell'Ordine!* | Si scompone solo un ordine **SALVATO**. | Scomponilo prima di stamparlo. |
| *La lista di prelievo si fa sugli ordini stampati o parzialmente evasi: fra quelli selezionati non ce ne sono.* | Hai spuntato solo ordini salvati. | Stampali prima. |
| *Nessun documento con questi criteri.* | Nessun ordine stampato nel periodo. | Allarga il periodo. |
| *La data delle fatture non puo' essere anteriore alla data finale della ricerca* | **Data Documenti** è troppo vecchia. | Correggila. |
| *Non ci sono ordini evasi da cancellare.* | Nessun ordine concluso. | Niente da fare. |
| *Il file non contiene nessun ordine.* | Il file è sbagliato. | Scegli quello degli ordini. |
| *Il collegamento al server FTP non e' attivo nelle impostazioni della ditta: il file si potra' solo scaricare.* | Manca il server. | Configuralo nella [Ditta](../archivi/ditte.md). |
| *Nessun agente ha lasciato documenti sul server FTP.* | Non c'è niente da ricevere. | Riprova dopo l'invio dell'agente. |
| *Non ci sono ordini clienti in archivio per l'anno &lt;anno&gt;: la stampa uscirebbe vuota.* | Nessun ordine nell'esercizio. | Controlla in quale esercizio lavori. |

## Note

**Ricezione Ordini da Facile Mobile** compare nella schermata di ricezione ma non è ancora disponibile: per far arrivare in archivio gli ordini e gli incassi raccolti con Facile Mobile chiedi all'assistenza.

## Vedi anche

- [Documento di vendita](../vendite/documento.md)
- [Emissione fatture](../vendite/emissione-fatture.md)
- [Liste di prelievo](../vendite/liste-di-prelievo.md)
- [Generazione ordini](generazione-ordini.md)
- [Dall'ordine alla fattura](../come-si-fa/dall-ordine-alla-fattura.md)
