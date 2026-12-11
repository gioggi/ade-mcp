# Formato dei contenuti (`content/`)

## Struttura
```
content/
├── _fonti.yml
└── <slug-sezione>/
    ├── index.md                 # scheda della sezione
    ├── documenti/<id>.md        # un file per documento ufficiale
    └── dati/*.json              # tabelle di riferimento / parametri di calcolo
```
`slug` in minuscolo, ASCII, trattini (es. `f24`, `documentazione`, `calcolo-ravvedimento-operoso`).

Le cartelle restano **piatte**; l'albero si rappresenta con `padre` nel frontmatter.

La sezione **finta** `f24-demo` (marcata DEMO, usata solo dai test) sta in `tests/fixtures/f24-demo/`, fuori da `content/`: non finisce nell'indice né nel server. Non è documentazione fiscale.

## Albero (navigazione MCP)

Due radici di prodotto:

```text
documentazione
└── f24
    ├── ravvedimento-operoso
    └── codici-tributo
calcoli
└── calcolo-ravvedimento-operoso
```

- **documentazione**: testi ufficiali scaricati (e schede scritte a mano).
- **calcoli**: strumenti input→output curati, ciascuno legato a documenti in documentazione. Non si crawla.

## `index.md`: scheda della sezione
```yaml
---
slug: f24
titolo: Modello F24
descrizione: Il modello per versare imposte, contributi e altre somme.
fonte_url: https://www.agenziaentrate.gov.it/...   # pagina ufficiale della sezione
aggiornato_al: 2026-11-17
ordine: 10
generato: false            # false = scritto/rivisto a mano, il crawler NON lo sovrascrive
revisione: 2026-11-17      # data dell'ultima revisione umana
padre: documentazione      # null o assente = radice
tipo_nodo: sezione         # sezione (default) | calcolo
---
```

Per un nodo **calcolo**:
```yaml
---
slug: calcolo-ravvedimento-operoso
titolo: Calcolo ravvedimento
descrizione: Sanzione e interessi per omesso/tardivo versamento.
fonte_url: https://www.agenziaentrate.gov.it/.../come-regolarizzare-versimpo
aggiornato_al: 2026-11-30
ordine: 10
generato: false
revisione: 2026-11-30
padre: calcoli
tipo_nodo: calcolo
documentazione_collegata: ravvedimento-operoso
documenti_fonte:
  - id: scheda-come-regolarizzare-versimpo
    hash_sync: sha256:…    # fonte_hash del documento al momento dell'allineamento
stato_calcolo: ok          # ok | da_rivedere
---
```

Se il crawler aggiorna un documento in `documenti_fonte` e l'hash non coincide più, il calcolo va in `da_rivedere` e il tool MCP rifiuta finché non si riallineano `dati/` + `hash_sync`.

Corpo (markdown) per le schede di documentazione, struttura consigliata:
1. **Cos'è** (2-4 frasi, linguaggio semplice)
2. **A chi serve**
3. **Come funziona** (passi, canali di presentazione)
4. **Scadenze e regole principali**
5. **Errori comuni e casi particolari**
6. **Dove approfondire** (figli, documenti, eventuali calcoli collegati)

Regola: **ogni affermazione deve poter essere ricondotta a una fonte ufficiale** presente tra i documenti o linkata.

## `documenti/<id>.md`: documento ufficiale
```yaml
---
id: circolare-2024-12
sezione: f24
tipo: circolare            # guida | faq | istruzioni | modello | circolare | risoluzione | interpello | provvedimento | scheda
titolo: "…"
numero: "12/E"
anno: 2024
data_pubblicazione: 2024-05-31
fonte_url: https://www.agenziaentrate.gov.it/...
fonte_hash: sha256:…       # hash del contenuto sorgente, per rilevare modifiche
scaricato_il: 2026-11-17
stato: in_vigore           # in_vigore | superato | abrogato | sconosciuto
sostituito_da: null        # id di un altro documento
argomenti: [compensazione, crediti]
sezioni_collegate: [dichiarazione-redditi]
generato: true             # true = prodotto dal crawler
---
```
Corpo: testo integrale in markdown, intestazioni preservate (servono per il chunking).

### Regole sugli `id`
- Prassi/atti: `{tipo}-{anno}-{numero}` (numero normalizzato, senza `/E`; es. `risoluzione-2023-45`).
- Guide, FAQ, istruzioni, modelli: `{tipo}-{slug-titolo}` (es. `guida-compilazione-f24`), con anno se esistono più versioni (`istruzioni-730-2026`).
- Un documento appartiene a **una sezione principale**; le altre vanno in `sezioni_collegate`.

Il crawler, quando crea un documento, non inventa i pezzi che mancano:

