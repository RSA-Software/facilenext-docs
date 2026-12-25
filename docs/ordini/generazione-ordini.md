---
title: Generazione ordini
description: "Far nascere gli ordini dal fabbisogno dei clienti o dalle vendite dei negozi, e controllare la situazione degli articoli."
percorso: Ordini ▸ Generazione Ordini a Fornitori
pagina: GenerazioneOrdiniFornitori.vue
---

# Generazione ordini

Qui il programma prepara gli ordini al posto tuo: ai fornitori, partendo da quello che hanno chiesto i clienti; per i negozi, partendo da quello che hanno venduto.

!!! info "In sintesi"

    - **Dove si trova:** Ordini ▸ Generazione Ordini a Fornitori; Ordini ▸ Stampa Situazione Articoli; Ordini ▸ Ordini Clienti ▸ Riassortimento Punti Vendita da Vendite.
    - **Quando si usa:** quando i clienti hanno ordinato merce che non hai, o quando un negozio va rifornito.

---

## A cosa serve

Se cinque clienti ordinano lo stesso articolo, ti serve un ordine solo al fornitore con la quantità totale. La generazione somma le richieste, sceglie il fornitore dell'articolo e crea gli ordini.

## Prima di cominciare

- [Ordini clienti](ordini-clienti.md) già stampati, con le righe segnate come da ordinare.
- Il fornitore abituale sugli [Articoli](../archivi/articoli.md): senza fornitore un articolo non si ordina.
- Per rifornire un negozio, il suo deposito nei [Depositi](../archivi/depositi.md) e un cliente che lo rappresenta.

## La schermata

![Generazione ordini: la schermata](../assets/img/ordini/generazione-ordini.png)

In alto indichi il periodo; sotto, **Ordini Clienti con Righe da Ordinare** elenca gli ordini dei clienti con merce da comprare. Il doppio clic apre l'ordine.

## Campi e indicatori

### Generazione ordini a fornitori

| Elemento | Descrizione |
|---|---|
| **Da Data**, **A Data**, **Registro** | Quali ordini dei clienti guardare. In partenza solo quelli di oggi. |
| **Righe da Ordinare** | Quante righe dell'ordine sono da comprare. |
| **Ordine Generato** | **SI** se da quell'ordine è già nato un ordine a fornitore: parte senza spunta. |

### Riassortimento da vendite

| Elemento | Descrizione |
|---|---|
| **Data Iniziale**, **Data Finale** | Il periodo di vendita; in partenza gli ultimi otto giorni fino a ieri. |
| **Punto Vendita da Riassortire** | Il deposito del negozio. Obbligatorio. |
| **Quantità da Ordinare** | La proposta del programma. Puoi cambiarla. |
| **Disp. Centrale**, **Esistenza Centrale** | La merce nel deposito centrale. |
| **Esist. Punto Vendita**, **Scorta Min**, **Scorta Max**, **Q.tà Venduta** | La situazione del negozio. |
| **Assort.** | Se l'articolo è nell'assortimento del negozio. |

La proposta è la quantità venduta. Se l'articolo ha una scorta minima, è quello che manca per raggiungerla, senza superare il venduto. Non supera mai quello che c'è nel deposito centrale ed è zero per gli articoli fuori assortimento.

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Genera Raggruppati** | Somma le richieste degli ordini spuntati e crea un ordine per fornitore. Rispetta la quantità minima di riordino. |
| **Genera Singoli** | Lavora su un ordine solo e ti lascia scrivere le quantità riga per riga. |
| **Modifica** | Apre l'ordine del cliente. |
| **Aggiorna** | Rilegge l'elenco. |
| **Cerca Vendite**, **Genera Ordine**, **Esporta**, **Azzera** | Sono i comandi del riassortimento. |

## Come si fa

### Ordinare la merce richiesta da più clienti

