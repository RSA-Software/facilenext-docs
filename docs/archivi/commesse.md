---
title: Commesse di contabilità analitica
description: "Budget, contratti, avanzamenti, costi e ricavi di ogni commessa."
percorso: Archivi ▸ Commesse di contabilità analitica
pagina: CommesseView.vue
---

# Commesse di contabilità analitica

Segue un lavoro dall'inizio alla fine: quanto vale, quanto prevedi di spendere, quanto hai speso e quanto hai fatturato.

!!! info "In sintesi"

    - **Dove si trova:** Archivi ▸ Commesse di contabilità analitica
    - **Quando si usa:** quando un lavoro ha un proprio budget e vuoi conoscerne il risultato

---

## A cosa serve

La **commessa** è un lavoro da tenere sotto controllo, come un cantiere o un progetto. Per esempio, per «RISTRUTTURAZIONE SEDE» di ROSSI SRL inserisci un contratto da 100.000 euro e il budget per centro di costo. Poi indichi la commessa in acquisti, ordini e prima nota: la scheda somma costi e ricavi da sola.

## Prima di cominciare

- Il committente in [Clienti](clienti.md).
- I [centri di costo](centri-di-costo.md) su cui dividere il budget.
- Per gli avanzamenti, le fatture emesse registrate in [Prima nota](../contabilita/prima-nota.md) con la commessa indicata.

## La schermata

![Commesse di contabilità analitica: la schermata](../assets/img/archivi/commesse.png)

L'elenco mostra **Codice**, **Descrizione**, **Committente** e **Importo**. La scheda si apre in una linguetta propria. Le sue sezioni stanno nel menu laterale, che si apre con **Mostra menu**; tutte tranne **Generale** compaiono dopo il primo salvataggio.

## Campi e indicatori

### Generale

| Elemento | Descrizione |
|---|---|
| **Codice** | Assegnato dal programma. |
| **Descrizione** | Obbligatoria. |
| **Committente** | Il cliente. La lente apre la ricerca. |
| **Data Inizio**, **Data Fine**, **Data Consegna** | I tempi del lavoro. |
| **Valore (somma contratti)** | Sola lettura: la somma dei contratti. |
| **Budget** | Sola lettura: la somma del budget previsto. |
| **% Fatturato** | Sola lettura: il fatturato degli avanzamenti rispetto al valore. |
| **CIG**, **CUP** | I codici di gara e di progetto dei lavori pubblici. |
| **Tecnico di riferimento**, **Contatto Email** | Chi segue il lavoro. |

### Le altre sezioni

| Sezione | Che cosa contiene |
|---|---|
| **Budget** | Una riga per centro di costo: **Previsto** lo scrivi tu, **Consuntivo** è lo speso, **Scostamento %** la differenza. In rosso dove hai speso più del previsto. |
| **Contratti** | **Nome contratto**, **Importo**, **Tipo Pagamento** (Milestone o SAL), **Termini di pagamento**. |
| **Subappaltatori** | I lavori affidati ad altri: **Fornitore**, **Importo**, **Descrizione attività**, contratto e ordine. In fondo, i **SAL del subappaltatore**. |
| **Milestone/SAL** | Gli avanzamenti da fatturare, contratto per contratto. |
| **Costi - Analitica**, **Ricavi - Analitica** | Le registrazioni di prima nota della commessa, con il totale. Filtri **Dal** e **Al**; per i costi anche **Cod. Fornitore** (0 = tutti). |
| **Centri Costo** | I costi per centro, con periodo e totale. |
| **Grafico** | L'andamento nel tempo di costi e ricavi. |
| **Varianti** | Le modifiche concordate con il committente: importo e giorni in più o in meno. |
| **Claims** | Le richieste che avanzi tu, ancora da riconoscere, con gli stessi campi delle varianti. |
| **Ordini Forn.**, **Carichi** | Gli ordini ai fornitori e i carichi di merce della commessa. |
| **Note**, **Allegati** | Testo libero e file collegati. |

