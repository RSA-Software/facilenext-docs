---
title: Rinumerazione Scontrini
description: "Dare numeri nuovi a un gruppo di scontrini, anche su un altro registro."
percorso: Utility ▸ Rinumerazione Scontrini
pagina: RinumerazioneScontrini.vue
---

# Rinumerazione Scontrini

Assegna numeri nuovi, in ordine, a un gruppo di scontrini dell'anno.

!!! info "In sintesi"

    - **Dove si trova:** menu **Utility** ▸ **Rinumerazione Scontrini**
    - **Quando si usa:** quando gli scontrini sono stati registrati con numeri o registro sbagliati

---

## Prima di cominciare

- Fai una copia degli archivi: per tornare indietro dovresti rinumerare di nuovo.
- Guarda in [Scontrini](../vendite/scontrini.md) da che numero a che numero vanno quelli da correggere.

## La schermata

![Rinumerazione Scontrini: la schermata](../assets/img/utility/rinumerazione-scontrini.png)

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Registro** (primo) | Il registro, cioè la serie di numerazione, in cui sono gli scontrini. È proposto quello della ditta. |
| **Dal Numero**, **Al Numero** | Il primo e l'ultimo scontrino da rinumerare. |
| **Registro** (in **Nuova Numerazione**) | Il registro in cui metterli. |
| **Nuovo Numero Iniziale** | Il numero del primo scontrino. Gli altri seguono. |
| **Rinumerati**, **Letti**, **Prossimo Numero** | L'esito: quanti scontrini sono cambiati e qual è il primo numero libero. |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Esegui** | Chiede conferma e rinumera. |

## Come si fa

### Rinumerare un gruppo di scontrini

1. Indica **Registro**, **Dal Numero** e **Al Numero**.
2. In **Nuova Numerazione** indica **Registro** e **Nuovo Numero Iniziale**.
3. Premi **Esegui**.
4. Alla domanda *Confermi la rinumerazione degli scontrini?* premi **Esegui**.
5. Compare *&lt;numero&gt; scontrini rinumerati.*

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Il numero finale non può precedere quello iniziale.* | L'intervallo è invertito. | Correggi i due numeri. |
| *Il nuovo numero non può cadere dentro l'intervallo da rinumerare.* | Il numero nuovo è fra quelli da cambiare. | Scegli un numero fuori dall'intervallo. |
| *Il registro di partenza è diverso dal registro di arrivo. Vuoi continuare?* | Stai spostando gli scontrini su un altro registro. | **Continua** se è quello che vuoi. |
| *&lt;numero&gt; scontrini rinumerati, &lt;numero&gt; no. L'elenco è a video.* | Alcuni scontrini hanno un errore. | Leggi il motivo in **Non rinumerati**. |

## Note

- Un numero già usato da un altro scontrino si salta.
- Insieme allo scontrino cambiano i movimenti di magazzino, lo storico e le scadenze collegate.
- Se annulli il lavoro a metà, gli scontrini già rinumerati restano con il numero nuovo.

## Vedi anche

- [Scontrini](../vendite/scontrini.md)
- [Elaborazioni e avvisi](elaborazioni-e-avvisi.md)
