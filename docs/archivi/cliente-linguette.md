---
title: Le altre linguette del cliente
description: "Fidelity, destinazioni, persone, contabilità, documenti, attività e dati RENTRI nella scheda del cliente."
percorso: Archivi ▸ Clienti ▸ Gestione Clienti ▸ scheda del cliente
pagina: ClientiEdit.vue
---

# Le altre linguette del cliente

Oltre ai dati anagrafici, la scheda del cliente raccoglie tutto quello che lo riguarda: indirizzi di consegna, persone, conti, documenti e acquisti.

!!! info "In sintesi"

    - **Dove si trova:** Archivi ▸ Clienti ▸ Gestione Clienti, scheda del cliente, menu laterale
    - **Quando si usa:** per aggiungere indirizzi e persone, o per sapere a che punto sei con un cliente

---

## A cosa serve

Alcune linguette si compilano: tessere, destinazioni, persone, dati RENTRI. Altre si consultano soltanto e raccolgono ciò che hai registrato altrove.

Esempio: ROSSI SRL ti chiama per sapere se una fattura è ancora da pagare e quando è partito l'ultimo ordine. Apri la scheda, guardi **Scadenze** e **Ordini** e rispondi senza cambiare schermata.

## Prima di cominciare

- Il [cliente](clienti.md) deve essere già salvato: su una scheda nuova queste linguette non ci sono.

## La schermata

![Le altre linguette del cliente: la schermata](../assets/img/archivi/cliente-linguette.png)

Premi **Mostra menu** nella fascia blu per aprire il menu laterale, poi clicca un gruppo e la linguetta che ti serve.

## Campi e indicatori

### Fidelity

| Elemento | Descrizione |
|---|---|
| **Codice Tessera** | La tessera fedeltà principale del cliente, fino a 13 caratteri. |
| **Data di Nascita** | Serve per gli auguri: vedi [Gestione Compleanni](compleanni.md). |
| **Campagna Attuale**, **Campagna Precedente**, **Ultimo Azzeramento** | I bollini raccolti e la data dell'ultima chiusura: vedi [Bollini](bollini.md). |
| **Blocca Emissione** | Il cliente non raccoglie bollini. |
| **Tessere** | Le altre tessere legate al cliente, per esempio dei familiari. Ognuna ha **Cognome**, **Nome** e **Codice Tessera** obbligatori, più indirizzo, telefoni, email e data di nascita. |

### Indirizzi e persone

| Elemento | Descrizione |
|---|---|
| **Destinazioni** | Gli indirizzi di consegna diversi dalla sede. |
| **Luoghi Carico** | I luoghi in cui si carica la merce, con nome, indirizzo e recapiti. |
| **Titolare/Rappr. Legale** | Chi firma per l'azienda: serve per i moduli del comando **Altri**. |
| **Collaboratori** | Le altre persone di riferimento. |
| **Delegati** | Le persone delegate dal cliente. Solo con la licenza Fiscali. |

I campi propri di una destinazione:

| Elemento | Descrizione |
|---|---|
| **Rag. Soc. / Cognome** | Obbligatorio: il nome del luogo o di chi riceve. |
| **Listino Trasferit.** | Listino per i trasferimenti verso questa destinazione. |
| **Esc. dal Fatturato** | Non conta la destinazione nel fatturato. |
| **Cod. Univoco Ufficio** | L'ufficio della Pubblica Amministrazione che riceve la fattura, se diverso da quello del cliente. |
| **Causale Magazzino DDT** | Prevale su quella scritta nel cliente. |
| **Tipo Destinatario**, **Cod. Ministeriale** | Solo se nella ditta è attiva la gestione farmaceutica. |

Per le persone trovi in più i **Dati di Nascita**: luogo, CAP, provincia, data e sesso.

### Contabilità

