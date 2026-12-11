# Come contribuire

Grazie dell'interesse! ade-mcp è un progetto open source e gratuito: chiunque può segnalare errori, proporre fonti, migliorare le schede o il codice. Partecipando accetti il [codice di condotta](CODE_OF_CONDUCT.md).

> Prima di iniziare leggi [README.md](README.md) e [AGENTS.md](AGENTS.md): le regole lì valgono per persone e agenti AI.

## Modi per contribuire

### Segnalare un errore nei contenuti
Un documento non corrisponde al sito dell'Agenzia, è superato o manca qualcosa? Apri una issue con il modello **«Contenuto errato o superato»**: sezione, `id` del documento, cosa non va e il **link ufficiale** che lo dimostra.

### Proporre una nuova fonte o sezione
Usa il modello **«Nuova fonte o sezione»**. Accettiamo solo pagine e PDF del sito ufficiale dell'Agenzia delle Entrate (o di altri enti pubblici, da discutere nella issue). Niente blog, forum o siti di commercialisti.

### Segnalare un bug o proporre una funzionalità
Modelli **«Bug»** e **«Proposta»**. Per i tool MCP restiamo dentro lo schema di [docs/interfaccia-mcp.md](docs/interfaccia-mcp.md): niente tool generalisti.

### Rivedere le PR del crawler
Il workflow `Crawl` apre ogni settimana una PR sul branch `crawl/automatico` e, se serve, una issue con l'etichetta `crawl`. Rivedere quei diff contro il sito ufficiale è uno dei contributi più utili. Cosa fare per ogni blocco del report: [docs/crawler.md](docs/crawler.md#rivedere-il-report).

### Problemi di sicurezza
Non aprire issue pubbliche: segui [SECURITY.md](SECURITY.md).

## Flusso di lavoro

1. Cerca tra le issue aperte; se non c'è, aprine una prima di lavori grandi, così ne parliamo.
2. Fai un fork e crea un branch dal `main` (`fix/scadenze-iva`, `fonte/concordato-preventivo`, …).
3. Prepara l'ambiente:

   ```bash
   uv sync
   ```

4. Fai le modifiche, con test se tocchi il codice.
5. Prima di aprire la PR, tutto deve passare:

   ```bash
   uv run ruff check . && uv run ruff format --check . && uv run mypy src && uv run pytest && uv run ade-mcp content validate
   ```

6. Apri la PR verso `main` compilando il modello. Una PR = un argomento.
7. La CI ripete i controlli; un maintainer rivede e unisce.

Le issue con l'etichetta `good first issue` sono adatte a chi inizia.

## Regole per i contenuti (`content/`)

- **Mai inventare contenuti fiscali.** Ogni documento viene da una fonte ufficiale con URL, scaricata dal crawler.
- I documenti in `content/<sezione>/documenti/` li genera il crawler: per cambiarli si cambia `content/_fonti.yml`, non il testo a mano.
- Le schede `content/<sezione>/index.md` sono scritte a mano (`generato: false`): solo riassunti e navigazione, ogni affermazione deve rimandare a un documento ufficiale. Aggiorna `revisione` nel frontmatter.
- Per segnare un documento come superato: `stato: superato` + `sostituito_da`.
- Per una nuova sezione: blocco in `content/_fonti.yml`, cartella `content/<slug>/` con `index.md`, poi `uv run ade-mcp crawl --sezione <slug>`. Formato: [docs/formato-contenuti.md](docs/formato-contenuti.md).
- Linguaggio semplice e neutro, niente consigli personalizzati: non è consulenza fiscale.

## Regole per il codice

- Python 3.15, gestione con `uv`; niente dipendenze nuove senza motivarle nel messaggio di commit.
- `ruff` per lint e formato, `mypy --strict` sul pacchetto, `pytest`.
- **Nessuna chiamata di rete nei test**: fixture in `tests/fixtures/`.
- Il server è read-only: niente scritture a runtime, niente segreti, niente dati degli utenti.
- Descrizioni dei tool e messaggi per l'utente in italiano.
- Se cambia un comportamento, aggiorna `docs/`.

## Messaggi di commit

Prima riga breve all'imperativo, in italiano (`Aggiunge le FAQ sul concordato preventivo`), poi una riga vuota e il perché, se non è ovvio.

## Licenza

I contributi al codice sono rilasciati con la stessa licenza del progetto (vedi [README.md](README.md#licenza)). I contenuti in `content/` restano dell'Agenzia delle Entrate e sono riportati con indicazione della fonte ([docs/legale-e-fonti.md](docs/legale-e-fonti.md)).