Una **milestone** è una tappa che vale una percentuale del contratto; un **SAL** (stato avanzamento lavori) si fattura per quanto eseguito.

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Salva** ++f2++ | Registra la commessa o la scheda aperta. |
| **Piano Fatt.** | Scarica in Excel il piano di fatturazione. |
| **Monitoraggio** | Scarica in Excel la scheda di monitoraggio. |
| **Elenco** | Torna all'elenco. |
| **Stampa**, **Allegati PDF**, **Email**, **Esp. Excel** | Nelle sezioni dei costi: stampano la lista, scaricano gli allegati PDF, li mandano per email, esportano. |

**Piano Fatt.** e **Monitoraggio** sono attivi solo su una commessa salvata. I comandi dell'elenco sono descritti in [Finestra di lavoro](../introduzione/finestra-di-lavoro.md).

## Come si fa

### Aprire una commessa

1. Nell'elenco premi **Aggiungi**, scrivi la **Descrizione** e scegli il **Committente**.
2. Premi **Salva**: nel menu laterale compaiono le altre sezioni.
3. In **Contratti** premi **Aggiungi**, compila nome, importo e tipo di pagamento, poi **Salva**.
4. In **Budget** scrivi il **Previsto** per centro di costo e premi **Salva**.
5. Torna in **Generale**: **Valore** e **Budget** sono aggiornati.

### Collegare una fattura a un avanzamento

1. Apri **Milestone/SAL** e scegli il **Contratto**.
2. Premi **Aggiungi**, dai un numero all'avanzamento e premi **Salva**.
3. Riapri l'avanzamento: in **Da assegnare** ci sono le fatture emesse della commessa.
4. In **Importo** scrivi la parte da assegnare e fai doppio clic sulla riga: la fattura passa in **Movimenti collegati** e gli importi si ricalcolano.

Un doppio clic su una fattura collegata la scollega.

### Controllare un subappaltatore

1. In **Subappaltatori** apri la scheda del fornitore.
2. In **SAL del subappaltatore** premi **Aggiungi**, scrivi il **Numero SAL** e premi **Salva**.
3. Riapri il SAL e collega le fatture passive da **Non ancora utilizzate**: l'**Importo** si aggiorna.
4. Metti **Stato** su **OK** quando l'avanzamento è verificato.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Nessun contratto: creane uno nella linguetta Contratti prima di gestire il piano di fatturazione.* | La commessa non ha contratti. | Aggiungine uno. |
| *Salva il SAL per poter collegare i movimenti di prima nota.* | L'avanzamento non è ancora salvato. | Premi **Salva** e riaprilo. |
| *Salva il SAL per poter collegare le fatture passive.* | Il SAL del subappaltatore non è ancora salvato. | Premi **Salva** e riaprilo. |
| *Indicare l'importo da assegnare a questo SAL.* | Importo a zero. | Scrivi quanto assegnare. |
| *L'importo deve avere lo stesso segno dell'imponibile della fattura.* | Importo positivo su una nota di credito, o il contrario. | Usa il segno del documento. |
| *L'importo supera la parte della fattura ancora da assegnare.* | La fattura è già in parte assegnata altrove. | Riduci l'importo. |
| *L'importo supera quanto previsto per questa milestone. Collegare lo stesso?* | Il fatturato supera la percentuale prevista. | **Sì** per collegare lo stesso, **No** per correggere. |
| *Non è presente alcun allegato PDF per le righe elencate.* | Le registrazioni non hanno PDF. | Allegali in prima nota. |
| *Non è possibile eliminare il record.* | La commessa è usata in documenti, movimenti, prima nota o scadenze. | Lasciala in archivio. |

## Note

Se un costo non compare, manca la commessa sulla sua registrazione: correggi quella, non la scheda.

## Vedi anche

- [Centri di Costo/Ricavo](centri-di-costo.md)
- [Prima nota](../contabilita/prima-nota.md)
- [Ordini fornitori](../ordini/ordini-fornitori.md)
