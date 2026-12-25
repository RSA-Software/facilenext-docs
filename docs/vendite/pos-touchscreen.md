---
title: Pos TouchScreen
description: "Il punto cassa a tasti: battere gli articoli, incassare, fare resi e chiudere la giornata."
percorso: Vendite ▸ Pos TouchScreen
pagina: PosTouchscreenView.vue
---

# Pos TouchScreen

È la cassa per lo schermo tattile: tocchi l'articolo, tocchi come paga il cliente, esce lo scontrino.

!!! info "In sintesi"

    - **Dove si trova:** Vendite ▸ Pos TouchScreen.
    - **Quando si usa:** alla cassa del negozio, con uno schermo tattile e il registratore telematico, cioè il registratore di cassa collegato all'Agenzia delle Entrate.

---

## A cosa serve

Fa in una schermata sola tutto il lavoro del cassiere: vendita, sconti, resi, pagamenti misti, chiusura di fine giornata. Ogni scontrino scarica anche il magazzino.

## Prima di cominciare

- Le categorie merceologiche: diventano i tasti con cui raggiungi gli articoli.
- Gli [Articoli](../archivi/articoli.md) con prezzo e reparto di cassa.
- Un deposito attivo, un listino e le due causali di vendita nella [Ditta](../archivi/ditte.md).
- Gli operatori, se la ditta li usa.
- La stampante fiscale fra le [Casse](../casse/casse.md).

## La schermata

![Pos TouchScreen: la schermata](../assets/img/vendite/pos-touchscreen.png)

La cassa si apre a schermo intero, se il browser lo permette.

- **A sinistra** i tasti delle categorie, con in testa **PREFERITI** e **IN EVIDENZA**, i tasti degli articoli e i tasti funzione.
- **Al centro** il display, il totale, il cliente e l'elenco delle battute.
- **A destra** il tastierino, gli sconti e i pagamenti.

La tastiera e il lettore di codici a barre scrivono nella stessa casella del tastierino: ++enter++ vale **PLU**, ++esc++ vale **C**, l'asterisco vale **X**.

!!! warning "Gli importi senza virgola sono in centesimi"

    Se non batti la virgola, le ultime due cifre sono centesimi: 150 vale 1,50 euro. Gli sconti in percentuale invece si battono interi: 10 vale 10%.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **TOTALE** | Quanto deve pagare il cliente. Dopo l'incasso diventa **RESTO**. |
| Elenco delle battute | Le righe dello scontrino. Con il doppio clic, o con i tre punti, scegli **Assegna Operatore Vendita**, **Seleziona Listino** o **Elimina Rigo**. |

## Pulsanti e comandi

### Barra in alto

| Comando | Effetto |
|---|---|
| **Apri Cassa**, **Chiudi Cassa** | Inizia o termina il lavoro dell'operatore. |
| **Memo**, **Richiama** | Mette da parte lo scontrino con un numero e lo riprende, anche da un'altra cassa. I resi non si possono mettere da parte. |
| **Funzioni** | Apre le operazioni di cassa. È spento mentre uno scontrino è aperto. |
| **Schermo Intero**, **Riduci** | Cambia la dimensione della cassa. |
| **Esci** | Chiude la cassa, se non c'è uno scontrino aperto. |

### Tastierino e sconti

| Comando | Effetto |
|---|---|
| **C** | Cancella quello che hai battuto e toglie gli errori dal display. |
| **X** | Moltiplica: 3, **X**, articolo mette tre pezzi. |
| **PLU** | Cerca quello che hai battuto: codice dell'articolo, codice a barre, etichetta della bilancia, tessera del cliente, buono sconto, operatore. Senza codice apre la ricerca degli articoli. |
| **−% Sconto**, **+% Magg.** | Sconto o maggiorazione in percentuale. |
| **−€ Sconto**, **+€ Magg.** | Sconto o maggiorazione in euro. |

Sconti e maggiorazioni agiscono sull'ultimo articolo; dopo **Subtotale** agiscono sull'intero scontrino.

### Pagamenti

