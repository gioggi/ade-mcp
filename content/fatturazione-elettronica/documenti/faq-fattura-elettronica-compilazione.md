---
id: faq-fattura-elettronica-compilazione
sezione: fatturazione-elettronica
tipo: faq
titolo: Compilazione della fattura elettronica
fonte_url: https://www.agenziaentrate.gov.it/portale/schede/comunicazioni/fatture-e-corrispettivi/faq-fe/risposte-alle-domande-piu-frequenti-categoria/compilazione-della-fattura-elettronica
fonte_hash: sha256:65c5556175ed0207fd00cedf1c0ec3f5f82b10e63b6d44b6af94421966e150ab
scaricato_il: '2026-12-28'
stato: sconosciuto
generato: true
---

# Compilazione della fattura elettronica

### Come devono essere indicati nella fattura elettronica i rimborsi delle spese sostenute dal professionista per l'esecuzione dell'incarico e addebitate analiticamente al committente?

Ai sensi dell'art.56, comma 2 lettera b) del nuovo [Testo unico delle disposizioni legislative in materia di imposte sui redditi](https://def.finanze.it/DocTribFrontend/decodeurn?urn=urn%3Adoctrib%3A%3ATU%3A2026-06-19%3B117) (articolo 54, comma 2 lettera b) decreto del Presidente della Repubblica 22 dicembre 1986, n. 917), i rimborsi delle spese sostenute dall'esercente arte o professione per l'esecuzione dell'incarico e addebitate analiticamente al committente non concorrono alla formazione del reddito di lavoro autonomo. La risposta dell’Agenzia delle entrate n. 213 del 2026 chiarisce che tale nuova disciplina è applicabile anche ai contribuenti che aderiscono al regime forfetario.

Al fine di tracciare in maniera puntuale i rimborsi di cui al citato art.56, comma 2 lettera b) del nuovo TUIR, il professionista deve riportare gli stessi in apposite righe di dettaglio della fattura elettronica, distinguendoli dai compensi professionali.

Inoltre, per ciascuna riga relativa agli importi dei rimborsi, deve essere compilato il blocco 2.2.1.16 “AltriDatiGestionali”, indicando nel campo 2.2.1.16.1 “TipoDato” il valore convenzionale “RISPAN” atto ad identificare quanto riportato nella riga della fattura come Rimborso Spese Analitico.

Si precisa che con riferimento alle spese di vitto, alloggio, viaggio e trasporto mediante autoservizi pubblici non di linea sostenute nel territorio dello Stato, se il rimborso analitico è avvenuto con mezzi **non** tracciabili, lo stesso concorre alla formazione del reddito imponibile, per cui non dovrà essere identificato come Rimborso Spese Analitiche e perciò nel campo 2.2.1.16.1 “TipoDato” il valore convenzionale “RISPAN” del blocco 2.2.1.16 “AltriDatiGestionali” non deve essere riportato.

Ad esempio, nel caso di una fattura contenente un compenso professionale di 1.000 euro e un rimborso documentato e tracciabile di spese di viaggio di 200 euro, il professionista dovrà:

- indicare il compenso professionale di 1.000 euro in una riga di dettaglio;
- riportare il rimborso delle spese di viaggio di 200 euro in una riga distinta;
- valorizzare, esclusivamente per quest'ultima riga, il campo “TipoDato” del blocco “AltriDatiGestionali” con il valore “RISPAN”.

La codifica “RISPAN” non deve essere utilizzata per le anticipazioni effettuate in nome e per conto del cliente ai sensi dell'articolo 29 del[nuovo](https://www.normattiva.it/uri-res/N2Ls?urn%3Anir%3Astato%3Adecreto.legislativo%3A2026-01-19%3B10%3A1~art29=) Testo Unico IVA (art.15 DPR 633/1972). Si ricorda che tali anticipazioni non sono soggette a IVA, poiché escluse ex art. 15 del DPR 633/72 e perciò deve essere utilizzato il codice natura “N1”.

### Come deve essere compilata la fattura elettronica emessa dalle Associazioni di Promozione Sociale (APS) e dalle Organizzazioni Di Volontariato (ODV) che hanno optato per il regime forfettario di cui all'art. 86 del codice del terzo settore?

Nel caso in cui le APS e le ODV che hanno optato per il regime forfettario per gli enti del Terzo Settore di cui all’art. 86 del Decreto Legislativo n. 117 del 3 luglio 2017, pur essendone esonerati, emettano fattura elettronica perché ad esempio richiesta dal cessionario o committente, nelle more dell’introduzione di un nuovo Regime Fiscale ad hoc, nel tracciato della fattura elettronica è necessario riportare il codice natura N2.2 “non soggette - altri casi” nel campo " Natura", il codice RF19 “Regime forfettario (art.1, c.54-89, L. 190/2014)” nel campo "Regimefiscale" e la dicitura “Operazione effettuata in regime forfettario ai sensi dell'art. 86 del codice del terzo settore” nel campo "Causale".

### Sono obbligato ad inviare le fatture fuori campo Iva?

Per le operazioni fuori campo di applicazione dell’IVA (ad esempio, le operazioni cosiddette "monofase" di cui all’art. 74 del d.P.R. n. 633/72), le disposizioni di legge stabiliscono che l’operatore non è tenuto ad emettere una fattura. Tali disposizioni non sono state modificate con l’introduzione della fatturazione elettronica, pertanto l’operatore non sarà obbligato ad emettere fattura elettronica. Per completezza, tuttavia, si evidenzia che le regole tecniche stabilite dal provvedimento del Direttore dell’Agenzia delle entrate del 24 novembre 2022 consentono di gestire l'emissione e la ricezione via SdI anche di fatture elettroniche "fuori campo IVA" con il formato XML: pertanto, qualora l'operatore decida di emettere una fattura per certificare le predette operazioni, dovrà emetterla elettronicamente via SdI utilizzando il formato XML. In tale ultimo caso, il "codice natura" da utilizzare per rappresentare tali operazioni è “N2.2”.

