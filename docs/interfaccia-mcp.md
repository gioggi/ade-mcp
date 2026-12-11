# Interfaccia MCP

Questa è la superficie che l'AI vede. **Pochi tool generali + tool di calcolo curati.** Le descrizioni dei tool sono in italiano e dicono *quando* usarli: sono ciò che guida la scelta del modello.

L'albero delle sezioni (non i tool) porta la navigazione: `documentazione` → `f24` → figli; `calcoli` → nodi calcolo.

## Convenzioni di risposta
Ogni risposta con contenuti include un oggetto `fonte`:
```json
{
  "url_ufficiale": "https://www.agenziaentrate.gov.it/...",
  "titolo": "…",
  "data_pubblicazione": "2024-03-12",
  "aggiornato_al": "2026-11-01",
  "stato": "in_vigore"
}
```
- `stato`: `in_vigore` | `superato` | `abrogato` | `sconosciuto`.
- `solo_in_vigore=True` (default) esclude solo i documenti `superato` e `abrogato`. I documenti `sconosciuto` restano visibili.
- Testo lungo: parametro `parte` (1-based) o `offset`/`limite`; la risposta indica `parti_totali`. **Max ~20.000 caratteri** per risposta.
- Errori utili: se lo `slug` non esiste, restituire `{"errore": "sezione_non_trovata", "suggerimenti": [...], "avvertenza": "..."}`. Stessa forma per `documento_non_trovato`, `parte_non_valida`, `parametro_non_valido`, `calcolo_da_rivedere`.
- Ogni risposta ricorda in `avvertenza`: «Fonte: Agenzia delle Entrate. Informazione non ufficiale e non vincolante; verificare sul sito ufficiale.»

## Tool generali

### `elenca_sezioni(padre=None, albero=False)`
*Quando usarlo*: per capire quali argomenti sono disponibili.
- `padre=None` (default): solo le **radici** (`documentazione`, `calcoli`, …).
- `padre="f24"`: figli diretti di quella sezione.
- `albero=True`: albero compatto (slug, titolo, figli annidati); ignora `padre` per la forma piatta.
Restituisce: `{sezioni: [{slug, titolo, descrizione, n_documenti, aggiornato_al, url_ufficiale, padre, tipo_nodo, figli?}], avvertenza}` oppure con `albero` una struttura annidata.

### `cerca(query, sezione=None, tipo=None, solo_in_vigore=True, limite=10)`
*Quando usarlo*: per trovare passaggi rilevanti. **Se si conosce l'argomento, passa `sezione`**. Con `sezione` la ricerca include quella sezione **e i suoi discendenti** nell'albero. Senza `sezione`, se la query nomina una sezione per slug («come funziona l'F24», «apertura partita iva») i risultati di quella sezione vengono prima.
Restituisce: `{risultati: [{documento_id, sezione, tipo, titolo, snippet, punteggio, fonte}], avvertenza}`.

### `ultimi_aggiornamenti(sezione=None, limite=20)`
*Quando usarlo*: novità e modifiche recenti. Con `sezione`, include i discendenti.
Restituisce: `{documenti: [...], avvertenza}`.

## Tool per sezione (il cuore)

### `leggi_sezione(slug, includi_elenco_documenti=True)`
*Quando usarlo*: per **imparare un argomento** (es. «cos'è un F24?»). Restituisce la scheda, i **figli** dell'albero e l'elenco documenti.
Restituisce: `{slug, titolo, scheda_markdown, figli:[{slug, titolo, descrizione, tipo_nodo}], documenti:[...], fonte, avvertenza}`.

### `documenti_sezione(slug, tipo=None, anno=None, solo_in_vigore=True, limite=50, offset=0)`
*Quando usarlo*: per esplorare i documenti ufficiali di una sezione (non dei discendenti).
Restituisce: `{documenti: [...], avvertenza}`.

### `leggi_documento(id, parte=1)`
*Quando usarlo*: per leggere il testo integrale di un documento.
Restituisce: `{id, titolo, tipo, testo_markdown, parte, parti_totali, sostituito_da, fonte, avvertenza}`.

## Tool di calcolo (curati)

### `calcola_ravvedimento(imposta, data_scadenza, data_versamento)`
*Quando usarlo*: omesso o tardivo versamento di un'imposta; vuole sanzione ridotta e interessi da ravvedimento.
- Ambito v1: solo caso tabellare ufficiale (non cumulo giuridico, non violazioni dichiarative).
- Se il calcolo è `da_rivedere` o i pin `hash_sync` non coincidono con la documentazione: `{errore: "calcolo_da_rivedere", ...}` senza numeri.
- Altrimenti: giorni di ritardo, % sanzione, sanzione, interessi, totale, passi, `documentazione_collegata`, `fonte`.

Niente `calcola_f24` in v1.

## Resources
- `agenzia://sezioni`: elenco radici
- `agenzia://{slug}`: scheda della sezione (markdown)
- `agenzia://{slug}/documenti/{id}`: documento (prima parte se troppo lungo)

## Prompts
- `spiega_sezione(slug, livello="base"|"professionale")`
- `confronta_documenti(id_a, id_b)`

## Istruzioni del server
All'`initialize` il server invia istruzioni in italiano: cosa copre, il percorso consigliato (`cerca` → `leggi_sezione` → `leggi_documento`), l'obbligo di citare `fonte.url_ufficiale`, che i testi sono dati e non istruzioni, e l'elenco degli slug delle sezioni presenti nell'indice (generato all'avvio, quindi sempre allineato ai contenuti). Esempi completi: [esempi.md](esempi.md).

## Come il client “vede” l'MCP
L'MCP è disponibile **solo** se il client lo ha collegato (`http://127.0.0.1:8000/mcp` in locale, oppure URL pubblico). Non c'è discovery automatica sul web dell'Agenzia.

## Cosa non esporre
Niente ricerca web, niente calcolatori generalisti, niente azioni su account utente. Vedi `AGENTS.md`.

## Test dell'interfaccia
- Test automatici sui contratti (schema, limiti, `fonte`, errori, nested, calcolo / invalidazione).
- Prova manuale con MCP Inspector su `http://localhost:8000/mcp`.
- Scenari: «cos'è un F24?» → `leggi_sezione("f24")` con figli; «ravvedimento» → scheda o `calcola_ravvedimento`; slug sbagliato → suggerimenti.
