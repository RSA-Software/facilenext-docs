---
title: Liquidazione IVA
description: "Calcola, salva e stampa la liquidazione IVA del mese, del trimestre o dell'anno."
percorso: "Contabilità ▸ Liquidazione IVA"
pagina: LiquidazioneIvaPeriodica.vue
---

# Liquidazione IVA

Calcola dai registri IVA quanto c'è da versare o a credito nel periodo e lo presenta nei righi VP.

!!! info "In sintesi"

    - **Dove si trova:** Contabilità ▸ Liquidazione IVA.
    - **Quando si usa:** alla scadenza mensile o trimestrale, dopo aver registrato tutto il periodo.

---

## A cosa serve

La schermata **Liquidazione IVA** riassume per sezione vendite e acquisti e compila il prospetto. Per esempio, ai primi di aprile scegli il mese di marzo, aggiungi il credito del periodo precedente, controlli **VP14** e salvi.

## Prima di cominciare

- Le registrazioni IVA del periodo in [Prima nota](prima-nota.md).
- Per i corrispettivi da ripartire, la [Ventilazione corrispettivi](ventilazione-corrispettivi.md).

## La schermata

![Liquidazione IVA: la schermata](../assets/img/contabilita/liquidazione-iva.png)

In alto il periodo; al centro la griglia **Sezioni**; in basso i riquadri **Dai registri IVA**, **Riporti, crediti e acconti** e il risultato **VP14**, con l'indicazione *salvata* o *non salvata*.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Tipo** | **Mensile**, **Trimestrale** o **Annuale**; si propone secondo il regime della ditta. |
| **Mese** / **Trimestre**, **Anno** | Il periodo. |
| **Sezione**, **Descrizione**, **Imp. Vendite**, **IVA Vendite**, **Imp. Acquisti**, **IVA Acquisti**, **IVA Indetr.**, **Differenza** | Totali per sezione, calcolati. |
| **Escl. VP2**, **Escl. VP3** | Importi da escludere, da scrivere in griglia. |
| **VP2** – **VP6** | Calcolati: operazioni attive e passive, IVA esigibile, detratta, dovuta o a credito. |
| **VP7** – **VP11** | Da scrivere: debito e credito precedenti (il debito al massimo 25,82), credito dell'anno precedente, versamenti auto UE, crediti d'imposta. |
| **Interessi %**, **VP12** | Solo per la liquidazione trimestrale. |
| **VP13** | Acconto dovuto. |
| **VP14** | **IVA da versare** o **IVA a credito**. |

Su schermi stretti alcune colonne non compaiono.

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Salva** | Salva la liquidazione del periodo (non per l'annuale). |
| **Stampa** | **Stampa Liquidazione**: scegli **Sezione** e **Pagina**. |
| **Esp. Excel** | Esporta sezioni e prospetto. |
| **Stampa Modello** | Modello ministeriale della comunicazione, su una liquidazione salvata. |
| **Elimina** | Cancella la liquidazione salvata e la ricalcola dai registri. |

## Come si fa

### Fare la liquidazione del periodo

1. Scegli **Tipo**, **Mese** o **Trimestre** e **Anno**: compaiono i totali.
2. Se serve, scrivi **Escl. VP2** e **Escl. VP3** in griglia.
3. Compila i riporti, i crediti e l'acconto.
4. Controlla **VP14**.
5. Premi **Salva**: l'indicazione diventa *salvata*.
6. Premi **Stampa**, scegli sezione e pagina e premi **Stampa**.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Indicare l'anno.* | Manca l'anno. | Scrivilo. |
| *Nessuna sezione da esportare per il periodo.* | Non ci sono dati. | Controlla periodo e registrazioni. |
| *Eliminare la liquidazione salvata? I valori scritti a mano vanno persi e il periodo viene ricalcolato.* | Conferma di **Elimina**. | **Elimina** o **Annulla**. |
| *La liquidazione annuale non si salva* | Il riepilogo annuale è di sola consultazione. | Stampalo o esportalo. |

## Note

!!! warning

    **Elimina** cancella la liquidazione salvata dopo una conferma: i valori scritti a mano vanno persi.

La liquidazione annuale è un riepilogo: le caselle non si modificano.

## Vedi anche

- [Stampe Contabili](stampe-contabili.md)
- [Ventilazione corrispettivi](ventilazione-corrispettivi.md)
