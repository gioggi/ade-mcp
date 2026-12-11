# Architettura

## Principi
1. **Albero curato (documentazione + calcoli).** Navigazione nested con `padre`; non è obbligatorio copiare 1:1 il menu del portale AdE.
2. **Contenuti nel repo.** Il corpus è markdown versionato in `content/`: ogni aggiornamento è un diff rivedibile.
3. **Fonti a allowlist.** Il crawler scarica solo URL in `_fonti.yml` e segnala i nuovi link sugli hub.
4. **Calcoli curati e pinnati.** Solo tool di calcolo espliciti, legati a documenti; se la doc cambia, il calcolo si invalida.
5. **Server semplice e a costo quasi zero.** Un solo processo stateless, indice SQLite in sola lettura. Uso **locale prima**; deploy pubblico dopo.
6. **Fonte sempre citata.** L'AI deve poter dire da dove viene ogni informazione.

## Stack
| Livello | Scelta | Note |
|---|---|---|
| Linguaggio | Python 3.15 | gestione con `uv` |
| MCP | SDK ufficiale `mcp` | Streamable HTTP, **stateless**, risposte JSON (no SSE lungo) |
| Web | FastAPI + Jinja2 | mount MCP su `/mcp`; sito pubblico (vedi sotto) |
| Indice | SQLite FTS5 | generato a build time, versionato nel repo |
| Crawler | httpx + selectolax + pymupdf | fuori dal server, gira in locale (vedi `crawler.md`) |
| CI | GitHub Actions | test e crawl (gratis su repo pubblici) |
| Uso | **locale** (`ade-mcp serve`) | deploy pubblico da definire (Docker previsto) |
| Sito pubblico | **GitHub Pages**, statico (`ade-mcp sito build`, workflow `pages.yml`) | solo consultazione e istruzioni: l'MCP gira in locale |

### Sito pubblico
Lo step 4 sceglie l'opzione A: la stessa app FastAPI serve `/`, `/s/{slug}`, `/d/{id}`, `/cerca` e `/mcp`.
L'opzione B (sito statico su GitHub Pages, server solo per `/mcp`) resta possibile in seguito.

