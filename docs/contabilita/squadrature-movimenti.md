---
title: Squadrature Movimenti
description: "Trova le registrazioni in cui il dare e l'avere non coincidono."
percorso: "Contabilità ▸ Squadrature Movimenti"
pagina: SquadratureMovimenti.vue
---

# Squadrature Movimenti

Stampa le registrazioni di prima nota in cui il totale dare e il totale avere differiscono di almeno un centesimo.

!!! info "In sintesi"

    - **Dove si trova:** Contabilità ▸ Squadrature Movimenti.
    - **Quando si usa:** prima delle stampe definitive, del bilancio e dell'invio dei movimenti al consulente.

---

## A cosa serve

Una registrazione squadrata falsa il bilancio e i saldi. Per esempio, prima di stampare il libro giornale di marzo lanci questa stampa sul mese: ogni riga che esce è una registrazione da correggere.

## Prima di cominciare

*Nessun prerequisito.*

## La schermata

![Squadrature Movimenti: la schermata](../assets/img/contabilita/squadrature-movimenti.png)

I filtri della stampa e, in alto, i comandi.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Dal Numero**, **Al Numero** | Intervallo dei numeri di registrazione. |
| **Data Iniziale**, **Data Finale** | Periodo da controllare. |
| **Sezione** | Vuota = tutte. Se il tuo utente è legato a una sezione, è già compilata e bloccata. |
| **Causale** | Vuota = tutte. |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Stampa** | Stampa le registrazioni squadrate. |
| **Esp. Excel** | Le esporta in Excel. |
| **Ripristina** | Riporta i filtri ai valori di partenza. |

## Come si fa

### Controllare un periodo

1. Indica **Data Iniziale** e **Data Finale**.
2. Premi **Stampa**.
3. Apri ogni registrazione elencata da [Gestione Prima Nota](prima-nota.md) e correggila.
4. Ripeti la stampa finché non esce più nessuna registrazione.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Il numero di registrazione finale non è valido.* | Intervallo di numeri rovesciato. | Correggi **Al Numero**. |
| *Indicare la data iniziale.* | Data mancante. | Compilala. |
| *La data finale è precedente alla data iniziale.* | Date invertite. | Correggile. |
| *Impossibile generare l'Excel delle squadrature.* | L'esportazione non è riuscita. | Riprova. |

## Note

Nessuna nota.

## Vedi anche

- [Gestione Prima Nota](prima-nota.md)
- [Stampe Contabili](stampe-contabili.md)