### In presenza di soggetti che emettono la fattura per conto di altri soggetti come nel caso delle cooperative che la emettono per conto dei propri soci (articolo 34, comma 7, D.P.R. n. 633/72), i soggetti emittenti sono anche destinatari della fattura. Si chiede se il cedente possa ricevere la fattura emessa per suo conto nella sua area riservata e l’acquirente-emittente possa comunicarglielo con modalità estranee allo SdI.

Il SdI consegna la fattura all’indirizzo telematico (PEC o codice destinatario) riportato nella fattura stessa: pertanto, nel caso di fattura emessa dal cessionario/committente per conto del cedente/prestatore, qualora nella fattura elettronica sia riportato l’indirizzo telematico del cedente/prestatore, il SdI consegnerà a tale indirizzo la fattura, salvo il caso in cui il cessionario/committente abbia utilizzato il servizio di registrazione presente nel portale Fatture e Corrispettivi.

### Nel caso in cui un fornitore invia una fattura verso una partita Iva inesistente o cessata il SdI scarta questa fattura?

Nel caso in cui la fattura elettronica riporti un numero di partita IVA ovvero un codice fiscale del Cessionario/Committente inesistente in Anagrafe Tributaria, il SdI scarta la fattura in quanto la stessa non è conforme alle prescrizioni dell’articolo 21 del d.P.R. n. 633/72. Nel caso in cui la partita IVA del Cessionario/Committente sia cessata, il SdI non scarta la fattura e la stessa sarà correttamente emessa ai fini fiscali. Nel caso dell’utilizzo dei TipoDocumento TD16, TD20 e TD29, il SdI scarta la fattura che riporti una partita IVA del Cedente/Prestatore cessata da più di 5 anni. L’Agenzia delle entrate valuterà l’effettuazione di controlli per riscontrare la veridicità dell’operazione.

### Nel caso riceva una fattura per merce mai acquistata, cosa devo fare?

L’introduzione dell’obbligo di fatturazione elettronica non ha introdotto disposizioni riguardanti il "rifiuto" di una fattura. Pertanto, nel caso in esempio, il cessionario che riceva una fattura per una partita di merce mai ricevuta potrà rifiutarla o contestarla comunicando direttamente con il cedente (es. via email, telefono ecc.): non è possibile veicolare alcun tipo di comunicazione di rifiuto o contestazione attraverso il canale del SdI.

### Si chiede di sapere se la modalità di assolvimento dell’imposta di bollo sulle fatture elettroniche sia esclusivamente quella stabilita dall’art. 6 del DM 17 giugno 2014 ovvero sia possibile continuare ad assolvere tale imposta ancora in modalità virtuale ai sensi dell’articolo 15 del d.P.R. 642/1972.

Primariamente si ricorda che, nel caso di assoggettamento ad imposta di bollo, occorrerà valorizzare il blocco “DatiBollo” con l’importo dell’imposta:

Si ricorda, poi, che l’imposta di bollo sulle fatture elettroniche si assolve esclusivamente con la modalità disciplinata dall’articolo 6 del DM 17 giugno 2014; i soggetti autorizzati al pagamento del bollo virtuale ai sensi dell’articolo 15 del d.P.R. n. 642/1972, che emettono esclusivamente fatture elettroniche, possono rinunziare all’autorizzazione nelle modalità previste dall’articolo 15, comma 10, del citato d.P.R. 642/1972.

### Siamo una società di capitali, fornitrice di un esportatore abituale. Vorremmo sapere come indicare sulla fatturazione elettronica il numero e la data della dichiarazione d’intento ricevuta.

La fattura emessa nei confronti di un esportatore abituale, da trasmettere al sistema SDI utilizzando nel campo Natura il codice specifico N3.5 “Non imponibile a seguito di dichiarazioni d'intento”, deve contenere, ai fini IVA, gli estremi del protocollo di ricezione1 della dichiarazione d’intento trasmessa all’Agenzia delle entrate dall’esportatore abituale (il comma 1, lettera c, dell’art. 1 del decreto-legge 29 dicembre 1983, n. 746, convertito, con modificazioni, dalla legge 27 febbraio 1984, n.17 è stato modificato dall’articolo 12 septies del d.l. n. 34/2019 convertito con la legge n. 58 del 28/06/2019). Come disposto dal provvedimento n. 293390/2021 del 28 ottobre 2021, l’informazione deve essere inserita utilizzando il blocco 2.2.1.16 <AltriDatiGestionali>, a livello di singola linea di fattura, per ogni dichiarazione d’intento, come di seguito specificato:

- nel campo 2.2.1.16.1 <TipoDato> deve essere riportata la dicitura “INTENTO”
- nel campo 2.2.1.16.2 <RiferimentoTesto> deve essere riportato il protocollo di ricezione della dichiarazione d’intento e il suo progressivo separato dal segno "-" oppure dal segno "/" (es. 08060120341234567-000001)
- nel campo 2.2.1.16.4 <RiferimentoData> deve essere riportata la data della ricevuta telematica rilasciata dall’Agenzia delle entrate e contenente il protocollo della dichiarazione d’intento.