| Elemento | Descrizione |
|---|---|
| **Totali** | In alto **Max. Fido**, **Anticipo** e **Fatturato Previsto**, che si compilano. Sotto, per ogni sezione (una suddivisione dell'attività con numerazione e registri propri) e anno: dare, avere, saldo, imponibile, imposta, esente, numero di fatture e di note di credito, insoluti. |
| **Scadenze** | Le rate del cliente, con fattura, importo e somma in fondo. |
| **Contabilità** | I movimenti contabili, con il saldo riga per riga. |
| **Acconti** | I movimenti degli acconti versati. |

Se il tuo utente è legato a una sezione, **Totali**, **Scadenze** e **Contabilità** riportano solo quella.

**Max. Fido** lo cambia il solo amministratore: per gli altri utenti è spento.

### Documenti

Una linguetta per tipo di documento, con **Anno**, **Numero**, **Data**, **Stato**, **Agente** e **Totale**. Il doppio clic apre il documento. In **Scontrini** al posto dello stato e dell'agente trovi l'**Operatore**.

| Stato | Significato |
|---|---|
| **SALVATA** | Registrato, non ancora stampato. |
| **STAMPATA** | Stampato. |
| **ANNULLATA** | Annullato: resta in archivio ma non vale. |
| **CONTABILIZZATA** | Già passato in contabilità. |
| **PARZIAL. EVASA** | Ordine consegnato solo in parte. |
| **ORDINE WEB** | Ordine arrivato dal sito. |

### Attività

| Elemento | Descrizione |
|---|---|
| **Articoli** | Che cosa ha comprato, quando, in che quantità e per quale importo, con la somma. Il doppio clic apre l'articolo. |
| **Banchi** | I banchi conservatori (vetrine, congelatori) affidati al cliente, con matricola, modello e stato. |
| **Commesse** | Le [commesse](commesse.md) del cliente. Il doppio clic apre la commessa. |
| **Cond. Contr.** | Le condizioni contrattuali: sconti per anno, per fattura o per valore, e prezzi netti, divisi per categoria, reparto o articolo. |

Le quattro linguette sono in sola lettura.

### Rentri

Servono a chi trasporta o gestisce rifiuti e usa il modulo [RENTRI](../rentri/index.md).

| Elemento | Descrizione |
|---|---|
| **Rentri** | **Albo Gestori Ambientali** (due lettere, barra, sei cifre, per esempio `AA/123456`), numeri e tipo di autorizzazione. |
| **Unità Locali**, **Luogo Produzione** | Le sedi e i luoghi in cui nasce il rifiuto, con descrizione, indirizzo e comune. |
| **Autista** | Cognome e nome di chi guida. |
| **Targa** | Targa del mezzo e **Targa Rimorchio**. |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Aggiungi**, **Modifica**, **Elimina** | Nelle linguette con un elenco da compilare, lavorano sulla riga selezionata. |
| **Annulla** | Chiude la finestra di inserimento senza salvare. |
| **Salva** | Nella finestra registra la riga; nella fascia blu registra i dati del cliente. |

## Come si fa

### Aggiungere un indirizzo di consegna

1. Apri **Indirizzi ▸ Destinazioni**.
2. Premi **Aggiungi**.
3. Scrivi il nome del luogo in **Rag. Soc. / Cognome** e l'indirizzo.
4. Premi **Salva**. La destinazione compare nell'elenco e si può scegliere nei documenti del cliente.

### Dare una tessera a un familiare

1. Apri **Fidelizzazione ▸ Fidelity**.
2. Sopra l'elenco **Tessere** premi **Aggiungi**.
3. Scrivi **Cognome**, **Nome** e **Codice Tessera**.
4. Premi **Salva**. La finestra si svuota, pronta per la tessera successiva: con **Esci** torni alla scheda e trovi le tessere nell'elenco.

### Cambiare il fido di un cliente

1. Entra come amministratore e apri **Contabilità ▸ Totali**.
2. Scrivi l'importo in **Max. Fido**.
3. Premi **Salva** nella fascia blu. Compare *I dati sono stati correttamente salvati!*

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Codice Tessera già attribuito al cliente (&lt;codice&gt;)!* | La tessera è già di un altro cliente. | Controlla il codice, o togli la tessera all'altro cliente. |
| *Il formato dell'Albo Gestori Ambientali non è corretto* | Il numero di iscrizione non è scritto come richiesto. | Scrivi due lettere maiuscole, la barra e sei cifre. |
| *Nessuna destinazione per questo cliente* | Non ci sono ancora indirizzi di consegna. | Premi **Aggiungi** se te ne serve uno. |
| *Nessun luogo di carico per questo cliente* | Non ci sono ancora luoghi di carico. | Premi **Aggiungi** se te ne serve uno. |

## Note

- Nella finestra della tessera, se manca un dato obbligatorio non compare un messaggio: il cursore si sposta sul campo da compilare.
- Il codice di una tessera già salvata non si modifica: elimina la tessera e inseriscila di nuovo.
- **Scoperto** in **Impostazioni** e **Max. Fido** in **Totali** sono lo stesso dato.

## Vedi anche

- [Gestione Clienti](clienti.md)
- [Scheda cliente contabile](../contabilita/scheda-cliente.md)
- [Scadenziario](../scadenze/scadenziario.md)
- [Bollini](bollini.md)
