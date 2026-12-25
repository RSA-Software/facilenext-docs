---
title: Tabella Listini
description: "L'elenco dei listini di vendita e d'acquisto: codice e nome."
percorso: Archivi ▸ Listini Vendita ▸ Tabella Listini
pagina: ListiniVenditaView.vue
---

# Tabella Listini

Qui crei i listini. I prezzi si scrivono poi in [Gestione Listini](listini-vendita.md).

!!! info "In sintesi"

    - **Dove si trova:** Archivi ▸ Listini Vendita ▸ Tabella Listini
    - **Quando si usa:** nella prima configurazione e quando ti serve un listino nuovo

---

## A cosa serve

Ogni listino ha un codice e un nome, per esempio 1 *PUBBLICO* e 2 *RIVENDITORI*. Molte schermate affiancano i listini 1, 2 e 3: usa questi numeri per i più importanti.

## Prima di cominciare

*Nessun prerequisito.*

## La schermata

![Tabella Listini: la schermata](../assets/img/archivi/tabella-listini.png)

L'elenco mostra la **Descrizione** dei listini. La scheda si apre in una finestra.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Codice** | Il numero del listino. Obbligatorio, non si cambia dopo il salvataggio. |
| **Descrizione** | Il nome. Obbligatoria. |
| **%Ric. Spese** | La percentuale di spese da aggiungere al costo nel calcolo del ricarico. |

### Listini Fornitori

I listini d'acquisto hanno la stessa scheda, con **Codice** e **Descrizione**. Li trovi con la lente nella scheda di [clienti](clienti.md) e [fornitori](fornitori.md) e lì puoi crearne di nuovi. I prezzi che ti fa ogni fornitore stanno invece in [Listini Fornitori](listini-fornitori.md).

### Stampa Tabella

La voce **Archivi ▸ Listini Vendita ▸ Stampa Tabella** stampa codici e nomi dei listini.

| Elemento | Descrizione |
|---|---|
| **Dal listino**, **Al listino** | Il primo e l'ultimo da stampare. Partono dagli estremi della tabella. |
| **Descrizione** | Accetta `*` e `?`. **TUTTI** non filtra. |
| **Ordinamento** | **Codice** o **Alfabetico**. |

## Pulsanti e comandi

I comandi dell'elenco sono descritti in [Finestra di lavoro](../introduzione/finestra-di-lavoro.md).

| Comando | Effetto |
|---|---|
| **Salva** ++f2++ | Registra il listino. |
| **Stampa** ++f2++ | In **Stampa Tabella**, crea il PDF. |

## Come si fa

### Creare un listino

1. Premi **Aggiungi**.
2. Scrivi **Codice** e **Descrizione**.
3. Premi **Salva**: il listino si può scegliere nella scheda dei clienti.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Il codice finale precede quello iniziale.* | In stampa i codici sono invertiti o vuoti. | Correggili. |
| *Non ci sono listini di vendita da stampare.* | La tabella è vuota. | Crea un listino. |

## Note

Un listino nuovo è vuoto: riempilo con [Copia Listini](copia-listini.md) o [Varia Listini](varia-listini.md).

## Vedi anche

- [Gestione Listini](listini-vendita.md)
- [Clienti](clienti.md)
