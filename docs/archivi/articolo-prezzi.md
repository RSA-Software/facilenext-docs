---
title: Prezzi e fornitori dell'articolo
description: "Listini di vendita e di acquisto, ricarico, codici dei fornitori e promozioni di un articolo."
percorso: Archivi ▸ Articoli ▸ Gestione Articoli ▸ scheda dell'articolo
pagina: ArticoliEdit.vue
---

# Prezzi e fornitori dell'articolo

Le sezioni del gruppo **Commerciale** della scheda e la finestra **Ricarico Articoli**.

!!! info "In sintesi"

    - **Dove si trova:** Archivi ▸ Articoli ▸ Gestione Articoli ▸ scheda dell'articolo
    - **Quando si usa:** per cambiare i prezzi di un solo articolo o vedere da chi lo compri

---

## A cosa serve

Un articolo può avere un prezzo diverso per ogni listino di vendita e un prezzo d'acquisto per ogni fornitore. Qui li vedi e li cambi tutti per un solo articolo.

Esempio: il fornitore ha aumentato il prezzo. Premi **Ricarico**, scrivi il nuovo costo e guardi come cambiano prezzo e margine su ogni listino prima di salvare.

Per molti articoli insieme usa [Gestione Listini](listini-vendita.md).

## Prima di cominciare

- L'articolo deve essere già salvato.
- Almeno un listino nella [Tabella Listini](tabella-listini.md).

## La schermata

