---
title: Agenti
description: "L'archivio degli agenti di vendita, con le regole di calcolo delle provvigioni e la situazione dell'anno."
percorso: Archivi ▸ Agenti - Capi Area ▸ Agenti
pagina: AgentiView.vue
---

# Agenti

Qui registri gli agenti di vendita e stabilisci come si calcolano le loro provvigioni. Nella scheda controlli anche quanto hanno maturato.

!!! info "In sintesi"

    - **Dove si trova:** Archivi ▸ Agenti - Capi Area ▸ Agenti
    - **Quando si usa:** all'ingresso di un agente, e a fine mese per controllarne le provvigioni

---

## A cosa serve

La provvigione è il compenso dell'agente, in percentuale sul venduto. La percentuale può arrivare da posti diversi: dal listino, dal cliente, dalla categoria della merce. In ogni agente scegli **una** regola, con **Provvigioni da**.

Esempio: a un agente riconosci percentuali diverse secondo il cliente. Scegli *Scaglione cliente*, scrivi 5 nello scaglione 1 e 3 nello scaglione 2, e in ogni [cliente](clienti.md) indichi in **Scaglione** se vale la prima o la seconda.

## Prima di cominciare

- I [capi area](capi-area.md), se li usi.
- Le zone, in [Tabelle generali](tabelle-generali.md).
- Se usi *Tabella provvigioni*, le [provvigioni per sconto](provvigioni-per-sconto.md).

## La schermata

![Agenti: la schermata](../assets/img/archivi/agenti.png)

**L'elenco** mostra nome, indirizzo e recapiti. **Aggiungi** apre una finestra per il nuovo agente; il doppio clic o **Modifica** aprono la scheda.

![Agenti: la schermata](../assets/img/archivi/agenti-scheda.png)

**La scheda** porta in alto il nome e l'anno di lavoro. Dal menu laterale scegli **Generale**, **Totali**, **Provvigioni** o **Maturato**.

## Campi e indicatori

### Generale

| Elemento | Descrizione |
|---|---|
| **Codice** | Numero che identifica l'agente. Dopo il salvataggio non cambia. |
| **Cognome e Nome** | Obbligatorio, fino a 45 caratteri. |
| Indirizzo, **Codice Fiscale**, **Partita IVA**, recapiti | I dati anagrafici. |
| **Targa** | La targa del mezzo dell'agente. |
| **Password** | La password con cui l'agente entra nell'app di vendita. |
| **Capo Area**, **Zona** | A chi risponde e dove lavora. |
| **Provvigioni da** | Da dove si prende la percentuale: vedi la tabella sotto. |
| **% Agente senza tabella**, **% Capo area senza tabella** | Solo con *Tabella provvigioni*: le percentuali per gli articoli che non hanno una tabella. |
| **Calcola maturato al saldo** | La provvigione matura solo quando sono pagate tutte le scadenze del documento. |
| **Escludi da ricezione ordini** | Salta l'agente quando si ricevono gli ordini dalle app. |
| **Scaglioni Provvigioni** | Quindici percentuali numerate, usate dalle due regole a scaglione. |

| **Provvigioni da** | La percentuale è quella |
|---|---|
| *Listino* | scritta nel listino dell'articolo |
| *Scaglione articolo* | dello scaglione, da 1 a 15, indicato sull'articolo |
| *Scaglione cliente* | dello scaglione, da 1 a 15, indicato sul cliente |
| *Cliente* | scritta nella scheda del cliente |
| *Categ. merceologica* | della categoria merceologica dell'articolo |
| *Tabella provvigioni* | della tabella dell'articolo, secondo lo sconto concesso |

### Totali

| Elemento | Descrizione |
|---|---|
| **Fatturato Annuo**, **Fatturato Periodo**, **Provvigione Annua**, **Provvigione Periodo** | Totali dell'anno di lavoro. |
| **Massimale**, **Ritenuta %**, **Enasarco %**, **Provvigione %** | Il massimale Enasarco (la cassa di previdenza degli agenti) e le aliquote dell'anno. |

Sono valori scritti a mano: il programma non li ricalcola.

### Provvigioni e Maturato

