---
title: Chiusura Inventario
description: "Rettifica delle esistenze in base alle letture e azzeramento degli articoli non contati."
percorso: Inventario ▸ Chiusura Inventario
pagina: ChiusuraInventario.vue
---

# Chiusura Inventario

Scrive i movimenti che portano l'esistenza degli articoli alla quantità contata.

!!! info "In sintesi"

    - **Dove si trova:** menu **Inventario** ▸ **Chiusura Inventario**
    - **Quando si usa:** alla fine dell'inventario, dopo aver controllato il tabulato rettifiche

---

## A cosa serve

La schermata ha due procedure, da scegliere in **Quale procedura**.

- **Chiusura Inventario** confronta le letture con l'esistenza alla data scelta e scrive la differenza. Se il programma dice 50 e ne hai contati 47, nasce una rettifica di 3 pezzi in meno. Alla fine ricontrolla che tutto coincida.
- **Azzeramento non Inventariati** porta a zero gli articoli che non hai contato. La chiusura da sola non li tocca.

## Prima di cominciare

- Controlla il **Tabulato Rettifiche** in [Stampe Letture e Articoli](stampe.md).
- Nella scheda della [ditta](../archivi/ditte.md) serve la causale di lettura inventario. La [causale](../archivi/causali-magazzino.md) deve aggiornare l'esistenza e la data d'inventario.
- Lavora nell'anno della chiusura.
- Fai fare una copia di sicurezza dei dati.

## La schermata

![Chiusura Inventario: la schermata](../assets/img/inventario/chiusura.png)

Il riquadro **Situazione** mostra **Esercizio**, **Causale Lettura**, **Righe di Lettura**, **Articoli Letti** e **Depositi Letti**. Un avviso rosso segnala una causale mancante o sbagliata. Sotto ci sono i campi della procedura e, alla fine, l'esito.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Data Chiusura** | La data dei movimenti di rettifica. L'esistenza è calcolata a quel giorno. |
| **Deposito** | Il deposito da chiudere. Vuoto li prende tutti. |
| **Data** | Nell'azzeramento: riguarda gli articoli il cui ultimo inventario è precedente. |
| **Filtri su Articoli** | Nell'azzeramento: limitano gli articoli, per esempio a un reparto. |
| **Imposta gli articoli azzerati come Esclusi da listini** | Toglie dai listini gli articoli portati a zero. |
| **Movimenti Scritti**, **Articoli**, **Differenze** | L'esito. Le differenze sono gli articoli che ancora non coincidono con le letture. |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Chiudi Inventario** | Avvia la chiusura. |
| **Azzera** | Avvia l'azzeramento degli articoli non contati. |
| **Azzera campi** | Riporta i campi ai valori di partenza, senza toccare i dati. |
| **Aggiorna** | Rilegge la situazione. |
| **Scarica differenze (CSV)** | Salva in un file gli articoli che non coincidono. |

## Come si fa

### Chiudere l'inventario

1. Clicca **Chiusura Inventario**.
2. Controlla nel riquadro **Situazione** il numero delle letture.
3. Indica **Data Chiusura** e, se chiudi un solo deposito, **Deposito**.
4. Premi **Chiudi Inventario**.
5. Conferma.
6. Alla domanda sulle letture premi **Elimina letture** se hai già le stampe, altrimenti **No**.
7. Leggi l'esito: **Differenze** a zero vuol dire che le esistenze coincidono con le letture.

### Azzerare gli articoli non contati

1. Chiudi prima l'inventario.
2. Stampa gli **Articoli non Inventariati** da [Stampe Letture e Articoli](stampe.md) e controlla che non ci sia merce dimenticata.
3. Clicca **Azzeramento non Inventariati**.
4. Indica **Data**, **Deposito** e, se serve, i **Filtri su Articoli**.
5. Premi **Azzera** e conferma.
6. Alla seconda domanda premi **Sì, azzera**: l'esito mostra i movimenti scritti.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Non e' impostata la causale di lettura inventario nelle impostazioni della ditta.* | Manca la causale. | Impostala nella scheda della ditta. |
| *Se il movimento e' di tipo SCARICO impostare ESISTENZA - sulla causale.* | La causale non diminuisce l'esistenza. Un messaggio uguale esiste per il carico. | Correggi la causale. |
| *Attivare il Flag Aggiorna Data Inventario sulla Causale.* | La causale non aggiorna la data d'inventario. | Attiva l'opzione sulla causale. |
| *Impostare la gestione delle matricole a OPZIONALE sulla Causale &lt;codice&gt;.* | La ditta gestisce le matricole ma la causale no. | Correggi la causale. |
| *Indicare una data dell’esercizio &lt;anno&gt;.* | La data è di un altro anno. | Correggila o cambia anno di lavoro. |
| *Non ci sono letture da chiudere.* | Nessuna lettura, o nessuna per il deposito scelto. | Controlla le letture e il deposito. |
| *Confermi la Chiusura dell’Inventario?* | Conferma prima di scrivere. | Conferma se hai controllato il tabulato. |
| *Chiusura terminata con differenze* | Qualche articolo non coincide ancora con le letture. | Premi **Scarica differenze (CSV)** e controlla quegli articoli. |
| *Confermi l’azzeramento degli articoli non inventariati alla data indicata?* | Avvii l'azzeramento. | Conferma solo dopo aver visto l'elenco. |

## Note

!!! warning "Non c'è un comando per tornare indietro"

    Chiusura e azzeramento scrivono movimenti di magazzino veri. Per annullarli bisogna rettificarli a mano o ripristinare la copia di sicurezza.

- Le letture dello stesso articolo si sommano. Se un articolo è stato contato in una sola sezione di un deposito, nelle altre sezioni di quel deposito va a zero.
- Se nell'esito compaiono *Codici letti che non esistono in anagrafica*, quelle letture sono state saltate.
- Le matricole lette non vengono caricate dalla chiusura: per gli articoli a matricola vanno sistemate a parte.

## Vedi anche

- [Stampe Letture e Articoli](stampe.md)
- [Azzeramenti](azzeramenti.md)
- [Movimenti di Magazzino](../magazzino/movimenti.md)