Se si utilizza una delle procedure gratuite (procedura web, App o stand alone) messe a disposizione dall’Agenzia delle entrate, il blocco “Altri dati gestionali” è selezionabile (e quindi valorizzabile) nella sezione “Beni e servizi” come riportato nell’immagine seguente:

mentre il blocco “Altri dati gestionali” è selezionabile (e quindi valorizzabile) nella sezione “Beni e servizi” come riportato nell’immagine seguente:

### Sono un avvocato e sono solito inserire nelle mie fatture le spese che ho anticipato e sostenuto in nome e per conto del mio cliente al fine di farmele rimborsare al momento del pagamento della prestazione: come posso riportarle nella fattura elettronica?

Ai sensi dell’art. 15 del d.P.R. n. 633/72, le spese anticipate in nome e per conto del cliente non concorrono alla formazione della base imponibile e quindi al calcolo dell’IVA, purchè opportunamente documentate.

Una delle modalità per riportare tali spese nella fattura elettronica può essere quella di inserire un blocco “DatiBeniServizi” riportando l’importo delle spese, la loro descrizione e, al posto dell’aliquota IVA, il codice natura “N1” (“escluse ex art. 15”).

Un’altra modalità di riportare in fattura le spese può essere quella di utilizzare il blocco “Altri dati gestionali”, ricordandosi poi di aggiungere al valore del totale dell’importo del documento quello delle spese in argomento (si ricorda che il blocco “Altri dati gestionali” è selezionabile nella sezione in cui si inseriscono le descrizioni dei beni/servizi oggetto della cessione/prestazione).

Di seguito un esempio delle due modalità di compilazione suggerite mediante la procedura web gratuita dell’Agenzia delle entrate:

**ESEMPIO SPESE ANTICIPATE INSERITE NELLA SEZIONE “DatiBeniServizi”**

**ESEMPIO SPESE ANTICIPATE INSERITE NEL BLOCCO “AltriDatiGestionali”**

Si ricorda che, al contrario delle spese effettuate in nome e per conto del cliente, le spese “forfettarie” previste dalla Legge Forense (art. 13 della Legge n. 247/2012) concorrono – insieme ai compensi – sia all’imponibile, e quindi al calcolo dell’IVA, sia al contributo Cassa Forense. Conseguentemente, tali spese potranno formare oggetto di apposito blocco “DatiBeniServizi” con inserimento dell’aliquota IVA della prestazione

### Sono un’agenzia viaggi organizzatrice ed emetto la fattura ai sensi dell’art. 74ter, comma 8, del d.P.R. n. 633/1972: come devo compilare la fattura elettronica? Sono obbligato a richiedere una delega, da inviare all’Agenzia delle entrate, all’agenzia viaggi intermediaria per emettere la fattura per suo conto?

L’agenzia di viaggi organizzatrice deve compilare la fattura elettronica ordinaria (“TipoDocumento” TD01**e “RegimeFiscale” RF11 “Agenzie viaggi e turismo (art.74-ter, DPR 633/72)”)**evidenziando che la stessa è emessa per conto dell’agenzia viaggi intermediaria (valorizzando i blocchi “Terzo Intermediario o Soggetto emittente” e “Soggetto emittente”) ed inserendo – in luogo dell’aliquota IVA – il codice natura N3.6 se la fattura riguarda operazioni non imponibili.

L’emissione di una fattura per conto terzi, disciplinata dall’art. 21 del d.P.R. n. 633/72 non prevede alcuna predisposizione e invio all’Agenzia delle entrate di delega.

### Quali sono le modalità di compilazione da parte del cessionario, dell’autofattura relativa all’acquisto di beni contenuti nella tab. A, parte I, effettuato nei confronti di agricoltori esonerati ex art. 34 comma 6 del dpr 633/1972?

Il cessionario/committente che acquista beni o richiede servizi ad operatori agricoli esonerati ex art. 34 comma 6 del DPR 633/1972 deve emettere autofattura per conto del cedente/prestatore. Nella procedura web dell’Agenzia delle entrate questa indicazione si effettua selezionando dal menù di spalla a destra la voce soggetto emittente e specificando nel box che si apre immediatamente sotto che il soggetto che emette la fattura è il Cessionario /Committente.

Nella sezione de “i miei dati” vanno riportati i dati del cedente/prestatore”, cioè dell’agricoltore esonerato. Se i beni ceduti sono tra quelli contenuti in Tabella A Parte I allegata al DPR 633/1972, le aliquote IVA da utilizzare sono le***percentuali di compensazione*** che sono contenute nel menù a tendina del box Aliquota IVA.

**Attenzione**: tra le percentuali contrassegnate con la dicitura “Perc. compensazione agricoltura” mancano 4% e 10% perché già presenti tra le aliquote ordinarie.

### Come si predispone una fattura elettronica nei confronti di operatori/consumatori finali stranieri privi di identificativo fiscale italiano tramite la procedura disponibile sul portale ”Fatture e corrispettivi” e il software stand alone dato che viene richiesta obbligatoriamente l’indicazione del codice fiscale o della partita Iva?

L’operatore IVA italiano può scegliere di emettere verso un cliente estero (comunitario o extracomunitario) sia soggetto business che consumatore finale, una fattura elettronica (in tal caso non sarà necessario trasmettere i dati di tale fattura tramite l’esterometro). La fattura elettronica predisposta deve riportare:

