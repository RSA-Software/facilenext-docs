---
title: Tassonomie
description: "L'albero delle categorie del negozio online e gli articoli che ne fanno parte."
percorso: Archivi ▸ Articoli ▸ Tassonomie
pagina: TassonomieView.vue
---

# Tassonomie

Gestisce le categorie ad albero e le attribuisce agli articoli.

!!! info "In sintesi"

    - **Dove si trova:** Archivi ▸ Articoli ▸ Tassonomie
    - **Quando si usa:** per costruire le categorie e assegnarle a molti articoli insieme

---

## A cosa serve

Una tassonomia è una classificazione a più livelli, come quella che vedi a sinistra in un negozio online: *Abbigliamento* ▸ *Uomo* ▸ *Camicie*. Un articolo può stare in più voci.

Esempio: crei la voce *Saldi*, elenchi gli articoli invernali e la attribuisci a tutti con un clic.

## Prima di cominciare

- Gli [articoli](articoli.md) da classificare.

## La schermata

![Tassonomie: la schermata](../assets/img/archivi/tassonomie.png)

La griglia elenca gli articoli collegati alle voci spuntate. Il pulsante **Tassonomie**, con il numero delle voci spuntate, apre da sinistra il pannello con l'albero; si chiude con ++esc++ o cliccando fuori.

Se spunti più voci vedi solo gli articoli presenti in **tutte**.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Sel.** | La spunta della voce. |
| **Articoli** | Quanti articoli contiene la voce. |
| **Ordine** | La posizione fra le voci dello stesso livello. |
| **Web**, **Descrizione web** | Nella griglia: se l'articolo è in vendita online e se ha i testi. |
| **Reparto**, **Cat. merceologica**, **Marchio**, **Stagione**, **Settore** | La classificazione dell'articolo. |

## Pulsanti e comandi

### Sulla griglia degli articoli

| Comando | Effetto |
|---|---|
| **Aggiorna** ++f5++ | Rilegge gli articoli delle voci spuntate. |
| **Aggiungi** ++f2++ | Cerca gli articoli e li collega alle voci spuntate. |
| **Rimuovi** | Toglie gli articoli selezionati dalle voci spuntate. |
| **Pulisci** ++f6++ | Svuota l'elenco, senza toccare i collegamenti. |
| **Abilita**, **Disabilita** | Mettono o tolgono gli articoli selezionati dalla vendita online. |
| **Descriz.** | Apre i testi per il web del primo articolo selezionato. |
| **Classifica** | Assegna reparto, categoria, marchio, stagione e settore agli articoli selezionati. |

### Sull'albero

| Comando | Effetto |
|---|---|
| **Nuova tass.** | Crea una voce di primo livello. |
| **Nuovo elem.** | Crea una voce dentro quella selezionata. |
| **Modifica** | Cambia **Descrizione** e **Disabilitata**. Vale anche il doppio clic. |
| **Duplica** | Copia la voce con tutto quello che contiene. |
| **Elimina** | Cancella la voce, se non ne contiene altre. |
| **Muovi sopra**, **Muovi sotto** | Spostano la voce fra quelle dello stesso livello. |
| **Riordina** | Rimette in fila i numeri di posizione. |
| **Espandi**, **Comprimi** | Aprono o chiudono tutto l'albero. |

Gli stessi comandi stanno nel menu del tasto destro.

## Come si fa

### Attribuire una voce a molti articoli

1. Porta gli articoli in griglia spuntando la voce in cui si trovano già.
2. Apri il pannello **Tassonomie** e spunta la voce nuova.
3. Alla domanda premi **Conferma**: la voce viene attribuita a tutti gli articoli elencati. Con **No** cambia solo la selezione.

### Classificare gli articoli

1. Seleziona gli articoli.
2. Premi **Classifica** e scegli i valori.
3. Accendi **Aggiorna classificazione presente** se vuoi sostituire anche i valori già scritti.
4. Premi **Applica**: un messaggio dice quanti articoli sono stati classificati.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Spuntare nell'albero gli elementi di cui vedere gli articoli.* | Nessuna voce spuntata. | Spuntane una. |
| *Nessun articolo e' collegato a tutte le tassonomie spuntate.* | Nessun articolo sta in tutte le voci. | Togli qualche spunta. |
| *Spuntare prima le tassonomie a cui collegare gli articoli.* | Hai premuto **Aggiungi** senza voci spuntate. | Spuntane una. |
| *Vuoi attribuire "&lt;voce&gt;" a tutti i &lt;numero&gt; articoli elencati?* | Hai spuntato una voce con articoli in griglia. | **Conferma**, o **No** per cambiare solo la selezione. |
| *Vuoi togliere "&lt;voce&gt;" da tutti i &lt;numero&gt; articoli elencati?* | Hai tolto una spunta. | Come sopra. |
| *Vuoi togliere &lt;numero&gt; articoli dalla tassonomia?* | Hai premuto **Rimuovi**. | Conferma: gli articoli restano in archivio. |
| *Non e' possibile selezionare le tassonomie!* | Hai spuntato una voce di primo livello, che non si assegna. | Spunta una voce al suo interno. |
| *Vuoi eliminare "&lt;voce&gt;"?* | Hai premuto **Elimina**. | Conferma: il messaggio dice quanti collegamenti si perdono. |
| *La descrizione e' obbligatoria.* | Manca il nome della voce. | Scrivilo. |
| *La riga e' gia' al limite del suo livello.* | La voce è già la prima o l'ultima. | Niente. |
| *E' necessario selezionare almeno una riga!* | Nessun articolo selezionato. | Clicca le righe. |

## Note

!!! warning "Aggiorna classificazione presente"

    Con questa spunta anche i campi lasciati vuoti si scrivono: azzerano il valore che l'articolo aveva.

I collegamenti si registrano subito, senza un comando di salvataggio.

## Vedi anche

- [Impostazioni Dati Web](articoli-dati-web.md)
- [Magazzino, documenti e contenuti dell'articolo](articolo-linguette.md)
