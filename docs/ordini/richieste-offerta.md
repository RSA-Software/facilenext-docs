---
title: Richieste d'offerta
description: "Chiedere i prezzi ai fornitori e trasformare la richiesta in ordine."
percorso: Ordini ▸ Richieste Offerta
pagina: GestioneRichiesteOffertaView.vue
---

# Richieste d'offerta

Qui scrivi ai fornitori per chiedere prezzi e disponibilità e, quando accetti, trasformi la richiesta in ordine.

!!! info "In sintesi"

    - **Dove si trova:** Ordini ▸ Richieste Offerta.
    - **Quando si usa:** prima di ordinare, quando vuoi confrontare più fornitori.

---

## A cosa serve

La richiesta non ti impegna: non conta come merce in arrivo e non va in contabilità. Puoi mandare la stessa richiesta a più fornitori e trasformare in ordine solo quella che conviene.

## Prima di cominciare

- I [Fornitori](../archivi/fornitori.md) e gli [Articoli](../archivi/articoli.md).

## La schermata

![Richieste d'offerta: la schermata](../assets/img/ordini/richieste-offerta.png)

L'elenco **Richieste Offerta** è fatto come quello degli [ordini fornitori](ordini-fornitori.md). Il doppio clic apre la [scheda del documento](../vendite/documento.md).

## Campi e indicatori

### Elenco delle richieste

| Elemento | Descrizione |
|---|---|
| Stati | **TUTTE**, **SALVATE**, **STAMPATE**, **ANNULLATE**. |

### Campi per generare l'ordine

| Elemento | Descrizione |
|---|---|
| **Anno**, **Numero**, **Registro** di partenza | La richiesta da trasformare. Sotto compaiono fornitore, data, stato e totale. |
| **Anno**, **Numero**, **Registro** dell'ordine | L'ordine da creare. Numero zero vuol dire il primo libero. |
| **Deposito Doc. Nuovo** | Il deposito dell'ordine; in partenza quello della richiesta. |
| **Rimuovi la richiesta offerta** | Cancella la richiesta dopo aver creato l'ordine. |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Nuovo**, **Modifica**, **Duplica**, **Elimina** | Lavorano sulla richiesta. |
| **Stampa** | Stampa la richiesta. |
| **Email** | Invia al fornitore la richiesta già stampata. |
| **Genera Ordine** | Trasforma la richiesta in ordine a fornitore. |
| **Mod. Fornitore** | Apre la scheda del fornitore. |
| **Esp. Excel** | Esporta l'elenco. |

## Come si fa

### Chiedere un'offerta a più fornitori

1. Apri **Ordini ▸ Richieste Offerta ▸ Gestione Richieste Offerta** e premi **Nuovo**.
2. Indica il fornitore e gli articoli e salva.
3. Premi **Stampa** e poi **Email**.
4. Premi **Duplica** e nella copia cambia il fornitore.

### Genera Ordine a Fornitore

1. Seleziona la richiesta e premi **Genera Ordine**, oppure apri **Ordini ▸ Richieste Offerta ▸ Genera Ordine a Fornitore** e scrivi il numero.
2. Controlla che il fornitore mostrato sia quello giusto.
3. Lascia zero nel numero dell'ordine.
4. Premi **Genera Ordine** e conferma: il messaggio riporta il numero dell'ordine creato.
5. Apri l'ordine da [Ordini fornitori](ordini-fornitori.md), aggiorna i prezzi con quelli dell'offerta e stampalo.

!!! warning "Rimuovi la richiesta offerta"

    Con questa casella accesa la richiesta viene cancellata e non si recupera. Spenta, la richiesta resta in archivio.

### Stampa Riepilogo Richieste Offerta

1. Apri **Ordini ▸ Richieste Offerta ▸ Stampa Riepilogo**.
2. Indica **Da Data** e **A Data** e, se vuoi, fornitore, agente o altri filtri.
3. Premi **Stampa**: si apre il PDF.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Il documento non e' ancora stato stampato: non puo' essere inviato per email.* | La richiesta è solo salvata. | Stampala, poi inviala. |
| *Indicare il numero della richiesta offerta da trasformare.* | Manca il numero. | Scrivilo o cercalo con la lente. |
| *Il documento richiesto non esiste in archivio.* | Numero, anno o registro sbagliati. | Controllali. |
| *La richiesta verra' poi CANCELLATA dall'archivio.* | È accesa **Rimuovi la richiesta offerta**. | Annulla se vuoi conservarla. |
| *Non ci sono richieste offerta in archivio per l'anno &lt;anno&gt;: la stampa uscirebbe vuota.* | Nessuna richiesta nell'esercizio. | Controlla in quale esercizio lavori. |

## Note

Nessuna nota.

## Vedi anche

- [Ordini fornitori](ordini-fornitori.md)
- [Fornitori](../archivi/fornitori.md)
