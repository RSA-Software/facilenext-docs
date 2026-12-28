---
title: Distinte Incasso e Distinte Pagamento
description: "Incassare o pagare più scadenze insieme, anche in parte, con un solo movimento."
percorso: "Scadenze ▸ Scadenziario Clienti ▸ Distinte Incasso; Scadenze ▸ Scadenziario Fornitori ▸ Distinte Pagamento"
pagina: DistintaIncassoEdit.vue
---

# Distinte Incasso e Distinte Pagamento

Con una distinta incassi da un cliente, o paghi a un fornitore, più scadenze in una volta sola.

!!! info "In sintesi"

    - **Dove si trova:** Scadenze ▸ Scadenziario Clienti ▸ Distinte Incasso, oppure Scadenze ▸ Scadenziario Fornitori ▸ Distinte Pagamento.
    - **Quando si usa:** quando arriva o parte un pagamento.

---

## A cosa serve

ROSSI SRL manda un bonifico che copre tre fatture e una parte della quarta: inserisci la distinta, scrivi l'importo e premi **Distribuisci**.

## Prima di cominciare

- Devono esserci [scadenze](scadenziario.md) aperte.
- Nella [ditta](../archivi/ditte.md) devono essere impostati i conti di cassa e banche.

## La schermata

![Distinte Incasso e Distinte Pagamento: la schermata](../assets/img/scadenze/distinte.png)

**L'elenco** mostra Numero, Data, codice e nome del cliente o fornitore, Destinazione, Agente, A Mezzo, N. Assegno, Abbuoni, Totale, Mov. Prima Nota, Sez.

**La scheda** ha i riquadri **Distinta**, **Selezione Scadenze** e **Registrazione**, la tabella delle scadenze e i totali.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Numero** | Assegnato dal programma. |
| **Data** | Data della distinta. |
| **Scadute al** | Le scadenze fino a questa data sono considerate scadute. |
| **Scaduto** | Il totale scaduto, proposto come importo da distribuire. |
| **Cliente** / **Fornitore**, **Destinazione**, **Agente**, **Sezione Scadenze** | Quali scadenze proporre. |
| **Conto** | Solo sottoconti di cassa o banche. |
| **Sezione Movimento** | Sezione della registrazione. |
| **A Mezzo** | CASSA, ASSEGNO, BONIFICO, RI.BA., RID, CARTA CREDITO, EFFETTI, BOLLETTINO POSTALE. |
| **Abbuoni** | Si sottraggono dal totale. |
| **N. Assegno** | Solo con ASSEGNO. |
| **Data Incasso Ass.** | Solo per gli incassi con assegno: la distinta resta *Parcheggiata* e la Prima Nota si fa quando l'assegno viene versato. |
| Tabella | Numero, Data, Num. Fattura, Data Fattura, Sez., Tot. Fattura, Importo, Tot. Incassato o Tot. Pagato. |
| Colori | **Grassetto** scaduta, rosso in detrazione, corsivo bloccata. |
| Totali | Scadenze, Tot. Incassato o Pagato, Abbuoni, Totale. |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Nuova Distinta** | Nuova distinta. |
| **Modifica** (o doppio clic) | Apre la distinta in sola lettura. |
| **Stampa Elenco** | Stampa le distinte di un periodo. |
| **Distribuisci** | Stende l'importo sulle scadenze in ordine di data. |
| Spunta sulla riga (o doppio clic) | Incassa o paga tutto, oppure azzera. |
| Icona PDF sulla riga | Apre il documento che ha generato la scadenza. |
| **Salva** | Salva la distinta e registra la Prima Nota. |
| **Precedente**, **Successiva** | Scorrono le distinte. |
| **Elimina** | Cancella la distinta (solo amministratore). |
| **Stampa** | Stampa la distinta. |

La stessa scheda si apre da una fattura quando ne registri l'incasso: il cliente e le sue scadenze sono già proposti.

