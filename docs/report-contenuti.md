# Report contenuti (31 dicembre 2026)

Stato del corpus dopo l'estensione a dichiarazione dei redditi, IVA e partita IVA (3 dicembre) e a detrazioni, agevolazioni e regime forfetario (31 dicembre): cosa c'è, come è stato verificato, cosa manca e cosa resta da fare a mano.

## Sezioni coperte

| Sezione | Padre | Documenti | Cosa contiene |
|---|---|---:|---|
| `f24` | documentazione | 30 | schede F24, modalità di pagamento, provvedimenti e risoluzioni |
| `codici-tributo` | f24 | 18 | risoluzioni istitutive dei codici tributo |
| `ravvedimento-operoso` | f24 | 12 | scheda, circolari, tassi legali |
| `dichiarazione-redditi` | documentazione | 0 | nodo di navigazione |
| `modello-730` | dichiarazione-redditi | 7 | schede 730, istruzioni 730/2026 (PDF), FAQ, normativa |
| `detrazioni-e-deduzioni` | dichiarazione-redditi | 15 | guida «Tutte le agevolazioni della dichiarazione 2026» (14 capitoli PDF, quadro E), guida spese sanitarie |
| `redditi-persone-fisiche` | dichiarazione-redditi | 9 | schede, istruzioni fascicoli 1, 2 e 3 (quadri RE, LM, RS, RX, ecc.), FAQ |
| `dichiarazione-precompilata` | dichiarazione-redditi | 5 | che cos'è, accesso, novità 2026, normativa, guida 2026 (PDF) |
| `versamento-imposte-redditi` | dichiarazione-redditi | 1 | scheda ufficiale su saldo, acconti e versamento delle imposte sui redditi |
| `isa` | dichiarazione-redditi | 2 | indici sintetici di affidabilità |
| `scelte-8-5-2-per-mille` | dichiarazione-redditi | 4 | scelte 8, 5 e 2 per mille 2026, anche per gli esonerati |
| `controlli-dichiarazioni` | dichiarazione-redditi | 1 | guida sui controlli automatici e formali, sanzioni ridotte, rate |
| `agevolazioni` | documentazione | 0 | nodo di navigazione |
| `ristrutturazioni-edilizie` | agevolazioni | 6 | schede, normativa, guida febbraio 2026 (PDF) |
| `riqualificazione-energetica` | agevolazioni | 5 | ecobonus: schede e normativa |
| `bonus-mobili` | agevolazioni | 3 | scheda, normativa, guida (PDF) |
| `agevolazioni-disabilita` | agevolazioni | 2 | scheda, guida febbraio 2026 (PDF) |
| `iva` | documentazione | 0 | nodo di navigazione |
| `versamenti-iva` | iva | 9 | IVA periodica (mensile/trimestrale), acconto (5 schede), saldo annuale |
| `liquidazioni-periodiche-iva` | iva | 5 | comunicazione LIPE, istruzioni del modello |
| `dichiarazione-iva` | iva | 4 | dichiarazione annuale, istruzioni IVA 2026 (PDF) |
| `fatturazione-elettronica` | iva | 15 | scheda, guida, 12 categorie di FAQ ufficiali |
| `partita-iva` | documentazione | 8 | apertura (anche arti e professioni), variazione, chiusura, operazioni intracomunitarie, istruzioni AA9/12, normativa |
| `regime-forfetario` | partita-iva | 5 | requisiti, accesso, semplificazioni, fuoriuscita, normativa |
| `calcolo-ravvedimento-operoso` | calcoli | dati | calcolo pinnato alla scheda ufficiale |

Totale: 27 sezioni, 166 documenti, 1997 chunk nell'indice. Le URL esatte sono in `content/_fonti.yml`.

Percorso tipico per uno sviluppatore con partita IVA: `partita-iva` (apertura, regime) → `fatturazione-elettronica` → `versamenti-iva` e `liquidazioni-periodiche-iva` (trimestrali) → `dichiarazione-iva` → `redditi-persone-fisiche` (quadri RE/LM e RX) → `versamento-imposte-redditi` (saldo e acconti con F24).

## Come sono stati verificati i contenuti

