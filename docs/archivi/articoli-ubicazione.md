---
title: Aggiornamento Ubicazione
description: "Assegnare agli articoli la posizione in magazzino, uno dopo l'altro."
percorso: Archivi ▸ Articoli ▸ Aggiornamento Ubicazione
pagina: AggiornamentoUbicazione.vue
---

# Aggiornamento Ubicazione

Scrive l'ubicazione, cioè lo scaffale o la posizione, leggendo gli articoli in sequenza.

!!! info "In sintesi"

    - **Dove si trova:** Archivi ▸ Articoli ▸ Aggiornamento Ubicazione
    - **Quando si usa:** quando sistemi o sposti la merce sugli scaffali

---

## A cosa serve

Vai davanti allo scaffale, leggi gli articoli e assegni a tutti la stessa posizione.

Esempio: scrivi *A-03-2*, accendi **Mantieni l'ubicazione dopo il salvataggio** e leggi i venti articoli del ripiano.

## Prima di cominciare

- Il [deposito](depositi.md) in cui lavori.

## La schermata

![Aggiornamento Ubicazione: la schermata](../assets/img/archivi/articoli-ubicazione.png)

In alto il deposito e l'articolo; sotto, **Assegnate in questa sessione** elenca quello che hai fatto.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Deposito** | Parte dal tuo. |
| **Mantieni l'ubicazione dopo il salvataggio** | Lascia scritta la posizione per l'articolo seguente. |
| **Articolo** | Codice o codice a barre. |
| **Ubicazione** | Testo libero, al massimo 50 caratteri. |
| **Precedente** | Nell'elenco: la posizione che c'era prima. |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Salva** ++f2++ | Registra l'ubicazione. Vale anche ++enter++ nel campo **Ubicazione**. |
| **Svuota** ++esc++ | Pulisce i campi. |
| **Pulisci elenco** | Svuota l'elenco della sessione. Le ubicazioni restano. |

## Come si fa

### Assegnare la stessa posizione a più articoli

1. Accendi **Mantieni l'ubicazione dopo il salvataggio**.
2. Leggi il primo articolo e scrivi l'**Ubicazione**.
3. Premi ++enter++.
4. Leggi l'articolo seguente e premi ancora ++enter++: ogni articolo compare nell'elenco.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Deposito inesistente.* | Il codice del deposito non esiste. | Usa la lente. |
| *Indicare prima il deposito.* | Hai letto un articolo senza deposito. | Sceglilo. |
| *Indicare un articolo esistente.* | L'articolo non è in archivio. | Controlla il codice. |

## Note

Le quantità in magazzino non cambiano.

## Vedi anche

- [Fuori Assortimento con Ubicazione](articoli-fuori-assortimento.md)
- [Modifica da griglia](articoli-modifica-griglia.md)
