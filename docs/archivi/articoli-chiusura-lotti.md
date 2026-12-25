---
title: Chiusura Lotti
description: "Chiudere i lotti esauriti e azzerarne il residuo."
percorso: Archivi ▸ Articoli ▸ Chiusura Lotti
pagina: ChiusuraLotti.vue
---

# Chiusura Lotti

Chiude in blocco i lotti con poca o nessuna giacenza, così non vengono più proposti.

!!! info "In sintesi"

    - **Dove si trova:** Archivi ▸ Articoli ▸ Chiusura Lotti
    - **Quando si usa:** quando restano aperti lotti ormai finiti

---

## A cosa serve

Un lotto è una partita di merce con la sua scadenza. Finché è aperto viene proposto in vendita, anche se ne resta una quantità minima dovuta a cali o piccoli errori.

Esempio: chiudi i lotti con meno del 2% di quanto era stato caricato e ne azzeri il residuo con un movimento di rettifica.

## Prima di cominciare

- La gestione dei lotti attiva sulla ditta e sugli articoli.
- Una [causale di magazzino](causali-magazzino.md) per l'inventario, se vuoi azzerare il residuo.

## La schermata

![Chiusura Lotti: la schermata](../assets/img/archivi/articoli-chiusura-lotti.png)

In alto i criteri, sotto i lotti trovati, già spuntati.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Inizio vendita dal**, **al** | Il periodo in cui i lotti sono stati messi in vendita. Parte dal primo gennaio. |
| **Data di chiusura** | Oggi, o una data passata dell'esercizio in corso. |
| **Reparto**, **Categoria merceologica**, **Fornitore** | Restringono la ricerca. |
| **Quantità** | Cerca i lotti con giacenza fra due valori. |
| **Percentuale sul caricato** | Cerca i lotti con un residuo fino alla percentuale indicata. |
| **Azzera il residuo**, **Causale** | Registra anche il movimento che porta la giacenza a zero. |
| **Caricato**, **Giacenza**, **Residuo %**, **Ultimo Mov.** | Quanto è entrato, quanto resta e la data dell'ultimo movimento. |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Mostra** | Cerca i lotti aperti che rispettano i criteri. |
| **Chiudi** | Chiude i lotti spuntati. |
| **Riapri** | La prima volta mostra i lotti chiusi nella data indicata; la seconda li riapre. |

## Come si fa

### Chiudere i lotti esauriti

1. Indica periodo e soglia.
2. Accendi **Azzera il residuo** se vuoi portare la giacenza a zero.
3. Premi **Mostra** e togli la spunta ai lotti da tenere aperti.
4. Premi **Chiudi** e conferma: un messaggio dice quanti lotti sono stati chiusi.

### Riaprire i lotti chiusi per errore

1. Scrivi la **Data di chiusura** usata quel giorno.
2. Premi **Riapri**: compaiono i lotti chiusi in quella data.
3. Lascia la spunta solo su quelli da riaprire.
4. Premi di nuovo **Riapri** e conferma: i movimenti di azzeramento vengono cancellati.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Indicare l'intervallo delle date di inizio vendita.* | Mancano le date. | Compilale. |
| *La data di chiusura non può essere successiva a oggi.* | La data è futura. | Correggila. |
| *La data di chiusura deve essere nell'esercizio in corso.* | La data è di un altro anno. | Usa una data dell'anno di lavoro. |
| *Nessun lotto aperto con questi criteri.* | Nessun lotto trovato. | Allarga i criteri. |
| *I criteri sono cambiati: la lista è stata ricaricata. Controllarla, poi ripetere il comando.* | Hai cambiato un filtro dopo **Mostra**. | Controlla l'elenco e ripeti. |
| *Nessun lotto selezionato.* | Nessuna spunta. | Spunta almeno un lotto. |
| *La Causale per l' inventario non è impostata o non è valida.* | Manca la causale. | Sceglila in **Causale**. |
| *Vuoi chiudere &lt;numero&gt; lotti ?* | Hai premuto **Chiudi**. | Conferma. |
| *Vuoi chiudere &lt;numero&gt; lotti e azzerarne il residuo con la causale &lt;causale&gt; ?* | Come sopra, con l'azzeramento. | Conferma. |
| *Nessun lotto chiuso in questa data.* | Non ci sono lotti da riaprire. | Cambia data. |
| *Controllare i lotti chiusi nella data indicata, poi premere di nuovo Riapri.* | È il primo passo della riapertura. | Controlla e premi **Riapri**. |
| *Vuoi riaprire &lt;numero&gt; lotti chiusi il &lt;data&gt; ?* | È il secondo passo. | Conferma. |
| *Funzione non disponibile in questa versione* | La licenza per l'ortofrutta gestisce i lotti in altro modo. | Niente. |

## Note

Se l'esito segnala **Lotti riaperti da rettificare a mano**, su quei lotti l'azzeramento non è stato tolto: correggi la giacenza con un [movimento di magazzino](../magazzino/movimenti.md).

## Vedi anche

- [Stampe Articoli](articoli-stampe.md), per i lotti in scadenza
- [Causali Magazzino](causali-magazzino.md)
