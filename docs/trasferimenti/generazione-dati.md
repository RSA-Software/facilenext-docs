---
title: Generazione Dati
description: "Listino per i punti vendita, movimenti per la sede, dati per Facile Mobile e per Facile Agenti."
percorso: Trasferimenti ▸ Generazione Dati (Punti Vendita, Mobile, Agenti)
pagina: GenerazioneDati.vue
---

# Generazione Dati

Prepara i dati che la sede manda ai punti vendita e agli agenti, e quelli che un punto vendita manda alla sede.

!!! info "In sintesi"

    - **Dove si trova:** menu **Trasferimenti** ▸ **Generazione Dati (Punti Vendita, Mobile, Agenti)**
    - **Quando si usa:** dopo aver cambiato prezzi o articoli, e con la cadenza concordata fra sede, negozi e agenti

---

## Prima di cominciare

- Per spedire i file senza passaggi a mano serve un server FTP (uno spazio in rete da cui l'altra parte li preleva), indicato nella scheda della [ditta](../archivi/ditte.md), linguetta **Comunicazioni**. Senza, le caselle di invio restano spente e i file si scaricano.
- Per l'esportazione dei movimenti ogni installazione deve avere il suo **N. Postazione**, nella linguetta **Impostazioni Protette** della ditta. La vede solo l'amministratore.
- I dati per Facile Mobile si possono preparare solo dopo che l'assistenza ha configurato Facile Mobile.

## La schermata

![Generazione Dati: la schermata](../assets/img/trasferimenti/generazione-dati.png)

A sinistra scegli che cosa generare; a destra compaiono i campi e, sotto, l'esito.

### Genera Listino per Punti Vendita

Manda ai negozi articoli, prezzi, codici a barre e promozioni. La tabella **Ultimi Invii** mostra per ogni deposito e cassa quando è partito l'ultimo listino.

### Esportazione Movimenti

Manda alla sede i documenti, gli scontrini e i movimenti di magazzino del punto vendita.

### Genera Dati per Facile Mobile

Prepara i dati per l'app degli agenti. La tabella **Agenti** mostra chi è abilitato, con quale deposito e quali filtri. Le immagini degli articoli non vengono inviate.

### Genera Dati per Facile Agenti

Prepara un unico file con i dati per il programma degli agenti.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Deposito** | Il punto vendita a cui è destinato il listino. Vuoto vale per tutti. |
| **Tipo Esportazione** | Quanto indietro cercare le variazioni: dall'ultima esportazione, ultimo giorno, ultima settimana, ultimo mese, da inizio anno, oppure `COMPLETA`. |
| **Cassa** | Il numero della cassa del punto vendita, da 1 a 4. |
| **Invia al server FTP** | Spedisce il file appena è pronto. |
| **Modalità passiva** | Come avviene il collegamento FTP. Si legge soltanto. |
| **Esporta tutti i depositi** | Per Facile Agenti: comprende le esistenze di tutti i depositi. |
| **Invia il file al server FTP** | Per Facile Agenti: spedisce il file appena è pronto. |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Aggiorna** | Rilegge le impostazioni e gli ultimi invii. |
| **Azzera** | Riporta i campi al valore di partenza. |
| **Genera** | Prepara i file. |
| **Scarica** | Nell'esito: scarica il file. Se il file è uno solo si scarica da sé. |

## Come si fa

### Mandare il listino a un punto vendita

1. Scegli **Genera Listino per Punti Vendita**.
2. Scegli **Deposito** e **Cassa**.
3. Scegli il **Tipo Esportazione**. Al primo invio usa `COMPLETA`, poi `ULTIMA ESPORTAZIONE`.
4. Accendi **Invia al server FTP**, se è disponibile.
5. Premi **Genera**. L'esito dice quanti record contiene il file e se è stato inviato.
6. Se il file non è stato inviato, scaricalo e consegnalo al negozio, che lo carica da [Ricezione Dati](ricezione-dati.md).

### Mandare i movimenti alla sede

1. Scegli **Esportazione Movimenti**.
2. Lascia **Tipo Esportazione** su `VARIAZIONI ULTIMA ESPORTAZIONE`.
3. Premi **Genera** e controlla nell'esito che il file risulti **Inviato al server FTP**.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Confermi l' esportazione completa ?* | Hai scelto `COMPLETA`. | Conferma: il lavoro può richiedere tempo. |
| *Confermi l' esportazione di tutte le variazioni dall' inizio dell' anno ?* | Hai scelto le variazioni da inizio anno. | Conferma, o riduci il periodo. |
| *La Cassa deve essere compresa fra 1 e 4.* | Il numero della cassa non è valido. | Correggilo. |
| *Per il deposito selezionato l' esportazione risulta disabilitata !* | Il deposito è escluso dagli invii. | Controlla la scheda in [Depositi](../archivi/depositi.md). |
| *Nessuna variazione da esportare nel periodo.* | Non è cambiato nulla. | Se ti aspettavi dei dati, allarga il **Tipo Esportazione**. |
| *Identificatore postazione non impostato ! Va indicato nelle impostazioni della ditta prima di esportare.* | Manca il **N. Postazione**. | Chiedi all'amministratore di indicarlo nella scheda della ditta. |
| *Configurazione non trovata!* / *Facile Mobile non è ancora configurato: contattare l'assistenza.* | Facile Mobile non è ancora configurato. | Chiedi all'assistenza. |
| *Nessun agente è abilitato a Facile Mobile: contattare l'assistenza.* | Nessun agente può ricevere i dati. | Chiedi all'assistenza di abilitarli. |
| *Invio al server FTP non riuscito.* | Il file è pronto ma non è partito. | Scaricalo dall'esito e controlla i dati FTP della ditta. |

## Vedi anche

- [Ricezione Dati](ricezione-dati.md)
- [Agenti](../archivi/agenti.md)
