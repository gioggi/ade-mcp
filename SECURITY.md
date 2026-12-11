# Sicurezza

## Segnalare una vulnerabilità

Non aprire una issue pubblica. Usa la segnalazione privata di GitHub: scheda **Security** del repository → **Report a vulnerability**.

Indica cosa hai trovato, come riprodurlo e l'impatto. Rispondiamo il prima possibile; il progetto è mantenuto da volontari.

## Cosa rientra

- Il server MCP e il sito (`src/ade_mcp/server/`): per esempio letture fuori dall'indice, risposte oltre i limiti, crash con input malevoli.
- Il crawler e i workflow GitHub: per esempio iniezione di comandi tramite contenuti scaricati.
- Contenuti in `content/` che potrebbero spingere un modello a eseguire istruzioni (prompt injection) invece di trattarli come dati.

## Cosa non rientra

- Errori nei contenuti fiscali: apri una issue normale con il modello «Contenuto errato o superato».
- Il sito dell'Agenzia delle Entrate: non è gestito da questo progetto.
