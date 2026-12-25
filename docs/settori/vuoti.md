---
title: Vuoti
description: "La tabella dei vuoti a rendere delle bevande, con il prezzo di cauzione e quello di vendita."
percorso: Archivi ▸ Magazzino ▸ Vuoti
pagina: VuotiView.vue
---

# Vuoti

Elenca i contenitori a rendere, come casse, bottiglie e fusti, con il valore della cauzione.

!!! info "In sintesi"

    - **Dove si trova:** menu **Archivi** ▸ **Magazzino** ▸ **Vuoti**. Compare solo con la licenza BOLLICINE (bevande)
    - **Quando si usa:** quando inizi a usare un nuovo contenitore o ne cambia il valore

---

## A cosa serve

Chi distribuisce bevande consegna la merce in contenitori che tornano indietro. La **cauzione** è il deposito che il cliente paga alla consegna e riprende quando restituisce il vuoto. Esempio: una cassa ha una cauzione di 5,00 € e, se non torna, si vende a 8,00 €.

Il vuoto si collega all'articolo nella sua scheda. I documenti mostrano nei totali **Tot. Cauzioni** e **Tot. Resi**, ma per ora in Facile Next non si possono scrivere sul documento i vuoti consegnati e resi.

## La schermata

<!-- SCHERMATA: settori/vuoti -->

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Codice** | Il numero del vuoto. Dopo il salvataggio non si cambia |
| **Descrizione** | Il nome del contenitore, fino a 30 caratteri. Obbligatoria |
| **Prezzo Cauzione** | Il deposito per ogni pezzo |
| **Prezzo Vendita** | Il valore del contenitore che non torna |

## Come si fa

### Registrare un vuoto

1. Premi **Aggiungi** e scrivi la **Descrizione**.
2. Indica **Prezzo Cauzione** e **Prezzo Vendita**.
3. Premi **Salva**: compare *I dati sono stati correttamente salvati!* e la scheda si prepara per il vuoto successivo.

### Collegare il vuoto a un articolo

1. Apri l'[articolo](../archivi/articoli.md).
2. Nella prima delle tabelle libere della linguetta **Generale** premi la lente **Cerca fra i vuoti** e scegli il contenitore.
3. Salva: accanto al codice si legge la descrizione del vuoto.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| Nessun messaggio, il cursore torna su un campo | Manca il **Codice** o la **Descrizione** | Compila il campo |
| *Non è possibile eliminare il record.* | Il vuoto è già usato | Lascialo in archivio |

## Vedi anche

- [Articoli](../archivi/articoli.md)
- [Documento](../vendite/documento.md)
