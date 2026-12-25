---
title: Variazione Sconti
description: "Scrivere gli stessi sconti su molti articoli di un listino."
percorso: Archivi ▸ Listini Vendita ▸ Varia Sconti
pagina: VariaScontiView.vue
---

# Variazione Sconti

Sostituisce i sette sconti di un listino sugli articoli scelti con i filtri.

!!! info "In sintesi"

    - **Dove si trova:** Archivi ▸ Listini Vendita ▸ Varia Sconti
    - **Quando si usa:** per impostare gli sconti di un intero marchio o reparto

---

## A cosa serve

Esempio: sul listino rivenditori un marchio passa al 20% più 5%. Filtri per marchio, scrivi 20 e 5 nei primi due sconti e applichi.

Gli sconti sono in cascata: il secondo si calcola su ciò che resta dopo il primo.

## Prima di cominciare

- Gli articoli devono avere già un prezzo sul listino: qui non se ne creano.

## La schermata

![Variazione Sconti: la schermata](../assets/img/archivi/varia-sconti.png)

In alto filtri, listino e sconti; sotto, l'anteprima con gli sconti attuali, il **Netto attuale** e il **Netto nuovo**.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| Filtri | Codice, gruppo, sottogruppo e classificazione. |
| **Listino** | Obbligatorio. |
| **1° Sconto** … **7° Sconto** | Le percentuali nuove. |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Anteprima** | Mostra il risultato senza scrivere. |
| **Applica** | Scrive gli sconti. |
| **Azzera** | Svuota i criteri. |

## Come si fa

### Cambiare gli sconti di un marchio

1. Scegli il **Marchio** e il **Listino**.
2. Scrivi tutti gli sconti che devono restare.
3. Premi **Anteprima** e controlla il **Netto nuovo**.
4. Premi **Applica** e conferma: un messaggio dice quanti articoli sono cambiati.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Indichi il listino su cui variare gli sconti.* | Manca il listino. | Sceglilo. |
| *Nessun articolo del filtro ha una riga sul listino &lt;listino&gt;: non c'è niente da variare.* | Gli articoli non hanno un prezzo su quel listino. | Crea prima i prezzi con [Varia Listini](varia-listini.md). |
| *Confermi la variazione degli sconti?* | Stai per scrivere. | Conferma se l'anteprima è giusta. |

## Note

!!! warning "Si sostituiscono tutti e sette gli sconti"

    Anche quelli lasciati a zero: gli sconti che c'erano si perdono e l'operazione non si annulla.

## Vedi anche

- [Varia Listini](varia-listini.md)
- [Varia Provvigioni](varia-provvigioni.md)
