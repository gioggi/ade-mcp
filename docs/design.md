# Design del sito

Fonte di verità per l'aspetto del sito FastAPI/Jinja2 (`src/ade_mcp/server/templates/`, `static/sito.css`).
Se codice e questo documento divergono, **fermati e chiedi**.

## Direzione

**Archivio fresco** — strumento open source indipendente, leggibile, serio senza imitare il portale AdE.

- Non ufficiale: non copiare blu/logo/layout dell'Agenzia.
- Prima la marca `ade-mcp`, poi il contenuto.
- Documenti lunghi: tipografia da lettura, fonte ufficiale sempre visibile.
- Interfaccia minima: poche pagine, niente dashboard.

## Palette

| Token | Valore | Uso |
|-------|--------|-----|
| `--inchiostro` | `#14181f` | testo principale |
| `--inchiostro-morbido` | `#4a5360` | meta, aiuti |
| `--carta` | `#eef1f4` | base (slate fresca, **non** crema) |
| `--carta-alta` | `#f7f9fb` | input, barra |
| `--riga` | `#c5ced8` | separatori |
| `--accento` | `#1a6b52` | link, CTA, focus |
| `--accento-scuro` | `#0f4a38` | hover |
| `--accento-tenue` | `#d7ebe3` | evidenziazioni soft |
| `--avviso-*` | slate freddo | disclaimer (non terracotta) |
| `--errore` | `#9b2c2c` | errori |

Atmosfera: gradienti radiali freddi (azzurro/verde tenue) su `--carta`, non fondo piatto monocolore.

## Tipografia

| Ruolo | Font | Note |
|-------|------|------|
| Display / UI | **Syne** | marca, H1–H3, nav, titoli elenco |
| Corpo documenti | **Literata** | solo `.testo` (markdown schede/documenti) |
| Fallback | Avenir Next / Segoe UI / Georgia | se i webfont non caricano |

I webfont sono **ospitati in locale** (`static/fonts/`, generati da `scripts/scarica_font.py`): niente richieste a Google Fonts dal browser dei visitatori (GDPR). Se la cartella non ha `fonts.css`, `base.html` non li carica e valgono i fallback.

Vietati come scelta primaria: Inter, Roboto, Arial, system-ui da soli, stack “crema + Palatino/Georgia + terracotta”.

## Layout

- Home: un solo blocco hero (marca grande, una riga di supporto, un gruppo CTA), poi elenco sezioni. Niente card, badge flottanti, stat strip.
- Pagine contenuto (`/s/`, `/d/`, `/cerca`, `/installa`): colonna stretta (`.stretto`, ~42rem) per la lettura.
- Liste: bordi inferiori, non card con ombra/radius.
- Fonte ufficiale: blocco `.fonte` (bordo sinistro accento), sempre sopra il corpo.
- CTA: `.pulsante` / `.pulsante-secondario` (raggio contenuto `0.35rem`, non pill).

## Moti

Al massimo 2–3 moti intenzionali, tutti rispettano `prefers-reduced-motion`:

1. Entrata soft di `main` / hero / voci elenco.
2. Transizione colore su link e pulsanti.
3. Sticky header con blur leggero (non è animazione continua).

Niente glow, ombre a più livelli, parallax.

## Accessibilità

- `lang="it"`, skip link «Vai al contenuto».
- Focus visibile (`:focus-visible`) con outline accento.
- Contrasto testo/sfondo adeguato; disclaimer sempre in chiaro sopra il contenuto.
- Target touch comodi su nav e CTA.

## Cosa non fare

- Dark mode di default.
- Viola / gradient indigo-purple.
- Crema calda + serif display + accento terracotta (cliché AI).
- Layout “broadsheet” (righe hairline, colonne dense da giornale, radius zero ovunque).
- Card decorative, chip, emoji nell’UI.
- Imitare il sito ufficiale AdE.
- Aggiungere pagine o widget fuori dalle route già definite (`/`, `/s/`, `/d/`, `/cerca`, `/installa`).

## Sito statico

`ade-mcp sito build` rende gli stessi template in HTML per GitHub Pages (`src/ade_mcp/server/statico.py`). I template costruiscono i link solo con `url(nome, **parametri)`, mai con `request`: così funzionano in entrambi i siti. Nel sito statico `statico` è vero e `/cerca/` è l'elenco di tutti i documenti con un filtro sul titolo (`static/filtro.js`), perché la ricerca a testo pieno richiede il server.

## File toccati tipicamente

- `src/ade_mcp/server/static/sito.css` — token e componenti
- `src/ade_mcp/server/templates/*.html` — struttura semantica
- Questo documento — se cambia la direzione visuale
