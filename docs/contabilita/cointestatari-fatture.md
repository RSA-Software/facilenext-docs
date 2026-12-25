---
title: Cointestatari Fatture
description: "Gli altri soggetti a cui è intestata una fattura emessa."
percorso: "Contabilità ▸ Comunicazione Operaz. ▸ Cointestatari Fatture"
pagina: CointestatariView.vue
---

# Cointestatari Fatture

Registra gli altri soggetti a cui è intestata una fattura emessa, oltre al cliente principale.

!!! info "In sintesi"

    - **Dove si trova:** Contabilità ▸ Comunicazione Operaz. ▸ Cointestatari Fatture.
    - **Quando si usa:** quando una fattura è intestata a più persone.

---

## A cosa serve

Per esempio, una fattura è intestata a due comproprietari: il primo è il cliente della registrazione, il secondo lo aggiungi qui con i suoi dati fiscali.

## Prima di cominciare

- La fattura registrata in [Gestione Prima Nota](prima-nota.md).

## La schermata

![Cointestatari Fatture: la schermata](../assets/img/contabilita/cointestatari-fatture.png)

In alto il riquadro della fattura, sotto la griglia **Cointestatari**.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Num. Rif. Int.** | Il numero della registrazione; si cerca con la lente, il doppio clic o la barra spaziatrice. |
| **Data Reg.**, **Num. Fattura**, **Data Fattura** | Estremi della fattura. |
| **Persona** | FISICA o GIURIDICA: cambia i campi del nome. |
| **Codice Fiscale**, **Partita IVA** | Dati fiscali del cointestatario. |
| **Cognome** e **Nome**, oppure **Rag. Soc. 1** e **Rag. Soc. 2** | Il nominativo. |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Nuovo** | Aggiunge un cointestatario. |
| **Modifica** (o doppio clic) | Corregge quello selezionato. |
| **Stampa** | Stampa un intervallo di codici e di date. |
| **Elimina** | Cancella quello selezionato, dopo conferma. |

## Come si fa

### Aggiungere un cointestatario

1. Scegli la fattura con la lente di **Num. Rif. Int.**
2. Premi **Nuovo**.
3. Scegli **Persona** e compila i dati.
4. Salva: il nominativo compare nella griglia e la scheda resta pronta per il successivo.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Il movimento non e' una fattura emessa, oppure e' una nota di variazione, oppure e' di un'altra sezione.* | Registrazione non adatta. | Scegli una fattura emessa. |
| *Codice Fiscale non Valido ! Vuoi Continuare ?* | Il codice fiscale non supera il controllo. | **Annulla** e correggilo; **Continua** solo se è giusto. |
| *Eliminare il cointestatario &lt;codice&gt; ?* | Conferma di cancellazione. | Conferma solo se sei sicuro. |
| *Non ci sono cointestatari da stampare.* | Archivio vuoto. | Nessuna azione. |
| *Indicare la data iniziale.* / *La data finale non puo' essere precedente a quella iniziale.* | Periodo di stampa errato. | Correggilo. |

## Note

Nessuna nota.

## Vedi anche

- [Gestione Prima Nota](prima-nota.md)
