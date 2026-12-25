---
title: Stampe Articoli
description: "Tutte le stampe degli articoli: anagrafica, listini, scorte, codici a barre, ubicazioni e lotti."
percorso: Archivi ▸ Articoli ▸ Stampe
pagina: StampaArticoli.vue
---

# Stampe Articoli

Raccoglie le stampe degli articoli. **Stampa Listino** e **Stampa Variazioni Listini** del menu Listini Vendita aprono questa schermata già sulla loro stampa.

!!! info "In sintesi"

    - **Dove si trova:** Archivi ▸ Articoli ▸ Stampe
    - **Quando si usa:** per stampare elenchi, cataloghi, listini e situazioni di magazzino

---

## A cosa serve

Scegli la stampa a sinistra, i criteri a destra, e ottieni un PDF.

Esempio: prima di un ordine scegli **Stampa Articoli Sottoscorta**, indichi il deposito e il fornitore, e hai l'elenco di ciò che manca.

## Prima di cominciare

- Gli [articoli](articoli.md) e, per i prezzi, almeno un [listino](listini-vendita.md).

## La schermata

![Stampe Articoli: la schermata](../assets/img/archivi/articoli-stampe.png)

A sinistra l'elenco delle stampe, con una casella per cercarle. A destra i criteri, che cambiano secondo la stampa.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Codice**, **Descrizione** | Accettano `*` e `?`. Senza `*` la descrizione deve coincidere per intero. |
| Classificazione | Aliquota, reparto, categoria, marchio, stagione, fornitore, gruppo mix, gruppo e sottogruppo. |
| **Visibilità web** | Tutti, solo pubblicati o solo non pubblicati. |
| **Deposito** | Obbligatorio per sottoscorta, soprascorta, esistenza a zero, esistenza negativa, invenduti, impostazioni scorte, situazione e ubicazione. |
| **Ordinamento** | **Casuale**, **Codice**, **Descrizione** e altri secondo la stampa. |

### Anagrafica

| Stampa | Contenuto |
|---|---|
| **Stampa Anagrafica** | L'elenco degli articoli. |
| **Stampa Articoli con Matricole** | Solo se la ditta gestisce i numeri di serie. |
| **Stampa Articoli Nuovi** | Quelli creati fra due date. |
| **Stampa Articoli per Fornitore** | Raggruppati per fornitore. |
| **Stampa Catalogo** | Con le foto e i prezzi del listino scelto. Puoi includere gli articoli senza foto ed escludere quelli a zero. |

### Scorte e magazzino

| Stampa | Contenuto |
|---|---|
| **Stampa Esistenza** | Le quantità in magazzino, anche a zero se lo chiedi. |
| **Stampa Sintetica Andamento Articoli** | Carichi e vendite; può dare solo i totali per fornitore. |
| **Stampa Articoli Sottoscorta** | Gli articoli sotto la scorta minima, contando ordini in arrivo e merce impegnata. |
| **Stampa Articoli Soprascorta** | Gli articoli sopra la scorta massima. |
| **Stampa Articoli con Esistenza a Zero**, **Stampa Articoli con Esistenza Negativa** | Gli articoli finiti e quelli con una quantità sbagliata. |
| **Stampa Articoli Invenduti** | Quelli senza vendite dopo la **Data di riferimento**. Gli articoli creati dopo quella data non compaiono. |
| **Stampa Impostazioni Scorte Min/Max** | Le soglie impostate. |
| **Stampa Indice Rotazione Scorte** | Quante volte si è rinnovato il magazzino. |
| **Stampa Situazione Articoli** | Esistenza, ordinato e impegnato. |

### Codici a barre, ubicazioni e lotti

| Stampa | Contenuto |
|---|---|
| **Stampa Articoli con Codici a Barre Aggiuntivi**, **Stampa Articoli senza Codici a Barre Aggiuntivi** | Gli articoli con, o senza, più di un codice a barre. |
| **Stampa Spostamenti Codici a Barre** | I codici passati da un articolo all'altro nel periodo. |
| **Stampa Ubicazione Articoli** | La posizione in magazzino. |
| **Stampa Lotti in Scadenza** | I lotti che scadono fra due date. Solo se la ditta gestisce i lotti. |
| **Stampa Etichette Banconi** | Le etichette degli articoli venduti al bancone. |

### Stampa Listino

| Elemento | Descrizione |
|---|---|
| **Formato** | L'impaginazione. Alcuni formati richiedono **Listino** a 1. |
| **Listino** | Il listino da stampare. |
| Prezzi | IVA esclusa o inclusa. |
| **Includi non più Ordinabili**, **Includi Fuori Assortimento** | Aggiungono articoli normalmente esclusi. |
| **Solo Articoli con Esistenza Positiva** | Lascia fuori quelli finiti. |

Gli articoli con prezzo zero non si stampano.

### Stampa Variazioni Listini

Elenca i prezzi cambiati in un periodo su un listino. Gli amministratori hanno la versione completa.

Nello stesso gruppo trovi anche gli ultimi prezzi d'acquisto, gli articoli esclusi dai listini e quelli segnati come variati per casse e bilance.

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Stampa** | Crea il PDF e lo apre. |

## Come si fa

### Stampare un listino

1. Apri **Archivi ▸ Listini Vendita ▸ Stampa Listino**.
2. Scegli **Formato** e **Listino**.
3. Scegli se i prezzi sono con o senza IVA.
4. Premi **Stampa**: si apre il PDF.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Indicare il deposito.* | La stampa lo richiede. | Sceglilo. |
| *Indicare il listino.* | Manca il listino. | Sceglilo. |
| *Scegliere il formato del listino.* | Manca il formato. | Sceglilo. |
| *Impostare Listino a 1 per eseguire la stampa.* | Il formato funziona solo con il listino 1. | Metti 1 o cambia formato. |
| *Indicare il periodo da stampare.* | Mancano le date. | Compilale. |
| *Indicare la data iniziale.* | Manca la prima data. | Scrivila. |
| *Indicare la data di riferimento.* | Manca la data per gli invenduti. | Scrivila. |
| *La data finale è precedente alla data iniziale.* | Le date sono invertite. | Correggile. |
| *Deposito inesistente.* | Il codice non esiste. | Usa la lente. |

## Note

Per cercare una parola dentro la descrizione scrivila fra asterischi, per esempio `*VITE*`.

## Vedi anche

- [Gestione Listini](listini-vendita.md)
- [Esportazioni su Excel](articoli-esportazioni-excel.md)
- [Stampe di magazzino](../magazzino/stampe-magazzino.md)
