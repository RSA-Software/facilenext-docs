---
title: Stampa Magazzino Cliente
description: "Schede, sintesi, analisi e riepiloghi della merce venduta e resa dai clienti."
percorso: Magazzino ▸ Stampa Magazzino Cliente
pagina: StampaMagazzinoCliente.vue
---

# Stampa Magazzino Cliente

Raccoglie le stampe della merce uscita verso i clienti e di quella resa.

!!! info "In sintesi"

    - **Dove si trova:** menu **Magazzino** ▸ **Stampa Magazzino Cliente**
    - **Quando si usa:** per sapere che cosa ha comprato un cliente, a che prezzo e con quale margine

---

## A cosa serve

Una sola schermata contiene dodici stampe. A sinistra, in **Quale stampa**, scegli che cosa ti serve; a destra compaiono i campi di quella stampa. In fondo c'è una riga che ne spiega il contenuto.

| Stampa | Contenuto |
|---|---|
| **Scheda Movimenti Cliente** | Ogni riga venduta o resa, cliente per cliente. |
| **Scheda Movimenti Cliente - Sostituzioni** | La merce data in cambio di resi. |
| **Stampa Movimenti Cliente - Omaggi e Sconti Merce** | Le righe con sconto del 100% o prezzo zero. |
| **Sintesi Movimenti Cliente** | Un totale per cliente, con margine e ricarico. |
| **Sintesi Movimenti Cliente per Articolo** | I totali di ogni articolo. |
| **Sintesi Movimenti per Articolo con Dettaglio Promozioni** | Quanto hai venduto nei giorni di promozione e quanto fuori. |
| **Sintesi Mensile Movimenti** | I totali mese per mese. |
| **Sintesi Movimenti per Giorno Settimana** | Sette colonne, una per giorno, a partire dal giorno della data iniziale. |
| **Analisi Vendite** | Il venduto con ricavo e margine. |
| **Raffronto Vendite con Prezzi Listino** | Il prezzo praticato contro quello di listino. |
| **Confronto Vendite - Sostituzioni** | Il venduto contro la merce sostituita. |
| **Riepilogo Totali Movimenti Clienti** | Solo i totali, una riga per cliente. |

## La schermata

![Stampa Magazzino Cliente: la schermata](../assets/img/magazzino/stampe-magazzino-clienti.png)

La casella *Cerca una stampa…* restringe l'elenco. I campi cambiano con la stampa scelta: quelli descritti sotto non ci sono sempre tutti.

## Campi e indicatori

### Periodo e selezione

| Elemento | Descrizione |
|---|---|
| **Data Iniziale**, **Data Finale** | In partenza il primo e l'ultimo movimento dell'anno di lavoro. |
| **Sezioni** | Nessuna spunta vuol dire tutte. |
| **Deposito** | In partenza quello attivo della ditta: svuotalo per averli tutti. |
| **Causale**, **Operatore**, **Agente** | Vuoti prendono tutto. |
| **Canale** | Il canale di vendita indicato oggi nella scheda del cliente. |
| **Tipo Movimento** | `TUTTI`, `CARICHI`, `SCARICHI` o `VENDITE + RESI DA CLIENTI`, che è il valore proposto. |
| **Chiave** | Il gruppo scritto sul movimento. |
| **Lotto** | Se la ditta usa i lotti. |
| **Cliente**, **Destinazione** | Un cliente solo, o una sua sede. |

### Filtri su Articolo

| Elemento | Descrizione |
|---|---|
| **Codice**, **Gruppo**, **Sottogruppo** | Accettano i caratteri jolly: `*` sta per qualsiasi testo, `?` per un carattere. |
| **Aliquota IVA**, **Reparto**, **Cat. merceologica**, **Marchio**, **Stagione**, **Gruppo Mix** | Le classificazioni dell'articolo. |
| **Fornitore** | Il fornitore abituale dell'articolo. |
| **Tabella Libera 1**, **2**, **3** | Compaiono solo se la ditta le usa. |

### Opzioni

| Elemento | Descrizione |
|---|---|
| **Calcolo Costi** | Come calcolare il costo: `COSTO MEDIO PONDERATO`, `LIFO`, `FIFO`, `ULTIMO PREZZO DI ACQUISTO` o `COSTO MEMORIZZATO SU MOVIMENTO`. |
| **Raggruppamento** | Per destinazione, cliente, reparto, categoria merceologica, marchio o stagione. |
| **Listino** | Il listino con cui confrontare i prezzi. |
| **Stampa Margine, Ricarico e Costo** | Aggiunge le colonne del guadagno. |
| **Solo le righe con prezzo diverso dal listino** | Lascia solo gli scostamenti. |
| **Raggruppa i depositi** | Somma i depositi in un'unica riga. |

`LIFO` parte dagli ultimi acquisti, `FIFO` dai primi.

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Stampa** | Compone la stampa scelta e la apre. |

## Come si fa

### Vedere che cosa ha comprato un cliente

1. Clicca **Scheda Movimenti Cliente**.
2. Indica **Data Iniziale** e **Data Finale**.
3. Scegli il **Cliente**, per esempio ROSSI SRL.
4. Svuota **Deposito** se vuoi tutti i depositi.
5. Premi **Stampa**: si apre l'elenco delle righe con quantità e prezzi.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Indicare la data iniziale.* | Manca la data. | Compilala. |
| *La data finale è anteriore a quella iniziale.* | Le date sono invertite o manca la seconda. | Correggile. |
| *Indicare il listino da confrontare.* | Manca **Listino** nel raffronto con i prezzi. | Sceglilo. |

## Note

- Il dettaglio promozioni accetta al massimo 1000 giorni.
- Il venduto con ricavo, margine e ricarico si trova anche in [Stampe di Magazzino](stampe-magazzino.md).

<!-- DA VERIFICARE: con un periodo di un anno precedente a quello di lavoro queste stampe mostrano i movimenti di quell'anno o escono vuote? Solo la stampa per fornitore passa all'archivio storico. -->

## Vedi anche

- [Stampa Magazzino Fornitore](stampe-magazzino-fornitori.md)
- [Stampe di Magazzino](stampe-magazzino.md)
- [Analisi vendite](../analisi-dati/analisi-vendite.md)
