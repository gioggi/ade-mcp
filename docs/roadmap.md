# Roadmap e prompt per Cursor

Ogni step è **completabile e verificabile da solo**. Per ciascuno c'è un prompt da incollare in Cursor. Prima di ogni prompt: «Leggi `AGENTS.md` e i docs citati».

Ordine storico: 0 → 1 → 2 → 3 → 4 → 5. Riposizionamento corrente: albero `documentazione`/`calcoli`, allowlist crawler, `calcola_ravvedimento` con invalidazione — vedi piano di riposizionamento e i docs aggiornati.

Priorità ora: **uso locale** (`index build` + `serve` + attach MCP). Deploy pubblico dopo.

---
## Step 0: Verifica fonti e mappa del sito (manuale, con Claude)
- Leggere robots.txt e note legali dell'Agenzia → compilare `docs/legale-e-fonti.md`.
- Mappare l'albero degli argomenti e scegliere le sezioni iniziali.
- Individuare per **F24** le pagine e i documenti ufficiali.
- **Output**: `content/_fonti.yml` con la sezione `f24` compilata con URL reali; decisioni di licenza.

## Step 1: Scheletro del progetto
**Prompt Cursor**
> Crea lo scheletro del progetto come da `docs/architettura.md`: `pyproject.toml` (Python 3.12, uv, pacchetto `ade_mcp` in `src/`), dipendenze `mcp[cli]` (pinna la versione), `fastapi`, `uvicorn`, `jinja2`, `pydantic`, `pyyaml`, `python-frontmatter`, `httpx`, `selectolax`, `pymupdf4llm`; dev: `pytest`, `ruff`, `mypy`. Aggiungi `cli.py` con comando `ade-mcp` (sottocomandi vuoti: `index build`, `serve`, `crawl`, `content validate`), cartelle vuote come da layout, workflow CI (ruff, mypy, pytest). Nessuna logica ancora.

**Done quando**: `uv sync && uv run ade-mcp --help && uv run pytest` funzionano; CI verde.

## Step 2: Modelli e validazione dei contenuti
**Prompt Cursor**
> Implementa `core/`: modelli pydantic per Sezione e Documento secondo `docs/formato-contenuti.md`, parser del frontmatter, repository che carica `content/`, e il comando `ade-mcp content validate` con tutti i controlli elencati. Crea in `content/` una sezione di esempio `f24-demo` con 2 documenti **finti marcati chiaramente come demo** per i test. Scrivi test unitari, inclusi i casi di errore (id duplicato, sezione inesistente, frontmatter incompleto).

**Done quando**: validate passa sul demo e fallisce con messaggi chiari sui casi sbagliati.

## Step 3: Indice e ricerca
**Prompt Cursor**
> Implementa `indexer/`: `ade-mcp index build` legge `content/` e crea `index.sqlite` con le tabelle di `docs/architettura.md` (chunking per intestazioni ~500-800 token, FTS5 con `unicode61 remove_diacritics 2`). Implementa nel core le funzioni di query: `cerca(query, sezione, tipo, solo_in_vigore, limite)`, `leggi_sezione`, `documenti_sezione`, `leggi_documento(parte)`, `ultimi_aggiornamenti`. Test su ranking di base e filtri.

**Done quando**: query di esempio sul demo restituiscono i chunk giusti con snippet.

## Step 4: Server MCP + sito
**Prompt Cursor**
> Implementa `server/` seguendo `docs/interfaccia-mcp.md`: app MCP con i tool `elenca_sezioni`, `cerca`, `ultimi_aggiornamenti`, `leggi_sezione`, `documenti_sezione`, `leggi_documento`, le resource `agenzia://...` e i prompt; trasporto Streamable HTTP **stateless**; montata su `/mcp` dentro un'app FastAPI che serve anche il sito (home con elenco sezioni, `/s/{slug}`, `/d/{id}`, `/cerca`, `/health`). Ogni risposta include `fonte` e `avvertenza`, limite ~20.000 caratteri con paginazione, errori con suggerimenti. **Prima di scrivere il codice leggi la documentazione della versione pinnata dell'SDK `mcp`.** Test sui contratti delle risposte.

**Done quando**: MCP Inspector su `http://localhost:8000/mcp` mostra tool/resource/prompt e funzionano gli scenari in `docs/interfaccia-mcp.md`; `claude mcp add --transport http ade http://localhost:8000/mcp` funziona.

## Step 5: Crawler sulla sezione pilota F24
(Richiede Step 0 completato con `_fonti.yml` reale.)

**Prompt Cursor**
> Implementa `crawler/` seguendo `docs/crawler.md` per la sola sezione `f24`: fetch gentile con cache e richieste condizionali, rispetto di robots.txt, parsing HTML e PDF in markdown, metadati prudenti (mai indovinati), hash, scrittura in `content/f24/documenti/` solo per file `generato: true`, `crawl-report.md`. Usa **fixture salvate** per i test, senza rete. Aggiungi la GitHub Action settimanale che apre una PR.

**Done quando**: `ade-mcp crawl --sezione f24 --dry-run` produce un report sensato; i test del parser passano su fixture reali; `content validate` passa sul risultato.

## Step 6: Scheda F24 e primo rilascio
- Scrivere/rivedere `content/f24/index.md` (con Claude, a partire dai documenti scaricati), `generato: false`.
- Dockerfile + deploy sul sito; README con istruzioni d'uso; repo pubblico (questioni legali verificate, vedi `docs/legale-e-fonti.md`).
- Annuncio (blog, LinkedIn, directory MCP).

## Dopo la v1
1. Sezioni **730** e **Dichiarazione dei redditi** (stesso schema, riuso del crawler con selettori propri).
2. **IVA**, **Fatturazione elettronica**, **Partita IVA e regimi**.
3. Tool strutturato `codice_tributo` per F24 (`content/f24/dati/`).
4. Ricerca semantica (embedding) se serve.
5. Contributi della community: issue template «segnala errore/obsolescenza», PR template.

## Ruoli
- **Cursor**: tutto il codice, un step alla volta.
- **Claude (progetto)**: documentazione, schede di sezione, revisione dei contenuti, mantenimento di questi docs, modifiche alla repo quando l'accesso è disponibile.
- **Gio**: decisioni (licenza, hosting), verifica legale, revisione delle PR.