- nel campo Codice destinatario il 7 caratteri “XXXXXXX”
- nella sezione 1.4.1.1 “IdFiscaleIVA” del blocco 1.4 “Cessionario/Committente”, rispettivamente:

  - nel campo 1.4.1.1.1 “IdPaese” il codice Paese estero (diverso da IT e espresso secondo lo standard ISO 3166-1 alpha-2 code);
  - nel campo 1.4.1.1.2 “IdCodice” un valore alfanumerico identificativo della controparte (fino ad un massimo di 28 caratteri alfanumerici su cui il SdI non effettua controlli di validità); se il cliente è un soggetto consumatore finale estero, compilare **anche in questo caso solo il campo 1.4.1.1.2 “IdCodice” lasciando vuoto il campo 1.4.1.2 “CodiceFiscale”**

Infine, per indicare in fattura l’indirizzo estero del cliente bisognerà selezionare la nazione di appartenenza (e così non sarà necessario compilare la Provincia) e il campo CAP andrà compilato con il valore generico 00000. Si potrà utilizzare l’indirizzo per indicare il CAP straniero.

### Nell’ambito di società che intrattengono rapporti commerciali con paesi al di fuori della zona Euro è comune l’uso di indicare in fattura gli importi in valuta estera (ad es. USD), anche nei confronti di alcuni soggetti stabiliti in Italia ma facenti parte di gruppi multinazionali, specificando - come normativamente richiesto - l’imponibile e l’IVA anche in Euro. In considerazione del fatto che, in base alle specifiche tecniche, il campo 2.1.1.2 (Divisa), recante il “tipo di valuta utilizzata per l'indicazione degli importi”, può essere valorizzato (con una sola occorrenza) non solo con “EUR” ma anche con valute diverse, si chiede se, ai fini della compilazione di una e-fattura, sia possibile indicare nelle singole righe (e, in particolare, nei campi 2.2.1.9 (PrezzoUnitario), 2.2.1.11 (PrezzoTotale), 2.2.2.5. (Imponibile) e 2.2.2.6 (imposta)) i valori espressi in valuta Estera, inserendo il relativo contro-valore in Euro nei campi opzionali (ad esempio nel blocco Blocco 2.2.1.3 (CodiceArticolo) ovvero nel Blocco 2.2.1.16 (AltriDatiGestionali).

A:

Nel tracciato xml della fattura elettronica (B2B/C, come in quello FATTURAZIONE ELETTRONICAPA) all’interno della sezione 2.1 <DatiGenerali> della fattura, va obbligatoriamente valorizzato il campo 2.1.1.2 <Divisa>.

L'art. 21, comma 2, lettera l) del d.P.R. n. 633/72 specifica che "l) aliquota, ammontare dell'imposta e dell'imponibile con arrotondamento al centesimo di euro". Conseguentemente, se la fattura è emessa da soggetti residenti o stabiliti il codice da inserire nel campo <Divisa> deve essere obbligatoriamente “**EUR**”.

Va da se che i valori da riportare nelle singole righe dei <DatiRiepilogo> e, in particolare, nei campi 2.2.2.5 <ImponibileImporto> e 2.2.2.6 <Imposta> devono essere coerenti con la divisa indicata (nel caso di fattura nazionali, abbiamo detto euro).

Se si volesse inserire nell’XML, per fini gestionali, l’indicazione della controvaluta si potrebbero usare alternativamente:

- i campi opzionali del blocco 2.2.1.3 (il campo si userà per l’indicazione della divisa secondo lo standard ISO 4217 alpha-3:201 e il campo si userà per riportare l’importo nella divisa indicata)

- oppure i campi opzionali della sezione 2.2.1.16 <AltriDatiGestionali>

Infine, è anche possibile valorizzare il campo “Divisa” con una valuta diversa da Euro ma, per rispettare il dettato normativo dell’art. 21 del d.P.R. n. 633/72:

- l’operatore dovrà specificare in fattura (anche nei campi descrittivi) che gli importi dell’imponibile e dell’IVA delle singole righe e dei dati di riepilogo sono in Euro e solo l’importo totale della fattura (che il SdI non controlla) si intenderà in valuta estera.
- **gli importi delle singole righe dei <DatiRiepilogo> e, in particolare, dei campi 2.2.2.5 <ImponibileImporto> e 2.2.2.6 <Imposta> saranno considerati dall’Agenzia delle Entrate in Euro;**

### Al momento della predisposizione dell’xml della comunicazione per omessa o irregolare fatturazione, ex articolo 6, comma 8, del d.lgs. n. 471 del 1997, come devono essere compilati i dati anagrafici del cedente/prestatore e del cessionario/committente in caso di trasmissione del documento per la regolarizzazione (“TipoDocumento” “TD29”)?

Il cessionario/committente che abbia acquistato beni o servizi senza che sia stata emessa fattura nei termini di legge o con emissione di fattura irregolare da parte del cedente/prestatore, al fine di non incorrere nella sanzione di cui all’articolo 6 comma 8 del d.lgs. n. 471 del 1997, deve comunicare l’omissione o l’irregolarità all’Agenzia delle entrate con tipo documento “TD29” e inviarlo tramite SDI entro novanta giorni dal termine in cui doveva essere emessa la fattura o da quando è stata emessa la fattura irregolare. Si ricorda che il documento così trasmesso rappresenta una mera comunicazione senza alcuna rilevanza ai fini dell’IVA, nel senso che il documento non consente di esercitare la detrazione dell’IVA relativa all’acquisto. Per la compilazione della comunicazione, nella sezione “Dati del cedente/prestatore” vanno inseriti quelli relativi al fornitore che avrebbe dovuto emettere la fattura o che l’ha emessa in modo irregolare, nella sezione “Dati del cessionario/committente” vanno inseriti quelli relativi al soggetto che emette e trasmette via SdI il documento, nella sezione “Soggetto Emittente” va utilizzato il codice “CC” (cessionario/committente).

