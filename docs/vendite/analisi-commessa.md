---
title: Analisi Commessa
description: "Vedere tutti i documenti di una commessa con valore, totale e ricavo."
percorso: Vendite ▸ Analisi Commessa
pagina: AnalisiCommessaView.vue
---

# Analisi Commessa

Raccoglie in un elenco tutti i documenti legati a una commessa e dice quanto è stato fatturato e quanto resta di guadagno.

!!! info "In sintesi"

    - **Dove si trova:** Vendite ▸ Analisi Commessa.
    - **Quando si usa:** durante un lavoro, per vedere a che punto è, e alla fine, per capire se ha reso.

---

## A cosa serve

La commessa è un lavoro o un progetto a cui assegni i documenti. Se per il cantiere di BIANCHI SPA hai emesso due DDT e una fattura e ricevuto merce da un fornitore, qui li vedi insieme.

## Prima di cominciare

- La commessa nelle [Commesse](../archivi/commesse.md).
- I documenti con la commessa indicata nella testata.

## La schermata

![Analisi Commessa: la schermata](../assets/img/vendite/analisi-commessa.png)

In alto scegli la commessa; sotto c'è l'elenco dei documenti e in fondo i totali. I documenti in evidenza sono quelli contati nei totali, quelli annullati sono in grigio.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Codice**, **Descrizione**, **Data** | La commessa. |
| **Numero**, **Tipo Documento**, **Stato** | Il documento. |
| **Cod. Cli/For**, **Rag. Sociale** | Cliente o fornitore. |
| **Netto** | L'importo del documento senza IVA. |
| **Ricavo** | Il netto meno il costo della merce. Lo vede solo l'amministratore. |
| **Valore**, **Totale**, **Ricavo** in fondo | Il valore della commessa, la somma dei documenti e il guadagno. |

Una fattura che raccoglie DDT già in elenco non si somma, per non contare due volte la stessa merce.

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Modifica** | Apre il documento o il carico selezionato. |
| **Aggiorna** | Rilegge i documenti. |
| **Stampa per Documento** | Stampa le righe divise per documento. |
| **Stampa per Cat. Merc.** | Stampa le righe divise per categoria merceologica. |
| **Stampa solo Cat. Merc.** | Stampa solo i totali delle categorie. |
| **Esp. Excel** | Esporta l'elenco. |

## Come si fa

### Controllare una commessa

1. Apri **Vendite ▸ Analisi Commessa**.
2. Scrivi il **Codice** o cercalo con la lente: compaiono i documenti e i totali.

### Stampare la commessa

1. Premi una delle tre stampe.
2. In **Seleziona Periodo** indica **Dal** e **Al**.
3. Conferma: si apre il PDF.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Commessa non trovata.* | Il codice non esiste. | Cercala con la lente. |
| *Il documento è dell'esercizio &lt;anno&gt;: per aprirlo occorre entrare in quell'anno.* | Il documento è di un altro anno. | Cambia esercizio e riaprilo. |
| *La data iniziale è obbligatoria.* | Manca la data nella stampa. | Compilala. |
| *La data finale precede quella iniziale.* | Periodo rovesciato. | Correggi le date. |

## Note

Nessuna nota.

## Vedi anche

- [Commesse](../archivi/commesse.md)
- [Documento di vendita](documento.md)
- [Carico merci](../magazzino/carico-merci.md)
