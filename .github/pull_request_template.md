## Cosa cambia

<!-- Una o due frasi. Collega la issue: "Chiude #123". -->

## Tipo

- [ ] Contenuti (fonti, schede, stato dei documenti)
- [ ] Codice (server, crawler, indice)
- [ ] Documentazione
- [ ] CI / deploy

## Controlli

- [ ] `uv run ruff check . && uv run ruff format --check .`
- [ ] `uv run mypy src`
- [ ] `uv run pytest`
- [ ] `uv run ade-mcp content validate`
- [ ] Documentazione in `docs/` aggiornata se cambia un comportamento
- [ ] Per i contenuti: ogni testo viene da un URL ufficiale (niente testo fiscale scritto a mano)
- [ ] Per l'interfaccia MCP: provata con MCP Inspector
