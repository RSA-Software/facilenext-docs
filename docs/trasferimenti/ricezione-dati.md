---
title: Ricezione Dati
description: "Caricamento di listini, anagrafiche, promozioni, DDT di terzi, movimenti dei punti vendita e commesse."
percorso: Trasferimenti ▸ Ricezione Dati
pagina: RicezioneDati.vue
---

# Ricezione Dati

Carica i file che ricevi dalla sede, dai punti vendita, dai fornitori e dalle centrali di acquisto.

!!! info "In sintesi"

    - **Dove si trova:** menu **Trasferimenti** ▸ **Ricezione Dati**
    - **Quando si usa:** quando ricevi un listino, un'anagrafica, una promozione o i movimenti di un punto vendita

---

## Prima di cominciare

- Chiedi una copia di sicurezza degli archivi a chi gestisce il server: un'importazione può cambiare migliaia di prezzi.
- Tieni pronto il file, con il nome e l'estensione originali.
- Alcune importazioni leggono il **Deposito Principale** o il **Livello Importaz.** dalla scheda della [ditta](../archivi/ditte.md).

## La schermata

![Ricezione Dati: la schermata](../assets/img/trasferimenti/ricezione-dati.png)

A sinistra c'è l'elenco delle importazioni, con la casella *Cerca un'importazione…*. A destra scegli il file e le opzioni. In basso è spiegato che cosa verrà scritto. L'esito conta i record **Letti**, **Inseriti**, **Aggiornati** e **Scartati**, con le segnalazioni.

### Punti Vendita e Terzi

| Importazione | Che cosa carica |
|---|---|
| **Aggiornamento Listino** | Il listino che la sede ha preparato per questo punto vendita, dal server FTP o da un file. Non è disponibile per le tabaccherie. |
| **D.D.T. Consegnati da Terzi** | I documenti di trasporto emessi per tuo conto da un concessionario. |
| **Movimenti di Vendita** | Documenti, scontrini e movimenti mandati dai punti vendita. |
| **Commessa da WinWork** | Gli scarichi di produzione di una commessa, da un archivio `.mag`. |

### Variazioni

DIMEGLIO, ERGON, NEW FDM, SIDA, GDA Retail e Diamante mandano gli articoli cambiati. DIMEGLIO, ERGON e NEW FDM aggiornano i prezzi di vendita solo se accendi la casella relativa; Diamante chiede il **Fornitore**.

### Anagrafiche

Farmadati, CRAI Calabria, Meridi s.r.l., CRAI Sicilia - Evision, Brendolan, Apulia Distribuzione, CDS, Demma, Consorzio Europa e Metel mandano l'elenco completo degli articoli. Reparti, categorie e unità di misura mancanti in genere vengono creati da soli: leggi la nota in basso prima di importare.

**Apulia Distribuzione** porta anche le promozioni. Accendi **Importa solo le promozioni presenti nel volantino** per creare soltanto quelle; con la casella spenta vengono create tutte. Articoli, prezzi e codici a barre entrano in ogni caso. Le impostazioni della bilancia si scrivono solo sugli articoli nuovi: quelli già in archivio tengono le loro.

### Listini

| Importazione | Che cosa carica |
|---|---|
| **Foglio Excel** | I prezzi di un foglio `.xls` o `.xlsx`. La colonna `CODICE` è obbligatoria; `PREZZO`, da `SCO1` a `SCO7` per gli sconti e `NUMLIS` per il numero del listino sono facoltative. |
| **Komatsu** | I prezzi dei ricambi. Gli articoli si cercano per codice fornitore e non vengono creati. |

### Promozioni

