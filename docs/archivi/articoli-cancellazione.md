---
title: Cancellazione Articoli
description: "Eliminare in blocco gli articoli che non servono più."
percorso: Archivi ▸ Articoli ▸ Cancellazione Articoli
pagina: CancellazioneArticoli.vue
---

# Cancellazione Articoli

Cancella in due tempi gli articoli scelti con i filtri.

!!! info "In sintesi"

    - **Dove si trova:** Archivi ▸ Articoli ▸ Cancellazione Articoli
    - **Quando si usa:** per ripulire l'archivio dagli articoli fermi

---

## A cosa serve

La prima cancellazione segna gli articoli come eliminati, e si possono ancora recuperare. La seconda toglie dall'archivio quelli già segnati, se non sono usati da nessuna parte.

Esempio: scegli gli articoli a zero, senza vendite né acquisti da tre anni, e li segni. Dopo qualche mese ripeti l'operazione e li rimuovi.

## Prima di cominciare

- Una copia di sicurezza recente degli archivi.

## La schermata

<!-- SCHERMATA: archivi/articoli-cancellazione -->

In alto i filtri, sotto l'anteprima con i contatori **Esaminati**, **Selezionati**, **Marcati cancellati**, **Rimossi** e **Saltati**.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Codice**, **Descrizione**, **Gruppo**, **Sottogruppo** | Accettano `*` (qualsiasi testo) e `?` (un carattere). |
| **Aliquota IVA**, **Cat. merceologica**, **Reparto**, **Marchio**, **Stagione**, **Fornitore** | La classificazione. |
| **Deposito** | Il deposito di cui guardare l'esistenza. |
| **Solo con esistenza fino a** | Esclude gli articoli con più pezzi. |
| **Nessuna vendita dopo il**, **Nessun acquisto dopo il** | Tengono solo gli articoli fermi da quella data. |
| **Stato** | **attivo** o **già marcato**. |
| **Esito** | **da cancellare**, **marcato cancellato**, **rimosso** o **non rimovibile** con il motivo. |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Anteprima** | Mostra gli articoli che verrebbero cancellati. |
| **Cancella** | Cancella. Si accende dopo un'anteprima con risultati. |

## Come si fa

### Cancellare gli articoli fermi

1. Imposta i filtri.
2. Premi **Anteprima** e controlla l'elenco.
3. Senza cambiare i filtri, premi **Cancella**.
4. Premi **Continua**, poi **Cancella definitivamente**: un messaggio riassume l'esito.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Nessun articolo soddisfa i criteri impostati.* | I filtri sono troppo stretti. | Allargali. |
| *Codice inesistente.* | Un codice del filtro non esiste. | Usa la lente. |
| *Confermi la cancellazione di &lt;numero&gt; articoli?* | Prima conferma. | **Continua** solo se il numero è quello atteso. |
| *La procedura non e reversibile. Procedere?* | Seconda conferma. | **Cancella definitivamente**. |
| *Marcati cancellati: &lt;numero&gt; - rimossi: &lt;numero&gt; - non rimovibili: &lt;numero&gt;.* | È l'esito. | Per i non rimovibili leggi il motivo nell'elenco. |

## Note

!!! warning "Ripeti l'anteprima se cambi un filtro"

    **Cancella** usa i filtri che vedi in quel momento, non quelli dell'anteprima: dopo una modifica cancelleresti articoli diversi da quelli in elenco. <!-- DA VERIFICARE: difetto segnalato, togliere l'avviso dopo la correzione -->

- Gli articoli con movimenti, documenti, promozioni o inventari non si rimuovono.
- L'elenco mostra al massimo 500 righe, ma la cancellazione vale per tutti gli articoli selezionati.
- Gli articoli solo segnati si recuperano dalla [scheda](articolo-scheda.md).

## Vedi anche

- [Articoli](articoli.md)
- [Scheda dell'articolo](articolo-scheda.md)
