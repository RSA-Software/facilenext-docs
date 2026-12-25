---
title: Sconti e gruppi fornitori
description: "Due tabelle: i nomi degli sconti dei fornitori e i gruppi in cui riunirli."
percorso: Archivi ▸ Fornitori
pagina: ScontiFornitoriView.vue
---

# Sconti e gruppi fornitori

Due piccole tabelle di classificazione, da compilare una volta e usare poi con i fornitori.

!!! info "In sintesi"

    - **Dove si trova:** Archivi ▸ Fornitori, voci **Tabella Sconti Fornitori** e **Gruppi Fornitori**
    - **Quando si usa:** all'inizio, prima di classificare i fornitori

---

## Tabella Sconti Fornitori

L'elenco dei **nomi** degli sconti che i fornitori concedono: *premio di fine anno*, *contributo espositori*, *sconto logistico*. Qui non si scrivono percentuali.

![Sconti e gruppi fornitori: la schermata](../assets/img/archivi/sconti-fornitori.png)

| Elemento | Descrizione |
|---|---|
| **Codice** | Numero che identifica lo sconto. Dopo il salvataggio non cambia. |
| **Descrizione** | Il nome, obbligatorio, fino a 30 caratteri. |
| **Metodo** | Normale, Primario o Secondario: è una classificazione. |

<!-- DA VERIFICARE: in quale schermata di Facile Next si richiama la Tabella Sconti Fornitori? Nel programma web non risulta usata altrove. -->

## Gruppi Fornitori

I gruppi in cui riunire i fornitori, per esempio *ALIMENTARI* o *IMBALLAGGI*. Un fornitore può stare in più gruppi: si assegnano nella linguetta **Gruppi** della [scheda del fornitore](fornitori.md).

![Sconti e gruppi fornitori: la schermata](../assets/img/archivi/gruppi-fornitori.png)

| Elemento | Descrizione |
|---|---|
| **Codice** | Numero che identifica il gruppo. |
| **Descrizione** | Il nome del gruppo, obbligatorio. |

## Come si fa

### Aggiungere una voce

1. Premi **Aggiungi**.
2. Controlla il **Codice** e scrivi la **Descrizione**.
3. Premi **Salva**. La finestra si svuota con il codice successivo, pronta per un'altra voce.

### Stampare la tabella

1. Premi **Stampa**.
2. Se vuoi, limita i codici e scegli l'**Ordinamento**. In **Filtro Descrizione** usa l'asterisco: `*PREMIO*` trova chi contiene PREMIO.
3. Premi **Stampa** nella finestra. L'elenco si apre in PDF.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *I dati sono stati correttamente salvati!* | La voce è registrata. | Niente. |
| *In archivio esiste già un record con lo stesso codice.* | Il codice è già usato. | Scrivine un altro. |
| *Non è possibile eliminare il record.* | Il gruppo è ancora usato. | Toglilo prima dai fornitori che lo usano. |

## Note

Nella **Tabella Sconti Fornitori** la descrizione viene salvata in maiuscolo.

## Vedi anche

- [Gestione Fornitori](fornitori.md)
