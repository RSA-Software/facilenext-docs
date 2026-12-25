---
title: Buoni Pasto / Celiachia
description: "Le società che emettono i buoni pasto accettati in cassa, con commissione e tagli, e i buoni celiachia."
percorso: Archivi ▸ Buoni Pasto / Celiachia
pagina: BuoniPastoView.vue
---

# Buoni Pasto / Celiachia

Registra i gestori dei buoni pasto che accetti in cassa e i buoni per celiaci.

!!! info "In sintesi"

    - **Dove si trova:** Archivi ▸ Buoni Pasto / Celiachia
    - **Quando si usa:** prima di accettare in cassa i buoni di una nuova società

---

## A cosa serve

Quando un cliente paga con un buono, la cassa deve sapere chi lo ha emesso e quanto vale. Il gestore è poi il cliente a cui chiedi il rimborso, al netto della commissione che trattiene.

Esempio: registri il gestore con **% Commissione** 5 e i tagli 5,00, 7,00 e 8,00. In cassa si scelgono quei tre valori; su 100 euro di buoni il gestore te ne rimborsa 95.

## Prima di cominciare

- La società che emette i buoni registrata fra i [clienti](clienti.md). Non serve per i buoni celiachia.

## La schermata

![Buoni Pasto / Celiachia: la schermata](../assets/img/archivi/buoni-pasto.png)

L'elenco dei gestori, con cliente, commissione e tagli: si vedono solo le colonne dei tagli usati. **Aggiungi** e **Modifica** aprono la finestra del gestore.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Codice** | Numero che identifica il gestore. |
| **Descrizione** | Il nome che si vede in cassa, obbligatorio, fino a 30 caratteri. |
| **% Commissione** | La percentuale che il gestore trattiene sul rimborso. È un'annotazione: il programma non la applica agli incassi. |
| **Cliente** | Il cliente a cui si chiede il rimborso. Obbligatorio, salvo per i buoni celiachia. |
| **Buoni Celiachia** | Sono buoni per l'acquisto di prodotti senza glutine e non buoni pasto. |
| **1° Taglio** … **20° Taglio** | I valori dei buoni accettati, in euro. Compila solo quelli che servono. |

## Come si fa

### Registrare un gestore

1. Premi **Aggiungi** e scrivi la **Descrizione**.
2. Scegli il **Cliente** e scrivi la **% Commissione**.
3. Scrivi i valori dei buoni nei **Tagli buoni**.
4. Premi **Salva**. La finestra si svuota per il gestore successivo.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Indicare il cliente, oppure marcare il gestore come Buoni Celiachia.* | Manca il cliente. | Sceglilo, o metti la spunta se sono buoni celiachia. |
| *In archivio esiste già un record con lo stesso codice.* | Il codice è già usato. | Scrivine un altro. |
| *Non è possibile eliminare il record.* | Ci sono scontrini pagati con i buoni di questo gestore. | Lascialo in archivio. |

## Note

Il rimborso al netto della commissione lo calcoli tu quando chiedi il pagamento al gestore.

## Vedi anche

- [Vendita al banco](../vendite/vendita-al-banco.md)
- [POS touchscreen](../vendite/pos-touchscreen.md)
- [Gestione Clienti](clienti.md)
