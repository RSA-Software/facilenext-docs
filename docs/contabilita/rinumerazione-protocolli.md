---
title: Rinumerazione Protocolli
description: "Riassegna da capo i numeri di protocollo dei registri IVA dell'anno."
percorso: "Contabilità ▸ Rinumerazione Protocolli"
pagina: RinumerazioneProtocolli.vue
---

# Rinumerazione Protocolli

Rinumera da capo i protocolli dei registri IVA scelti, per l'anno di esercizio.

!!! info "In sintesi"

    - **Dove si trova:** Contabilità ▸ Rinumerazione Protocolli.
    - **Quando si usa:** quando registrazioni inserite in ritardo o cancellate hanno lasciato i protocolli fuori ordine, prima di stampare i registri.

---

## A cosa serve

Per esempio, hai registrato oggi una fattura d'acquisto di dieci giorni fa: rinumerando il registro acquisti, i protocolli tornano in ordine di data.

## Prima di cominciare

- Non rinumerare periodi i cui registri sono già stati stampati in via definitiva.
- Meglio che nessun altro stia registrando.

## La schermata

![Rinumerazione Protocolli: la schermata](../assets/img/contabilita/rinumerazione-protocolli.png)

A sinistra **Anno e Sezione**, poi i registri in due gruppi (**Ordine per data** e **Ordine per numero documento**), sotto il **Riepilogo**.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Anno** | Anno da rinumerare. |
| **Sezione** | Zero = tutte le sezioni; se il tuo utente è legato a una sezione il campo è bloccato. |
| **Registro Acquisti**, **Registro Corrispettivi**, **Registro Acquisti CEE** | Numerati in ordine di data. |
| **Registro Fatture Emesse**, **Registro Fatture in Sospensione**, **Registro Fatture Emesse CEE** | A parità di data comanda il numero documento. |
| **Movimenti Rinumerati**, **Ultimo Protocollo** | Risultato per sezione e registro. |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Rinumera** | Riassegna i protocolli dei registri scelti. |
| **Seleziona Tutti** / **Deseleziona Tutti** | Spunta o toglie la spunta a tutti i registri. |

## Come si fa

### Rinumerare i protocolli

1. Controlla **Anno** e **Sezione**.
2. Spunta i registri.
3. Premi **Rinumera**.
4. Leggi la domanda e conferma con **Rinumera**.
5. Compare *La rinumerazione dei protocolli è stata conclusa regolarmente.* e il riepilogo dei protocolli assegnati.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *I protocolli dei registri scelti di tutte le sezioni vengono riassegnati da capo per l'anno &lt;anno&gt;. L'operazione non si puo' annullare. Procedere?* | Conferma (con una sezione scelta la frase la nomina). | **Rinumera** o **Lascia stare**. |
| *Selezionare almeno un registro.* | Nessun registro spuntato. | Spunta un registro. |
| *Non ci sono sezioni in archivio: non c'e' niente da rinumerare.* / *Non ci sono sezioni su cui rinumerare i protocolli.* | Mancano le sezioni. | Controlla le [Sezioni](../archivi/sezioni.md). |

## Note

!!! warning

    La rinumerazione non si può annullare.

## Vedi anche

- [Prima nota](prima-nota.md)
- [Stampe Contabili](stampe-contabili.md)
