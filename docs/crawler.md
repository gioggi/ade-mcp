# Crawler

Il crawler **non fa parte del server**. Gira **in locale** (o in CI se consentito) e produce file in `content/` sotto le sezioni di **documentazione**. Il ramo `calcoli` non si crawla.

Comando: `ade-mcp crawl [--sezione f24] [--dry-run] [--content DIR] [--cache DIR] [--report FILE]`.

## Fonti: allowlist + hub

Tu elenchi in `content/_fonti.yml` **esattamente** gli URL da scaricare (`fonti`). Gli hub si leggono solo per **segnalare** link nuovi non in allowlist.

```yaml
sezioni:
  f24:
    titolo: Modello F24
    pagina_sezione: <URL>
    selettore_contenuto: "div.journal-content-article"
    selettore_titolo: "h1.underline-blue, h1.underline"
    fonti:
      - url: <URL pagina o PDF>
        tipo_default: scheda
      - url: <URL>
        tipo_default: provvedimento
        link_esterni: riferimento   # link esterni → solo report riferimenti
    hub:
      - url: <URL elenco / menu>
        pattern: "^https://www\\.agenziaentrate\\.gov\\.it/portale/schede/pagamenti/f24/"
    escludi:
      - "^https://.../vordrucke-f24"
```

- **`fonti`**: unici URL che il crawler può scrivere in `documenti/`. Campi facoltativi per fonte:
  - `id`: id esplicito del documento (slug). Serve quando l'ultimo segmento dell'URL si ripete tra
    sezioni (`che-cos-cittadini`, `come-e-quando-si-versa`) o quando il nome del PDF non dice nulla.
  - `titolo`: titolo esplicito; prevale su quello letto dal documento (utile per i PDF).
- **`hub`**: fetch della pagina; ogni link che matcha `pattern` e **non** è in `fonti` (né in `escludi`) → voce `Nuovi trovati` nel report. **Non** si scaricano.
- Niente `segui_link` / profondità come motore di download.

> Stato (2026-12-31): sezioni F24, ravvedimento, codici tributo, 730, Redditi PF, precompilata, detrazioni e deduzioni, 8/5/2 per mille, controlli sulle dichiarazioni, versamento imposte, ISA, versamenti IVA, LIPE, dichiarazione IVA, fatturazione elettronica, partita IVA, regime forfetario, ristrutturazioni, riqualificazione energetica, bonus mobili, agevolazioni disabilità. Vedi [mappa-sito.md](mappa-sito.md). `robots.txt` risponde 403. Non inventare URL.

## Pipeline
1. **Fetch** delle sole `fonti`: `httpx`, cache, ETag/Last-Modified, ≤1 req/s, User-Agent identificabile. Parametro `t` Liferay rimosso.
2. **robots.txt**: come prima; se illeggibile, solo dentro allowlist/hub dichiarati.
3. **Parse** HTML/PDF → markdown (stesse regole di selettori e id di prima; vedi storico in [formato-contenuti.md](formato-contenuti.md)).
   - PDF: pymupdf4llm pagina per pagina. Ogni pagina si confronta con il testo semplice di pymupdf (`get_text()`): se manca più del 20% delle parole (pagine con riquadri e tabelle disegnate), si rifà con `table_strategy="lines"` e, se non basta, con `ignore_graphics=True`; vince l'estrazione che perde meno. I link con schemi non web (`javascript:`) si tolgono, il testo resta.
4. **Hash**: per i PDF i byte scaricati; per le pagine HTML il testo estratto (titolo + corpo), perché l'HTML del portale cambia a ogni richiesta (`Liferay.authToken`, parametri `t=`). Se invariato rispetto a `fonte_hash`, non riscrivere.
5. **Scrittura** solo `generato: true`. `index.md` e `generato: false` non si toccano (salvo aggiornare `stato_calcolo` sui nodi calcolo dipendenti).
6. **Hub**: solo segnalazione `nuovi_trovati`.
7. **Calcoli**: se un documento modificato/nuovo è in `documenti_fonte` di un calcolo, quel calcolo passa a `stato_calcolo: da_rivedere` (anche in dry-run solo nel report) e compare in «Calcoli da rivedere».
8. **Report**: nuovi, modificati, invariati, da rivedere, nuovi trovati, calcoli da rivedere, errori, saltati, assenti, sospetti, riferimenti, robots. `Esito: ok` oppure `da rivedere`.

