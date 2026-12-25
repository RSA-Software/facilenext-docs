---
title: Stampe Bilance
description: "Elenco degli articoli gestiti dalle bilance ed etichette per i banconi."
percorso: Casse e Bilance ▸ Bilance ▸ Stampe Bilance
pagina: StampeBilance.vue
---

# Stampe Bilance

Stampa l'elenco degli articoli collegati alle bilance e le etichette con il numero di tasto da tenere al banco.

!!! info "In sintesi"

    - **Dove si trova:** menu **Casse e Bilance** ▸ **Bilance** ▸ **Stampe Bilance**
    - **Quando si usa:** per controllare banconi e PLU prima di un invio, o per rifare le etichette del banco

---

## La schermata

![Stampe Bilance: la schermata](../assets/img/casse/stampe-bilance.png)

A sinistra scegli la stampa: **Stampa Articoli Gestione Bilance** o **Stampa Etichette per Banconi**. A destra restringi gli articoli e scegli le opzioni.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| Filtri sugli articoli | Codice, descrizione, reparto, categoria, fornitore e gli altri dati della scheda. Nei campi **Codice Articolo**, **Descrizione**, **Gruppo** e **Sottogruppo** puoi usare `*` per una parte qualsiasi e `?` per un carattere. |
| **Ordinamento** | `Casuale` mette in fila per bancone e PLU; `Codice` e `Descrizione` ordinano per quel dato. |
| **Bancone** | Il banco da stampare, da 0 a 99. Vale solo se accendi **Solo il bancone**. |
| **Solo il bancone** | Limita la stampa al bancone indicato. |
| **Stampa i codici a barre** | Aggiunge il codice a barre. Compare solo con la licenza per i supermercati. |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Azzera campi** | Svuota i filtri. |
| **Stampa** | Prepara la stampa e ne apre l'anteprima. |

## Come si fa

### Cercare i PLU doppi

1. Scegli **Stampa Articoli Gestione Bilance**.
2. Lascia **Ordinamento** su `Casuale`.
3. Premi **Stampa**: gli articoli con lo stesso bancone e lo stesso PLU sono uno sotto l'altro.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Il bancone va da 0 a 99.* | Il numero è fuori intervallo. | Correggilo. |
| *Il server non ha restituito la stampa.* | La stampa non è stata prodotta. | Riprova; se si ripete avvisa l'assistenza. |

## Vedi anche

- [Bilance](bilance.md)
- [Articoli](../archivi/articoli.md)
