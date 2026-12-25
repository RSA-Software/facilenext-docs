---
title: Depositi
description: "I magazzini e i punti vendita in cui si trova la merce, con le esclusioni da web, inventario e stampe."
percorso: Archivi ▸ Magazzino ▸ Depositi
pagina: DepositiView.vue
---

# Depositi

Elenca i luoghi in cui tieni la merce: magazzini, negozi, furgoni.

!!! info "In sintesi"

    - **Dove si trova:** Archivi ▸ Magazzino ▸ Depositi
    - **Quando si usa:** nella prima configurazione e quando apri un magazzino o un punto vendita

---

## A cosa serve

Le giacenze sono separate per deposito. Per esempio, con i depositi *SEDE* e *NEGOZIO* sai quanti pezzi hai in ciascuno e puoi trasferirli dall'uno all'altro. Il deposito usato di solito si indica in [Ditte](ditte.md).

## Prima di cominciare

- Il fornitore in [Fornitori](fornitori.md), se il deposito si rifornisce dal centro di distribuzione (CEDI).

## La schermata

![Depositi: la schermata](../assets/img/archivi/depositi.png)

L'elenco mostra **Codice**, **Descrizione**, **Registro**, **Telefono 1** e **Telefono 2**. La scheda si apre in una finestra.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Codice** | Obbligatorio, da 1 a 255. |
| **Descrizione** | Obbligatoria. |
| **Registro Doc.** | Il registro, cioè la numerazione separata, dei documenti di questo deposito. **(nessuno)** usa quello generale. |
| **Telefono 1**, **Telefono 2** | Recapiti. |
| **Fornitore**, **Destinazione** | Nel riquadro **Rifornimento dal CEDI**: chi rifornisce il deposito e a quale indirizzo consegna. La destinazione si sceglie dopo il fornitore. |
| **Visibilità Web** | Le giacenze non vengono mandate al negozio online. Sui depositi nuovi è già accesa. |
| **Interrogazione da Web** | Il deposito non compare nella consultazione delle giacenze. |
| **Esportazione P.V.** | Resta fuori dall'esportazione ai punti vendita. |
| **Inventario**, **Magazzino** | Non entra nelle stampe d'inventario o di magazzino. |
| Riquadro **Punto Vendita** | Solo con la licenza per supermercati: codice del punto vendita e opzioni di importazione. |
| **Cod. Sito NSIS** | Solo con la gestione farmaceutica: il codice ministeriale del sito logistico. |

Le cinque caselle da **Visibilità Web** a **Magazzino** stanno nel riquadro **Escludi da**: accenderle **toglie** il deposito da quella funzione.

## Pulsanti e comandi

I comandi dell'elenco sono descritti in [Finestra di lavoro](../introduzione/finestra-di-lavoro.md).

| Comando | Effetto |
|---|---|
| **Salva** ++f2++ | Registra il deposito. |
| **Annulla** | Chiude senza salvare. |

## Come si fa

### Aprire un deposito nuovo

1. Premi **Aggiungi** e scrivi la **Descrizione**.
2. Se il deposito vende online, spegni **Visibilità Web**.
3. Premi **Salva**: il deposito si può scegliere nei movimenti.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *In archivio esiste già un record con lo stesso codice.* | Hai scritto un codice già usato. | Scegline un altro. |
| *Il codice &lt;numero&gt; non era più disponibile: i dati sono stati salvati con il codice &lt;numero&gt;.* | Mentre compilavi, un altro utente ha usato il codice proposto. | Prendi nota del codice nuovo. |
| *Non è possibile eliminare il record.* | Il deposito compare in movimenti, documenti o causali. | Lascialo in archivio. |

## Vedi anche

- [Causali Magazzino](causali-magazzino.md)
- [Interrogazione articolo](../magazzino/interrogazione-articolo.md)
