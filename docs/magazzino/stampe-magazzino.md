---
title: Stampe di Magazzino
description: "Giornale, sintesi, vendite, valore del magazzino e modello HACCP."
percorso: Magazzino ▸ Stampe di Magazzino
pagina: StampeMagazzino.vue
---

# Stampe di Magazzino

Raccoglie le stampe su tutto il magazzino: movimenti, sintesi, vendite e valore delle giacenze.

!!! info "In sintesi"

    - **Dove si trova:** menu **Magazzino** ▸ **Stampe di Magazzino**
    - **Quando si usa:** per i controlli periodici e per il valore del magazzino a fine anno

---

## A cosa serve

A sinistra, in **Quale stampa**, scegli la stampa; a destra compaiono i suoi campi.

| Stampa | Contenuto |
|---|---|
| **Giornale di Magazzino** | Tutti i movimenti del periodo, riga per riga. |
| **Movimenti Magazzino per Articolo** | Gli stessi movimenti raggruppati per articolo. |
| **Movimenti Periodo** | I movimenti per deposito e reparto, tutti o solo quelli di vendita. |
| **Sintesi Movimenti** | Un totale per articolo. |
| **Sintesi Movimenti - Margini Ultimo Prezzo d'Acquisto** | La sintesi con margine e ricarico. |
| **Sintesi Movimenti per Reparto**, **per Categoria Merceologica**, **per Giorno** | I totali per reparto, per categoria o per giornata. |
| **Stampa Vendite con Ricavo - Margine - Ricarico** | Il venduto e quanto ci guadagni. |
| **Stampa Percentuale Sell-Out** | Quanto hai venduto di quello che avevi. |
| **Stampa Percentuale Sell-Out Fornitore** | Lo stesso conto per fornitore. |
| **Venduto per Agenti/Cat. Merceologica** | Il venduto di ogni agente, diviso per categoria. |
| **Valore Magazzino** | Quanto vale la merce presente. |
| **Modello HACCP Merci in Accettazione** | Il modulo delle merci ricevute per il controllo igienico. |

## La schermata

![Stampe di Magazzino: la schermata](../assets/img/magazzino/stampe-magazzino.png)

La casella *Cerca una stampa…* restringe l'elenco. I campi cambiano con la stampa scelta.

## Campi e indicatori

### Periodo e selezione

| Elemento | Descrizione |
|---|---|
| **Data Iniziale**, **Data Finale** | In partenza il primo e l'ultimo movimento dell'anno di lavoro. In **Valore Magazzino** non ci sono. |
| **Sezioni** | Nessuna spunta vuol dire tutte. |
| **Deposito** | In partenza quello attivo della ditta: svuotalo per averli tutti. Nelle stampe Sell-Out ne puoi scegliere più d'uno in **Depositi**. |
| **Causale**, **Operatore**, **Agente**, **Cliente** | Vuoti prendono tutto. |
| **Escludi questo cliente**, **Escludi questo agente**, **Escludi questo operatore** | Nella stampa delle vendite con ricavo: prendono tutti tranne quello indicato. |
| **Tipo Movimento** | Carichi, scarichi, acquisti, vendite o combinazioni. |
| **Chiave** | Il gruppo scritto sul movimento. |
| **Lotto** | Se la ditta usa i lotti. |
| **Filtri su Articolo** | Codice, descrizione e classificazioni dell'articolo. **Codice**, **Gruppo** e **Sottogruppo** accettano `*` e `?`. |

### Opzioni di Stampa

| Elemento | Descrizione |
|---|---|
| **Formato** | In **Movimenti Periodo**: `TUTTI I MOVIMENTI` o `SOLO MOVIMENTI DI VENDITA`. |
| **Raggruppamento**, **Ordinamento** | Come sono disposte le righe. Le voci con `TOP 35` stampano solo i primi 35 articoli. |
| **Calcolo Costi** | Nel Sell-Out: costo medio ponderato, FIFO, LIFO o ultimo prezzo d'acquisto. |
| **Filtra Esclusi da Magazzino**, **Filtra Esclusi da Inventario** | Nel giornale: tolgono articoli e depositi segnati come esclusi. |

### Valore Magazzino

| Elemento | Descrizione |
|---|---|
| **Data di Riferimento** | Il giorno a cui valutare la merce: in partenza oggi. Deve essere dell'anno di lavoro. |
| **Valorizzazione** | Il prezzo con cui valutare la merce: `COSTO MEDIO PONDERATO`, `METODO LIFO`, `METODO FIFO`, `ULTIMO PREZZO ACQUISTO`, uno dei primi tre listini o `PREZZO MEDIO VENDITA`. |
| **Calcolo** | `IVA ESCLUSA` o `IVA INCLUSA`. |
| **Raggruppamento** | Nessuno, per categoria, marchio, stagione, fornitore o reparto; oppure solo i totali, o solo le quantità. |
| **Art. Movimentati con Esist. Zero** | Aggiunge gli articoli a zero. |
| **Art. con Esist. Negativa** | Aggiunge gli articoli in negativo. |
| **Art. Fuori Assortimento** | Attiva in partenza: toglila per escluderli. |
| **Non Più Ordinabile** | Restringe la stampa ai soli articoli non più ordinabili. |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Stampa** | Compone la stampa scelta e la apre. |

## Come si fa

### Stampare il valore del magazzino

1. Clicca **Valore Magazzino**.
2. Indica la **Data di Riferimento**, per esempio il 31 dicembre.
3. Scegli il **Deposito**, o svuotalo per averli tutti.
4. Scegli la **Valorizzazione** indicata dal tuo consulente.
5. Controlla **Calcolo** e **Raggruppamento**.
6. Premi **Stampa**: vedi quantità e valore degli articoli presenti a quella data.

### Stampare i movimenti di un mese

1. Clicca **Giornale di Magazzino**.
2. Indica **Data Iniziale** e **Data Finale**.
3. Premi **Stampa**: si apre l'elenco dei movimenti.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Indicare la data iniziale.* | Manca la data. | Compilala. |
| *La data finale è anteriore a quella iniziale.* | Le date sono invertite o manca la seconda. | Correggile. |
| *Indicare la data di riferimento.* | Manca la data nel valore di magazzino. | Compilala. |
| *La data di riferimento deve essere dell'anno &lt;anno&gt;.* | La data non è dell'anno di lavoro. | Correggila, o cambia anno di lavoro. |
| *Il deposito è escluso dall'inventario.* | Il deposito scelto non partecipa al valore di magazzino. | Scegline un altro. |

## Note

- **Valore Magazzino** somma i movimenti dell'anno di lavoro fino alla **Data di Riferimento**, compresa. I movimenti registrati dopo non contano, quindi il valore di fine anno si può stampare anche in seguito, lavorando nell'anno che ti interessa.
- **Valore Magazzino** lascia fuori i depositi segnati come esclusi dall'inventario o dal magazzino.
- Il Sell-Out conta sempre dal 1° gennaio dell'anno della **Data Iniziale**.

## Vedi anche

- [Stampa Magazzino Cliente](stampe-magazzino-clienti.md)
- [Stampa Magazzino Fornitore](stampe-magazzino-fornitori.md)
- [Inventario](../inventario/index.md)
