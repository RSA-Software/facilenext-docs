---
title: Agganci Trasf. Documenti
description: "I codici con cui un cliente è conosciuto dal fornitore, da scrivere sui documenti trasferiti."
percorso: Archivi ▸ Clienti ▸ Agganci Trasf. Documenti
pagina: AgganciDocumenti.vue
---

# Agganci Trasf. Documenti

Registra i codici con cui un tuo cliente è identificato da un fornitore, per scriverli sui documenti che gli trasferisci.

!!! info "In sintesi"

    - **Dove si trova:** Archivi ▸ Clienti ▸ Agganci Trasf. Documenti e **Stampa Agganci Trasf. Documenti**
    - **Quando si usa:** quando un fornitore ti chiede di trasmettergli le consegne con i suoi codici

---

## A cosa serve

Se consegni per conto di un fornitore, i documenti che gli mandi devono riportare i codici cliente **suoi**, non i tuoi. L'aggancio mette in relazione i due.

Esempio: BIANCHI SPA per te è il cliente 120, per il fornitore è il cliente *A45*. Con l'aggancio il documento trasferito porta *A45*.

## Prima di cominciare

- Il [fornitore](fornitori.md), il [cliente](clienti.md) e, se serve, la destinazione.

## La schermata

![Agganci Trasf. Documenti: la schermata](../assets/img/archivi/agganci-documenti.png)

In alto il riquadro **Aggancio**, con un'indicazione che dice se è nuovo o già registrato; sotto i **Codici sul Documento Trasferito** e l'elenco degli agganci del fornitore. Clicca una riga per caricarla.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Fornitore**, **Cliente**, **Destinazione** | Insieme identificano l'aggancio: per la stessa terna ce n'è uno solo. |
| **Cod. Cliente** | Il codice che il fornitore usa per il cliente. |
| **Codice Socio** | Il numero di socio, per cooperative e gruppi d'acquisto. |
| **Codice Fornitore** | Il codice con cui il fornitore è identificato. |
| **Competenze Nostre al KG.**, **Competenze Agente al KG.** | Il compenso al chilo per te e per l'agente. |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Salva** (++f2++) | Registra l'aggancio. |
| **Elimina** (++f6++) | Cancella l'aggancio caricato, dopo una conferma. |

Nella schermata **Stampa Agganci Trasf. Documenti** scegli **Fornitore** e **Cliente** (vuoti vogliono dire tutti), controlli l'anteprima e premi **Stampa** (++f2++) o **Esp. Excel**.

## Come si fa

### Registrare un aggancio

1. Scegli **Fornitore** e **Cliente**.
2. Se il codice vale per un solo indirizzo di consegna, scegli la **Destinazione**.
3. Scrivi **Cod. Cliente** o **Codice Fornitore**: almeno uno dei due è necessario.
4. Premi **Salva**. L'aggancio compare nell'elenco del fornitore.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Indicare il cliente.* | Manca il cliente. | Sceglilo con la lente. |
| *Indicare il codice cliente oppure il codice fornitore.* | L'aggancio non ha nessun codice. | Scrivine almeno uno. |
| *La destinazione non appartiene al cliente indicato.* | La destinazione è di un altro cliente. | Sceglila dall'elenco del cliente. |
| *Eliminare l'aggancio del cliente &lt;cliente&gt;?* | Hai premuto **Elimina**. | Conferma se il codice non serve più. |
| *Non ci sono agganci da stampare.* | I filtri della stampa non trovano nulla. | Allarga i filtri. |

## Note

Nessuna nota.

## Vedi anche

- [Gestione Clienti](clienti.md)
- [Esportazione documenti](../trasferimenti/esportazione-documenti.md)