**CDS s.p.a.** e **Aster** caricano le promozioni della centrale. Una promozione già presente viene aggiornata.

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Azzera** | Toglie il file e riporta le opzioni al valore di partenza. |
| **Importa** | Avvia l'importazione, dopo la conferma. |
| **Aggiorna elenco** | In **Aggiornamento Listino** e **Movimenti di Vendita**: rilegge i file sul server. |
| **Rimuovi** | In **Aggiornamento Listino**: toglie dal server il primo listino in attesa. |
| **Anteprima** | In **D.D.T. Consegnati da Terzi**: mostra i documenti senza importarli. |
| **Leggi Commessa** | In **Commessa da WinWork**: mostra le righe della commessa. |

## Come si fa

### Caricare un listino da Excel

1. Prepara il foglio con i nomi delle colonne nella prima riga: `CODICE` e `PREZZO` bastano.
2. Scegli **Foglio Excel** nell'elenco e poi il file.
3. Premi **Importa** e conferma.
4. Leggi le segnalazioni: gli articoli che non esistono vengono saltati.
5. Controlla qualche prezzo in [Listini di vendita](../archivi/listini-vendita.md).

### Caricare il listino mandato dalla sede

1. Scegli **Aggiornamento Listino**.
2. Indica la **Cassa** e scegli **Dal server FTP** o **Da file**.
3. Premi **Importa**.
4. Alla domanda *Sono presenti Listini Aggiornati! Vuoi Caricarli?* conferma. I listini si caricano in ordine e, una volta letti, spariscono dal server.

### Caricare i DDT di un concessionario

1. Scegli **D.D.T. Consegnati da Terzi**.
2. Indica il **Cliente** che fa da concessionario e scegli il file.
3. Premi **Anteprima** e controlla le segnalazioni. Se anche una sola riga è errata non viene importato nulla.
4. Correggi i codici mancanti e ripeti l'anteprima.
5. Premi **Importa**: compare *Importazione terminata: &lt;numero&gt; documenti creati.*

### Caricare i movimenti dei punti vendita

1. Scegli **Movimenti di Vendita**.
2. Indica da dove prendere i file: server FTP, file in attesa o computer.
3. Premi **Importa** e conferma. Ogni file entra per intero o per niente; quelli con errori restano in attesa.

### Caricare una commessa da WinWork

1. Scegli **Commessa da WinWork** e poi il file `.mag`.
2. Premi **Leggi Commessa**.
3. Per gli articoli che non esistono indica un codice sostitutivo. Le righe lasciate vuote vengono saltate.
4. Premi **Importa**: compare *Importazione terminata: &lt;numero&gt; movimenti di scarico.*

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Scelga il file da importare.* | Manca il file. | Sceglilo. |
| *… estensione non prevista (attese …).* | Il file non è del tipo atteso. | Controlla di aver scelto l'importazione giusta. |
| *… I dati importati aggiornano anagrafiche e listini e l'operazione non si può annullare.* | Conferma prima di scrivere. | **Importa** se hai una copia di sicurezza, altrimenti **Annulla**. |
| *Livello Importazioni non Valido! Va impostato nella Ditta.* | Manca il **Livello Importaz.** | Chiedi all'amministratore di indicarlo in **Impostazioni Protette**. |
| *Nessun aggiornamento Rilevato...* | Non ci sono listini nuovi. | Nessuna azione. |
| *File di Interscambio non Valido!* | Il file non è nel tracciato atteso, o è rovinato. | Fattelo rimandare. |
| *Indicare il cliente concessionario.* | Manca il concessionario. | Indicalo. |
| *Codice Articolo &lt;codice&gt; non valido !* | L'articolo del DDT non esiste. | Crealo in [Articoli](../archivi/articoli.md). |
| *Importazione conclusa con errori: vedere il dettaglio dei file.* | Alcuni file non sono entrati. | Leggi il dettaglio, correggi e ripeti. |
| *Questa importazione non è disponibile sul server a cui è collegato.* | Il server non ha questa importazione. | Chiedi all'assistenza di aggiornarlo. |

## Vedi anche

- [Generazione Dati](generazione-dati.md)
- [Listini di vendita](../archivi/listini-vendita.md)
- [Promozioni e sellout](../vendite/promozioni-sellout.md)
