---
title: "Incassi degli agenti"
description: "Ricevere le distinte incassate dagli agenti con il palmare e confermarle in contabilità."
percorso: "Scadenze ▸ Scadenziario Clienti ▸ Ricezione Distinte Incasso dal Server FTP; Scadenze ▸ Scadenziario Clienti ▸ Acquisizione Incassi Agente"
pagina: RicezioneDistinteView.vue
---

# Incassi degli agenti

Due schermate che lavorano in sequenza: la prima riceve gli incassi fatti dagli agenti con il palmare, la seconda li conferma e li contabilizza.

!!! info "In sintesi"

    - **Dove si trova:** Scadenze ▸ Scadenziario Clienti ▸ Ricezione Distinte Incasso dal Server FTP e Scadenze ▸ Scadenziario Clienti ▸ Acquisizione Incassi Agente.
    - **Quando si usa:** quando gli agenti rientrano, o hanno inviato gli incassi della giornata.

---

## A cosa serve

Un agente incassa da ROSSI SRL e registra l'incasso con Facile Mobile sul suo palmare. In sede ricevi la distinta con la prima schermata, controlli il denaro consegnato e la confermi con la seconda: solo allora le scadenze si chiudono e nasce la registrazione di prima nota.

## Prima di cominciare

- Gli [agenti](../archivi/agenti.md) che usano il palmare.
- Per ricevere le distinte via FTP (lo scambio di file con un server), il server impostato nella [ditta](../archivi/ditte.md). Senza, puoi caricare il file a mano.

## La schermata

![Incassi degli agenti: la schermata](../assets/img/scadenze/incassi-agente.png)

**Ricezione Distinte Incasso** ha in alto la provenienza e sotto l'esito, distinta per distinta. **Acquisizione Incassi Agente** ha in alto agente e data e sotto le distinte da confermare.

## Ricezione Distinte Incasso

| Elemento | Descrizione |
|---|---|
| **Dal server FTP** | Legge i file lasciati dagli agenti. Attivo solo se il server è impostato nella ditta. |
| **Da file** | Legge il file preparato da Facile Mobile. |
| Contatori dell'esito | Distinte lette, importate (o importabili), scartate e con errori. |
| **Esito**, **Motivo** | Com'è andata la distinta e perché è stata scartata. |
| **N. Palmare**, **N. Distinta** | Il numero sul palmare e quello assegnato in sede. |

| Comando | Effetto |
|---|---|
| **Anteprima** | Mostra che cosa verrebbe importato, senza scrivere niente. |
| **Importa** | Importa le distinte e toglie i file dal server. |
| **Azzera** | Riporta la schermata com'era. |
| **Acquisizione Incassi** | Passa alla conferma. |

## Acquisizione Incassi Agente

| Elemento | Descrizione |
|---|---|
| **Agente** | Di chi confermare gli incassi. |
| **Data** | La data delle registrazioni di prima nota. |
| **Incasso Ass.** | Per gli assegni, la data in cui si possono incassare. |
| **Selezionate**, **Totale** | Gli importi in fondo. |

| Comando | Effetto |
|---|---|
| **Conferma** | Contabilizza le distinte spuntate. |
| **Aggiorna** | Rilegge le distinte dell'agente. |
| **Distinta** (o doppio clic) | Apre la [distinta](distinte.md). |
| **Stampa** | Stampa le distinte selezionate o tutte. |

## Come si fa

### Ricevere le distinte

1. Apri **Ricezione Distinte Incasso dal Server FTP** e scegli da dove arrivano.
2. Premi **Anteprima** e controlla l'esito.
3. Premi **Importa**: le distinte importate restano da confermare.

### Confermare gli incassi di un agente

1. Premi **Acquisizione Incassi**, oppure apri la voce dal menu.
2. Scegli **Agente** e **Data**.
3. Confronta le distinte con il denaro e gli assegni consegnati e spunta quelle giuste.
4. Premi **Conferma** e rispondi alla domanda: un riepilogo dice quante distinte sono state contabilizzate.

Una distinta pagata con un assegno da incassare più avanti non viene contabilizzata subito: resta in attesa e si chiude dalla voce **Credito Circolante** delle [stampe dello scadenziario](stampe-scadenziario.md).

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Nessun agente ha lasciato distinte sul server FTP.* | Niente da ricevere. | Controlla che l'agente abbia inviato gli incassi. |
| *Il file non contiene distinte.* | File vuoto o sbagliato. | Scegli il file giusto. |
| *Nessuna distinta importata: erano tutte gia’ presenti in archivio o sono state scartate.* | Distinte già ricevute o non valide. | Leggi la colonna **Motivo**. |
| *Nessuna distinta da confermare per questo agente.* | Tutto già confermato. | Nessuna azione. |
| *Indicare l'agente.* / *Indicare la data.* | Dato mancante. | Compilalo. |
| *La data non appartiene all'esercizio in uso.* | Data di un altro anno. | Cambiala. |
| *Nessuna distinta di incasso e' stata selezionata!* | Nessuna spunta. | Spunta le distinte. |
| *Con assegno da incassare, messe in parcheggio: &lt;numero&gt;* | Assegni con data successiva. | Incassali quando maturano. |
| *Gia' confermate nel frattempo: &lt;numero&gt;* | Le ha confermate un altro utente. | Nessuna azione. |
| *Non confermate:* | Alcune distinte hanno un problema, spiegato accanto. | Apri la distinta e correggi. |

## Note

Nessuna nota.

## Vedi anche

- [Distinte Incasso e Distinte Pagamento](distinte.md)
- [Stampe dello scadenziario](stampe-scadenziario.md)
