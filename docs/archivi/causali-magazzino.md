---
title: Causali Magazzino
description: "Le regole con cui ogni movimento aggiorna esistenze, venduto, acquistato e valori."
percorso: Archivi ▸ Magazzino ▸ Causali Magazzino
pagina: CausaliMagazzinoView.vue
---

# Causali Magazzino

Dice al programma che cosa succede in magazzino a ogni movimento: se la merce entra o esce e quali contatori cambiano.

!!! info "In sintesi"

    - **Dove si trova:** Archivi ▸ Magazzino ▸ Causali Magazzino
    - **Quando si usa:** nella prima configurazione e quando serve un tipo di movimento nuovo

---

## A cosa serve

Ogni movimento porta una **causale**, cioè il suo motivo: vendita, acquisto, reso, trasferimento. Per esempio, la vendita è uno SCARICO verso un CLIENTE che toglie dall'**Esistenza** e aggiunge alla **Venduta**. Le causali di uso automatico (vendite, acquisti, produzione) si scelgono poi in [Ditte](ditte.md).

## Prima di cominciare

- I [depositi](depositi.md), se la causale trasferisce merce.

## La schermata

![Causali Magazzino: la schermata](../assets/img/archivi/causali-magazzino.png)

L'elenco mostra **Codice**, **Descrizione**, **Relazione**, **Tipo**, **Al Deposito** e **Causale Dep.** La scheda si apre in una linguetta propria.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Codice**, **Descrizione** | Obbligatori. |
| **Relazione** | Con chi avviene il movimento: CLIENTE, FORNITORE o NIENTE. |
| **Tipo Movimento** | CARICO (entra) o SCARICO (esce). |
| **Al Deposito** | Nei trasferimenti, il deposito di arrivo. |
| **Causale** | Nei trasferimenti, la causale del movimento che entra nel deposito di arrivo. |
| **Centro di Costo**, **Commessa**, **Dettaglio** | Se chiederli sulla riga: INVISIBILE, FACOLTATIVO, OBBLIGATORIO. |
| **Matricole** | NON GESTITE, FACOLTATIVE, OBBLIGATORIE. |
| **Tipo Mov. Ministero** | Solo con la gestione farmaceutica: come comunicare il movimento al Ministero della Salute. |
| **Aggiorna Data Inventario** | Il movimento aggiorna la data d'inventario dell'articolo. |
| **Movimentazione Interna** | Il movimento non è una vendita né un acquisto e resta fuori dal venduto delle statistiche. |
| **Gestione Merce in Transito** | La merce resta in transito finché non arriva. |
| **Escludi da Statistiche Web** | Il movimento non entra nelle statistiche. |

I **progressivi** sono i contatori dell'articolo. Per ognuno scegli **=** (non cambia), **+** (somma) o **−** (sottrae).

| Gruppo | Contatori |
|---|---|
| Quantità | **Esistenza**, **Lavorazione**, **Cali e Scarti**, **Altri Car. Clienti**, **Altri Car. Fornitori**, **Altri Scar. Clienti**, **Altri Scar. Fornitori**, **Impegnata**, **Acquistata**, **Venduta**, **Resa da Clienti**, **Resa a Fornitori**, **Rimanenza Iniziale**, **Venduto Periodo** |
| Valore | **Impegnato**, **Acquistato**, **Venduto**, **Reso da Clienti**, **Reso a Fornitori**, **Rimanenza Iniziale** |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Salva** ++f2++ | Registra la causale. |
| **Elenco** | Torna all'elenco. |

I comandi dell'elenco sono descritti in [Finestra di lavoro](../introduzione/finestra-di-lavoro.md).

## Come si fa

### Creare una causale di vendita

1. Nell'elenco premi **Aggiungi**.
2. Scrivi la **Descrizione**, scegli **Relazione** CLIENTE e **Tipo Movimento** SCARICO.
3. Nelle quantità metti **−** su **Esistenza** e **+** su **Venduta**.
4. Nei valori metti **+** su **Venduto**.
5. Premi **Salva**: la causale compare nell'elenco.

### Creare un trasferimento fra depositi

1. Crea la causale di arrivo: **Tipo Movimento** CARICO, **+** su **Esistenza**, **Movimentazione Interna** accesa.
2. Crea la causale di partenza: SCARICO, **−** su **Esistenza**, **Movimentazione Interna** accesa.
3. In quella di partenza indica **Al Deposito** e, in **Causale**, la causale di arrivo.
4. Premi **Salva**: un solo movimento scarica un deposito e carica l'altro.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *In archivio esiste già un record con lo stesso codice.* | Hai scritto un codice già usato. | Scegline un altro. |
| *Il codice &lt;numero&gt; non era più disponibile: i dati sono stati salvati con il codice &lt;numero&gt;.* | Mentre compilavi, un altro utente ha usato il codice proposto. | Prendi nota del codice nuovo. |
| *Non è possibile eliminare il record.* | La causale è usata in movimenti, documenti, scontrini, carichi, clienti o altre causali. | Lasciala in archivio. |

## Note

!!! warning "I movimenti già registrati non cambiano"

    Se modifichi i contatori di una causale già usata, la regola nuova vale solo da quel momento. Per riallineare esistenze e progressivi esegui il [ricalcolo](../utility/ricalcolo.md).

- Il programma non segnala le combinazioni incoerenti, come un CARICO che sottrae dall'**Esistenza**: ricontrolla i segni prima di salvare.

## Vedi anche

- [Depositi](depositi.md)
- [Movimenti](../magazzino/movimenti.md)
- [Ditte](ditte.md)
