---
title: Tabelle Rentri
description: "Registri, unità locali, blocchi, causali e codifiche del RENTRI: che cosa contengono e come si scaricano dal portale."
percorso: Rentri ▸ Tabelle Rentri
pagina: RegistriView.vue
---

# Tabelle Rentri

Gli elenchi che movimenti e formulari usano per i loro codici. Quasi tutti si scaricano dal portale.

!!! info "In sintesi"

    - **Dove si trova:** menu **Rentri** ▸ **Tabelle Rentri**. Serve la licenza RENTRI
    - **Quando si usa:** alla prima configurazione, e quando sul portale cambia qualcosa: un registro nuovo, un blocco nuovo

---

## Come si scaricano

1. Apri la tabella dal menu.
2. Premi **Scarica**: il programma legge i dati dal portale e l'elenco si aggiorna.

Le codifiche hanno sempre le stesse tre colonne: **Id**, **Code** (il codice ufficiale) e **Nome** (il significato). Sono dati del portale: non modificarli.

!!! warning "Attenzione al doppio clic"

    Nelle codifiche non ci sono **Aggiungi** e **Modifica**, ma il doppio clic su una riga apre lo stesso la scheda di modifica. Chiudila senza salvare.

<!-- SCHERMATA: rentri/anagrafiche -->

## Registri

I registri di carico e scarico aperti sul portale. Con **Scarica** li aggiorni; non si aggiungono da qui.

La scheda mostra i dati del registro (**Identificativo**, **Descrizione**, date di creazione e chiusura, sito, attività, **Stato**, **Uso Locale**) e lascia scrivere un solo campo, **Ultimo Movimento Cartaceo**: il numero dell'ultima registrazione fatta su carta, da cui parte la numerazione del 2025. Compilalo e premi **SALVA** prima di [assegnare i progressivi](registro-movimenti.md).

## Unità Locali

Le sedi operative dell'azienda iscritte al portale: **Iscritti Sito**, **Iscritti Operatore**, **Data Iscrizione**, **Denominazione Operatore**, **Nome**, **Sede Legale**. Con **Scarica** le aggiorni. La scheda contiene anche indirizzo e attività svolte.

## Attività

I tipi di attività che un operatore può svolgere sui rifiuti.

## Blocchi

Le serie di numeri da cui il portale prende il numero dei [formulari](fir-emessi.md). L'elenco mostra **Blocco**, **Descrizione**, **Disattivato**, il soggetto intestatario, **Data Creazione** e **Numero Fir Vidimati**. Con **Scarica** li aggiorni; non si aggiungono da qui.

## Caratteristiche di Pericolo

I codici che dicono perché un rifiuto è pericoloso. Si indicano nei movimenti e nei formulari.

## Causali Operazioni

Le causali ufficiali di carico e scarico, da scegliere in ogni [movimento](registro-movimenti.md).

## Causali Movimenti

È l'unica tabella che scrivi tu: dice quali registrazioni creare quando premi **MOVIMENTI** in un [formulario digitale](fir-digitale.md). Ogni causale ne prevede una o due.

| Elemento | Descrizione |
|---|---|
| **Codice**, **Descrizione** | Il nome della causale |
| **Identificativo Registro Mov. 1**, **Identificativo Registro Mov. 2** | Il registro in cui scrivere |
| **Causale Oper.** | La causale del movimento |
| **Op. di Recup. Smalt.** | L'operazione di recupero o smaltimento |

1. Premi **Aggiungi** e scrivi la **Descrizione**.
2. Compila **Operazione N.1** e, se serve una seconda registrazione, **Operazione N.2**. I codici si cercano con doppio clic o barra spaziatrice.
3. Premi **Salva**: la causale compare nell'elenco.

## Causali di Respingimento

I motivi per cui un destinatario respinge un carico.

## Classi ADR

Le classi di pericolo per il trasporto, usate nei formulari.

## Classificazione RAEE

Le categorie dei rifiuti da apparecchiature elettriche ed elettroniche.

## Codici EER

I codici che identificano il tipo di rifiuto. La colonna **Pericolosità** segnala quelli pericolosi. Se il codice finisce in 99, la descrizione si può completare nel movimento e nel formulario.

## Materiali

I materiali che si ottengono dal recupero, usati con la causale M.

## Operazioni di Recupero

Le operazioni di recupero (R) e di smaltimento (D).

## Provenienza

L'origine del rifiuto, per esempio urbano o speciale.

## Stato Fisico

Se il rifiuto è solido, liquido o altro.

## Tipi Respingimento

In quale misura il carico è stato respinto. Si indica nella parte **Esito** del [movimento](registro-movimenti.md).

## Tipi Trasporti Transfrontalieri

I tipi di trasporto da e verso l'estero.

## Tipologia Autorizzazioni

I tipi di autorizzazione, da indicare nella linguetta **Rentri** dei [clienti](../archivi/clienti.md).

## Vedi anche

- [Gestione Movimenti](registro-movimenti.md)
- [Gestione FIR Digitale](fir-digitale.md)
