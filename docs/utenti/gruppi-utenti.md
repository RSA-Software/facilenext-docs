---
title: Gruppi Utenti
description: "I gruppi a cui si assegnano i permessi."
percorso: Utenti ▸ Gruppi Utenti
pagina: GruppiUtentiView.vue
---

# Gruppi Utenti

Raggruppa gli utenti per mansione: i permessi si danno al gruppo, non alla singola persona.

!!! info "In sintesi"

    - **Dove si trova:** Utenti ▸ Gruppi Utenti
    - **Quando si usa:** nella prima configurazione e quando nasce una mansione nuova

---

## A cosa serve

Per esempio, crei il gruppo *MAGAZZINO*, ci metti chi riceve la merce e in [Permessi](permessi.md) decidi che cosa può fare. Se arriva un collega, basta aggiungerlo al gruppo.

## Prima di cominciare

- Gli [utenti](utenti.md) da inserire. Puoi anche creare prima il gruppo e aggiungerli dopo.
- Per aggiungere o togliere un amministratore da un gruppo devi essere amministratore anche tu.

## La schermata

![Gruppi Utenti: la schermata](../assets/img/utenti/gruppi-utenti.png)

L'elenco dei gruppi, con il numero e i nomi degli utenti. La scheda si apre in una finestra.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Codice** | Assegnato dal programma. |
| **Descrizione** | Obbligatoria. |
| **Utenti del Gruppo** | Spunta chi ne fa parte. La casella *Cerca un utente…* restringe l'elenco. |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Aggiorna** | Rilegge i gruppi. |
| **Nuovo** | Crea un gruppo. |
| **Modifica** o doppio clic | Apre il gruppo scelto. |
| **Elimina** | Elimina il gruppo, dopo la conferma. |
| **Salva** ++f2++, **Annulla** | Nella finestra. |

## Come si fa

### Creare un gruppo

1. Premi **Nuovo**.
2. Scrivi la **Descrizione**.
3. Spunta gli utenti.
4. Premi **Salva**: il gruppo compare nell'elenco.
5. Assegna i permessi in [Permessi](permessi.md).

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *La descrizione è obbligatoria.* | Descrizione vuota. | Scrivila. |
| *Esiste già un gruppo "&lt;descrizione&gt;".* | Nome già usato. | Cambialo. |
| *Il gruppo non esiste più: si rilegge l'elenco.* | Un altro l'ha eliminato nel frattempo. | Controlla l'elenco aggiornato. |
| *Non puoi modificare i dati di &lt;nome&gt;. Chiedilo a chi amministra il programma.* | Hai aggiunto o tolto un amministratore senza esserlo. Il salvataggio si ferma lì: gli utenti già registrati prima restano. | Controlla l'elenco e chiedi a un amministratore. |
| *Eliminare il gruppo "&lt;descrizione&gt;"? Ne fanno parte &lt;numero&gt; utenti, che lo perderanno insieme ai suoi permessi.* | Conferma di eliminazione. | **Elimina** o **Annulla**. |

## Note

!!! warning "Eliminare un gruppo toglie i permessi"

    I suoi utenti restano, ma perdono ciò che il gruppo permetteva. I permessi del gruppo vengono cancellati e, se ti serve di nuovo, vanno ridati.

## Vedi anche

- [Gestione Utenti](utenti.md)
- [Permessi](permessi.md)
