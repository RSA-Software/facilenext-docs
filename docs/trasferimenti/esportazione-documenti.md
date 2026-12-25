---
title: Esportazione Documenti
description: "Esportazione di DDT, fatture, venduto, banchi frigo, anagrafiche e premi nel tracciato chiesto da fornitori e centrali."
percorso: Trasferimenti ▸ Esportazione Documenti
pagina: EsportazioneDocumenti.vue
---

# Esportazione Documenti

Prepara un file nel tracciato chiesto da un fornitore, da un cliente o da una centrale di acquisto. Le voci dei gruppi **Esportazione Documenti** e **Altre Esportazioni** aprono la stessa schermata, ognuna con i suoi tracciati.

!!! info "In sintesi"

    - **Dove si trova:** menu **Trasferimenti** ▸ **DDT**, **Fatture**, **Sellout** e le altre voci descritte qui sotto
    - **Quando si usa:** con la cadenza concordata con il destinatario

---

## A cosa serve

Serve quando il destinatario vuole i dati in un file suo e non in un documento stampato. Il programma prende i documenti del periodo, traduce i tuoi codici in quelli del destinatario e scrive il file.

Alcune esportazioni segnano i documenti come trasferiti o avanzano un numero progressivo. Prima di ripetere un periodo già mandato, avvisa il destinatario.

## Prima di cominciare

- I documenti del periodo devono essere già emessi.
- Il destinatario riconosce clienti, destinazioni e articoli dai **suoi** codici. Nelle schede vanno inseriti i **codici aggancio**, cioè i codici che lui usa per te, per i tuoi clienti e per gli articoli.
- Alcuni tracciati leggono anche impostazioni preparate dall'assistenza sul server.

## La schermata

![Esportazione Documenti: la schermata](../assets/img/trasferimenti/esportazione-documenti.png)

A sinistra c'è l'elenco dei tracciati, con la casella *Cerca un tracciato…*. A destra compaiono i campi del tracciato scelto. In basso è scritto quale file viene prodotto e che cosa serve perché riesca. Un tracciato con la scritta *non disponibile* non si può usare con la versione del server a cui sei collegato.

### DDT

Documenti di trasporto del periodo.

| Destinatario | Tracciati |
|---|---|
| Fornitori | BONDUELLE, FACILE, FINI, GIESSE, GRANAROLO, KRAFT, LACTALIS, MANTUA, MAURI, PARMACOTTO, SAMMONTANA, SICILY FOOD, VALSOIA, FILCONAD, FRONERI, GLOBE NESTLE’ |
| Clienti | FILCONAD, FILCONAD SIDIS, FILCONAD PREZZEMOLO E VITALE |

### Fatture

Fatture emesse o contabilizzate a un cliente nel periodo.

| Tracciati | Particolarità |
|---|---|
| FILCONAD, FILCONAD SIDIS, FILCONAD CAMBRIA, FILCONAD PREZZEMOLO E VITALE, FILCONAD CONAD NORD OVEST, FILCONAD CONAD DEL TIRRENO, FILCONAD COMMERC. INDIPENDENTI | In alcuni puoi scegliere fra fatture e note di credito. |
| SMAFIN, EURITMO | Servono i codici aggancio del cliente. |
| EDI | Chiede il **Num. Riferimento**, il numero del messaggio. |
| TEAMSYSTEM GAMMA, ROBOT, SISTEMI DATA, EXCEL ITALSTUDIO | Il cliente è facoltativo: vuoto vale per tutti. |
| FERRERO | Puoi limitare le righe agli articoli del fornitore. |

### Sellout

Il **sellout** è il venduto ai tuoi clienti: fornitori e centrali lo chiedono per calcolare premi e contributi. I tracciati sono FRONERI, GLOBE NESTLE’, CANON CONTEXT, EVERBEST, EXCEL, FLORMAR - PROSERPINA, GDS EXPERT, MONTBLANC, PEPSI, U.DI.AL, CODIT, UVE CAMPARI, DEMMA e SAGI.

Attenzione ai periodi: CANON CONTEXT accetta un giorno, una settimana da lunedì a domenica o un mese intero; UVE CAMPARI vuole le due date nello stesso mese; GDS EXPERT e SAGI lavorano un giorno per volta.

### Movimentazione Banchi

I movimenti dei banchi frigo in comodato presso i clienti, per FRONERI e GLOBE NESTLE’. Restano esclusi i banchi di tua proprietà.

### Inventario Banchi

I banchi frigo che si trovano oggi presso i clienti, per FRONERI e GLOBE NESTLE’.

### Anagrafica Clienti

