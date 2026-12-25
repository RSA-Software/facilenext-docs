---
title: Stampa Scarti da Ricezione
description: "Elenco delle vendite ricevute da casse e bilance che non hanno trovato l'articolo in archivio."
percorso: Casse e Bilance ▸ Stampa Scarti da Ricezione
pagina: StampaScartiRicezione.vue
---

# Stampa Scarti da Ricezione

Stampa le vendite arrivate da casse e bilance con un codice che non esiste in archivio. Queste vendite non hanno scaricato il magazzino.

!!! info "In sintesi"

    - **Dove si trova:** menu **Casse e Bilance** ▸ **Stampa Scarti da Ricezione**, oppure **Stampa scarti** nell'esito di una ricezione
    - **Quando si usa:** dopo aver caricato le vendite, se l'esito segnala codici scartati

---

## La schermata

![Stampa Scarti da Ricezione: la schermata](../assets/img/casse/stampa-scarti-ricezione.png)

Aperta dal menu chiede il periodo. Aperta dall'esito di una ricezione stampa solo gli scarti di quella ricezione; con **Stampa per periodo** torni alla scelta delle date.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Data Iniziale** e **Data Finale** | Il periodo delle vendite. Partono da oggi. |
| **Deposito** | Il deposito della ricezione. Vuoto vale per tutti. |
| **Raggruppamento per Codice** | Somma in una riga sola le vendite dello stesso codice. |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Azzera** | Riporta i campi al valore di partenza. |
| **Stampa** | Prepara la stampa e ne apre l'anteprima. |

## Come si fa

### Recuperare una vendita scartata

1. Indica il periodo e premi **Stampa**.
2. In [Articoli](../archivi/articoli.md) crea l'articolo che manca, o aggiungi il codice a barre a quello giusto.
3. Registra lo scarico della quantità in [Movimenti](../magazzino/movimenti.md).

!!! warning "Non ricaricare il file delle vendite"
    Le altre vendite del file sono già entrate: caricandolo di nuovo raddoppierebbero.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Indicare la data iniziale.* | Manca la data. | Compilala. |
| *La data finale non può precedere quella iniziale.* | Le date sono invertite. | Correggile. |

## Vedi anche

- [Casse](casse.md)
- [Bilance](bilance.md)
