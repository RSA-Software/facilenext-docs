---
title: Avanzamento Produzione
description: "Produzioni avviate da una distinta base: impegno dei componenti, consumi e carico del prodotto finito."
percorso: Magazzino ▸ Produzione ▸ Avanzamento Produzione
pagina: ProduzioneView.vue
---

# Avanzamento Produzione

Segue una produzione dall'avvio alla fine: scarica i componenti usati e carica in magazzino il prodotto finito.

!!! info "In sintesi"

    - **Dove si trova:** menu **Magazzino** ▸ **Produzione** ▸ **Avanzamento Produzione**
    - **Quando si usa:** quando trasformi o assembli articoli in un prodotto nuovo

---

## A cosa serve

Una produzione parte da un articolo che ha una [distinta](distinte.md), cioè l'elenco dei componenti che servono per farlo. All'avvio il programma impegna i componenti, cioè li mette da parte. Durante il lavoro registri i consumi veri. Alla fine carica il prodotto finito, con un costo pari alla somma dei consumi.

Esempio: per 100 confezioni regalo servono 100 scatole e 300 vasetti. Avvii la produzione, registri i vasetti usati compresi quelli rotti, e chiudi: trovi in magazzino 100 confezioni con il loro costo reale.

## Prima di cominciare

- L'articolo da produrre deve avere una [distinta](distinte.md).
- Nella scheda della [ditta](../archivi/ditte.md) servono le causali di produzione: inizio, impegno, scarico, sfrido (lo scarto di lavorazione) e carico.

## La schermata

![Avanzamento Produzione: la schermata](../assets/img/magazzino/produzione.png)

L'elenco parte dalle produzioni aperte. La scheda mostra lo stato (**Da avviare**, **In corso**, **Chiusa**), il costo e, sotto, i **Componenti dalla Distinta Base** prima dell'avvio o i **Movimenti della Produzione** dopo.

## Campi e indicatori

### Elenco

| Elemento | Descrizione |
|---|---|
| **Avviate dal**, **Al** | Il periodo di avvio. |
| **Stato** | Tutte, Aperte o Chiuse. |
| **Deposito** | Limita a un deposito. |

### Scheda

| Elemento | Descrizione |
|---|---|
| **Codice**, **Descrizione**, **Sezione** | I dati della produzione. |
| **Data Avvio**, **Data Consegna**, **Fine Produzione** | Inizio, consegna prevista e chiusura. |
| **Deposito** | Da dove escono i componenti e dove entra il prodotto. |
| **Articolo da Produrre**, **Quantità da Produrre** | Che cosa e quanto fai. |
| **Costo previsto** | Il costo secondo la distinta, prima dell'avvio. |
| **Costo totale** | La somma dei consumi registrati, dopo l'avvio. |
| **Rapporto** | Quanto componente serve per un'unità di prodotto. |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Nuova Produzione** | Apre una scheda vuota. |
| **Avvia Produzione** | Salva e scrive i movimenti di inizio e di impegno. |
| **Salva** | Sostituisce **Avvia Produzione** dopo l'avvio. |
| **Aggiungi Consumo** | Registra un componente usato. |
| **Fine Produzione** | Chiude il ciclo e carica il prodotto. |
| **Stampa** | Stampa la scheda di produzione. |
| **Elimina** | Cancella la produzione e i suoi movimenti. |

## Come si fa

### Avviare una produzione

1. Premi **Nuova Produzione**.
2. Compila **Descrizione**, **Data Avvio**, **Sezione** e **Deposito**.
3. Scegli l'articolo da produrre e scrivi la quantità.
4. Controlla i componenti e il **Costo previsto**.
5. Premi **Avvia Produzione** e conferma: lo stato diventa **In corso** e compaiono i movimenti.

Dopo l'avvio articolo, quantità, deposito e sezione non si cambiano più.

### Registrare un consumo

1. Apri la produzione.
2. Premi **Aggiungi Consumo**.
3. Scegli la **Causale**: scarico, sfrido o impegno.
4. Indica articolo, **Quantità** e, se serve, **Lotto**.
5. Premi **Salva**: la riga compare fra i movimenti e il **Costo totale** si aggiorna.

### Chiudere la produzione

1. Premi **Fine Produzione**.
2. Indica **Data** e, se usi i lotti, **Lotto** e **Scadenza** del prodotto.
3. Premi **Chiudi il Ciclo**: gli impegni rimasti vengono tolti, il prodotto finito entra in magazzino e lo stato diventa **Chiusa**.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *L'articolo non ha una distinta base: non c'e' niente da impegnare.* | Manca la distinta. | Creala in [Distinte](distinte.md). |
| *Mancano le causali di produzione nelle impostazioni della ditta.* | Una o più causali non sono impostate. | Completa la scheda della [ditta](../archivi/ditte.md). |
| *Avviando la produzione vengono scritti &lt;numero&gt; movimenti di magazzino: l'inizio produzione e l'impegno dei componenti. Confermi ?* | Conferma dell'avvio. | Premi **Avvia**. |
| *La quantita da produrre deve essere maggiore di zero.* | Quantità mancante. | Scrivila. |
| *Ci sono ancora &lt;numero&gt; righe di impegno: verranno tolte. Confermi ?* | Chiudi senza aver consumato tutto ciò che era impegnato. | Se hai dimenticato dei consumi, annulla e registrali. |
| *La produzione e' chiusa: non si possono aggiungere righe.* | Il ciclo è terminato. | Non si riapre: rettifica con un [movimento](movimenti.md). |
| *Il movimento e' dell'anno &lt;anno&gt;: va tolto dall'esercizio in cui e' stato generato.* | La riga è di un altro anno. | Cambia anno di lavoro ed eliminala lì. |
| *Ci sono &lt;numero&gt; righe di impegno fatte in anni diversi da quello corrente: vanno rimosse dall'esercizio in cui sono state generate.* | La produzione è cominciata l'anno prima. Non viene scritto niente: gli impegni di quest'anno restano. | Togli gli impegni lavorando nell'anno in cui sono nati, poi chiudi. |
| *La causale di impegno produzione richiede le matricole: dal web non si possono indicare.* | La causale di impegno gestisce le matricole. | Usa una causale di impegno senza matricole. |
| *Cancellando la produzione vengono cancellati anche i suoi movimenti di magazzino. Confermi ?* | Hai premuto **Elimina**. | Conferma solo se la produzione è da annullare. |

## Note

!!! warning "Una produzione chiusa non si modifica"

    Registra tutti i consumi prima di premere **Fine Produzione**: il costo del prodotto finito si calcola in quel momento.

- Il carico da produzione in un colpo solo, senza avanzamento, non è ancora disponibile.
- Se elimini una produzione con movimenti di anni precedenti, spariscono quelli dell'anno in corso e la produzione resta in archivio.

## Vedi anche

- [Distinte di Produzione](distinte.md)
- [Fabbisogno di Produzione](fabbisogno-produzione.md)
- [Movimenti di Magazzino](movimenti.md)
