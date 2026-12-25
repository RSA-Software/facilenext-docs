---
title: Cruscotto fatture elettroniche
description: "Lo stato delle fatture elettroniche trasmesse, con esiti, file XML e credito."
percorso: "Vendite ▸ Fatture ▸ Cruscotto Fatture Elettroniche"
pagina: CruscottoFattureView.vue
---

# Cruscotto fatture elettroniche

Elenca le fatture elettroniche trasmesse e dice che fine hanno fatto.

!!! info "In sintesi"

    - **Dove si trova:** Vendite ▸ Fatture ▸ Cruscotto Fatture Elettroniche
    - **Quando si usa:** qualche giorno dopo ogni invio, per controllare le consegne.

---

## A cosa serve

Ogni settimana scegli lo stato **DA CONTROLLARE** e vedi subito le fatture scartate, rifiutate o non consegnate. Da qui si consulta soltanto: per trasmettere usa [Invio massivo fatture elettroniche](invio-massivo-fatture.md).

## Prima di cominciare

- La [ditta](../archivi/ditte.md) deve avere partita IVA e codice di abilitazione all'invio.

## La schermata

![Cruscotto fatture elettroniche: la schermata](../assets/img/vendite/cruscotto-fatture.png)

- Il riquadro **Selezione**, con periodo e stato.
- La griglia **Fatture Trasmesse**.
- Il riquadro **Esiti**, con le risposte sulla fattura scelta.
- In basso il credito (acquistato, utilizzato, residuo) e il totale delle fatture selezionate.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Data Iniziale**, **Data Finale** | All'apertura dal primo del mese a oggi. |
| **Tipo Doc.** | TUTTE, FATTURE, AUTOFATTURE, INTEGRAZIONI. |
| **Filtra** | Lo stato delle fatture da mostrare. |

Gli stati principali:

| Stato | Significato |
|---|---|
| **DA CONTROLLARE** | Riunisce scartate, rifiutate, mancata consegna e impossibilità di recapito. |
| **INVIATA, NESSUNA RISPOSTA** | Trasmessa, esito non ancora arrivato. |
| **SCARTATA DALLO SDI** | Non è valida: va corretta e trasmessa di nuovo entro 5 giorni. |
| **CONSEGNATA** | Arrivata al cliente. |
| **MANCATA CONSEGNA** | Lo SdI l'ha accettata ma non è riuscito a recapitarla. |
| **ACCETTATA DALLA PA** / **RIFIUTATA DALLA PA** | La risposta dell'ente pubblico. |
| **DECORRENZA TERMINI** | L'ente pubblico non ha risposto nei tempi previsti. |
| **INVIATA IN CONSERVAZIONE** | Passata alla conservazione digitale. |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Filtra** | Rilegge l'elenco. |
| **Credito Residuo** | Legge il credito disponibile per gli invii. |
| **Sincronizza** | Scarica gli esiti; può servire un minuto. Solo per gli utenti autorizzati. |
| **Esporta File** | Scarica il file della fattura scelta. |
| **Esporta Selezionati** / **Esporta Tutti** | Scarica più file insieme. |
| **Portale Fatture** | Apre il portale delle fatture; solo se la ditta ha il codice di abilitazione. |
| **Visualizza Esito** / **Salva Esito** | Apre o scarica la risposta scelta. |

## Come si fa

### Controllare le fatture inviate

1. Indica il periodo e premi **Sincronizza**, se lo vedi, per scaricare gli ultimi esiti.
2. Scegli **DA CONTROLLARE** e premi **Filtra**.
3. Clicca una fattura: in **Esiti** compaiono le risposte ricevute.
4. Doppio clic su un esito, o **Visualizza Esito**: leggi il motivo.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Indicare l'intervallo di date.* | Date mancanti. | Compilale. |
| *Nessuna fattura trasmessa nel periodo indicato.* | Niente da mostrare. | Cambia periodo o stato. |
| *Partita Iva Ditta non impostata!* / *Codice Abilitazione Invio Fatture Elettroniche non impostato!* | Ditta incompleta. | Completa la [ditta](../archivi/ditte.md). |
| *Nessuna fattura selezionata.* | Nessuna spunta. | Seleziona le fatture. |
| *La fattura scelta non ha nessun file XML in archivio.* | Il file non è stato generato o salvato. | Scegli un'altra fattura. |
| *Impossibile contattare l'Authorization Server. Attendere qualche minuto e riprovare.* | Servizio non raggiungibile. | Riprova più tardi. |
| *E' necessario acquistare del credito per poter effettuare l'invio delle fatture elettroniche.* | Credito esaurito. | Acquista altro credito. |
| *Sincronizzati &lt;numero&gt; file su &lt;numero&gt;: connessione persa, i rimanenti saranno scaricati alla prossima sincronizzazione.* | Collegamento interrotto. | Premi di nuovo **Sincronizza**. |

## Vedi anche

- [Invio massivo fatture elettroniche](invio-massivo-fatture.md)
- [Scheda del documento](documento.md)
- [Fatture elettroniche passive](../contabilita/fatture-elettroniche-passive.md)