### Una PA che da anni possiede due codici UNI, uno per l’attività istituzionale ed uno per l’attività commerciale, se si dota di un codice destinatario, quale codice dovrà essere utilizzato per emettere la fattura nei suoi confronti: il codice destinatario insieme al codice UNI di cui è già in possesso? Dovrà creare due codici destinatari, uno per l’attività istituzionale ed uno per l’attività commerciale?

Una PA può ricevere fatture esclusivamente attraverso il codice (o i codici) IPA che ha associato ai propri Uffici.

### Un agente di commercio è obbligato a indicare il numero REA nella fattura? E gli altri esercenti attività d’impresa?

Valgono le regole e le disposizioni già in vigore, non è un elemento introdotto con la fatturazione elettronica. Il numero REA non è un dato previsto dall’art. 21 del d.P.R. n. 633 del 1972.

### In relazione ai dati obbligatori da indicare in fattura, si chiede conferma del fatto che nella fattura elettronica emessa nei confronti di soggetti titolari di partita IVA non sia obbligatoria l’indicazione anche del codice fiscale.

Si conferma che nella fattura i campi della sezione cessionario/committente vanno compilati inserendo o la partita IVA oppure il Codice Fiscale che il cliente di volta in volta comunicherà al fornitore (anche se il SdI non scarta il file in cui sono presenti entrambi i valori purché siano coerenti tra loro). Nel caso in cui il cessionario/committente comunichi il solo codice fiscale alfanumerico, pur essendo titolare di partita IVA, è evidente che sta operando l’acquisto del bene/servizio non nell’ambito dell’attività d’impresa, arte o professione.

### Le autofatture da emettere per l’integrazione degli acquisti interni in reverse charge ex art. 17, comma 6, DPR n. 633/1972 devono riportare nel campo “TipoDocumento” il codice “TD16” o “TD01”?

A partire dal 1° ottobre 2020 le autofatture per integrazione degli acquisti interni in reverse charge devono essere emesse utilizzando il codice “TipoDocumento” TD16.

### Siamo una società che opera nel campo sanitario e che emette fatture nei confronti di soggetti passivi IVA (nel caso specifico compagnie assicurative) riportando nella descrizione, per esigenze di riscontro contabile, i nominativi dei pazienti per i quali sono state eseguite prestazioni sanitarie. Si chiede di conoscere se per tale fattispecie sussiste l’obbligo di emissione di fattura elettronica tramite il Sistema di Interscambio e se tale prassi procedurale può essere ancora adottata?

L’articolo 21, comma 2, lettera g), del d.P.R. n. 633/1972 stabilisce l’obbligo di riportare nella descrizione della fattura i dati di «natura, qualità e quantità dei beni e dei servizi formanti oggetto dell’operazione» e non impone in alcun modo l’obbligo di indicare, nei casi come quello prospettato dal quesito, elementi che consentano l’identificazione del paziente (con codice fiscale, nome, cognome, ecc.). Ai fini della tutela dei dati personali, pertanto, chi emette la fattura deve adottare tutti gli accorgimenti necessari al fine di non inserire in fattura dati non richiesti dalla legislazione fiscale (o extrafiscale), potenzialmente lesivi della privacy. Si ritiene, pertanto, che le fatture emesse nei confronti di soggetti passivi IVA (B2B) debbano essere elettroniche via SdI, senza alcuna indicazione del nome del paziente o di altri elementi che consentano di associare la prestazione resa ad una determinata persona fisica.

### Si chiede se permanga obbligatorietà del campo CAP per le fatture: 1) emesse da soggetti non residenti in Italia (ad esempio, soggetti non residenti in Italia ma con stabile organizzazione nel territorio dello Stato); 2) emesse da soggetti residenti verso controparti estere. In caso affermativo, se possa essere utilizzato un codice convenzionale da utilizzare (come "00000")?

Si, si consiglia di utilizzare il codice convenzionale.

### Per le operazioni verso soggetti comunitari l’emissione (facoltativa) della fattura elettronica e l’invio allo SdI (con codice destinatario 7 volte X), oltre ad evitare l’indicazione dei dati dell’operazione nel c.d. “esterometro”, comporta altresì l’esonero dall’indicazione della stessa operazione negli elenchi Intrastat?

La trasmissione della fattura elettronica con il codice destinatario XXXXXXX consente di evitare l’invio, per quella fattura, della comunicazione “esterometro” ma non i modelli INTRA. Restano invece in vigore le semplificazioni introdotte con le disposizioni del provvedimento del 25 settembre 2017 sui modelli INTRA2.

### Un ristoratore che emette molte fatture al giorno ha la possibilità di compilare un file unico con tutte le fatture del giorno e inviarlo allo SdI?

Fermo restando la compilazione di un file fattura distinto per ogni cliente, è possibile poi inviare tutte le fatture del giorno in un unico file zip. Si ricorda, inoltre, che – in caso di più fatture da emettere nei confronti dello stesso cliente – è possibile emettere un “lotto” di fatture.

### Come verranno gestiti i documenti riepilogativi per fatture d’importo non superiore a 300 euro: cosa dovrà essere consegnato al cliente?

Nulla cambia rispetto al passato. Il cliente deve sempre ricevere le singole fatture. Il documento riepilogativo è previsto per la “registrazione” di più fatture emesse o ricevute.

