---
title: Stampa Riepilogo Carichi
description: "Elenco stampato dei carichi di un periodo, per data di registrazione, di documento o di fattura."
percorso: Magazzino ▸ Stampa Riepilogo Carichi
pagina: StampaRiepilogoCarichiView.vue
---

# Stampa Riepilogo Carichi

Stampa l'elenco dei carichi merci registrati in un periodo.

!!! info "In sintesi"

    - **Dove si trova:** menu **Magazzino** ▸ **Stampa Riepilogo Carichi**
    - **Quando si usa:** per controllare a fine mese le consegne ricevute

---

## A cosa serve

Riunisce in una stampa i [carichi merci](carico-merci.md) del periodo, di tutti i fornitori o di uno solo. Puoi restringere anche per data del DDT e per data della fattura: per esempio, i carichi registrati a marzo con fattura di aprile.

## La schermata

![Stampa Riepilogo Carichi: la schermata](../assets/img/magazzino/riepilogo-carichi.png)

Una schermata con i soli filtri e due comandi.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Da Data Registrazione**, **A Data Registrazione** | Il periodo, obbligatorio. In partenza va dal primo all'ultimo carico. |
| **Da Data Documento**, **A Data Documento** | La data del DDT. Vuote non filtrano. |
| **Da Data Fattura**, **A Data Fattura** | La data della fattura. Vuote non filtrano. |
| **Deposito**, **Fornitore** | Vuoti prendono tutti. |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Stampa** (++f2++) | Compone la stampa. |
| **Azzera Filtri** | Riporta i filtri ai valori iniziali. |

## Come si fa

### Stampare i carichi di un mese

1. Indica il periodo in **Da Data Registrazione** e **A Data Registrazione**.
2. Se serve, scegli il **Fornitore**.
3. Premi **Stampa**: si apre l'elenco dei carichi.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Indicare la data iniziale del periodo.* | Manca la prima data; un messaggio uguale esiste per quella finale. | Compilala. |
| *La data finale del periodo è precedente alla data iniziale.* | Le date sono invertite. | Correggile. |
| *Indicare anche la data finale del documento.* | Hai scritto solo la data iniziale. Lo stesso vale per la fattura. | Completa la coppia o svuotala. |

## Vedi anche

- [Carico Merci](carico-merci.md)
- [Stampa Magazzino Fornitore](stampe-magazzino-fornitori.md)