I clienti creati, variati o cessati nei periodi indicati, per FRONERI e GLOBE NESTLE’. Con **Sconti Contrattuali GLOBE NESTLE’** esporti invece le condizioni dell'anno.

### Anagrafica Articoli

L'elenco articoli per **Magellano - Sony** e per **GDS Gruppo dello Stretto EXPERT**. Entrambi chiedono il **Codice PDV**, cioè il codice del punto vendita: al massimo 10 caratteri per il primo, 6 per il secondo.

### Premi di Fine Anno

**Premi Fine Anno / Una Tantum GLOBE** esporta i premi riconosciuti ai clienti con le note di credito del periodo.

### Dati (DWH, Consorzi, ...)

| Tracciato | Che cosa esporta |
|---|---|
| DWH | Articoli, clienti, fornitori e movimenti di vendita e acquisto. |
| Beverage Network | Righe di vendita e acquisto del periodo. |
| Assonobel | Vendite ai clienti con tessera, in un foglio Excel. |
| CDA DWH | Clienti, fornitori, articoli, vendite e acquisti di un mese intero. |
| Consorzio DI.AL. | Articoli, clienti e acquisti e vendite dell'anno in corso. |
| ADB | Acquisti e vendite per articolo, in un foglio Excel. |
| Cerved PayLine Decision | Clienti con partita IVA, scadenze aperte e scadenze pagate nell'ultimo anno. |
| Inventario FLORMAR - PROSERPINA | Esistenza degli articoli del fornitore nei depositi configurati. |

## Campi e indicatori

Ogni tracciato mostra solo i campi che gli servono.

| Elemento | Descrizione |
|---|---|
| **Fornitore**, **Cliente** o **Marchio** | Di chi sono i documenti o gli articoli da esportare. Quando si legge `TUTTI` puoi lasciarlo vuoto. Nel sellout EXCEL il fornitore è obbligatorio con la **Modalità** `STANDARD` e facoltativo con `DGC`. |
| **Da Data** e **A Data** | Il periodo dei documenti. |
| **Deposito** | Il magazzino da considerare. |
| **Cod. Concess.** | Il codice che il destinatario ti ha assegnato come concessionario. Si compila da solo se è già nella scheda del fornitore. |
| **Cod. Aggancio** | Il codice che ti identifica presso il destinatario. |
| **Creati/Var. Dal**, **Cessati Dal**, **Al** | In **Anagrafica Clienti**: i periodi in cui cercare i clienti nuovi o variati e quelli cessati. |

L'esito riporta i documenti e le righe esportate, i file prodotti e le segnalazioni.

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Azzera** | Riporta i campi al valore di partenza. |
| **Esporta** | Prepara il file. |
| **Scarica** | Nell'esito: scarica il file. |

## Come si fa

### Esportare i documenti di un periodo

1. Apri la voce di menu, per esempio **DDT**.
2. Clicca il tracciato del destinatario.
3. Scegli il fornitore o il cliente.
4. Indica **Da Data** e **A Data**.
5. Compila gli altri campi, se compaiono.
6. Premi **Esporta**.
7. Leggi le segnalazioni: un codice mancante va corretto nella scheda e l'esportazione ripetuta.
8. Premi **Scarica**: il file finisce nella cartella dei download, pronto da consegnare.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Indichi il campo «&lt;campo&gt;».* | Un campo obbligatorio è vuoto. | Compilalo. |
| *«A Data» non può essere vuota né minore di «Da Data».* | Le date sono incomplete o invertite. | Correggile. |
| *Nessun documento da esportare con i filtri scelti.* | Non ci sono documenti nel periodo, oppure sono ancora da emettere. | Controlla periodo, cliente o fornitore e lo stato dei documenti. |
| *Indicare il Codice Cerved.* | Il codice non è né configurato né scritto nel campo. | Compila **Codice Cerved**. |
| *I conti delle spese per questo tracciato non sono configurati: contattare l'assistenza.* | Il tracciato SISTEMI DATA non è stato preparato. | Chiedi all'assistenza. |
| *Il collegamento con Flormar-Proserpina non è configurato (manca il server FTP): contattare l'assistenza.* (o *l'utente FTP*, *la password FTP*) | L'esportazione FLORMAR non è stata preparata. | Chiedi all'assistenza. |
| *Questo tracciato non è disponibile sul server a cui è collegato.* | Il server non ha questa esportazione. | Chiedi all'assistenza di aggiornarlo. |

## Vedi anche

- [Gestione documenti](../vendite/gestione-documenti.md)
- [Generazione Dati](generazione-dati.md)
- [Agenti](../archivi/agenti.md)