### Un’azienda agrituristica con clienti stranieri quali obblighi ha nei confronti di questi ultimi al fine di certificare l’operazione?

Quelli previsti dalla normativa nazionale, cioè certificare le operazioni di cessione o prestazione.

### E’ obbligatoria l’emissione dell’autofattura in formato elettronico nel caso di acquisto da produttore agricolo in regime di esonero IVA?

In caso di acquisto di prodotti da un operatore agricolo in regime agevolato (art. 34, comma 6, del d.P.R. n. 633/72) da parte di un operatore IVA obbligato alla FE, quest’ultimo emetterà una fattura elettronica usando la tipologia “TD01” per conto dell’agricoltore venditore.

### L’ottavo comma dell'art. 74-ter del DPR n. 633/1972 stabilisce che "Le agenzie organizzatrici per le prestazioni di intermediazione "emettono" una fattura riepilogativa mensile per le provvigioni corrisposte a ciascun intermediario, da annotare nei registri di cui agli articoli 23 e 25 entro il mese successivo, inviandone copia, ai sensi e per gli effetti previsti dall'articolo 21, comma 1, quarto periodo, al rappresentante, il quale le "annota" ai sensi dell'articolo 23 senza la contabilizzazione della relativa imposta". Il Tour operator liquida l'IVA a debito nelle sue liquidazioni periodiche. Come ci si deve comportare per la fattura elettronica emessa dal Tour operator nei confronti della agenzia viaggi intermediaria e come si deve comportare l'agenzia di viaggi intermediaria? L'invio/emissione della fattura elettronica è a carico del Tour operator? Quale indirizzo telematico deve indicare nella fattura emessa per le provvigioni tenuto conto che una copia va consegnata all’agenzia intermediaria: il proprio o quello dell’agenzia intermediaria?

È stata fornita risposta con FAQ in cui viene confermato che deve essere l’impresa di viaggi organizzatrice / tour operator a compilare la fattura elettronica ordinaria (“Tipo Documento” TD01), evidenziando che la stessa è emessa per conto dell’agenzia viaggi intermediaria. Viene inoltre precisato che l’emissione di una fattura per conto terzi, disciplinata dall’art. 21, del DPR n. 633/72, non prevede alcuna predisposizione e invio di una delega all’Agenzia delle Entrate. Per la compilazione della fattura elettronica si ricorda che: nel campo 1.2 Dati relativi al cedente/prestatore (fornitore) vanno inseriti i dati di chi emette la fattura, quindi quelli dell’agenzia viaggi intermediaria; nel campo 1.4 Dati relativi al cessionario/committente (cliente) vanno inseriti i dati del Tour Operator; nel campo 1.6 Fattura emessa da un soggetto diverso dal cedente/prestatore occorre scegliere “CC” in quanto emessa dal cessionario/committente.

In ordine alle modalità di ricezione da parte dell’agenzia di viaggi intermediaria della copia della fattura, il SdI consegna la fattura all’indirizzo telematico (PEC o codice destinatario) riportato nella fattura stessa: pertanto, nel caso di fattura emessa dal tour operator per conto dell’agenzia di viaggi intermediaria, qualora nella fattura elettronica sia riportato l’indirizzo telematico dell’agenzia di viaggi intermediaria, il SdI consegnerà a tale indirizzo la fattura, salvo il caso in cui il tour operator abbia utilizzato il servizio di registrazione presente nel portale “Fatture e Corrispettivi” ovvero abbia inserito il proprio indirizzo telematico (per esempio il proprio indirizzo PEC o il proprio codice destinatario) come indirizzo del destinatario della fattura. In ogni caso per rispettare quanto previsto dal DM 340/99 il tour operator deve comunicare all’agenzia di viaggi intermediaria di avere emesso la fattura e può trasmettergli (tramite email o altro strumento ritenuto utile) duplicato del file XML della fattura elettronica o copia in formato PDF della fattura (eventualmente con la relativa ricevuta di avvenuta consegna pervenuta dal SdI). Per completezza, si ricorda che una copia conforme all’originale della fattura elettronica (elaborata e non scartata da SdI) sarà sempre presente nella sezione “Consultazione” – “Fatture elettroniche e altri dati IVA” del portale “Fatture e Corrispettivi” del cedente/prestatore e del cessionario/committente.

### Nel caso di studio associato tra professionisti di diverse casse (commercialisti e consulenti del lavoro) quale codice indicare nel xml di fattura elettronica visto che il contributo è destinato a casse diverse secondo la percentuale di partecipazione allo studio? Non sembra che il tracciato xml consenta una duplice indicazione.

È possibile inserire in fattura elettronica riferimenti a più Casse previdenziali, ripetendo la valorizzazione dei campi del blocco “Cassa previdenziale”.

### Gli asili nido come gestiscono la fattura elettronica emessa ad entrambi i genitori con due codici fiscali?

La fattura elettronica viene intestata ad uno dei due genitori e in campo a descrizione libera (es, descrizione) viene inserito il CF dell’altro genitore.

### Per quanto riguarda le ONLUS (a breve E.T.S.) con partita IVA e codice fiscale è opportuno ricevere fatture elettroniche per gli acquisti per attività istituzionale solo con indicazione del codice fiscale (come qualsiasi associazione senza partita IVA e quindi con solo codice fiscale) e per gli acquisiti per attività connesse/commerciali con l’indicazione sia del codice fiscale che della partita IVA?

Valgono le regole usuali: se si effettua l’acquisto per fini istituzionali si comunicherà al fornitore il CF, mentre se si effettua l’acquisto per fini commerciali si comunicherà al fornitore la partita IVA.

