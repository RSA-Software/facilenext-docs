---
title: Documenti Accompagnatori Semplificati
description: "Elenco dei DAS, i documenti che accompagnano i prodotti soggetti ad accisa: consultazione, duplicazione e stampa della distinta."
percorso: Vendite ▸ Documenti Accompagnatori Semplificati
pagina: GestioneDasView.vue
---

# Documenti Accompagnatori Semplificati

Elenca i DAS già in archivio, li duplica e stampa la distinta di una giornata.

!!! info "In sintesi"

    - **Dove si trova:** menu **Vendite** ▸ **Documenti Accompagnatori Semplificati**. Compare solo con la licenza ENERGY
    - **Quando si usa:** per controllare i DAS e stampare la distinta dei trasporti del giorno

---

## A cosa serve

Il **DAS** è il documento che viaggia con i prodotti soggetti ad accisa, cioè all'imposta su carburanti e altri prodotti energetici. La **distinta** riepiloga i trasporti di un giorno, anche per un solo autista o un solo mezzo.

In Facile Next i DAS non si possono ancora creare da zero né modificare: si consultano, si duplicano, si eliminano.

## Prima di cominciare

- Per la distinta filtrata servono vettori, autisti e mezzi nelle [altre tabelle](../archivi/altre-tabelle.md).

## La schermata

<!-- SCHERMATA: settori/energy -->

L'elenco è intitolato **Gestione D.A.S.** e all'apertura mostra i documenti dal primo gennaio a oggi.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Da Data**, **A Data**, **Stato**, **Cliente** | I filtri. Gli stati sono **TUTTI**, **SALVATI**, **STAMPATI**, **ANNULLATI** |
| **Numero**, **Anno**, **Data** | Il numero comprende il registro, per esempio 12/A |
| **Cliente**, **Rag. Sociale**, **Destinazione** | A chi e dove va la merce |
| **Vettore**, **Autista**, **Mezzo**, **Data Trasporto** | Il trasporto. Accanto al mezzo c'è la targa |
| **Doc. Rif.** | Il documento di vendita collegato |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Filtra** | Rilegge l'elenco |
| **Stampa** | Apre **Stampa Distinta D.A.S.**. Non dipende dalla riga selezionata |
| **Duplica** | Copia il DAS selezionato con un numero nuovo |
| **Elimina** | Cancella il DAS selezionato, dopo conferma |

## Come si fa

### Duplicare un DAS

1. Clicca la riga e premi **Duplica**.
2. In **Nuovo Numero** scrivi **Numero** e **Registro**. L'anno resta quello di partenza.
3. Premi **Duplica**: compare *Duplicazione documento conclusa regolarmente.* e il nuovo DAS è in elenco.

### Stampare la distinta del giorno

1. Premi **Stampa**.
2. Indica **Data**, **Dalle Ore** e **Alle Ore**.
3. Se serve, limita a un **Cliente**, un **Vettore**, un **Autista** o un **Mezzo di Trasp.**
4. Premi **Stampa**: si apre la distinta.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *E' necessario selezionare una riga!* | **Duplica** senza riga | Clicca il DAS |
| *Indicare il numero del DAS nuovo.* | Manca il numero | Scrivilo |
| *Il DAS nuovo deve avere un numero o un registro diverso da quello di partenza.* | Numero e registro uguali | Cambiane uno |
| *Il documento indicato e' gia' presente in archivio!* | Quel numero è già usato | Scegline un altro |
| *Indicare la data della distinta.* | Manca la data | Indicala |
| *La data deve appartenere all'esercizio &lt;anno&gt;.* | Data di un altro anno | Usa una data dell'esercizio |
| *L'ora finale precede quella iniziale.* | Orari invertiti | Correggili |

## Note

!!! warning "Rimuovi Documento di Riferimento cancella l'originale"

    Con questa spunta, dopo la copia il DAS di partenza viene cancellato. Il programma chiede conferma con *Il DAS &lt;numero&gt; verra' cancellato dopo la copia. Confermi?*.

## Vedi anche

- [Gestione documenti](../vendite/gestione-documenti.md)
- [Stampe vendite](../vendite/stampe-vendite.md)
