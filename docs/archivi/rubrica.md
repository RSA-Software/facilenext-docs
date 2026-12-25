---
title: Rubrica
description: "Numeri di telefono ed email di tutti i contatti, anche di chi non è cliente né fornitore."
percorso: Archivi ▸ Rubrica
pagina: RubricaView.vue
---

# Rubrica

L'agenda dell'azienda: per ogni contatto fino a dieci numeri e sei indirizzi email.

!!! info "In sintesi"

    - **Dove si trova:** Archivi ▸ Rubrica
    - **Quando si usa:** per trovare un numero al volo, o registrare chi non è né cliente né fornitore

---

## A cosa serve

Raccoglie i recapiti che non hanno posto altrove: il commercialista, il tecnico, il corriere, l'ufficio comunale. Ogni numero ha una descrizione.

Esempio: del corriere registri *CENTRALINO*, *MAGAZZINO* e *RESPONSABILE* come tre numeri dello stesso contatto.

Puoi anche importare in un colpo solo clienti, fornitori e agenti.

## Prima di cominciare

- Le categorie della rubrica, in [Altre tabelle](altre-tabelle.md): senza una categoria il contatto non si salva. Per l'importazione servono le categorie 1 (clienti), 2 (fornitori) e 3 (agenti).

## La schermata

![Rubrica: la schermata](../assets/img/archivi/rubrica.png)

L'elenco mostra nome, telefono e cellulare e, se la finestra è abbastanza larga, categoria, indirizzo ed email. **Aggiungi** e **Modifica** aprono la finestra del contatto.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Codice** | Numero che identifica il contatto. |
| **Descrizione** | Il nome, obbligatorio, fino a 91 caratteri. |
| **Categoria** | Obbligatoria. |
| Indirizzo, **Partita IVA**, **Codice Fiscale** | I dati anagrafici, facoltativi. |
| **Telefono 1** … **Telefono 4**, **Cellulare 1** … **Cellulare 4**, **Fax 1**, **Fax 2** | In ogni riga, a sinistra la descrizione del recapito e a destra il **Numero**. |
| **Email 1** … **Email 6** | Gli indirizzi di posta. |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Aggiungi**, **Modifica**, **Elimina** | Lavorano sui contatti. |
| **Importa** | Porta in rubrica clienti, fornitori e agenti. |
| **Stampa** | Stampa la rubrica, per intervallo di codici e in ordine di codice o descrizione. |

## Come si fa

### Registrare un contatto

1. Premi **Aggiungi**.
2. Scrivi la **Descrizione** e scegli la **Categoria**.
3. Scrivi i numeri, ognuno con la sua descrizione.
4. Premi **Salva**. La finestra si svuota, con la stessa categoria, per il contatto successivo.

### Importare clienti, fornitori e agenti

1. Premi **Importa** e conferma.
2. Leggi il riepilogo: quanti contatti sono stati inseriti e quanti aggiornati, archivio per archivio.

Puoi ripetere l'importazione quando vuoi: i contatti già presenti si riconoscono dal codice fiscale o dalla partita IVA e non si duplicano.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Indicare la categoria.* | Manca la categoria. | Sceglila con la lente. |
| *Vuoi importare i dati della rubrica dai Clienti, Fornitori e Agenti?* | Hai premuto **Importa**. | Conferma con **Importa**. |
| *Manca la categoria rubrica &lt;numero&gt; (&lt;nome&gt;): va creata in Archivi &gt; Altre Tabelle &gt; Categorie Rubrica prima di importare.* | Per l'importazione serve quella categoria. | Creala con il numero indicato e ripeti. |
| *&lt;numero&gt; record saltati perché senza descrizione.* | Alcune schede non hanno il nome. | Completa la ragione sociale nell'archivio di partenza. |
| *In archivio esiste già un record con lo stesso codice.* | Il codice è già usato. | Scrivine un altro. |

## Note

- L'importazione salta i clienti e i fornitori che non hanno nessun telefono, fax o email.
- Un'importazione successiva riscrive nome, indirizzo e recapiti principali dei clienti e fornitori già importati: le correzioni falle nella scheda del cliente o del fornitore. I contatti inseriti a mano e gli agenti non vengono toccati.
- Dei numeri si salvano solo le cifre: spazi, barre e il segno + si perdono. Per un numero estero scrivi il prefisso con 00.

## Vedi anche

- [Gestione Clienti](clienti.md)
- [Gestione Fornitori](fornitori.md)
- [Altre tabelle](altre-tabelle.md)
