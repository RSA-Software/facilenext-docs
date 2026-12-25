---
title: "Calcolo e Invio Estratti Conto"
description: "Calcola quanto deve ogni cliente e invia l'estratto conto per email o PEC."
percorso: "Scadenze ▸ Scadenziario Clienti ▸ Calcolo e Invio Estratti Conto"
pagina: InvioScadenzeClienti.vue
---

# Calcolo e Invio Estratti Conto

Calcola lo scaduto e il saldo di ogni cliente e invia, stampa o esporta l'estratto conto con il sollecito di pagamento.

!!! info "In sintesi"

    - **Dove si trova:** Scadenze ▸ Scadenziario Clienti ▸ Calcolo e Invio Estratti Conto.
    - **Quando si usa:** per sollecitare i clienti in ritardo.

---

## A cosa serve

Per esempio, a inizio mese scegli i clienti con dello scaduto e con un solo comando mandi a ciascuno il suo estratto conto in PDF, con l'invito a pagare entro dieci giorni.

## Prima di cominciare

- L'indirizzo email, o la PEC, nella scheda dei [clienti](../archivi/clienti.md).
- La casella da cui spedire, impostata nella [ditta](../archivi/ditte.md) o nell'[utente](../utenti/utenti.md).
- Per la PEC, il permesso **Può inviare PEC** nella scheda dell'[utente](../utenti/utenti.md).

## La schermata

![Calcolo e Invio Estratti Conto: la schermata](../assets/img/scadenze/estratti-conto.png)

In alto i comandi, i filtri e le opzioni di invio; al centro un cliente per riga, con lo scaduto e il saldo; in fondo i totali. Compaiono solo i clienti con scadenze da incassare.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Cat. Economica**, **Zona** | Restringono l'elenco. |
| **Giorni Preavviso** | Entro quanti giorni il sollecito chiede di pagare. |
| **Conferma Invio** | Mostra ogni messaggio prima di inviarlo. |
| Spunta sulla riga | I clienti su cui agiscono i comandi. |
| **Esito** | Come è andato l'invio in corso. |
| **Email**, **PEC** | Gli indirizzi a cui si spedisce. |
| **Ultimo invio** | L'ultimo estratto conto inviato con successo. |
| **Scaduto**, **Da Scadere**, **Saldo** | Scadenze fino a oggi, successive e la loro somma. |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Calcola Saldi** | Rilegge le scadenze. |
| **Sel. Tutti** / **Desel. Tutti** | Spunta o toglie la spunta a tutti i clienti. |
| **Invia Email** | Invia l'estratto conto ai clienti spuntati. |
| **Invia PEC** | Lo invia per posta certificata; richiede il permesso. |
| **Invii** | Mostra tutti gli invii fatti al cliente, con esito e motivo. |
| **Stampa** | Un unico PDF con tutti i clienti spuntati. |
| **Esp. Excel** | Esporta i saldi. |
| **Esp. PDF** | Scarica un PDF per cliente; se sono più d'uno, in un file compresso. |
| **Cliente** | Apre l'anagrafica. |
| **Interrompi** | Ferma l'invio in corso dopo il messaggio che sta partendo. |

## Come si fa

### Inviare gli estratti conto

1. Indica i **Giorni Preavviso** e premi **Calcola Saldi**.
2. Spunta i clienti da sollecitare.
3. La prima volta spunta **Conferma Invio**, per leggere il messaggio prima che parta.
4. Premi **Invia Email** (o **Invia PEC**).
5. Leggi il riepilogo finale: chi ha ricevuto il messaggio perde la spunta, gli altri restano spuntati.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Non e' stato selezionato nessun cliente per l'invio!* | Nessuna spunta. | Spunta almeno un cliente. |
| *Nessuno dei clienti selezionati ha un indirizzo email: non c'e' niente da inviare.* / *Nessuno dei clienti selezionati ha un indirizzo PEC: non c'è niente da inviare.* | Indirizzi mancanti. | Completa le anagrafiche. |
| *&lt;numero&gt; clienti hanno già ricevuto oggi un invio. Inviare di nuovo anche a loro?* | Doppio invio nella stessa giornata. | **No** li salta, **Sì** invia di nuovo, **Annulla** non invia niente. |
| *Inviare un numero di email elevato in poco tempo puo' causare il blocco temporaneo del server di posta o la marcatura dei messaggi come spam da parte dei provider destinatari. Vuoi continuare?* | Più di trenta destinatari. | Meglio dividere l'invio in gruppi. |
| *Email inviate: &lt;numero&gt;.* / *PEC inviate: &lt;numero&gt;.* | Riepilogo finale. | Nessuna azione. |
| *Non inviate: &lt;numero&gt; (restano selezionate).* | Alcuni invii non sono riusciti. | Leggi il motivo in **Invii** e ripeti. |
| *Clienti senza indirizzo email, saltati: &lt;numero&gt;.* | Indirizzo mancante. | Completa l'anagrafica. |
| *Invio interrotto.* | Hai premuto **Interrompi**. | Riprendi quando vuoi: chi manca è ancora spuntato. |
| *Nessun invio registrato per questo cliente.* | Nessun invio precedente. | Nessuna azione. |
| *Non e' stato possibile esportare l'estratto conto di: &lt;clienti&gt;.* | Alcuni PDF non sono stati prodotti. | Ripeti per quei clienti. |

## Note

Nessuna nota.

## Vedi anche

- [Scadenziario Clienti e Fornitori](scadenziario.md)
- [Stampe dello scadenziario](stampe-scadenziario.md)