| Comando | Effetto |
|---|---|
| **Subtotale** | Chiude le battute e mostra il totale. È obbligatorio prima di incassare, salvo diversa impostazione. |
| **Contanti**, **Assegni** | Incassano l'importo battuto. |
| **Elettronico** | Chiede il tipo di carta o di servizio, per esempio **Bancomat** o **Satispay**. |
| **Buoni Pasto** | Chiede gestore, taglio e numero dei buoni. Al massimo cinque righe. |
| **Credito** | Registra il resto come non pagato: **Beni e Servizi**, **Beni**, **Servizi**, **Segue Fattura**, **Segue Fattura RT**, **SSN**. |
| **Sconto Pagare**, **Buono Multiuso** | Abbuono finale e pagamento con un buono. |

### Tasti funzione

| Comando | Effetto |
|---|---|
| **Reso** | Avvia un reso riprendendo le righe dallo scontrino di vendita. |
| **Correz.** | Toglie l'ultima battuta. |
| **Storno** | Toglie un articolo già battuto. |
| **Annulla Scontr.** | Annulla lo scontrino aperto. |
| **Solo Scarico** | Scarica la merce senza emettere lo scontrino. |
| **Prezzo Libero** | Vende l'articolo al prezzo che batti. |
| **Premio** | Usa i punti della tessera; serve il cliente. |
| **Info Prezzo** | Mostra il prezzo di un articolo senza venderlo. |
| **Pre Conto** | Stampa un conto provvisorio. |
| **Apre Casset.** | Apre il cassetto. |
| **Doc.** | Emette un documento al posto dello scontrino; serve il cliente. Prima di emetterlo controlla il fido e, se la ditta controlla le scadenze, mostra lo scaduto del cliente. |
| **Cliente**, **Cod. Fiscale**, **Lotteria**, **Note**, **Listino** | Aggiungono allo scontrino il dato corrispondente. |
| **Storno Acconto**, **Omaggio**, **Storno Buono** | Scalano un acconto, registrano un omaggio, scalano un buono monouso. Richiedono gli articoli con codice ACCONTI, OMAGGI e BUONI. |
| **Interroga** | Mostra la situazione di un articolo. |
| **Ultimo Scontr.** | Riprende l'ultimo scontrino emesso. |

I tasti **Varianti**, **Vincita** e **Auto Cash** sono sempre spenti: non sono disponibili.

### Finestra Funzioni POS

| Comando | Effetto |
|---|---|
| **Rapporto Fiscale** | Stampa la situazione della giornata senza chiuderla. |
| **Azzeramento Fiscale** | Chiude la giornata sul registratore. |
| **Prelievo dalla Cassa**, **Versamento in Cassa** | Registrano il denaro tolto o messo, contando i tagli. |
| **Doc. Commerciale di Annullo** | Annulla uno scontrino già emesso. |
| **Apertura Cassetto** | Apre il cassetto. |
| **Venduto per Reparto**, **Venduto per Categoria**, **Venduto per Aliquota IVA** | Mostrano il venduto di un periodo; **Stampa su registratore** lo stampa. |
| **Scontrini Emessi**, **Riepilogo Scontrini** | Mostrano gli scontrini. |
| **Dichiarazione Contenuto Cassa** | Registra il denaro contato dall'operatore. |
| **Impostazioni** | Apre le impostazioni di questa cassa. |

Le voci spente non sono disponibili.

## Come si fa

### Battere uno scontrino

1. Tocca la categoria e poi l'articolo, oppure leggi il codice a barre.
2. Per più pezzi batti prima la quantità e **X**.
3. Tocca **Subtotale**.
4. Batti l'importo ricevuto e tocca il pagamento. Senza importo il pagamento copre tutto il totale.
5. Quando il totale è coperto, lo scontrino esce da solo e il display mostra il **RESTO**.

Per un pagamento misto ripeti il passo 4 con mezzi diversi.

### Fare un reso

1. Senza scontrini aperti, tocca **Reso**.
2. Indica **Anno**, **Registro** e **Numero scontrino** della vendita. Spunta **Scontrino regalo (non restituisce i punti)** se il reso non deve toccare i punti fedeltà.
3. Scegli gli articoli che rientrano.
4. Chiudi con il pagamento: il registratore stampa il documento di reso.

### Chiudere la giornata

1. Chiudi o annulla lo scontrino aperto.
2. Tocca **Funzioni**.
3. Tocca **Azzeramento Fiscale** e conferma *Confermi l'Azzeramento Fiscale?*.
4. Aspetta la stampa del registratore.

