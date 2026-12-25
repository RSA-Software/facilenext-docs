---
title: Tabelle CRM
description: "Tipi di prodotto e modelli delle macchine seguite in assistenza, con contatori, verifiche periodiche e omologazione."
percorso: Archivi ▸ Tabelle CRM
pagina: "TipiProdottiView.vue, ModelliView.vue"
---

# Tabelle CRM

Due tabelle che descrivono le macchine vendute o seguite in assistenza: prima il tipo, poi il modello.

!!! info "In sintesi"

    - **Dove si trova:** menu **Archivi** ▸ **Tabelle CRM**. Compare solo con la licenza FACILECRM
    - **Quando si usa:** prima di registrare macchine di un tipo o di un modello nuovo

---

## A cosa serve

Il **CRM** è la parte del programma che segue i clienti e le macchine installate da loro. Esempio: il tipo prodotto *FOTOCOPIATRICE* ha i contatori *COPIE NERO* e *COPIE COLORE*; sotto quel tipo registri i singoli modelli di ogni marchio.

## Prima di cominciare

- I marchi si preparano nelle [tabelle di magazzino](../archivi/tabelle-magazzino.md).
- Compila **Tipi Prodotti** prima di **Modelli**.

## Campi e indicatori

### Tipi Prodotti

<!-- SCHERMATA: settori/tipi-prodotti -->

| Elemento | Descrizione |
|---|---|
| **Codice**, **Descrizione** | La descrizione è obbligatoria, fino a 30 caratteri, e dopo il salvataggio non si cambia |
| **Verifica** | Ogni quanto la macchina va verificata: da **MENSILE** a ogni cinque anni, oppure non prevista |
| Da **1° Contatore** a **6° Contatore** | I nomi dei contatori da leggere sulla macchina, fino a 20 caratteri |

### Modelli

<!-- SCHERMATA: settori/modelli -->

| Elemento | Descrizione |
|---|---|
| **Codice**, **Descrizione** | La descrizione è obbligatoria, fino a 30 caratteri, e dopo il salvataggio non si cambia |
| **Cod. Produttore** | Il codice del modello secondo il fabbricante |
| **Marchio**, **Tipo Prodotto** | Si cercano con la lente, la barra spaziatrice o il doppio clic |
| **N. Decreto**, **Del** | Numero e data del decreto di omologazione, cioè dell'autorizzazione all'uso del modello |
| **Max Azzeramento** | <!-- DA VERIFICARE: che cosa indica «Max Azzeramento» di un modello? Forse il numero massimo di azzeramenti fiscali? --> Un limite numerico del modello, nel riquadro **Omologazione** |

## Come si fa

### Registrare un modello

1. Apri **Tipi Prodotti**, premi **Aggiungi**, scrivi **Descrizione**, **Verifica** e i nomi dei contatori, poi premi **Salva**.
2. Apri **Modelli** e premi **Aggiungi**.
3. Scrivi la **Descrizione** e scegli **Marchio** e **Tipo Prodotto**.
4. Premi **Salva**: compare *I dati sono stati correttamente salvati!* e il modello è in elenco.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| Nessun messaggio, il cursore torna su un campo | Manca il **Codice** o la **Descrizione**, oppure marchio o tipo non esistono | Compila il campo |
| *Non è possibile eliminare il record.* | La voce è già usata | Lasciala in archivio |

## Note

Controlla la descrizione prima di salvare: in modifica il campo è bloccato.

## Vedi anche

- [Clienti](../archivi/clienti.md)
- [Tabelle di magazzino](../archivi/tabelle-magazzino.md)
