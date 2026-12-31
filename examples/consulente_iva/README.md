# Assistente IVA in locale con LangGraph

Un chatbot da terminale che calcola l'IVA e cita i documenti dell'Agenzia delle Entrate.
Con Ollama gira tutto sul tuo computer. È un esempio didattico, **non consulenza fiscale**.

## Avvio

Servono [uv](https://docs.astral.sh/uv/) e [Ollama](https://ollama.com/).

Scarica un modello che supporta i tool (una volta sola):

```bash
ollama pull qwen3:8b
```

Terminale 1, server MCP:

```bash
uv run ade-mcp serve
```

Terminale 2, chatbot:

```bash
uv run examples/consulente_iva/consulente.py
```

Alla prima esecuzione uv installa LangGraph in un ambiente separato, letto dall'intestazione dello
script. Non aggiungere quei pacchetti a `pyproject.toml`: `langchain-mcp-adapters` vuole `mcp<2`, il
server usa `mcp` 2.x. I due programmi si parlano via HTTP, quindi le versioni diverse non contano.

Per usare Claude invece di un modello locale, con `ANTHROPIC_API_KEY` impostata (domande e importi
vengono inviati al fornitore del modello):

```bash
MODELLO=anthropic:claude-sonnet-5-6 uv run examples/consulente_iva/consulente.py
```

## Come funziona

```text
START ──▶ modello ──(chiede un tool)──▶ tools
             ▲  │                         │
             │  └──(ha la risposta)──▶ END │
             └─────────────────────────────┘
```

| Pezzo | Cosa fa |
|---|---|
| Modello (LLM) | capisce la domanda, chiede i dati mancanti, sceglie il tool, spiega |
| ade-mcp | regole, scadenze, fonti ufficiali e calcolo del ravvedimento |
| `calcolo_iva.py` | i conti, in Python con `Decimal` |
| LangGraph | il ciclo modello → tool → modello e la memoria della conversazione |

In `consulente.py` i concetti di LangGraph sono quattro:

- **stato** (`MessagesState`): la lista dei messaggi, che ogni nodo allunga;
- **nodi**: `modello` chiama l'LLM, `tools` esegue i tool richiesti;
- **archi**: `tools_condition` decide se eseguire un tool o finire;
- **checkpointer** (`InMemorySaver`): ricorda la conversazione per `thread_id`, finché il programma è aperto.

## Cosa calcola

- `calcola_iva`: aggiunge o scorpora l'IVA da un importo.
- `calcola_liquidazione_iva`: IVA vendite − IVA acquisti + debito riportato − crediti, con la
  maggiorazione dell'1% per i trimestrali, la soglia di 100 euro, la scadenza e il codice tributo.

Prova: «Sono trimestrale, primo trimestre 2026: 2.200 € di IVA sulle vendite e 880 € sugli acquisti,
nessun riporto». Il tool dà 1.320 + 13,20 = **1.333,20 €**, codice 6031, entro il 18 maggio 2026
(il 16 è sabato).

## Limiti

- Solo regime ordinario. Fuori: forfettari, quarto trimestre, saldo annuale, calcolo dell'acconto,
  pro rata, IVA per cassa, reverse charge, split payment.
- L'aliquota e la quota detraibile le indica l'utente: il programma non le verifica.
- Le scadenze saltano sabati e domeniche, non le altre festività.
- Le regole sono scritte in `calcolo_iva.py`: se i documenti cambiano vanno riviste a mano. Il
  ravvedimento invece è un calcolo del server, che si blocca da solo se la fonte cambia.
