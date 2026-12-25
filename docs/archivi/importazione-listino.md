---
title: Importazione Listino
description: "Caricare articoli e prezzi dai file dei fornitori nei formati riconosciuti."
percorso: Archivi ▸ Listini Vendita ▸ Importazione Listino
pagina: ImportazioneListinoView.vue
---

# Importazione Listino

Legge i listini di alcuni fornitori e aggiorna articoli e prezzi.

!!! info "In sintesi"

    - **Dove si trova:** Archivi ▸ Listini Vendita ▸ Importazione Listino
    - **Quando si usa:** quando un fornitore ti manda il listino in uno di questi formati

---

## A cosa serve

Ogni formato ha regole proprie: alcuni creano anche gli articoli, altri aggiornano solo quelli che hai. Se il tuo fornitore non è in elenco, usa l'importazione da foglio di [Gestione Listini](listini-vendita.md) o quella di [Listini Fornitori](listini-fornitori.md).

## Prima di cominciare

- Il file del fornitore.
- Per Ariete e Biondan, il deposito e l'aliquota predefiniti nella [ditta](ditte.md).
- Il permesso di modificare i listini.

## La schermata

![Importazione Listino: la schermata](../assets/img/archivi/importazione-listino.png)

A sinistra **Quale listino**, l'elenco dei formati. A destra i campi richiesti dal formato e il file. Dopo l'importazione compare il riepilogo.

## Campi e indicatori

| Formato | File | Che cosa fa |
|---|---|---|
| **Angaisa** | .txt | Cerca gli articoli dal codice del fornitore e registra i prezzi come variazioni alla data di validità del file. Si applicano con [Apporta Variazioni](apporta-variazioni.md). |
| **Ariete** | .csv | Crea o aggiorna gli articoli e scrive due prezzi: uno sul listino scelto, l'altro su quello successivo. |
| **Biondan** | .txt | Crea o aggiorna gli articoli, con `B-` davanti ai codici corti, e scrive il prezzo sul listino scelto. |
| **Fenapro** | .mrc | Importa marchi, articoli e codici a barre. I prezzi futuri diventano variazioni. |
| **Renault** | .txt | Aggiorna solo gli articoli che hai già, sul listino della ditta. Dove c'è una fascia di sconto scrive il prezzo scontato sul listino 3. |

**Flex**, **Monthblanc** e i due formati **Tabacchi** sono in elenco sotto **Non disponibili sul web**: non si possono importare da qui.

| Elemento | Descrizione |
|---|---|
| **Listino** | Dove scrivere i prezzi. Per Ariete e Biondan da 1 a 3; per Fenapro, vuoto importa tutti e tre. |
| **Fornitore**, **Marchio** | Con Angaisa restringono la ricerca degli articoli; con Ariete e Biondan si assegnano agli articoli importati. |
| **File da importare** | Il file. Dopo la scelta leggi quante righe contiene. |
| **Testata del listino** | Solo Angaisa: fornitore, nome del listino e data di validità. |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Importa** | Legge il file e aggiorna i listini. Si accende dopo aver scelto il file. |

## Come si fa

### Importare un listino

1. Clicca il formato a sinistra.
2. Scegli il **Listino** e, se richiesti, fornitore e marchio.
3. Scegli il file.
4. Premi **Importa** e conferma.
5. Leggi il riepilogo **Importazione conclusa**, con le righe non importate e il motivo.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Scelga il file da importare.* | Manca il file. | Sceglilo. |
| *Indichi il listino su cui importare.* | Manca il listino. | Sceglilo. |
| *Il listino deve essere compreso fra 1 e 3.* | Il formato accetta solo i primi tre. | Cambia listino. |
| *Impossibile leggere il file.* | Il file è rovinato o aperto altrove. | Chiudilo e riprova. |
| *Valuta Listino diversa dall'Euro! Impossibile importare il listino.* | Il file Angaisa non è in euro. | Chiedi al fornitore un file in euro. |
| *La data di validità è già arrivata. Confermi la variazione dei Listini?* | I prezzi Angaisa sono già in vigore. | **Apporta** per applicarli subito, **Più tardi** per farlo dopo. |

## Note

- Con **Apporta** si applicano tutte le variazioni in attesa fino a quella data, non solo quelle del file.
- L'importazione non si annulla: i prezzi precedenti vengono sostituiti.

## Vedi anche

- [Apporta Variazioni](apporta-variazioni.md)
- [Gestione Listini](listini-vendita.md)
