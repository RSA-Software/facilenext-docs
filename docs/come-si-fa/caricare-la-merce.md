---
title: Caricare la merce
description: Registrare una consegna del fornitore, controllare l'esistenza e arrivare alla registrazione della fattura d'acquisto.
---

# Caricare la merce

**Risultato:** le 10 sedie consegnate da BIANCHI SPA sono in magazzino, con il loro prezzo d'acquisto.

## Che cosa serve

- Il DDT del fornitore, cioè il documento di trasporto che accompagna la merce. Nell'esempio: numero 125, 10 sedie a 28,00 euro.
- La scheda di BIANCHI SPA in [Gestione Fornitori](../archivi/fornitori.md).
- L'articolo, come in [Registrare il primo articolo](primo-articolo.md).

## Passi

### 1. Registra i dati del documento

Collegano la merce al fornitore: quando arriverà la fattura saprai a quale consegna si riferisce.

1. Apri **Magazzino ▸ Carico Merci**.
2. Premi **Aggiungi**.
3. In **Fornitore** scegli BIANCHI SPA con la lente.
4. In **DDT/Bolla** scrivi *125* e in **Data DDT** la data del documento.
5. Lascia vuota la **Causale**: al salvataggio il programma mette quella degli acquisti impostata sulla ditta.
6. Premi **Salva**: il carico riceve il suo numero e la fascia **Dati del Documento** si chiude.

### 2. Inserisci gli articoli

Ogni riga aumenta subito l'esistenza: non c'è un comando di conferma finale.

1. Premi **Aggiungi Riga**.
2. In **Articolo** scrivi *SEDIA01*, o leggi il codice a barre.
3. In **Quantità** scrivi *10* e in **Prezzo** *28,00*.
4. Controlla il **Deposito**, cioè il luogo in cui metti la merce.
5. Premi **Salva**: la riga entra nel carico e la scheda si svuota per la prossima.
6. Finite le righe premi **Annulla** per chiudere la scheda.

Se la ditta aggiorna i listini dal carico, dopo il salvataggio della riga compare *Vuoi aggiornare i listini?*. Nell'esempio rispondi
**No**: il prezzo di vendita c'è già.

### 3. Confronta i totali

In fondo alla scheda leggi 10 pezzi, **Imponibile** 280,00, **IVA** 61,60 e **Totale documento** 341,60. Devono coincidere con il
documento del fornitore. Se non tornano, fai doppio clic sulla riga sbagliata e correggila.

### 4. Quando arriva la fattura

Il carico muove la merce, non la contabilità. La fattura d'acquisto si registra dopo, partendo dal carico: così ritrovi quello che hai
ricevuto senza riscriverlo.

1. Apri [Controllo Merci in Entrata](../magazzino/controllo-merci.md) e cerca il carico.
2. Con **Num. Fattura** attribuisci al carico il numero della fattura.
3. Se vuoi confrontare quantità e prezzi con la fattura elettronica ricevuta, usa **Verifica Carichi**.
4. Premi **Contabilizza**: si apre la [prima nota](../contabilita/prima-nota.md), cioè la registrazione contabile, già compilata.
5. Controllala e salvala: la fattura è registrata.

## Controllo finale

1. Apri **Magazzino ▸ Interrogazione Articolo**.
2. In **Codice** scrivi *SEDIA01* e premi **Aggiorna**, se i dati non compaiono da soli.
3. In **Situazione per Deposito** leggi **Esistenza** 10.

## Che cosa può andare storto

| Che cosa succede | Che cosa fare |
| --- | --- |
| **Aggiungi Riga** è spento | Salva prima i dati del documento |
| *Anomala differenza tra data carico e data documento. Si prega di verificarne la correttezza. Vuoi continuare?* | Fra le due date passano più di 60 giorni: di solito è sbagliato l'anno. Premi **Correggi** |
| *Articolo Inesistente!* | Il codice non è in archivio. Con **Crea** lo crei al volo, con **Annulla** lo correggi |
| L'esistenza è aumentata nel deposito sbagliato | Apri la riga, cambia il **Deposito** e salva |
| La merce era stata ordinata | Usa **Da Ordine**: riporti le righe dell'ordine senza riscriverle. Vedi [Carico da Ordini](../magazzino/carico-ordini.md) |

Tutti i campi sono descritti in [Carico Merci](../magazzino/carico-merci.md).

**Prossimo passo:** [Emettere la prima fattura](prima-fattura.md).