## Come si fa

### Registrare un incasso o un pagamento

1. Premi **Nuova Distinta** e scegli il cliente o il fornitore.
2. Controlla **Conto** e **A Mezzo**.
3. Spunta le scadenze, scrivi gli importi parziali, oppure scrivi l'importo in **Scaduto** e premi **Distribuisci**.
4. Premi **Salva**.
5. Rispondi alle domande sulla stampa e sull'apertura del movimento di Prima Nota.

La scadenza incassata solo in parte viene divisa e il resto rimane aperto.

!!! note "Se fra le scadenze c'è una ricevuta"

    La Prima Nota chiude il conto su cui la ricevuta è contabilizzata, di solito i *crediti da ricevute fiscali*; le fatture restano sul conto del
    cliente. Una distinta con una fattura da 200,00 e una ricevuta da 297,00 fa un movimento solo: 497,00 in dare alla cassa, 200,00 in avere al
    cliente e 297,00 in avere ai crediti da ricevute.

    Vale anche per la ricevuta di un esercizio precedente. Se non si riesce a leggerla nell'archivio di quell'esercizio, l'incasso va sul
    conto del cliente e un avviso lo dice.

    Le distinte già registrate non cambiano. Se per una vecchia i due conti sono rimasti aperti, eliminala e rifalla (serve un amministratore), oppure
    chiudili con un movimento di Prima Nota.

### Eliminare una distinta

1. Aprila e premi **Elimina**.
2. Conferma con **Elimina**.

!!! warning

    Le scadenze tornano aperte e il movimento di Prima Nota viene cancellato. Una distinta salvata non si modifica: si elimina e si rifà.

!!! note "Le distinte che non hai fatto tu"

    **Incassa** e **Paga** dello [scadenziario](scadenziario.md) creano da soli una distinta con quella scadenza: la trovi nell'elenco con le altre, e conta con le altre nel grafico degli incassi
    della [dashboard](../analisi-dati/dashboard-statistiche.md) e nel rapporto degli agenti di Facile Mobile.

### Stampare l'elenco