![Prezzi e fornitori dell'articolo: la schermata](../assets/img/archivi/articolo-prezzi.png)

Nella scheda premi **Mostra menu** e scegli **Listini**, **Fornitori** o **Promozioni**. **Ricarico** è un pulsante in alto; **Codici Articolo Fornitori** sta sotto **Altri**.

## Campi e indicatori

### Listini

Elenca tutti i listini di vendita, anche quelli in cui l'articolo non ha ancora un prezzo: **Prezzo**, sette sconti in cascata (ognuno si applica a ciò che resta dopo il precedente), **Netto** e **Provv.**

La finestra **Gestione Listino Articolo**, che si apre con **Modifica**, ha tre righe a confronto: **Ult. Acquisto**, **Attuale** e **Nuovo**.

| Elemento | Descrizione |
|---|---|
| **Prezzo**, sconti, **Netto** | Il prezzo nuovo e i suoi sconti. |
| **% Ric.** | Il ricarico, cioè il guadagno in percentuale sul costo. Se lo scrivi, ricalcola il prezzo. |
| **% Mar.** | Il margine, cioè il guadagno in percentuale sul prezzo di vendita. Se lo scrivi, ricalcola il prezzo. |
| **Decorrenza** | Da quando vale il prezzo. Con una data futura il listino attuale non cambia: si registra una variazione in attesa. |
| **% Provvigioni** | Le percentuali per l'agente e per il capo area, per tipo di vendita. |
| Sconti per quantità | Sei scaglioni: **Da Q.tà**, **A Q.tà**, **% Sconto**. |

### Ricarico Articoli

| Elemento | Descrizione |
|---|---|
| **Prezzo Acquisto**, **Sconti** | Il costo da cui partire. |
| **Netto Imponibile**, **Netto Ivato** | Il costo senza e con IVA. |
| **Costo Unitario**, **Spese Unit.** | Il costo con le spese aggiunte. Le spese si scrivono solo se la ditta calcola il ricarico sul costo. |
| **Data Variazione** | Con una data futura registra una variazione in attesa invece di cambiare i listini. |
| **% Fissa**, **% Lis.** | Le percentuali di ricarico previste. |
| **%Ricarico**, **%Margine**, **Prezzo Impo.**, **Prezzo Ivato** | Si possono scrivere: cambiandone uno si ricalcolano gli altri. |
| Pallino sulla riga | Il listino cambierà al salvataggio. |
| **Ultimi Acquisti** | La seconda linguetta: gli ultimi cento acquisti nel deposito. |

### Fornitori

I listini d'acquisto dell'articolo: **Fornitore**, **Codice Fornitore**, **Prezzo**, sette sconti e **Netto**. Fornitore e codice non si cambiano su una riga già salvata: elimina la riga e reinseriscila.

### Codici Articolo Fornitori

I codici, al massimo di 25 caratteri, con cui ogni fornitore chiama l'articolo. Servono a riconoscerlo quando carichi la merce. **Mostra** ▸ **Fornitore** restringe l'elenco a un fornitore.

### Promozioni

Si consulta soltanto. **Sellout** sono le promozioni di vendita, con in cima quella che ha la priorità più alta; **Sellin** le offerte dei fornitori sugli acquisti.

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Modifica** (Listini) | Apre la finestra **Gestione Listino Articolo**. Vale anche il doppio clic. |
| **Cancella** ++f6++ | Nella finestra del listino, toglie l'articolo da quel listino. |
| **Salva** ++f2++ | Registra la finestra aperta. |
| **Ultimi Acquisti** ++f6++ | Nel ricarico, mostra gli ultimi acquisti. |
| **Precedente** ++f3++, **Successivo** ++f4++ | Nel ricarico, passano da un articolo all'altro quando ne hai aperti più di uno. |
| **Aggiungi**, **Elimina**, **Aggiorna** | Nelle sezioni con un elenco, inseriscono, tolgono una riga o rileggono i dati. |

## Come si fa

### Cambiare il prezzo su un listino

1. Apri la sezione **Listini**.
2. Clicca due volte il listino.
3. Scrivi il prezzo, oppure il ricarico o il margine, nella riga **Nuovo**.
4. Controlla la **Decorrenza**.
5. Premi **Salva**: l'elenco mostra il nuovo prezzo.

### Rifare tutti i prezzi partendo dal costo

1. Premi **Ricarico**.
2. Scrivi **Prezzo Acquisto** e **Sconti**.
3. Controlla i listini segnati con il pallino e correggi prezzo o ricarico dove serve.
4. Premi **Salva**: un messaggio dice quanti listini sono stati aggiornati.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *La data è successiva a oggi: verrà registrata una variazione di listino, il listino attuale non cambia.* | La decorrenza è futura. | Il prezzo cambierà quando userai [Apporta Variazioni](apporta-variazioni.md). |
| *La data indicata e' antecedente alla data odierna!* | La decorrenza è passata. | Continua solo se è voluto. |
| *Non e' stato modificato alcun dato!* | Hai salvato senza cambiare nulla. | Cambia il prezzo o chiudi. |
| *Gli scaglioni di quantita' non sono validi: devono essere crescenti e con quantita' finale non inferiore a quella iniziale.* | Gli scaglioni si sovrappongono. | Correggi **Da Q.tà** e **A Q.tà**. |
| *Vuoi cancellare il listino di questo articolo?* | Hai premuto **Cancella**. | Conferma per togliere il prezzo. |
| *Non è stato scritto nulla.* | Nel ricarico nessun listino è cambiato. | Cambia almeno un valore. |
| *Nessun acquisto dell'articolo in questo deposito.* | Non ci sono acquisti da mostrare. | Niente. |
| *Fornitore non trovato.* | Il codice del fornitore non esiste. | Sceglilo con la lente. |
| *Indicare il fornitore.* | Manca il fornitore. | Sceglilo. |
| *Indicare il codice con cui il fornitore identifica l'articolo.* | Manca il **Codice Fornitore**. | Scrivilo. |
| *Eliminare il listino del fornitore &lt;fornitore&gt;?* | Hai premuto **Elimina**. | Conferma. |
| *Codice &lt;codice&gt;: lo elimini?* | Stai togliendo un codice fornitore. | Conferma. |

## Note

- Se l'articolo fa parte di un gruppo mix, il ricarico copia i prezzi anche sugli altri articoli del gruppo.
- Senza il permesso sui listini puoi aprire **Ricarico**, ma non salvare.

## Vedi anche

- [Scheda dell'articolo](articolo-scheda.md)
- [Gestione Listini](listini-vendita.md)
- [Listini Fornitori](listini-fornitori.md)
- [Promozioni](../vendite/promozioni-sellout.md)
