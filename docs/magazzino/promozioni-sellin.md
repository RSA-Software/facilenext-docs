---
title: Promozioni Sellin
description: "Condizioni di acquisto in promozione concordate con i fornitori: periodo, articoli, prezzi e sconti."
percorso: Magazzino ▸ Promozioni Sellin (Acquisto)
pagina: PromozioniSellInView.vue
---

# Promozioni Sellin

Registra le condizioni speciali di acquisto concordate con un fornitore per un periodo.

!!! info "In sintesi"

    - **Dove si trova:** menu **Magazzino** ▸ **Promozioni Sellin (Acquisto)**
    - **Quando si usa:** quando un fornitore ti propone un'offerta a tempo

---

## A cosa serve

«Sell-in» è ciò che compri dal fornitore, «sell-out» ciò che vendi al cliente. Qui registri il primo: per esempio, dal 1° al 15 marzo BIANCHI SPA ti cede venti articoli con uno sconto in più. Le offerte ai tuoi clienti stanno in [Promozioni Sellout](../vendite/promozioni-sellout.md).

## Prima di cominciare

- Il [fornitore](../archivi/fornitori.md) e gli [articoli](../archivi/articoli.md) devono esistere.

## La schermata

![Promozioni Sellin: la schermata](../assets/img/magazzino/promozioni-sellin.png)

L'elenco mostra le promozioni con periodo e numero di articoli. La scheda ha in alto i dati della promozione e sotto la tabella degli articoli.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Registro** | La serie di numerazione. Si sceglie solo su una promozione nuova. |
| **Codice**, **Descrizione** | Il numero, assegnato dal programma, e il nome. |
| **Dal**, **Al** | Il periodo in cui vale l'offerta. |
| **Inizio Cessione**, **Fine Cessione** | Il periodo in cui il fornitore consegna a queste condizioni. |
| **Fornitore** | Chi fa l'offerta. |
| **Prezzo** | Il prezzo dell'articolo. |
| **Sc. 1** … **Sc. 7** | Sconti in cascata. |
| **Sc. Merce** | La merce in omaggio. Non entra nel netto. |
| **Sc. Valore** | Uno sconto in euro. |
| **Netto** | Il prezzo dopo gli sconti, calcolato dal programma. |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Elenco** | Torna alle promozioni. |
| **Salva** | Salva i dati della promozione. |
| **Aggiungi Articolo** | Aggiunge una riga. |
| **Stampa** | Stampa la promozione. Dall'elenco apre prima la scheda. |

## Come si fa

### Inserire una promozione

1. Premi **Nuova**.
2. Compila **Descrizione**, **Fornitore**, **Dal** e **Al**.
3. Se serve, indica **Inizio Cessione** e **Fine Cessione**.
4. Premi **Salva**.
5. Premi **Aggiungi Articolo** e scegli l'articolo.
6. Scrivi prezzo e sconti: la riga si salva da sola e la colonna **Netto** si aggiorna.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Indicare la descrizione della promozione.* | Manca la descrizione. | Compilala. |
| *Indicare il fornitore.* | Manca il fornitore. | Sceglilo. |
| *La data finale deve essere maggiore o uguale a quella iniziale.* | Periodo invertito. | Correggi **Dal** e **Al**. |
| *La fine cessione deve essere maggiore o uguale all’inizio.* | Periodo di cessione invertito. | Correggilo. |
| *Vuoi togliere l'articolo &lt;codice&gt; dalla promozione?* | Stai eliminando una riga. | Conferma o annulla. |

## Note

- Le righe degli articoli si salvano appena le cambi. Date e fornitore, invece, arrivano sugli articoli quando premi **Salva**.

## Vedi anche

- [Promozioni Sellout](../vendite/promozioni-sellout.md)
- [Listini fornitori](../archivi/listini-fornitori.md)
