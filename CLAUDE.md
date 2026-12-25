# CLAUDE.md

Manuale utente MkDocs Material di **Facile Next** (programma web). Gemello di `C:\RSA.CLAUDE\hotel-docs`.

- Sorgenti documentati: `C:\RSA.WEB\FacileNext-3.0` (leggere il suo `CLAUDE.md`); servizio: `C:\RSA.NET\FacileWepApiServices`.
- Regole di scrittura: `tools/REGOLE-REDAZIONE.md`; modello: `templates/documento-schermata.md`.
- L'indice in `mkdocs.yml` ricalca `src/core/config/MainMenuConfig.ts`: una voce nuova nel menu vuole la sua pagina.
- `guida.yml` dice quale pagina apre F1 da ogni schermata: il codice è il nome della rotta, minuscolo.
- Build: `python -m mkdocs build --strict` senza avvisi. Dopo ogni modifica: `tools/verifica-guida.py`,
  `tools/controlla-intestazioni.py`, `tools/appendice-messaggi.py`, `tools/domande-aperte.py`.
- Il sito sarà pubblico. **Mai nomi veri di persone o ditte**, né nel testo né nelle immagini.