### Nell’ambito delle procedure Esecutive Immobiliari, l’Agenzia delle entrate ha confermato che l'assolvimento degli obblighi IVA di emissione della fattura in nome e per conto del contribuente e di versamento dell’imposta, in ipotesi di mancata collaborazione dell’esecutato, soggetto passivo, (il quale non possa/non voglia emettere la fattura relativa al trasferimento dell'immobile a seguito dell'aggiudicazione) spetta al professionista delegato alle operazioni di vendita (v. ris. 16.05.2006, n. 62/E; ris. 21.04.2009, n. 102/E). Si chiede di conoscere il canale telematico con il quale inviare il documento al SDI, atteso che il Professionista Delegato, non potendo utilizzare l’indirizzo telematico dell’Impresa Esecutata, ha a disposizione il solo canale telematico afferente il proprio Studio professionale, nel quale confluiranno, in ipotesi, sia le fatture emesse dal medesimo che quelle emesse per conto della Procedura Esecutiva, derivandone una discrasia fra liquidazioni periodiche dello Studio e dati acquisiti dell’Amministrazione Finanziaria.

Il professionista delegato alle operazioni di vendita emetterà la fattura elettronica in nome e per conto del contribuente, in ipotesi di mancata collaborazione dell’esecutato, soggetto passivo, (il quale non possa/non voglia emettere la fattura relativa al trasferimento dell'immobile a seguito dell'aggiudicazione). Il canale telematico di invio della fattura elettronica a SdI non determina alcun effetto sulle liquidazioni IVA, è solo un canale attraverso cui inviare le fatture elettroniche a SdI.

### È giusto affermare che per le sole fatture elettroniche B2B la ricevuta che lo SDI invia al trasmittente autentica la fattura elettronica emessa (anche senza firma) e ne certifica l'integrità?

No, il provvedimento dell’Agenzia delle entrate in tema di fatturazione elettronica stabilisce che SdI accetta fattura elettronica anche non firmata digitalmente. Le disposizioni dell’art. 21, in tema di autenticità dell’origine, restano valide.

### Nel generare il QR code, il sistema restituisce come domicilio l'indirizzo di residenza (domicilio fiscale) e non quello della sede dell'attività esercitata. Le fatture da ricevere devono riportare obbligatoriamente anche l’indirizzo della sede dell’attività del cessionario/committente o è sufficiente il suo indirizzo di residenza? Nel secondo caso, si chiede conferma che l’AdE non può contestare l’inerenza del costo per il fatto che in fattura sia riportato l’indirizzo di residenza e non quello di svolgimento dell’attività.

Si confermano entrambe le risposte.

### Un professionista che abbia preventivamente comunicato il luogo di svolgimento della propria attività professionale all´Agenzia delle Entrate, diverso dal domicilio e dalla residenza fiscale, creando il QR CODE da comunicare ai propri fornitori risulta come suo indirizzo il domicilio fiscale. Chiediamo come si possa modificare tale indirizzo, indicando correttamente nel QR Code l´indirizzo dove si svolge l´attività professionale.

Al momento non è possibile modificare l’indirizzo che, per legge, è quello risultante come domicilio fiscale in Anagrafe Tributaria. Sono in corso implementazioni del servizio per consentire la modifica.

### Come va impostata la fattura per un'impresa di autotrasporti di carburante per conto terzi considerando che verrà emessa fattura riepilogativa di tutti i viaggi effettuati durante il mese e documentati tramite bolle di consegna? Quali sono i dati da indicare in fattura e quali eventualmente i documenti da allegare al file xml? Si può indicare genericamente la prestazione come "servizi di trasporto effettuati nel mese di…"? È necessario indicare altro? È valido allegare un documento riepilogativo delle bolle di consegna del mese?

A seguito dell’introduzione della fatturazione elettronica, non sono mutate le disposizioni sulla fattura differita e sulla compilazione della stessa. Nella fattura differita, **che dovrà essere trasmessa allo SdI adoperando il tipo documento TD24**, si richiameranno gli estremi dei DDT (bolle di consegna) che potranno essere allegati al file xml.

### Per ciò che concerne la cessione di beni verso paesi dell’UE come vanno trattate le fatture ai fini della fattura elettronica? La Srl già trasmette il modello INTRA2. In tal caso è esonerata dal trasmettere allo SDI la fattura di cessione intra?

No, va inviata la comunicazione dati fatture transfrontaliere o la fattura elettronica con XXXXXXX in corrispondenza del Codice destinatario.

### Sono un fornitore della PA, in quale campo del tracciato XML della fattura elettronica posso inserire l’identificativo univoco di versamento (IUV) usato come chiave nel sistema PagoPA?

L’elemento informativo del tracciato XML da poter utilizzare è i 2.4.2.21 ed è stato pensato proprio per ospitare qualsiasi codice identificativo di un’operazione di pagamento, utile quindi per la riconciliazione degli incassi da parte del cedente/prestatore.

### E’ possibile emettere fatture elettroniche o note di variazione con una partita IVA cessata?

Attualmente se la fattura elettronica viene compilata con una partita IVA del cedente/prestatore esistente in AT ma cessata, alla data riportata in fattura, la fattura elettronica viene scartata. Conseguentemente, se un’impresa o un professionista con una partita IVA attiva e una cessata, compila e invia una fattura elettronica o una nota di variazione riportando la partita IVA cessata la stessa viene scartata.

