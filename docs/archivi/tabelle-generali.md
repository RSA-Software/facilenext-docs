---
title: Tabelle generali
description: "Categorie economiche, trasportatori, zone, comuni e nazioni."
percorso: Archivi ▸ Categorie Economiche, Trasportatori, Zone, Comuni, Nazioni
pagina: TrasportatoriView.vue
---

# Tabelle generali

Le piccole tabelle richiamate da clienti, fornitori e documenti.

!!! info "In sintesi"

    - **Dove si trova:** menu Archivi, una voce per tabella
    - **Quando si usa:** nella prima configurazione, poi quando serve una voce nuova

---

## A cosa serve

Servono a scegliere da un elenco invece di riscrivere. Per esempio, assegni a ogni cliente una zona e poi stampi il venduto di quella zona.

## Prima di cominciare

*Nessun prerequisito.*

## La schermata

![Tabelle generali: la schermata](../assets/img/archivi/tabelle-generali.png)

Ogni tabella è un elenco; la scheda si apre in una finestra. **Codice** e **Descrizione** sono sempre obbligatori e, dopo il salvataggio, il codice non si cambia.

## Categorie Economiche

Classifica clienti e fornitori: *GROSSISTI*, *PRIVATI*, *ENTI PUBBLICI*. La casella **Rivenditore** segnala chi compra per rivendere ed è solo informativa.

## Trasportatori

I vettori che consegnano la merce, da richiamare sui documenti di trasporto.

| Elemento | Descrizione |
|---|---|
| **Rag. Sociale 1 / Cognome** | Obbligatorio. |
| **Persona** | Fisica o giuridica. |
| **Rag. Sociale 2 / Nome** | Seconda parte del nome. |
| **Indirizzo**, **Città**, **Prov.**, **CAP**, **Nazione** | La sede. Città e nazione hanno la lente. |
| **Partita IVA**, **Codice Fiscale** | Dati fiscali. |
| **Telefono**, **Fax**, **Targa** | Recapiti e targa del mezzo abituale. |
| **N. Albo** | Iscrizione all'albo degli autotrasportatori. |
| **Albo Gestione Ambientale** | Solo per chi trasporta rifiuti, nel formato XX/123456. |

## Zone

Le aree in cui dividi clienti, fornitori e agenti: *NORD*, *CENTRO*, *PROVINCIA DI MILANO*.

## Comuni

I comuni italiani, con **CAP**, **Prov.**, **Regione**, **Cod. Cat.** (codice catastale), **Cod. Istat** e gli uffici competenti. Li usano le lenti accanto alle città.

Il comando **Scarica** aggiorna l'elenco dal servizio pubblico del RENTRI, il registro elettronico dei rifiuti: funziona solo se l'installazione è configurata con il certificato RENTRI.

## Nazioni

Gli stati esteri, per clienti e fornitori non italiani.

| Elemento | Descrizione |
|---|---|
| **Codice** | Una sigla di testo. |
| **Nazionalità** | Obbligatoria: *FRANCESE*. |
| **Nazione** | Il paese: *FRANCIA*. |
| **ISO Alpha-2** | La sigla di due lettere usata nella fattura elettronica. |
| **Codice ISO**, **Codice UNICO** | Codici numerici per le comunicazioni fiscali. |
| **Nazione UE** | Il paese è nell'Unione europea. |
| **Fiscalità Privilegiata** | Il paese ha un regime fiscale agevolato. |
| **Non Attiva** | Segna la nazione come non più in uso. Vale solo per Facile per Windows: in Facile Next la nazione resta negli elenchi. |

Questa tabella non ha la stampa.

## Pulsanti e comandi

I comandi degli elenchi sono descritti in [Finestra di lavoro](../introduzione/finestra-di-lavoro.md). In più:

| Comando | Effetto |
|---|---|
| **Scarica** (solo **Comuni**) | Aggiorna l'elenco dei comuni. |
| **Salva** ++f2++, **Annulla** | Nella finestra della scheda. |

## Come si fa

### Aggiungere una voce

1. Apri la tabella dal menu e premi **Aggiungi**: il codice è già proposto.
2. Scrivi la descrizione e gli altri dati.
3. Premi **Salva**: la voce entra nell'elenco e la finestra resta pronta per la successiva.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *In archivio esiste già un record con lo stesso codice.* | Il codice è già usato. | Scegline un altro. |
| *L'albo gestori ambientali deve avere : 2 Lettere / 6 numeri* | Formato errato nel trasportatore. | Scrivi, per esempio, `MI/123456`. |
| *Non è possibile eliminare il record.* | La voce è usata da clienti, fornitori o documenti. | Lasciala in archivio. |
| *Non è possibile eliminare il record: è ancora usato in &lt;archivio&gt; (&lt;codice&gt;).* | La nazione è usata da quell'anagrafica. | Lasciala e accendi **Non Attiva**. |

## Note

Nessuna nota.

## Vedi anche

- [Clienti](clienti.md)
- [Fornitori](fornitori.md)
- [Tabelle di magazzino](tabelle-magazzino.md)
