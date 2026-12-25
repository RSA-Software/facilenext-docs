---
title: Caricamento Prezzi
description: "Aggiornare i prezzi leggendo gli articoli uno dopo l'altro, creando quelli che mancano."
percorso: Archivi ▸ Articoli ▸ Caricamento Prezzi
pagina: CaricamentoPrezzi.vue
---

# Caricamento Prezzi

Una schermata veloce: leggi l'articolo, scrivi il prezzo, passi al successivo.

!!! info "In sintesi"

    - **Dove si trova:** Archivi ▸ Articoli ▸ Caricamento Prezzi
    - **Quando si usa:** per aggiornare i prezzi al volo con il lettore di codici a barre

---

## A cosa serve

Serve quando hai la merce davanti e vuoi solo mettere il prezzo. Se il codice non esiste, crea l'articolo con i dati essenziali.

Esempio: apri uno scatolone, leggi il codice a barre, scrivi il prezzo e premi ++f2++. Il cursore torna sul codice, pronto per l'articolo seguente.

## Prima di cominciare

- Il listino predefinito nella scheda della [ditta](ditte.md): il prezzo si scrive su quello.
- Le [aliquote IVA](aliquote-iva.md), per gli articoli nuovi.

## La schermata

![Caricamento Prezzi: la schermata](../assets/img/archivi/articoli-caricamento-prezzi.png)

In alto l'articolo, i prezzi e la classificazione; il titolo mostra il listino su cui lavori. Sotto c'è l'elenco **Caricati in questa sessione**.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Codice** | Codice o codice a barre, al massimo 15 caratteri. |
| **Descrizione** | Obbligatoria. |
| **Prezzo di listino** | Il nuovo prezzo. È bloccato se la ditta non ha un listino. |
| **In listino ora** | Il prezzo attuale. |
| **Ultimo acquisto**, **Esistenza** | Si leggono soltanto. |
| **Cod. Iva** | Obbligatoria sugli articoli nuovi. |
| **Un. Misura**, **Cat. Merc.**, **Reparto**, **Marchio**, **Stagione**, **Gruppo**, **Sottogruppo** | La classificazione. Gruppo e sottogruppo si scelgono con la lente. |
| **Precedente**, **Nuovo prezzo**, **Esito** | Nell'elenco: il prezzo prima e dopo, e se l'articolo è stato **Creato** o **Aggiornato**. |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Salva** ++f2++ | Registra articolo e prezzo e prepara il successivo. |
| **Svuota** ++esc++ | Pulisce i campi senza salvare. |
| **Pulisci elenco** | Svuota l'elenco della sessione. I prezzi restano. |

## Come si fa

### Caricare una serie di prezzi

1. Leggi il codice a barre, o scrivi il codice.
2. Scrivi il **Prezzo di listino**.
3. Premi ++f2++: la riga compare nell'elenco e il codice torna vuoto.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Articolo non trovato: verra' creato con questo codice.* | Il codice è nuovo. | Compila i dati e salva, oppure premi **Svuota** se hai sbagliato a leggere. |
| *Nessun listino impostato sulla ditta* | Manca il listino predefinito. | Impostalo in [Ditte](ditte.md). |
| *Indicare il codice articolo.* | Manca il codice. | Scrivilo. |
| *Il codice articolo contiene un carattere non ammesso ( ? _ % &#42; &#92; / . ).* | Il codice nuovo ha un carattere vietato. | Toglilo. |
| *Indicare la descrizione.* | Manca la descrizione. | Scrivila. |
| *Indicare l'aliquota IVA.* | Manca l'aliquota. | Sceglila. |
| *Codice inesistente.* | Un codice della classificazione non esiste. | Usa la lente. |

## Note

Un codice a barre letto male crea un articolo nuovo: controlla l'**Esito** nell'elenco.

## Vedi anche

- [Gestione Listini](listini-vendita.md)
- [Prezzi e fornitori dell'articolo](articolo-prezzi.md)
