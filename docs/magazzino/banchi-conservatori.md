---
title: Banchi Conservatori
description: "Consegne, ritiri, riparazioni e rottamazioni dei banchi frigo dati ai clienti, con il documento di trasporto."
percorso: Magazzino ▸ Banchi Conservatori
pagina: MovimentazioneBanchi.vue
---

# Banchi Conservatori

Registra dove si trovano i banchi frigo che lasci ai clienti e, quando serve, genera il documento di trasporto.

!!! info "In sintesi"

    - **Dove si trova:** menu **Magazzino** ▸ **Banchi Conservatori**
    - **Quando si usa:** a ogni consegna, ritiro, riparazione o rottamazione di un banco

---

## A cosa serve

I banchi conservatori sono i congelatori e i frigoriferi con cui il cliente espone i tuoi prodotti. Ognuno ha una matricola e, in ogni momento, è libero oppure presso un cliente. Ogni operazione di questo menu sposta il banco e ne lascia traccia.

| Voce | Che cosa registra |
|---|---|
| **Consegna in Comodato Gratuito** | Il banco va dal cliente in prestito gratuito e resta tuo. |
| **Consegna in Conto Vendita** | Il banco viene venduto al cliente e non si può più ritirare. |
| **Consegna per Riparazione** | Il banco va in riparazione. |
| **Ritiro Comodato / Riparazione** | Il banco torna da te ed è di nuovo libero. |
| **Rottamazione** | Il banco esce di scena e sparisce dagli elenchi. |

## Prima di cominciare

- I banchi devono essere in archivio, con matricola, marca e modello.
- Le causali di trasporto si impostano nella scheda della [ditta](../archivi/ditte.md): il programma propone quella adatta all'operazione.

## La schermata

<!-- SCHERMATA: magazzino/banchi-conservatori -->

Le cinque voci aprono la stessa schermata. In alto scegli il cliente e il documento; sotto c'è l'elenco dei banchi da spuntare: **Banchi Liberi** nelle consegne, **Banchi Consegnati al Cliente** nel ritiro, dove compare dopo aver scelto cliente e destinazione.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Cliente**, **Destinazione** | Dove va, o da dove torna, il banco. |
| **Num. D.D.T.**, **Data D.D.T.** | Il documento già emesso. Se li lasci vuoti il programma ne genera uno. |
| **Registro** | La numerazione del documento da generare. |
| **Cau. Trasporto** | Il motivo del trasporto scritto sul documento. |
| **Codice**, **Matricola**, **Marca**, **Modello**, **Categoria**, **Canale**, **Stato**, **Tipo** | I dati del banco. Nel ritiro ci sono anche numero e data del documento di consegna. |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Salva** | Registra l'operazione per i banchi spuntati, dopo conferma. |
| **Filtro** | Restringe l'elenco per **Matricola**, **Marca**, **Modello**, **Categoria** e **Tipo Banco**. |
| **Azzera** | Riporta la schermata allo stato iniziale. |

## Come si fa

### Consegnare un banco in comodato

1. Apri **Magazzino** ▸ **Banchi Conservatori** ▸ **Consegna in Comodato Gratuito**.
2. Scegli **Cliente** e **Destinazione**.
3. Spunta i banchi da consegnare.
4. Lascia vuoti **Num. D.D.T.** e **Data D.D.T.** per far nascere il documento, oppure scrivi quelli del documento già emesso.
5. Premi **Salva** e conferma: vedi il numero del D.D.T. generato.

Il documento ha una riga a prezzo zero per ogni banco, con tipo, modello, marca, categoria e matricola.

### Ritirare un banco

1. Apri **Ritiro Comodato / Riparazione**.
2. Scegli **Cliente** e **Destinazione**: compaiono i banchi consegnati.
3. Spunta quelli che tornano.
4. Premi **Salva** e conferma: i banchi tornano fra quelli liberi.

Se i banchi tornano da una riparazione il documento non viene generato.

### Modifica Movimenti

1. Apri **Modifica Movimenti**: vedi i movimenti già registrati.
2. Clicca il movimento e premi **Modifica**.
3. Correggi **Num. D.D.T.**, **Data D.D.T.**, **Tipo**, **Cliente**, **Destinazione** o **Descrizione**. Banco e matricola non si cambiano.
4. Salva: l'elenco mostra i dati corretti.

### Stampa Movimenti

1. Apri **Stampa Movimenti**.
2. Indica **Da Data** e **A Data**.
3. Se serve, scegli **Tipo Movimento** (`RITIRO`, `CONSEGNA`, `ROTTAMAZIONE`, `VENDITA`, `IN RIPARAZIONE`), **Matricola**, **Marca**, **Modello** o **Categoria**.
4. Premi **Stampa**: si apre l'elenco dei movimenti.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Non e' stato selezionato nessun Banco!* | Nessuna riga spuntata. | Spunta almeno un banco. |
| *Indicare il cliente.* | Manca il cliente. | Sceglilo. |
| *Indicare la data del documento.* | Hai scritto il numero senza la data. | Completa la data o svuota il numero. |
| *Senza numero e data del documento ne viene generato uno nuovo: indicare la causale di trasporto.* | Manca **Cau. Trasporto**. | Sceglila. |
| *Non possono essere mischiate operazioni di Ritiro da Comodati con Ritiro da Riparazioni!* | Hai spuntato banchi in comodato e banchi in riparazione. | Fai due ritiri distinti. |
| *Banco &lt;codice&gt;: non trovato in archivio, non movimentato.* | Il banco è stato eliminato nel frattempo. | Aggiorna l'elenco. |

## Note

!!! warning "Correggere un movimento non sposta il banco"

    In **Modifica Movimenti** cambi solo la traccia storica. Se modifichi o elimini un movimento, il banco resta assegnato dov'era: per spostarlo registra l'operazione opposta, per esempio un ritiro.

<!-- DA VERIFICARE: nella Rottamazione il cliente è facoltativo a video ma il servizio rifiuta il movimento senza cliente: va descritto come obbligatorio o si corregge il programma? -->

## Vedi anche

- [Clienti](../archivi/clienti.md)
- [Gestione documenti](../vendite/gestione-documenti.md)
