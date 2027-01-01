# ade-mcp: MCP per la documentazione dell'Agenzia delle Entrate

> Progetto open source, non ufficiale. Non è collegato all'Agenzia delle Entrate e **non è consulenza fiscale**.

**Sito:** <https://ade.giovanniesposito.it/>, con i documenti consultabili e le [istruzioni per collegare l'MCP](https://ade.giovanniesposito.it/installa/) a Claude, Cursor, VS Code, Windsurf, Codex, Gemini CLI e altri client. Supporto: [info@giovanniesposito.it](mailto:info@giovanniesposito.it).

## Cos'è
Un server **MCP** (Model Context Protocol) che permette a qualsiasi AI di consultare la documentazione dell'Agenzia delle Entrate **senza passare ogni volta dal sito**, organizzata in un **albero curato**:

```text
documentazione
├── f24                    → codici-tributo, ravvedimento-operoso
├── dichiarazione-redditi  → modello-730, detrazioni-e-deduzioni, redditi-persone-fisiche,
│                            dichiarazione-precompilata, versamento-imposte-redditi, isa,
│                            scelte-8-5-2-per-mille, controlli-dichiarazioni
├── agevolazioni           → ristrutturazioni-edilizie, riqualificazione-energetica, bonus-mobili,
│                            agevolazioni-disabilita
├── iva                    → versamenti-iva, liquidazioni-periodiche-iva, dichiarazione-iva,
│                            fatturazione-elettronica
└── partita-iva            → regime-forfetario
calcoli
└── calcolo-ravvedimento-operoso
```

Ogni documento è una scheda, una guida, una FAQ, un provvedimento o le istruzioni ufficiali in PDF (730, Redditi PF fascicoli 1-3, IVA annuale, AA9/12) e le guide «L'Agenzia informa» (tutte le agevolazioni della dichiarazione 2026, ristrutturazioni, disabilità…), scaricati dal portale e verificati. Stato dei contenuti e cosa manca: [docs/report-contenuti.md](docs/report-contenuti.md).

Chiedi all'AI «cos'è un F24?» o «calcola il ravvedimento su questo omesso versamento»: usa i tool MCP, con fonte e link ufficiale.

## Perché
Gli altri MCP fiscali italiani sono generalisti (ricerca trasversale + calcolatori a pagamento). Qui: **profondità per argomento**, contenuti versionati nel repo, fonti scelte a mano, calcoli solo se legati a una scheda ufficiale e bloccati se quella scheda cambia.

## Cosa NON fa (v1)
- Nessun accesso ad aree riservate (niente SPID/CIE/Entratel, niente Cassetto fiscale).
- Nessun invio di dichiarazioni o pagamenti.
- Niente calcolatori *generalisti*: solo calcoli curati (oggi il ravvedimento per omesso/tardivo versamento), legati alla documentazione scaricata.

## Come funziona (in breve)
```
tu ( _fonti.yml allowlist ) ──crawler──▶ content/ (markdown) ──build──▶ index.sqlite ──▶ serve (/mcp)
                              │                    ▲
                              └── hub: nuovi link ──┘ (solo segnalati)
```
I **calcoli** non si crawla: usano `dati/` + pin `hash_sync` sui documenti. Se il crawler aggiorna un documento pinnato, il calcolo va in `da_rivedere` e il tool rifiuta finché non lo riallinei.

Dettagli: [docs/architettura.md](docs/architettura.md).

## Documentazione
- [docs/esempi.md](docs/esempi.md): collegare l'MCP a Claude, Cursor, LangGraph; esempi di domande e chiamate
- [docs/architettura.md](docs/architettura.md): stack, struttura, deploy
- [docs/interfaccia-mcp.md](docs/interfaccia-mcp.md): tool, resource, prompt
- [docs/formato-contenuti.md](docs/formato-contenuti.md): sezioni nested, calcoli, pin
- [docs/crawler.md](docs/crawler.md): allowlist, hub, invalidazione calcoli
- [docs/mappa-sito.md](docs/mappa-sito.md): mappa del sito AdE
- [docs/report-contenuti.md](docs/report-contenuti.md): contenuti coperti, verifiche, cosa manca e cosa fare
- [docs/legale-e-fonti.md](docs/legale-e-fonti.md): licenze, robots, disclaimer
- [docs/design.md](docs/design.md): palette, tipografia e regole UI del sito
- [docs/roadmap.md](docs/roadmap.md): passi di sviluppo
- [AGENTS.md](AGENTS.md): regole per gli agenti AI

## Uso locale

Per ora il server gira solo sul tuo computer: non c'è un'istanza online.

### 1. Avvia il server

