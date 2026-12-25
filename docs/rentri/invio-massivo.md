---
title: Invio Massivo Rentri
description: "Trasmette al RENTRI più movimenti del registro in una volta, in ordine di progressivo."
percorso: Rentri ▸ Registri Carico / Scarico ▸ Invio Massivo Rentri
pagina: InvioMassivoRentriView.vue
---

# Invio Massivo Rentri

Trasmette in sequenza i movimenti che scegli, partendo dal progressivo più basso.

!!! info "In sintesi"

    - **Dove si trova:** menu **Rentri** ▸ **Registri Carico / Scarico** ▸ **Invio Massivo Rentri**. Serve la licenza RENTRI
    - **Quando si usa:** quando i movimenti da inviare sono molti

---

## Prima di cominciare

- I movimenti devono essere completi: li controlli in [Gestione Movimenti](registro-movimenti.md).

## La schermata

<!-- SCHERMATA: rentri/invio-massivo -->

In alto **Data Inizio** (all'apertura sette giorni fa), **Data Fine**, **Registro** e **Visualizza Mov. inviati**, che aggiunge all'elenco quelli già trasmessi, compresi i respinti. La colonna **Sel.** contiene la spunta. Durante l'invio una barra mostra l'avanzamento.

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Invio** | Trasmette i movimenti spuntati, uno per volta. Si ferma al primo errore |
| **Ricevuta** | Scarica un file per ogni movimento spuntato. Si ferma al primo movimento senza esito |
| **Assegna Progressivi** | Numera i movimenti non ancora inviati |

## Come si fa

### Inviare più movimenti

1. Scegli il periodo e il **Registro**.
2. Premi **Assegna Progressivi**.
3. Spunta i movimenti nella colonna **Sel.**
4. Premi **Invio** e attendi *Invio completato!*.
5. Leggi gli esiti con **Scarica Esiti** in [Gestione Movimenti](registro-movimenti.md).

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Non è possibile eseguire operazioni in questo momento!* | Un invio è in corso | Attendi che finisca |
| *E' necessario selezionare almeno una riga!* | Nessuna spunta in **Sel.** | Spunta i movimenti |
| *Deve essere eseguita la numerazione dei Progressivi!* | Fra gli spuntati ce n'è uno senza progressivo | Premi **Assegna Progressivi** |
| *Il movimento è già stato inviato!* | Fra gli spuntati ce n'è uno in attesa di esito o già accettato | Togli la spunta. Un movimento respinto invece si può inviare di nuovo |
| *Il movimento non è stato inviato!* | Hai chiesto la ricevuta di un movimento senza esito | Invialo, o leggi prima l'esito in [Gestione Movimenti](registro-movimenti.md) |
| *Nessuna ricevuta trovata* | La ricevuta non è disponibile | Riprova dopo aver letto l'esito |

## Vedi anche

- [Gestione Movimenti](registro-movimenti.md)
