---
title: Permessi
description: "Che cosa può fare ogni gruppo in ogni schermata."
percorso: Utenti ▸ Permessi
pagina: PermessiView.vue
---

# Permessi

Decidi, gruppo per gruppo, chi può vedere, inserire, modificare o eliminare in ogni schermata.

!!! info "In sintesi"

    - **Dove si trova:** Utenti ▸ Permessi
    - **Quando si usa:** dopo aver creato i gruppi e quando cambiano le mansioni

---

## A cosa serve

Per esempio, il magazzino può consultare i fornitori ma non modificarli: per quel gruppo accendi **Vista** sulla riga dei fornitori e lascia spente le altre colonne.

## Prima di cominciare

- Almeno un gruppo in [Gruppi Utenti](gruppi-utenti.md).

## La schermata

![Permessi: la schermata](../assets/img/utenti/permessi.png)

In alto **Gruppo Utenti** e **Cerca**; sotto la tabella **Schermate**, una riga per schermata, con le voci collegate rientrate sotto la principale.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Gruppo Utenti** | Il gruppo di cui stai decidendo i permessi. |
| **Cerca** | Restringe l'elenco per codice o descrizione della schermata. |
| **Tutti** | Accende o spegne tutta la riga. |
| **Vista**, **Inserimento**, **Modifica**, **Eliminazione** | Le operazioni permesse. |
| **Speciale 1**, **Speciale 2**, **Speciale 3** | Permessi aggiuntivi. Le schermate descritte in questo manuale non li usano: lasciali spenti. |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Aggiorna** | Rilegge i permessi del gruppo. |
| Casella in testa a una colonna | Accende o spegne la colonna su tutte le schermate elencate. |

## Come si fa

### Dare i permessi a un gruppo

1. Scegli il gruppo in **Gruppo Utenti**.
2. Cerca la schermata.
3. Spunta le operazioni: ogni spunta si salva subito.
4. Chiedi agli utenti del gruppo di uscire e rientrare: i permessi nuovi valgono dal loro prossimo accesso.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Non c'è nessun gruppo utenti: creane uno in Gruppi Utenti.* | Non ci sono gruppi. | Creane uno. |
| *Scegli un gruppo utenti per vederne i permessi.* | Nessun gruppo scelto. | Sceglilo. |
| *Nessuna schermata corrisponde alla ricerca.* | La ricerca non trova nulla. | Cambia testo. |
| *Nessuna schermata in archivio.* | L'elenco delle schermate è vuoto. | Contatta l'assistenza. |

## Note

- Un utente ha i permessi di tutti i gruppi a cui appartiene.
- **Modifica** su *GESTIONE UTENTI* permette di cambiare i dati e la password degli altri utenti, ma solo di chi non ha permessi o abilitazioni in più: vedi [Gestione Utenti](utenti.md).
- La casella in testa a una colonna agisce su tutte le righe mostrate: controlla **Cerca** prima di usarla.

## Vedi anche

- [Gruppi Utenti](gruppi-utenti.md)
- [Gestione Utenti](utenti.md)
