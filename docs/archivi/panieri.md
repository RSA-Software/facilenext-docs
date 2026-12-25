---
title: Gestione Panieri
description: "Raggruppare articoli sotto un nome, per usarli insieme nelle promozioni."
percorso: Archivi ▸ Articoli ▸ Gestione Panieri
pagina: GestionePanieri.vue
---

# Gestione Panieri

Un paniere è un elenco di articoli con un nome.

!!! info "In sintesi"

    - **Dove si trova:** Archivi ▸ Articoli ▸ Gestione Panieri
    - **Quando si usa:** per preparare il gruppo di articoli di una promozione

---

## A cosa serve

Quando una promozione riguarda decine di articoli, invece di elencarli ogni volta indichi il paniere.

Esempio: crei *COLAZIONE*, ci metti biscotti, latte e caffè, e la promozione vale per tutto il paniere.

## Prima di cominciare

- Gli [articoli](articoli.md) da raggruppare.

## La schermata

![Gestione Panieri: la schermata](../assets/img/archivi/panieri.png)

In alto la tendina **Paniere**, con il numero di articoli di ognuno, e il campo per aggiungere leggendo un codice. Sotto, gli articoli del paniere e i contatori: articoli, selezionati, righe di promozione che lo usano.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Paniere** | Quello su cui lavori. |
| Aggiunta per codice | Codice o codice a barre: l'articolo entra subito nel paniere. |
| **Descrizione** | Il nome del paniere, al massimo 30 caratteri. |

## Pulsanti e comandi

### Sul paniere

| Comando | Effetto |
|---|---|
| **Nuovo**, **Rinomina** | Creano un paniere o ne cambiano il nome. |
| **Duplica** | Crea una copia con tutti gli articoli. |
| **Elimina** | Cancella il paniere. Gli articoli restano in archivio. |
| **Stampa Panieri** | Stampa codice e nome dei panieri, non gli articoli che contengono. |

### Sugli articoli

| Comando | Effetto |
|---|---|
| **Aggiungi** ++f2++ | Cerca e aggiunge uno o più articoli. |
| **Filtro** ++f5++ | Aggiunge tutti gli articoli che rispettano dei criteri. |
| **Scheda** | Apre la scheda dell'articolo. |
| **Togli** ++f6++ | Toglie gli articoli selezionati. |
| **Togli non sel.** | Toglie tutti gli altri. |
| **Svuota** | Toglie tutti gli articoli. |
| **Selez.** ++f7++, **Deselez.** ++f8++ | Selezionano o deselezionano tutte le righe. |
| **Esp. Excel** | Esporta le righe selezionate, o tutte se non ce ne sono. |

## Come si fa

### Riempire un paniere con un filtro

1. Scegli il **Paniere**, o premi **Nuovo**.
2. Premi **Filtro** e imposta i criteri.
3. Premi **Anteprima**: vedi quanti articoli verrebbero aggiunti e quanti ci sono già.
4. Premi **Aggiungi**: gli articoli compaiono nell'elenco.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Scegliere prima un paniere.* | Nessun paniere scelto. | Sceglilo o creane uno. |
| *Gli articoli erano già nel paniere.* | Non c'era niente da aggiungere. | Niente. |
| *Nessun articolo nuovo da aggiungere con questi criteri.* | Il filtro non trova articoli nuovi. | Cambia criteri. |
| *Il paniere è usato da &lt;numero&gt; righe di promozione: va tolto da lì prima di poterlo eliminare.* | Una promozione usa il paniere. | Toglilo dalla [promozione](../vendite/promozioni-sellout.md). |
| *Confermi l'eliminazione del paniere "&lt;nome&gt;" e dei suoi &lt;numero&gt; articoli?* | Hai premuto **Elimina**. | Conferma: spariscono solo i collegamenti. |
| *Confermi la rimozione di tutti i &lt;numero&gt; articoli dal paniere?* | Hai premuto **Svuota**. | Conferma. |
| *Nessuna riga selezionata.* | **Togli** senza selezione. | Clicca le righe. |

## Note

Le modifiche si registrano subito e valgono anche per le promozioni che usano il paniere.

## Vedi anche

- [Promozioni](../vendite/promozioni-sellout.md)
