---
title: Bilance
description: "Invio degli articoli a peso alle bilance del banco e ricezione dei totali venduti, marca per marca."
percorso: Casse e Bilance ▸ Bilance
pagina: BilanceMarca.vue
---

# Bilance

Prepara gli articoli a peso per le bilance del banco e acquisisce i totali venduti. Ogni marca ha la sua voce di menu.

!!! info "In sintesi"

    - **Dove si trova:** menu **Casse e Bilance** ▸ **Bilance** ▸ la voce della tua marca
    - **Quando si usa:** quando cambiano prezzi o articoli del banco, e a fine giornata per caricare i totali

---

## A cosa serve

Sulla bilancia ogni articolo si richiama con un tasto numerato, il **PLU**. Il **bancone** è il numero del banco: lo stesso PLU può indicare articoli diversi su banconi diversi.

Facile Next genera il file che il programma della bilancia legge. Con le bilance ELGA parla invece direttamente con la bilancia, attraverso la porta seriale del PC.

## Prima di cominciare

- In [Articoli](../archivi/articoli.md) ogni articolo del banco deve avere **Num. PLU** e **Bancone**. Se due articoli hanno la stessa coppia, la bilancia ne tiene uno solo: controllala con le [Stampe Bilance](stampe-bilance.md).
- Per ricevere le vendite serve la causale **Vendite Senza Documenti** nella scheda della [ditta](../archivi/ditte.md), linguetta **Parametri Magazzino**.

| Marca | Bancone | PLU |
|---|---|---|
| ZENITH | da 1 a 99 | da 1 a 999 |
| OMEGA | da 0 a 19 | da 1 a 999 |
| MACCHI | da 1 a 99 | da 1 a 9999 |
| ELGA | da 1 a 99 | da 1 a 800 |
| DIBAL | da 0 a 99 | da 1 a 999 |
| HELMAC | da 1 a 99 | da 1 a 999 |

## La schermata

![Bilance: la schermata](../assets/img/casse/bilance.png)

A sinistra scegli l'operazione, a destra compaiono i campi, in basso trovi il nome del file e la cartella in cui copiarlo. Le voci «da Bilance» e «da File» caricano entrambe un file scelto da te: cambia solo quale file si aspettano.

### Bilance ZENITH

| Operazione | File |
|---|---|
| **Invio Variazioni Articoli** | `zenart.txt`. Contiene tutti gli articoli con PLU, non solo quelli cambiati: è il programma ZSServer a mandare alle bilance le variazioni. |
| **Cancellazione Archivi e Invio Articoli** | `zenart.txt`. La bilancia svuota il suo archivio e lo ricarica. |
| **Ricezione Totali Vendite da Bilance** | `zentotart.txt` |
| **Ricezione Totali Vendite da File** | `DC-AAAAMMGG.TXT`: un `zentotart.txt` conservato con la data nel nome |
| **Ricezione Scontrini da Bilance** | `zensco.txt` |
| **Ricezione Scontrini da File** | `sco-AAAAMMGG.TXT`: uno `zensco.txt` conservato con la data nel nome |

Con questi nomi le vendite prendono la data scritta nel nome; con un altro nome prendono quella di oggi.

### Bilance OMEGA

| Operazione | File |
|---|---|
| **Invio Articoli** | `manbil.dat`, da copiare in `C:\OMEGA` |
| **Ricezione Vendite** | `plu3NN.tot`: scegli quello con il numero più alto |
| **Acquisizione Vendita da File** | Un file `plu3NN.tot` conservato |

### Bilance MACCHI Driver BENCHCOMM

| Operazione | File |
|---|---|
| **Invio Articoli Bilance Macchi** | `macchiart.txt` e `macchiing.txt` |
| **Ricezione Vendite** | `totplu.txt` |

### Bilance BIZERBA

