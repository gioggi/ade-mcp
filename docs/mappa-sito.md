# Mappa del sito dell'Agenzia (Step 0)

Ricognizione del 2026-11-29. Esito per ogni URL: **200** = visitato, *link* = letto come link in una pagina visitata ma non aperto. Le pagine del menu «Informazioni» e le due FAQ sono state tutte visitate (curl, 1 richiesta ogni 2 s).

## Accesso al sito
- Le pagine del portale rispondono 200 sia a un fetch automatico sia a `curl` con User-Agent `ade-mcp-crawler/...`. Nessun captcha, HTML renderizzato lato server (no JS obbligatorio).
- **`/robots.txt` risponde 403** ("Access Denied", pagina di errore Akamai `errors.edgesuite.net`), anche con User-Agent identificabile. Il crawler usa la politica prudente descritta in [legale-e-fonti.md](legale-e-fonti.md).
- Sitemap: non verificabile (sarebbe indicata nel robots.txt).
- CMS: **Liferay** (classi `portlet-*`, `journal-content-article`, URL `/portale/documents/20143/...`).

## Struttura HTML (verificata su `cosa-f24`)
- Titolo: `h1.underline-blue` (es. «Modello di versamento F24 - Che cos'è»). Altri due `h1` sono di navigazione (`visually-hidden`, `sidebar-title`).
- Corpo, pagine scheda (verificato su tutte e 7 le pagine «Informazioni»): il **primo** `div.journal-content-article`. Il secondo contiene «Link correlati» seguito dal footer.
- Corpo, pagine FAQ: il blocco 0 è solo il titolo, poi c'è un `div.journal-content-article` per ogni FAQ (accordion) e talvolta un ultimo blocco «Link correlati». Regola comune: concatenare i blocchi e scartare quello che inizia con «Link correlati».
- Data: la riga «Ultimo aggiornamento: 30 ottobre 2026» c'è **solo su alcune pagine** (cosa-f24 sì, le altre schede no). Le FAQ F24 hanno la data nel titolo («Faq del 31 luglio 2026 – …»).
- `main#contenuto-principale` **non** contiene il testo: compare 3 volte in fondo alla pagina. Non usarlo come selettore.

## Albero alto del portale (da `/portale/home`, 200)
Usare `/portale/home` per navigare; `/portale/` è una landing senza menu.
- Per utente: Cittadini (`/portale/cittadini`), Imprese, Professionisti, Intermediari, Enti e PA. Sottoargomenti comuni: Agevolazioni, Dichiarazioni, Pagamenti (e rimborsi), Fabbricati e terreni, Accertamenti e regolarizzazioni, Istanze, Comunicazioni, Registrazione contratti/atti.
- Schede informative e servizi: `/portale/schede` → per tema (es. `/portale/schede/pagamenti`). **È questo l'albero da rispecchiare con le sezioni** (`/portale/schede/<tema>/<sezione>`).
- Normativa e prassi: `/portale/normativa-e-prassi/{provvedimenti,circolari,risoluzioni,risposte-agli-interpelli}`.
- Strumenti: `/portale/strumenti/{software-di-compilazione,modelli,codici-attivita-e-tributo}`.

## Sezione F24
Radice: https://www.agenziaentrate.gov.it/portale/schede/pagamenti/f24 (200). Breadcrumb: Home > Schede informative e servizi > Pagamenti > Versamenti modello F24. Il corpo è una frase; i contenuti sono nel menu laterale «Menu della sezione F24».

Prefisso: `https://www.agenziaentrate.gov.it/portale`

### Informazioni
| Pagina | URL | Esito | Tipo |
|---|---|---|---|
| Che cos'è | `/schede/pagamenti/f24/cosa-f24` | 200 | scheda |
| Come effettuare i versamenti | `/schede/pagamenti/f24/come-effettuare-versamenti-f24` | 200 | scheda |
| Compilazione nei casi più frequenti | `/schede/pagamenti/f24/casi-frequenti-f24` | 200 | guida |
| Gli errori da evitare | `/schede/pagamenti/f24/gli-errori-da-evitare-f24` | 200 | guida |
| Avvertenze per un corretto versamento telematico | `/schede/pagamenti/f24/avvertenze-per-un-corretto-versamento-telematico` | 200 | guida |
| Elenco banche convenzionate | `/schede/pagamenti/f24/elenco-banche-convenzionate-f24` | 200 | scheda |
| FAQ F24 | `/risposte-alle-domande-pi%C3%B9-frequenti-f24` | 200 | faq |
| FAQ F24/770 | `/risposta-alle-domande-pi%C3%B9-frequenti-modello-f24/770` | 200 | faq |
| Compilazione e invio via web | `/schede/pagamenti/f24/compilazione-invio-f24-via-web` | 200 | scheda |
| Modelli e istruzioni | `/schede/pagamenti/f24/modello-e-istruzioni-f24` | 200 | modello |
| Normativa e prassi | `/schede/pagamenti/f24/np-f24` | 200 | elenco |

### Servizi (proposta: fuori v1, salvo le specifiche tecniche)
Software di compilazione (`sw-compilazione-f24`), Software F24 da 770 (`/software-f24-da-modello-770-2025`), Software di controllo (`proccontr-f24`, `proccontr-f24-banche-poste-agenti-riscossione`), Specifiche tecniche (`specifiche-tecniche-f24-ordinario`, `/f24/770-anno-2026-`, `/specifiche-tecniche-f24/770-anno-2025-`). Tutti *link*.

Varianti in lingua: tedesco (`.../vordrucke-f24`), sloveno (`.../obrazec-f24`). Fuori v1.

Correlato, per il tool `codice_tributo` dopo la v1: hub «Codici per i versamenti e codici attività» `/web/guest/strumenti/codici-attivita-e-tributo` (200) → pagina F24 `/strumenti/codici-attivita-e-tributo/f24-codici-tributo-per-i-versamenti` (*link*).

### Documenti trovati
**Modelli e istruzioni** (PDF in `/portale/documents/20143/...`): Modello F24 Ordinario; Avvertenze per la compilazione; Informativa privacy F24 (2019).

**Normativa** (link esterni a `def.finanze.it`, da riportare come riferimenti, non da scaricare): art. 1 c. 95 L. 213/2023; art. 11 DL 66/2014; art. 37 c. 49-bis DL 223/2006; art. 17 D.Lgs. 241/1997; art. 3 D.Lgs. 33/2025 (Testo unico versamenti e riscossione, dal 1° gennaio 2027).

**Provvedimenti** (16, quasi tutti PDF): 31/01/2025 art. 16 (pagina HTML), 26/07/2024, 16/12/2020, 28/08/2018, 09/07/2018, 26/06/2018, 20/04/2017, 17/03/2016, 20/11/2014, 19/06/2013, 12/04/2012 (×2), 24/02/2012, 10/05/2012, 15/11/2010, 23/10/2007.

Gli URL completi stanno nella pagina `np-f24`, da cui il crawler li ricava. Non li copio qui per non duplicare la fonte.

### Osservazioni per formato e crawler
- Molti provvedimenti **non hanno un numero** nel titolo dell'elenco, solo la data. L'id `provvedimento-{anno}-{numero}` richiede il numero (es. 75075 del 19/06/2013, 381176 del 16/12/2020), che va letto dal PDF. Se manca, l'id di riserva è `provvedimento-{aaaa-mm-gg}`. La regola è in [formato-contenuti.md](formato-contenuti.md).
- Le pagine «scheda» della sezione (cosa-f24, come-effettuare…) sono documenti ufficiali a sé: tipo `scheda`, id `scheda-{slug-url}`.
- Contenuto delle pagine: «Elenco banche convenzionate» è solo due link a elenchi (per ABI e per denominazione), quindi poco utile come documento. «Come effettuare i versamenti» e «Gli errori da evitare» linkano PDF propri da seguire. Le FAQ F24/770 sono 8, le FAQ F24 sono 3 blocchi datati (31/07, 23/06, 29/04/2026).
- L'elenco `np-f24` mescola norme esterne e provvedimenti. Il crawler deve distinguerli per dominio.

## Sezione Ravvedimento
Ricognizione del 2026-11-30. Radice: https://www.agenziaentrate.gov.it/portale/web/guest/schede/accertamenti/ravvedimento-operoso (200). Breadcrumb: Home > Schede informative e servizi > Accertamenti e regolarizzazioni > Ravvedimento. Come per F24, il corpo è una frase e i contenuti sono nel menu laterale «Menu della sezione Ravvedimento». Selettori uguali a F24, verificati con il crawl.

| Pagina | URL (prefisso `/portale`) | Tipo |
|---|---|---|
| Che cos'è | `/schede/accertamenti/ravvedimento-operoso/schedai_ravvedimentooperoso` | scheda |
| Chi può utilizzare il ravvedimento e quando | `/schede/accertamenti/ravvedimento-operoso/chi-e-quando` | scheda |
| Come regolarizzare (riduzioni, tabelle, formula interessi) | `/schede/accertamenti/ravvedimento-operoso/come-regolarizzare-versimpo` | scheda |
| Come fare i versamenti | `/schede/accertamenti/ravvedimento-operoso/come-fare-versamenti` | scheda |
| Normativa e prassi | `/schede/accertamenti/ravvedimento-operoso/np-ravvedimento-operoso` | elenco |
| Foglio di calcolo (Excel, fuori dal percorso) | `/foglio-di-calcolo` | fuori v1 |

«Normativa e prassi» linka circolari e risoluzioni in PDF. La pagina non segue i link: un solo `tipo_default` li marcherebbe tutti come provvedimenti. In `_fonti.yml` ogni PDF è un seed con il tipo del titolo (risoluzione 38/E, risoluzione 9/E «F24 atti privati», risoluzione 67/E, circolari 42/E, 23/E e 27/E). L'id è quello del nome file.

## Codici tributo F24
Ricognizione del 2026-11-30. Non è una scheda sotto F24: sul portale sta in Strumenti. Radice visitata (200): https://www.agenziaentrate.gov.it/portale/strumenti/codici-attivita-e-tributo/f24-codici-tributo-per-i-versamenti — titolo «F24 - Codici per i versamenti».

Le tabelle erariali, degli elementi identificativi, dei controlli 36bis/36ter e di accise/monopoli sono file xlsx. Il crawler non li legge. Il testo delle celle è in `content/codici-tributo/documenti/` con `generato: false`. Le copie ordinate per descrizione non si scaricano: sono lo stesso elenco. I PDF (F24 EP, tributi locali, codici AAMS) li scarica il crawler. L'elenco risoluzioni 2026 è la pagina HTML, senza i singoli PDF.

## Dichiarazione dei redditi, IVA e partita IVA
Ricognizione del 2026-12-03. Le pagine dei modelli annuali hanno l'anno nell'URL
(`/portale/730-2026/...`, `/portale/modello-redditi-persone-fisiche-2026/...`, `/portale/iva-2026/...`):
gli hub in `_fonti.yml` segnalano la versione dell'anno dopo (pattern `730-20\d\d` ecc.) quando appare.
Gli ultimi segmenti si ripetono tra sezioni (`che-cos-cittadini`, `come-e-quando-si-versa`): per questo
le fonti hanno un `id` esplicito. Selettori uguali a F24.

| Sezione | Radice (prefisso `/portale`) | Contenuti scaricati |
|---|---|---|
| modello-730 | `/730-2026-cittadini` | che cos'è, chi può presentarlo, quando e come, modello e istruzioni, istruzioni PDF (175 pp.), FAQ, normativa |
| redditi-persone-fisiche | `/modello-redditi-persone-fisiche-2026-cittadini` | che cos'è, quando e come, come pagare, istruzioni fascicoli 1-3 (202, 66, 139 pp.), FAQ, normativa |
| dichiarazione-precompilata | `/schede/dichiarazioni/dichiarazione-precompilata` | che cos'è, precompilata 2026, accesso, normativa |
| versamento-imposte-redditi | `/schede/pagamenti/imposte-sui-redditi` | saldo e acconti Irpef/Ires |
| isa | `/schede/dichiarazioni/isa-2020` | che cos'è, normativa e prassi |
| versamenti-iva | `/schede/pagamenti/f24ivap10`, `/f24-acconto-iva-f24ivaacc`, `/f24-iva-annuale` | IVA periodica, acconto (5 pagine), saldo annuale |
| liquidazioni-periodiche-iva | `/schede/comunicazioni/liquidazioni-periodiche-iva` | che cos'è, trasmissione, FAQ, modello e istruzioni PDF, normativa |
| dichiarazione-iva | `/iva-2026-professionisti` | che cos'è, esonerati, istruzioni PDF (84 pp.), normativa |
| fatturazione-elettronica | `/schede/comunicazioni/fatture-e-corrispettivi` | che cos'è, 12 pagine di FAQ per categoria, normativa, guida PDF |
| partita-iva | `/schede/istanze/aa9_11-apertura-variazione-chiusura-pf` | che cos'è, apertura (anche online), variazione e chiusura, chiusura d'ufficio, VIES, istruzioni AA9/12, normativa |

Non scaricati di proposito (in `escludi`): moduli in bianco, software di compilazione e controllo,
specifiche tecniche, allegati 730 (bolla, busta, privacy). La scheda dedicata al regime forfetario
esiste (vedi sotto): nel 2026-12-03 non era stata trovata.

## Detrazioni, agevolazioni e forfetario
Ricognizione del 2026-12-31. Gli hub del 730 non segnalavano pagine nuove: i contenuti utili al 730 stanno
fuori dal suo percorso, nelle schede «Agevolazioni» (`/portale/schede/agevolazioni`) e nelle guide
«L'Agenzia informa» (`/portale/web/guest/agenzia/agenzia-comunica/prodotti-editoriali/guide-fiscali/agenzia-informa`).
Le guide hanno una versione HTML su più pagine e un PDF unico: si scarica il PDF. Selettori uguali a F24.

| Sezione | Radice (prefisso `/portale`) | Contenuti scaricati |
|---|---|---|
| detrazioni-e-deduzioni | `/tutte-le-agevolazioni-della-dichiarazione-2026` | guida «Tutte le agevolazioni della dichiarazione 2026», un PDF per capitolo (14); guida spese sanitarie PDF |
| scelte-8-5-2-per-mille | `/scelte-dell-8-5-e-2-per-mille-irpef-2026-cittadini` | che cos'è, 8 per mille, tabelle e schede, normativa |
| controlli-dichiarazioni | `/comunicazioni-sui-controlli-delle-dichiarazioni` | guida PDF (gennaio 2025) |
| dichiarazione-precompilata | (come sopra) | in più la guida PDF «La dichiarazione precompilata 2026» |
| regime-forfetario | `/regime-forfetario-le-regole-2020-` | che cos'è, accesso, semplificazioni, fuoriuscita, normativa |
| ristrutturazioni-edilizie | `/schede/agevolazioni/detrristredil36` | che cos'è, lavori, a chi spetta, come e quando, normativa, guida PDF febbraio 2026 |
| riqualificazione-energetica | `/schede/agevolazioni/detrazione-riqualificazione-energetica-55-2016` | che cos'è, come ottenerla, a chi spetta, interventi, normativa |
| bonus-mobili | `/bonus-mobili` | che cos'è, normativa, guida PDF |
| agevolazioni-disabilita | `/schede/agevolazioni/agevdisab` | che cos'è, guida PDF febbraio 2026 |

Esclusi: piattaforme e software per cessione del credito e sconto in fattura, la versione per la stampa
della guida disabilità (duplicato), l'infografica `bonus-elettrodomestici-gen-2026` (immagine PNG).
Alcuni PDF delle guide contengono link `javascript:`: il crawler li toglie e lascia il testo.

Candidati non ancora aggiunti: rimborsi (`/schede/rimborsi`: accredito su conto corrente, contribuente
deceduto), Certificazione Unica (`/certificazione-unica-2026/che-cos-professionisti`), guide «L'acquisto
della casa» e «Locazioni brevi», superbonus (`/superbonus-110-`: lunga lista di circolari e provvedimenti).
