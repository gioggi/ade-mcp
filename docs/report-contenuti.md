# Report contenuti (3 dicembre 2026)

Stato del corpus dopo l'estensione a dichiarazione dei redditi, IVA e partita IVA: cosa c'è, come è stato verificato, cosa manca e cosa resta da fare a mano.

## Sezioni coperte

| Sezione | Padre | Documenti | Cosa contiene |
|---|---|---:|---|
| `f24` | documentazione | 30 | schede F24, modalità di pagamento, provvedimenti e risoluzioni |
| `codici-tributo` | f24 | 18 | risoluzioni istitutive dei codici tributo |
| `ravvedimento-operoso` | f24 | 12 | scheda, circolari, tassi legali |
| `dichiarazione-redditi` | documentazione | 0 | nodo di navigazione |
| `modello-730` | dichiarazione-redditi | 7 | schede 730, istruzioni 730/2026 (PDF), FAQ, normativa |
| `redditi-persone-fisiche` | dichiarazione-redditi | 9 | schede, istruzioni fascicoli 1, 2 e 3 (quadri RE, LM, RS, RX, ecc.), FAQ |
| `dichiarazione-precompilata` | dichiarazione-redditi | 4 | che cos'è, accesso, novità 2026, normativa |
| `versamento-imposte-redditi` | dichiarazione-redditi | 1 | scheda ufficiale su saldo, acconti e versamento delle imposte sui redditi |
| `isa` | dichiarazione-redditi | 2 | indici sintetici di affidabilità |
| `iva` | documentazione | 0 | nodo di navigazione |
| `versamenti-iva` | iva | 9 | IVA periodica (mensile/trimestrale), acconto (5 schede), saldo annuale |
| `liquidazioni-periodiche-iva` | iva | 5 | comunicazione LIPE, istruzioni del modello |
| `dichiarazione-iva` | iva | 4 | dichiarazione annuale, istruzioni IVA 2026 (PDF) |
| `fatturazione-elettronica` | iva | 15 | scheda, guida, 12 categorie di FAQ ufficiali |
| `partita-iva` | documentazione | 8 | apertura (anche arti e professioni), variazione, chiusura, operazioni intracomunitarie, istruzioni AA9/12, normativa |
| `calcolo-ravvedimento-operoso` | calcoli | dati | calcolo pinnato alla scheda ufficiale |

Totale: 18 sezioni, 124 documenti, 1515 chunk nell'indice. Le URL esatte sono in `content/_fonti.yml`.

Percorso tipico per uno sviluppatore con partita IVA: `partita-iva` (apertura, regime) → `fatturazione-elettronica` → `versamenti-iva` e `liquidazioni-periodiche-iva` (trimestrali) → `dichiarazione-iva` → `redditi-persone-fisiche` (quadri RE/LM e RX) → `versamento-imposte-redditi` (saldo e acconti con F24).

## Come sono stati verificati i contenuti

- **Fonte unica**: ogni documento in `content/*/documenti/` è prodotto dal crawler da un URL in allowlist, con `fonte_url`, `fonte_hash` e `scaricato_il` nel frontmatter. Nessun testo fiscale è scritto a mano.
- **Confronto indipendente** con il portale (script separato dal crawler, pagina scaricata di nuovo ed estratta con un altro parser): 120 documenti su 120 confrontati, copertura mediana delle parole 99,5%. Le parole mancanti erano solo nei box «Link correlati» e nel CSS degli SVG, esclusi di proposito.
- **PDF**: hash dei byte identico a quello scaricato di nuovo.
- **Stabilità**: un secondo crawl (dry-run) subito dopo dà 0 documenti modificati, quindi una PR del crawler in CI indica un cambiamento reale del portale.
- **Schede di sezione** (`index.md`, `generato: false`): riassunti di navigazione che rimandano ai documenti; il crawler non le sovrascrive.
- **Test end-to-end** sull'endpoint HTTP `/mcp`: `elenca_sezioni`, `cerca`, `leggi_sezione`, `leggi_documento` (paginato, sotto i 20.000 caratteri) e `calcola_ravvedimento`.

## Cosa manca o è stato escluso