### Nota su "come si fa un MCP"
Un MCP server è un programma che parla il protocollo MCP e dichiara tre cose: **tools** (funzioni che l'AI può chiamare), **resources** (contenuti leggibili, identificati da URI) e **prompts** (modelli di richiesta). Non serve un framework web dedicato: si usa l'**SDK ufficiale** del linguaggio, che gestisce il protocollo. In Python si dichiarano tool/resource/prompt con decoratori su funzioni normali e si avvia il server su un *trasporto*: `stdio` (locale, avviato dal client) oppure **Streamable HTTP** (remoto, URL pubblico: è quello che usiamo). Per provarlo si usa MCP Inspector.

## Struttura repo
```
ade-mcp/
├── README.md  AGENTS.md  CONTRIBUTING.md  LICENSE
├── pyproject.toml  uv.lock  index.sqlite  .github/workflows/
├── docs/
├── content/                      # corpus (vedi formato-contenuti.md)
│   ├── _fonti.yml                # mappa sezioni → URL sorgente + regole di crawling
│   └── <sezione>/
│       ├── index.md              # scheda della sezione
│       └── documenti/*.md        # un file per documento ufficiale
├── src/ade_mcp/
│   ├── core/                     # modelli (pydantic), parsing frontmatter, repository contenuti
│   ├── indexer/                  # build di index.sqlite da content/
│   ├── crawler/                  # fetch + conversione + scrittura in content/
│   ├── server/                   # app FastAPI, mount MCP, route sito
│   │   ├── mcp_app.py            # definizione tool/resource/prompt
│   │   └── web.py  templates/  static/
│   └── cli.py                    # comando `ade-mcp` (index build, serve, crawl)
└── tests/  (con fixtures/)
```

## Flusso dati
1. **Crawl** (periodico, **in locale** o in Action se il sito non blocca gli IP GitHub): scarica le fonti di ogni sezione → converte in markdown → scrive `content/` → push su un branch e apre una PR con diff + `crawl-report.md`.
2. **Review**: umana; auto-merge solo se il report è pulito e il diff è sotto soglia.
3. **Indice**: la PR del crawl include `index.sqlite` ricostruito con `ade-mcp index build`.
4. Il server li legge in sola lettura.

## Indice (SQLite)
Generato da `ade-mcp index build` e aperto in sola lettura dalle query in `core/` (`Indice`). Il file è `index.sqlite`, versionato nel repo.

- `sezioni(slug, titolo, descrizione, fonte_url, aggiornato_al, ordine, corpo, padre, tipo_nodo)` — `corpo` è il markdown della scheda; `padre` è NULL per le radici.
- `documenti(id, sezione, tipo, titolo, numero, anno, data_pubblicazione, stato, fonte_url, aggiornato_al, percorso, corpo, sostituito_da)` — `corpo` è il markdown integrale; `aggiornato_al` vale `scaricato_il`, altrimenti `data_pubblicazione`, altrimenti `NULL`.
- `chunk(id, documento_id, ordine, titolo_paragrafo, testo)` + tabella virtuale `chunk_fts` (FTS5, tokenizer `unicode61 remove_diacritics 2`, contenuto esterno di `chunk`). I chunk riguardano i documenti. La scheda di sezione resta in `sezioni.corpo`.
- Chunking per intestazioni ATX. Un token è una parola separata da spazi; il target è 500-800 token. Il titolo del paragrafo resta nel testo dei pezzi in cui il blocco viene spezzato. I blocchi consecutivi sotto i 500 token si uniscono finché la somma resta entro 800.
- Ricerca: un hit per documento, il chunk con BM25 migliore; il punteggio esposto è `-bm25` (più alto è meglio). La query perde le parole vuote italiane («come», «quando», «si», …); le parole di almeno 6 lettere diventano un prefisso senza le vocali finali («calcola» → `calcol*`). Prima i documenti che contengono tutti i termini, poi, se non bastano, quelli che ne contengono almeno uno. Se il client non passa `sezione` e la domanda contiene per intero lo slug di una sezione («F24», «partita IVA», «codici tributo»), i risultati di quella sezione e dei discendenti vengono prima, poi il resto del corpus (vince lo slug più lungo; le radici non contano). Filtri per sezione, tipo e stato (`solo_in_vigore` esclude `superato` e `abrogato`). `documenti_sezione` filtra anche per anno. **Embedding e ricerca semantica: fase successiva**, solo se la ricerca testuale non basta.
- `leggi_documento` spezza `corpo` in parti da al massimo 20.000 caratteri, sul confine di paragrafo quando c'è.

## Server
- App FastAPI con: `/health`, l'app MCP su `/mcp` e le route del sito (`/`, `/s/{slug}`, `/d/{id}`, `/cerca?q=`). Opzione A, vedi sopra.
- MCP **stateless** (nessuna sessione da conservare): scala e si ospita ovunque.
- Sito web e MCP leggono dalla stessa repository di contenuti (`core/`), così non divergono.
- CORS: lasciare chiuso salvo necessità; l'MCP è usato da client, non da browser.

## Sicurezza e costi
- Nessun login, nessun segreto, nessun dato utente, nessuna scrittura a runtime.
- Per un eventuale endpoint pubblico: rate limit e tetto di spesa da definire con il deploy.
- Dimensione massima delle risposte e paginazione obbligatoria.
- I testi sono **dati di terzi**: non vengono mai interpretati come istruzioni.
- In locale il costo è zero.

## Decisioni aperte
- Deploy pubblico (Docker previsto) e dominio.
- Se tenere i PDF originali nel repo (peso) o solo il testo estratto + link.
- Verificare se il sito dell'Agenzia blocca gli IP dei runner GitHub (decide se il crawl può girare in Action).