Serve [uv](https://docs.astral.sh/uv/); Python 3.15 lo scarica uv se manca.

```bash
git clone https://github.com/gioggi/ade-mcp.git
cd ade-mcp
uv sync
uv run ade-mcp serve              # sito su http://127.0.0.1:8000, MCP su /mcp
```

`index.sqlite` è già nel repo. Se cambi `content/`, rigeneralo con `uv run ade-mcp index build` e riavvia il server.

Lascia aperto questo terminale: l'AI raggiunge l'MCP solo finché `serve` è in esecuzione. Per controllare che risponda: `curl http://127.0.0.1:8000/health` restituisce `{"stato":"ok"}`.

### 2. Collegalo a Claude Code (CLI)

In un altro terminale:

```bash
claude mcp add --transport http --scope user ade http://127.0.0.1:8000/mcp
claude mcp list                   # deve mostrare: ade: ... - Connected
```

Con `--scope user` il server è disponibile in tutte le cartelle; senza, solo nella cartella in cui lanci il comando.

Poi apri `claude` e fai una domanda, ad esempio «Come si compila un F24 per il ravvedimento operoso?». Il comando `/mcp` dentro Claude Code mostra lo stato del server e i suoi tool; alla prima chiamata Claude chiede il permesso di usarli.

Per scollegarlo: `claude mcp remove ade --scope user`.

### Altri client

Claude Desktop, Cursor, VS Code, Windsurf, Codex CLI, Gemini CLI: la configurazione per ognuno è nella pagina [Installa](https://ade.giovanniesposito.it/installa/) del sito (e su `/installa` del server locale). Tutti puntano a `http://127.0.0.1:8000/mcp`.

Da un agente **LangGraph / LangChain** (pacchetto `langchain-mcp-adapters`):

```python
from langchain.agents import create_agent
from langchain_mcp_adapters.client import MultiServerMCPClient

client = MultiServerMCPClient(
    {"ade": {"url": "http://127.0.0.1:8000/mcp", "transport": "streamable_http"}}
)
tools = await client.get_tools()
agente = create_agent("anthropic:claude-sonnet-5-5", tools, system_prompt=PROMPT_DI_SISTEMA)
```

Esempio completo con il prompt di sistema: [examples/langgraph_agent.py](examples/langgraph_agent.py).

### Esempio: «Come vengono gestiti gli F24 in Italia?»

Collegato l'MCP, il modello non risponde a memoria: chiama `cerca` con la domanda (la ricerca riconosce la sezione `f24` e mette prima i suoi documenti), legge la scheda con `leggi_sezione("f24")` e il documento ufficiale con `leggi_documento("scheda-cosa-f24")`, poi risponde citando `https://www.agenziaentrate.gov.it/portale/schede/pagamenti/f24/cosa-f24`. Le chiamate reali, passo per passo, sono in [docs/esempi.md](docs/esempi.md); per rifarle:

```bash
uv run python examples/client_mcp.py
```

Prova i tool con MCP Inspector:

```bash
npx -y @modelcontextprotocol/inspector
```

**Importante:** l'AI usa questo corpus solo se l'MCP è **collegato** al client. Non c'è discovery automatica: va configurato l'URL nel client.

## Contribuire
Il progetto è aperto a tutti: segnalazioni di contenuti errati, nuove fonti ufficiali, codice. Vedi [CONTRIBUTING.md](CONTRIBUTING.md), il [codice di condotta](CODE_OF_CONDUCT.md) e [SECURITY.md](SECURITY.md). Le cose da fare sono nelle [issue](https://github.com/gioggi/ade-mcp/issues).

## Sviluppo
```bash
uv run ade-mcp content validate
uv run ade-mcp crawl --sezione f24 --dry-run   # allowlist + report hub
uv run ruff check . && uv run ruff format --check .
uv run mypy src
uv run pytest
```

## Sito statico (GitHub Pages)

Il workflow [Pages](.github/workflows/pages.yml) genera a ogni push su `main` una versione statica del sito (le stesse pagine di `serve`, senza la ricerca a testo pieno) e la pubblica su GitHub Pages. Il server MCP non gira lì: il sito spiega come avviarlo in locale. Per provarlo:

```bash
uv run ade-mcp sito build --output _site    # poi: python -m http.server -d _site
```

I font (Literata, Syne) sono ospitati nel sito, non caricati da Google Fonts: li scarica `uv run python scripts/scarica_font.py` in `src/ade_mcp/server/static/fonts/`.

## Supporto
Per domande o problemi scrivi a [info@giovanniesposito.it](mailto:info@giovanniesposito.it). Bug e contenuti errati: [issue](https://github.com/gioggi/ade-mcp/issues).

## Rimozione dei contenuti
Se sei titolare di un contenuto riportato qui e vuoi che venga rimosso o corretto, apri una [issue](https://github.com/gioggi/ade-mcp/issues): lo togliamo appena possibile.

## Licenza
Codice: [MIT](LICENSE). Contenuti in `content/`: © Agenzia delle Entrate, riportati con indicazione della fonte e non coperti dalla licenza MIT; vedi [docs/legale-e-fonti.md](docs/legale-e-fonti.md).