| Operazione | File |
|---|---|
| **Invio Variazioni Articoli** | `BZ00VARP.DAT` e `BZ00VATE.DAT`, oppure `WINVARP.DAT`, secondo il **Formato File** |
| **Ricezione Totali Vendite da Bilance** | `winmovp.dat` |
| **Ricezione Totali Vendite da File** | `bilAAMMGG.dat` |

L'invio ha tre campi suoi: **Formato File**, **Formato BANCONE + PLU** (quante cifre per il bancone e quante per il PLU: `3 + 3` o `2 + 4`) e **Invia Tutti gli Articoli**. Quest'ultima è accesa in partenza: spegnila per mandare solo gli articoli cambiati.

### Bilance ELGA

La bilancia si collega alla porta seriale del PC da cui usi Facile Next. Servono Google Chrome o Microsoft Edge.

| Operazione | Che cosa fa |
|---|---|
| **Invio Variazioni Articoli** | Manda gli articoli del bancone, uno per volta. |
| **Ricezione Totali Vendite da Bilance** | Legge gli 800 PLU, ne scarica una copia in un file e, se confermi, azzera i totali sulla bilancia e carica le vendite. |
| **Ricezione Totali Vendite da File** | Carica una copia `elgAAMMGG_BB.txt` già scaricata. |

### Bilance DIBAL

| Operazione | File |
|---|---|
| **Invio Variazioni Articoli - CS** | `articoli.txt`, da copiare in `C:\DIBAL`, per i modelli CS |
| **Invia Variazioni Articoli - D900** | `articoli.txt`, per i modelli D900 |
| **Ricezione Vendite** | I file `.txt` di `C:\DIBAL\SCONTRINI`, anche più d'uno |

La data delle vendite è quella di ultima modifica del file: carica sempre i file originali, non copie rifatte.

### Bilance HELMAC

C'è solo **Invio Articoli**, che prepara `helmacplu.dat`. Le vendite non si ricevono.

### Bilance METTLER TOLEDO - WINSHOP

| Operazione | File |
|---|---|
| **Invio Variazioni Articoli** e **Invio Globale Articoli** | `4plu-seq.dat`. Il contenuto è lo stesso: cambia il comando con cui lo carichi, indicato in fondo alla schermata. |
| **Ricezione Vendite da Bilance** | `4VPLU-SQ.DAT` |
| **Ricezione Vendite da File** | `bilAAMMGG.dat` |

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Deposito** | Il magazzino da cui scaricare le vendite. |
| **File Vendite** | Il file prodotto dalla bilancia. |
| **Bancone** | Solo ELGA: il banco con cui comunicare, da 1 a 99. Resta memorizzato su questo browser. |
| **Data delle Vendite** | Solo ELGA da file: viene ricavata dal nome del file e si può correggere. |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Azzera** | Riporta i campi al valore di partenza. |
| **Genera file** | Prepara i file per la bilancia. |
| **Acquisisci** | Carica le vendite dal file scelto. |
| **Invia alla bilancia** | Solo ELGA: comincia l'invio sulla porta seriale. |
| **Ricevi dalla bilancia** | Solo ELGA: legge i totali dalla bilancia. |
| **Interrompi** | Solo ELGA: ferma lo scambio in corso. |

## Come si fa

### Mandare gli articoli alla bilancia con un file

1. Apri la voce della tua marca.
2. Scegli l'operazione di invio.
3. Premi **Genera file** e conferma.
4. Scarica i file dall'esito.
5. Copiali nella cartella indicata in fondo alla schermata.
6. Avvia il programma della bilancia indicato nella stessa nota: i prezzi nuovi compaiono sulla bilancia.

L'invio alle bilance non spegne il segnale degli articoli cambiati: se non hai casse che lo usano, spegnilo da [Flag Variazioni Articoli](flag-variazioni-articoli.md).

### Mandare gli articoli a una bilancia ELGA

