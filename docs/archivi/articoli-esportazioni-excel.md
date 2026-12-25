---
title: Esportazioni su Excel
description: "Estrarre articoli, scorte, esistenze e listini in un foglio di calcolo."
percorso: Archivi ▸ Articoli ▸ Esportazioni su Excel
pagina: EsportazioniExcel.vue
---

# Esportazioni su Excel

Prepara quattro tipi di elenco pronti da aprire con Excel.

!!! info "In sintesi"

    - **Dove si trova:** Archivi ▸ Articoli ▸ Esportazioni su Excel
    - **Quando si usa:** quando ti servono i dati degli articoli in un foglio

---

## A cosa serve

Ogni tracciato, cioè ogni insieme di colonne, risponde a una domanda diversa. Per sapere quanto hai in ogni deposito e quanto hai venduto nell'ultimo anno, per esempio, scegli il secondo.

## Prima di cominciare

*Nessun prerequisito.*

## La schermata

![Esportazioni su Excel: la schermata](../assets/img/archivi/articoli-esportazioni-excel.png)

In alto tracciato e filtri; sotto, le righe estratte.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **ESISTENZA, SCORTA MIN/MAX** | Per ogni deposito: scorta minima, scorta massima ed esistenza, con i totali. |
| **ESISTENZA, SCORTA MIN, Q.TA VENDUTA** | Come sopra, con il venduto di un anno al posto della scorta massima. |
| **FORNITORI, MARCHIO, GRUPPO, SOTTOG., ULT. PREZZO ACQ., LISTINI** | Fornitori, classificazione, ultimo costo e i primi tre listini. |
| **LISTINO 2 - LISTINO 3 - ESISTENZE DEPOSITI** | Listini 2 e 3 con sconti e utile, ed esistenza per deposito. |
| **Deposito** | Vuoto vale per tutti. |
| **Ordinamento** | **Casuale**, **Codice** o **Descrizione**. |
| **Visibilità web** | **Tutti**, **Solo pubblicati sul web** o **Solo non pubblicati**. |
| **Escludi i marcati cancellati** | Lascia fuori gli articoli segnati come eliminati. |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Estrai** | Legge gli articoli e li mostra. |
| **Esporta su Excel** | Salva le righe mostrate nel file `anagrafica_articoli.xlsx`. |
| **Azzera filtri** | Svuota i criteri. |

## Come si fa

### Esportare le esistenze

1. Scegli il tracciato e i filtri.
2. Premi **Estrai** e controlla le righe.
3. Premi **Esporta su Excel**: il file arriva fra i download del browser.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Nessun articolo soddisfa i criteri impostati.* | I filtri sono troppo stretti. | Allargali. |
| *Gli articoli che soddisfano il filtro sono &lt;numero&gt;: l'estrazione si ferma ai primi &lt;numero&gt;. Restringa il filtro per averli tutti.* | Il limite è 20.000 articoli. | Esporta a gruppi. |
| *Deposito inesistente.* | Il codice del deposito non esiste. | Usa la lente. |

## Note

Nessuna nota.

## Vedi anche

- [Stampe Articoli](articoli-stampe.md)
- [Gestione Listini](listini-vendita.md)
