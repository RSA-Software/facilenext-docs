---
title: Azzeramenti
description: "Eliminazione delle letture, delle date dell'ultimo inventario e delle esistenze negative."
percorso: Inventario ▸ Azzeramenti
pagina: AzzeramentiInventario.vue
---

# Azzeramenti

Tre operazioni di pulizia, da usare soprattutto prima di cominciare un inventario.

!!! info "In sintesi"

    - **Dove si trova:** menu **Inventario** ▸ **Azzeramenti**
    - **Quando si usa:** prima di un nuovo inventario, o per correggere le esistenze sotto zero

---

## A cosa serve

| Operazione | Che cosa fa |
|---|---|
| **Azzeramento Letture** | Elimina tutte le letture registrate, di tutti i depositi. |
| **Azzeramento Data Ultimo Inventario** | Toglie agli articoli la data dell'ultimo inventario: risultano mai contati. |
| **Azzeramento Esistenze Negative** | Porta a zero gli articoli con esistenza sotto zero, con un movimento di magazzino. |

Un'esistenza negativa nasce di solito da una vendita registrata prima del carico.

## Prima di cominciare

- Prima di eliminare le letture, controlla che l'inventario precedente sia [chiuso](chiusura.md) e stampato.
- Per le esistenze negative serve la causale di lettura inventario nella scheda della [ditta](../archivi/ditte.md).

## La schermata

![Azzeramenti: la schermata](../assets/img/inventario/azzeramenti.png)

A sinistra, in **Cosa azzerare**, scegli l'operazione. A destra il riquadro **Situazione** mostra **Righe di Lettura**, **Articoli Letti**, **Ubicazioni Inventariate** e **Causale Lettura**.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Deposito** | Per le date e per le esistenze negative. Vuoto li prende tutti. |
| **Data** | Per le esistenze negative: il giorno a cui calcolare l'esistenza e a cui scrivere il movimento. |
| **Filtri su Articoli** | Per le esistenze negative: limitano gli articoli. |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Azzera Letture**, **Azzera Date**, **Azzera Negativi** | Avviano l'operazione scelta, dopo conferma. |
| **Azzera campi** | Riporta i campi ai valori di partenza, senza toccare i dati. |
| **Aggiorna** | Rilegge i conteggi. |

## Come si fa

### Preparare un nuovo inventario

1. Clicca **Azzeramento Letture**.
2. Controlla in **Righe di Lettura** quante ne stai per eliminare.
3. Premi **Azzera Letture**.
4. Rispondi alle due conferme: **Righe di Lettura** va a zero.

### Sistemare le esistenze negative

1. Clicca **Azzeramento Esistenze Negative**.
2. Indica **Data** e **Deposito**.
3. Premi **Azzera Negativi** e conferma: l'esito dice quanti movimenti sono stati scritti.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Non ci sono letture da eliminare.* | L'archivio delle letture è vuoto. | Puoi cominciare a contare. |
| *Con questa procedura vengono azzerati i dati delle letture acquisite. Tutti i dati andranno persi.* | Prima conferma per eliminare le letture. | Prosegui solo se l'inventario è chiuso. |
| *Confermi l’inizializzazione?* | Seconda conferma. | Conferma o annulla. |
| *Vuoi azzerare la Data Ultimo Inventario sugli articoli?* | Conferma per togliere le date. | Dopo, tutti gli articoli risultano non inventariati. |
| *Confermi l’azzeramento degli articoli negativi alla data indicata?* | Conferma per le esistenze negative. | Conferma se hai controllato data e deposito. |
| *Indicare la data.* | Manca la data. | Compilala. |

## Note

!!! warning "Le letture eliminate non si recuperano"

    **Azzera Letture** non ha filtri: elimina quelle di tutti i depositi e di tutti gli operatori.

## Vedi anche

- [Letture Inventario](letture.md)
- [Chiusura Inventario](chiusura.md)
