---
title: Assortimento Depositi
description: "Decidere quali articoli si tengono in ciascun deposito."
percorso: Archivi ▸ Articoli ▸ Assortimento Depositi
pagina: AssortimentoDepositi.vue
---

# Assortimento Depositi

Una tabella con gli articoli in riga e i depositi in colonna: la spunta dice dove si tiene l'articolo.

!!! info "In sintesi"

    - **Dove si trova:** Archivi ▸ Articoli ▸ Assortimento Depositi
    - **Quando si usa:** quando un punto vendita tiene solo una parte degli articoli

---

## A cosa serve

L'assortimento è l'insieme degli articoli che un deposito tratta. Con esistenza e venduto nelle celle vedi subito dove un articolo non si muove.

Esempio: un prodotto in *NEGOZIO* non ha venduto nulla in un anno. Togli la spunta e quel negozio non lo tiene più.

## Prima di cominciare

- Almeno due [depositi](depositi.md).

## La schermata

![Assortimento Depositi: la schermata](../assets/img/archivi/articoli-assortimento.png)

In alto il riquadro **Esistenza e venduto**; sotto, la tabella degli articoli scelti con una colonna per deposito.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Venduto dal**, **al** | Il periodo delle vendite. Parte dagli ultimi 360 giorni. |
| **Mostra nelle celle** | Accanto alla spunta mostra esistenza (**esi.**) e venduto (**ven.**). |
| **Trova** | Cerca un codice o una descrizione fra gli articoli in tabella. |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Seleziona articoli** ++f5++ | Cerca gli articoli e li mette in tabella. |
| **Aggiorna** | Rilegge i dati. Premilo dopo aver cambiato le date. |
| **Pulisci** ++f6++ | Svuota la tabella. |
| Clic sulla spunta | Mette o toglie l'articolo dal deposito. Si registra subito. |
| Clic sul nome del deposito | Vale per tutta la colonna, dopo una conferma. |
| Icone sulla riga | Aprono la scheda dell'articolo o lo tolgono dalla tabella. |

## Come si fa

### Togliere una serie di articoli da un deposito

1. Premi **Seleziona articoli** e scegli quelli da togliere.
2. Clicca il nome del deposito in cima alla colonna.
3. Leggi quanti articoli sono coinvolti e conferma: le spunte della colonna si spengono.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Mettere tutti i &lt;numero&gt; articoli in assortimento sul deposito &lt;deposito&gt;?* | Hai cliccato il nome del deposito. | Conferma. |
| *Togliere tutti i &lt;numero&gt; articoli in assortimento sul deposito &lt;deposito&gt;?* | Come sopra, quando la prima riga ha già la spunta. | Conferma. |
| *Aggiornati &lt;numero&gt; articoli.* | La colonna è stata cambiata. | Niente. |
| *Nessun articolo in griglia: usare "Seleziona articoli".* | La tabella è vuota. | Scegli gli articoli. |
| *Nessuna riga corrisponde al testo cercato.* | **Trova** non ha risultati. | Cambia testo. |

## Note

Il clic sul nome del deposito vale per **tutti** gli articoli in tabella, anche per quelli nascosti da **Trova**.

## Vedi anche

- [Depositi](depositi.md)
- [Fuori Assortimento con Ubicazione](articoli-fuori-assortimento.md)
