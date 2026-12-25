---
title: Gestione Farmaceutica
description: "Dato vendita per i fornitori, file MOV della tracciabilità del farmaco e registro delle trasmissioni al Ministero."
percorso: Vendite ▸ Gestione Farmaceutica
pagina: "DatoVendita.vue, FlussoMov.vue, RegistroMov.vue"
---

# Gestione Farmaceutica

Tre schermate per chi distribuisce medicinali: il riepilogo mensile per i fornitori, il file dei movimenti per il Ministero della Salute e il registro di quanto è stato mandato.

!!! info "In sintesi"

    - **Dove si trova:** menu **Vendite** ▸ **Gestione Farmaceutica**. Compare solo se nella [ditta](../archivi/ditte.md) è attiva **Usa Gestione Farmaceutica**, linguetta **Impostazioni Protette**, visibile agli amministratori
    - **Quando si usa:** il **Flusso MOV** ogni giorno di spedizione, il **Dato Vendita Fornitori** a fine mese

---

## A cosa serve

- **Dato Vendita Fornitori** dice a ogni fornitore in conto deposito quanta merce è uscita e dove, perché possa riordinare. Conta i DDT **trasfert**, cioè con **Tipo Vendita** `T`, meno i resi dei clienti.
- **Flusso MOV** prepara il file delle confezioni uscite e rientrate, da caricare sul portale NSIS del Ministero. Decide da solo che cosa inviare la prima volta, che cosa rettificare e che cosa cancellare.
- **Registro Trasmissioni MOV** ricorda tutto ciò che è finito nei file: è la base per le rettifiche successive.

Quando entri nel programma, se ci sono movimenti da comunicare un avviso propone di aprire il **Flusso MOV** sul periodo giusto.

## Prima di cominciare

- In [Articoli](../archivi/articoli.md): **Cod. Minsan** e **Soggetto a Tracciabilità**.
- In [Depositi](../archivi/depositi.md): **Cod. Sito NSIS**.
- In [Causali Magazzino](../archivi/causali-magazzino.md): **Tipo Mov. Ministero**. Una causale senza questo dato non si comunica.
- In [Clienti](../archivi/clienti.md) e [Fornitori](../archivi/fornitori.md): **Tipo Destinatario** e **Cod. Ministeriale**; per i clienti del Servizio Sanitario (SSN) anche **Tipo Committente** e **Cod. Committente**.
- Per il dato vendita: il fornitore sugli articoli e il CAP su clienti e destinazioni.

## La schermata

### Dato Vendita Fornitori

<!-- SCHERMATA: settori/dato-vendita-fornitori -->

Il mese, l'anno, il fornitore e il pulsante **Crea File**.

### Flusso MOV

<!-- SCHERMATA: settori/flusso-mov -->

In alto il periodo e il riepilogo, sotto l'elenco di ciò che partirebbe: una riga per articolo e lotto. Le righe rosse sono ferme per un'anomalia.

### Registro Trasmissioni MOV

<!-- SCHERMATA: settori/registro-mov -->

