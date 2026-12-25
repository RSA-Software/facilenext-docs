---
title: Apporta Variazioni
description: "Rendere effettivi i prezzi registrati con una decorrenza futura."
percorso: Archivi ▸ Listini Vendita ▸ Apporta Variazioni
pagina: ApportaVariazioniView.vue
---

# Apporta Variazioni

Trasferisce sui listini le variazioni in attesa fino alla data indicata.

!!! info "In sintesi"

    - **Dove si trova:** Archivi ▸ Listini Vendita ▸ Apporta Variazioni
    - **Quando si usa:** il giorno in cui entrano in vigore i nuovi prezzi

---

## A cosa serve

Puoi preparare i prezzi in anticipo scrivendo una decorrenza futura: restano in attesa e i listini non cambiano. Quando arriva il giorno, li applichi da qui.

Esempio: il fornitore annuncia l'aumento dal primo del mese. Prepari i prezzi una settimana prima e il primo del mese li apporti.

## Prima di cominciare

- Variazioni in attesa: nascono da [Prezzi dell'articolo](articolo-prezzi.md), [Gestione Listini](listini-vendita.md) o [Importazione Listino](importazione-listino.md).
- Il permesso di modificare i listini.

## La schermata

![Apporta Variazioni: la schermata](../assets/img/archivi/apporta-variazioni.png)

La **Data**, un messaggio con il numero di variazioni in attesa e il riquadro **Variazioni non apportate**.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Data** | Si applicano le variazioni con decorrenza fino a questo giorno. Parte da oggi. |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Apporta variazioni** | Scrive i nuovi prezzi sui listini. |

## Come si fa

### Applicare i prezzi in attesa

1. Controlla la **Data** e quante variazioni sono in attesa.
2. Premi **Apporta variazioni**.
3. Premi **Apporta**: un messaggio dice quante sono state applicate.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Nessuna variazione di listino in attesa a questa data.* | Non c'è niente da applicare. | Controlla la data. |
| *Confermi la variazione dei Listini?* | Stai per cambiare i prezzi. | Conferma. |
| *&lt;numero&gt; variazioni apportate, &lt;numero&gt; non sono state apportate.* | Alcune sono state rifiutate. | Leggi il motivo in **Variazioni non apportate**. |

## Note

!!! warning "L'operazione non si annulla"

    I prezzi precedenti vengono sostituiti.

- Se l'articolo non aveva ancora un prezzo su quel listino, viene creato.
- Gli articoli cambiati si segnano da inviare a [casse](../casse/casse.md) e [bilance](../casse/bilance.md).

## Vedi anche

- [Variazioni Listini](variazioni-listini.md)
- [Cancella Variazioni Listini](cancella-variazioni.md)
