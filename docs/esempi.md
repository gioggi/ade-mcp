# Esempi d'uso

Come collegare ade-mcp a un'AI e cosa succede quando le fai una domanda fiscale.

## 1. Avvia il server

```bash
uv sync
uv run ade-mcp serve        # MCP su http://127.0.0.1:8000/mcp
```

## 2. Collega il server alla tua AI

| Client | Come |
|---|---|
| Claude Code | `claude mcp add --transport http --scope user ade http://127.0.0.1:8000/mcp` |
| Claude Desktop (server locale) | in `claude_desktop_config.json`: `{"mcpServers": {"ade": {"command": "npx", "args": ["-y", "mcp-remote", "http://127.0.0.1:8000/mcp"]}}}` |
| Cursor | Impostazioni MCP → nuovo server HTTP → `http://127.0.0.1:8000/mcp` |
| LangGraph / LangChain | `langchain-mcp-adapters`, vedi [examples/langgraph_agent.py](../examples/langgraph_agent.py) e il chatbot IVA in [examples/consulente_iva](../examples/consulente_iva/README.md) |
| Qualsiasi client MCP | trasporto Streamable HTTP, nessuna autenticazione, server stateless |

Una volta collegato, il client riceve dal server:

- le **istruzioni**: cosa copre il server, quali sezioni ci sono e il percorso consigliato (`cerca` → `leggi_sezione` → `leggi_documento`), più l'obbligo di citare la fonte;
- i **tool** con le descrizioni in italiano, che dicono al modello *quando* usarli.

È questo che porta il modello a usare l'MCP invece di rispondere a memoria. Alcuni framework (LangGraph incluso) non passano le istruzioni del server al modello: in quel caso ripetile nel prompt di sistema, come fa l'esempio LangGraph.

## 3. Cosa succede con una domanda: «Come vengono gestiti gli F24 in Italia?»

Le chiamate e le risposte qui sotto sono reali: le produce [examples/client_mcp.py](../examples/client_mcp.py) contro l'indice del repository (risposte accorciate). Un modello collegato fa di solito la stessa sequenza.

**Passo 1: il modello cerca con le parole della domanda.**

```text
>>> cerca({"query": "Come vengono gestiti gli F24 in Italia?", "limite": 5})
  - [f24] Modello di pagamento unificato F24
  - [f24] provvedimento ADE n. 75075 del 19.6.2013
  - [f24] Provv. modifica specifiche tecniche F24 (15.11.2010)
  - [f24] provvedimento 381176 16.12.20
  - [codici-tributo] Codici da utilizzare per il versamento con il modello F24
```

La domanda nomina «F24», che è una sezione: la ricerca restituisce prima i documenti della sezione `f24` e delle sue sottosezioni, poi il resto. Ogni risultato ha `fonte.url_ufficiale` e uno snippet del passaggio trovato.

**Passo 2: legge la scheda della sezione per avere il quadro.**

```text
>>> leggi_sezione({"slug": "f24", "includi_elenco_documenti": false})
  Versamenti modello F24: 3823 caratteri
  Sottosezioni: ravvedimento-operoso, codici-tributo
```

La scheda riassume l'argomento e rimanda ai documenti ufficiali (`agenzia://f24/documenti/...`).

**Passo 3: legge il documento ufficiale più pertinente.**

```text
>>> leggi_documento({"id": "scheda-cosa-f24"})
  Modello di versamento F24 - Che cos'è (parte 1/1)
  Il modello F24 è utilizzato da tutti i contribuenti, titolari e non titolari
  di partita Iva, per il versamento di tributi, contributi e premi.
  È definito "unificato" perché permette di effettuare con un'unica operazione
  il pagamento delle somme dovute, compensando il versamento con eventuali crediti.
  ...
  Fonte: https://www.agenziaentrate.gov.it/portale/schede/pagamenti/f24/cosa-f24
```

I documenti lunghi (per esempio le istruzioni del 730) arrivano a parti di massimo ~20.000 caratteri: il modello chiede `parte=2`, `parte=3` e così via.

**Passo 4: il modello risponde citando le fonti.** Un esempio di risposta costruita solo da quei documenti:

> Il modello F24 è il modello «unificato» con cui tutti i contribuenti, con o senza partita IVA, versano tributi, contributi e premi: imposte sui redditi, IVA, IRAP, tributi locali come IMU e TARI, contributi INPS e altro. Permette di pagare in un'unica operazione e di compensare con eventuali crediti.
> Chi ha la partita IVA deve pagare in via telematica, anche tramite un intermediario (professionista, CAF, associazione di categoria). Si paga con F24 web o F24 online dell'Agenzia, con l'home banking di banche, Poste e altri prestatori convenzionati (non se ci sono crediti in compensazione) o tramite intermediari.
> Fonti: [Che cos'è](https://www.agenziaentrate.gov.it/portale/schede/pagamenti/f24/cosa-f24), [Come effettuare i versamenti](https://www.agenziaentrate.gov.it/portale/schede/pagamenti/f24/come-effettuare-versamenti-f24). Informazione non ufficiale; verificare sul sito dell'Agenzia.

Per rifare la prova:

```bash
uv run ade-mcp serve
```

```bash
uv run python examples/client_mcp.py
```

## 4. Altre domande e i tool che usa il modello

| Domanda | Chiamate tipiche |
|---|---|
| Entro quando si versa l'IVA trimestrale? | `cerca("scadenze versamento iva trimestrale")` → prima la scheda *IVA periodica: come e quando si versa* (sezione `versamenti-iva`) |
| Come si apre la partita IVA da libero professionista? | `cerca("apertura partita iva professionista")` → `leggi_sezione("partita-iva")` → `leggi_documento("scheda-apertura-partita-iva-arti-e-professioni")` |
| Come si compila il quadro LM del forfettario? | `cerca("quadro LM forfetario", sezione="redditi-persone-fisiche")` → `leggi_documento("istruzioni-redditi-pf-2026-fascicolo-3", parte=N)` |
| Che spese mediche posso detrarre nel 730? | `cerca("spese sanitarie detrazione", sezione="modello-730")` → istruzioni 730 |
| Ho pagato 1.000 € di IVA con 21 giorni di ritardo: quanto devo? | `calcola_ravvedimento(imposta="1000", data_scadenza="2026-08-20", data_versamento="2026-09-10")` → sanzione 1,25% = 12,50 €, interessi 0,92 €, totale 1.013,42 €, con i passi del calcolo e la fonte |
| Quali argomenti conosci? | `elenca_sezioni(albero=true)` |

## 5. Chiamata diretta via HTTP

Il server è stateless: si può chiamare un tool con una sola richiesta JSON-RPC, utile per i test.

```bash
curl -s http://127.0.0.1:8000/mcp \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -d '{"jsonrpc":"2.0","id":1,"method":"tools/call","params":{"name":"cerca","arguments":{"query":"scadenze iva trimestrale","limite":2}}}'
```

La risposta contiene `result.structuredContent` con `risultati`, ognuno con `fonte.url_ufficiale`, e `avvertenza`.
