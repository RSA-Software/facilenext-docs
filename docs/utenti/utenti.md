---
title: Gestione Utenti
description: "Creare gli utenti, abilitarli, limitarne i dati e ridare l'accesso."
percorso: Utenti ▸ Gestione Utenti
pagina: UtentiView.vue
---

# Gestione Utenti

Crea gli utenti del programma, ne stabilisce le abilitazioni e gestisce password e secondo fattore.

!!! info "In sintesi"

    - **Dove si trova:** Utenti ▸ Gestione Utenti
    - **Quando si usa:** quando arriva un collaboratore, cambia mansione o ha perso l'accesso

---

## A cosa serve

Per esempio, arriva una nuova persona in amministrazione: crei l'utente con la sua email, le assegni il gruppo *AMMINISTRAZIONE* e riceve da sola la password per il primo accesso.

## Prima di cominciare

- I [gruppi](gruppi-utenti.md) con i loro [permessi](permessi.md).
- Per cambiare i dati degli altri devi essere amministratore, oppure avere i permessi spiegati più sotto in **Sapere chi può modificare chi**.
- L'email in uscita configurata: serve a spedire la password. Si imposta in [Ditte](../archivi/ditte.md), sezione **Comunicazioni**.

## La schermata

![Gestione Utenti: la schermata](../assets/img/utenti/utenti.png)

L'elenco mostra **Codice**, **Descrizione**, **Username** ed **Email**. La scheda si apre in una linguetta propria; **Mostra menu** apre le sezioni **Generale**, **Accesso e password** e **Filtri Dati**. Le ultime due compaiono sugli utenti già salvati.

## Campi e indicatori

### Generale