In alto il periodo di generazione (all'apertura gli ultimi trenta giorni), al centro i record, in basso i campi per riportare l'esito del portale.

## Campi e indicatori

### Dati per il fornitore

| Elemento | Descrizione |
|---|---|
| **Mese** | All'apertura il mese scorso; dicembre se lavori su un esercizio passato |
| **Anno** | L'anno dell'esercizio. Non si cambia da qui |
| **Fornitore** | Vuoto vale *Tutti i fornitori* |

### Righe del flusso

| Elemento | Descrizione |
|---|---|
| **Dal**, **Al** | Le date dei documenti. All'apertura gli ultimi tre giorni |
| **Tr** | `T` primo invio, `R` rettifica, `E` cancellazione, `--` riga ferma |
| **Mov.** | Il tipo di movimento, per esempio `VI` vendita in Italia, `VS` vendita al Servizio Sanitario, `RI` reso |
| **Documento**, **Intestatario** | Il documento e il suo cliente o fornitore |
| **Sito** | Il codice NSIS del deposito |
| **AIC**, **Articolo**, **Lotto** | Il medicinale; **AIC** è il codice ministeriale della confezione |
| **Q.tà**, **Valore** | Le confezioni e, quando il Ministero lo richiede, il valore |
| **Note e anomalie** | Il motivo della rettifica o, dopo `FERMO:`, l'anomalia da correggere |

### Righe del registro

| Elemento | Descrizione |
|---|---|
| **Generati Dal**, **Al** | Quando i file sono stati generati |
| **Generato**, **File** | Data e ora, nome del file |
| **Stato** | **GENERATO**, **CARICATO** o **SCARTATO** |
| **ID Caricamento** | Il numero che il portale dà al file. Fino a 30 caratteri |
| **Esito** | Il motivo dello scarto. Fino a 100 caratteri |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Crea File** | Scarica un file `.xls` per il fornitore scelto. Con più fornitori scarica un solo `.zip` che li contiene tutti |
| **Anteprima** | Mostra che cosa partirebbe, senza registrare niente |
| **Genera File** | Rifà l'anteprima, scarica il file e ne scrive i record nel registro |
| **Cerca** | Rilegge il registro per il periodo indicato |
| **Segna Caricato** | Scrive l'**ID Caricamento** su tutti i record dei file scelti, tranne quelli scartati |
| **Segna Scartato** | Segna come scartati i soli record scelti, con l'**Esito** |

## Come si fa

### Preparare il dato vendita del mese

1. Apri **Dato Vendita Fornitori** e scegli il **Mese**.
2. Lascia vuoto **Fornitore** per averli tutti, oppure indicane uno.
3. Premi **Crea File**. Se mancano dei dati il programma li elenca e chiede se proseguire.
4. Il browser scarica il file. Ha una riga per località e articolo e una colonna per ogni deposito; le farmacie non sono nominate.

### Comunicare i movimenti al Ministero

1. Apri **Flusso MOV**, controlla **Dal** e **Al** e premi **Anteprima**.
2. Correggi in archivio le anomalie delle righe rosse e rifai l'anteprima.
3. Premi **Genera File**: il browser scarica il file.
4. Caricalo sul portale NSIS e annota l'ID di caricamento.
5. Apri **Registro Trasmissioni MOV**, scegli una riga di quel file, scrivi l'**ID Caricamento** e premi **Segna Caricato**: tutte le sue righe diventano **CARICATO**.

### Rimandare i record scartati dal portale

1. Nel registro scegli i record scartati, scrivi il motivo in **Esito** e premi **Segna Scartato**.
2. Rispondi **Sì**.
3. Correggi il dato sbagliato e genera di nuovo il file: quei record ripartono.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Il fornitore &lt;codice&gt; non esiste.* | Codice sbagliato | Cercalo con la lente |
| *Nel mese scelto ci sono dati mancanti:* … *Vuoi creare lo stesso i file?* | Mancano Codice Minsan, CAP o fornitore; ne vengono elencati al massimo venti | **No** per completarli; **Sì** per creare i file così. Le righe senza fornitore restano fuori |
| *Nel mese scelto non ci sono DDT trasfert né resi da cliente.* / *Nel mese scelto non ci sono DDT trasfert né resi da cliente per questo fornitore.* | Niente da riportare | Controlla mese e fornitore |
| *Indica le date: «Al» non può precedere «Dal».* / *Indica le date: «Al» non può precedere «Generati Dal».* | Date mancanti o invertite | Correggile |
| *Il deposito &lt;codice&gt; non ha il codice del sito NSIS.* | Riga ferma | Compilalo nel deposito |
| *L'articolo &lt;codice&gt; è soggetto a tracciabilità ma non ha un Codice Minsan valido.* | Riga ferma | Correggi l'articolo |
| *&lt;intestatario&gt; non ha il tipo destinatario ministeriale.* / *&lt;intestatario&gt; non ha il codice ministeriale.* | Riga ferma | Compilali nel cliente, nel fornitore o nella destinazione |
| *&lt;intestatario&gt;: con il tipo movimento &lt;tipo&gt; il committente SSN è obbligatorio.* | Riga ferma | Compila il committente nel cliente |
| *Articolo &lt;codice&gt;: nella vendita all'estero il lotto è obbligatorio.* | Riga ferma | Indica il lotto sul documento |
| *Articolo &lt;codice&gt;: la quantità non è un numero intero di confezioni.* / *Articolo &lt;codice&gt;: la quantità è negativa.* | Riga ferma | Correggi la quantità |
| *Nel periodo non c'è niente da mandare al Ministero.* | È tutto già comunicato | Niente |
| *Ci sono &lt;numero&gt; righe ferme per anomalie, elencate con FERMO nelle note: i loro documenti non partono.* | Alcuni documenti hanno anomalie | **No** per correggerle prima; **Sì** per generare il file con gli altri |
| *Il file non rispetta lo schema del Ministero e non è stato scritto:* … | Il controllo del formato è fallito | Manda il testo all'assistenza |
| *Il registro delle trasmissioni non è stato aggiornato: il file è stato cancellato.* | La registrazione non è riuscita | Genera di nuovo il file |
| *Scrivi l'ID di caricamento del portale.* / *Scegli nell'elenco almeno un record del file caricato.* | **Segna Caricato** senza ID o senza righe | Completa e ripeti |
| *Scrivi l'esito del portale.* / *Scegli nell'elenco i record scartati dal portale.* | **Segna Scartato** senza esito o senza righe | Completa e ripeti |

## Note

!!! warning "Generato vuol dire mandato"

    Appena scaricato il file, il programma considera i suoi record già comunicati. Se poi non lo carichi, o il portale lo rifiuta, segnali come scartati: altrimenti non ripartono.

I documenti trasfert, resi compresi, non entrano nel **Flusso MOV**.

## Vedi anche

- [Documento](../vendite/documento.md)
- [Gestione documenti](../vendite/gestione-documenti.md)
- [Ditte](../archivi/ditte.md)
