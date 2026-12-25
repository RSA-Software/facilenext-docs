---
title: Liste di prelievo
description: "Stampare l'elenco della merce da prendere in magazzino per i documenti da consegnare."
percorso: Vendite ▸ Liste di Prelievo
pagina: ListePrelievoView.vue
---

# Liste di prelievo

Stampa l'elenco della merce da prendere dagli scaffali per preparare fatture, ordini e DDT.

!!! info "In sintesi"

    - **Dove si trova:** Vendite ▸ Liste di Prelievo.
    - **Quando si usa:** prima di preparare le consegne della giornata.

---

## A cosa serve

Il magazziniere riceve un foglio solo con gli articoli di tutti i documenti scelti, in ordine di articolo, scadenza e lotto: passa una volta per scaffale invece di seguire un ordine alla volta. Entrano solo le quantità non ancora evase, cioè non ancora consegnate.

## Prima di cominciare

Documenti già registrati: [ordini](../ordini/ordini-clienti.md), DDT o fatture.

## La schermata

![Liste di prelievo: la schermata](../assets/img/vendite/liste-di-prelievo.png)

La schermata si intitola **Stampa Liste Prelievo**. In alto ci sono i filtri, sotto i documenti con la spunta. I documenti annullati sono più chiari.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Cliente** | Restringe a un cliente. |
| **Data Iniziale**, **Data Finale** | Il periodo; in partenza è oggi. |
| **Tipo Doc.** | **TUTTI**, **FATTURE**, **ORDINI**, **DDT**. |
| **Ubicazione** | La zona del magazzino da stampare. Vale solo per la stampa, non cambia l'elenco. Accetta l'asterisco e il punto interrogativo al posto dei caratteri che non conosci. |

L'elenco si aggiorna appena cambi un filtro.

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Stampa** | Stampa la lista dei documenti spuntati. |
| **Filtra** | Rilegge l'elenco. |
| **Sel. Tutti**, **Desel. Tutti** | Mettono e tolgono tutte le spunte. |
| **Mod. Cliente** | Apre la scheda del cliente. |
| **Esp. Excel** | Esporta l'elenco. |

## Come si fa

### Stampare la lista

1. Indica il periodo e il **Tipo Doc.**
2. Spunta i documenti da preparare; anche il doppio clic mette e toglie la spunta.
3. Se il magazzino è diviso in zone, scrivi l'**Ubicazione**.
4. Premi **Stampa**: si apre il PDF.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Nessun documento è spuntato: la stampa comprenderà tutte le righe non ancora evase dell'esercizio. Procedere?* | Non hai spuntato niente. | **Stampa tutto** solo se vuoi davvero tutto l'anno; altrimenti **Annulla**. |
| *Impossibile trovare il cliente in archivio!* | Il cliente del documento non esiste più. | Controlla i [Clienti](../archivi/clienti.md). |

## Note

La stampa non cambia i documenti: restano da evadere.

## Vedi anche

- [Ordini clienti](../ordini/ordini-clienti.md)
- [Gestione documenti](gestione-documenti.md)
- [Stampe vendite](stampe-vendite.md)
