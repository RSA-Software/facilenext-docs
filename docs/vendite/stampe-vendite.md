---
title: Stampe vendite
description: "Distinte per i trasportatori, chili venduti e rapporto di cassa della giornata."
percorso: Vendite ▸ Stampe Vendite
pagina: StampeVenditeView.vue
---

# Stampe vendite

Raccoglie quattro stampe sulle vendite: due per chi consegna la merce, una sui chili venduti e il rapporto di cassa.

!!! info "In sintesi"

    - **Dove si trova:** Vendite ▸ Stampe Vendite.
    - **Quando si usa:** prima della partenza dei mezzi e a fine giornata.

---

## A cosa serve

| Stampa | Che cosa contiene |
|---|---|
| **Distinta Carico Trasportatori** | Gli articoli da caricare sul mezzo, documento per documento. |
| **Distinta Trasportatori** | I documenti da consegnare, per cliente o per numero. |
| **Kg. Venduti** | I chili consegnati nel periodo, per fornitore o agente. |
| **Rapporto Cassa** | Quanto hai emesso in una giornata e come è stato incassato. |

## Prima di cominciare

- Per le distinte, documenti con il trasportatore indicato.
- Per i chili, il peso sugli [Articoli](../archivi/articoli.md).

## La schermata

![Stampe vendite: la schermata](../assets/img/vendite/stampe-vendite.png)

A sinistra scegli la stampa, a destra compili i campi. In fondo una nota dice quali documenti entrano.

## Campi e indicatori

### Distinte e chili venduti

| Elemento | Descrizione |
|---|---|
| **Data Iniziale**, **Data Finale** | Il periodo dei documenti. |
| **Consegna** | Solo i documenti da consegnare quel giorno. Facoltativa. |
| **Trasportatore**, **Reparto**, **Agente** | Vuoti, valgono tutti. |
| **Fornitore** | Il fornitore abituale dell'articolo. |
| **Tipo Vendite** | **TUTTE**, **NORMALI**, **TRASFERT**, **C.S. VENDITA**, **C.S. TRASFERT.** |
| **Ordinamento** | **NUM. DOCUMENTO + DATA** oppure **CLIENTE + DESTINAZIONE**. |

### Rapporto Cassa

| Elemento | Descrizione |
|---|---|
| **Data**, **Registro**, **Operatore** | La giornata da controllare. L'operatore filtra solo gli scontrini, non le fatture. |
| **Emesso** | **Scontrini**, **Fatture**, **Fat. da Scontrino** e **Totale Emesso**. |
| **Incassato** | **Contanti**, **Assegni**, **Carte di Credito**, **Bancomat**, **Buoni Pasto**, **A Credito** e **Totale Incassato**. |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Aggiorna** | Rilegge i totali del rapporto di cassa. |
| **Azzera** | Riporta i campi ai valori di partenza. |
| **Stampa** | Apre il PDF. |

## Come si fa

### Dare al trasportatore i fogli del giro

1. Scegli **Distinta Carico Trasportatori**.
2. Indica le date e il **Trasportatore**.
3. Premi **Stampa**: è l'elenco della merce da caricare.
4. Scegli **Distinta Trasportatori**, controlla il periodo proposto e premi **Stampa**: è l'elenco delle consegne.

### Controllare la cassa a fine giornata

1. Scegli **Rapporto Cassa**.
2. Controlla la **Data**: i totali si calcolano da soli.
3. Confronta **Contanti** con il denaro nel cassetto.
4. Premi **Stampa** per conservare il rapporto.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Indichi la data.* | Manca la data del rapporto. | Compilala. |
| *Indichi la data iniziale.* | Manca la data. | Compilala. |
| *La data finale non può essere minore di quella iniziale.* | Periodo rovesciato. | Correggi le date. |
| *La data è fuori dall'esercizio &lt;anno&gt;.* | La data è di un altro anno. | Entra nell'esercizio giusto. |

## Note

- La **Distinta Carico Trasportatori** comprende i documenti che muovono merce e gli ordini non ancora evasi; quelli annullati restano fuori.
- Nella **Distinta Trasportatori** un documento non ancora stampato non compare.
- **Kg. Venduti** conta bolle, DDT e buoni di consegna stampati, fatture e ricevute stampate o contabilizzate.

## Vedi anche

- [Liste di prelievo](liste-di-prelievo.md)
- [Scontrini](scontrini.md)
- [Analisi vendite](../analisi-dati/analisi-vendite.md)