1. Premi **Stampa Elenco**.
2. Indica **Dalla Data**, **Alla Data** e, se vuoi, **Sezione** e cliente o fornitore.
3. Per vedere anche le scadenze spunta **Stampa dettagliata (con le scadenze di ogni distinta)**.
4. Premi **Stampa**.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *La scadenza n. &lt;n&gt; risulta già contabilizzata: il suo movimento di Prima Nota n. &lt;n&gt; del &lt;data&gt; c'è ancora. Se vale, chiudila con «Incassa» dallo scadenzario, che non ne scrive un altro; se non vale più, elimina quel movimento e riprova. Se è tornata insoluta segna «Insoluto» nella sua scheda, e si incassa di nuovo* (per i fornitori «Paga») | Stai mettendo in una distinta una scadenza che ha già il suo movimento, di un incasso riaperto o di un effetto contabilizzato. Non è cambiato niente. | Se il movimento vale premi **Incassa** (o **Paga**) nello [scadenziario](scadenziario.md). Altrimenti eliminalo dalla [prima nota](../contabilita/prima-nota.md) e rifai la distinta. |
| *La scadenza n. &lt;n&gt; è aperta ma è ancora nella distinta di incasso n. &lt;n&gt; del &lt;data&gt;, con il movimento di Prima Nota n. &lt;n&gt;. Se l'incasso vale, chiudila con «Incassa» dallo scadenzario, che non ne scrive un altro; se non vale più, chiudila con «Incassa» e poi annulla l'incasso: se ne vanno anche distinta e Prima Nota. Se è tornata insoluta segna «Insoluto» nella sua scheda, e si incassa di nuovo* (per una distinta fatta a mano: *se non vale più, va eliminata quella distinta, e può farlo solo un amministratore, dalle distinte di incasso*) | La scadenza è stata riaperta dal programma per Windows, che lascia distinta e movimento. Compare anche salvando o eliminando il suo documento. Non è cambiato niente. | Fai quello che dice il messaggio dallo [scadenziario](scadenziario.md), poi riprova. |
| *Le ricevute di questa distinta sono su &lt;n&gt; conti di credito diversi, e in un movimento di Prima Nota ce ne stanno &lt;n&gt;: dividile in più distinte* | Le ricevute scelte sono contabilizzate su troppi conti diversi. La distinta non è stata registrata. | Fai più distinte, con meno ricevute ciascuna. |
| *La ricevuta &lt;numero&gt; del &lt;anno&gt; non si è potuta leggere nell'archivio del suo esercizio: l'incasso è andato sul conto del cliente. Se era contabilizzata su un altro conto, chiudilo con un movimento di Prima Nota.* (o *Le ricevute …*, se sono più di una) | L'archivio di quell'esercizio non c'è più, non si apre o non contiene la ricevuta. La distinta è registrata lo stesso. | Se la ricevuta era sui *crediti da ricevute*, spostaci l'avere con un movimento di Prima Nota. |
| *Indicare il cliente.* / *Indicare il fornitore.* | Intestatario mancante. | Sceglilo. |
| *Indicare la data della distinta.* / *Indicare la sezione del movimento.* | Dato mancante. | Compilalo. |
| *Nessuna Scadenza Selezionata!* | Nessun importo sulle righe. | Spunta le scadenze. |
| *Scadenza n. &lt;n&gt;: importo selezionato maggiore dell'importo della scadenza!* | Importo troppo alto. | Riducilo. |
| *Scadenza n. &lt;n&gt;: importo selezionato inferiore a zero!* | Importo negativo. | Correggilo. |
| *L'importo indicato è superiore al totale delle scadenze!* | Avanza del denaro dopo la distribuzione. | Controlla l'importo. |
| *La Data Incasso Assegno deve essere successiva alla data della distinta.* | Data errata. | Correggila. |
| *La data della distinta non appartiene all'esercizio in uso.* | Data fuori esercizio. | Cambiala. |
| *La data indicata ricade in un esercizio con chiusura effettuata!* | Esercizio chiuso. | Conferma solo se sei sicuro. |
| *Importo Totale Selezionato Inferiore a Zero!* | Le detrazioni superano gli importi. | Controlla le righe. |
| *Mastro e conto della Cassa non impostati nei Parametri Contabili della ditta.* (o *delle Banche*) | Conti mancanti. | Completali nella ditta. |
| *Il sottoconto degli abbuoni non e' impostato o non esiste nei Parametri Contabili della ditta.* | Hai indicato abbuoni senza conto. | Impostalo nella ditta. |
| *La scadenza n. &lt;n&gt; risulta gia' pagata.* / *La scadenza n. &lt;n&gt; non esiste piu'.* | Qualcun altro l'ha modificata. | Riscegli il cliente. |
| *Il documento non ha scadenze da incassare.* | Incasso richiesto su un documento senza scadenze. | Controlla il documento. |
| *E' necessario selezionare una riga!* | **Modifica** senza una riga scelta. | Clicca una distinta. |
| *Questa è la prima distinta.* / *Questa è l'ultima distinta.* | Fine dello scorrimento. | Nessuna azione. |
| *Non ci sono distinte incasso da stampare.* (o *distinte pagamento*) | Archivio vuoto. | Nessuna azione. |
| *Il numero finale e' minore di quello iniziale.* / *Indicare un periodo valido.* | Selezione errata in stampa. | Correggila. |

## Note

Il pulsante PDF spiega con un messaggio quando la scadenza non ha un documento da mostrare (inserita a mano, da Prima Nota o da scontrino).

## Vedi anche

- [Scadenziario](scadenziario.md)
- [Stampe dello scadenziario](stampe-scadenziario.md)
- [Prima nota](../contabilita/prima-nota.md)
