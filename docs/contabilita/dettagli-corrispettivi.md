---
title: Dettagli Corrispettivi
description: "Aggiunge a un corrispettivo il codice fiscale di chi ha comprato e l'importo."
percorso: "Contabilità ▸ Comunicazione Operaz. ▸ Dettagli Corrispettivi"
pagina: DettagliCorrispettiviView.vue
---

# Dettagli Corrispettivi

Aggiunge a un corrispettivo già registrato il codice fiscale e l'importo dei clienti da comunicare.

!!! info "In sintesi"

    - **Dove si trova:** Contabilità ▸ Comunicazione Operaz. ▸ Dettagli Corrispettivi.
    - **Quando si usa:** quando nell'incasso della giornata c'è una vendita da comunicare con il nome del cliente.

---

## A cosa serve

I corrispettivi sono gli incassi al pubblico, registrati in un unico totale. Per esempio, nell'incasso di oggi c'è una vendita importante a un privato: scegli il corrispettivo e aggiungi un'integrazione con il suo codice fiscale e l'importo.

## Prima di cominciare

- Il corrispettivo registrato in [Gestione Prima Nota](prima-nota.md), nel registro Corrispettivi.

## La schermata

![Dettagli Corrispettivi: la schermata](../assets/img/contabilita/dettagli-corrispettivi.png)

In alto il corrispettivo scelto; sotto la griglia **Integrazioni**; in fondo il totale delle integrazioni.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Num. Rif. Int.** | Il numero della registrazione. La lente, il doppio clic o la barra spaziatrice aprono **Elenco Corrispettivi**. |
| **Data Reg.**, **Tot. Corrispettivo** | Data e totale del corrispettivo. |
| **Codice**, **Codice Fiscale**, **Importo** | I dati dell'integrazione. |
| **Noleggio / Leasing** | Il tipo di veicolo, solo per queste attività. |
| **Tipo Pag.** | Solo per gli esercizi precedenti al 2012. |
| **Tot. Integrazioni** | La somma delle integrazioni. |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Nuova** | Aggiunge un'integrazione. |
| **Modifica** | Corregge quella selezionata. |
| **Stampa** | Stampa le integrazioni di un periodo. |
| **Elimina** | Cancella quella selezionata, dopo conferma. |

## Come si fa

### Aggiungere un'integrazione

1. Scegli il corrispettivo con la lente di **Num. Rif. Int.**
2. Premi **Nuova**.
3. Scrivi **Codice Fiscale** e **Importo** e salva: la riga compare nella griglia e il totale si aggiorna.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Il movimento non esiste, non e’ del registro Corrispettivi o non e’ della tua sezione.* | Numero errato. | Sceglilo dall'elenco. |
| *Selezionare un movimento.* / *Selezionare un'integrazione.* | Niente di selezionato. | Fai la scelta. |
| *Codice Fiscale non Valido ! Vuoi Continuare ?* | Il codice fiscale non supera il controllo. | **Correggi**; **Continua** solo se è giusto. |
| *Indicare l'importo dell'integrazione.* | Importo a zero. | Scrivilo. |
| *Il totale delle integrazioni supera il totale dei corrispettivi ! Vuoi Continuare ?* | Le integrazioni superano l'incasso. | Controlla gli importi. |
| *Le integrazioni superano il totale del corrispettivo* | Avviso in fondo alla schermata. | Controlla gli importi. |
| *La data iniziale non può essere antecedente al 01/07/2011 !* | Stampa di un periodo troppo vecchio. | Cambia la data. |
| *La data finale non può precedere quella iniziale.* | Date invertite. | Correggile. |

## Note

Il programma non controlla da quale importo una vendita vada comunicata: lo decidi tu.

## Vedi anche

- [Gestione Prima Nota](prima-nota.md)
- [Spesometro](spesometro.md)
