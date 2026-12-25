---
title: Conferma Listini
description: "Rivedere i prezzi di vendita dopo un carico o un ordine, confrontando costi e margini."
percorso: Archivi ▸ Listini Vendita ▸ Conferma Listini
pagina: ConfermaListiniView.vue
---

# Conferma Listini

Prende gli articoli di uno o più carichi e ordini a fornitore e mostra se il prezzo di vendita va ritoccato.

!!! info "In sintesi"

    - **Dove si trova:** Archivi ▸ Listini Vendita ▸ Conferma Listini
    - **Quando si usa:** dopo aver caricato la merce, se i costi sono cambiati

---

## A cosa serve

Quando il costo cambia, il margine cambia con lui. Qui vedi per ogni articolo il costo di prima e di adesso e il prezzo che manterrebbe lo stesso margine.

Esempio: un prodotto passa da 1,00 a 1,20 euro. La colonna **Prezzo con Vecchio Margine** suggerisce il nuovo prezzo; tu decidi se usarlo.

## Prima di cominciare

- Un [carico merci](../magazzino/carico-merci.md) o un [ordine a fornitore](../ordini/ordini-fornitori.md) registrato.
- Il permesso di modificare i listini.

## La schermata

![Conferma Listini: la schermata](../assets/img/archivi/conferma-listini.png)

In alto il listino e i totali. Con l'imbuto si apre la ricerca dei documenti. Sotto c'è la griglia degli articoli.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Listino** | Il listino da aggiornare: prezzi e margini delle righe sono i suoi. Obbligatorio. |
| **Totale acquisto**, **Totale vendita**, **Margine** | I valori della merce nei documenti scelti. |
| **Filtra prezzo acquisto** | **TUTTI**, **IN AUMENTO**, **IN DIMINUZIONE** o **NON VARIATI**. |
| **Stato** | Dei documenti: **TUTTI**, **DA CONFERMARE** o **GIÀ CONFERMATI**. |
| **Tipo** | **TUTTI**, **CARICHI** o **ORDINI A FORNITORE**. |
| **Nuovo Prezzo** | Il prezzo da scrivere. È l'unica colonna modificabile. |
| **Prezzo Vendita** | Il prezzo di oggi sul listino scelto; zero se l'articolo non ce l'ha. |
| **2° Listino**, **Diff. 2° List.** | Il prezzo del listino 2 e la distanza da quello scelto. |
| **Venduto 30gg** | Quanto ne hai venduto nell'ultimo mese. |
| **Prezzo con Vecchio Margine** | Il prezzo che manterrebbe il margine di prima. |
| **% Nuovo Margine**, **% Margine Corrente** | Il margine con il prezzo nuovo e con quello di oggi. |
| **Prezzo Acq. Precedente**, **Prezzo Acq. Corrente** | Il costo di prima e quello del documento. |
| **Miglior Fornitore**, **Miglior Listino For.** | Chi lo vende a meno e a quanto; accanto, il secondo. |
| **Danno** | Quanto hai speso in più rispetto al fornitore migliore. |
| **Netto Promo**, **% Margine Promo** | Prezzo e margine della promozione in corso. |

Colori: testo rosso per gli articoli fuori assortimento, grigio per quelli esclusi dai listini, fondo giallo per quelli comprati in promozione.

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Cerca documenti** | Elenca carichi e ordini del periodo. |
| **Seleziona tutti**, **Deseleziona tutti** | Spuntano o tolgono la spunta ai documenti. |
| **Carica** | Porta in griglia gli articoli dei documenti spuntati. |
| **Apri scheda** | Apre la scheda dell'articolo. |
| **Salva** | Scrive i prezzi cambiati e segna i documenti come confermati. |
| **Esporta Excel** | Salva la griglia in un foglio. |

## Come si fa

### Aggiornare i prezzi dopo un carico

1. Scegli il **Listino**.
2. Apri il filtro, indica le date e premi **Cerca documenti**.
3. Spunta i documenti e premi **Carica**.
4. In **Filtra prezzo acquisto** scegli **IN AUMENTO**.
5. Clicca due volte **Nuovo Prezzo** e scrivi il prezzo.
6. Premi **Salva** e conferma: un messaggio dice quanti prezzi e documenti sono stati aggiornati.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Indichi il listino da confermare.* | Manca il listino. | Sceglilo. |
| *Spunti almeno un documento da confermare.* | Nessun documento spuntato. | Spuntane uno. |
| *Nessun documento nel periodo indicato.* | Il periodo o lo stato escludono tutto. | Allarga le date. |
| *Sono stati spuntati sia carichi sia ordini: si guardano solo i carichi, gli ordini vengono ignorati.* | Hai spuntato documenti dei due tipi. | Per gli ordini ripeti l'operazione da soli. |
| *I documenti scelti non hanno righe articolo.* | I documenti sono vuoti. | Scegline altri. |
| *Le righe mostrate sono del listino &lt;numero&gt;: rimetta quel listino, oppure prema Carica per leggere i prezzi del nuovo.* | Hai cambiato **Listino** dopo **Carica**. | Premi **Carica**: i prezzi scritti e non salvati si perdono. |
| *Nessun prezzo è stato cambiato: non c'è niente da scrivere.* | Non hai cambiato prezzi. | Se vanno bene così, esci: il documento resta da confermare. |

## Note

!!! warning "Gli sconti si azzerano"

    Sui prezzi cambiati **Salva** mette a zero i sette sconti: il prezzo che scrivi è quello finale.

- Il listino delle righe è scritto accanto ad **Articoli**. Se cambi **Listino**, premi di nuovo **Carica**.
- Se un articolo non ha ancora un prezzo sul listino scelto, scrivendo **Nuovo Prezzo** lo crei.
- Se spunti insieme carichi e ordini, valgono solo i carichi.
- Il prezzo di un articolo si propaga agli altri dello stesso gruppo mix.
- Per i prezzi cambiati si preparano i [frontalini](../casse/frontalini.md), cioè i cartellini da scaffale.

## Vedi anche

- [Carico merci](../magazzino/carico-merci.md)
- [Gestione Listini](listini-vendita.md)
