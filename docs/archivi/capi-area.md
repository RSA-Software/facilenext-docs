---
title: Capi Area
description: "L'archivio dei capi area, che coordinano gli agenti e possono avere una provvigione propria."
percorso: Archivi ▸ Agenti - Capi Area ▸ Capi Area
pagina: CapiAreaView.vue
---

# Capi Area

Registra chi coordina gli agenti di vendita.

!!! info "In sintesi"

    - **Dove si trova:** Archivi ▸ Agenti - Capi Area ▸ Capi Area
    - **Quando si usa:** se la tua rete di vendita ha un livello sopra gli agenti

---

## A cosa serve

Ogni [agente](agenti.md) può essere collegato a un capo area, che riceve una provvigione propria sulle vendite dei suoi agenti. Se non hai capi area, questa schermata non ti serve.

## Prima di cominciare

*Nessun prerequisito.* Conviene inserire i capi area prima degli agenti, per poterli scegliere subito.

## La schermata

![Capi Area: la schermata](../assets/img/archivi/capi-area.png)

Un elenco con nome, indirizzo e recapiti. **Aggiungi** e **Modifica** aprono la finestra con i dati.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Codice** | Numero che identifica il capo area. Dopo il salvataggio non cambia. |
| **Cognome e Nome** | Obbligatorio, fino a 45 caratteri. |
| Indirizzo, **Codice Fiscale**, **Partita IVA**, **Email**, **Telefono** | I dati anagrafici. |
| **Calcola maturato al saldo** | La provvigione matura solo quando il documento è incassato per intero. |

## Come si fa

### Inserire un capo area e collegarlo a un agente

1. Premi **Aggiungi**, scrivi **Cognome e Nome** e premi **Salva**.
2. Apri la scheda dell'[agente](agenti.md).
3. Scegli il nome in **Capo Area** e premi **Salva**. Accanto al codice compare il nome del capo area.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *In archivio esiste già un record con lo stesso codice.* | Il codice è già usato. | Scrivine un altro. |
| *Non è possibile eliminare il record.* | Il capo area è collegato ad agenti o a provvigioni. | Lascialo in archivio, oppure togli prima il collegamento dagli agenti. |

## Note

Nessuna nota.

## Vedi anche

- [Agenti](agenti.md)
- [Provvigioni](../vendite/provvigioni.md)
