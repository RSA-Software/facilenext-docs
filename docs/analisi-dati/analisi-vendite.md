---
title: Analisi Vendite
description: "Vendite del periodo con margine, confronto fra depositi, tabella a doppia entrata, rotazione, scontrini e lotti."
percorso: Analisi Dati ▸ Analisi Vendite
pagina: AnalisiVenditeView.vue
---

# Analisi Vendite

Raccoglie le analisi del venduto che vanno oltre il semplice totale: margine, confronto fra punti vendita, ore di maggiore vendita, articoli fermi, lotti.

!!! info "In sintesi"

    - **Dove si trova:** menu **Analisi Dati** ▸ **Analisi Vendite**
    - **Quando si usa:** per decidere prezzi, acquisti e turni, o per controllare un punto vendita

---

## La schermata

![Analisi Vendite: la schermata](../assets/img/analisi-dati/analisi-vendite.png)

A sinistra, in **Quale Analisi**, scegli l'analisi. A destra compaiono i suoi campi e in basso la spiegazione. **Analisi Lotti** e **Giacenza Lotti** compaiono solo se la ditta gestisce i lotti.

### Analisi Vendite Periodo

Le vendite di un periodo, con cinque **Formati**:

| Formato | Che cosa stampa |
|---|---|
| `ANALISI VENDITE PERIODO` | Le vendite riga per riga, con esistenza e prezzo di listino. |
| `ANALISI VENDITE PERIODO RAGGRUPPATA PER ARTICOLO` | Le stesse, con un totale per articolo. |
| `ANALISI VENDITE CON MARGINE` | Le vendite con il margine. |
| `VENDUTO PER ARTICOLO CON MARGINE LISTINO ED EFFETTIVO` | Il margine previsto dal listino accanto a quello realizzato. |
| `ANALISI SITUAZIONE ARTICOLI` | Esistenza e venduto di ogni articolo in ogni deposito. |

### Analisi Vendite Multideposito

Mette i depositi a confronto, con sette **Formati**: valore di magazzino e vendite con raffronto, scontrini e margine con raffronto, valore ed esistenza con margine e ricarico, confronto dei depositi articolo per articolo, e vendite per fascia oraria divise per deposito, giorno della settimana o data.

Nei primi due formati il campo **Riferimento** stabilisce il periodo di raffronto, che viene scritto sotto. Il confronto per articolo parte sempre dal 1° gennaio.

### Analisi Multidimensionale

Una tabella a doppia entrata sul venduto ai clienti. Scegli che cosa mettere nelle **Righe**, che cosa nelle **Colonne** e quale **Valore** sommare: importo, quantità, costo, margine o ricarico in percentuale.

### Turnover Articoli

La rotazione degli articoli, cioè quante volte la scorta si rinnova: conta tutti i movimenti fino alla **Data Finale**.

### Analisi Scontrini

Per deposito e giorno: numero di scontrini, pezzi, incasso, media per scontrino e per pezzo. Puoi limitarla a un **Operatore**.

### Analisi Lotti

Una riga per ogni carico con lotto del periodo: valore caricato e scaricato, provvigioni, valore della giacenza e margine.

### Giacenza Lotti

Una riga per ogni carico con lotto del periodo: quantità caricata e scaricata, esistenza, scadenza e valore al listino scelto.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Formato** | Il tipo di stampa. |
| **Data Iniziale** e **Data Finale** | Il periodo. Parte dal 1° gennaio dell'esercizio. |
| **Periodo Rapido** | Riempie le due date: oggi, ieri, ultima settimana, ultimo mese e altri. |
| **Riferimento** | Con che cosa confrontare il periodo: lo stesso dell'anno prima, i giorni precedenti, la settimana o il mese prima. |
| **Depositi** e **Sezioni** | Quali depositi e sezioni considerare. Senza spunte valgono tutti. |
| Filtri su Articolo | Codice, descrizione, aliquota IVA, reparto, categoria, fornitore, marchio, stagione e altri dati della scheda. |
| **Ordine** | L'ordine delle righe. |
| **Vendite** | Da dove prendere le vendite: `TUTTE`, `DA SCONTRINI`, `DA DOCUMENTI (FATTURE - DDT - BUONI, ETC.)`, `FATTURE - SCONTRINI`. |
| **Stato Lotti** | `TUTTI`, `APERTI` o `CHIUSI`. |
| **Listino** | Il listino con cui valorizzare la giacenza dei lotti. |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Stampa** | Prepara la stampa e ne apre l'anteprima. |
| **Estrai** | Nelle analisi dei lotti: riempie la tabella. |
| **Carica** | Nell'analisi multidimensionale: legge il venduto. Dopo la prima volta si chiama **Ricarica**. |
| **Esp. Excel** | Esporta la tabella a video in un file da aprire con Excel. |

## Come si fa

### Vedere il margine per articolo

1. Scegli **Analisi Vendite Periodo**.
2. In **Formato** scegli `VENDUTO PER ARTICOLO CON MARGINE LISTINO ED EFFETTIVO`.
3. Indica il periodo, anche con **Periodo Rapido**.
4. Limita gli articoli con i filtri, se serve.
5. Premi **Stampa**: per ogni articolo leggi il margine previsto e quello realizzato.

### Confrontare i clienti anno su anno

1. Scegli **Analisi Multidimensionale**.
2. In **Periodo** scegli `ESERCIZIO CORRENTE E PRECEDENTE`.
3. Premi **Carica** e aspetta: su un anno intero possono servire diversi minuti.
4. Metti `Cliente` in **Righe**, `Anno` in **Colonne** e `Importo` in **Valore**.
5. Clicca il titolo di una colonna per ordinare la tabella.

Righe, colonne e valore si cambiano anche dopo, senza ricaricare. Oltre 60 valori una voce non può stare in colonna: mettila sulle righe. Oltre 1.000 righe la tabella mostra le prime: usa la casella *Cerca* per trovare le altre.

### Controllare i lotti ancora in giacenza

1. Scegli **Giacenza Lotti**.
2. Metti **Stato Lotti** su `APERTI`.
3. Premi **Estrai**: la colonna **Scadenza** dice quali vendere per primi.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Indicare le due date.* | Manca una data. | Compila il periodo. |
| *La data finale è anteriore a quella iniziale.* | Le date sono invertite. | Correggile. |
| *Il periodo non è valido.* | In **Analisi Scontrini** le date mancano o sono invertite. | Correggile. |
| *Nessun carico con lotto nel periodo.* | Non ci sono carichi con lotto. | Allarga il periodo o cambia deposito. |
| *Nessuna vendita nell'esercizio &lt;anno&gt;.* | L'analisi multidimensionale non trova vendite. | Controlla di essere nell'esercizio giusto. |

## Vedi anche

- [Venduto](venduto.md)
- [Stampe vendite](../vendite/stampe-vendite.md)
- [Stampe magazzino](../magazzino/stampe-magazzino.md)
