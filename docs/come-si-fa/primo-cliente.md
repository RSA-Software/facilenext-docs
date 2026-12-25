---
title: Registrare il primo cliente
description: Creare la scheda di un cliente con tutto ciò che serve per fatturargli, compresi i dati della fattura elettronica.
---

# Registrare il primo cliente

**Risultato:** ROSSI SRL è in archivio, e una fattura intestata a questo cliente si compila quasi da sola.

## Che cosa serve

- I dati del cliente: ragione sociale, indirizzo, partita IVA.
- Il suo **codice destinatario** oppure la **PEC**: dicono dove recapitare la fattura elettronica.
- La condizione concordata, già presente in [Pagamenti](../archivi/pagamenti.md). Nell'esempio: bonifico a 30 giorni.

## Passi

### 1. Controlla che non ci sia già

Due schede dello stesso cliente dividono documenti e scadenze.

1. Apri **Archivi ▸ Clienti ▸ Gestione Clienti**.
2. In **Cerca** scrivi *rossi* e premi ++enter++: l'elenco mostra i clienti con quel nome.

### 2. Scrivi i dati anagrafici

Finiscono nell'intestazione di ogni documento.

1. Premi **Aggiungi**. Il **Codice** è già proposto.
2. In **Rag. Sociale 1 / Cognome** scrivi *ROSSI SRL*.
3. In **Tipo Persona** scegli il tipo adatto a una società.
4. Compila **P. IVA** e **Codice Fiscale**.
5. Nel riquadro **Sede** compila **Indirizzo**, **Città**, **CAP** e **Prov.** Con la lente accanto alla città la scegli fra i comuni.

### 3. Indica come paga

Da qui il programma calcola le scadenze: con il pagamento sbagliato, saranno sbagliate anche quelle.

1. Nel riquadro **Tabelle Collegate** clicca la lente accanto a **Pagamento**.
2. Fai doppio clic sul bonifico a 30 giorni.
3. In **List. Vendita** scegli il listino da applicare. Nell'esempio il primo.

### 4. Indica dove recapitare la fattura elettronica

Senza questi dati il programma non può sapere a chi consegnarla.

1. Se il cliente ti ha dato una PEC, scrivila in **PEC**, nel riquadro **Email e Riferimenti**.
2. Apri il menu a destra della scheda e scegli **Impostazioni**.
3. Se il cliente ti ha dato il codice, scrivilo in **Cod. Destinatario**: 7 caratteri. Per un ente pubblico usa **Cod. Univoco P.A.**, di 6.
4. In **Formato** controlla che la scelta corrisponda al cliente, privato o pubblica amministrazione.
5. Premi **Salva**: compare *I dati sono stati correttamente salvati!*

## Controllo finale

Torna all'elenco con **Elenco** e cerca *rossi*: vedi una riga sola, con indirizzo e partita IVA. Aprila: nel menu a destra ora ci sono anche
le altre linguette, per esempio **Destinazioni** e **Scadenze**.

## Che cosa può andare storto

| Che cosa succede | Che cosa fare |
| --- | --- |
| Compare *Manca la ragione sociale (o il cognome) del cliente.* | Compila **Rag. Sociale 1 / Cognome** e premi di nuovo **Salva** |
| Il pagamento che ti serve non c'è | Crealo in [Pagamenti](../archivi/pagamenti.md), poi torna qui |
| La merce va consegnata a un altro indirizzo | Dopo il primo salvataggio aggiungilo nella linguetta **Destinazioni** |
| Hai creato un doppione | Se non ha documenti, aprilo e premi **Elimina** |

Tutti i campi sono descritti in [Gestione Clienti](../archivi/clienti.md). I fornitori si registrano allo stesso modo, da
[Gestione Fornitori](../archivi/fornitori.md).

**Prossimo passo:** [Registrare il primo articolo](primo-articolo.md).
