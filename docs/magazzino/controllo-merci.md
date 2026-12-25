---
title: Controllo Merci in Entrata
description: "Confronto fra ordini, carichi e fatture dei fornitori: numero di fattura, verifica delle righe, contabilizzazione."
percorso: Magazzino ▸ Controllo Merci in Entrata
pagina: ControlloMerciEntrata.vue
---

# Controllo Merci in Entrata

Mette insieme ordini, ricezioni e carichi di un periodo per controllare che la merce arrivata corrisponda a ciò che il fornitore ha fatturato.

!!! info "In sintesi"

    - **Dove si trova:** menu **Magazzino** ▸ **Controllo Merci in Entrata**
    - **Quando si usa:** quando arriva la fattura di merce già caricata con il DDT

---

## A cosa serve

La merce di solito arriva con il DDT e la fattura segue più tardi, spesso per più consegne insieme. Da qui trovi i carichi che aspettano la fattura, ne attribuisci il numero, confronti le righe e registri la fattura in contabilità.

Se qualcosa non torna, la verifica genera un documento di anomalia da contestare al fornitore.

## Prima di cominciare

- La merce dev'essere già registrata in [Carico Merci](carico-merci.md).
- Per il confronto automatico serve la fattura elettronica del fornitore e, nella scheda del [fornitore](../archivi/fornitori.md), l'indicazione dei codici con cui riconoscere gli articoli nella fattura.
- Per contabilizzare servono la [causale contabile](../archivi/causali-contabili.md) degli acquisti nelle impostazioni della ditta e i carichi con numero e data della fattura.

## La schermata

![Controllo Merci in Entrata: la schermata](../assets/img/magazzino/controllo-merci.png)

In alto ci sono i filtri, sotto la griglia con le righe di tipo Ordine, Ricezione e Carico. Si spuntano solo i carichi; in fondo vedi i totali di quelli spuntati. Un doppio clic apre il carico.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Fornitore**, **Deposito** | Limitano l'elenco. |
| **Da Data**, **A Data** | Il periodo: in partenza va dal primo all'ultimo carico in archivio. |
| **Tipo** | `TUTTI`, `DA VERIFICARE`, `VERIFICATI SENZA ANOMALIE`, `VERIFICATI CON ANOMALIE`, oppure i carichi con o senza numero di documento e di fattura. |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Cerca Carichi** (++f5++) | Compila la griglia con i filtri scelti. |
| **Num. Fattura** (++f3++) | Attribuisce numero e data della fattura ai carichi spuntati. |
| **Verifica Carichi** (++f2++) | Apre il confronto riga per riga, descritto più avanti. |
| **Contabilizza** | Prepara la registrazione di acquisto e la apre in [prima nota](../contabilita/prima-nota.md), da controllare e salvare. |
| **Modifica** (++f4++) | Apre il carico. |
| **Anomalia** (++f6++) | Apre il documento di anomalia collegato. |
| **Ordine** (++f9++) | Apre l'ordine collegato. |
| **Stampa**, **Stampa Dettagliata**, **Stampa Raggruppata** (++f7++) | Stampano i carichi, senza righe, con le righe o raggruppati. |

## Come si fa

### Attribuire il numero di fattura

1. Scegli il **Fornitore** e, in **Tipo**, i carichi senza numero di fattura.
2. Premi **Cerca Carichi**.
3. Spunta i carichi compresi nella fattura.
4. Premi **Num. Fattura**.
5. Compila **Numero Fattura** e **Data Fattura**.
6. Premi **Conferma**. Se compare un avviso, controllalo e premi **Conferma e Prosegui**.
7. Leggi il messaggio finale: dice a quanti carichi e a quante righe è stato attribuito il numero.

### Verifica Carichi

1. Spunta i carichi della stessa fattura e premi **Verifica Carichi**.
2. Carica la fattura: **Cerca Fattura XML** (++f4++) la cerca fra quelle ricevute, **Fattura XML** (++f3++) la prende da un file del computer.
3. Se non hai il file, premi **Acquisisci Dati** (++f2++) e scrivi articolo, quantità e importo di ogni riga della fattura.
4. Guarda la colonna **Esito**: `OK` se la quantità è uguale e l'importo differisce al massimo di 2 centesimi, `Anomalia` negli altri casi.
5. Premi **Filtra** (++f5++) per vedere solo le righe da controllare.
6. Se l'errore è nel carico, scegli la riga e premi **Correggi Riga** (++f7++): quantità, prezzo e sconti del movimento diventano quelli della fattura. **Correggi Prezzi** sistema prezzi e sconti di tutte le righe in anomalia.
7. Se ha ragione il carico, lascia l'anomalia. Con un doppio clic la togli o la segni a mano.
8. Premi **Chiudi Verifica** (++f8++) e conferma: i carichi risultano verificati e, se restano anomalie, vedi il numero del documento generato.

