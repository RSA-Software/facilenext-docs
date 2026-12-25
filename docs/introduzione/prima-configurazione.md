---
title: Prima configurazione
description: Che cosa compilare, e in che ordine, prima di emettere il primo documento con Facile Next.
---

# Prima configurazione

Ogni archivio si appoggia a quelli compilati prima: un cliente vuole il pagamento, un articolo vuole l'aliquota IVA e il
conto dei ricavi, una fattura vuole tutti e due. Se segui l'ordine di questa pagina non devi tornare indietro.

Una parte delle tabelle può essere già compilata: in quel caso controllala soltanto.

<!-- DA VERIFICARE: quali tabelle trova già compilate un cliente nuovo (piano dei conti, causali, aliquote IVA, pagamenti)? -->

| Passo | Dove | Che cosa ottieni |
| --- | --- | --- |
| 1 | [Ditte](../archivi/ditte.md) | I dati che finiscono su documenti e fatture elettroniche |
| 2 | [Sezioni](../archivi/sezioni.md), [Piano dei conti](../archivi/piano-dei-conti.md), [Causali contabili](../archivi/causali-contabili.md) | La base della contabilità |
| 3 | [Aliquote IVA](../archivi/aliquote-iva.md), [Pagamenti](../archivi/pagamenti.md), [Banche](../archivi/banche.md) | Imposte e scadenze calcolate da sole |
| 4 | [Depositi](../archivi/depositi.md), [Causali di magazzino](../archivi/causali-magazzino.md), [Tabelle di magazzino](../archivi/tabelle-magazzino.md) | La base del magazzino |
| 5 | [Ditte](../archivi/ditte.md), di nuovo | I valori che il programma propone |
| 6 | [Utenti](../utenti/utenti.md) | L'accesso per i colleghi |
| 7 | [Clienti](../archivi/clienti.md), [Fornitori](../archivi/fornitori.md), [Articoli](../archivi/articoli.md) | Tutto pronto per lavorare |

Per i passi 2 e 5 fatti aiutare da chi tiene la contabilità: conti e causali decidono dove finiscono le registrazioni.

## 1. I dati della ditta

1. Apri **Archivi ▸ Ditte** e fai doppio clic sulla tua ditta.
2. In **Generale** controlla ragione sociale, **Partita IVA**, **Codice Fiscale** e il riquadro **Sede**.
3. Scegli il **Regime Fiscale**: la fattura elettronica lo riporta.
4. Compila **PEC** e telefono.
5. Premi **Salva**: i dati sono registrati.

Gli altri gruppi della scheda si completano al passo 5, quando esistono le tabelle che richiamano.

## 2. La base della contabilità

1. In **Archivi ▸ Contabilità ▸ Sezioni** controlla che ci sia almeno una sezione. La sezione divide la contabilità in parti
   separate, per esempio ingrosso e negozio: di solito ne basta una.
2. In **Mastri**, **Conti** e **Sottoconti** controlla il piano dei conti, cioè l'elenco delle voci su cui si registra. Servono
   almeno cassa, banche, ricavi e acquisti.
3. In **Causali Contabili** controlla le causali di vendita, acquisto, incasso e pagamento. La causale contabile dice al
   programma come registrare un'operazione.

## 3. IVA, pagamenti e banche

1. In **Archivi ▸ Aliquote Iva** controlla le aliquote che usi e i codici per le operazioni esenti.
2. In **Archivi ▸ Pagamenti** crea le condizioni che concordi con clienti e fornitori, per esempio bonifico a 30 giorni. Da qui il
   programma calcola le scadenze.
3. In **Archivi ▸ Banche** inserisci le banche che servono nei documenti.

## 4. La base del magazzino

1. In **Archivi ▸ Magazzino ▸ Depositi** crea i luoghi in cui tieni la merce. Ne serve almeno uno.
2. In **Causali Magazzino** controlla quelle di vendita e di acquisto. La causale di magazzino dice se un movimento aumenta o
   diminuisce la merce.
3. In **Unità di Misura** controlla quelle che usi, per esempio *pezzi*.
4. In **Categorie Merceologiche** e **Reparti** crea le voci con cui raggruppi gli articoli. Ti serviranno nelle statistiche.

I nomi dei listini di vendita si danno in **Archivi ▸ Listini Vendita ▸ Tabella Listini**.

## 5. I valori proposti dalla ditta

Riapri la tua ditta: quello che scegli qui viene proposto da solo in articoli, carichi e documenti.

| Linguetta | Che cosa indicare |
| --- | --- |
| **Parametri Magazzino** | Il **Codice IVA** più usato, le causali di magazzino di **Vendite** e **Acquisti**, la **Causale Trasporto** |
| **Parametri Contabili** | Il **Conto Ricavi Vendite** e le causali contabili di **Fatturazione**, **Acquisti**, **Incassi per Cassa** e **Incassi per Banca** |
| **Modulistica** | Il modulo di stampa e il registro di ogni documento. Il registro è la serie di numerazione, indicata da una lettera |
| **Fatture Elettroniche** | I dati del collegamento con cui le fatture vengono trasmesse, forniti dall'assistenza |
| **Comunicazioni** | Il server di posta con cui il programma invia le email |

!!! warning "Prezzi con o senza IVA"
    In **Parametri Magazzino** la voce **Prezzi Ivati** stabilisce se gli articoli nuovi hanno i prezzi con l'IVA compresa. Decidi
    prima di creare gli articoli: se cambi idea dopo, i prezzi già registrati non vengono convertiti.

## 6. Gli utenti

1. In **Utenti ▸ Gruppi Utenti** crea i gruppi, per esempio vendite e amministrazione.
2. In **Utenti ▸ Permessi** scegli un gruppo e indica che cosa può vedere e modificare.
3. In **Utenti ▸ Gestione Utenti** crea un utente per ogni persona, con nome utente ed **Email**.
4. Spunta **Abilita Accesso Web**: senza questa spunta l'utente non entra.
5. Indica **Deposito** e **Sezione**, se lavora sempre sugli stessi.
6. Salva e assegna il gruppo: i gruppi si scelgono dopo il primo salvataggio.
7. Nella linguetta **Accesso e password** premi **Invia password temporanea**: il collega la riceve per email.
8. Fagli provare l'accesso: vede solo le voci permesse al suo gruppo.

Dai a ciascuno il suo utente: permessi, preferiti e password restano personali.

## 7. Clienti, fornitori e articoli

Comincia con pochi: quelli del primo giorno di lavoro. Le procedure sono in
[Registrare il primo cliente](../come-si-fa/primo-cliente.md) e [Registrare il primo articolo](../come-si-fa/primo-articolo.md).

## La prova finale

Prima di cominciare davvero prova un giro completo: [carica della merce](../come-si-fa/caricare-la-merce.md), emetti una
[fattura](../come-si-fa/prima-fattura.md) senza inviarla e controlla la stampa. Se qualcosa non torna (un conto, un'aliquota, il
numero del documento) correggi adesso la tabella da cui dipende.

!!! warning "Non inviare le prove"
    Una fattura elettronica inviata è un documento vero. Nelle prove fermati prima di **Invio FE**, poi annulla il documento.
