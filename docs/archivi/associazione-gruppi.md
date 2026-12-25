---
title: Associazione Gruppi
description: "Agente, trasportatore, pagamento e giri diversi per lo stesso cliente, secondo il gruppo di articoli."
percorso: Archivi ▸ Clienti ▸ Associazione Gruppi
pagina: AssociazioneGruppi.vue
---

# Associazione Gruppi

Assegna a un cliente un agente, un trasportatore o un pagamento diverso secondo il gruppo di articoli che compra.

!!! info "In sintesi"

    - **Dove si trova:** Archivi ▸ Clienti ▸ Associazione Gruppi
    - **Quando si usa:** quando lo stesso cliente è seguito da persone diverse per merci diverse

---

## A cosa serve

La scheda del cliente ha un solo agente, un solo trasportatore e un solo pagamento. Qui scrivi le eccezioni: «per questo cliente, su questa merce, vale invece quest'altro».

Esempio: ROSSI SRL compra i surgelati da un agente, con consegna refrigerata, e il secco da un altro. Registri due associazioni, una per gruppo di articoli.

## Prima di cominciare

- Il [cliente](clienti.md) e, se serve, le sue destinazioni.
- I gruppi di articoli, in [Tabelle di magazzino](tabelle-magazzino.md).
- Gli [agenti](agenti.md), i [pagamenti](pagamenti.md) e, se li usi, i [giri](giri-agenti.md).

## La schermata

![Associazione Gruppi: la schermata](../assets/img/archivi/associazione-gruppi.png)

In alto indichi a chi e a che cosa si riferisce la regola, sotto i **Dati Associati**. In fondo ci sono le associazioni già registrate per il cliente: clicca una riga per caricarla.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Cliente** | Obbligatorio. |
| **Destinazione** | Solo se la regola vale per un indirizzo di consegna. L'indirizzo e la città si vedono accanto. |
| **Gruppo** | Il gruppo di articoli. Obbligatorio. |
| **Agente**, **Trasportatore**, **Pagamento** | Quelli che valgono al posto di quelli del cliente. |
| **Giro Agente** (tre) e **Sequenza** | I giri in cui il cliente viene visitato e la sua posizione nel giro. |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Salva** (++f2++) | Registra l'associazione. |
| **Elimina** (++f6++) | Cancella l'associazione caricata, dopo una conferma. |

## Come si fa

### Dare un agente diverso per un gruppo di articoli

1. Scegli il **Cliente**.
2. Scegli il **Gruppo**.
3. Indica **Agente** e gli altri dati che cambiano.
4. Premi **Salva**. L'associazione compare nell'elenco in fondo.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Indicare il cliente.* | Manca il cliente. | Sceglilo con la lente. |
| *Indicare il gruppo.* | Manca il gruppo. | Sceglilo con la lente. |
| *La destinazione non appartiene al cliente indicato.* | La destinazione è di un altro cliente. | Sceglila dall'elenco del cliente. |
| *Eliminare l'associazione del gruppo &lt;gruppo&gt;?* | Hai premuto **Elimina**. | Conferma se la regola non serve più. |

## Note

La scheda del cliente non cambia: le associazioni si sommano ai suoi dati.

## Vedi anche

- [Gestione Clienti](clienti.md)
- [Giri agenti](giri-agenti.md)
