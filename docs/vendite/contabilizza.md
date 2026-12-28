---
title: Contabilizza e controllo
description: "Registra in prima nota fatture, ricevute, autofatture e pro forma, e controlla che le registrazioni coincidano."
percorso: "Vendite ▸ Fatture ▸ Contabilizza Fatture"
pagina: ContabilizzaFatture.vue
---

# Contabilizza e controllo

**Contabilizza** crea in blocco le registrazioni di [prima nota](../contabilita/prima-nota.md) (il diario della contabilità) dei documenti emessi. Il controllo verifica poi che documenti e registrazioni coincidano.

!!! info "In sintesi"

    - **Dove si trova:** Vendite ▸ Fatture ▸ Contabilizza Fatture; Ricevute Fiscali ▸ Contabilizza; Autofatture - Integrazioni ▸ Contabilizza; Fatture Pro Forma ▸ Contabilizza Pro Forma (solo se la ditta movimenta le pro forma).
    - **Quando si usa:** a fine giornata o a fine periodo. Se la ditta contabilizza in automatico serve solo per i documenti rimasti indietro.

---

## A cosa serve

A fine settimana indichi il registro e il periodo e registri in una volta tutte le fatture emesse.

## Prima di cominciare

- I documenti devono essere STAMPATI: salvati, annullati e già contabilizzati restano fuori.
- Ogni documento deve avere la sua [causale contabile](../archivi/causali-contabili.md).
- I conti delle imputazioni arrivano dalla [ditta](../archivi/ditte.md).

## La schermata

![Contabilizza e controllo: la schermata](../assets/img/vendite/contabilizza.png)

Tre riquadri: **Documenti da Contabilizzare**, **Registrazione** e **Imputazioni Contabili**.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Registro** | Il registro dei documenti. |
| **Da Numero**, **A Numero**, **Da Data**, **A Data** | L'intervallo: sono proposti il primo e l'ultimo documento del registro. |
| **Data Contabilizzazione** | *In bianco vale la data di ogni documento.* |
| **Imputazioni Contabili** | Mastro, conto e sottoconto su cui registrare bolli, spese accessorie, abbuoni, acconti, omaggi e ritenuta d'acconto. |

Sul mastro dei clienti conto e sottoconto non si indicano: li mette il documento.

!!! note

    Se cambi un conto qui, la prossima contabilizzazione ripartirà da quello.

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Aggiorna** | Rilegge numeri e date del registro. |
| **Azzera** | Riporta i campi ai valori iniziali. |
| **Contabilizza** | Crea le registrazioni. |

## Come si fa

### Contabilizzare un periodo

1. Scegli il **Registro**.
2. Indica **Da Data** e **A Data**.
3. Controlla le imputazioni.
4. Premi **Contabilizza** e conferma: compare il numero dei documenti contabilizzati.

Se un documento ha un problema viene saltato e segnalato; gli altri proseguono.

Un documento con il totale negativo si registra al contrario di uno positivo: quello che andrebbe in dare va in avere, e viceversa. Vale anche quando è negativa una sola aliquota.

### Controllo Fatture / Mov. Contabili

Confronta tutti i documenti contabilizzati dell'esercizio con la prima nota. Non modifica niente. Lo stesso controllo esiste per le pro forma, se la ditta le movimenta.

1. Apri Vendite ▸ Fatture ▸ Controllo Fatture / Mov. Contabili.
2. Premi **Controlla**: l'elenco mostra solo i documenti che non tornano.
3. Leggi la colonna **Anomalia**: **Non contabilizzata** (manca la registrazione), **Totali diversi** (con la **Differenza**), **Movimenti multipli** (registrato più volte).
4. Clicca una riga e premi **Apri Movimento**: si apre la registrazione da correggere.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Nel registro &lt;registro&gt; non ci sono fatture dell'anno &lt;anno&gt;: non c'e' niente da contabilizzare.* | Registro senza documenti. | Cambia registro. |
| *Il numero finale deve essere maggiore o uguale a quello iniziale.* | Intervallo errato. | Correggi i numeri. |
| *Indicare la data iniziale.* / *La data finale deve essere maggiore o uguale a quella iniziale.* | Periodo errato. | Correggi le date. |
| *La data di contabilizzazione non appartiene all'esercizio in corso.* | Data di un altro anno. | Cambiala o lasciala vuota. |
| *&lt;voce&gt;: indicare il conto.* / *&lt;voce&gt;: indicare il sottoconto.* | Imputazione incompleta. | Completa la riga. |
| *Il mastro fornitori non si puo' usare per queste imputazioni.* | Conto non ammesso. | Scegline un altro. |
| *Contabilizzate &lt;numero&gt; fatture su &lt;numero&gt; esaminate.* | Esito. | Leggi gli eventuali avvisi. |
| *Nessuna fattura contabilizzata.* | Niente da registrare. | Controlla periodo e stato dei documenti. |
| *Documento N. &lt;numero&gt;: &lt;motivo&gt;* | Documento saltato. | Correggilo e ripeti. |
| *Nessun errore riscontrato: tutti i &lt;numero&gt; documenti contabilizzati hanno la loro registrazione, con i totali che coincidono.* | Il controllo è a posto. | Nessuna azione. |
| *Scegliere prima la riga di cui aprire il movimento.* | Nessuna riga scelta. | Clicca una riga. |
| *Questo documento non ha nessuna registrazione di prima nota: e' proprio quello che il controllo segnala.* | Manca la registrazione. | Registrala in [prima nota](../contabilita/prima-nota.md). |

## Vedi anche

- [Prima nota](../contabilita/prima-nota.md)
- [Gestione dei documenti](gestione-documenti.md)
- [Emissione fatture](emissione-fatture.md)