## Dove gira
- **In locale**: `uv run ade-mcp crawl [--sezione SLUG]`.
- **In GitHub Actions** (`.github/workflows/crawl.yml`): ogni lunedì e a mano (con sezione opzionale). Non parte sui push su `main`: dopo una modifica a `content/_fonti.yml` o al crawler va lanciato a mano. Se la sonda al portale non risponde 200 (IP dei runner bloccati) il job fallisce con un messaggio: in quel caso il crawl si fa in locale. Altrimenti crawl → `content validate` → `index build` → PR sul branch `crawl/automatico` con il report come descrizione.
- Mai push diretto su `main` per contenuti fiscali: si passa sempre da una PR rivista.
- Serve l'opzione «Allow GitHub Actions to create and approve pull requests» (Settings > Actions > General).
- **Issue automatiche** (etichetta `crawl`): il workflow apre una issue quando la sonda fallisce («Crawl: portale non raggiungibile dai runner GitHub»), quando il crawl riesce ma la PR non viene creata, di solito per l'opzione qui sopra disattivata («Crawl: contenuti aggiornati ma PR non creata»), quando un altro passo fallisce («Crawl: esecuzione fallita») o quando il report ha esito `da rivedere` («Crawl: documenti da rivedere a mano», con i soli blocchi da rivedere e il link alla PR). Se una issue aperta con lo stesso titolo esiste già, aggiunge un commento invece di aprirne un'altra. Script: `.github/scripts/segnala-issue.sh`.

## Rivedere il report
Cosa fare per ogni blocco del report (e della issue «documenti da rivedere a mano»):

| Blocco | Cosa significa | Cosa fare |
|---|---|---|
| Da rivedere | Il documento è cambiato ma non è stato sovrascritto (`generato: false` o corpo diverso oltre il 70%) | Confronta con la pagina ufficiale; se il nuovo testo è corretto, rimetti `generato: true` o cancella il file e rilancia il crawl |
| Nuovi trovati | Un hub linka una pagina fuori allowlist | Se è utile, aggiungila a `fonti` in `_fonti.yml`; altrimenti aggiungi un pattern a `escludi` |
| Calcoli da rivedere | È cambiato un documento da cui dipende un calcolo | Controlla parametri e regole in `dati/`, poi aggiorna `hash_sync` e `stato_calcolo: ok` (vedi [formato-contenuti.md](formato-contenuti.md)) |
| Errori | Download o estrazione falliti | Apri l'URL: se è stato spostato, aggiorna `_fonti.yml` |
| Sospetti superato | Il testo dice che il documento è stato sostituito | Verifica e, se confermato, imposta `stato: superato` e `sostituito_da` |

## Verifica contro il portale
`scripts/verifica_contenuti.py` riscarica i documenti (≤1 richiesta ogni 1,5 s) e li estrae con metodi diversi dal crawler (`html.parser` per l'HTML, `get_text()` e hash dei byte per i PDF), poi scrive una tabella di copertura delle parole. Non tocca `content/`.

```bash
uv run python scripts/verifica_contenuti.py --da main --report verifica-report.md   # documenti cambiati
uv run python scripts/verifica_contenuti.py --tutti                                 # tutto il corpus
```
Da guardare a mano: copertura sotto il 97% circa, «HASH DIVERSO» (PDF aggiornato: rilanciare il crawl), HTTP diverso da 200 (URL spostato).

## Test
Fixture in `tests/fixtures/`; **nessuna rete** nei test ordinari.
