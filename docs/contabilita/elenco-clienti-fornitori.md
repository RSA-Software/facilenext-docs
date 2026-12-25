---
title: Elenco Clienti e Fornitori
description: "I totali IVA dell'anno per cliente e per fornitore, con il controllo di partita IVA e codice fiscale."
percorso: "Contabilità ▸ Elenco Clienti e Fornitori"
pagina: ElencoClientiFornitori.vue
---

# Elenco Clienti e Fornitori

Riassume per ogni cliente e fornitore gli importi IVA dell'anno e segnala le anagrafiche da correggere.

!!! info "In sintesi"

    - **Dove si trova:** Contabilità ▸ Elenco Clienti e Fornitori.
    - **Quando si usa:** per controllare i dati prima di preparare gli elenchi annuali.

---

## A cosa serve

Per esempio, a inizio anno apri la pagina **Errori**: trovi il fornitore con la partita IVA mancante, fai doppio clic sulla sua riga nell'elenco e correggi l'anagrafica.

## Prima di cominciare

- Le registrazioni IVA dell'anno in [Prima nota](prima-nota.md), con la data del documento.

## La schermata

![Elenco Clienti e Fornitori: la schermata](../assets/img/contabilita/elenco-clienti-fornitori.png)

Tre pagine, **Clienti**, **Fornitori** ed **Errori**, ciascuna con il numero di righe; in fondo i totali. L'indicazione *A.P.* significa anni precedenti.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Codice**, **Descrizione**, **Partita IVA**, **Codice Fiscale** | Dati anagrafici. |
| **Imponibile**, **Imposta**, **Totale**, **Non Imponibile**, **Esente**, **IVA non Esposta** | Importi dell'anno. |
| Colonne **A.P.** | Gli stessi importi riferiti agli anni precedenti. |
| Riga evidenziata | L'anagrafica ha un errore. |
| **Tipo**, **Codice**, **Rigo**, **Descrizione** (pagina **Errori**) | Chi ha l'errore, a quale riga e quale. |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Aggiorna** | Rilegge i totali. |
| **Esp. Excel** | Esporta clienti, fornitori ed errori, un foglio ciascuno. |
| Doppio clic su una riga | Apre l'anagrafica. |

## Come si fa

### Correggere gli errori

1. Apri la pagina **Errori** e annota codice e problema.
2. Torna su **Clienti** o **Fornitori** e fai doppio clic sulla riga.
3. Correggi l'anagrafica e salva.
4. Premi **Aggiorna**: l'errore sparisce.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *MANCA PARTITA IVA* / *PARTITA IVA NON VALIDA* | Dato assente o errato. | Correggi l'anagrafica. |
| *MANCA IL CODICE FISCALE* / *CODICE FISCALE NON VALIDO* | Dato assente o errato. | Correggi l'anagrafica. |
| *PARTITA IVA DUPLICATA CON &lt;tipo&gt; &lt;codice&gt; - RIGO &lt;numero&gt;* | Due anagrafiche con la stessa partita IVA. | Controlla quale è giusta. |
| *CODICE FISCALE DUPLICATO CON &lt;tipo&gt; &lt;codice&gt; - RIGO &lt;numero&gt;* | Stesso codice fiscale. | Controlla quale è giusta. |
| *Ci sono registrazioni senza la data del documento: non entrano nell'elenco finché non vengono corrette.* | Registrazioni incomplete, elencate sotto con il numero. | Aggiungi la data in prima nota. |
| *Nessun dato da esportare.* | Elenco vuoto. | Controlla l'anno della ditta. |

## Note

L'anno è quello di esercizio della ditta. Per la stampa degli elenchi vedi [Stampe Contabili](stampe-contabili.md).

## Vedi anche

- [Clienti](../archivi/clienti.md)
- [Fornitori](../archivi/fornitori.md)
