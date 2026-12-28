---
title: "Scadenziario Clienti e Fornitori"
description: "Le scadenze da incassare e da pagare: cercarle, incassarle, pagarle e correggerle."
percorso: "Scadenze ▸ Scadenziario Clienti ▸ Scadenziario Clienti; Scadenze ▸ Scadenziario Fornitori ▸ Gestione Scadenze"
pagina: ScadenzeClientiView.vue
---

# Scadenziario Clienti e Fornitori

Elenca le scadenze dei clienti o dei fornitori e permette di incassarle o pagarle. La schermata è la stessa per i due casi.

!!! info "In sintesi"

    - **Dove si trova:** Scadenze ▸ Scadenziario Clienti ▸ Scadenziario Clienti, oppure Scadenze ▸ Scadenziario Fornitori ▸ Gestione Scadenze.
    - **Quando si usa:** per seguire incassi e pagamenti.

---

## A cosa serve

Una scadenza è una rata da incassare o da pagare entro una data. Per esempio, il lunedì apri lo scadenziario dei fornitori, vedi che cosa scade nella settimana e registri i pagamenti fatti.

## Prima di cominciare

- Le scadenze nascono di norma dalle fatture e dalla [prima nota](../contabilita/prima-nota.md), secondo il [pagamento](../archivi/pagamenti.md) scelto; puoi anche inserirle a mano.
- Nella [ditta](../archivi/ditte.md) devono essere impostate le causali contabili degli incassi e dei pagamenti.

## La schermata

![Scadenziario Clienti e Fornitori: la schermata](../assets/img/scadenze/scadenziario.png)

In alto i comandi, la ricerca e i filtri; al centro la griglia; in fondo la legenda, il numero di scadenze e il **Totale** di tutte quelle filtrate.

All'apertura vedi solo le scadenze ancora aperte dei prossimi sette giorni. Per vedere gli arretrati cambia **Data Iniziale**.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Data Iniziale**, **Data Finale** | Periodo di scadenza. |
| **Stato** | TUTTE, DA INCASSARE, INCASSATE; per i fornitori TUTTE, NON PAGATE, PAGATE. |
| **Sezione** | Bloccata se il tuo utente è legato a una sezione. |
| **Cliente** / **Fornitore**, **Destinazione**, **Agente** | Restringono l'elenco. |
| **Numero**, **Data**, **Importo** | La scadenza. |
| **Numero Doc.**, **Data Doc.**, **Sez.**, **Descrizione** | Il documento di origine. |
| Importo in rosso | Importo negativo, per esempio una nota di credito. |
| Riga barrata | Scadenza già incassata o pagata. |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Nuova** | Inserisce una [scadenza](scadenza.md). |
| **Modifica** (o doppio clic) | Apre la scadenza. |
| **Incassa** / **Paga** | Registra l'incasso o il pagamento; su una scadenza già chiusa lo annulla. |
| **Bollettino** | Stampa il bollettino di conto corrente; solo per i clienti. |
| **Elimina** | Cancella la scadenza; solo per gli amministratori. |

## Come si fa

### Incassare o pagare una scadenza

1. Clicca la scadenza.
2. Premi **Incassa** (o **Paga**): si apre la finestra **Incasso Scadenza** (o **Pagamento Scadenza**).
3. Controlla la **Data Incasso** (o **Data Pagamento**), che propone la data della scadenza, oppure oggi se la scadenza è futura. Se scegli una data
   che deve ancora venire, il programma chiede conferma.
4. Conferma: vengono scritti anche la [distinta](distinte.md) e il movimento di prima nota, e il messaggio ne dice i numeri: *Incasso registrato: distinta n. &lt;n&gt;, Prima Nota n. &lt;n&gt;.* (o *Pagamento registrato: …*).

La scadenza di una ricevuta fiscale si chiude come [in una distinta](distinte.md): al posto del conto del cliente la Prima Nota chiude quello su cui
la ricevuta è contabilizzata, di solito i *crediti da ricevute fiscali*.

Per incassare più scadenze insieme, o solo una parte, usa le [distinte](distinte.md).

### Annullare un incasso o un pagamento

1. Scegli lo stato **INCASSATE** (o **PAGATE**) e clicca la scadenza.
2. Premi **Incassa** (o **Paga**).
3. Premi **Procedi**: la scadenza torna aperta.

Con la scadenza si eliminano anche la distinta e il movimento di prima nota che **Incassa** aveva creato: la conferma ne dice i
numeri. Può farlo chi può incassare, non serve essere amministratore.

Se il documento della scadenza è stato annullato, la scadenza non torna aperta: sparisce, come quelle aperte quando annulli un documento.
La conferma lo dice.

Se la scadenza è in una [distinta](distinte.md) fatta dalle distinte, o insieme ad altre scadenze, da qui non si riapre: un
amministratore deve eliminare la distinta.

!!! note "Incassi senza distinta"

    Quelli registrati prima di questa versione, o dal programma per Windows, non hanno la distinta: la scadenza torna aperta ma il
    movimento di prima nota resta, e se non vale più va eliminato a mano. Se lo lasci e incassi di nuovo, la finestra ti dice che c'è
    già: la scadenza si chiude con quello e non se ne registra un altro.

!!! note "Scadenza riaperta dal programma per Windows"

    Facile e HotWin riaprono la scadenza ma lasciano la distinta e il movimento di prima nota. Se la incassi di nuovo la finestra lo dice: si
    chiude con quella distinta, alla sua data, e non si registra un altro incasso. Se l'incasso non vale più, dopo annullalo da qui.

