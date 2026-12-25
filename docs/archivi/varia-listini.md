---
title: Variazione Listini di Vendita
description: "Cambiare in blocco i prezzi di un listino, in percentuale o in valore."
percorso: Archivi ▸ Listini Vendita ▸ Varia Listini
pagina: VariazioneListiniView.vue
---

# Variazione Listini di Vendita

Ricalcola i prezzi di un listino partendo dal prezzo attuale, dal costo o da un altro listino.

!!! info "In sintesi"

    - **Dove si trova:** Archivi ▸ Listini Vendita ▸ Varia Listini
    - **Quando si usa:** per aumentare o ribassare molti prezzi insieme

---

## A cosa serve

Serve per gli aumenti generali e per costruire un listino da un altro.

Esempio: il listino rivenditori deve stare al 10% sotto quello al pubblico. Scegli il listino 2, variazione -10, **PERCENTUALE**, riferimento **1° LISTINO (NETTO)**.

## Prima di cominciare

- Il listino da variare nella [Tabella Listini](tabella-listini.md).
- Il permesso di modificare i listini.

## La schermata

![Variazione Listini di Vendita: la schermata](../assets/img/archivi/varia-listini.png)

In alto i filtri sugli articoli e la variazione; sotto, l'anteprima, che mostra al massimo 2000 articoli.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| Filtri | Codice, gruppo, sottogruppo e classificazione. Senza filtri si prendono tutti gli articoli. |
| **Listino** | Quello da cambiare. Obbligatorio. |
| **Variazione** | Quanto aumentare. Con il segno meno, quanto ribassare. |
| **Tipo** | **PERCENTUALE** o **VALORE**, cioè in euro. |
| **Riferimento** | Il prezzo da cui partire: **PREZZO ATTUALE**, **ULTIMO PREZZO D'ACQUISTO**, **PREZZO MEDIO D'ACQUISTO** o uno dei primi tre listini, al netto degli sconti. |
| **Arrotondamento** | Da **NESSUNO (4 DECIMALI)** a **EURO**. Parte da **CENTESIMI**. |
| **Conferma manuale** | Applica solo le righe scelte in anteprima. |
| **Listino** (in anteprima) | **Esistente**, o **Da creare** se l'articolo non ha ancora un prezzo su quel listino. |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Anteprima** | Mostra i prezzi che risulterebbero, senza scrivere niente. |
| **Applica** | Scrive i nuovi prezzi. |
| **Azzera** | Svuota i criteri. |

## Come si fa

### Aumentare i prezzi del 5%

1. Scegli il **Listino** e i filtri.
2. In **Variazione** scrivi 5 e scegli **PERCENTUALE** e **PREZZO ATTUALE**.
3. Premi **Anteprima** e confronta **Prezzo attuale** e **Nuovo prezzo**.
4. Se vuoi cambiarne solo alcuni, accendi **Conferma manuale** e seleziona le righe.
5. Premi **Applica** e conferma: un messaggio dice quanti prezzi sono cambiati.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Indichi il listino da variare.* | Manca il listino. | Sceglilo. |
| *Indichi la variazione da applicare.* | La variazione è zero. | Scrivila. |
| *Con la conferma manuale bisogna prima guardare l'anteprima e scegliere le righe.* | Hai premuto **Applica** senza anteprima. | Premi **Anteprima**. |
| *Non è stata scelta nessuna riga in anteprima.* | Nessuna riga selezionata. | Selezionale. |
| *Non è stata guardata nessuna anteprima: verranno scritti tutti gli articoli che soddisfano il filtro.* | Fa parte della domanda di conferma. | **Annulla** se vuoi prima controllare. |
| *Il filtro seleziona &lt;numero&gt; articoli: l'anteprima ne mostra i primi &lt;numero&gt;. L'applicazione senza conferma manuale li scriverebbe comunque tutti.* | Gli articoli sono più di quelli che l'elenco può mostrare. | Restringi i filtri se vuoi vederli tutti. |
| *Verranno scritti &lt;numero&gt; articoli.* | Fa parte della domanda di conferma. | Controlla che il numero sia quello atteso. |
| *Il suo profilo non ha il permesso di modificare i listini.* | Ti manca il permesso. | Chiedi all'amministratore. |

## Note

!!! warning "La variazione non si annulla"

    Per tornare indietro serve una variazione contraria, con risultati arrotondati diversi. Se il listino è importante, fanne prima una copia con [Copia Listini](copia-listini.md).

- Senza **Conferma manuale** si scrivono tutti gli articoli del filtro, anche oltre i 2000 mostrati.
- Se cambi un criterio l'anteprima si svuota: rifalla per controllare i nuovi prezzi.

## Vedi anche

- [Gestione Listini](listini-vendita.md)
- [Varia Sconti](varia-sconti.md)
