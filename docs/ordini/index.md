---
title: Ordini
description: "Ordini dei clienti, ordini ai fornitori, ordini ricorrenti e richieste d'offerta."
percorso: Ordini
---

# Ordini

Qui registri che cosa ti hanno chiesto i clienti e che cosa hai chiesto ai fornitori, prima che la merce si muova.

!!! info "In sintesi"

    - **Dove si trova:** menu Ordini.
    - **Quando si usa:** ogni volta che merce e documento arrivano dopo la richiesta.

---

## A cosa serve

Un ordine è una promessa: non scarica il magazzino e non va in contabilità. Serve a sapere quanta merce è già impegnata con i clienti, quanta è in arrivo dai fornitori, e a non riscrivere i dati quando emetti il documento.

## In che ordine si lavora

1. Il cliente ordina: registri l'[ordine cliente](ordini-clienti.md) e lo stampi per confermarlo.
2. Se la merce manca, [generi gli ordini ai fornitori](generazione-ordini.md) dagli ordini dei clienti, oppure scrivi un [ordine fornitore](ordini-fornitori.md) a mano. Per confrontare i prezzi puoi prima inviare una [richiesta d'offerta](richieste-offerta.md).
3. La merce arriva: la carichi da [Carico da ordini](../magazzino/carico-ordini.md).
4. Prepari la consegna con una [lista di prelievo](../vendite/liste-di-prelievo.md).
5. Emetti DDT o fattura dall'ordine, che risulta **evaso**, cioè consegnato.

Il percorso completo, con un esempio, è in [Dall'ordine alla fattura](../come-si-fa/dall-ordine-alla-fattura.md).

## Gli stati di un ordine

| Stato | Significato |
|---|---|
| **SALVATO** | Registrato ma non confermato: non impegna la merce. |
| **STAMPATO** | Confermato: la merce è impegnata per il cliente, o attesa dal fornitore. |
| **PARZ. EVASO**, **PARZ. RICEVUTO** | Una parte è già stata consegnata o ricevuta. |
| **EVASO**, **RICEVUTO** | Concluso. |
| **ANNULLATO** | Non vale più. |

## Le pagine

| Pagina | Che cosa ci fai |
|---|---|
| [Ordini clienti](ordini-clienti.md) | Registri gli ordini dei clienti, li evadi, li fatturi, li stampi e li scambi con altre sedi. |
| [Ordini fornitori](ordini-fornitori.md) | Registri gli ordini ai fornitori e controlli che cosa deve arrivare. |
| [Generazione ordini](generazione-ordini.md) | Fai nascere gli ordini dal fabbisogno o dalle vendite. |
| [Ordini ricorrenti](ordini-ricorrenti.md) | Ripeti ogni volta gli stessi ordini per un giro di consegne. |
| [Richieste d'offerta](richieste-offerta.md) | Chiedi i prezzi ai fornitori e trasformi la risposta in ordine. |
