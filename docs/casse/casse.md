---
title: Casse
description: "Invio di articoli, promozioni e clienti alle casse SysPC, Ditron, Brainpos 8, Aladino EPOS e Custom Retail, e ricezione delle vendite."
percorso: Casse e Bilance ▸ Casse
pagina: CasseFormatoSysPC.vue
---

# Casse

Prepara i file da caricare sulle casse e acquisisce le vendite che le casse restituiscono. Ogni tipo di cassa ha la sua voce di menu, ma si lavora sempre allo stesso modo.

!!! info "In sintesi"

    - **Dove si trova:** menu **Casse e Bilance** ▸ **Casse** ▸ la voce della tua cassa
    - **Quando si usa:** quando cambiano articoli, prezzi o promozioni, e a fine giornata per caricare le vendite

---

## A cosa serve

La cassa lavora con un archivio suo. Facile Next genera i file con i dati aggiornati e il browser li scarica: per farli arrivare alla cassa li copi nella cartella indicata in fondo alla schermata e avvii il programma di scambio della cassa.

A fine giornata prendi il file delle vendite prodotto dalla cassa e lo carichi qui. Ogni vendita diventa uno scontrino e un movimento di scarico nel deposito che indichi.

## Prima di cominciare

- Nella scheda della [ditta](../archivi/ditte.md), linguetta **Parametri Magazzino**, deve esserci la causale **Vendite** fra le **Causali di Magazzino**. La causale (il codice che dice al programma che tipo di movimento è) deve riguardare i clienti ed essere di scarico.
- Se la cassa emette anche scontrini non fiscali, nello stesso riquadro serve la causale **Vendite Senza Documenti**.
- Ogni reparto, o ogni aliquota IVA secondo la cassa, deve avere il suo **reparto cassa**: senza, l'invio si ferma.
- Gli articoli con **Blocco Trasf.to alle Casse** non partono; con le casse Custom Retail partono lo stesso.

## La schermata

![Casse: la schermata](../assets/img/casse/casse.png)

A sinistra, nel riquadro **Quale operazione**, scegli che cosa fare; a destra compaiono i campi di quella operazione; in basso trovi i nomi dei file e la cartella in cui copiarli. Dopo il lavoro si apre il riquadro dell'esito.

### Casse SysPC

| Operazione | Che cosa fa |
|---|---|
| **Invio Globale Articoli** | Prepara tutti gli articoli e tutte le promozioni. |
| **Invio Variazioni Articoli** | Prepara solo gli articoli cambiati dall'ultimo invio, contati in **Articoli con Flag**. |
| **Fine Giornata** | Carica le vendite della giornata. |
| **Invio Clienti Fidelity** | Prepara i clienti con la tessera fedeltà. |
| **Invio Saldi Fidelity** | Prepara i saldi punti di un cliente o, lasciando vuoto **Cliente**, di tutti. |
| **Acquisizione Manuale File Vendite** | Carica un file di vendite di un altro giorno. |
| **Cancellazione Promozioni** | Prepara la cancellazione delle promozioni sulla cassa, tutte o un intervallo di numeri. |

I file sono `articoli.txt`, `offerte.txt`, `clienti.txt` e `fidelity.txt` e vanno in `C:\SYSPC\SCAMBIO`. In ricezione carichi `VENDITE.TXT`, i file `DC*.TXT` o entrambi: se ci sono tutti e due, si leggono solo i `DC*.TXT`.

### Casse DITRON e compatibili

| Operazione | Che cosa fa |
|---|---|
| **Invio Articoli** | Prepara gli articoli e, a scelta, promozioni e tessere clienti. |
| **Ricezione Vendite** | Carica i file `DCnn-AAAAMMGG.TXT`, dove `nn` è il numero della cassa. |
| **Impostazioni** | Stabilisce come scrivere i codici e i prezzi nel file. |

I file da portare alla cassa sono `ditronart.txt` e `ditronprm.txt`.

### Brainpos 8

Ha **Invio Globale Articoli**, **Invio Variazioni Articoli**, **Fine Giornata** e **Acquisizione Manuale File Vendite**, che lavorano come per le casse SysPC. I file vanno in `\brainpos\prg`.

### Aladino EPOS

Ha le stesse quattro operazioni di Brainpos 8. I file vanno in `C:\programmi\sgs\BOAladino`.

### Custom Retail

Ha le stesse quattro operazioni, con due differenze: l'invio produce solo `articoli.txt`, e in ricezione devi indicare la **Data delle Vendite**, perché il file della cassa non la contiene.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Articoli con Flag** | Quanti articoli sono in attesa di essere mandati. Si legge soltanto. |
| **Cliente** | Il cliente di cui mandare il saldo punti. Vuoto vale per tutti. |
| **Promozioni da Cancellare** | `COMPLETA` oppure uno degli intervalli `PARZIALE`. La scelta resta memorizzata su questo browser. |
| **Deposito** | Il magazzino da cui scaricare le vendite. Parte dal deposito principale della ditta. |
| **File Vendite (anche più d’uno)** | I file prodotti dalla cassa. |
| **Data delle Vendite** | Solo Custom Retail: il giorno a cui si riferiscono le vendite. |
| **Solo Articoli Modificati** | Solo Ditron: accesa, manda solo gli articoli cambiati. |
| **Azzeramento Articoli** | Solo Ditron: la cassa svuota il suo archivio articoli prima di caricare quelli nuovi. |
| **Invio Promozioni** | Solo Ditron: prepara anche il file delle promozioni. |
| **Tessere Clienti** | Solo Ditron: aggiunge le tessere dei clienti. |
| **Codici Alfanumerici** | Solo Ditron, in **Impostazioni**: accetta codici articolo con lettere. Vale solo su questo browser. |
| **Invio Prezzi Netti** | Solo Ditron, in **Impostazioni**: manda i prezzi già scontati. Vale solo su questo browser. |

