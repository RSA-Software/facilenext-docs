---
title: Gestione FIR Ricevuti
description: "I formulari cartacei emessi da altri che arrivano alla tua azienda: registrazione, verifica del numero e carico nel registro."
percorso: Rentri ▸ Fir Cartaceo ▸ Gestione FIR Ricevuti
pagina: FirRicevutiView.vue
---

# Gestione FIR Ricevuti

Registra i formulari cartacei emessi da altri e ne ricava il movimento di carico.

!!! info "In sintesi"

    - **Dove si trova:** menu **Rentri** ▸ **Fir Cartaceo** ▸ **Gestione FIR Ricevuti**. Serve la licenza RENTRI
    - **Quando si usa:** quando un rifiuto arriva accompagnato da un formulario già vidimato

---

## A cosa serve

BIANCHI SPA porta al tuo impianto un carico con il suo formulario. Lo copi qui, controlli sul portale che il numero esista e crei il carico nel registro senza riscrivere i dati.

## Prima di cominciare

- Produttore, trasportatore e destinatario devono essere in [Clienti](../archivi/clienti.md).

## La schermata

<!-- SCHERMATA: rentri/fir-ricevuti -->

In alto **Data Inizio**, **Data Fine** e **Cliente**. La scheda ha le stesse parti di quella dei [FIR emessi](fir-emessi.md), dove trovi il significato dei campi; mancano il blocco e i comandi di vidimazione, di annullamento e della quarta copia.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Numero FIR** | Si scrive come sul formulario: cinque caratteri, spazio, sei cifre, spazio, due caratteri |
| **Riservato al Destinatario** | L'esito dell'accettazione da parte tua |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Duplica** | Crea un formulario nuovo con gli stessi dati |
| **Verifica** | Cerca il numero sul portale e mostra chi l'ha emesso e se è annullato |
| **SALVA** | Salva la scheda. Vale anche ++f2++ |
| **STAMPA** | Stampa il formulario. Compare quando ci sono il numero e la data di vidimazione |
| **REGISTRO C/S** | Crea il movimento di carico nel registro |

## Come si fa

### Registrare un formulario ricevuto

1. Premi **Aggiungi** e scrivi il **Numero FIR**.
2. Compila i soggetti, il rifiuto e la quantità, poi premi **SALVA**.
3. Torna all'elenco, seleziona la riga e premi **Verifica**: compaiono **Denominazione Soggetto**, **Codice Fiscale Soggetto** e **Annullato**.
4. Riapri la scheda e compila **Riservato al Destinatario**, poi premi **SALVA**.
5. Premi **REGISTRO C/S** e scegli il registro: il movimento nasce con la causale T\*.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Formato non valido!* | Il numero non rispetta la forma richiesta | Riscrivilo con gli spazi |
| *Verifica effettuata con Successo* | Il portale conosce il numero | Controlla che **Annullato** sia **NO** |
| *Fir non trovato!* | Il numero non esiste sul portale | Ricontrollalo sul formulario |
| *Errore durante la verifica del FIR* | Il portale non ha risposto | Riprova |
| *Il movimento non è stato creato: la tua azienda non è il destinatario di questo FIR. Controlla il codice fiscale del destinatario.* | **REGISTRO C/S** lavora solo se la tua azienda è il destinatario | Controlla il destinatario del formulario e il suo codice fiscale in [Clienti](../archivi/clienti.md) |
| *Vuoi eliminare il formulario selezionato? L'operazione non si può annullare.* | Conferma di **Elimina** nell'elenco | **Elimina** cancella il formulario, **Annulla** lo lascia dov'è |
| *Vuoi eliminare l'allegato selezionato?* | Conferma di **Elimina** in **Allegati FIR** | **Elimina** toglie l'allegato, **Annulla** lo lascia |

## Vedi anche

- [Gestione FIR Emessi](fir-emessi.md)
- [Copie dei FIR cartacei](copie-fir-cartaceo.md)
