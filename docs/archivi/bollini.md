---
title: Bollini
description: "Chiudere una campagna di raccolta bollini e ricalcolare i bollini dei clienti dagli scontrini."
percorso: Archivi ▸ Clienti
pagina: AzzeramentoBollini.vue
---

# Bollini

Due schermate per la raccolta punti dei clienti: una chiude la campagna, l'altra rifà i conti dagli scontrini.

!!! info "In sintesi"

    - **Dove si trova:** Archivi ▸ Clienti, voci **Azzeramento Bollini** e **Ricalcolo Bollini**
    - **Quando si usa:** alla fine di una campagna, oppure quando i bollini di un cliente non tornano

---

Ogni cliente ha due contatori: i bollini della **campagna attuale**, che crescono con gli scontrini, e quelli della **campagna precedente**, che può ancora usare per ritirare il premio. Li vedi nella linguetta **Fidelity** della [scheda del cliente](cliente-linguette.md).

## Azzeramento Bollini

![Bollini: la schermata](../assets/img/archivi/azzeramento-bollini.png)

In alto leggi la data dell'ultimo azzeramento e il numero di clienti. I due riquadri mostrano quanti clienti hanno bollini e quanti bollini sono in gioco.

| Comando | Effetto |
|---|---|
| **Azzera Attuale** | Sposta i bollini attuali nella campagna precedente e riporta gli attuali a zero. Scrive la **Data Azzeramento** su tutti i clienti. |
| **Azzera Precedente** | Cancella i bollini della campagna precedente. |
| **Aggiorna** (++f5++) | Rilegge i totali. |

### Chiudere una campagna

1. Se nella campagna precedente ci sono ancora bollini e il tempo per i premi è scaduto, premi **Azzera Precedente** e conferma le due domande.
2. Controlla la **Data Azzeramento**.
3. Premi **Azzera Attuale** e conferma. I bollini compaiono nel riquadro **Campagna Precedente** e quelli attuali sono a zero.

!!! warning "I bollini azzerati non si recuperano"

    **Azzera Precedente** cancella per sempre. **Azzera Attuale** scrive i bollini attuali al posto di quelli precedenti: stampa prima i **Clienti con Bollini** dalle [Stampe clienti](stampe-clienti.md).

## Ricalcolo Bollini

![Bollini: la schermata](../assets/img/archivi/ricalcolo-bollini.png)

Riscrive i bollini attuali di ogni cliente contando quelli caricati e scaricati dagli scontrini di un periodo.

| Elemento | Descrizione |
|---|---|
| **Data Iniziale**, **Data Finale** | Il periodo degli scontrini, dentro l'anno di lavoro. |
| **Azzera i valori iniziali** | Porta prima tutti a zero. Senza la spunta, chi non ha scontrini nel periodo tiene il valore che ha. |
| **Clienti da riscrivere**, **Bollini del periodo**, **Clienti con bollini adesso** | L'anteprima di ciò che succederà. |

| Comando | Effetto |
|---|---|
| **Ricalcola** (++f2++) | Riscrive i bollini, dopo una conferma. |
| **Aggiorna** (++f5++) | Rifà l'anteprima. |

### Rifare i conti della campagna in corso

1. In **Data Iniziale** metti il giorno in cui è cominciata la campagna.
2. In **Data Finale** metti oggi e controlla l'anteprima.
3. Premi **Ricalcola** e conferma. Compare su quanti clienti sono stati ricalcolati i bollini.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Indicare la data di azzeramento.* | Manca la data. | Scrivila. |
| *La data e' esterna all'esercizio corrente.* | La data non è nell'anno di lavoro. | Correggi la data, o cambia anno di lavoro. |
| *I bollini di &lt;numero&gt; clienti (&lt;numero&gt; bollini) passano alla campagna precedente e vengono azzerati alla data del &lt;data&gt;. Confermi?* | Hai premuto **Azzera Attuale**. | Conferma con **Azzera** se i numeri sono quelli attesi. |
| *Confermi l'azzeramento dei bollini della campagna precedente di &lt;numero&gt; clienti?* | Prima domanda di **Azzera Precedente**. | Premi **Continua**. |
| *&lt;numero&gt; bollini verranno cancellati e non si potranno recuperare. Procedere?* | Seconda domanda. | Premi **Azzera** solo se sei certo. |
| *Campagna attuale chiusa su &lt;numero&gt; clienti.* | Operazione riuscita. | Niente. |
| *Bollini azzerati su &lt;numero&gt; clienti.* | Operazione riuscita. | Niente. |
| *Nel periodo indicato non ci sono scontrini con bollini.* | Il ricalcolo non trova nulla. | Controlla il periodo. |
| *Indicare la data iniziale.* / *Indicare la data finale.* | Periodo incompleto. | Completa il periodo. |
| *La data finale precede quella iniziale.* | Periodo scambiato. | Correggilo. |
| *Bollini ricalcolati su &lt;numero&gt; clienti.* | Ricalcolo riuscito. | Niente. |

## Note

Il ricalcolo sostituisce anche i bollini corretti a mano nella scheda del cliente.

## Vedi anche

- [Gestione Clienti](clienti.md)
- [Scontrini](../vendite/scontrini.md)
