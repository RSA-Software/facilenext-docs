---
title: Emettere la prima fattura
description: Dalla fattura vuota alla registrazione in contabilità - compilare, confermare, inviare la fattura elettronica e controllarne l'esito.
---

# Emettere la prima fattura

**Risultato:** la fattura di 4 sedie a ROSSI SRL, da 244,00 euro, è emessa, trasmessa e registrata in contabilità.

Una fattura passa per quattro momenti distinti:

| Momento | Che cosa succede |
| --- | --- |
| **Salva** | Il documento esiste ed è ancora modificabile. Non muove niente |
| **Conferma** | Il documento è emesso: scarica il magazzino e crea la scadenza |
| **Invio FE** | La fattura elettronica viene trasmessa |
| **Contabilizza** | Nasce la registrazione in prima nota |

## Che cosa serve

- Il cliente, con pagamento e codice destinatario o PEC: vedi [Registrare il primo cliente](primo-cliente.md).
- L'articolo con il prezzo: vedi [Registrare il primo articolo](primo-articolo.md).
- I parametri della [ditta](../archivi/ditte.md): registro delle fatture, causali e collegamento per l'invio.

## Passi

### 1. Intesta la fattura

1. Apri **Vendite ▸ Fatture ▸ Gestione Fatture**.
2. Premi **Nuova**.
3. In **Intestatario** scegli ROSSI SRL con la lente. **Pagamento**, **Banca** e **Agente** arrivano dalla sua scheda.
4. Controlla la **Data** e il **Registro**, cioè la serie di numerazione.
5. Controlla il **Pagamento**: decide quando scade la fattura.
6. Premi **Salva**: il documento è registrato e **Aggiungi Riga** si accende.

### 2. Aggiungi gli articoli

1. Premi **Aggiungi Riga**.
2. In **Articolo** scrivi *SEDIA01*. Il prezzo arriva dal listino del cliente.
3. In **Quantità** scrivi *4*.
4. Controlla **Prezzo** e **Codice IVA**.
5. Premi **Salva**: la riga entra nella fattura.
6. Apri la linguetta **Totali**: leggi 200,00 di imponibile, 44,00 di IVA e 244,00 di totale.

### 3. Conferma

Finché non confermi, per il magazzino e per lo scadenziario la fattura non esiste.

1. Rileggi intestatario, righe e totale.
2. Premi **Conferma**: lo stato diventa **STAMPATA** e i campi si bloccano.
3. Premi **Esp. PDF** per vedere la copia di cortesia, o **Email** per mandarla al cliente.

Se il pagamento è in contanti o con carta, il programma chiede *Vuoi inserire l'incasso della Fattura?*. Con **Sì** registri subito
l'[incasso](incassare-una-fattura.md).

### 4. Invia la fattura elettronica

La fattura va al Sistema di Interscambio, il servizio dell'Agenzia delle Entrate che la consegna al cliente.

1. Premi **Esporta FE**, poi **Esporta**: scarichi il file senza trasmetterlo. Se ci sono errori li vedi adesso.
2. Premi **Invio FE**: si apre **Invia Fattura Elettronica**.
3. Nel riquadro **Destinatario** controlla **Codice Destinatario** e **PEC**.
4. Premi **Invia**: la finestra si chiude e nella linguetta **Generale** compare *Inviata Digithub il &lt;data&gt;*.

!!! warning "L'invio trasmette davvero la fattura"
    Non è una prova: appena premi **Invia** la fattura viene trasmessa al Sistema di Interscambio e non si richiama. Un errore scoperto
    dopo si corregge di norma con una nota di credito. Senti il tuo commercialista.

Se il programma elenca degli errori, rispondi **Sì** a *Vuoi abbandonare l'invio?* e correggi la causa. **Forza Invio** trasmette la fattura
nonostante gli errori: usalo solo se te lo indica l'assistenza.

### 5. Controlla l'esito

Inviata non vuol dire accettata: il Sistema di Interscambio può scartarla.

1. Più tardi riapri la fattura.
2. Premi **Controlla Esiti**: vedi gli stati e le notifiche ricevute.
3. Se è scartata, leggi il motivo e correggi. Una fattura scartata è come non emessa.

Per seguire molte fatture insieme usa il [Cruscotto Fatture Elettroniche](../vendite/cruscotto-fatture.md). Per inviarle in una volta sola,
l'[Invio massivo](../vendite/invio-massivo-fatture.md).

### 6. Registra in contabilità

Finché non la contabilizzi, la fattura non entra nei registri IVA. Se nella scheda della ditta è spuntato
**Contabilizzazione Immediata Documenti**, lo stato è già **CONTABILIZZATA** e questo passo è fatto.

1. Apri **Vendite ▸ Fatture ▸ Contabilizza Fatture**.
2. Scegli il **Registro** e il periodo, con **Da Data** e **A Data**.
3. Lascia vuota la **Data Contabilizzazione** per usare la data di ogni fattura.
4. Premi **Contabilizza** e conferma: leggi *Contabilizzate 1 fatture su 1 esaminate.*

## Controllo finale

- In **Gestione Fatture** la fattura è **CONTABILIZZATA**.
- In **Magazzino ▸ Interrogazione Articolo** l'esistenza della sedia è scesa da 10 a 6.
- Nello [scadenziario](../scadenze/scadenziario.md) c'è una scadenza di ROSSI SRL da 244,00 euro, a 30 giorni.

## Che cosa può andare storto

| Che cosa succede | Che cosa fare |
| --- | --- |
| **Aggiungi Riga** è spento | Salva prima la fattura |
| Il prezzo è zero | L'articolo non ha prezzo nel listino del cliente: scrivilo nella riga o completa il listino |
| *Da correggere prima di procedere:* | La conferma è bloccata: l'elenco dice che cosa manca, per esempio *Indicare il tipo di pagamento !* |
| *Da verificare:* | Anche questo ferma la conferma, per esempio quando il cliente supera il fido o manca la merce: sistema la causa e premi di nuovo **Conferma** |
| Ti accorgi di un errore dopo la conferma, prima dell'invio | Premi **Annulla Doc.**: magazzino, scadenze e provvigioni vengono stornati. Poi **Ripristina** lo riporta modificabile |
| *Indicare il Codice Destinatario o la PEC.* | Scrivili nella finestra di invio e completa anche la scheda del cliente |
| *Errori di Comunicazione Fattura n.&lt;numero&gt;* | La fattura non è stata trasmessa: controlla il collegamento e riprova |
| Il programma avvisa che la fattura è già stata inviata | Premi **Annulla**. **Invia comunque** la trasmette una seconda volta |

Tutti i campi sono descritti in [Il documento di vendita](../vendite/documento.md), l'elenco in
[Gestione documenti](../vendite/gestione-documenti.md).

**Prossimo passo:** [Incassare una fattura](incassare-una-fattura.md).
