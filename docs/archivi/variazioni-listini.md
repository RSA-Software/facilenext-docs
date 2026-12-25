---
title: Variazioni Listini
description: "I prezzi cambiati in un periodo, con il valore di prima e quello nuovo."
percorso: Archivi ▸ Listini Vendita ▸ Variazioni Listini
pagina: VariazioniListiniView.vue
---

# Variazioni Listini

Elenca i prezzi di un listino modificati fra due date, dal più recente.

!!! info "In sintesi"

    - **Dove si trova:** Archivi ▸ Listini Vendita ▸ Variazioni Listini
    - **Quando si usa:** per controllare che cosa è cambiato, per esempio dopo un'importazione

---

## A cosa serve

Esempio: hai aggiornato i prezzi di un marchio e vuoi rivederli tutti con il margine di prima e di adesso, correggendo quelli sbagliati.

Per stampare l'elenco usa **Stampa Variazioni Listini**: vedi [Stampe Articoli](articoli-stampe.md).

## Prima di cominciare

- Un listino nella [Tabella Listini](tabella-listini.md).

## La schermata

![Variazioni Listini: la schermata](../assets/img/archivi/variazioni-listini.png)

All'apertura mostra le variazioni di oggi sul listino della ditta. In alto scegli listino e periodo; sotto ci sono le variazioni.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Listino**, **Dal**, **Al** | Che cosa cercare. |
| **Mostra sconti** | Mostra o nasconde le colonne dei sette sconti e del netto. |
| **Data**, **Decorrenza** | Quando il prezzo è stato cambiato e da quando vale. |
| Prezzo e **%Sco-1** … **%Sco-7** | Si possono correggere. |
| **Prezzo Netto**, **Vecchio Prezzo Netto**, **Diff. €** | Il netto di adesso, quello di prima e la differenza: verde se è salito, rossa se è sceso. |
| **%Mar.**, **%Ric.** | Margine e ricarico di adesso; accanto, quelli di prima. |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Cerca** ++f2++ | Legge le variazioni del periodo. |

## Come si fa

### Controllare e correggere le variazioni

1. Scegli **Listino**, **Dal** e **Al**.
2. Premi **Cerca**.
3. Clicca due volte il prezzo sbagliato, correggilo e premi ++enter++: margine e differenza si aggiornano.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Indichi il listino.* | Manca il listino. | Sceglilo. |
| *La data iniziale deve precedere la data finale.* | Le date sono invertite. | Correggile. |
| *Nessuna riga di listino è stata variata nel periodo indicato.* | Nessun prezzo è cambiato. | Allarga le date. |
| *Sono state selezionate troppe variazioni di listino. Estratte le ultime &lt;numero&gt; di &lt;numero&gt;.* | Su più giorni il limite è 5000. | Restringi il periodo. |
| *Il suo profilo non ha il permesso di modificare i listini: la griglia è in sola lettura.* | Ti manca il permesso. | Chiedi all'amministratore. |

## Note

- Le correzioni si registrano subito.
- Di ogni articolo vedi solo l'ultima variazione. Le variazioni con decorrenza futura non compaiono finché non le applichi con [Apporta Variazioni](apporta-variazioni.md).

## Vedi anche

- [Apporta Variazioni](apporta-variazioni.md)
- [Cancella Variazioni Listini](cancella-variazioni.md)
