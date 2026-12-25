---
title: Conservazione Registro Cronologico
description: "Genera il file del registro cronologico, lo fa validare dal RENTRI e lo manda in conservazione."
percorso: Rentri ▸ Registri Carico / Scarico ▸ Conservazione Registro Cronologico
pagina: ScaricaRegistroCronologico.vue
---

# Conservazione Registro Cronologico

Prepara il file ufficiale del registro per un periodo, lo fa controllare dal portale e lo consegna al servizio di conservazione.

!!! info "In sintesi"

    - **Dove si trova:** menu **Rentri** ▸ **Registri Carico / Scarico** ▸ **Conservazione Registro Cronologico**. Serve la licenza RENTRI
    - **Quando si usa:** a fine periodo, quando i movimenti sono stati inviati e accettati

---

## A cosa serve

Il file (in formato XML) contiene i movimenti riletti dal portale, non quelli scritti in Facile Next, ed è firmato con il certificato dell'azienda. La **conservazione** è l'archiviazione a norma presso un servizio esterno, che rilascia una ricevuta.

## Prima di cominciare

- Tutti i [movimenti](registro-movimenti.md) del periodo devono essere accettati.
- Il servizio di conservazione dev'essere attivato: se non lo è, rivolgiti all'assistenza.

## La schermata

<!-- SCHERMATA: rentri/conservazione-registro -->

Ogni riga è un file generato. I filtri di data cercano per data di generazione.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Data Inizio**, **Data Fine** | Il periodo contenuto nel file |
| **Filename** | Il nome del file |
| **Stato** | Penna: generato. Clessidra: inviato in validazione. Spunta: validato. Triangolo: validato con segnalazioni. X: validato con errori. Cartella: in conservazione |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **GENERA XML** | Chiede **Data Inizio**, **Data Fine** e **Registro** e crea il file |
| **VALIDAZIONE** | Manda il file al portale per il controllo |
| **ESITO** | Legge il risultato della validazione |
| **DOWNLOAD** | Scarica il file |
| **INVIA IN CONSERVAZIONE** | Consegna il file al servizio di conservazione |
| **RICEVUTA** | Mostra la ricevuta |
| **Elimina** | Toglie il file dall'elenco |

## Come si fa

### Generare e conservare il registro

1. Premi **GENERA XML**.
2. Indica il periodo e il **Registro**, poi premi **Genera**: compare una nuova riga con la penna.
3. Seleziona la riga e premi **VALIDAZIONE**.
4. Premi **ESITO**: lo stato diventa validato. Se resta la clessidra, riprova più tardi.
5. Premi **INVIA IN CONSERVAZIONE**: compare la cartella.

Se il portale rifiuta il file, dopo **VALIDAZIONE** compare il suo messaggio di errore e lo stato resta com'era: correggi quanto indicato e premi di nuovo **VALIDAZIONE**.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *La data di inizio esportazione deve essere immediatamente successiva l'ultima esportazione effettuata.* | I periodi devono essere consecutivi | Parti dal giorno dopo la fine dell'ultimo file |
| *Anno di inizio e fine devono essere uguali* | Il periodo è a cavallo di due anni | Genera un file per anno |
| *Nessun Movimento nel periodo selezionato* | Il portale non ha movimenti in quelle date | Controlla date e registro |
| *La dimensione del file supera il limite consentito (10Mb). Suddividere il periodo per procedere alla conservazione* | Troppi movimenti | Accorcia il periodo |
| *Il File XML presenta errori, non è possibile inviarlo in conservazione* | La validazione ha trovato errori | Correggi i movimenti, elimina il file e rigeneralo |
| *Vuoi inviare di nuovo la conservazione?* | Il file è già stato inviato | Rispondi **Si** solo se l'invio precedente non è andato a buon fine |
| *File del registro non trovato!* | Il file non è più sul server | Rigeneralo |
| *Ricevuta non presente!* | Il servizio non l'ha ancora rilasciata | Riprova più tardi |
| *Impossibile connettersi al server di conservazione* | Il servizio non risponde | Riprova; se continua, chiama l'assistenza |

## Vedi anche

- [Gestione Movimenti](registro-movimenti.md)
