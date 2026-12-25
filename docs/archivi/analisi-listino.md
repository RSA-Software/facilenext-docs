---
title: Analisi Listino da Vendite/Esistenza
description: "Prezzi, margini, vendite ed esistenze per deposito in un'unica tabella modificabile."
percorso: Archivi ▸ Listini Vendita ▸ Analisi Listino da Vendite/Esistenza
pagina: AnalisiListinoView.vue
---

# Analisi Listino da Vendite/Esistenza

Riunisce per ogni articolo esistenza, scorte, vendite e margini di ogni deposito, il miglior fornitore, il prezzo di listino e la promozione.

!!! info "In sintesi"

    - **Dove si trova:** Archivi ▸ Listini Vendita ▸ Analisi Listino da Vendite/Esistenza
    - **Quando si usa:** per decidere prezzi, scorte e promozioni guardando come vende un articolo

---

## A cosa serve

Per decidere un prezzo servono molte informazioni: quanto ne hai, quanto ne vendi, quanto ci guadagni. Qui sono sulla stessa riga e puoi correggere subito.

Esempio: un articolo ha 200 pezzi e in 30 giorni ne ha venduti 2. Gli metti un prezzo di promozione senza cambiare schermata.

## Prima di cominciare

- I [depositi](depositi.md) e almeno un listino nella [Tabella Listini](tabella-listini.md).
- Una causale di lettura inventario nella [ditta](ditte.md), se vuoi correggere le esistenze da qui.
- Il permesso di modificare i listini: senza, la griglia si consulta soltanto.

## La schermata

![Analisi Listino da Vendite/Esistenza: la schermata](../assets/img/archivi/analisi-listino.png)

In alto **Depositi, listino e periodo**. L'imbuto apre la selezione degli articoli. La griglia ha un blocco di colonne per ogni deposito, preceduto da **TOTALE DEPOSITI** se ne hai scelti più di uno, e contiene al massimo 500 articoli.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Depositi** | Quelli da mostrare. All'apertura sono tutti scelti. |
| **Listino di vendita** | Parte da quello della ditta. |
| **Periodo di vendita** | Da **1 GIORNO** a **DA INIZIO ANNO**. Con **LIBERO** scegli le date. |
| **Solo Articoli con Esistenza Positiva**, **Includi Fuori Assortimento** | Nella selezione: quali articoli includere. |

### Colonne di ogni deposito

| Elemento | Descrizione |
|---|---|
| **Esistenza**, **Scorta Minima**, **Scorta Massima** | Si possono scrivere. |
| **Valore** | L'esistenza per l'ultimo costo, senza IVA. |
| **Q.tà Venduta**, **Val. Venduto**, **Margine** | Del periodo, divisi fra vendite in promozione, fuori promozione e totale. |
| **Q.tà Ordinata Fornitore**, **Data Ult. Ordine** | Gli ordini a fornitore. |
| **Q.tà Ult. Carico**, **Data Ult. Carico**, **Fornitore Ult. Carico** | Il carico da fornitore più recente del periodo. |
| **Assortimento** | Se il deposito tiene l'articolo. Si può cambiare. |
| **Giorni dall'ultima Vendita** | Da quanto non si vende. |

### Colonne di prezzo

| Elemento | Descrizione |
|---|---|
| **Miglior Listino Fornitore** | Il prezzo più basso fra i [listini fornitori](listini-fornitori.md), con lo scostamento dal tuo ultimo costo. |
| **Prezzo Corr.**, **Nuovo Prezzo** | Il prezzo di oggi e quello da scrivere, ciascuno con il margine. |
| **Promozione** | **Prezzo Vendita** e **Data Fine**: si possono scrivere. |

Colori: rosso per gli articoli fuori listino, esclusi dall'assortimento o comprati a più del miglior listino; fondo giallo per quelli in promozione.

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| Imbuto ++f5++ | Apre o chiude la selezione. |
| **Carica in griglia** | Cerca gli articoli e sostituisce quelli presenti. |
| **Azzera filtro** | Svuota la selezione. |
| **Aggiungi articolo** | Aggiunge uno o più articoli alla griglia. |
| **Apri scheda** ++f2++ | Apre la scheda dell'articolo. |
| **Periodo e colonne** ++f7++ | Cambia il periodo e sceglie le colonne da nascondere. |
| **Elimina riga** | Toglie l'articolo dalla griglia, non dall'archivio. |
| **Pulisci** ++f6++ | Svuota la griglia. |
| **Esporta Excel** | Salva la griglia in un foglio. |

## Come si fa

### Cambiare un prezzo

1. Scegli depositi, listino e periodo.
2. Imposta la selezione e premi **Carica in griglia**.
3. Clicca due volte **Nuovo Prezzo** e scrivi il valore.
4. Premi ++enter++: il prezzo è registrato e i margini si aggiornano.

### Mettere un articolo in promozione

1. Clicca due volte **Prezzo Vendita** nel blocco **Promozione**.
2. Scrivi il prezzo e premi ++enter++: nasce una promozione valida da oggi a domani.
3. Cambia **Data Fine** se deve durare di più.

Per togliere la promozione scrivi zero.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Scelga almeno un deposito.* | Nessun deposito scelto. | Spuntane uno. |
| *Indichi il listino di vendita.* | Manca il listino. | Sceglilo. |
| *Nessun articolo soddisfa il filtro.* | La selezione è troppo stretta. | Allargala. |
| *Il filtro seleziona più di &lt;numero&gt; articoli: sono stati caricati i primi &lt;numero&gt;, restringa la selezione.* | Il limite è 500. | Restringi la selezione. |
| *La data iniziale deve precedere la data finale.* | Le date sono invertite. | Correggile. |
| *L'articolo fa parte di un Gruppo Mix. Vuole inserire in promozione anche gli altri articoli del gruppo?* | Stai creando una promozione su un articolo di un gruppo. | **Sì** per tutto il gruppo, **No** solo per questo. |
| *Su questo articolo non c’è una promozione da modificare.* | Hai scritto **Data Fine** senza promozione. | Scrivi prima il **Prezzo Vendita**. |
| *Non e' impostata la causale di lettura inventario.* | Hai corretto l'esistenza, ma la ditta non ha la causale. | Impostala in [Ditte](ditte.md). |
| *Attivare il Flag Aggiorna Data Inventario sulla Causale.* | La causale non è adatta. | Correggila in [Causali Magazzino](causali-magazzino.md). |
| *Conferma la pulizia della griglia?* | Hai premuto **Pulisci**. | Conferma. |

## Note

!!! warning "Ogni cella si registra subito"

    Non c'è un comando **Salva** e non si torna indietro. Correggere l'**Esistenza** registra un movimento di magazzino di rettifica.

- **Nuovo Prezzo** azzera i sette sconti dell'articolo. Se l'articolo è in un gruppo mix, cambia il prezzo di tutto il gruppo senza chiedere.
- Cambiare il periodo svuota la griglia: carica di nuovo gli articoli.
- **Data Ult. Carico** guarda solo il periodo scelto: se nel periodo non ci sono carichi da fornitore, resta vuota.

## Vedi anche

- [Gestione Listini](listini-vendita.md)
- [Promozioni](../vendite/promozioni-sellout.md)
- [Analisi vendite](../analisi-dati/analisi-vendite.md)
