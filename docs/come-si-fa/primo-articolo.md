---
title: Registrare il primo articolo
description: Creare un articolo e dargli il prezzo di vendita, così che ordini, carichi e fatture lo trovino pronto.
---

# Registrare il primo articolo

**Risultato:** la «Sedia da ufficio» è in archivio con IVA, unità di misura e prezzo di vendita di 50,00 euro.

## Che cosa serve

- L'[aliquota IVA](../archivi/aliquote-iva.md) da applicare. Nell'esempio 22%.
- Il conto dei ricavi del [piano dei conti](../archivi/piano-dei-conti.md). Il programma propone quello della [ditta](../archivi/ditte.md).
- L'unità di misura e, se le usi, la categoria merceologica e il reparto: vedi [Tabelle di magazzino](../archivi/tabelle-magazzino.md).

## Passi

### 1. Crea la scheda

1. Apri **Archivi ▸ Articoli ▸ Gestione Articoli**.
2. Premi **Aggiungi**.
3. In **Codice** scrivi *SEDIA01*: al massimo 15 caratteri. Scegli una regola e mantienila, perché il codice è ciò che digiterai più
   spesso.
4. In **Descrizione Articolo** scrivi *Sedia da ufficio*: è il testo che il cliente legge in fattura.

!!! warning "Caratteri non ammessi nel codice"
    Non usare `/ . ? _ % * \`. Al loro posto va bene il trattino.

### 2. Completa i dati che servono alla fattura

1. In **Codice Conto** controlla il conto dei ricavi: dice alla contabilità dove registrare la vendita. Non può restare vuoto.
2. In **Codice IVA** controlla l'aliquota.
3. In **Unità di Misura** scegli i pezzi.
4. Se le usi, scegli **Reparto** e **Categoria Merceologica**: ti serviranno nelle statistiche.
5. Premi **Salva**: compare *I dati sono stati correttamente salvati!*

### 3. Dai il prezzo di vendita

Il prezzo sta nel listino, non nella scheda: così lo stesso articolo può avere prezzi diversi per clienti diversi.

1. Apri il menu a destra della scheda e scegli **Listini**.
2. Fai doppio clic sul listino assegnato a ROSSI SRL. Si apre **Gestione Listino Articolo**.
3. Nella riga **Nuovo**, sotto **Prezzo**, scrivi *50,00*.
4. In **Decorrenza** lascia la data di oggi.
5. Premi **Salva**: nell'elenco dei listini compare il prezzo.

Se la decorrenza è futura il prezzo attuale non cambia: viene registrata una variazione, che va poi applicata dai
[Listini di vendita](../archivi/listini-vendita.md).

## Controllo finale

Premi ++ctrl+k++ e scrivi *sedia*: fra i risultati c'è l'articolo. Aprilo: in **Listini** vedi 50,00 euro. L'**Esistenza** è zero, perché
la merce non è ancora arrivata.

## Che cosa può andare storto

| Che cosa succede | Che cosa fare |
| --- | --- |
| *Codice non valido* | Il codice contiene la barra: sostituiscila con un trattino |
| *Il codice dell'articolo contiene un carattere non ammesso (&lt;carattere&gt;)* | Togli il carattere indicato |
| *Il codice conto è obbligatorio: indica mastro, conto e sottoconto.* | Scegli il **Codice Conto** con la lente. Messaggi simili compaiono se mancano codice o descrizione |
| La linguetta **Listini** non c'è | Salva l'articolo: compare dopo il primo salvataggio |
| *Non e' stato modificato alcun dato!* | Hai premuto **Salva** nel listino senza scrivere il prezzo |
| Non sai se scrivere il prezzo con o senza IVA | Guarda la spunta **IVA Inclusa** nella scheda dell'articolo: se è spenta, il prezzo è senza IVA |

Tutti i campi sono descritti in [Gestione Articoli](../archivi/articoli.md).

**Prossimo passo:** [Caricare la merce](caricare-la-merce.md).
