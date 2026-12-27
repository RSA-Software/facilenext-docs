---
title: Dashboard Statistiche
description: "Scadenze, venduto del mese, fatturato, vendite e incassi in grafici."
percorso: Dashboard Statistiche
pagina: DashboardStatistiche.vue
---

# Dashboard Statistiche

Riassume in una pagina scadenze, vendite, fatturato e incassi della ditta. Si consulta soltanto.

!!! info "In sintesi"

    - **Dove si trova:** menu **Dashboard Statistiche**
    - **Quando si usa:** per capire a colpo d'occhio come sta andando l'anno

---

## La schermata

![Dashboard Statistiche: la schermata](../assets/img/analisi-dati/dashboard-statistiche.png)

| Riquadro | Che cosa mostra |
|---|---|
| **Scadenze Clienti** e **Scadenze Fornitori** | **Totale**, **Scaduto** e **Scadere**, cioè quanto deve ancora scadere. |
| **Venduto Mensile** | Il venduto dal primo del mese a oggi e la differenza in percentuale sullo stesso periodo dell'anno prima. Il quadrante **Obiettivo Mensile** dice quanta parte del venduto dello stesso mese dell'anno prima hai già raggiunto: 100% vuol dire averlo eguagliato. |
| **Andamento Imponibile Fatturato Ultimi tre anni** | Il fatturato senza IVA, mese per mese. Con **Registro** lo limiti a un solo registro IVA, cioè a una sola serie di fatture. |
| **Andamento Vendite** | Il venduto mese per mese degli ultimi tre anni. |
| **Andamento Incassi - Pagamenti Ultimi 12 mesi** | Quanto è entrato e quanto è uscito ogni mese, con il **Saldo**. Gli incassi sono quelli delle [distinte](../scadenze/distinte.md), comprese le distinte create da **Incassa**. |
| **Flotta Noleggio** | Le risorse a noleggio, descritte in [Dashboard Noleggi](dashboard-noleggi.md). |

## Note

- Se fra le **Licenze** in [Informazioni su Facile](../utility/informazioni-su-facile.md) c'è `FACILECRM` vedi **Andamento Imponibile Fatturato Ultimi tre anni** e **Flotta Noleggio**; altrimenti al loro posto c'è **Andamento Vendite**.
- Se nello stesso periodo dell'anno prima non ci sono vendite, le percentuali di **Venduto Mensile** valgono 100.

## Vedi anche

- [Cruscotto scadenze](../scadenze/cruscotto-scadenze.md)
- [Venduto](venduto.md)
