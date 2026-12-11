# Aspetti legali e fonti

> Non è consulenza legale.

## Verifica (chiusa il 2026-12-10)
- **robots.txt**: `https://www.agenziaentrate.gov.it/robots.txt` risponde 403 (Akamai) e il portale non pubblica regole per i crawler. Si adotta la politica prudente: solo gli URL in `content/_fonti.yml`, ≤1 richiesta/s, User-Agent con l'URL del repo, nessuna area riservata. Il crawler legge comunque `robots.txt` e ne rispetterebbe le regole se un giorno venisse pubblicato.
- **Riuso dei contenuti**: il portale non ha note legali su riuso o licenze (la pagina «Privacy e note legali» contiene solo l'informativa GDPR/cookie). Il progetto si basa su:
  - art. 5 della legge 633/1941: i testi degli atti ufficiali delle amministrazioni pubbliche (circolari, risoluzioni, provvedimenti, istruzioni) non sono protetti dal diritto d'autore;
  - art. 52, comma 2, del CAD (D.Lgs. 82/2005): dati e documenti pubblicati da una PA senza licenza esplicita si intendono rilasciati come dati aperti.
- **Esito**: i documenti in `content/` si considerano verificati e ripubblicabili nel repo pubblico, con le regole qui sotto. Se l'Agenzia chiede di rimuovere qualcosa, si rimuove.

## Principi adottati
- **Attribuzione sempre**: ogni documento riporta `fonte_url`, titolo, date.
- **Nessuna alterazione del significato**: il markdown è una conversione del testo ufficiale, non una riscrittura. Le schede (`index.md`) sono sintesi dichiarate come tali.
- **Nessuna pretesa di ufficialità**: il sito e il README dicono che non è un servizio dell'Agenzia.
- **Rimozione su richiesta**: il README indica un contatto e l'impegno a rimuovere contenuti su segnalazione.

## Disclaimer (da mostrare su sito e README)
> Questo progetto è indipendente e non è affiliato all'Agenzia delle Entrate. Le informazioni sono tratte da documenti pubblici dell'Agenzia, riportati con indicazione della fonte, e potrebbero non essere aggiornate. Non costituiscono consulenza fiscale: verificare sempre sul sito ufficiale o con un professionista abilitato.

## Licenze
- Codice: MIT (file `LICENSE`).
- Schede scritte da noi (`index.md` con `generato: false`): licenza da decidere (es. CC BY 4.0).
- Contenuti ripubblicati: titolarità dell'Agenzia, riusati secondo la verifica sopra; non coperti dalla licenza MIT.

## Privacy
Il server non raccoglie dati personali. Log minimi (niente IP in chiaro a lungo termine) se si usa un hosting che li produce.
