---
title: RENTRI
description: "Registro di carico e scarico dei rifiuti, formulari cartacei e digitali e trasmissione al portale RENTRI."
percorso: Rentri
pagina: DashboardRentri.vue
---

# RENTRI

Da quest'area tieni il registro dei rifiuti, prepari i formulari che li accompagnano e trasmetti gli uni e gli altri al portale RENTRI.

!!! info "In sintesi"

    - **Dove si trova:** menu **Rentri**; il riepilogo è alla voce **Dashboard Rentri**
    - **Quando si usa:** ogni volta che un rifiuto viene prodotto, ricevuto, trasportato o avviato a recupero o smaltimento

---

## A cosa serve

Il menu compare solo con la **licenza RENTRI**. Quattro termini tornano in tutte le pagine:

- **RENTRI**, Registro Elettronico Nazionale per la Tracciabilità dei Rifiuti, è il portale pubblico che riceve i movimenti dei rifiuti e i formulari. Facile Next gli invia i dati e ne legge gli esiti.
- **Registro di carico e scarico** è l'elenco numerato dei movimenti: un **carico** quando il rifiuto entra o viene prodotto, uno **scarico** quando esce o viene lavorato. Un'azienda può avere più registri.
- **FIR**, Formulario di Identificazione del Rifiuto, è il documento che accompagna il rifiuto durante il trasporto: dice chi lo produce, chi lo trasporta, chi lo riceve, che rifiuto è e quanto ne viaggia. Può essere **cartaceo** (si compila, si vidima e si stampa) o **digitale** (si compila e si firma sul portale).
- **EER**, Elenco Europeo dei Rifiuti, è la classificazione da cui si prende il codice di ogni rifiuto.

**Vidimare** un formulario vuol dire farsi assegnare dal portale il numero ufficiale, preso da un **blocco**, cioè da una serie di numeri intestata all'azienda.

## Prima di cominciare

- Il collegamento al portale (certificato e dati dell'azienda) lo configura l'assistenza. Finché manca, gli invii vengono rifiutati.
- Scarica dal portale le [tabelle RENTRI](anagrafiche.md): registri, unità locali, blocchi e codifiche.
- In [Clienti](../archivi/clienti.md) compila la linguetta **Rentri** di produttori, trasportatori e destinatari: **Albo Gestori Ambientali**, **Numeri Autorizzazione**, **Tipo Autorizzazione**.
- Per firmare i [formulari digitali](fir-digitale.md) con le credenziali, chi firma deve averne di valide sul portale RENTRI.

Il lavoro segue di solito quest'ordine:

1. Prepara il formulario, cartaceo o digitale.
2. Dal formulario crea il movimento nel registro, oppure scrivilo a mano.
3. Assegna i progressivi e invia i movimenti al portale.
4. Scarica gli esiti e correggi i movimenti respinti.
5. A fine periodo genera il registro cronologico e mandalo in conservazione.

| Pagina | Che cosa ci trovi |
|---|---|
| [Gestione Movimenti](registro-movimenti.md) | I movimenti del registro: inserimento, invio, esiti, rettifiche, annullamenti, stampa |
| [Invio Massivo Rentri](invio-massivo.md) | L'invio di più movimenti in una volta |
| [Conservazione Registro Cronologico](conservazione-registro.md) | Il file del registro, la validazione e la conservazione |
| [Gestione FIR Emessi](fir-emessi.md) | I formulari cartacei preparati da te |
| [Gestione FIR Ricevuti](fir-ricevuti.md) | I formulari cartacei emessi da altri |
| [Copie dei FIR cartacei](copie-fir-cartaceo.md) | Le copie caricate sul portale e quelle da confermare |
| [Gestione FIR Digitale](fir-digitale.md) | I formulari digitali, la firma, la trasmissione e le copie |
| [Tabelle Rentri](anagrafiche.md) | Registri, unità locali, blocchi, causali e codifiche |

## Dashboard Rentri

<!-- SCHERMATA: rentri/dashboard-rentri -->

La voce **Dashboard Rentri** mostra due riquadri di sola lettura.

| Elemento | Descrizione |
|---|---|
| **FIR Emessi** | I formulari cartacei del **Blocco** scelto: **FIR Totali**, **Da Vidimare**, **In Attesa di Vidimazione**, **Vidimati**, **Annullati** |
| **Movimenti Registro** | I movimenti del registro scelto: **Movimenti Totali**, **Inviati**, **Non Inviati**, **In Attesa**, **Accettati**, **Respinti** |
| **Quantità per codice EER** | Per ogni tipo di rifiuto, le quantità di scarico e di carico, con la destinazione e il totale. Senza dati compare *Nessun movimento* |

Se **Non Inviati** o **Respinti** non sono a zero, apri [Gestione Movimenti](registro-movimenti.md).

## Vedi anche

- [Impostazioni](../utility/impostazioni.md)
- [Glossario](../appendici/glossario.md)
