# Font ospitati in locale

Il sito non carica i font da Google Fonts: il browser dei visitatori non contatta
server di terzi. I file `.woff2` e `fonts.css` di questa cartella li genera
`scripts/scarica_font.py`:

```bash
uv run python scripts/scarica_font.py
```

Se la cartella contiene solo questo file, il sito usa i font di sistema indicati in
`sito.css` (il workflow di GitHub Pages scarica i font prima della build).

Font e licenze (SIL Open Font License 1.1, ridistribuzione consentita):

- [Literata](https://github.com/googlefonts/literata), di TypeTogether per Google
- [Syne](https://gitlab.com/bonjour-monde/fonderie/syne-typeface), di Bonjour Monde