### Come devono essere compilati i dati anagrafici del cedente/prestatore e del cessionario/committente in caso di emissione di autofattura per integrazione della fattura elettronica ricevuta in reverse charge interno?

In caso di emissione di autofattura per integrazione della fattura elettronica ricevuta in reverse charge interno, **se l’operatore vuole inviarla al Sistema di Interscambio, deve adoperare come tipo documento il TD16 “Integrazione fattura reverse charge interno” inserendo i dati del cedente effettivo nella sezione “Dati del cedente/prestatore” e i dati del soggetto che trasmette il TD16 nella sezione “Dati del cessionario/committente”.**

### Al momento della predisposizione dell’xml della fattura elettronica, come devono essere compilati i dati anagrafici del cedente/prestatore e del cessionario/committente in caso di emissione di autofattura per estrazione di beni da un deposito IVA?

Per l’estrazione dal deposito IVA dovrà essere adoperato:

- **il tipo documento TD22 nel caso di estrazione dal deposito IVA (ai fini dell’utilizzazione o commercializzazione in Italia) di beni precedentemente introdotti a seguito di un acquisto intracomunitario o di immissione in libera pratica, ai sensi dell’art. 50-bis, comma 6, del d.l. n. 331/1993 ; il tipo documento TD23 nel caso di estrazione dal deposito IVA (ai fini dell’utilizzazione o commercializzazione in Italia) di beni introdotti ai sensi dell’art. 50-bis, comma 4, lett. c) del d.l. n. 331/1993 (cessioni di beni già presenti in Italia con introduzione in un deposito IVA)**
- **il tipo documento TD23 nel caso di estrazione dal deposito IVA (ai fini dell’utilizzazione o commercializzazione in Italia) di beni introdotti ai sensi dell’art. 50-bis, comma 4, lett. c) del d.l. n. 331/1993 (cessioni di beni già presenti in Italia con introduzione in un deposito IVA)**

**In entrambi i casi, il campo C/P va compilato con i dati del cedente effettivo (estero nel TD22 e italiano o estero nel TD23). In caso di cessioni interne al deposito, nel campo C/P dovranno essere inseriti i dati del cedente (residente o estero) con l’indicazione del paese di residenza relativi all’acquisto immediatamente precedente l’estrazione dal deposito. Nel campo C/C dovranno essere inseriti i dati del soggetto che trasmette il TD22 o il TD23 allo SDI.**

Resta inteso che sia nella fase di introduzione del bene nel deposito IVA, sia nel caso di cessioni all’interno del deposito, l’operazione deve essere documentata con le rituali modalità, ad esempio bolletta doganale per l’importazione, fatturazione elettronica per cessioni tra soggetti residenti, ecc.. Qualora l’estrazione dal deposito IVA non riguardi i carburanti va utilizzato il blocco 2.2.1.3 “CodiceArticolo” ed inserito nel campo 2.2.1.3.1 “CodiceTipo” il valore “DEP” e nel campo 2.2.1.3.2 “CodiceValore” il valore“0”.

### Al momento della predisposizione dell’xml della fattura elettronica, come devono essere compilati i dati anagrafici del cedente/prestatore e del cessionario/committente in caso di autofattura per omaggi ovvero per autoconsumo?

In ipotesi di autofattura per omaggi o autoconsumo, **la fattura va compilata utilizzando il tipo documento TD27 “fattura per autoconsumo o per cessioni gratuite senza rivalsa”, e i campi del cedente/prestatore e del cessionario/committente vanno compilati con l’identificativo IVA di colui che emette l’autofattura** (si ricorda che in questi casi la fattura, e quindi la relativa imposta, va annotata solo nel registro **delle fatture emesse**).

### Al momento della predisposizione dell’xml della fattura elettronica, in luogo della comunicazione dei dati delle fatture transfrontaliere, come devono essere compilati i dati anagrafici del cedente/prestatore e del cessionario/committente in caso di autofattura per acquisti da soggetti non residenti o stabiliti nel territorio dello Stato (ad esempio, acquisti di servizi extra UE, acquisti di beni all’interno di un deposito IVA dopo un passaggio al suo interno tra soggetti extra UE,…)?

Come precisato dalla cir 14/E del 2019, in caso di autofattura per acquisti da soggetti non residenti o stabiliti nel territorio dello Stato (ad esempio, acquisti di servizi extra UE, acquisti di beni all’interno di un deposito IVA dopo un passaggio al suo interno tra soggetti extra UE,…), in luogo dell’esterometro è possibile emettere un autofattura elettronica compilando il campo della sezione “Dati del cedente/prestatore” con l’identificativo Paese estero e l’identificativo del soggetto non residente/stabilito; nei “Dati del cessionario/committente” vanno inseriti quelli relativi al soggetto italiano che emette e trasmette via SdI il documento e compilata la sezione “Soggetto Emittente” con valorizzazione del codice “CC” (cessionario/committente).

### Se trasmetto a SdI, dopo il 31 dicembre 2020, una fattura elettronica/comunicazione dati fattura (esterometro) con il tracciato vecchio e inserisco nel campo data del documento una data antecedente il 1°gennaio 2021 il file viene scartato?

No, il file non viene scartato perché i controlli effettuati dal SdI sono relativi alla data del documento; quindi una fattura elettronica/comunicazione dati fattura (esterometro) con data, ad esempio, 31 dicembre 2020 ma trasmessa il 10 gennaio potrà essere accettata da SdI anche con il vecchio tracciato, mentre una fattura elettronica/comunicazione dati fattura (esterometro) con data 1° gennaio 2021 o successiva sarà accettata solo con il nuovo tracciato.
