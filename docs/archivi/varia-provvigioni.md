---
title: Variazione Provvigioni
description: "Scrivere la stessa provvigione agente su molti articoli di un listino."
percorso: Archivi ▸ Listini Vendita ▸ Varia Provvigioni
pagina: VariazioneProvvigioniView.vue
---

# Variazione Provvigioni

Cambia la provvigione dell'agente sugli articoli di un listino.

!!! info "In sintesi"

    - **Dove si trova:** Archivi ▸ Listini Vendita ▸ Varia Provvigioni
    - **Quando si usa:** quando cambia la percentuale riconosciuta agli agenti

---

## A cosa serve

La provvigione è la percentuale sulla vendita che spetta all'[agente](agenti.md). Qui la imposti per un gruppo di articoli e un listino.

Esempio: sugli articoli di una stagione passata riconosci il 3% invece del 5%.

## Prima di cominciare

- Gli articoli devono avere già un prezzo sul listino.

## La schermata

![Variazione Provvigioni: la schermata](../assets/img/archivi/varia-provvigioni.png)

In alto filtri, listino e percentuale; sotto, l'anteprima con le provvigioni attuali.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| Filtri | Codice, gruppo, sottogruppo e classificazione. |
| **Listino** | Obbligatorio. |
| **Vendite normali** | La nuova percentuale. |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Anteprima** | Mostra gli articoli e le provvigioni di oggi. |
| **Applica** | Scrive la nuova provvigione. |
| **Azzera** | Svuota i criteri. |

## Come si fa

### Cambiare la provvigione

1. Scegli filtri e **Listino**.
2. Scrivi la percentuale in **Vendite normali**.
3. Premi **Anteprima** e guarda le provvigioni attuali.
4. Premi **Applica** e conferma: un messaggio dice quanti articoli sono cambiati.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Indichi il listino su cui variare le provvigioni.* | Manca il listino. | Sceglilo. |
| *Confermi la variazione delle provvigioni?* | Stai per scrivere. | Conferma. |
| *Sugli stessi articoli le provvigioni di &lt;elenco&gt; verranno azzerate.* | Fa parte della domanda di conferma. | **Annulla** se usi quelle provvigioni. |

## Note

!!! warning "Le altre provvigioni si azzerano"

    **Applica** mette a zero le provvigioni per trasfert, concessionario e delivery, anche se la schermata non le chiede: la domanda di conferma lo ricorda. Se le usi, cambia la provvigione dalla [scheda dell'articolo](articolo-prezzi.md).

## Vedi anche

- [Agenti](agenti.md)
- [Provvigioni](../vendite/provvigioni.md)
