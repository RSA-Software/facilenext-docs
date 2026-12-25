---
title: Calcolo Scorta Ottimale
description: "Regole per calcolare scorta minima e massima dalle vendite."
percorso: Archivi ▸ Articoli ▸ Calcolo Scorta Ottimale
pagina: CalcoloScortaOttimale.vue
---

# Calcolo Scorta Ottimale

Calcola scorta minima e massima degli articoli dal venduto, secondo regole che imposti tu.

!!! info "In sintesi"

    - **Dove si trova:** Archivi ▸ Articoli ▸ Calcolo Scorta Ottimale
    - **Quando si usa:** per aggiornare le scorte in base a quanto hai venduto davvero

---

## A cosa serve

La scorta minima dice quando riordinare. Fissarla a mano su migliaia di articoli è impossibile: qui decidi una regola e il programma la applica.

Esempio: per il reparto bevande guardi gli ultimi 60 giorni di vendite e vuoi merce per 10 giorni. Se vendi in media 6 pezzi al giorno, la scorta va intorno ai 60 pezzi.

## Prima di cominciare

- Vendite già registrate nel periodo da considerare.
- I [depositi](depositi.md), se vuoi regole diverse per ciascuno.

## La schermata

![Calcolo Scorta Ottimale: la schermata](../assets/img/archivi/articoli-scorta-ottimale.png)

L'elenco mostra le regole con **Ordine**, **Descrizione**, **Filtri**, **Storico**, **Copertura**, **L.S.** (livello di servizio) e **Stato**. Sotto compare l'esito dell'ultima simulazione o dell'ultimo ricalcolo.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Ordine** | La posizione in cui si applica la regola. |
| **Descrizione** | Obbligatoria. |
| **Deposito** | Vuoto vale per tutti. |
| **Disabilitata** | La regola resta in elenco ma non si applica. |
| Quali articoli | I filtri: articolo, aliquota, categoria, reparto, marchio, stagione, fornitore, gruppo mix, gruppo e sottogruppo. |
| **Giorni di storico** | Quanti giorni di vendite guardare. |
| **Giorni di copertura** | Per quanti giorni deve bastare la scorta. |
| **Livello di servizio %** | La probabilità di non restare senza merce. Più è alta, più scorta si tiene. |
| **Arrotondamento** | **Unita intere** o **Tre decimali**. |
| **Quantità minima** | La scorta non scende sotto questo valore. |
| **Peso vendite in promo %** | Quanto contano le vendite fatte in promozione. |
| Articoli recenti | Per quelli movimentati da meno di un certo numero di giorni la scorta è esistenza più venduto, oppure la quantità che indichi se non hanno venduto niente. |
| **Quantità minima solo se ci sono vendite** | Non applica il minimo agli articoli fermi. |
| **Escludi promozioni in corso** | Salta gli articoli in promozione. |
| **Calcola anche i non più ordinabili** | Di norma sono esclusi. |
| **Scorta 0 se fuori assortimento nel deposito** | Azzera la scorta dove l'articolo non si tiene. |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Nuova** | Crea una regola. |
| **Modifica** | Apre la regola selezionata. Vale anche il doppio clic. |
| **Elimina** | Cancella la regola. |
| **Simula** | Mostra le scorte che risulterebbero, senza scrivere niente. |
| **Ricalcola** | Applica tutte le regole attive. |
| **Ricalcola regola** | Applica solo la regola selezionata. |

## Come si fa

### Creare e provare una regola

1. Premi **Nuova**.
2. Scrivi la **Descrizione** e scegli gli articoli.
3. Compila **Giorni di storico** e **Giorni di copertura**.
4. Premi **Salva** ++f2++.
5. Premi **Simula** e confronta le nuove scorte con quelle attuali, scritte fra parentesi.
6. Premi **Ricalcola regola** e conferma: il piede dice quante scorte sono state aggiornate.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Nessuna regola impostata: usa «Nuova».* | L'elenco è vuoto. | Crea la prima regola. |
| *E' necessario selezionare una regola!* | Nessuna riga selezionata. | Clicca una regola. |
| *La regola e' disabilitata.* | Hai provato ad applicarla da sola. | Spegni **Disabilitata**. |
| *Indicare la descrizione della regola.* | Manca la descrizione. | Scrivila. |
| *Eliminare la regola "&lt;descrizione&gt;"?* | Hai premuto **Elimina**. | Conferma. |
| *Il ricalcolo riscrive scorta minima e massima degli articoli di questa regola. Procedere?* | Stai per applicare la regola. | Conferma se la simulazione ti convince. |
| *Il ricalcolo riscrive scorta minima e massima di tutti gli articoli delle regole attive. Procedere?* | Stai per applicare tutte le regole. | Conferma. |
| *La regola prende gli articoli da un file Excel: dal web non si puo' eseguire.* | La regola usa un elenco che qui non si può leggere. | Crea una regola con i filtri. |

## Note

!!! warning "Le scorte scritte a mano vengono sostituite"

    Il ricalcolo riscrive scorta minima e massima. Fai sempre prima una simulazione.

L'esito mostra al massimo 1000 righe; il ricalcolo le scrive comunque tutte.

## Vedi anche

- [Distribuzione scorte e riordino](articoli-distribuzione-riordino.md)
- [Generazione ordini](../ordini/generazione-ordini.md)