!!! warning "L'azzeramento non si annulla"

    L'azzeramento chiude la giornata fiscale sul registratore. Fallo una volta sola, a fine giornata.

### Impostare la cassa

1. Tocca **Funzioni** e poi **Impostazioni**.
2. Nei gruppi delle voci **Disabilita …** spunta i tasti che il cassiere non deve usare. **Tasti sensibili solo per il supervisore** chiede invece un operatore abilitato.
3. In **Vendita** scegli fra l'altro **Chiedi il lotto per gli articoli gestiti a lotti** e **Suono alla pressione dei tasti**.
4. In **Limiti** scrivi **Importo limite della singola battuta (0 = nessuno)** e **Secondi di inattività prima di bloccare la cassa (0 = mai)**.
5. Salva: le scelte valgono solo su questo dispositivo e in questo browser.

## Controlli e messaggi

Gli errori di battuta compaiono sul display e bloccano la cassa finché non tocchi **C**.

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Sequenza errata* | Il tasto non vale in quel momento. | Tocca **C** e ricomincia l'operazione. |
| *Articolo inesistente* | Il codice non è in archivio. | Controlla il codice o cercalo con **PLU**. |
| *Obbligo subtotale* | Hai toccato un pagamento senza **Subtotale**. | Tocca **Subtotale**. |
| *Superato limite battuta* | L'importo supera il limite impostato. | Controlla la battuta o le impostazioni. |
| *Vendita + reso non ammessa* | Vendita e reso nello stesso scontrino. | Fai due scontrini. |
| *Questi articoli non si trovano più in archivio e non sono entrati nel reso:* | Lo scontrino contiene articoli eliminati. | Rendi a parte il loro importo: il totale a video non lo comprende. |
| *E' stato superato il fido concesso al cliente (€ &lt;fido&gt;) per l'importo di € &lt;importo&gt;. Vuoi continuare?* | Con questo documento il cliente supera il credito che gli concedi. | **Continua** per emetterlo lo stesso, **Annulla** per rinunciare. Su ordini e preventivi il controllo non si fa. |
| *Nel documento ci sono troppe aliquote Iva.* | Hai scelto **Doc.** con più di quattro aliquote IVA in riga. | Dividi la vendita in due documenti. |
| *Causale Vendita non impostata o non valida!* | Manca la causale nella ditta. | Completa la [Ditta](../archivi/ditte.md). |
| *Deposito attivo non impostato o non valido!* | Manca il deposito attivo. | Impostalo nella ditta. |
| *Anno di esercizio diverso da anno emissione scontrini!* | Lavori in un esercizio diverso dall'anno di oggi. | Entra nell'esercizio giusto. |
| *Operatore non abilitato come supervisore.* | Il tasto è riservato. | Fatti aiutare da un supervisore. |
| *Per questo Articolo non e' stato Impostato il Reparto Cassa!* | Manca il reparto di cassa. | Completa l'articolo o la sua aliquota IVA. |
| *Per questo Articolo deve essere indicato il Lotto!* | L'articolo è gestito a lotti. | Indica il lotto. |
| *L'Articolo selezionato ha raggiunto il Sottoscorta !* | L'esistenza è sotto la scorta minima. | Avviso: puoi vendere, ma va riordinato. |
| *Il codice lotteria e' di 8 caratteri alfanumerici.* | Codice incompleto. | Ribattilo. |
| *Il registratore non ha eseguito il comando. Registrare comunque il movimento di cassa?* | Il registratore non ha risposto. | Conferma solo se il denaro è stato davvero spostato. |
| *Scontrino in corso...* *Chiudere o annullare lo scontrino per uscire!* | Stai uscendo con uno scontrino aperto. | Chiudilo o tocca **Annulla Scontr.** |

Se il registratore rifiuta lo scontrino, il pagamento viene tolto e lo scontrino resta aperto: sistema il registratore e incassa di nuovo.

## Note

Un reso riprende solo gli articoli ancora presenti in archivio. Se qualcuno manca, il programma te lo dice ed elenca quali: il totale da rendere non li comprende.

## Vedi anche

- [Vendita al banco](vendita-al-banco.md)
- [Scontrini](scontrini.md)
- [Casse](../casse/casse.md)
- [Promozioni Sellout](promozioni-sellout.md)
