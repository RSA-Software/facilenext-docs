---
title: Stampe Letture e Articoli
description: "Controlli prima della chiusura: letture acquisite, tabulato rettifiche, articoli inventariati e non inventariati."
percorso: Inventario ▸ Stampe Letture
pagina: StampeLettureInventario.vue
---

# Stampe Letture e Articoli

Quattro stampe per controllare l'inventario prima di chiuderlo.

!!! info "In sintesi"

    - **Dove si trova:** menu **Inventario** ▸ **Stampe Letture** e **Inventario** ▸ **Stampe Articoli**
    - **Quando si usa:** finito di contare, prima della [chiusura](chiusura.md)

---

## A cosa serve

| Voce di menu | Stampa | Che cosa mostra |
|---|---|---|
| **Stampe Letture** | **Stampa Dati Acquisiti** | Le letture registrate, una per riga. |
| **Stampe Letture** | **Stampa Tabulato Rettifiche** | La differenza fra contato ed esistenza: ciò che la chiusura scriverà. |
| **Stampe Articoli** | **Articoli Inventariati** | Gli articoli contati. |
| **Stampe Articoli** | **Articoli non Inventariati** | Gli articoli che nessuno ha contato. |

## La schermata

![Stampe Letture e Articoli: la schermata](../assets/img/inventario/stampe.png)

A sinistra scegli la stampa, a destra compili i suoi campi.

## Campi e indicatori

### Stampe Letture

| Elemento | Descrizione |
|---|---|
| **Cod. Iniziale**, **Cod. Finale** | I numeri della prima e dell'ultima lettura. |
| **Data Iniziale**, **Data Finale** | Il periodo delle letture. |
| **Ordinamento** | `DESCRIZIONE ARTICOLO`, `CODICE ARTICOLO` o `CODICE ACQUISIZIONE`, cioè il numero della lettura. |
| **Data** | Nel tabulato: il giorno a cui calcolare l'esistenza. Dev'essere nell'anno di lavoro. |
| **Deposito** | Nel tabulato è obbligatorio. |
| **Raggruppamento** | `NESSUNO`, `GRUPPO` o `SOTTOGRUPPO`. |
| **Solo Articoli con Letture** | Attiva in partenza: lascia fuori gli articoli non contati. |

### Stampe Articoli

| Elemento | Descrizione |
|---|---|
| **Deposito** | Obbligatorio per gli articoli non inventariati. |
| **Ult. Inv. Prima del** | Considera non inventariato chi ha l'ultimo inventario prima di questa data. |
| **Filtri su Articoli** | Codice, descrizione e classificazioni dell'articolo. |
| **Ordinamento** | Casuale, per codice o per descrizione. |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Stampa** | Compone la stampa scelta. |
| **Azzera** | Riporta i campi ai valori di partenza. |

## Come si fa

### Controllare le differenze prima di chiudere

1. Apri **Inventario** ▸ **Stampe Letture**.
2. Clicca **Stampa Tabulato Rettifiche**.
3. Indica **Data** e **Deposito**: usa la stessa data che userai per la chiusura.
4. Premi **Stampa**.
5. Riconta gli articoli con differenze grandi: spesso è una lettura mancante o doppia.

### Trovare gli articoli non contati

1. Apri **Inventario** ▸ **Stampe Articoli**.
2. Clicca **Articoli non Inventariati**.
3. Scegli il **Deposito** e la data in **Ult. Inv. Prima del**.
4. Premi **Stampa**: si apre l'elenco degli articoli da contare.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Non c'è nessuna lettura d'inventario da stampare.* | Non ci sono letture. | Registrale o acquisiscile. |
| *Il codice finale deve essere indicato e non può precedere quello iniziale.* | Intervallo sbagliato. | Correggilo. |
| *Indichi una data dell'esercizio &lt;anno&gt;.* | La data è di un altro anno. | Correggila. |
| *Indichi il deposito.* | Manca il deposito nel tabulato. | Sceglilo. |
| *Indicare il deposito.* | Manca negli articoli non inventariati. | Sceglilo. |

## Vedi anche

- [Letture Inventario](letture.md)
- [Chiusura Inventario](chiusura.md)
