---
title: Scheda dell'articolo
description: "Dati generali, impostazioni e note di un articolo, con i comandi della scheda."
percorso: Archivi ▸ Articoli ▸ Gestione Articoli ▸ scheda dell'articolo
pagina: ArticoliEdit.vue
---

# Scheda dell'articolo

Raccoglie in sezioni tutto quello che riguarda un articolo. Questa pagina descrive i comandi e le sezioni **Generale**, **Impostazioni** e **Note**.

!!! info "In sintesi"

    - **Dove si trova:** Archivi ▸ Articoli ▸ Gestione Articoli ▸ scheda dell'articolo
    - **Quando si usa:** per creare un articolo o cambiarne i dati

---

## A cosa serve

La sezione **Generale** contiene i dati senza cui l'articolo non si può vendere: codice, descrizione, conto e aliquota. **Impostazioni** decide come si comporta: se va sul negozio online, se si gestisce a lotti, se entra nell'inventario.

Esempio: un articolo che non riordinerai più. Apri **Impostazioni**, accendi **Non più Ordinabile** e salvi: le proposte di riordino non lo considerano.

Prezzi e fornitori sono in [Prezzi e fornitori dell'articolo](articolo-prezzi.md), il resto in [Magazzino, documenti e contenuti](articolo-linguette.md).

## Prima di cominciare

- Le [aliquote IVA](aliquote-iva.md) e il [piano dei conti](piano-dei-conti.md).

## La schermata

![Scheda dell'articolo: la schermata](../assets/img/archivi/articolo-scheda.png)

In alto ci sono il nome dell'articolo, lo stato (**Modifica** o **Nuovo**) e i comandi. Premi **Mostra menu** per aprire a destra il menu con la foto e le sezioni:

- **Anagrafica**: Generale, Impostazioni, Note
- **Commerciale**: Listini, Fornitori, Promozioni
- **Magazzino**: Contatori, Statistici, Progressivi, Barcode
- **Relazioni**: Alternativi, Collegati, Componenti
- **Documenti**: Documenti
- **Contenuti**: Immagini, Allegati, Tassonomie, Web

Su un articolo nuovo c'è solo **Generale**: le altre sezioni compaiono dopo il primo salvataggio.

Esistenza, ubicazione e scorte si riferiscono al tuo deposito preferito.

## Campi e indicatori

### Generale

| Elemento | Descrizione |
|---|---|
| **Codice** | Obbligatorio, al massimo 15 caratteri. Non si cambia dopo il salvataggio. |
| **Tipo Articolo** | **STANDARD**, **PACCHETTO**, **VIRTUALE(SERVIZI, EBOOK, SOFTWARE, ETC.)** o **VIRTUALE CON VARIANTI**. |
| **Descrizione Articolo** | Due righe. La prima è obbligatoria. |
| **Cod. Art. Fornitore** | Il codice del fornitore. |
| **Cod. Associato** | Un altro articolo a cui questo è legato. |
| **Codice CUN** | Il codice unico nazionale del prodotto, se lo richiede il settore. |
| **Cod. Minsan** | Il codice ministeriale del farmaco. Solo con la gestione farmaceutica. |
| **Esistenza**, **Disponibilità** | La quantità in magazzino e quella ancora impegnabile. Si leggono soltanto. |
| **Ubicazione** | Lo scaffale o la posizione nel deposito. |
| **Scorta Minima**, **Scorta Massima** | Le soglie per il riordino, separate per deposito. |
| **Web ID** | Il numero dell'articolo nel negozio online. Solo se la ditta lo usa. |
| **Codice Conto** | Mastro, conto e sottoconto su cui registrare le vendite. Obbligatorio. |
| **Codice IVA** | L'aliquota. Obbligatoria. |
| **Unità di Misura**, **Reparto** | Il reparto è obbligatorio se la ditta lo richiede. |
| **Categoria Merceologica**, **Marchio**, **Stagione** | Classificazioni libere, utili per filtri e stampe. |
| **Gruppo Mix** | Riunisce articoli venduti allo stesso prezzo, come i gusti di uno yogurt: cambiando il prezzo di uno si può aggiornare tutto il gruppo. |
| **Fornitore Abituale**, **Fornitore Alternativo** | Da chi lo compri di solito e in seconda scelta. |
| **Gruppo**, **Sottogruppo** | Si scelgono solo con la lente. |
| Tabelle della ditta | Fino a tre classificazioni, con il nome che la ditta ha dato loro. |
| **Peso** | Con la sua unità: **Gr.**, **Hg.**, **Kg.**, **Q.** o **T.** |
| **Pezzi per Confezione**, **Coef. Conversione** | Quanti pezzi per confezione e il rapporto fra le due unità di misura. |
| **IVA Inclusa** | Indica se i prezzi dell'articolo comprendono l'IVA. Si legge soltanto. |

Un codice che non esiste, scritto in uno dei campi con la lente, si azzera senza avviso.

### Impostazioni

| Elemento | Descrizione |
|---|---|
| **Includi WEB**, **Nascondi Prezzo WEB** | L'articolo va sul negozio online, con o senza prezzo. |
| **Escludi da Inventario**, **Escludi da Magazzino**, **Escludi da Trasferimenti**, **Escludi Analisi**, **Escludi da Stampa Etichette** | Tolgono l'articolo da quella funzione. |
| **Fuori Assortimento** | Non fa più parte di ciò che offri. |
| **Non più Ordinabile** | Non viene proposto nei riordini. |
| **Gestione Lotti**, **Gestione Matricole** | Carichi e vendite chiedono il lotto o il numero di serie. |
| **Vendita a Quotazione**, **Vendita a Commissione**, **Articolo Fiscale**, **Bolli**, **Sostanza Zuccherina** | Particolarità di vendita dell'articolo. |
| **Blocco Trasf.to alle Casse** | Non viene inviato alle casse. |
| **Impostazioni POS** | Colori, posizione e opzioni del tasto nella [vendita touchscreen](../vendite/pos-touchscreen.md) e i punti fedeltà erogati o detratti. |
| **Dati Tecnici** | Tensione, consumo, classe energetica, misure e capacità; le competenze a pezzo e al chilo. |
| **Vendite a Peso** | Il codice che la bilancia stampa sull'etichetta (**Dati su Etichetta**), **Num. PLU** (il numero del tasto sulla bilancia) e **Bancone**. |
| **Acquisti e Riordino** | Date e prezzi degli ultimi due acquisti, **Giorni Riordino**, **Giorni Invenduto** e **Q.tà Min. Riordino**. |
| **Agenti e Contributi** | **Scaglione Agente**, **Max Sconto Agente**, i contributi **Conai**, **RAEE**, **Accise** e **Contrassegno**, e la tabella provvigioni. |
| **730 Precompilato** | Il tipo di spesa da comunicare per la dichiarazione dei redditi del cliente. |

Alcune voci compaiono solo con la licenza di settore: per esempio **Passaporto Fitosanitario** per l'ortofrutta, **Oro Usato** per le oreficerie, **Abilita Stampa DAS** per i carburanti, **% Calo Peso** e **Gestione Bilancia** per i supermercati.

### Note

Un testo libero, con grassetti ed elenchi, a uso interno. La descrizione per i clienti online sta nella sezione **Web**.

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Salva** ++f2++ | Registra la sezione aperta. |
| **Cerca** | Apre un altro articolo in questa stessa scheda. |
| **Elimina** | Segna l'articolo come eliminato; se lo è già, lo cancella del tutto. |
| **Altri** ▸ **Codici Articolo Fornitori** | I codici che i vari fornitori usano per l'articolo. |
| **Altri** ▸ **Vendite e Acquisti** | Apre la sezione **Documenti**. |
| **Altri** ▸ **Andamento** | Carichi e scarichi mese per mese. |
| **Altri** ▸ **Note**, **Promozioni** | Aprono le sezioni con lo stesso nome. |
| **Altri** ▸ **Ripristino Record Eliminato** | Recupera un articolo segnato come eliminato. |
| **Ricalcola** | Ricalcola i contatori di magazzino dell'articolo dai movimenti. |
| **Ricarico** | Apre [Ricarico Articoli](articolo-prezzi.md) per rifare i prezzi partendo dal costo. |
| **Elenco** | Torna all'elenco. |

## Come si fa

### Eliminare un articolo

1. Premi **Elimina** e conferma: l'articolo prende il segno **Eliminato** e la scheda passa al successivo.
2. Per cancellarlo del tutto, riaprilo e premi di nuovo **Elimina**.
3. Conferma: l'articolo sparisce dall'archivio.

### Recuperare un articolo eliminato

1. Apri l'articolo: accanto al nome leggi **Eliminato**.
2. Premi **Altri** e scegli **Ripristino Record Eliminato**.
3. Conferma: compare *Articolo recuperato.*

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *I dati sono stati correttamente salvati!* | Il salvataggio è riuscito. | Niente. |
| *Il codice articolo non puo' contenere il carattere '/'. Utilizzare ad esempio '-' al suo posto.* | C'è una barra nel codice. | Sostituiscila con un trattino. |
| *Il codice dell'articolo contiene un carattere non ammesso (&lt;carattere&gt;)* | Il codice contiene `? _ % * .` o una barra rovesciata. | Togli il carattere. |
| *In archivio esiste già un record con lo stesso codice.* | Il codice è già di un altro articolo, o è un suo codice a barre. | Usane un altro. |
| *Il codice dell'articolo è obbligatorio.* | Manca il **Codice**. | Scrivilo. |
| *La descrizione dell'articolo è obbligatoria.* | Manca la **Descrizione Articolo**. | Scrivila. |
| *Il codice conto è obbligatorio: indica mastro, conto e sottoconto.* | **Codice Conto** è vuoto o incompleto. | Sceglilo con la lente. |
| *Codice iva obbligatorio* | Manca l'aliquota. | Scegli il **Codice IVA**. |
| *Codice reparto obbligatorio* | La ditta richiede il reparto. | Scegli il **Reparto**. |
| *Il Codice Minsan/AIC deve avere 9 cifre, oppure la lettera E seguita da 8 cifre.* | Il codice del farmaco è scritto male. | Ricopialo dalla confezione. |
| *Il Codice dell' Articolo Associato non è valido o disponibile.* | L'articolo indicato in **Cod. Associato** non esiste. | Sceglilo con la lente. |
| *Il codice dell' Articolo è uguale al codice associato.* | Hai associato l'articolo a se stesso. | Scegline un altro. |
| *Il record è stato modificato da un altro nodo della rete.* | Un collega ha salvato lo stesso articolo mentre lo modificavi. | Riapri la scheda e ripeti la modifica. |
| *Il record è stato eliminato da un altro nodo della rete.* | Un collega ha cancellato l'articolo. | Torna all'elenco. |
| *Vuoi eliminare l'articolo?* | Hai premuto **Elimina** su un articolo attivo. | Conferma: potrai recuperarlo. |
| *L'articolo e' gia' eliminato: lo cancelli definitivamente?* | Hai premuto **Elimina** su un articolo già eliminato. | Conferma solo se non ti serve più. |
| *Non è possibile eliminare il record.* | L'articolo ha movimenti o documenti. | Lascialo segnato come eliminato. |
| *Contatori dell'articolo ricalcolati.* | **Ricalcola** è finito. | Niente. |

## Note

- **Salva** registra solo la sezione aperta: salva prima di passare a un'altra.

## Vedi anche

- [Prezzi e fornitori dell'articolo](articolo-prezzi.md)
- [Magazzino, documenti e contenuti dell'articolo](articolo-linguette.md)
- [Articoli](articoli.md)