### Incassare una scadenza tornata insoluta

Se la scadenza è chiusa con **Incassa**, annulla l'incasso e, quando arrivano i soldi, incassala di nuovo: il primo incasso sparisce
dalla prima nota, quindi l'insoluto non va registrato.

Se invece è aperta ma il primo incasso è ancora in prima nota, e vuoi tenerlo:

1. Registra l'insoluto in prima nota.
2. Nella scheda della scadenza spunta **Insoluto** e salva.
3. Premi **Incassa**: nascono una distinta e un movimento nuovi, e quelli del primo incasso restano.

Vale anche se la metti in una [distinta](distinte.md). Il secondo incasso si registra una volta sola: se
la scadenza torna insoluta ancora, non segnare **Insoluto** un'altra volta.
Se è aperta, chiudila con **Incassa**, che non scrive niente di nuovo; poi annulla il secondo incasso e, quando arrivano i soldi,
incassala di nuovo. Se il secondo incasso è in una distinta fatta a mano, un amministratore deve prima eliminarla.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *E' necessario selezionare una riga!* | Nessuna scadenza scelta. | Clicca la riga. |
| *&lt;cosa manca&gt; Completare la scadenza dalla scheda.* | La scadenza è incompleta. | Aprila con **Modifica** e completala. |
| *La data dell'incasso non appartiene all'esercizio in uso.* (o *del pagamento*) | Data di un altro anno. | Cambia la data. |
| *La scadenza n. &lt;numero&gt; è già incassata: torna da incassare. Si eliminano anche la distinta n. &lt;n&gt; del &lt;data&gt; e il suo movimento di Prima Nota n. &lt;n&gt;.* (o, senza distinta, *Il movimento di Prima Nota n. &lt;n&gt; del &lt;data&gt; resta: se non vale più, va eliminato a mano.*, o *In Prima Nota non risulta il suo movimento: non c’è altro da togliere.*) Se il documento è annullato, al posto di *torna da incassare*: *sparisce, perché il suo documento è annullato*. | Hai premuto **Incassa** su una scadenza chiusa. Per i fornitori: *pagata*, *da pagare*. | **Procedi** solo se vuoi riaprirla. |
| *La scadenza n. &lt;n&gt; è incassata con la distinta di incasso n. &lt;n&gt; del &lt;data&gt;: per riaprirla va eliminata la distinta, e può farlo solo un amministratore, dalle distinte di incasso* (o *è pagata con la distinta di pagamento …*) | La scadenza è stata chiusa da una distinta fatta dalle distinte, o che ha altre scadenze. Non è cambiato niente. | Un amministratore elimina la [distinta](distinte.md): le sue scadenze tornano tutte aperte e il suo movimento di Prima Nota si cancella. |
| *Il &lt;data&gt; deve ancora venire: distinta e Prima Nota avrebbero quella data. Vuoi registrare lo stesso?* | La data scelta è futura. | **Registra lo stesso** solo se la data è giusta. |
| *La scadenza n. &lt;n&gt; è già stata incassata da un altro utente o in un'altra finestra: aggiorna l'elenco* (o *pagata*) / *L'incasso della scadenza n. &lt;n&gt; è già stato annullato da un altro utente o in un'altra finestra: aggiorna l'elenco* (o *Il pagamento*) | Un collega l'ha fatto un attimo prima. Non è stato registrato niente. | Aggiorna l'elenco. |
| *Il record è stato modificato da un altro nodo della rete.* | Un collega ha appena cambiato la stessa scadenza. | Aggiorna l'elenco e controlla la scadenza prima di riprovare. |
| *La ricevuta &lt;numero&gt; del &lt;anno&gt; non si è potuta leggere nell'archivio del suo esercizio: l'incasso è andato sul conto del cliente. Se era contabilizzata su un altro conto, chiudilo con un movimento di Prima Nota.* (o *Le ricevute …*, se sono più di una) | L'archivio di quell'esercizio non c'è più, non si apre o non contiene la ricevuta. L'incasso è registrato lo stesso. | Se la ricevuta era sui *crediti da ricevute*, spostaci l'avere con un movimento di Prima Nota. |
| *Causale Contabile Incassi non Impostata o non Valida.* / *Causale Contabile Pagamenti non Impostata o non Valida.* | Manca la causale nella ditta. | Impostala nella [ditta](../archivi/ditte.md). |
| *Vuoi eliminare la scadenza n. &lt;numero&gt;?* Se era incassata: *Il movimento di Prima Nota n. &lt;n&gt; del &lt;data&gt; resta: se non vale più, prima annulla l'incasso, che lo toglie.* (o *va eliminato a mano.*) | Conferma di cancellazione. | Conferma solo se sei sicuro. |

## Note

- Eliminando una scadenza incassata il movimento di prima nota resta: la conferma ne dice il numero, perché dopo dalla scadenza non si legge più. Se non vale più, annulla prima l'incasso.
- Se un documento è stato incassato all'emissione in più scadenze, annullando l'incasso di una tornano aperte tutte: la conferma lo dice.

## Vedi anche

- [Scheda della scadenza](scadenza.md)
- [Distinte Incasso e Distinte Pagamento](distinte.md)
- [Stampe dello scadenziario](stampe-scadenziario.md)
