---
title: Incassare una fattura
description: Registrare il pagamento di un cliente, intero o in acconto, chiudere la scadenza e aggiornare la contabilità.
---

# Incassare una fattura

**Risultato:** la scadenza di ROSSI SRL da 244,00 euro è chiusa e l'incasso è registrato in prima nota.

La scadenza è la rata da incassare: nasce alla conferma della fattura, in base al pagamento.

## Che cosa serve

- Una fattura confermata: vedi [Emettere la prima fattura](prima-fattura.md).
- La data del pagamento e il modo: cassa, bonifico, assegno.
- Le causali contabili degli incassi, impostate sulla [ditta](../archivi/ditte.md).

## Quale strada scegliere

| Il cliente ha pagato | Usa |
| --- | --- |
| Una scadenza per intero | [Lo scadenziario](#una-scadenza-per-intero) |
| Più scadenze insieme, o solo un acconto | [Una distinta d'incasso](#piu-scadenze-insieme-o-un-acconto) |
| In contanti o con carta, al momento della fattura | La domanda *Vuoi inserire l'incasso della Fattura?* dopo la conferma |

## Una scadenza per intero

### 1. Trova la scadenza

1. Apri **Scadenze ▸ Scadenziario Clienti ▸ Scadenziario Clienti**.
2. Apri i **Filtri** e allarga il periodo: l'elenco parte dalle scadenze dei prossimi 7 giorni.
3. In **Cliente** scegli ROSSI SRL.
4. Premi **Applica**: vedi la scadenza da 244,00 euro.

### 2. Registra l'incasso

1. Clicca la scadenza.
2. Premi **Incassa**: si apre **Incasso Scadenza**.
3. In **Data Incasso** scrivi il giorno in cui hai ricevuto i soldi. Il campo propone la data della scadenza.
4. Premi **Incassa**: compare *Incasso registrato.*

La scadenza sparisce dall'elenco, che mostra solo quelle **DA INCASSARE**. Il movimento di prima nota nasce insieme, con la causale
della ditta.

## Più scadenze insieme o un acconto

La distinta raccoglie ciò che il cliente ha versato in una volta. Nell'esempio ROSSI SRL versa 100,00 euro di acconto.

1. Apri **Scadenze ▸ Scadenziario Clienti ▸ Distinte Incasso**.
2. Premi **Nuova Distinta**.
3. In **Selezione Scadenze** scegli il cliente: compaiono le sue scadenze aperte.
4. In **Conto** indica dove sono entrati i soldi: la cassa o la banca.
5. In **A Mezzo** scegli come ha pagato, per esempio **BONIFICO**.
6. In **Scaduto** scrivi *100,00* e premi **Distribuisci**: l'importo si stende sulle scadenze, dalla più vecchia.
7. Controlla il totale e premi **Salva**.
8. Rispondi a *Vuoi stampare la Distinta?*
9. Il programma dice il numero del movimento di prima nota e chiede se aprirlo.

La scadenza viene divisa: 100,00 euro risultano incassati e 144,00 restano aperti. Se il cliente paga tutto, al posto del passo 6 spunta le
righe: ognuna viene incassata per intero.

## Controllo finale

- Nei **Filtri** dello scadenziario scegli **Stato** **INCASSATE**: la scadenza è lì.
- Nella [scheda del cliente](../contabilita/scheda-cliente.md) l'incasso compare fra i movimenti. Se la fattura è già contabilizzata, il saldo
  è zero, o 144,00 euro dopo l'acconto.

## Che cosa può andare storto

| Che cosa succede | Che cosa fare |
| --- | --- |
| Non trovi la scadenza | Allarga il periodo nei **Filtri**. Se non c'è comunque, la fattura non è confermata |
| *La data dell'incasso non appartiene all'esercizio in uso.* | Correggi l'anno |
| *Nessuna Scadenza Selezionata!* | Nella distinta nessuna riga ha un importo: spuntane una o usa **Distribuisci** |
| *Scadenza n. &lt;n&gt;: importo selezionato maggiore dell'importo della scadenza!* | Riduci l'importo sulla riga |
| Hai incassato la scadenza sbagliata dallo scadenziario | Cercala fra le **INCASSATE** e premi di nuovo **Incassa**: torna aperta. Il movimento va tolto a mano dalla [prima nota](../contabilita/prima-nota.md) |
| Hai sbagliato una distinta | Un amministratore la elimina: le scadenze si riaprono e il movimento di prima nota viene cancellato. Poi rifalla |

!!! warning "Riaprire una scadenza non cancella la registrazione"
    Se la incassi di nuovo senza togliere il vecchio movimento, in contabilità l'incasso risulta doppio.

Il dettaglio è in [Scadenziario](../scadenze/scadenziario.md) e in [Distinte](../scadenze/distinte.md).

**Prossimo passo:** [Dall'ordine alla fattura](dall-ordine-alla-fattura.md).
