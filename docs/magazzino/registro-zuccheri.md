---
title: Stampa Registro Sostanze Zuccherine
description: "Registro di carico e scarico delle sostanze zuccherine, in prova o definitivo."
percorso: Magazzino ▸ Stampa Registro Sostanze Zuccherine
pagina: StampaRegistroSostanzeZuccherine.vue
---

# Stampa Registro Sostanze Zuccherine

Stampa il registro di carico e scarico degli zuccheri richiesto a chi li commercia o li usa nella produzione.

!!! info "In sintesi"

    - **Dove si trova:** menu **Magazzino** ▸ **Stampa Registro Sostanze Zuccherine**
    - **Quando si usa:** alle scadenze del registro, se la tua azienda è obbligata a tenerlo

---

## A cosa serve

Riporta i movimenti dei soli articoli contrassegnati come sostanze zuccherine, una riga per documento, con i progressivi di carico e scarico. Le pagine proseguono da una stampa all'altra.

## Prima di cominciare

- Nella scheda degli [articoli](../archivi/articoli.md) interessati dev'essere attivo il contrassegno delle sostanze zuccherine.

## La schermata

![Stampa Registro Sostanze Zuccherine: la schermata](../assets/img/magazzino/registro-zuccheri.png)

Accanto al titolo un contrassegno dice se stai per fare una stampa di prova o definitiva.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Periodo** | **Dal** e **Al**: i movimenti da stampare. |
| **Movimenti di Magazzino** | **Dal Num.** e **Al Num.**: limita ai movimenti fra due numeri. |
| **Progressivi Riportati** | **Carico** e **Scarico** accumulati fino alla stampa precedente. |
| **Si Riparte da** | **Pagina** e **Rigo** da cui prosegue il registro. |
| **Stampa Definitiva** | Salva il punto di arrivo per la stampa successiva. |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Stampa** | Compone il registro. |
| **Azzera** | Riporta i campi ai valori di partenza. |

## Come si fa

### Stampare il registro

1. Controlla **Dal** e **Al**.
2. Premi **Stampa** senza spuntare **Stampa Definitiva**: ottieni una prova.
3. Controlla righe e progressivi.
4. Spunta **Stampa Definitiva**.
5. Premi **Stampa** e conferma: il registro si apre e la volta dopo si riparte da lì.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Nessun movimento di sostanze zuccherine nel periodo indicato.* | Nessun articolo contrassegnato ha movimenti. | Controlla periodo e articoli. |
| *Indicare la pagina iniziale.* | Manca la pagina; un messaggio uguale esiste per il rigo. | Compilala. |
| *La data finale deve essere maggiore o uguale a quella iniziale.* | Date invertite. | Correggile. |
| *Stampa definitiva: data, ultima pagina, ultimo rigo e progressivi verranno salvati sulla ditta, e la prossima stampa ripartira' da li'. Continuare?* | Hai spuntato **Stampa Definitiva**. | Conferma solo dopo aver controllato la prova. |

## Vedi anche

- [Movimenti di Magazzino](movimenti.md)
- [Articoli](../archivi/articoli.md)