| Elemento | Descrizione |
|---|---|
| **Periodo** | L'anno intero o un mese. |
| **Provvigioni** | I documenti dell'agente nel periodo, con **Totale Merce**, **% Agente** (la provvigione rapportata al totale merce) e **Provvigione**. |
| **Maturato** | I documenti incassati nel periodo, con **Incassato**, **Incassato Periodo**, **Provvig. Documento** e **Provvig. Maturata**. |
| Righe in rosso | Documenti con totale negativo, come le note di credito. |

I totali del periodo sono in fondo alla schermata.

### Come matura la provvigione

La **Provvig. Maturata** dipende da quanto il cliente ha pagato, sul totale delle scadenze del documento, pagate e da pagare.

- **Senza Calcola maturato al saldo** ogni incasso matura la sua quota. Una fattura con 90,00 di provvigione e tre rate uguali ne matura 30,00 a ogni rata incassata. Se la divisione non è esatta, i centesimi si compensano fra una rata e l'altra: la somma delle quote dà sempre la provvigione intera.
- **Con Calcola maturato al saldo** la provvigione matura tutta insieme, nel mese in cui il cliente paga l'ultima scadenza. Finché ne resta aperta una, il documento non compare.

Un incasso parziale matura in proporzione all'importo pagato. Una nota di credito matura con lo stesso calcolo, in negativo. Gli scontrini già saldati maturano per intero nel mese di emissione.

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Aggiungi**, **Modifica**, **Elimina** | Nell'elenco: inserisce, apre la scheda, cancella dopo una conferma. |
| **Stampa** (elenco) | Stampa gli agenti, per intervallo di codici e in ordine di codice o descrizione. |
| **Salva** | Registra **Generale** o **Totali**, secondo la linguetta aperta. |
| **Stampa** (scheda) | Stampa la distinta delle provvigioni del periodo. Attivo solo in **Provvigioni**, se ci sono righe. |
| **Elenco** | Torna all'elenco degli agenti. |

## Come si fa

### Inserire un agente

1. Premi **Aggiungi**.
2. Scrivi **Cognome e Nome** e i recapiti.
3. Scegli **Capo Area** e **Zona**, se li usi.
4. Scegli **Provvigioni da** e, con una regola a scaglione, compila gli **Scaglioni Provvigioni**.
5. Premi **Salva**. La finestra si svuota per l'agente successivo.

### Controllare le provvigioni di un mese

1. Apri la scheda dell'agente e scegli **Provvigioni**.
2. In **Periodo** scegli il mese.
3. Controlla i documenti e i totali in fondo.
4. Premi **Stampa**. La distinta del mese si apre in PDF.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *E' necessario selezionare un agente!* | Hai premuto **Modifica** senza una riga selezionata. | Clicca un agente. |
| *Agente non trovato.* | L'agente è stato eliminato nel frattempo. | Torna all'elenco. |
| *Il codice del Capo Area non è valido o disponibile.* | Il capo area non esiste più. | Sceglilo con la lente. |
| *Il Codice della Zona non è valido o disponibile.* | La zona non esiste più. | Sceglila con la lente. |
| *In archivio esiste già un record con lo stesso codice.* | Il codice è di un altro agente. | Scrivine un altro. |
| *Non è possibile eliminare il record.* | L'agente è assegnato a clienti, documenti, movimenti, scadenze o provvigioni. | Lascialo in archivio. |
| *Nessuna provvigione nel periodo.* | Nessun documento con provvigioni. | Cambia **Periodo**. |
| *Nessun documento maturato nel periodo.* | Nessun incasso con provvigione. | Cambia **Periodo**. |

## Note

- Cambiare **Provvigioni da** vale per i documenti nuovi. Per quelli già registrati vedi [Provvigioni](../vendite/provvigioni.md).
- Se lo scaglione dell'articolo o del cliente è zero, nessuna delle quindici percentuali si applica.

## Vedi anche

- [Capi Area](capi-area.md)
- [Provvigioni per sconto](provvigioni-per-sconto.md)
- [Giri agenti](giri-agenti.md)
- [Provvigioni](../vendite/provvigioni.md)
