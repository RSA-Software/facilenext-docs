---
title: Provvigioni per sconto
description: "Tabelle che riducono la provvigione quando l'agente concede più sconto."
percorso: Archivi ▸ Agenti - Capi Area ▸ Provvigioni per sconto
pagina: ProvvScontiView.vue
---

# Provvigioni per sconto

Stabilisce quanta provvigione spetta all'agente e al capo area secondo lo sconto fatto al cliente.

!!! info "In sintesi"

    - **Dove si trova:** Archivi ▸ Agenti - Capi Area ▸ Provvigioni per sconto
    - **Quando si usa:** se vuoi pagare meno provvigione a chi concede sconti alti

---

## A cosa serve

Ogni tabella ha fino a dieci fasce di sconto, ognuna con la sua percentuale.

Esempio:

| % Sconto fino a | % Agente | % Capoarea |
|---|---|---|
| 10 | 5 | 1 |
| 20 | 3 | 0,5 |

Se l'agente vende con il 15% di sconto cade nella seconda fascia e prende il 3%. Oltre il 20% non prende nulla.

## Prima di cominciare

- La tabella va indicata negli [articoli](articoli.md) a cui si applica.
- Nell'[agente](agenti.md), **Provvigioni da** deve essere *Tabella provvigioni*.

## La schermata

![Provvigioni per sconto: la schermata](../assets/img/archivi/provvigioni-per-sconto.png)

L'elenco delle tabelle, con codice e descrizione. **Aggiungi** e **Modifica** aprono la finestra con le fasce.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Codice**, **Descrizione** | Il numero e il nome della tabella. |
| **% Sconto fino a** | Il limite superiore della fascia. |
| **% Agente**, **% Capoarea** | Le provvigioni per quella fascia. |

## Come si fa

### Creare una tabella

1. Premi **Aggiungi** e scrivi la **Descrizione**.
2. Compila le fasce dalla prima, con gli sconti in ordine crescente e senza saltare righe.
3. Premi **Salva**. La finestra si svuota per la tabella successiva.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Descrizione obbligatoria.* | Manca il nome. | Scrivilo. |
| *Gli sconti devono essere in ordine crescente.* | Una fascia ha uno sconto uguale o minore di quella prima. | Riordina le fasce. |
| *Non lasciare righe vuote fra una fascia e l'altra.* | Hai saltato una riga. | Sposta le fasce in alto. |
| *La tabella è usata da uno o più articoli e non può essere eliminata.* | Ci sono articoli che la usano. | Toglila prima dagli articoli. |

## Note

Oltre l'ultima fascia la provvigione è zero, per l'agente e per il capo area. Per riconoscere sempre un minimo, chiudi la tabella con una fascia fino a 100.

## Vedi anche

- [Agenti](agenti.md)
- [Articoli](articoli.md)
- [Provvigioni](../vendite/provvigioni.md)
