---
title: Ricezione fatture e DDT
description: "Importa le fatture e i DDT emessi dagli agenti fuori sede."
percorso: "Vendite ▸ Fatture ▸ Ricezione Fatture"
pagina: RicezioneFattureView.vue
---

# Ricezione fatture e DDT

Porta in archivio le fatture e i DDT che gli agenti hanno emesso con il loro dispositivo, lontano dalla sede.

!!! info "In sintesi"

    - **Dove si trova:** Vendite ▸ Fatture ▸ Ricezione Fatture; Vendite ▸ Doc. di Trasporto ▸ Ricezione D.D.T.
    - **Quando si usa:** al rientro degli agenti, o ogni sera.

---

## A cosa serve

L'agente consegna la merce e stampa la fattura sul posto. La sera premi **Anteprima**, controlli l'elenco e premi **Importa**: i documenti entrano in archivio con il loro numero.

## Prima di cominciare

- Per ricevere dal server, nella [ditta](../archivi/ditte.md) devono esserci le credenziali del server FTP (lo spazio in rete dove i dispositivi depositano i file).
- I [clienti](../archivi/clienti.md) e gli [articoli](../archivi/articoli.md) usati dagli agenti devono esistere.

## La schermata

![Ricezione fatture e DDT: la schermata](../assets/img/vendite/ricezione-documenti.png)

In alto **Da Dove Arrivano** i documenti; sotto **Documenti della Consegna**, con i contatori **Letti**, **Importabili** (poi **Importati**), **Scartati** ed **Errori**.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Da file** | Legge un file che scegli dal computer, anche compresso in ZIP. |
| **Dal server FTP** | Legge i file lasciati da tutti gli agenti. |
| **Esito**, **Motivo** | Che cosa succede a ogni documento, e perché. |
| **Stato nel File** | Lo stato che il documento aveva sul dispositivo. |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Anteprima** | Mostra che cosa verrebbe importato, senza scrivere niente. |
| **Azzera** | Svuota la schermata. |
| **Importa** | Scrive i documenti in archivio. |

## Come si fa

### Importare i documenti degli agenti

1. Scegli **Dal server FTP**, oppure **Da file** e indica il file.
2. Premi **Anteprima** e controlla l'elenco: niente è ancora stato scritto.
3. Premi **Importa**: i contatori mostrano quanti documenti sono stati importati.

!!! warning "I file del server vengono cancellati"

    Con **Dal server FTP**, **Importa** toglie i file dal server dopo averli letti. L'anteprima invece li lascia.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Il documento N. &lt;numero&gt; e' gia' presente in archivio.* | Già importato, oppure numero già usato. | Viene scartato. Se non è lo stesso documento, controlla la numerazione dell'agente. |
| *Nessun agente ha lasciato documenti sul server FTP.* | Niente da ricevere. | Verifica che l'agente abbia trasmesso. |
| *Il file non contiene documenti.* | File vuoto o sbagliato. | Scegli un altro file. |

## Vedi anche

- [Gestione dei documenti](gestione-documenti.md)
- [Ricezione dati](../trasferimenti/ricezione-dati.md)
- [Generazione dati](../trasferimenti/generazione-dati.md)
