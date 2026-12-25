---
title: Ordini ricorrenti
description: "Preparare gli ordini che si ripetono uguali e generarli per tutto un giro di consegne."
percorso: Ordini ▸ Ordini Ricorrenti
pagina: GestioneOrdiniRicorrentiView.vue
---

# Ordini ricorrenti

Qui prepari una volta sola gli ordini che si ripetono uguali e li fai nascere tutti insieme a ogni giro.

!!! info "In sintesi"

    - **Dove si trova:** Ordini ▸ Ordini Ricorrenti ▸ Gestione Ordini Ricorrenti, Genera Ordini Giro.
    - **Quando si usa:** quando gli stessi clienti ricevono la stessa merce a scadenze fisse.

---

## A cosa serve

L'ordine ricorrente è un modello. Se ogni martedì consegni la stessa merce a venti clienti, prepari venti modelli con lo stesso giro e ogni settimana generi i venti ordini con un comando.

## Prima di cominciare

- I [Clienti](../archivi/clienti.md) e gli [Articoli](../archivi/articoli.md).
- I giri degli agenti, che raccolgono i clienti serviti insieme.

## La schermata

![Ordini ricorrenti: la schermata](../assets/img/ordini/ordini-ricorrenti.png)

L'elenco è fatto come quello degli [ordini clienti](ordini-clienti.md), con in più la colonna **Giro Agente**.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Giro Agente** | Il giro a cui appartiene il modello. Si indica nella [scheda del documento](../vendite/documento.md). |
| **Data Ordini** | In **Genera Ordini Giro**, la data che avranno gli ordini nuovi. |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Nuovo**, **Modifica**, **Duplica**, **Stampa**, **Elimina** | Lavorano sul modello. |
| **Genera Ordini Giro** | Apre la generazione degli ordini. |
| **Mod. Cliente** | Apre la scheda del cliente. |
| **Esp. Excel** | Esporta l'elenco. |

## Come si fa

### Preparare un modello

1. Apri **Ordini ▸ Ordini Ricorrenti ▸ Gestione Ordini Ricorrenti** e premi **Nuovo**.
2. Indica il cliente, il giro e gli articoli con le quantità abituali.
3. Salva: il modello compare in elenco.

### Genera Ordini Giro

1. Apri **Ordini ▸ Ordini Ricorrenti ▸ Genera Ordini Giro**.
2. Indica **Data Ordini** e **Giro Agente**: compaiono i modelli del giro.
3. Premi **Genera Ordini** e conferma: il messaggio finale elenca gli ordini creati.

Gli ordini nascono già stampati, quindi la merce è subito impegnata. Li trovi in [Ordini clienti](ordini-clienti.md); i modelli restano per la volta dopo.

!!! warning "Ogni conferma crea ordini nuovi"

    Se ripeti la generazione con la stessa data, gli ordini si raddoppiano.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Indicare il giro agente.* | Manca il giro. | Sceglilo. |
| *Questo giro non ha ordini ricorrenti nell’esercizio &lt;anno&gt;.* | Nessun modello per quel giro. | Controlla il giro sui modelli. |
| *La data degli ordini non puo' essere nel passato.* | La data è già passata. | Indica oggi o un giorno successivo. |
| *La data degli ordini deve essere dentro l'esercizio &lt;anno&gt;.* | La data è di un altro anno. | Entra nell'esercizio giusto. |
| *Nessun ordine generato.* | Nessun modello è stato elaborato. | Controlla i modelli del giro. |

## Note

I modelli valgono per l'esercizio in cui li hai creati.

## Vedi anche

- [Ordini clienti](ordini-clienti.md)
- [Liste di prelievo](../vendite/liste-di-prelievo.md)
