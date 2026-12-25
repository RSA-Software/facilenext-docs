---
title: Letture Inventario
description: "Registrazione, correzione ed eliminazione delle quantità contate durante l'inventario."
percorso: Inventario ▸ Letture Inventario
pagina: LettureInventario.vue
---

# Letture Inventario

Elenca le quantità contate e permette di inserirne di nuove, una dopo l'altra.

!!! info "In sintesi"

    - **Dove si trova:** menu **Inventario** ▸ **Letture Inventario**
    - **Quando si usa:** mentre conti la merce, o per correggere un conteggio

---

## A cosa serve

Una lettura dice quanti pezzi di un articolo hai contato in un deposito. Le letture dello stesso articolo si sommano: se ne trovi 10 sullo scaffale e 24 nel retro, registri due letture e l'inventario ne considera 34.

Registrare una lettura non cambia l'esistenza: succede solo con la [chiusura](chiusura.md).

## Prima di cominciare

- Se restano letture di un inventario già chiuso, eliminale con [Azzeramenti](azzeramenti.md).

## La schermata

![Letture Inventario: la schermata](../assets/img/inventario/letture.png)

L'elenco mostra le letture, con il loro numero e la **Quantità** totale in fondo. La scheda resta aperta per inserire più articoli di seguito: mostra l'ultima lettura registrata e quante ne hai fatte nella sessione.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Deposito**, **Sezione** | Dove stai contando. Restano compilati da una lettura all'altra. |
| **Articolo** | Il codice o il codice a barre. |
| **Quantità** | I pezzi contati, senza decimali. |
| **Matricola** | Solo per gli articoli a matricola: una lettura per ogni pezzo, con quantità 1. |
| **Data**, **Ora** | Quando hai contato. |
| **Ultimo Inventario** | La data dell'inventario precedente per quell'articolo. |

I filtri dell'elenco sono **Deposito**, **Sezione**, **Articolo**, **Dal** e **Al**.

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Nuova** | Apre **Nuova Lettura Inventario**. |
| **Modifica**, **Elimina** | Correggono o tolgono la lettura scelta. |
| **Salva** (++f2++) | Registra la lettura. |

## Come si fa

### Registrare le quantità contate

1. Premi **Nuova**.
2. Scegli **Deposito** e **Sezione**.
3. Leggi il codice a barre o scrivi il codice in **Articolo**.
4. Premi ++enter++: il cursore passa alla quantità.
5. Scrivi la **Quantità**.
6. Premi ++enter++: la lettura si salva e la scheda è pronta per l'articolo successivo.
7. Alla fine premi **Chiudi**: le letture compaiono nell'elenco.

### Correggere una lettura

1. Filtra l'elenco per **Articolo**.
2. Clicca la lettura e premi **Modifica**.
3. Cambia la quantità.
4. Premi **Salva**: l'elenco mostra il nuovo valore.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Selezionare una lettura nella griglia.* | Non hai scelto una riga. | Cliccane una. |
| *Codice Articolo non trovato in archivio !* | Il codice non esiste. | Controllalo o inserisci l'[articolo](../archivi/articoli.md). |
| *E' obbligatorio indicare la matricola!* | L'articolo è a matricola. | Indicala. |
| *La quantità indicata deve essere obbligatoriamente pari a uno!* | Con una matricola la quantità è sempre 1. | Fai una lettura per matricola. |
| *Nessuna matricola attiva per l'articolo.* | In archivio non ci sono matricole di quell'articolo. | Scrivi la matricola a mano o controlla l'articolo. |
| *Registrare la lettura con quantità zero?* | Quantità a zero. | Premi **Registra** se l'articolo è finito davvero, altrimenti **No**. |
| *Eliminare la lettura n. &lt;numero&gt;* | Hai premuto **Elimina**. | Conferma o annulla. |

## Note

- Registrare zero è utile: dice che hai controllato l'articolo e non ce n'è più. Un articolo senza letture, invece, alla chiusura mantiene la sua esistenza.

## Vedi anche

- [Acquisizione ed Esportazione](acquisizione.md)
- [Stampe Letture e Articoli](stampe.md)
- [Chiusura Inventario](chiusura.md)