- **Regime forfetario**: il portale non ha una scheda dedicata stabile; le regole stanno nelle istruzioni del quadro LM (fascicolo 3 di Redditi PF) e nei modelli AA9/12, entrambi presenti. Se trovi una pagina ufficiale dedicata, aggiungila a `partita-iva` in `_fonti.yml`.
- **Concordato preventivo biennale**: non incluso.
- **Addizionali regionali e comunali**: le tabelle di aliquote sono sul sito del Dipartimento Finanze, fuori allowlist.
- **Modelli in bianco** (PDF dei moduli da compilare): esclusi, contengono campi e non istruzioni.
- **Tabelle .xlsx**: non lette (il crawler gestisce solo HTML e PDF).
- **Provvedimenti F24 segnalati dall'hub**: 4 link della pagina F24 restano in «nuovi trovati» nel report del crawler; vanno valutati e aggiunti o esclusi in `_fonti.yml`.
- **Calcoli**: c'è solo il ravvedimento. Altri calcoli (acconti IRPEF, acconto IVA) andrebbero aggiunti come calcoli curati pinnati alle relative schede.

## Cosa devi fare tu

Ogni punto è tracciato in una issue: configurazione ([1](https://github.com/gioggi/ade-mcp/issues/1), [2](https://github.com/gioggi/ade-mcp/issues/2), [3](https://github.com/gioggi/ade-mcp/issues/3), [10](https://github.com/gioggi/ade-mcp/issues/10), [11](https://github.com/gioggi/ade-mcp/issues/11)), revisione manuale ([4](https://github.com/gioggi/ade-mcp/issues/4), [5](https://github.com/gioggi/ade-mcp/issues/5), [6](https://github.com/gioggi/ade-mcp/issues/6)), contenuti mancanti ([7](https://github.com/gioggi/ade-mcp/issues/7), [8](https://github.com/gioggi/ade-mcp/issues/8), [9](https://github.com/gioggi/ade-mcp/issues/9)), decisioni ([12](https://github.com/gioggi/ade-mcp/issues/12), [13](https://github.com/gioggi/ade-mcp/issues/13)). Miglioramenti per chi contribuisce: [14](https://github.com/gioggi/ade-mcp/issues/14), [15](https://github.com/gioggi/ade-mcp/issues/15), [16](https://github.com/gioggi/ade-mcp/issues/16), [17](https://github.com/gioggi/ade-mcp/issues/17). Da qui in avanti il workflow `Crawl` apre da solo una issue con l'etichetta `crawl` quando qualcosa non va.


1. **Abilita le PR dalle Actions**: Settings → Actions → General → Workflow permissions → «Allow GitHub Actions to create and approve pull requests». Senza questo il workflow `Crawl` fallisce all'ultimo passo.
2. **Lancia il workflow una volta a mano** (Actions → Crawl → Run workflow). Il primo passo sonda il portale: se risponde con un codice diverso da 200, il portale blocca gli IP dei runner GitHub. In quel caso esegui il crawl in locale (`uv run ade-mcp crawl`) e apri la PR a mano, oppure usa un runner self-hosted.
3. **Rivedi le PR `crawl/automatico`**: il corpo della PR è il report del crawler. Se un documento pinnato da un calcolo cambia, il calcolo passa a `da_rivedere` e va riallineato (vedi `docs/crawler.md`).
4. **Deploy pubblico**: da definire. Per ora il server si usa solo in locale (vedi README).
5. **Decidi su `index.sqlite`** (19 MB, versionato): tenerlo nel repo semplifica il deploy; in alternativa generarlo nella build Docker.

Se il crawl da CI non è possibile e vuoi che aggiunga contenuti senza accesso al portale, scarica le pagine indicate (HTML salvato o PDF) e passamele: le trasformo nel formato di `content/` con le stesse regole.

## Punti aperti nel codice

- `calcola_ravvedimento` rilegge e rivalida i parametri a ogni chiamata: corretto ma migliorabile con una cache all'avvio (il server è read-only, i file non cambiano a runtime).
- I parametri `limite` dei tool non hanno un massimo esplicito; il limite dei ~20.000 caratteri per risposta resta rispettato, ma conviene aggiungere un tetto.
