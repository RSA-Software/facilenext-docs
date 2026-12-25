---
title: Invio Dati 730 Precompilati
description: "Trasmissione delle spese sanitarie dei clienti al Sistema Tessera Sanitaria per la dichiarazione precompilata."
percorso: Trasferimenti ▸ Invio Dati 730 Precompilati
pagina: Trasmissione730.vue
---

# Invio Dati 730 Precompilati

Raccoglie le spese sanitarie dei clienti in un file e lo trasmette al Sistema Tessera Sanitaria, che le mette a disposizione della dichiarazione dei redditi precompilata.

!!! info "In sintesi"

    - **Dove si trova:** menu **Trasferimenti** ▸ **Invio Dati 730 Precompilati**
    - **Quando si usa:** alle scadenze di legge, se vendi articoli o prestazioni detraibili come spese sanitarie

---

## Prima di cominciare

- Gli articoli detraibili devono avere il tipo di spesa in **730 Precompilato**, nella scheda [Articoli](../archivi/articoli.md). Gli altri non vengono trasmessi.
- Ogni cliente deve avere un codice fiscale valido.
- Sul server devono esserci il file di configurazione e il certificato del Sistema Tessera Sanitaria, che servono a cifrare i codici fiscali: li prepara l'assistenza.
- Per l'invio servono le credenziali rilasciate dal Sistema Tessera Sanitaria.

## La schermata

![Invio Dati 730 Precompilati: la schermata](../assets/img/trasferimenti/invio-dati-730.png)

In alto ci sono il periodo e il tipo di invio. I riquadri **Configurazione**, **Struttura Sanitaria** (o **Professionista**) e **Credenziali per l’Invio** mostrano i dati che verranno usati. Dopo l'invio compare l'esito.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Data Iniziale** e **Data Finale** | Il periodo, dentro lo stesso anno. |
| **Tipo Invio 730** | `INSERIMENTO` per dati nuovi, `VARIAZIONE` per correggerli, `RIMBORSO` per somme restituite, `CANCELLAZIONE` per toglierli, `TUTTE` per comprendere ogni caso. |
| **Utente**, **Password**, **Pincode** | Le credenziali del Sistema Tessera Sanitaria. |
| **Codice Esito**, **Accolto il**, **Protocollo** | La risposta del Sistema Tessera Sanitaria. |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Aggiorna** | Rilegge la configurazione. |
| **Azzera** | Riporta i campi al valore di partenza. |
| **Genera** | Prepara il file senza inviarlo. |
| **Genera e Invia** | Prepara il file e, dopo la conferma, lo trasmette. È spento se manca una credenziale. |
| **Scarica la risposta** | Scarica la risposta ricevuta. |

## Come si fa

### Trasmettere le spese di un periodo

1. Indica **Data Iniziale** e **Data Finale**.
2. Scegli il **Tipo Invio 730**.
3. Premi **Genera** e controlla il numero di documenti e le segnalazioni.
4. Correggi i dati segnalati nelle schede dei clienti e degli articoli.
5. Premi **Genera e Invia**.
6. Alla domanda *Il file da trasmettere è stato creato correttamente (&lt;numero&gt; documenti). Vuoi procedere con l'invio?* premi **Invia**.
7. Annota il **Protocollo** e conserva la risposta con **Scarica la risposta**.

!!! warning "I dati inviati arrivano allo Stato"
    Per correggere un dato già accolto serve un altro invio, con `VARIAZIONE` o `CANCELLAZIONE`.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Indichi la Data Iniziale.* / *Indichi la Data Finale.* | Manca una data. | Compilala. |
| *La Data Finale non può essere minore di quella Iniziale.* | Le date sono invertite. | Correggile. |
| *Le due date devono ricadere nello stesso anno!* | Il periodo è a cavallo di due anni. | Fai due invii. |
| *Configurazione non trovata!* / *Manca la configurazione per il Sistema Tessera Sanitaria: contattare l'assistenza.* | L'invio non è stato ancora preparato. | Chiedi all'assistenza. |
| *Certificato del Sistema Tessera Sanitaria non trovato: serve a cifrare codice fiscale e pincode. Contattare l'assistenza per installarlo.* | Manca il certificato. | Chiedi all'assistenza. |
| *Il certificato del Sistema Tessera Sanitaria è scaduto il &lt;data&gt;: contattare l’assistenza per installare quello nuovo.* | Il certificato non è più valido. | Chiedi all'assistenza. |
| *Manca l'utente del Sistema Tessera Sanitaria: contattare l'assistenza.* (o *l'indirizzo*, *la password*, *il pincode*) | Manca una credenziale per l'invio. | Chiedi all'assistenza. |
| *Manca Codice Struttura! Deve essere omesso solo dai professionisti. Vuoi continuare?* | Nella configurazione non c'è il codice della struttura. | **Continua** se sei un professionista; altrimenti **Annulla** e chiedi all'assistenza. |
| *Non ci sono dati da trasmettere nel periodo indicato!* | Nessuna spesa detraibile. | Controlla il periodo e **730 Precompilato** negli articoli. |
| *Non è stata trovata in archivio nessuna ricevuta che soddisfa i filtri richiesti!* | Nessun documento nel periodo. | Controlla le date. |
| *Manca Numero scontrino Fiscale!* | Un documento non riporta lo scontrino. | Completa il documento indicato. |

## Vedi anche

- [Articoli](../archivi/articoli.md)
- [Farmaceutica](../settori/farmaceutica.md)
