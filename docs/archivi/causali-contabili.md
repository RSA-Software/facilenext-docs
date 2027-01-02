---
title: Causali Contabili
description: "I modelli di registrazione della prima nota: registro IVA, richieste e righe già pronte."
percorso: Archivi ▸ Contabilità ▸ Causali Contabili
pagina: CausaliContabiliView.vue
---

# Causali Contabili

Definisce i modelli con cui si registra in prima nota: registro, dati richiesti e conti da movimentare.

!!! info "In sintesi"

    - **Dove si trova:** Archivi ▸ Contabilità ▸ Causali Contabili
    - **Quando si usa:** nella prima configurazione e quando serve un tipo di registrazione nuovo

---

## A cosa serve

La **causale contabile** compila quasi tutta la registrazione al posto tuo. Per esempio, con la causale *FATTURA DI ACQUISTO* scegli il fornitore e scrivi gli importi: il programma sa già che va nel registro acquisti e su quali conti mettere merce, IVA e debito.

## Prima di cominciare

- Mastri, conti e sottoconti nel [Piano dei conti](piano-dei-conti.md).
- Le [sezioni](sezioni.md), se le usi.

## La schermata

![Causali Contabili: la schermata](../assets/img/archivi/causali-contabili.png)

L'elenco mostra **Codice**, **Descrizione** e **Registro**. La scheda ha i riquadri **Causale**, **Richieste in registrazione**, **Opzioni** e **Righe contabili**.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Codice**, **Descrizione** | Obbligatori. La descrizione arriva a 30 caratteri. |
| **Cod. Aggancio** | Codice di riconoscimento negli scambi di dati. |
| **Registro Fiscale** | Dove finisce la registrazione: SOLO LIBRO GIORNALE, REG. ACQUISTI, REG. FATTURE EMESSE, REG. CORRISPETTIVI, REG. FATTURE IN SOSPENSIONE, REG. ACQUISTI CEE, REG. FATTURE EMESSE CEE. |
| **Relazione** | CLIENTE, FORNITORE o NESSUNO. Si sceglie solo con **1 - SOLO LIBRO GIORNALE**; negli altri casi la decide il registro. |
| **Sezione** | La sezione proposta. Facoltativa. |
| **Tipo Documento** | FATTURA, NOTA DI CREDITO, NOTA DI DEBITO e gli altri tipi previsti. |
| **Centro di Costo**, **Commessa**, **Dettagli** | Se chiederli: INVISIBILE, FACOLTATIVO, OBBLIGATORIO. |
| **Causale Libera** | La registrazione non segue uno schema fisso: i conti si scelgono di volta in volta. |
| **Causale IVA** | Sola lettura: la decide il registro. |
| **Bene Dest.to Rivendita** | L'acquisto riguarda merce da rivendere. |
| **Nota Variazione** | La causale registra note di variazione. |
| **Richiesta Allegati su Registrazione** | Chiede di allegare il documento. |
| **Iva di Cassa D.L. 185/2008**, **Iva di Cassa D.L. 83/2012**, **Inc./Pag. con Esigibilita' IVA** | Per chi versa l'IVA all'incasso. Se ne sceglie una sola. |
| **Split Payment - IVA versata dal committente art. 17-ter D.P.R. 633/72** | L'IVA la versa il cliente, di solito un ente pubblico. |
| **Disabilita Gestione Scadenze** | La registrazione non crea scadenze. |

Ogni **riga contabile** (fino a 20) dice quale conto muovere:

| Elemento | Descrizione |
|---|---|
| **Mastro**, **Conto**, **Sottoconto** | Il conto. Doppio clic o barra spaziatrice aprono la ricerca. Sui mastri clienti e fornitori conto e sottoconto sono bloccati: arrivano dall'anagrafica. |
| **Imputazione** | Quale importo mettere: MANUALE, il totale imponibile, il totale IVA, il totale della registrazione, la ritenuta d'acconto e altri. Per la ritenuta servono due righe con *19 - RITENUTA D'ACCONTO*: il mastro fornitori in **D** e il conto Erario c/ritenute in **A**; l'importo arriva dalla fattura elettronica passiva. |
| **D/A** | Dare o avere. |

## Pulsanti e comandi

I comandi dell'elenco sono descritti in [Finestra di lavoro](../introduzione/finestra-di-lavoro.md). Nella finestra: **Salva** ++f2++ e **Annulla**.

## Come si fa

### Creare la causale di una fattura di acquisto

1. Premi **Aggiungi** e scrivi la **Descrizione**.
2. Scegli **Registro Fiscale** *2 - REG. ACQUISTI* e **Tipo Documento** *FATTURA*.
3. Prima riga: il mastro fornitori, imputazione *4 - VALORE ASSOLUTO TOTALE REGISTRAZIONE*, **A**.
4. Seconda riga: il conto degli acquisti, imputazione *2 - VALORE ASSOLUTO TOTALE IMPONIBILE*, **D**.
5. Terza riga: il conto dell'IVA a credito, imputazione *3 - VALORE ASSOLUTO TOTALE IVA*, **D**.
6. Premi **Salva**: la causale si può usare in prima nota.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Non e' possibile selezionare piu' di un'opzione per l'IVA per Cassa!* | Hai acceso due opzioni di IVA per cassa. | Lasciane una. |
| *Riga &lt;numero&gt;: manca il conto.* / *Riga &lt;numero&gt;: manca il sottoconto.* | Riga incompleta. | Completa il conto. Il conto banche può restare senza sottoconto. |
| *Riga &lt;numero&gt;: manca l'imputazione.* / *Riga &lt;numero&gt;: manca Dare / Avere.* | Riga incompleta. | Scegli il valore mancante. |
| *Non è possibile eliminare il record.* | La causale è usata in prima nota, documenti, clienti o fornitori. | Lasciala in archivio. |

## Note

Le causali che il programma usa da solo, per esempio per contabilizzare le vendite, si scelgono in [Ditte](ditte.md), scheda **Parametri Contabili**.

## Vedi anche

- [Prima nota](../contabilita/prima-nota.md)
- [Piano dei conti](piano-dei-conti.md)
- [Aliquote Iva](aliquote-iva.md)
