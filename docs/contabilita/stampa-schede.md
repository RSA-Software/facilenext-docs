---
title: Stampa Scheda Clienti, Fornitori e Conti
description: "Stampa in blocco le schede di clienti, fornitori o conti."
percorso: "Contabilità ▸ Stampa Scheda Clienti / Fornitori / Conti"
pagina: StampaSchedaClienti.vue
---

# Stampa Scheda Clienti, Fornitori e Conti

Stampa, o esporta in Excel, le schede contabili di più clienti, fornitori o conti in una volta sola.

!!! info "In sintesi"

    - **Dove si trova:** Contabilità ▸ Stampa Scheda Clienti, Stampa Scheda Fornitori, Stampa Schede Conti.
    - **Quando si usa:** a fine mese o fine anno, per il consulente o per l'archivio.

---

## A cosa serve

Invece di aprire una scheda per volta, scegli un intervallo. Per esempio, a fine anno stampi tutte le schede dei clienti di una categoria economica con il saldo iniziale e una pagina per cliente.

## Prima di cominciare

*Nessun prerequisito.*

## La schermata

![Stampa Scheda Clienti, Fornitori e Conti: la schermata](../assets/img/contabilita/stampa-schede.png)

Tre schermate con la stessa forma, una per voce di menu: i filtri e i comandi **Stampa** ed **Esp. Excel**.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Data Iniziale**, **Data Finale** | Periodo; in partenza dal primo all'ultimo movimento. |
| **Calcola Saldo Iniziale** | Aggiunge quanto maturato prima del periodo. |
| **Salto Pagina** | Clienti e fornitori: una pagina per ciascuno. |
| **Stampa Indirizzo** | Solo clienti. |
| **Da Cliente** / **A Cliente**, **Da Fornitore** / **A Fornitore** | Intervallo di codici. |
| **Zona**, **Cat. Economica**, **Gruppo Aziende** | Filtri anagrafici; il gruppo aziende vale solo per i clienti. |
| **Sezioni** | Una o più sezioni. Se il tuo utente è legato a una sezione, è già compilata e bloccata. |
| **Mastro**, **Conto**, **Sottoconto** | Solo per i conti: zero significa tutti. |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Stampa** | Prepara la stampa. |
| **Esp. Excel** | Esporta le schede. |

## Come si fa

### Stampare le schede dei clienti

1. Apri Contabilità ▸ Stampa Scheda Clienti.
2. Controlla periodo, intervallo di clienti e opzioni.
3. Premi **Stampa**.
4. Rispondi a *Vuoi la stampa in ordine alfabetico?*: si apre la stampa. Chiudendo la domanda la stampa si annulla.

### Stampare le schede dei conti

1. Apri Contabilità ▸ Stampa Schede Conti.
2. Lascia a zero mastro, conto e sottoconto per stamparli tutti, oppure scegli quelli che ti servono.
3. Premi **Stampa**.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Indicare la data iniziale.* | Data mancante. | Compilala. |
| *La data finale è precedente alla data iniziale.* | Date invertite. | Correggile. |
| *Il cliente finale non è valido.* / *Il fornitore finale non è valido.* | Intervallo errato. | Correggi il codice finale. |
| *Impossibile generare l'Excel delle schede.* | L'esportazione non è riuscita. | Riprova con un intervallo più piccolo. |

## Note

I mastri di clienti e fornitori non si possono scegliere nella stampa dei conti e non sono compresi in "tutti": usa le altre due stampe. I fornitori escono in ordine di codice.

## Vedi anche

- [Scheda cliente](scheda-cliente.md)
- [Scheda fornitore](scheda-fornitore.md)
- [Scheda conto](scheda-conto.md)
