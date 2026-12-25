---
title: Operazioni Speciali
description: "Le operazioni da comunicare ai fini IVA che non sono registrate in prima nota."
percorso: "Contabilità ▸ Comunicazione Operaz. ▸ Operazioni Speciali"
pagina: SpecialiView.vue
---

# Operazioni Speciali

Registra a mano le operazioni rilevanti ai fini IVA che non passano dalla prima nota ma vanno comunicate.

!!! info "In sintesi"

    - **Dove si trova:** Contabilità ▸ Comunicazione Operaz. ▸ Operazioni Speciali.
    - **Quando si usa:** quando il consulente ti chiede di comunicare un'operazione che non hai in prima nota.

---

## A cosa serve

Per esempio, devi comunicare una nota di variazione che rettifica una fattura dell'anno scorso e che non è fra le registrazioni: la inserisci qui con gli estremi della fattura rettificata.

## Prima di cominciare

- Il [cliente](../archivi/clienti.md) o il [fornitore](../archivi/fornitori.md) con i dati fiscali completi.

## La schermata

![Operazioni Speciali: la schermata](../assets/img/contabilita/operazioni-speciali.png)

L'elenco delle operazioni con intestatario, documento e importi; la scheda si apre con **Aggiungi** o **Modifica**.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Codice** | Numero dell'operazione. |
| **Operazione con** | Cliente o fornitore. |
| **Nazione**, **Partita IVA**, **Codice Fiscale** | Dall'anagrafica, in sola lettura. |
| **Data Registrazione** | Dal 2010 in poi. |
| **Num. Documento**, **Data Documento** | Estremi del documento. |
| **Mod. Pagamento** | Importo non frazionato, frazionato o corrispettivi periodici. |
| **Nota di Variazione** | Fa comparire gli estremi della fattura rettificata e il tipo di variazione (CREDITO o DEBITO). |
| **Imponibile**, **IVA**, **Totale Documento** | Il totale è calcolato. |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Aggiungi**, **Modifica**, **Elimina** | Gestiscono le operazioni. |
| **Stampa** | Stampa un intervallo di codici e di date. |

## Come si fa

### Registrare un'operazione

1. Premi **Aggiungi**.
2. Scegli **Operazione con** e l'intestatario.
3. Compila data, documento e importi.
4. Se è una rettifica, spunta **Nota di Variazione** e indica la fattura d'origine.
5. Salva: l'operazione compare in elenco.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Indicare il codice della registrazione.* | Codice mancante. | Scrivilo. |
| *Indicare il cliente.* / *Indicare il fornitore.* | Intestatario mancante. | Sceglilo. |
| *Il numero documento e' obbligatorio per i titolari di Partita IVA !* / *Il numero documento e' obbligatorio in presenza di fattura !* | Manca il numero: serve sempre, salvo i privati italiani, i fornitori italiani e le note di variazione. | Scrivilo. |
| *La data della fattura da rettificare e' obbligatoria !* | Nota di variazione incompleta. | Indica la data. |
| *La data della fattura da rettificare non puo' essere dello stesso anno o successiva alla data di registrazione !* | Qui si rettificano solo fatture di anni precedenti. | Controlla le date. |
| *Il totale del documento non puo' essere zero.* | Importi vuoti. | Compilali. |
| *I dati del titolare sono mancanti: va inserito fra i destinatari dell'anagrafica.* | Persona fisica straniera senza i dati del titolare. | Aggiungili fra i destinatari dell'anagrafica. |
| *Non ci sono operazioni speciali da stampare.* | Nessuna operazione nell'archivio. | Nessuna azione. |

## Note

Queste operazioni non entrano nei registri IVA né nei saldi.

## Vedi anche

- [Spesometro](spesometro.md)
- [Gestione Prima Nota](prima-nota.md)