1. Apri **Ordini ▸ Generazione Ordini a Fornitori**.
2. Indica il periodo e lascia la spunta sugli ordini da coprire.
3. Premi **Genera Raggruppati** e conferma.
4. Alla domanda *Vuoi ordinare solo gli articoli non disponibili?* premi **Solo non disponibili** per comprare solo quello che manca, **Tutti** per comprare tutto.
5. Leggi il riepilogo: elenca gli ordini creati e gli articoli saltati.
6. Controlla gli ordini in [Ordini fornitori](ordini-fornitori.md) e inviali.

### Ordinare la merce di un solo cliente

1. Seleziona l'ordine e premi **Genera Singoli**.
2. Per ogni riga confronta **Q.tà Ordinata**, **Q.tà Evasa** e **Disponibilità** e scrivi quanto comprare in **Da Ordinare**.
3. Premi **Genera Ordini**: nasce un ordine per ogni fornitore.

### Riassortimento Punti Vendita da Vendite

Prepara l'ordine per rifornire un negozio dal deposito centrale.

1. Apri **Ordini ▸ Ordini Clienti ▸ Riassortimento Punti Vendita da Vendite**.
2. Indica il periodo e il **Punto Vendita da Riassortire**. Se vuoi, restringi per articolo, reparto, fornitore o altro.
3. Premi **Cerca Vendite**: compaiono gli articoli venduti con la quantità proposta.
4. Correggi **Quantità da Ordinare** dove serve.
5. Premi **Genera Ordine**, conferma e scegli il cliente che rappresenta il negozio: si apre l'ordine cliente appena creato.

I prezzi vengono dal listino di quel cliente; se manca, dall'ultimo prezzo d'acquisto.

### Stampa Situazione Articoli

Mostra su un foglio solo, per ogni articolo, la merce che c'è, quella ordinata ai fornitori e quella ordinata dai clienti.

1. Apri **Ordini ▸ Stampa Situazione Articoli**.
2. Indica il deposito.
3. Se vuoi, restringi per codice, descrizione, reparto, fornitore o visibilità sul web, e scegli l'ordinamento.
4. Premi **Stampa**: si apre il PDF.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Non e' stata selezionata nessuna riga!* | Nessun ordine spuntato. | Spuntane almeno uno. |
| *Attenzione: per l'ordine selezionato e' gia' stato generato un ordine a fornitore.* | Rischi di ordinare due volte. | Controlla gli ordini fornitori prima di proseguire. |
| *Non e' stato generato nessun Ordine a fornitore!* | Nessuna riga era da comprare. | Controlla disponibilità e fornitori. |
| *Articolo &lt;codice&gt;: nessun fornitore abituale o alternativo, non ordinato.* | L'articolo non ha un fornitore. | Indicalo sull'articolo e ripeti. |
| *Su nessuna riga e' stata inserita la quantita' da ordinare!* | **Da Ordinare** è vuota ovunque. | Scrivi le quantità. |
| *Questo ordine non ha righe da ordinare.* | Le righe non sono segnate da ordinare o sono già evase. | Controlla l'ordine del cliente. |
| *Indicare il punto vendita da riassortire.* | Manca il negozio. | Sceglilo. |
| *Il punto vendita da riassortire è il deposito centrale: scegliere un altro deposito.* | Hai scelto il deposito da cui parte la merce. | Scegli il deposito del negozio. |
| *Nessun articolo venduto dal punto vendita nel periodo indicato.* | Nessuna vendita. | Allarga il periodo. |
| *Non è stato impostato nulla da ordinare!* | Le quantità sono tutte a zero. | Scrivine almeno una. |
| *Indicare il deposito.* | Manca il deposito nella stampa. | Sceglilo. |

## Note

Nel riassortimento la scorta massima e la merce già ordinata per il negozio si vedono ma non riducono la proposta: controllale prima di generare.

## Vedi anche

- [Ordini clienti](ordini-clienti.md)
- [Ordini fornitori](ordini-fornitori.md)
- [Articoli](../archivi/articoli.md)
