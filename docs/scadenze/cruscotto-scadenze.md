---
title: "Cruscotto Scadenze"
description: "La situazione finanziaria prevista: banche, scadenze, ordini e pratiche in lavorazione."
percorso: "Scadenze ▸ Cruscotto Scadenze"
pagina: CruscottoScadenze.vue
---

# Cruscotto Scadenze

Mette a confronto, per i prossimi mesi, il denaro disponibile e in arrivo con quello in uscita. A video il titolo è **Cruscotto Finanziario**.

!!! info "In sintesi"

    - **Dove si trova:** Scadenze ▸ Cruscotto Scadenze.
    - **Quando si usa:** per una visione d'insieme della liquidità.

---

## A cosa serve

Per esempio, scegli 90 giorni e vedi se il saldo delle banche, gli incassi e gli ordini dei clienti bastano a coprire i pagamenti e gli ordini ai fornitori, anche banca per banca.

## Prima di cominciare

- Le [banche](../archivi/banche.md) della ditta e i loro movimenti in [prima nota](../contabilita/prima-nota.md).
- Le scadenze nello [scadenziario](scadenziario.md).

## La schermata

<!-- SCHERMATA: scadenze/cruscotto-scadenze -->

In alto il periodo; al centro i riquadri delle entrate e delle uscite; in basso la situazione per banca.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Periodo da Analizzare** | Da 30 a 180 giorni a partire da oggi. |
| **Saldo Banche** | Il saldo contabile delle banche. |
| **Scadenze Attive** / **Scadenze Passive** | Da incassare e da pagare. Sotto, quelle con data certa e quelle in sofferenza, cioè scadute da oltre 90 giorni. |
| **Credito Circolante** | Assegni ricevuti e non ancora versati. |
| **Ordini Clienti da Evadere** / **Ordini Fornitori da Ricevere** | Il valore degli ordini aperti. |
| **Pratiche in Lavorazione** | L'importo letto da un foglio Excel. |
| Situazione per banca | Saldo, scadenze e ordini di ogni banca; **Totale** è il saldo più le entrate meno le uscite. Ciò che non ha una banca sta in *ALTRE*. |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Ricalcola** | Rilegge tutti i valori. |
| **Pratiche da Excel** | Legge l'importo delle pratiche da un foglio, nella colonna **TOTALE**. |

## Come si fa

### Leggere la situazione

1. Scegli il **Periodo da Analizzare**.
2. Confronta entrate e uscite.
3. Controlla nella situazione per banca se un conto resterà scoperto.

### Aggiungere le pratiche in lavorazione

1. Prepara un foglio Excel con una cella *TOTALE* e l'importo sotto.
2. Premi **Pratiche da Excel** e scegli il file: compare *Letto &lt;file&gt;: &lt;importo&gt;.* e il riquadro si aggiorna.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *I saldi delle banche sono dell'esercizio &lt;anno&gt;, le scadenze sono calcolate da oggi.* | Lavori in un esercizio diverso dall'anno corrente. | Tienine conto leggendo i saldi. |
| *Nel foglio non c'e' nessuna cella "TOTALE": non si sa quale colonna sommare.* | Foglio senza la cella **TOTALE**. | Aggiungila sopra gli importi. |

## Note

Nessuna nota.

## Vedi anche

- [Totali Scadenze Periodo](totali-scadenze-periodo.md)
- [Scadenziario Clienti e Fornitori](scadenziario.md)