1. Apri **Bilance ELGA** e scegli **Invio Variazioni Articoli**.
2. Indica il **Bancone**.
3. Premi **Invia alla bilancia**.
4. Alla domanda *Vuoi trasferire gli articoli alle bilance?* premi **Sì**.
5. Se il browser chiede la porta, scegli quella a cui è collegata la bilancia.
6. Aspetta la fine: l'esito riporta gli articoli inviati, quelli rifiutati e quelli senza risposta.

### Caricare i totali venduti

1. Recupera il file dal programma della bilancia.
2. Scegli l'operazione di ricezione.
3. Controlla il **Deposito** e scegli il file.
4. Premi **Acquisisci**: l'esito riporta quantità, valore e codici scartati.

### Ricevere i totali da una bilancia ELGA

1. Scegli **Ricezione Totali Vendite da Bilance**.
2. Indica **Bancone** e **Deposito**.
3. Premi **Ricevi dalla bilancia** e aspetta la lettura.
4. Conserva la copia che il browser scarica.
5. Alla domanda sull'azzeramento premi **Azzera**: i totali sulla bilancia tornano a zero e le vendite entrano in Facile Next.

Se rispondi **No** le vendite non vengono caricate. Così lo stesso totale non può entrare due volte.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Confermi la cancellazione degli archivi bilance e la ritrasmissione completa?* | Hai chiesto lo svuotamento delle bilance ZENITH. | Conferma solo se il banco può restare fermo il tempo dell'invio. |
| *I formati scelti sono diversi da quelli memorizzati nella ditta. Vuoi memorizzarli?* | Hai cambiato i formati BIZERBA. | **Memorizza** per ritrovarli la prossima volta. |
| *Nessun articolo da trasferire alle bilance.* | Nessun articolo ha PLU e bancone validi. | Compila **Num. PLU** e **Bancone** nella scheda dell'articolo. |
| *Non e' stato trovato nessun articolo con la gestione bilancia attiva!* | Come sopra. | Come sopra. |
| *Scegliere il file delle vendite prodotto dalle bilance.* | Non hai scelto il file. | Scegli il file. |
| *Deposito Attivo non Impostato!* | Manca il deposito. | Scegli **Deposito**, o imposta **Deposito Principale** nella scheda della ditta. |
| *&lt;nome&gt;: Formato File non Valido! (atteso plu3NN.tot)* | Il file OMEGA ha un altro nome. | Scegli il file `plu3NN.tot`. |
| *Manca la causale di magazzino «Vendite Senza Documenti»: va impostata nella scheda della ditta, Parametri Magazzino.* | La ditta non ha la causale per scaricare le vendite. | Impostala nella scheda della [ditta](../archivi/ditte.md) e ripeti la ricezione. |
| *Bancone/PLU non trovato in anagrafica* | Fra gli scarti: nessun articolo ha quella coppia. | Correggi la scheda dell'articolo e registra a mano lo scarico. |
| *Indicare il bancone (da 1 a 99).* | Manca il bancone ELGA. | Indicalo. |
| *Non è stato trovato nessun articolo con PLU per il bancone &lt;numero&gt;.* | Il bancone indicato non ha articoli. | Controlla il numero e la scheda degli articoli. |
| *Questo browser non gestisce la porta seriale (Web Serial API): usare Google Chrome o Microsoft Edge sul PC collegato alla bilancia.* | Stai usando un altro browser. | Apri Facile Next con Chrome o Edge. |
| *La pagina non è in un contesto sicuro: la porta seriale si può usare solo da https:// o da http://localhost.* | L'indirizzo di Facile Next non è protetto. | Usa l'indirizzo che comincia con `https://` o chiedi all'assistenza. |
| *Caricare un file ELGA per volta (un file = un bancone).* | Hai scelto più file. | Caricane uno per volta. |

## Vedi anche

- [Stampe Bilance](stampe-bilance.md)
- [Casse](casse.md)
- [Stampa Scarti da Ricezione](stampa-scarti-ricezione.md)