L'esito di un invio elenca i file con il numero di righe e il pulsante **Scarica**. L'esito di una ricezione riporta righe lette, scontrini, movimenti, quantità, valore e i **Codici scartati**, cioè le vendite di codici che non esistono in archivio.

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Azzera** | Riporta i campi al valore di partenza. |
| **Genera file** | Prepara i file per la cassa. |
| **Acquisisci** | Carica le vendite dai file scelti. |
| **Salva** | Memorizza le **Impostazioni** Ditron. |
| **Scarica** / **Scarica tutti** | Scarica uno dei file preparati, o tutti. |
| **Stampa scarti** | Apre la [stampa degli scarti](stampa-scarti-ricezione.md) di questa ricezione. |

## Come si fa

### Mandare alla cassa gli articoli cambiati

1. Apri la voce della tua cassa.
2. Scegli **Invio Variazioni Articoli**; con le casse Ditron scegli **Invio Articoli** e lascia accesa **Solo Articoli Modificati**.
3. Premi **Genera file**.
4. Premi **Scarica tutti**.
5. Copia i file nella cartella indicata in fondo alla schermata.
6. Avvia il programma di scambio della cassa e controlla che li abbia letti.
7. Torna su Facile Next. Alla domanda *I file sono stati caricati sulla cassa? Azzero i flag variazioni?* premi **Sì, azzera**: compare *Flag azzerato su &lt;numero&gt; articoli.*

Se la cassa non ha letto i file rispondi **No**: gli articoli restano in attesa e partono al prossimo invio. Con le casse Ditron e Custom Retail la domanda non compare: azzera il segnale da [Flag Variazioni Articoli](flag-variazioni-articoli.md).

### Caricare le vendite della giornata

1. Fai la chiusura sulla cassa e recupera il file delle vendite.
2. Apri la voce della tua cassa e scegli **Fine Giornata**; con le casse Ditron scegli **Ricezione Vendite**.
3. Controlla il **Deposito**.
4. Scegli il file in **File Vendite (anche più d’uno)**.
5. Con le casse Custom Retail indica la **Data delle Vendite**.
6. Premi **Acquisisci**. L'esito dice quanti scontrini e movimenti sono stati scritti e se ci sono codici scartati.

!!! warning "Lo stesso file va caricato una volta sola"
    Se il programma avvisa *File già acquisito*, le vendite di quel file ci sono già. Con **Acquisisci lo stesso** scontrini e movimenti di magazzino raddoppiano.

### Sistemare i codici scartati

1. Nell'esito premi **Stampa scarti**.
2. In [Articoli](../archivi/articoli.md) crea l'articolo mancante, o aggiungi il codice a barre a quello giusto.
3. Registra lo scarico delle quantità scartate in [Movimenti](../magazzino/movimenti.md). Il file non va ricaricato: raddoppierebbe le vendite già entrate.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Non c'è niente da mandare alla cassa.* | Nessun articolo è cambiato. | Per mandare tutto usa **Invio Globale Articoli**. |
| *Indicare il deposito in cui scaricare le vendite.* | **Deposito** è vuoto. | Scegli il deposito. |
| *Scegliere il file delle vendite prodotto dalla cassa.* | Non hai scelto il file. | Sceglilo in **File Vendite (anche più d’uno)**. |
| *Scegliere i file DCnn-AAAAMMGG.TXT scaricati dalle casse.* | Come sopra, per le casse Ditron. | Scegli i file. |
| *Indicare la data delle vendite.* | Manca la data, con Custom Retail. | Indica il giorno delle vendite. |
| *Non e' impostata la causale di magazzino delle vendite nelle impostazioni della ditta.* | Manca la causale **Vendite**. | Impostala nella scheda della ditta, **Parametri Magazzino**. |
| *La causale &lt;codice&gt; delle vendite deve avere la relazione CLIENTI e il tipo SCARICO.* | La causale è di un altro tipo. | Correggila in [Causali di magazzino](../archivi/causali-magazzino.md) o scegline un'altra. |
| *Il file contiene scontrini non fiscali (100\|V\|009) ma non e' impostata la causale di magazzino delle vendite non fiscali nelle impostazioni della ditta.* | Manca la causale **Vendite Senza Documenti**. | Impostala nella scheda della ditta, **Parametri Magazzino**. |
| *Reparto Cassa … non impostato correttamente. Articolo …* | Il reparto o l'aliquota IVA dell'articolo non ha il reparto cassa. | Completa la tabella indicata nel messaggio e ripeti l'invio. |
| *Nessun File da Elaborare!* | Il file scelto non è fra quelli attesi. | Controlla nome e tipo del file nella nota in basso. |
| *Nessun cliente con tessera fidelity da trasferire.* | Nessun cliente ha la tessera. | Assegna la tessera nella scheda del [cliente](../archivi/clienti.md). |
| *Nessun PLU da trasferire.* | Nessun articolo ha un codice breve da mandare. | Se non usi i PLU, ignora l'avviso. |

## Vedi anche

- [Bilance](bilance.md)
- [Flag Variazioni Articoli](flag-variazioni-articoli.md)
- [Stampa Scarti da Ricezione](stampa-scarti-ricezione.md)
- [Scontrini](../vendite/scontrini.md)
