---
title: Dall'ordine alla fattura
description: Registrare l'ordine di un cliente e trasformarlo in fattura senza riscriverlo, direttamente o passando dal DDT.
---

# Dall'ordine alla fattura

**Risultato:** l'ordine di 6 sedie di ROSSI SRL è evaso e la fattura da 366,00 euro è emessa, senza aver riscritto le righe.

L'ordine è l'impegno preso con il cliente. Non scarica il magazzino: riserva la merce, così sai che è già promessa. A muoverla è il documento
che ne nasce.

## Che cosa serve

- Il cliente e l'articolo: vedi [Registrare il primo cliente](primo-cliente.md) e [Registrare il primo articolo](primo-articolo.md).
- La merce in magazzino: vedi [Caricare la merce](caricare-la-merce.md). Nell'esempio restano 6 sedie.

## Passi

### 1. Registra l'ordine

1. Apri **Ordini ▸ Ordini Clienti ▸ Gestione Ordini Clienti**.
2. Premi **Nuovo**.
3. In **Intestatario** scegli ROSSI SRL.
4. Premi **Salva**.
5. Premi **Aggiungi Riga**, scrivi *SEDIA01* in **Articolo** e *6* in **Quantità**.
6. Premi **Salva**: la riga entra nell'ordine, con il prezzo del listino.

### 2. Conferma l'ordine

Solo un ordine confermato riserva la merce e si può trasformare in un altro documento.

1. Controlla righe e **Pagamento**.
2. Premi **Conferma**: lo stato diventa **STAMPATO**.
3. Con **Email** puoi mandare la conferma al cliente.

### 3. Crea la fattura

1. Apri **Ordini ▸ Ordini Clienti ▸ Ordini in Lavorazione**: vedi gli ordini ancora aperti.
2. Spunta l'ordine di ROSSI SRL.
3. Premi **Documenti**: si apre **Emissione Documento**.
4. In **Tipo Documento** scegli **Fattura**.
5. Controlla **Registro** e **Sezione**.
6. Premi **Emetti**: il programma dice il numero della fattura e che l'ordine è evaso, poi apre la fattura.

### 4. Completa la fattura

La fattura appena creata è ancora da confermare: puoi correggerla.

1. Controlla righe, pagamento e totale: 300,00 euro più 66,00 di IVA, cioè 366,00.
2. Premi **Conferma**: il magazzino scende e nasce la scadenza.
3. Prosegui con l'invio e la contabilità come in [Emettere la prima fattura](prima-fattura.md).

!!! warning "L'ordine si chiude per intero"
    **Emetti** porta nella fattura tutto ciò che manca da consegnare e segna l'ordine come evaso. Se consegni solo una parte, non basta
    ridurre la quantità nella fattura: il resto non torna nell'ordine.

## Se la merce parte con il DDT

Il DDT è il documento che accompagna la merce. Conviene quando consegni oggi e fatturi più avanti, o quando riunisci più consegne in una
fattura sola.

1. Al passo 3 scegli **Documento di Trasporto** al posto di **Fattura**.
2. Controlla il DDT e premi **Conferma**: è la conferma a scaricare il magazzino.
3. Quando è il momento di fatturare apri **Vendite ▸ Doc. di Trasporto ▸ Emissione Fatture**.
4. Indica **Data Iniziale** e **Data Finale**, poi premi **Cerca Documenti**: i DDT confermati compaiono già spuntati.
5. Togli la spunta a quelli da non fatturare.
6. Controlla **N. Doc. Iniziale**, **Registro**, **Sezione** e **Data Documenti**.
7. Premi **Emetti Fatture** e conferma: in **Esito dell'Emissione** vedi le fatture create. Con **Anteprima** le controlli una per una.

Queste fatture nascono già confermate. I DDT dello stesso cliente finiscono su una fattura sola se nella sua scheda è spuntato **Raggruppa DDT in
Fatturazione Differita**; ognuno passa allo stato **FATTURATO**.

## Se gli ordini da fatturare sono molti

**Ordini ▸ Ordini Clienti ▸ Fatturazione da Ordini** funziona allo stesso modo, partendo dagli ordini confermati del periodo: li cerchi, li
spunti e premi **Emetti Fatture**. Degli ordini già consegnati in parte entra solo il resto, se l'ordine è **Frazionabile**. Anche qui le fatture nascono già confermate e scaricano il magazzino.

## Controllo finale

- In **Gestione Ordini Clienti** l'ordine è **EVASO**.
- In **Magazzino ▸ Interrogazione Articolo** l'esistenza della sedia è scesa da 6 a 0.
- Nello [scadenziario](../scadenze/scadenziario.md) c'è la nuova scadenza da 366,00 euro.

## Che cosa può andare storto

| Che cosa succede | Che cosa fare |
| --- | --- |
| *Il tipo di pagamento non e' stato impostato: sara' richiesto al momento della fatturazione.* | L'ordine si conferma lo stesso. Indica il **Pagamento** prima di confermare la fattura |
| *L'ordine non e' stato ancora confermato!* | Apri l'ordine e premi **Conferma** |
| *La data di consegna non puo' essere precedente alla data del documento.* | Correggi la data di consegna dell'ordine |
| Il programma segnala il fido e si ferma | Il cliente ha superato il credito che gli concedi: solo un amministratore può proseguire |
| *Nessun documento con questi criteri.* | Allarga il periodo e controlla che i documenti siano confermati |
| *La data delle fatture non puo' essere anteriore alla data finale della ricerca* | Sposta avanti **Data Documenti** o indietro **Data Finale** |
| *Data Iniziale e Data Finale sul filtro di ricerca non possono ricadere in due mesi diversi!* | Fattura un mese per volta: il controllo è attivo con **Controlla Date DDT** spuntato |
| Hai evaso l'ordine per errore | Aprilo e premi **Recupera**: torna salvato. Il documento già creato va annullato a parte |

Il dettaglio è in [Ordini clienti](../ordini/ordini-clienti.md) e in [Emissione fatture](../vendite/emissione-fatture.md).
