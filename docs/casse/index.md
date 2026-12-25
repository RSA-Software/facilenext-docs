---
title: Casse e Bilance
description: "Lo scambio di articoli e vendite con i registratori di cassa e le bilance del punto vendita, i frontalini e gli scarti."
percorso: Casse e Bilance
pagina: MainMenuConfig.ts
---

# Casse e Bilance

Da questo menu prepari i file con articoli, prezzi e promozioni per le casse e le bilance del negozio, e carichi le vendite che casse e bilance restituiscono a fine giornata.

---

## A cosa serve

Le casse e le bilance hanno un archivio articoli proprio. Facile Next lo tiene aggiornato scambiando **file**: tu li generi e li scarichi dal browser, poi li copi nella cartella letta dal programma della cassa o della bilancia. Al ritorno fai il percorso inverso: prendi il file delle vendite e lo carichi qui.

Le vendite caricate diventano scontrini e movimenti di scarico del magazzino.

## In che ordine si lavora

1. In [Articoli](../archivi/articoli.md) inserisci gli articoli con prezzo, aliquota IVA, reparto e, per i prodotti a peso, bancone e PLU (il numero del tasto sulla bilancia).
2. Manda gli articoli alle [casse](casse.md) e alle [bilance](bilance.md): la prima volta tutti, poi solo quelli cambiati.
3. Stampa i [frontalini](frontalini.md) da mettere sullo scaffale per i prezzi cambiati.
4. A fine giornata carica le vendite di casse e bilance.
5. Se qualche codice non è stato riconosciuto, stampa gli [scarti](stampa-scarti-ricezione.md) e sistemali.

## Le pagine

| Pagina | Che cosa ci fai |
|---|---|
| [Casse](casse.md) | Mandi articoli, offerte e clienti alle casse SysPC, Ditron, Brainpos, Aladino e Custom, e carichi le vendite. |
| [Bilance](bilance.md) | Mandi gli articoli a peso alle bilance e carichi i totali venduti, con un paragrafo per marca. |
| [Stampe Bilance](stampe-bilance.md) | Stampi l'elenco degli articoli delle bilance e le etichette per i banconi. |
| [Gestione e Stampa Frontalini](frontalini.md) | Prepari e stampi i cartellini prezzo dello scaffale. |
| [Stampa Scarti da Ricezione](stampa-scarti-ricezione.md) | Stampi le vendite che non hanno trovato l'articolo. |
| [Flag Variazioni Articoli](flag-variazioni-articoli.md) | Vedi quali articoli sono in attesa di essere mandati e, se serve, spegni il segnale. |