- **Fonte unica**: ogni documento in `content/*/documenti/` è prodotto dal crawler da un URL in allowlist, con `fonte_url`, `fonte_hash` e `scaricato_il` nel frontmatter. Nessun testo fiscale è scritto a mano.
- **Confronto indipendente** con il portale (script separato dal crawler, pagina scaricata di nuovo ed estratta con un altro parser): 120 documenti su 120 confrontati, copertura mediana delle parole 99,5%. Le parole mancanti erano solo nei box «Link correlati» e nel CSS degli SVG, esclusi di proposito.
- **PDF**: hash dei byte identico a quello scaricato di nuovo.
- **Verifica del 31 dicembre** (`scripts/verifica_contenuti.py --da main`): 43 documenti nuovi o modificati, copertura mediana 100%, tutti i PDF con hash uguale. L'unico sotto il 97% (94,4%, normativa della precompilata) perde solo il banner «Your Europe», scartato di proposito.
- **Pagine PDF perse**: la misura pagina per pagina ha mostrato che pymupdf4llm scartava il testo delle pagine con riquadri e tabelle disegnate (es. tabella 10 dei Paesi esteri nelle istruzioni 730, pagina 151; tabella delle professioni sanitarie nella guida sulle spese sanitarie; pagine 130-132 del fascicolo 3 Redditi PF). Il crawler ora rifà quelle pagine (vedi [crawler.md](crawler.md)). Riestratti dai byte già scaricati, stesso hash: i 20 PDF nuovi e `istruzioni-730-2026`, `istruzioni-redditi-pf-2026-fascicolo-3`, `istruzioni-lipe`, `provvedimento-2013-75075`, `provvedimento-2012-05-11`; dopo la correzione nessuna pagina perde più del 10% delle parole. Da riestrarre quando arriva il suo aggiornamento: `guida-la-fattura-elettronica` (pagine 25 e 37), cambiata sul portale.
- **Stabilità**: un secondo crawl (dry-run) subito dopo dà 0 documenti modificati, quindi una PR del crawler in CI indica un cambiamento reale del portale.
- **Schede di sezione** (`index.md`, `generato: false`): riassunti di navigazione che rimandano ai documenti; il crawler non le sovrascrive.
- **Test end-to-end** sull'endpoint HTTP `/mcp`: `elenca_sezioni`, `cerca`, `leggi_sezione`, `leggi_documento` (paginato, sotto i 20.000 caratteri) e `calcola_ravvedimento`.

## Cosa manca o è stato escluso

- **Tabelle PDF**: nelle pagine rifatte con `table_strategy="lines"` le celle unite compaiono ripetute in ogni colonna (si legge, ma è ridondante).
- **Candidati non ancora aggiunti**: rimborsi, Certificazione Unica, guide su acquisto casa e locazioni brevi, superbonus (vedi [mappa-sito.md](mappa-sito.md)).
- **Concordato preventivo biennale**: non incluso.
- **Addizionali regionali e comunali**: le tabelle di aliquote sono sul sito del Dipartimento Finanze, fuori allowlist.
- **Modelli in bianco** (PDF dei moduli da compilare): esclusi, contengono campi e non istruzioni.
- **Tabelle .xlsx**: non lette (il crawler gestisce solo HTML e PDF).
- **Provvedimenti F24 segnalati dall'hub**: 4 link della pagina F24 restano in «nuovi trovati» nel report del crawler; vanno valutati e aggiunti o esclusi in `_fonti.yml`.
- **Calcoli**: c'è solo il ravvedimento. Altri calcoli (acconti IRPEF, acconto IVA) andrebbero aggiunti come calcoli curati pinnati alle relative schede.

## Cosa devi fare tu

Ogni punto è da tracciare nelle [issue](https://github.com/gioggi/ade-mcp/issues). Da qui in avanti il workflow `Crawl` apre da solo una issue con l'etichetta `crawl` quando qualcosa non va.


1. **Abilita le PR dalle Actions**: Settings → Actions → General → Workflow permissions → «Allow GitHub Actions to create and approve pull requests». Senza questo il workflow `Crawl` fallisce all'ultimo passo.
2. **Lancia il workflow una volta a mano** (Actions → Crawl → Run workflow). Il primo passo sonda il portale: se risponde con un codice diverso da 200, il portale blocca gli IP dei runner GitHub. In quel caso esegui il crawl in locale (`uv run ade-mcp crawl`) e apri la PR a mano, oppure usa un runner self-hosted.
3. **Rivedi le PR `crawl/automatico`**: il corpo della PR è il report del crawler. Se un documento pinnato da un calcolo cambia, il calcolo passa a `da_rivedere` e va riallineato (vedi `docs/crawler.md`).
4. **Deploy pubblico**: da definire. Per ora il server si usa solo in locale (vedi README).
5. **Decidi su `index.sqlite`** (19 MB, versionato): tenerlo nel repo semplifica il deploy; in alternativa generarlo nella build Docker.

Se il crawl da CI non è possibile e vuoi che aggiunga contenuti senza accesso al portale, scarica le pagine indicate (HTML salvato o PDF) e passamele: le trasformo nel formato di `content/` con le stesse regole.

## Punti aperti nel codice

- `calcola_ravvedimento` rilegge e rivalida i parametri a ogni chiamata: corretto ma migliorabile con una cache all'avvio (il server è read-only, i file non cambiano a runtime).
- I parametri `limite` dei tool non hanno un massimo esplicito; il limite dei ~20.000 caratteri per risposta resta rispettato, ma conviene aggiungere un tetto.
