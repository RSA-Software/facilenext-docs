---
title: Gruppi Taglie
description: "Gli insiemi di taglie di abbigliamento e calzature: fino a cinquanta taglie per gruppo."
percorso: Archivi ▸ Magazzino ▸ Gruppi Taglie
pagina: GruppiTaglieView.vue
---

# Gruppi Taglie

Definisce gli insiemi di misure in cui si vende un articolo.

!!! info "In sintesi"

    - **Dove si trova:** menu **Archivi** ▸ **Magazzino** ▸ **Gruppi Taglie**. Compare solo con la licenza TAGLIECOL (taglie e colori)
    - **Quando si usa:** prima di caricare articoli di abbigliamento o calzature

---

## A cosa serve

Un gruppo è l'elenco delle taglie che un articolo può avere. Esempio: *SCARPE UOMO* con le taglie da 39 a 46, *MAGLIERIA* con S, M, L, XL.

Per ora la scheda dell'articolo di Facile Next non ha un campo per assegnare il gruppo: da qui i gruppi si possono solo preparare e correggere.

## La schermata

<!-- SCHERMATA: settori/taglie -->

L'elenco mostra **Codice** e **Descrizione**. La scheda ha cinquanta posizioni numerate, da 01 a 50.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Codice** | Il numero del gruppo. Dopo il salvataggio non si cambia |
| **Descrizione** | Il nome, fino a 30 caratteri. Obbligatoria; viene scritta in maiuscolo |
| **Mis.** | La taglia come si stampa, per esempio 42 o XL. Fino a 10 caratteri |
| **Rifer.** | Un secondo nome della stessa taglia, breve e comodo da digitare |
| **Web** | La taglia come deve comparire sul sito |

## Come si fa

### Creare un gruppo

1. Premi **Aggiungi** e scrivi la **Descrizione**.
2. Compila **Mis.** dalla posizione 01 in poi, nell'ordine in cui vuoi vedere le taglie. Le posizioni che non servono restano vuote.
3. Premi **Salva**: compare *I dati sono stati correttamente salvati!* e la scheda è pronta per il gruppo successivo.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| Nessun messaggio, il cursore torna su un campo | Manca il **Codice** o la **Descrizione** | Compila il campo |
| *Non è possibile eliminare il record.* | Il gruppo è già usato | Lascialo in archivio |

## Note

!!! warning "Non riordinare le taglie di un gruppo già usato"

    Le giacenze sono legate alla posizione, non al testo. Se cambi la taglia di una posizione, la sua giacenza passa alla taglia nuova. Aggiungi le taglie mancanti in fondo.

## Vedi anche

- [Articoli](../archivi/articoli.md)
- [Tabelle di magazzino](../archivi/tabelle-magazzino.md)
