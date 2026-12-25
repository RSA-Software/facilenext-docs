---
title: Aliquote Iva
description: "I codici IVA: aliquote, esenzioni, nature e trattamento in liquidazione, con i totali dell'anno."
percorso: Archivi ▸ Aliquote Iva
pagina: AliquoteIvaView.vue
---

# Aliquote Iva

Contiene i codici IVA da usare su articoli, documenti e registrazioni, e ne mostra i totali.

!!! info "In sintesi"

    - **Dove si trova:** Archivi ▸ Aliquote Iva
    - **Quando si usa:** nella prima configurazione, quando cambia un'aliquota o serve una nuova esenzione

---

## A cosa serve

Ogni codice dice quale percentuale applicare o, se l'operazione è senza IVA, per quale motivo. Per esempio, per vendere a un cliente estero serve un codice di tipo *NON IMPONIBILE* con la sua **natura**: la sigla (N1, N2.1, N3…) che la fattura elettronica richiede quando l'IVA non è addebitata.

## Prima di cominciare

- Le indicazioni del commercialista per i codici senza IVA: tipo, natura e riferimento di legge.

## La schermata

![Aliquote Iva: la schermata](../assets/img/archivi/aliquote-iva.png)

L'elenco mostra **Codice**, **Descrizione**, **Natura** e **% Aliquota**. La scheda ha due linguette: **Generale** e, per i codici già salvati, **Totali IVA**.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Codice**, **Descrizione** | Obbligatori. |
| **Tipo IVA** | IMPONIBILE, ESENTE, NON IMPONIBILE, NON SOGGETTO, RITENUTA D'ACCONTO, ESCLUSE EX ART. 15, REGIME DEL MARGINE, REVERSE CHARGE e gli altri previsti. |
| **Natura** | Compare solo per i tipi che la prevedono e propone solo le sigle adatte. Cambiando tipo si aggiorna da sola. |
| **Reparto Cassa** | Il reparto del registratore di cassa per questa aliquota. |
| **Cod. Aggancio** | Codice di riconoscimento negli scambi di dati. |
| **Riferimento Normativo** | L'articolo di legge da riportare in fattura, fino a 100 caratteri. |
| **Aliquota** | La percentuale IVA. |
| **Indeducibile** | La percentuale di IVA che non puoi detrarre. |
| **Rit. Acconto**, **Imponibile Rit. Acconto**, **Cassa Profes.** | Percentuali per le parcelle dei professionisti. |
| **Codice IVA principale per l'aliquota** | Il codice che il programma privilegia quando cerca per aliquota. |
| **Omaggi**, **Beni non destinati alla rivendita** | Segnalano l'uso particolare del codice. |
| **Calcolo Enasarco**, **Sui valori dell'anno precedente** | Per le fatture degli agenti di commercio. La seconda vale solo con la prima accesa. |
| **Escludi da Comunicazioni IVA** | Tiene il codice fuori dalle comunicazioni. |
| **Escludi da Liquid. IVA riga VP2**, **Escludi da Liquid. IVA riga VP3** | Tolgono il codice dalle righe operazioni attive (VP2) e passive (VP3) della liquidazione. Disponibili solo per i tipi con natura. |

Nella linguetta **Totali IVA** scegli il **Periodo** (anno, trimestre o mese) e leggi una riga per ogni sezione contabile. I trimestri non compaiono se la ditta liquida l'IVA ogni mese.

## Pulsanti e comandi

I comandi dell'elenco sono descritti in [Finestra di lavoro](../introduzione/finestra-di-lavoro.md).

| Comando | Effetto |
|---|---|
| **Salva** ++f2++ | Registra il codice. |
| **Annulla** | Chiude senza salvare. |

## Come si fa

### Creare un codice senza IVA

1. Premi **Aggiungi** e scrivi la **Descrizione**.
2. Scegli il **Tipo IVA**: compare la **Natura**.
3. Scegli la natura indicata dal commercialista.
4. Scrivi il **Riferimento Normativo** e lascia l'**Aliquota** a zero.
5. Premi **Salva**: il codice si può usare nei documenti.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Nessun totale da mostrare per questo codice IVA.* | Nel periodo non ci sono registrazioni con questo codice. | Cambia **Periodo**. |
| *Il totale d'anno non coincide con la somma dei mesi* | I totali memorizzati non quadrano fra loro. | Esegui il [ricalcolo](../utility/ricalcolo.md). |
| *Non è possibile eliminare il record.* | Il codice è già stato usato. | Lascialo in archivio. |

## Note

!!! warning "Non cambiare l'aliquota di un codice già usato"

    Se la legge cambia l'aliquota, crea un codice nuovo: quello vecchio serve ancora per i documenti già emessi e per le note di credito che li riguardano.

I totali sono in sola lettura: li aggiorna la prima nota a ogni registrazione.

## Vedi anche

- [Liquidazione IVA](../contabilita/liquidazione-iva.md)
- [Causali contabili](causali-contabili.md)
- [Articoli](articoli.md)
