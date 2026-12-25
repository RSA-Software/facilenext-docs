---
title: Fatture ricorrenti
description: "I contratti con canoni periodici e l'emissione mensile delle relative fatture."
percorso: "Vendite ▸ Fatture ▸ Fatture Ricorrenti"
pagina: FattureRicorrentiView.vue
---

# Fatture ricorrenti

Registri una volta il contratto con i suoi canoni (assistenza, affitto, abbonamento) e ogni mese emetti le fatture in un colpo solo.

!!! info "In sintesi"

    - **Dove si trova:** Vendite ▸ Fatture ▸ Fatture Ricorrenti per i contratti, Emissione Fatture Ricorrenti per le fatture.
    - **Quando si usa:** alla firma del contratto, poi una volta al mese.

---

## A cosa serve

BIANCHI SPA paga un canone di assistenza ogni trimestre: crei la scheda contratto con quattro canoni, uno per ciascun mese in cui va fatturato. Ogni mese apri l'emissione, controlli l'elenco e premi **Emetti Fatture**.

## Prima di cominciare

- Il [cliente](../archivi/clienti.md) e un [articolo](../archivi/articoli.md) per il canone devono esistere.
- Nella [ditta](../archivi/ditte.md) devono esserci le causali di vendita.

## La schermata

![Fatture ricorrenti: la schermata](../assets/img/vendite/fatture-ricorrenti.png)

L'elenco mostra i contratti con periodicità, stato (**Attiva** o **Bloccata**), numero e totale dei canoni. La scheda contratto riunisce i dati del contratto, il cliente e i **Canoni da Fatturare**.

## Campi e indicatori

### Scheda contratto

| Elemento | Descrizione |
|---|---|
| **Codice**, **Data** | Identificano il contratto. |
| **Periodicità** | ANNUALE, SEMESTRALE, QUADRIMESTRALE, TRIMESTRALE, BIMESTRALE, MENSILE. Serve a scrivere il periodo in fattura: **quando** fatturare lo decide il mese di ogni canone. |
| **Tipo Fatturazione** | POSTICIPATA, ANTICIPATA, NESSUNA DATA: quale periodo scrivere in fattura, o nessuno. |
| **Blocca Fatturazione** | Sospende il contratto senza cancellarlo. |
| **Cliente**, **Destinazione**, **Agente** | A chi va la fattura. |

### Canone

| Elemento | Descrizione |
|---|---|
| **Mese Fatturazione** | Il mese in cui il canone va fatturato. |
| **Articolo**, **Deposito** | Obbligatori. |
| **Descrizione Estesa** | *Testo che finisce sulla riga di fattura*. |
| **Matricola** | Se indicata, viene scritta in fattura. |
| **Quantità**, **Prezzo Unitario**, **% Sconto** | L'importo. Un canone con sconto del 100% non si fattura. |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Aggiungi**, **Modifica**, **Elimina** | Nella scheda contratto lavorano sui canoni. |
| **Stampa** | Nell'elenco: stampa le schede contratto, filtrate per mese, stato, cliente, zona e agente. |
| **Filtra** | Nell'emissione: rilegge i canoni del mese. |
| **Seleziona Tutti** / **Deseleziona Tutti** | Mette o toglie tutte le spunte. |
| **Modifica Scheda**, **Modifica Cliente** | Aprono il contratto o il cliente del canone scelto. |
| **Esporta Excel** | Esporta l'elenco dei canoni. |
| **Emetti Fatture** | Crea le fatture dai canoni spuntati. |

## Come si fa

### Registrare un contratto trimestrale

1. Apri Vendite ▸ Fatture ▸ Fatture Ricorrenti e crea una nuova scheda.
2. Compila data, cliente, **Periodicità** e **Tipo Fatturazione**, poi salva.
3. In **Canoni da Fatturare** premi **Aggiungi**, scegli il primo **Mese Fatturazione**, l'articolo, la quantità e il prezzo, e premi **Salva**.
4. Ripeti per gli altri tre mesi: nella scheda vedi i quattro canoni.

### Emissione Fatture Ricorrenti

1. Apri Vendite ▸ Fatture ▸ Emissione Fatture Ricorrenti.
2. Controlla **Mese** e **Registro**. Lascia acceso **Accorpa i canoni dello stesso cliente** per avere una sola fattura per cliente, destinazione e agente.
3. Controlla le spunte: sono già accese sui contratti attivi. I canoni fatturati negli ultimi sette giorni appaiono barrati e non spuntati.
4. Premi **Emetti Fatture** e conferma con **Emetti**: si apre **Fatture Emesse**, con numero, intestatario e totale di ciascuna.
5. Le fatture nascono SALVATE: aprile dall'[elenco delle fatture](gestione-documenti.md) e premi **Conferma**.

Un canone già fatturato nell'anno non si fattura di nuovo.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Salvare la scheda contratto per poterci aggiungere i canoni da fatturare.* | Contratto nuovo. | Salva, poi aggiungi i canoni. |
| *Scegliere prima il cliente della scheda contratto.* | Manca il cliente. | Indicalo. |
| *Selezionare un canone.* | Nessun canone scelto. | Clicca una riga. |
| *Indicare la quantità del canone.* / *Indicare il prezzo unitario del canone.* / *Indicare il deposito del canone.* / *Indicare l'articolo da fatturare.* | Canone incompleto. | Compila il campo. |
| *Da &lt;numero&gt; canoni nasceranno le fatture. Confermi l'emissione?* | Conferma. | **Emetti** o **Annulla**. |
| *Nessuna fattura emessa.* | Nessun canone da fatturare. | Leggi le segnalazioni. |

## Note

Per i clienti con codice IPA (enti pubblici) la fattura usa il registro e la causale delle fatture PA indicati nella ditta; se mancano, resta sul registro normale e l'esito lo segnala.

## Vedi anche

- [Gestione dei documenti](gestione-documenti.md)
- [Invio massivo fatture elettroniche](invio-massivo-fatture.md)
- [Ordini ricorrenti](../ordini/ordini-ricorrenti.md)
