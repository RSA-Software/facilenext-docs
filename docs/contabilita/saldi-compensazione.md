---
title: Saldi Compensazione Clienti/Fornitori
description: "I soggetti che sono insieme clienti e fornitori, con i due saldi affiancati."
percorso: "Contabilità ▸ Saldi Compensazione Clienti/Fornitori"
pagina: SaldiCompensazioneView.vue
---

# Saldi Compensazione Clienti/Fornitori

Affianca il saldo da cliente e il saldo da fornitore dello stesso soggetto e calcola la differenza.

!!! info "In sintesi"

    - **Dove si trova:** Contabilità ▸ Saldi Compensazione Clienti/Fornitori.
    - **Quando si usa:** prima di concordare una compensazione fra crediti e debiti.

---

## A cosa serve

Alcune ditte comprano da te e ti vendono. Per esempio, ROSSI SRL ti deve 1.000 euro come cliente e tu gliene devi 400 come fornitore: qui trovi i due saldi sulla stessa riga e i 600 euro che restano.

La schermata non registra nulla: la scrittura di compensazione si fa in [Gestione Prima Nota](prima-nota.md).

## Prima di cominciare

- Il [cliente](../archivi/clienti.md) e il [fornitore](../archivi/fornitori.md) devono essere collegati fra loro nell'anagrafica. Senza il collegamento il soggetto non compare, anche se la partita IVA è la stessa.

## La schermata

![Saldi Compensazione Clienti/Fornitori: la schermata](../assets/img/contabilita/saldi-compensazione.png)

Una griglia senza filtri, con le colonne del cliente, quelle del fornitore e la differenza; in fondo i totali.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| Gruppo **Cliente** | **Codice**, **Ragione Sociale**, **Partita IVA**, **Saldo**. |
| Gruppo **Fornitore** | Le stesse colonne. Se il cliente è collegato a più fornitori compare *MULTIPLI FORNITORI* e il saldo è la somma di tutti. |
| **Saldo Compensaz.** | Quanto resta dopo aver compensato i due saldi. |
| **Totale Clienti**, **Totale Fornitori**, **Saldo Compensaz.** | Totali in fondo. |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Aggiorna** | Rilegge i saldi. |
| **Stampa** | Stampa l'elenco. |
| **Esp. Excel** | Esporta l'elenco. |

## Come si fa

### Compensare un credito con un debito

1. Trova il soggetto nella griglia e annota i due saldi.
2. Premi **Stampa** se ti serve una copia da far firmare.
3. Registra la compensazione in [Gestione Prima Nota](prima-nota.md).
4. Torna qui e premi **Aggiorna**: i saldi risultano ridotti.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Nessun soggetto che sia insieme cliente e fornitore con saldi da compensare.* | Nessun collegamento fra clienti e fornitori, oppure saldi a zero. | Controlla il collegamento nelle anagrafiche. |
| *Nessun soggetto da esportare.* | L'elenco è vuoto. | Nessuna azione. |

## Note

Nessuna nota.

## Vedi anche

- [Scheda Cliente](scheda-cliente.md)
- [Scheda Fornitore](scheda-fornitore.md)
