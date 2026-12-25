---
title: Banche
description: "Le banche dell'azienda e quelle d'appoggio di clienti e fornitori, con le coordinate bancarie."
percorso: Archivi ▸ Banche
pagina: BancheView.vue
---

# Banche

Raccoglie le banche con cui lavori: le tue e quelle d'appoggio di clienti e fornitori.

!!! info "In sintesi"

    - **Dove si trova:** Archivi ▸ Banche
    - **Quando si usa:** prima di emettere ricevute bancarie o bonifici, e quando apri un conto nuovo

---

## A cosa serve

La banca si richiama con il codice nelle anagrafiche, sui documenti e nelle scadenze. Per esempio, registri la tua banca con l'IBAN e la indichi nella scheda della ditta: le ricevute bancarie (**RI.BA.**, gli effetti che la banca incassa per te) vengono presentate lì.

## Prima di cominciare

- Il sottoconto della banca nel [Piano dei conti](piano-dei-conti.md), se vuoi collegarlo alla contabilità.

## La schermata

![Banche: la schermata](../assets/img/archivi/banche.png)

L'elenco mostra **Codice**, **Descrizione**, **Indirizzo**, **Città**, **ABI**, **CAB** e **IBAN**. La scheda si apre in una finestra con i riquadri **Anagrafica**, **Coordinate bancarie** e **Contabilità**.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Codice** | Obbligatorio. Il programma propone il primo libero e puoi scriverne un altro; dopo il salvataggio non si cambia. |
| **Descrizione** | Obbligatoria. Il nome della banca. |
| **Indirizzo**, **Città**, **Prov.**, **CAP**, **Telefono** | La filiale. La lente accanto alla città cerca fra i comuni e riempie anche provincia e CAP. |
| **Cod. Azienda**, **Dipendenza** | I codici con cui la banca identifica la tua azienda e la filiale. |
| **CIN**, **ABI**, **CAB**, **Num. Conto**, **Sportello** | Le coordinate nazionali del conto. |
| **IBAN**, **Swift (BIC)** | Le coordinate internazionali. |
| **Sottoconto** | Il conto contabile della banca. La lente propone solo i sottoconti del mastro e del conto banche indicati in [Ditte](ditte.md). |

## Pulsanti e comandi

I comandi dell'elenco (**Aggiungi**, **Modifica**, **Duplica**, **Elimina**, **Stampa**, esportazioni) sono descritti in [Finestra di lavoro](../introduzione/finestra-di-lavoro.md).

| Comando | Effetto |
|---|---|
| **Salva** ++f2++ | Registra la banca. Dopo un inserimento la finestra resta aperta, pronta per la banca successiva. |
| **Annulla** | Chiude senza salvare. |

## Come si fa

### Inserire una banca

1. Premi **Aggiungi**.
2. Scrivi la **Descrizione** e scegli la **Città** con la lente.
3. Scrivi l'**IBAN** e le altre coordinate.
4. Premi **Salva**: compare *I dati sono stati correttamente salvati!* e la banca entra nell'elenco.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *In archivio esiste già un record con lo stesso codice.* | Hai scritto un codice già usato. | Scegline un altro. |
| *Il codice &lt;numero&gt; non era più disponibile: i dati sono stati salvati con il codice &lt;numero&gt;.* | Mentre compilavi, un altro utente ha usato il codice proposto. | Prendi nota del codice nuovo. |
| *L'IBAN non supera il controllo del carattere di verifica: potrebbe esserci un errore di battitura. Vuoi salvare lo stesso?* | L'IBAN contiene quasi certamente un errore. | Premi **Correggi** e confrontalo con quello della banca. **Salva** lo registra com'è. |
| *Non è possibile eliminare il record.* | La banca è usata da clienti, fornitori, scadenze o documenti. | Lasciala in archivio. |

## Note

- Se manca il codice o la descrizione, **Salva** non mostra messaggi: porta il cursore sul campo da compilare.
- Un sottoconto inesistente viene tolto dal campo appena esci.

## Vedi anche

- [Pagamenti](pagamenti.md)
- [Ditte](ditte.md)
