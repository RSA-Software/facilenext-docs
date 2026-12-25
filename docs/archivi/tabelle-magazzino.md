---
title: Tabelle di magazzino
description: "Categorie, reparti, unità di misura, marchi e le altre tabelle con cui si classificano gli articoli."
percorso: Archivi ▸ Magazzino
pagina: CategorieMerceologicheView.vue
---

# Tabelle di magazzino

Le tabelle con cui classifichi gli articoli.

!!! info "In sintesi"

    - **Dove si trova:** Archivi ▸ Magazzino, una voce per tabella
    - **Quando si usa:** prima di inserire gli articoli

---

## A cosa serve

Una buona classificazione permette di cercare, stampare e analizzare per gruppo. Per esempio, con la categoria *BIBITE* e il marchio assegnati agli articoli vedi il venduto di una marca di bibite in pochi clic.

Non serve compilarle tutte: scegli quelle utili alla tua attività. Alcune sono pensate per un settore (calzature, librerie, ortofrutta).

## Prima di cominciare

*Nessun prerequisito.*

## La schermata

![Tabelle di magazzino: la schermata](../assets/img/archivi/tabelle-magazzino.png)

Ogni tabella è un elenco; la scheda si apre in una finestra. **Codice** e **Descrizione** sono sempre obbligatori e, dopo il salvataggio, il codice non si cambia. Dove non è indicato altro, la tabella ha solo questi due campi.

## Categorie Merceologiche

Il raggruppamento principale degli articoli: *PANE*, *BIBITE*, *DETERSIVI*.

| Elemento | Descrizione |
|---|---|
| **Abbreviativo** | Sigla per le stampe strette. |
| **Cod. Trasferimento** | Il codice della categoria negli scambi con altre sedi. |
| **% Ricarico 1**, **% Ricarico 2**, **% Ricarico 3** | Percentuali di ricarico della categoria. |
| **Escludi WEB** | La categoria non compare sul sito. |
| **Posizione POS** | L'ordine del tasto sulla cassa touch. |
| **Vedi su Touch** | Su quali casse mostrarla: punto vendita (POS), ristorazione (RISTO), entrambe o nessuna. |
| **Colore Sfondo (iniziale)**, **Colore Sfondo (finale)**, **Colore Testo** | L'aspetto del tasto. |
| **Turno**, **Stampante** | Con la licenza ristorazione: turno di uscita e stampante delle comande. **Stampante** c'è anche sulle altre installazioni. |
| **Sconti e provvigioni** | Nove righe **% Sconto** / **% Provvigione**: la provvigione dell'agente secondo lo sconto concesso. |
| **Cod. Articolo**, **Suffisso** | Solo con la licenza ortofrutta. |

## Famiglie

Un raggruppamento libero degli articoli, da usare come preferisci accanto alla categoria.

## Unità di Misura

Come si contano gli articoli: pezzi, chili, metri.

| Elemento | Descrizione |
|---|---|
| **Abbreviazione** | La sigla sui documenti: *KG*, *PZ*. |
| **Coef. Moltip.** | Per quanto moltiplicare la quantità scritta. Con 1 vale così com'è. |
| **Riporta Colli** | Mette i colli uguali alla quantità. |
| **Kg per Unità**, **Conta nei Pezzi** | Solo con la licenza ortofrutta: servono ai totali dei report. |

## Stagioni

*PRIMAVERA-ESTATE 2027*, *AUTUNNO-INVERNO*. Ha in più il **Cod. Trasferimento**.

## Marchi

Le marche degli articoli. **Stock Ecommerce** decide se esporre le giacenze del marchio sul sito.

## Reparti

I reparti del negozio, collegati a quelli del registratore di cassa.

| Elemento | Descrizione |
|---|---|
| **Reparto Cassa** | Il numero del reparto sul registratore. |
| **Reparto Cassa 2** | Un secondo numero di reparto. |
| **Cod. Trasferimento** | Il codice negli scambi con altre sedi. |
| **Non Fiscale** | Le righe di questo reparto non vanno sullo scontrino fiscale. |

!!! warning "Non Fiscale"

    Accendila solo per ciò che non è una vendita. Le righe escluse non risultano nei corrispettivi inviati dalla cassa.

## Colori Fornitore

Il colore con il nome usato dal fornitore, più il **Colore Base** a cui corrisponde.

## Tipi di Tomaia

Per le calzature: *PELLE*, *CAMOSCIO*, *TELA*.

## Tipi di Tessuto

Per l'abbigliamento: *COTONE*, *LANA*.

## Settori

Il settore di appartenenza: *UOMO*, *DONNA*, *BAMBINO*.

## Tipi di Fondo

Per le calzature: *CUOIO*, *GOMMA*.

## Colori Interni

I colori con i nomi che usi tu.

## Gruppi Calibri

Per l'ortofrutta: i gruppi di pezzatura.

## Gruppi Articoli

Un raggruppamento degli articoli, da dettagliare con i sottogruppi.

## Sottogruppi

Il secondo livello sotto i gruppi articoli.

## Banconi

I banchi di vendita: *SALUMERIA*, *PESCHERIA*.

## Categorie Fiscali

La classificazione fiscale degli articoli soggetti a registri particolari.

## Autori

Per le librerie: gli autori dei libri.

## Case Editrici

Per le librerie: gli editori.

## Periodi

Periodi di riferimento da assegnare agli articoli.

## Tipi Contenitori

Bottiglie, fusti, taniche. **Capacità (lt)** indica i litri.

## Tipi Involucro

Gli imballaggi: *SCATOLA*, *SACCHETTO*.

## Materiali

Il materiale dell'articolo: *LEGNO*, *ACCIAIO*.

## Pulsanti e comandi

I comandi degli elenchi, compresa la **Stampa** con intervallo di codici, sono descritti in [Finestra di lavoro](../introduzione/finestra-di-lavoro.md). Nella finestra: **Salva** ++f2++ e **Annulla**.

## Come si fa

### Compilare una tabella

1. Apri la tabella dal menu e premi **Aggiungi**: il codice è già proposto.
2. Scrivi la **Descrizione** e gli altri campi.
3. Premi **Salva**: la finestra resta aperta, pronta per la voce successiva.
4. Finito, premi **Annulla**: nell'elenco trovi le voci inserite.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *In archivio esiste già un record con lo stesso codice.* | Il codice è già usato. | Scegline un altro. |
| *Non è possibile eliminare il record.* | La voce è assegnata ad articoli o documenti. | Lasciala, oppure cambia prima gli articoli che la usano. |

## Note

[Causali Magazzino](causali-magazzino.md) e [Depositi](depositi.md) hanno una pagina propria. I gruppi taglie sono in [Taglie e colori](../settori/taglie.md), i vuoti a rendere in [Vuoti](../settori/vuoti.md).

## Vedi anche

- [Articoli](articoli.md)
- [Tabelle generali](tabelle-generali.md)