### Contabilizzare la fattura

1. Spunta i carichi con lo stesso numero e la stessa data di fattura.
2. Premi **Contabilizza**.
3. Controlla la registrazione che si apre.
4. Salvala: i carichi risultano contabilizzati.

## Controlli e messaggi

### Controllo Merci

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Indicare l'intervallo di date.* | Manca una delle due date. | Compilale. |
| *Nessun documento nel periodo indicato.* | I filtri non trovano nulla. | Allarga periodo o tipo. |
| *Nessun carico selezionato.* | Non hai spuntato carichi. | Spuntane almeno uno. |
| *È stato selezionato un carico dove non è indicato il numero della fattura.* | Alla verifica serve la fattura. | Usa **Num. Fattura**. |
| *Il numero della fattura non coincide per tutti i carichi selezionati.* | Hai mescolato fatture diverse. | Lascia i carichi di una sola fattura. |
| *Il fornitore non coincide per tutti i carichi selezionati.* | Hai mescolato fornitori. | Lascia un solo fornitore. |
| *È stato selezionato un carico già verificato e con anomalie.* | La verifica è già stata chiusa. | Apri il documento con **Anomalia**. |
| *Il carico n. &lt;numero&gt; ha gia' attribuito il num. di fattura &lt;numero&gt;.* | Stai sostituendo un numero già presente. | Prosegui solo se il vecchio è sbagliato. |
| *Il carico n. &lt;numero&gt; ha la data documento posteriore alla data della fattura.* | Le date non sono coerenti. | Controllale. |
| *Il Carico N. &lt;numero&gt; non ha attribuito il num. di fattura. Impossibile continuare !* | Hai contabilizzato un carico senza fattura. | Usa **Num. Fattura**. |
| *Causale Contabile acquisti non impostata o non valida !* | Manca la causale nelle impostazioni della ditta. | Impostala nella scheda della [ditta](../archivi/ditte.md). |

### Verifica dei carichi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *I carichi non hanno il numero della fattura.* | Manca il numero; un messaggio uguale esiste per la data. | Attribuiscili con **Num. Fattura**. |
| *Articolo non trovato sui carichi selezionati.* | L'articolo acquisito a mano non è fra le righe. | Controlla il codice. |
| *La riga scelta non ha un movimento di magazzino da correggere: è una riga che la fattura ha in più.* | L'articolo è in fattura ma non è stato caricato. | Aggiungilo al carico, se è arrivato, o lascia l'anomalia. |
| *Partita Iva/Codice fiscale della fattura non corrispondenti a quelli della ditta. Vuoi continuare?* | Il file è di un'altra azienda. | Scegli il file giusto. |
| *Codici aggancio fatture elettroniche non impostati per il fornitore &lt;fornitore&gt;* | Il programma non sa come riconoscere gli articoli. | Completa la scheda del fornitore. |
| *Il file XML non e' una fattura elettronica.* | File sbagliato. | Scegli il file ricevuto dal Sistema di Interscambio. |
| *Allegato della fattura non trovato.* | La fattura è in elenco ma il suo file non c'è. | Usa **Fattura XML** con il file del computer. |
| *È stato generato il documento di Anomalie N. &lt;numero&gt;* | La verifica è chiusa con differenze. | Gestiscilo in [Anomalie](anomalie.md). |
| *Verifica chiusa: nessuna anomalia.* | Tutto quadra. | Puoi contabilizzare. |

## Note

!!! warning "Correggere cambia il magazzino"

    **Correggi Riga** e **Correggi Prezzi** riscrivono i movimenti del carico con i dati della fattura. Contesta prima al fornitore le quantità che non hai ricevuto davvero.

## Vedi anche

- [Carico Merci](carico-merci.md)
- [Anomalie](anomalie.md)
- [Fatture elettroniche passive](../contabilita/fatture-elettroniche-passive.md)