| Elemento | Descrizione |
|---|---|
| **Nome** | Obbligatorio. |
| **Nome Utente (per l'accesso)** | Obbligatorio. Dopo il salvataggio non si cambia da qui. |
| **Email** | Obbligatoria per un utente nuovo: ci arriva la password temporanea. |
| **Logo**, **Registro**, **Mostra Record** | Il logo sulle stampe (0 = predefinito), il registro proposto e se mostrare i record ATTIVI, CANCELLATI o TUTTI. |
| **Deposito**, **Sezione**, **Operatore**, **Agente** | I collegamenti con le tabelle. Deposito vuoto significa tutti. |
| **Gruppi Utente** | Spunta i gruppi: ogni casella si salva subito. |
| **Impostazioni per Invio Email** | La casella di posta personale dell'utente e la **Firma Email**. |
| **Depositi abilitati** | I depositi fra cui l'utente sceglie nel menu del proprio nome, in alto. |
| **Firma Digitale e RENTRI** | Per ora non serve compilarlo: quello che scrivi non viene salvato. |

### Le abilitazioni

| Casella | Effetto |
|---|---|
| **Abilita Accesso Web** | L'utente può entrare. Spenta, non entra neanche con la password giusta. |
| **Abilita Amministrazione Web**, **Privilegi Amministratore** | L'utente è amministratore: vede le impostazioni riservate. |
| **Solo App FacileSmart (niente FacileNext e API)** | Può usare solo l'app per telefono e tablet. |
| **Può fissare i messaggi nella chat Tutti** | Tiene in evidenza i messaggi nella chat comune. |
| **Abilita Movimentazione Cassa dopo Chiusure** | Permette movimenti dopo la chiusura della cassa. |
| **Abilita Blocco Cancellazioni Dati** | Toglie all'utente la possibilità di cancellare. Oggi agisce solo sulla riapertura dei lotti: per le altre schermate togli **Eliminazione** nei [permessi](permessi.md). |
| **Può inviare PEC** | Può spedire posta certificata. |
| **Abilita download Stati Fatture Attive**, **Abilita download Fatture Passive** | Può scaricare le fatture elettroniche e i loro esiti. |

### Filtri Dati

Limita i dati che l'utente vede nell'app **FacileSmart**, non in Facile Next. Per ogni tabella scegli **Campo**, confronto e valore. Le condizioni unite da *e* devono valere tutte; con *oppure* basta un'alternativa. Senza filtri l'utente vede tutto.

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Salva** ++f2++ | Registra la sezione aperta. |
| **Ricarica** | Scarta le modifiche e rilegge. |
| **Firma Email** | Allega un file .rtf come firma. Attivo dopo il primo salvataggio. |
| **Salva password** | Cambia la password. C'è solo sulla tua scheda. |
| **Invia password temporanea** | Ne manda una nuova a un altro utente. |
| **Azzera due fattori** | Fa ripetere l'attivazione della verifica in due passaggi. |
| **Condizione (e)**, **Alternativa (oppure)** | Aggiungono una condizione al filtro. |
| **Anteprima** | Conta i dati che l'utente vedrebbe, senza salvare. |
| **Azzera Filtri** | Toglie tutti i filtri; vale dopo **Salva**. |

I comandi dell'elenco sono descritti in [Finestra di lavoro](../introduzione/finestra-di-lavoro.md).

## Come si fa

### Sapere chi può modificare chi

| Chi sei | Che cosa puoi cambiare |
|---|---|
| **Amministratore** (il primo utente, o chi ha **Abilita Amministrazione Web**) | Tutto, di tutti. |
| Chiunque, sulla propria scheda | **Nome**, **Email**, password, **Impostazioni per Invio Email**, **Firma Email**, **Logo**, **Registro** e **Mostra Record**. |
| Chi ha **Modifica** su *GESTIONE UTENTI* nei [permessi](permessi.md) | La scheda, la password e la firma degli altri, ma solo di chi **non** può più di lui. |

- **Sulla propria scheda** non si cambiano le abilitazioni, **Deposito**, **Sezione**, **Operatore**, **Agente** e i **Depositi abilitati**: li cambia un amministratore.
- **Gli amministratori**, compreso chi ha **Privilegi Amministratore**, li modifica solo un amministratore. Vale anche per i loro gruppi.
- **«Non può più di te»** vuol dire che hai anche tu tutti i suoi permessi e queste sue abilitazioni: **Abilita Movimentazione Cassa dopo Chiusure**, **Abilita Sblocco Documenti**, **Può inviare PEC**, **Può fissare i messaggi nella chat Tutti**, **Abilita download Stati Fatture Attive** e **Abilita download Fatture Passive**.
- **Abilita Blocco Cancellazioni Dati** è un divieto e conta al contrario: se tu ce l'hai, modifichi solo chi ce l'ha.
- **Per eliminare** un utente serve **Eliminazione** su *GESTIONE UTENTI*, con le stesse regole.

Per esempio, chi cura gli utenti senza essere amministratore ha **Modifica** su *GESTIONE UTENTI*, ma non **Può inviare PEC**. Può mandare una password nuova al magazziniere; non può farlo con chi in amministrazione spedisce la PEC.

I comandi si vedono comunque: se non puoi, te lo dice un messaggio quando salvi, e non viene registrato niente.

### Creare un utente

1. Premi **Aggiungi**.
2. Scrivi **Nome**, **Nome Utente (per l'accesso)** ed **Email**.
3. Premi **Salva**: l'accesso web si abilita da solo e compare *La password temporanea e' stata inviata a &lt;email&gt;. Al primo accesso l'utente la cambia da Profilo.*
4. In **Gruppi Utente** spunta i gruppi.

### Ridare l'accesso a chi l'ha perso

1. Apri la scheda dell'utente, sezione **Accesso e password**.
2. Premi **Invia password temporanea** e conferma con **Invia**: compare *Password temporanea inviata a &lt;email&gt;.* La password di prima smette di valere.

Chi crea un utente può mandargli la password nei dieci minuti successivi anche senza **Modifica** su *GESTIONE UTENTI*, se il nuovo utente non è amministratore e nel frattempo non ha ricevuto permessi che lui non ha.

### Rimettere la verifica in due passaggi

1. Apri la scheda dell'utente che ha cambiato o perso il telefono, sezione **Accesso e password**.
2. Premi **Azzera due fattori** e conferma con **Azzera**: al prossimo accesso inquadrerà un nuovo codice QR.

### Limitare i dati nell'app

1. Apri **Filtri Dati** e in fondo scegli una tabella.
2. Compila la condizione, per esempio il campo dell'agente uguale al suo codice.
3. Premi **Anteprima** e controlla quanti dati restano visibili.
4. Premi **Salva**: il filtro è attivo.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Scrivi il nome utente nel tab Generale: e' il nome con cui si entra nel programma.* | Manca il nome utente. | Scrivilo. |
| *Scrivi l'email dell'utente: gli arriva li' la password temporanea per il primo accesso.* | Manca l'email. | Scrivila. |
| *Il nome utente "&lt;nome&gt;" e' gia' usato dall'utente &lt;altro utente&gt;: scegline un altro.* | Nome doppio. | Cambialo. |
| *Non puoi modificare i dati di &lt;nome&gt;. Chiedilo a chi amministra il programma.* | Ti manca il permesso, l'utente può più di te, oppure hai cambiato una tua abilitazione. | Chiedi a un amministratore. Sulla tua scheda premi **Ricarica** e cambia solo i tuoi dati. |
| *L'email "&lt;email&gt;" e' il nome utente di un altro: scrivine un'altra.* | Un altro utente entra con quell'indirizzo come nome utente. | Scrivi un'altra email. |
| *Non hai il permesso di eliminare un utente. Chiedilo a chi amministra il programma.* / *Un amministratore lo può eliminare solo un altro amministratore.* | Ti manca **Eliminazione** su *GESTIONE UTENTI*, o l'utente è un amministratore. | Chiedi a un amministratore. |
| *Password temporanea impostata, ma l'email a &lt;email&gt; non e' partita*, seguito dalla password | L'invio non è riuscito. | Comunica tu la password e controlla l'email in uscita. |
| *Manca l'email: scrivila nel tab Generale e salva.* / *Prima abilita l'accesso web nel tab Generale e salva.* | Non si può mandare la password. | Completa la scheda e riprova. |
| *Scrivi la password attuale.* / *La password attuale non e' corretta.* | Cambio della tua password. | Riscrivila. |
| *La nuova password non rispetta ancora tutti i requisiti.* | Servono da 8 a 30 caratteri, almeno una lettera e un numero, e le due password uguali. | Correggila. |
| *&lt;nome&gt; dovrà inquadrare un nuovo codice QR al prossimo accesso. Continuare?* | Conferma di **Azzera due fattori**. | **Azzera** o **Annulla**. |
| *Solo un amministratore puo' azzerare il secondo fattore* / *Solo un amministratore gestisce i filtri dei dati degli utenti* | Non sei amministratore. | Chiedi a chi lo è. |
| *Si può allegare solo un file .rtf.* | Firma in un altro formato. | Salvala in formato .rtf. |
| *L'ID credenziali RENTRI deve essere di 9 caratteri.* | Hai scritto un **ID Credenziali** di lunghezza diversa. | Lascialo vuoto: il campo non viene salvato. |
| *E' stato raggiunto il massimo numero di utenti* | La licenza non ne permette altri. | Contatta l'assistenza. |
| *Non è possibile eliminare il record.* | Stai eliminando il primo utente, quello principale. | Non è consentito. |

## Note

!!! warning "Dopo l'aggiornamento controlla chi gestisce gli utenti"

    Chi lo faceva senza essere amministratore non può più, finché un amministratore non dà al suo gruppo **Modifica** su *GESTIONE UTENTI* in [Permessi](permessi.md). Conviene anche cambiare la password dell'utente principale.

!!! info "Caselle che valgono solo per Facile per Windows"

    Accanto si legge **solo Facile per Windows**: si salvano, ma in Facile Next non limitano nulla. Sono **Disabilita Rapporti e Azzeramenti Cassa**, **Disabilita Stampe (POS)**, **Disabilita Stampa Preconti**, **Disabilita Consultazione Prezzi Acquisto**, **Abilita Sblocco Documenti** e quelle del riquadro **Widget della Dashboard**. **Abilita Blocco Cancellazioni Dati** in Facile Next vale solo per la chiusura dei lotti. Non contarci per limitare un utente: usa i [permessi](permessi.md). **Abilita Sblocco Documenti** e **Abilita Blocco Cancellazioni Dati** contano però per stabilire chi può modificare chi.

- Il riquadro **Firma Digitale e RENTRI** oggi non ha effetto: né **Codice Fiscale**, né **ID Credenziali**, né i campi **Token** vengono registrati, chiunque li scriva. Per firmare i [formulari digitali](../rentri/fir-digitale.md) non servono.
- Per sicurezza la password di un altro utente non si vede e non si scrive.
- Il riquadro **Autenticazione a due fattori** compare solo se l'installazione la prevede.
- Le modifiche a gruppi e permessi valgono dal prossimo accesso dell'utente.

## Vedi anche

- [Gruppi Utenti](gruppi-utenti.md)
- [Permessi](permessi.md)
- [Il mio profilo](il-mio-profilo.md)
- [Operatori di cassa](../archivi/altre-tabelle.md)