- Pagine HTML del portale: `{tipo}-{ultimo-segmento-dell-url}`, segmento reso slug senza accenti. Esempio: `scheda-cosa-f24`, `faq-risposte-alle-domande-piu-frequenti-f24`.
- PDF che non sono provvedimenti: `{tipo}-{slug-del-nome-file}`. Negli URL Liferay il nome è il segmento che finisce in `.pdf`, anche se dopo c'è un uuid. Se lo slug inizia già col tipo, non si ripete.
- Provvedimenti (PDF, oppure pagine il cui percorso contiene `/-/provvedimento-`): prima il nome del file, poi lo slug dell'URL, poi il titolo. Valgono una data scritta per esteso, `gg.mm.aaaa`, `gg_mm_aaaa`, `ggmmaaaa` e, nel nome del file, `gg.mm.aa`. Il numero è `n.` / `numero` oppure, nel nome del file, un gruppo di 5-8 cifre che non è una data. Se numero e data sono entrambi certi: `provvedimento-{anno}-{numero}`. Se solo la data è certa: `provvedimento-{aaaa-mm-gg}`. Una citazione nel corpo non sostituisce il nome del file. Se non basta, si guardano i primi 800 caratteri del testo e, se ancora non è certo, il file non si scrive e il report dice «id non determinabile».

## Stato e ciclo di vita
- Documenti superati **non si cancellano**: `stato: superato` + `sostituito_da`. Il server li mostra solo se richiesto (`solo_in_vigore=False`). Lo stesso vale per `abrogato`; `sconosciuto` invece è sempre visibile.
- La marcatura `superato`/`abrogato` è **manuale o proposta dal crawler e confermata in PR**: mai automatica e silenziosa.

## `dati/*.json`
Tabelle di riferimento o parametri di un calcolo, con `fonte_url` e (per i calcoli) allineamento ai `documenti_fonte`. Esempio: percentuali sanzione e tassi legali del ravvedimento. Nei `tassi_legali` del ravvedimento ogni fascia ha `dal`/`al` (inclusi); `al: null` indica un tasso in vigore senza termine, come lo riporta la scheda ufficiale («dal 01/01/2026»). Quando la scheda pubblica un nuovo tasso cambia `fonte_hash` e il calcolo va in `da_rivedere`. Gli interessi maturano dal giorno dopo la scadenza al giorno del versamento incluso, ciascun giorno al tasso in vigore quel giorno. Le `fasce_sanzione_percentuale` riportano in `percentuale` il valore della tabella ufficiale, arrotondato a due decimali; dove il valore esatto ha più decimali (es. 25%/8 = 3,125%, in tabella 3,12%) il campo `esatta` lo dà come frazione in punti percentuali (`"25/8"`). Il calcolo usa sempre il valore esatto e arrotonda al centesimo solo gli importi finali. Schema in `src/ade_mcp/core/schemas/` quando serve.

## Chi scrive cosa
| File | Chi lo produce | Può sovrascriverlo il crawler? |
|---|---|---|
| `documenti/*.md` con `generato: true` | crawler | sì (con PR) |
| `index.md` con `generato: false` | umano / AI con revisione | **no** (salvo aggiornare `stato_calcolo` se un pin è fuori sync) |
| `dati/*.json` | umano o script dedicato | solo script dedicato |

## Validazione
Script `ade-mcp content validate` (e CI) controlla i punti sotto. **Una PR che rompe la validazione non si fonde.**

Campi obbligatori della scheda: `slug`, `titolo`, `descrizione`, `fonte_url`, `aggiornato_al`, `ordine`, `generato`, `revisione`. Lo `slug` coincide con il nome della cartella. `padre`, se presente, deve esistere e non formare cicli. `tipo_nodo: calcolo` richiede `documentazione_collegata`, `documenti_fonte` e `stato_calcolo`.

Campi obbligatori del documento: `id`, `sezione`, `tipo`, `titolo`, `fonte_url`, `stato`, `generato`. Gli altri campi del formato sono facoltativi (`null` o assenti): non vanno inventati. `id` coincide con il nome del file (`documenti/<id>.md`) ed è univoco in tutto `content/`. `fonte_hash`, se presente, è `sha256:` più 64 cifre esadecimali minuscole.

- `sezione` punta a una sezione presente e coincide con la cartella del file. `sezioni_collegate`, se valorizzate, devono esistere.
- `sostituito_da`, se valorizzato, è l'`id` di un altro documento. `stato: superato` lo richiede. Un documento non può sostituire sé stesso.
- `fonte_url` è un URL `http` o `https`.
- I link interni sono solo link markdown inline nel corpo (le immagini `![...](...)` non si controllano):
  - relativi, risolti dal file, e devono puntare a un file dentro `content/` (l'eventuale `#ancora` non si verifica);
  - `agenzia://sezioni`, `agenzia://{slug}`, `agenzia://{slug}/documenti/{id}`.
  Gli URL `http(s)` e `mailto:` non si verificano.
- `content/_fonti.yml` non è una sezione. In una sezione sono ammessi solo `index.md`, `documenti/` e `dati/` (`dati/` non è ancora validato schema-wide).
- Se `stato_calcolo: ok` ma un `hash_sync` non coincide con `fonte_hash` del documento, la validazione fallisce (bisogna aggiornare il pin o mettere `da_rivedere`).
