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
| **Anteprima** | Mostra gli articoli e le provvigioni di oggi, al massimo 2000. |
| **Applica** | Scrive la nuova provvigione sugli articoli mostrati in anteprima. |
| **Azzera** | Svuota i criteri. |

## Come si fa

### Cambiare la provvigione

1. Scegli filtri e **Listino**.
2. Scrivi la percentuale in **Vendite normali**.
3. Premi **Anteprima** e controlla gli articoli: cambieranno solo quelli.
4. Premi **Applica** e conferma: un messaggio dice quanti listini sono stati aggiornati e l'anteprima mostra le provvigioni nuove.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Indichi il listino su cui variare le provvigioni.* | Manca il listino. | Sceglilo. |
| *Premi prima «Anteprima»: si variano solo gli articoli mostrati.* | Hai premuto **Applica** senza anteprima. | Premi **Anteprima**, controlla e riprova. |
| *Il filtro è cambiato: premi di nuovo «Anteprima».* | Hai cambiato filtro o listino: l'anteprima si è svuotata. | Premi **Anteprima**. |
| *Nessun articolo del filtro ha una riga sul listino &lt;numero&gt;: non c'è niente da variare.* | Il filtro è troppo stretto o gli articoli non hanno prezzo su quel listino. | Cambia filtro o listino. |
| *Il filtro seleziona più di 2000 articoli: l'anteprima mostra i primi 2000 e si scrivono solo quelli. Restringa il filtro per variare gli altri.* | Gli articoli sono troppi per una volta. | Lavora per gruppi più piccoli. |
| *Confermi la variazione delle provvigioni?* | Stai per scrivere. | Conferma. |
| *Sugli stessi articoli le provvigioni di &lt;elenco&gt; verranno azzerate.* | Fa parte della domanda di conferma. | **Annulla** se usi quelle provvigioni. |

## Note

!!! warning "Le altre provvigioni si azzerano"

    **Applica** mette a zero le provvigioni per trasfert, concessionario e delivery, anche se la schermata non le chiede: la domanda di conferma lo ricorda. Se le usi, cambia la provvigione dalla [scheda dell'articolo](articolo-prezzi.md).

## Vedi anche

- [Agenti](agenti.md)
- [Provvigioni](../vendite/provvigioni.md)
