---
id: provvedimento-2010-11-15
sezione: f24
tipo: provvedimento
titolo: 15112010 provv Modifiche specifiche tecniche F24 Provv modifica specifiche tecniche F24
anno: 2010
fonte_url: https://www.agenziaentrate.gov.it/portale/documents/20143/347425/15112010+provv+Modifiche+specifiche+tecniche+F24_Provv+modifica+specifiche+tecniche+F24.pdf/f7899225-a0a2-e9da-aee8-50a34c708a11
fonte_hash: sha256:187d9daf3d57be32e5e60a07c29ffb958329ced75d0f8eaa7a3d6e0af997ed27
scaricato_il: '2026-11-30'
stato: sconosciuto
generato: true
---

### Prot. 2010/141895 **_Modifiche alle specifiche tecniche per la trasmissione telematica dei dati relativi ai_** **_modelli F24_** **DIRETTORE DELL’AGENZIA** In base alle attribuzioni conferitegli dalle norme riportate nel seguito del presente provvedimento **DISPONE** **_1. Approvazione delle modifiche alle specifiche tecniche di trasmissione telematica_** **_F24_** 1.1 Sono approvate le modifiche apportate alle specifiche tecniche di trasmissione all’Agenzia delle entrate dei dati relativi ai versamenti eseguiti, tramite modello F24, con modalità telematiche. Tali modifiche consentono il pagamento delle somme dovute da parte di un soggetto diverso dal contribuente, in qualità di garante o terzo datore di ipoteca, con addebito sul proprio conto corrente bancario o postale. **_2. Decorrenza_** Le specifiche tecniche allegate, che costituiscono parte integrante del presente provvedimento, sostituiscono, a partire dal 1° dicembre 2010, quelle approvate con provvedimento del Direttore dell’Agenzia delle entrate del 29 marzo 2010. **Motivazioni** Con il presente provvedimento sono approvate le modifiche alle specifiche tecniche per la trasmissione telematica dei modelli F24 allegate al provvedimento del Direttore dell’Agenzia delle entrate del 29 marzo 2010. In particolare, tali modifiche consentono di utilizzare i servizi on line resi disponibili dall’Agenzia delle entrate, per il versamento, tramite modello F24, di somme dovute da parte di un soggetto diverso dal debitore


2
### principale, in qualità di garante o terzo datore di ipoteca, con addebito sul proprio conto corrente bancario o postale. **Riferimenti normativi** _Attribuzioni del Direttore dell’Agenzia delle Entrate_ - decreto legislativo 30 luglio 1999, n. 300, pubblicato nella Gazzetta Ufficiale n. 203 del 30 agosto 1999 (art. 57; art. 62; art. 66; art. 67, comma 1; art. 68, comma 1; art. 71 c. 3 lett. a); art. 73 c. 4); - Regolamento di amministrazione dell’Agenzia delle Entrate, pubblicato nella Gazzetta Ufficiale n. 36 del 13 febbraio 2001 (art. 2, comma 1); - Statuto dell’Agenzia delle Entrate, pubblicato nella Gazzetta Ufficiale n. 42 del 20 febbraio 2001 (art. 5, comma 1; art. 6, comma 1); - decreto del Ministro delle Finanze 28 dicembre 2000, pubblicato nella Gazzetta Ufficiale n. 9 del 12 gennaio 2001. _Disciplina normativa di riferimento_ - decreto legislativo 9 luglio 1997, n. 241 e successive modificazioni: “Norme di semplificazione degli adempimenti dei contribuenti in sede di dichiarazione dei redditi e dell’imposta sul valore aggiunto, nonché di modernizzazione del sistema di gestione delle dichiarazioni”, pubblicato nella Gazzetta Ufficiale n. 174 del 28 luglio 1997; - decreto legislativo 18 dicembre 1997, n. 462 (articolo 3 bis) ; - provvedimento del Direttore dell’Agenzia delle entrate del 23 ottobre 2007 - provvedimento del Direttore dell’Agenzia delle entrate del 23 marzo 2010 Roma, 15 novembre 2010 IL DIRETTORE DELL’AGENZIA Attilio Befera*

                  Firma autografa sostituita a mezzo stampa ai sensi dell’art. 3, comma 2, D.Lgs. n. 39/1993


SPECIFICHE TECNICHE PER LA TRASMISSIONE TELEMATICA DEI MODELLI F24 DA
PARTE DEI CONTRIBUENTI

# **Specifiche tecniche per la trasmissione telematica** **dei Modelli F24 da parte dei contribuenti**


SPECIFICHE TECNICHE PER LA TRASMISSIONE TELEMATICA DEI MODELLI F24 DA
PARTE DEI CONTRIBUENTI

## **1. AVVERTENZE GENERALI**


I contribuenti che compilano il modello F24 tramite il software predisposto dall’Agenzia delle
Entrate ovvero con strumenti informatici diversi, possono trasmettere i dati dei versamenti ed
effettuare il relativo pagamento all’Agenzia stessa per via telematica.

Il contenuto e le caratteristiche della fornitura dei dati da trasmettere sono riportati nelle
specifiche tecniche di seguito esposte.


**Si precisa che la non rispondenza dei dati alle specifiche tecniche** non consente di eseguire
il versamento.

## **2. CONTENUTO DELLA FORNITURA**


**2.1 Generalità**


Ciascuna fornitura dei dati in via telematica si compone di una sequenza di record aventi la
lunghezza fissa di 1.900 caratteri.


Ciascun record presente nella fornitura è contraddistinto da uno specifico “tipo-record” che ne
individua il contenuto e che determina l’ordinamento dei record all’interno della fornitura
stessa.


I record previsti per la fornitura dei versamenti Mod. F24 sono:


     - record di tipo “A”: è il record di testa della fornitura e contiene i dati identificativi
della fornitura e del soggetto responsabile dell’invio telematico;

     - record di tipo “M”: è il record che contiene tutti i dati anagrafici e di residenza del
contribuente presenti sul modello di versamento F24, dell’eventuale soggetto
coobbligato, nonché, qualora diverso dal contribuente, i dati anagrafici e di residenza
del versante;

     - record di tipo “V”: è il record che contiene tutti i dati contabili presenti sul
modello di versamento F24;

     - record di tipo “Z”: è il record di coda della fornitura e contiene alcuni dati
riepilogativi della fornitura stessa.


2


SPECIFICHE TECNICHE PER LA TRASMISSIONE TELEMATICA DEI MODELLI F24 DA
PARTE DEI CONTRIBUENTI


**2.2** **La sequenza dei record**


La sequenza dei record all’interno della fornitura deve rispettare le seguenti regole:


    - presenza di un solo record di tipo “A”, posizionato come primo record della fornitura;


    - presenza di un solo record di tipo “M” contenente i dati anagrafici ed identificativi di un
versamento;


    - presenza di un record di tipo “V” per ciascun modello F24 relativo al soggetto ed alla
data di versamento indicati sul record M che lo precede;


    - presenza di un solo record di tipo “Z”, posizionato come ultimo record della fornitura.


**2.3** **La struttura dei record**


I record di tipo “A”, “M”, “V” e “Z” contengono unicamente campi posizionali, ovvero
campi la cui posizione all’interno del record è fissa. La posizione, la lunghezza ed il formato
di tali campi sono esposti in dettaglio nelle specifiche di seguito riportate.


In coda ai record di ciascun tipo sono riportati 3 caratteri di controllo, così come descritto in
dettaglio nelle specifiche che seguono.


**2.4** **La struttura dei dati**


I campi dei record di tipo “A”, “M”, “V”, “Z”, possono assumere struttura numerica o
alfanumerica e nelle specifiche che seguono per ciascuno di essi è indicato, rispettivamente,
il simbolo NU o AN.


L’allineamento dei dati è a destra per i campi a struttura numerica (con riempimento a zeri
dei caratteri non significativi) ed a sinistra per quelli a struttura alfanumerica (con
riempimento a spazi dei caratteri non significativi).


I campi devono essere inizializzati con impostazione di zeri se a struttura numerica e di
spazi se a struttura alfanumerica.


Gli importi devono essere espressi in centesimo di euro.


**2.5** **Il trattamento del Codice Fiscale**


**I Codici Fiscali di Persone Fisiche o Società riportati nel modello F24 devono essere**
**formalmente corretti e correttamente strutturati** secondo quanto definito negli articoli 7
e 9 del Decreto Ministeriale del 23 Dicembre 1976 (G.U. n. 345 del 29 Dicembre 1976).


3


SPECIFICHE TECNICHE PER LA TRASMISSIONE TELEMATICA DEI MODELLI F24 DA
PARTE DEI CONTRIBUENTI

**2.6** **Il trattamento della matricola INPS e posizione assicurativa INAIL e INPDAI**


Relativamente ai formalismi delle matricole INPS, delle posizioni assicurative INAIL e
delle posizioni assicurative INPDAI bisogna fare riferimento alle specifiche tecniche
rilasciate dalle amministrazioni di competenza.


**2.7** **Avvertenze particolari**


**Il versamento può essere effettuato solo dal soggetto titolare del codice PIN fornito**
**dall’Agenzia delle Entrate o dal soggetto dotato di Chiave e Password di accesso ai**
**servizi forniti via Entratel. Il codice fiscale del fornitore del flusso presente sul tipo**
**record “A” deve coincidere con il codice fiscale contribuente presente sul tipo record**
**“M”, tranne nei casi particolari di seguito descritti.**


**Casi particolari:**


   - **Pagamento per conto di un contribuente persona fisica eseguito dall’erede, dal**
**genitore/tutore o dal curatore fallimentare**

Il versamento può essere effettuato da un soggetto diverso dal contribuente solo nei casi
in cui si tratti di ‘Genitore/Tutore’, ‘Curatore Fallimentare’ o ‘Erede’ del contribuente,
corrispondenti rispettivamente ai codici identificativi ‘02’, ‘03’ e ‘07’.
In questi casi, la sezione relativa ai dati anagrafici del fornitore del flusso dovrà essere
compilata con i dati del soggetto che effettua il versamento (‘Genitore/Tutore’, ‘Curatore
Fallimentare’, ‘Erede’) e l’eventuale richiesta di addebito avverrà esclusivamente sul
conto corrente ad esso intestato.
Inoltre, i codici ‘2’, ‘3’ o ‘7’ dovranno essere indicati nel campo 13 (tipo
versante/firmatario) del record ‘M’ e dovranno essere obbligatoriamente compilati tutti
gli altri campi presenti nella sezione **“dati di chi effettua il pagamento per altri”** del
record “M”, con i dati anagrafici del soggetto che effettua il versamento.


   - **Soggetto che effettua il versamento per conto di “persone non fisiche” (PNF), in**
**qualità di ‘rappresentante legale/socio amministratore’ ovvero di ‘curatore**
**fallimentare’**

I versamenti per conto di ‘persone non fisiche’, sono sempre effettuati da un soggetto
diverso dal contribuente in qualità di “Rappresentante Legale/Socio Amministratore”
ovvero di “Curatore Fallimentare”, corrispondenti rispettivamente ai codici ‘1’ e ‘3’.
Pertanto, i codici ‘1’ o ‘3’ dovranno essere indicati nel campo 13 (tipo
versante/firmatario) del record ‘M’ e dovranno essere obbligatoriamente impostati tutti
gli altri campi della sezione **“dati di chi effettua il pagamento per altri”,** presenti sul
tipo record “M”, con i dati anagrafici del soggetto che effettua il versamento.
La sezione relativa ai dati anagrafici del fornitore del flusso dovrà essere compilata con i
dati del soggetto PNF nel caso in cui il versamento venga effettuato dal “Rappresentante
Legale/Socio Amministratore” ovvero con i dati anagrafici del “Curatore Fallimentare”
nell’altro caso. L’eventuale richiesta di addebito sarà effettuata sul conto corrente
intestato al fornitore del flusso.


4


SPECIFICHE TECNICHE PER LA TRASMISSIONE TELEMATICA DEI MODELLI F24 DA
PARTE DEI CONTRIBUENTI

   - **Versamento eseguito da un soggetto in qualità di ‘garante/terzo datore’ del**
**contribuente**


Nel caso in cui il ‘garante/terzo datore’ del contribuente sia “persona non fisica”, la
sezione **“dati di chi effettua il pagamento per altri”,** presente sul tipo record “M”,
dovrà essere compilata con i dati relativi al ‘rappresentante legale/socio amministratore’
(codice ‘1’) del ‘garante/terzo datore’; in caso contrario, la sezione non dovrà essere
compilata.


Inoltre, nel record ‘M’ dovranno essere compilati il campo 37 (codice identificativo del
coobbligato) con il valore ‘60’ ed il campo 38 (codice fiscale del coobbligato) con il
codice fiscale del ‘Garante/Terzo datore’.
Il versamento dovrà essere addebitato sul conto corrente intestato al ‘Garante/Terzo
datore’.


   - **Data di esecuzione del versamento**


Il versamento si considera eseguito e l’eventuale addebito del saldo sarà richiesto:


a) alla “data di versamento” indicata nel campo 43 del record ‘M’, per i versamenti
pervenuti entro tale data;


b) alla data di ricezione del flusso, per i versamenti pervenuti successivamente alla “data
di versamento” indicata nel citato campo 43 del record ‘M’.


Si precisa che, in caso di forniture contenenti un record ‘M’ seguito da più record ‘V’
attribuiti allo stesso contribuente, la data di versamento indicata deve essere omogenea su
tutti i record ‘V’.


**2.8** **Tabelle di decodifica**


Per tutte le tabelle referenziate nelle specifiche tecniche di fornitura si rimanda al sito
Internet dell’Agenzia delle entrate (www.agenziaentrate.gov.it).


Di seguito viene descritto il contenuto informativo dei record inseriti nella fornitura dei dati da
inviare all’Agenzia delle Entrate.


5


SPECIFICHE TECNICHE PER LA TRASMISSIONE TELEMATICA DEI MODELLI F24 DA
PARTE DEI CONTRIBUENTI























|RECORD DI TIPO "A": Record di testa|Col2|Col3|Col4|Col5|Col6|
|---|---|---|---|---|---|
|**CAMPO**<br>|**DESCRIZIONE**<br>|**POSIZIONE **|**CONFIGURAZIONE**<br>|**CONFIGURAZIONE**<br>|**CONTROLLI BLOCCANTI**<br>|
|1 <br>|Tipo record<br>|`1 `|`1`|AN<br>|Vale sempre "A"<br>|
|2 <br>|Filler<br>|`2 `|`14`|AN<br>|Impostare a spazi<br>|
|3 <br>|Codice fornitura<br>|`16`|`5`|AN<br>|Vale "F24A0"<br>|
|4 <br>|Tipo fornitore<br>|`21`|`2`|AN<br>|Può assumere i seguenti valori:<br>04 - Persona fisica<br>14 - Persona non fisica<br>|
|5|Codice fiscale del<br>fornitore**|`23`|`16`|AN|Obbligatorio. Nel caso in cui il versamento<br>venga effettuato da un Genitore/Tutore,<br>dal Curatore Fallimentare o dall' Erede del<br>contribuente, deve coincidere con il C.F.<br>del versante.<br>Nel caso in cui il versamento venga<br>effettuato dal Garante/Terzo Datore del<br>contribuente, dovrà coincidere con il<br>Codice Fiscale del coobbligato (campo 38<br>del record M). Negli altri casi dovrà<br>coincidere con il C.F. del Contribuente.|
|<br>**Dati del fornitore persona fisica**<br>**(da impostare sempre e solo se tipo fornitore = "04")**<br> <br> <br> <br>|<br>**Dati del fornitore persona fisica**<br>**(da impostare sempre e solo se tipo fornitore = "04")**<br> <br> <br> <br>|<br>**Dati del fornitore persona fisica**<br>**(da impostare sempre e solo se tipo fornitore = "04")**<br> <br> <br> <br>|<br>**Dati del fornitore persona fisica**<br>**(da impostare sempre e solo se tipo fornitore = "04")**<br> <br> <br> <br>|<br>**Dati del fornitore persona fisica**<br>**(da impostare sempre e solo se tipo fornitore = "04")**<br> <br> <br> <br>|<br>**Dati del fornitore persona fisica**<br>**(da impostare sempre e solo se tipo fornitore = "04")**<br> <br> <br> <br>|
|6 <br>|Cognome<br>|`39`|`24`|AN<br>|Se richiesto è obbligatorio e deve essere<br>congruente con il C.F. del fornitore<br>|
|7 <br>|Nome<br>|`63`|`20`|AN<br>|Se richiesto è obbligatorio e deve essere<br>congruente con il C.F. del fornitore<br>|
|8 <br>|Sesso<br>|`83`|`1`|AN<br>|Se richiesto può assumere i valori 'F' o 'M'<br>e deve essere congruente con il C.F. del<br>fornitore<br>|
|9 <br>|Data di nascita<br>|`84`|`8`|NU<br>|<br>Se richiesto deve essere nel formato<br>GGMMAAAA e deve essere congruente<br>con il C.F. del fornitore<br>|
|10<br>|Comune o stato estero<br>di nascita<br>|`92`|`40`|AN<br>|<br>Se richiesto è obbligatorio<br>|
|11<br>|<br>Sigla della provincia di<br>nascita<br>|`132`|`2`|AN<br>|Se richiesto deve essere un sigla di<br>provincia italiana o EE in caso di stato<br>estero<br>|
|12<br>|Comune di residenza<br>anagrafica o domicilio<br>fiscale<br>|`134`|`40`|AN<br>|<br>Se richiesto è obbligatorio<br>|
|13<br>|<br>Sigla della provincia<br>della residenza<br>anagrafica o del<br>domicilio fiscale<br>|`174`|`2`|AN<br>|Se richiesto deve essere un sigla di<br>provincia italiana o EE in caso di stato<br>estero<br>|
|14<br>|<br>Indirizzo (frazione, via<br>e numero civico) della<br>residenza anagrafica o<br>del domicilio fiscale<br>|`176`|`35`|AN<br>|Se richiesto è obbligatorio<br>|
|15|<br>C.A.P. della residenza<br>anagrafica o del<br>domicilio fiscale|`211`|`5`|NU|Se richiesto deve esser maggiore di zero|
|<br>**Dati riservati al fornitore persona non fisica**<br>**(da impostare sempre e solo se tipo fornitore = "14")**<br> <br> <br> <br>|<br>**Dati riservati al fornitore persona non fisica**<br>**(da impostare sempre e solo se tipo fornitore = "14")**<br> <br> <br> <br>|<br>**Dati riservati al fornitore persona non fisica**<br>**(da impostare sempre e solo se tipo fornitore = "14")**<br> <br> <br> <br>|<br>**Dati riservati al fornitore persona non fisica**<br>**(da impostare sempre e solo se tipo fornitore = "14")**<br> <br> <br> <br>|<br>**Dati riservati al fornitore persona non fisica**<br>**(da impostare sempre e solo se tipo fornitore = "14")**<br> <br> <br> <br>|<br>**Dati riservati al fornitore persona non fisica**<br>**(da impostare sempre e solo se tipo fornitore = "14")**<br> <br> <br> <br>|
|16|Denominazione|`216`|`60`|AN|Se richiesto è obbligatoria|


6


SPECIFICHE TECNICHE PER LA TRASMISSIONE TELEMATICA DEI MODELLI F24 DA
PARTE DEI CONTRIBUENTI















































|RECORD DI TIPO "A": Record di testa|Col2|Col3|Col4|Col5|Col6|
|---|---|---|---|---|---|
|**CAMPO**<br>|**DESCRIZIONE**<br>|**POSIZIONE **|**CONFIGURAZIONE**<br>|**CONFIGURAZIONE**<br>|**CONTROLLI BLOCCANTI**<br>|
|17<br>|Comune della sede<br>legale<br>|`276`|`40`|AN<br>|Non obbligatorio<br>|
|18<br>|<br>Sigla della provincia<br>della sede legale<br>|`316`|`2`|AN<br>|Non obbligatorio, se indicato deve essere<br>la sigla di una provincia italiana<br>|
|19<br>|Indirizzo (frazione, via<br>e numero civico) della<br>sede legale<br>|`318`|`35`|AN<br>|Non obbligatorio<br>|
|20<br>|<br>C.A.P. della sede<br>legale<br>|`353`|`5`|NU<br>|Non obbligatorio<br>|
|21<br>|<br>Comune del domicilio<br>fiscale<br>|`358`|`40`|AN<br>|Se richiesto è obbligatorio<br>|
|22<br>|<br>Sigla della provincia<br>del domicilio fiscale<br>|`398`|`2`|AN<br>|Se richiesto deve essere un sigla di<br>provincia italiana o EE in caso di stato<br>estero<br>|
|23<br>|Indirizzo (frazione, via<br>e numero civico) del<br>domicilio fiscale<br>|`400`|`35`|AN<br>|<br>Se richiesto è obbligatorio<br>|
|24|<br>C.A.P. del domicilio<br>fiscale|`435`|`5`|NU|Se richiesto deve esser maggiore di zero|
|<br>**Altre informazioni modelli F24**<br> <br> <br> <br>|<br>**Altre informazioni modelli F24**<br> <br> <br> <br>|<br>**Altre informazioni modelli F24**<br> <br> <br> <br>|<br>**Altre informazioni modelli F24**<br> <br> <br> <br>|<br>**Altre informazioni modelli F24**<br> <br> <br> <br>|<br>**Altre informazioni modelli F24**<br> <br> <br> <br>|
|25<br>|Flag origine<br>|`440`|`1`|AN<br>|Impostare a spazio<br>|
|26|Spazio riservato al<br>Servizio Telematico|`441`|`81`|AN|Impostare a spazi|
|**Dati dell'invio modelli F24**<br> <br> <br> <br>|**Dati dell'invio modelli F24**<br> <br> <br> <br>|**Dati dell'invio modelli F24**<br> <br> <br> <br>|**Dati dell'invio modelli F24**<br> <br> <br> <br>|**Dati dell'invio modelli F24**<br> <br> <br> <br>|**Dati dell'invio modelli F24**<br> <br> <br> <br>|
|27<br>|Progressivo dell'invio<br>telematico<br>|`522`|`3`|NU<br>|Vale sempre 001<br>|
|28|<br>Numero totale degli<br>invii telematici|`525`|`3`|NU|Vale sempre 001|
|<br>**Spazio a disposizione dell'utente**<br> <br> <br> <br>|<br>**Spazio a disposizione dell'utente**<br> <br> <br> <br>|<br>**Spazio a disposizione dell'utente**<br> <br> <br> <br>|<br>**Spazio a disposizione dell'utente**<br> <br> <br> <br>|<br>**Spazio a disposizione dell'utente**<br> <br> <br> <br>|<br>**Spazio a disposizione dell'utente**<br> <br> <br> <br>|
|29|Campo utente|`528`|`100`|AN||
|**Spazio non utilizzato**<br> <br> <br> <br>|**Spazio non utilizzato**<br> <br> <br> <br>|**Spazio non utilizzato**<br> <br> <br> <br>|**Spazio non utilizzato**<br> <br> <br> <br>|**Spazio non utilizzato**<br> <br> <br> <br>|**Spazio non utilizzato**<br> <br> <br> <br>|
|30|Spazio riservato al<br>Servizio Telematico|`628`|`1270`|AN|Impostare a spazi|
|**Ultimi tre caratteri di controllo**<br> <br> <br> <br>|**Ultimi tre caratteri di controllo**<br> <br> <br> <br>|**Ultimi tre caratteri di controllo**<br> <br> <br> <br>|**Ultimi tre caratteri di controllo**<br> <br> <br> <br>|**Ultimi tre caratteri di controllo**<br> <br> <br> <br>|**Ultimi tre caratteri di controllo**<br> <br> <br> <br>|
|31<br>|Filler<br>|`1898`|`1`|AN<br>|Vale sempre "A"<br>|
|32|Filler|`1899`|`2`|AN|Impostare i valori esadecimali '0D' e '0A'<br>(caratteri ASCII 'CR' e 'LF').|


7


SPECIFICHE TECNICHE PER LA TRASMISSIONE TELEMATICA DEI MODELLI F24 DA
PARTE DEI CONTRIBUENTI






















|RECORD DI TIPO "M": Dati anagrafici F24|Col2|Col3|Col4|Col5|Col6|
|---|---|---|---|---|---|
|**CAMPO**<br>|**DESCRIZIONE**<br>|**POSIZIONE **|**CONFIGURAZIONE**<br>|**CONFIGURAZIONE**<br>|**CONTROLLI BLOCCANTI**<br>|
|1 <br>|Tipo record<br>|`1 `|`1`|AN<br>|Vale sempre "M"<br>|
|2 <br>|Codice fiscale<br>contribuente**<br>|`2 `|`16`|AN<br>|Obbligatorio e formalmente corretto<br>|
|3 <br>|<br>Progressivo modulo<br>|`18`|`8`|NU<br>|Vale sempre 1<br>|
|4 <br>|Spazio a disposizione<br>dell'utente<br>|`26`|`3`|AN<br>|<br>|
|5 <br>|<br>Filler<br>|`29`|`25`|AN<br>|impostare a spazi<br>|
|6 <br>|Spazio a disposizione<br>dell'utente per<br>l'identificazione del<br>modello F24<br>|`54`|`20`|AN<br>|<br>|
|7|<br>Filler|`74`|`16`|AN|impostare a spazi|
|**CAMPI POSIZIONALI**(da carattere 90)|**CAMPI POSIZIONALI**(da carattere 90)|**CAMPI POSIZIONALI**(da carattere 90)|**CAMPI POSIZIONALI**(da carattere 90)|**CAMPI POSIZIONALI**(da carattere 90)|**CAMPI POSIZIONALI**(da carattere 90)|
|**Spazio non utilizzato**<br> <br> <br> <br>|**Spazio non utilizzato**<br> <br> <br> <br>|**Spazio non utilizzato**<br> <br> <br> <br>|**Spazio non utilizzato**<br> <br> <br> <br>|**Spazio non utilizzato**<br> <br> <br> <br>|**Spazio non utilizzato**<br> <br> <br> <br>|
|8|Filler|<br>`90`|<br>`1`|<br>AN|<br>impostare a spazi|
|**Altri dati della delega**<br> <br> <br> <br>|**Altri dati della delega**<br> <br> <br> <br>|**Altri dati della delega**<br> <br> <br> <br>|**Altri dati della delega**<br> <br> <br> <br>|**Altri dati della delega**<br> <br> <br> <br>|**Altri dati della delega**<br> <br> <br> <br>|
|9 <br>|Valuta delega<br>|`91`|`1`|AN<br>|Vale sempre 'E' (delega compilata in<br>Euro)<br>|
|10|Esercizio a cavallo|`92`|`1`|NU|<br>Nel caso in cui il contribuente sia un<br>soggetto PNF, sarà valorizzato ad 1 (uno)<br>per indicare l'anno imposta non<br>coincidente con l'anno solare.|
|<br>**Dati di chi effettua il pagamento per altri - versante/firmatario**<br>**(da impostare sempre e solo se Flag versante/firmatario è uguale a 1)**<br> <br> <br> <br>|<br>**Dati di chi effettua il pagamento per altri - versante/firmatario**<br>**(da impostare sempre e solo se Flag versante/firmatario è uguale a 1)**<br> <br> <br> <br>|<br>**Dati di chi effettua il pagamento per altri - versante/firmatario**<br>**(da impostare sempre e solo se Flag versante/firmatario è uguale a 1)**<br> <br> <br> <br>|<br>**Dati di chi effettua il pagamento per altri - versante/firmatario**<br>**(da impostare sempre e solo se Flag versante/firmatario è uguale a 1)**<br> <br> <br> <br>|<br>**Dati di chi effettua il pagamento per altri - versante/firmatario**<br>**(da impostare sempre e solo se Flag versante/firmatario è uguale a 1)**<br> <br> <br> <br>|<br>**Dati di chi effettua il pagamento per altri - versante/firmatario**<br>**(da impostare sempre e solo se Flag versante/firmatario è uguale a 1)**<br> <br> <br> <br>|
|11<br>|Flag<br>versante/firmatario<br>|`93`|`1`|NU<br>|Dovrà essere impostato ad 1, nel caso in<br>cui il soggetto che effettua il versamento<br>sia diverso dal contribuente ovvero nel<br>caso di un contribuente PNF. Se il<br>versamento è eseguito dal 'garante/terzo<br>datore' del contribuente, il campo dovrà<br>essere impostato a '1' solo nel caso in cui<br>il 'garante/terzo datore' sia una 'persona<br>non fisica' e di conseguenza la presente<br>sezione dovrà essere compilata con i dati<br>del 'rappresentante legale/socio<br>amministratore' del 'garante/terzo datore'.<br>Se il 'garante/terzo datore' è una 'persona<br>fisica', il campo deve essere impostato a<br>'0' e la presente sezione non deve essere<br>compilata.<br>|
|12|Codice fiscale<br>versante/firmatario**|`94`|`16`|AN|<br>Se Flag versante/firmatario è uguale a 1 è<br>obbligatorio e deve essere formalmente<br>corretto|



8


SPECIFICHE TECNICHE PER LA TRASMISSIONE TELEMATICA DEI MODELLI F24 DA
PARTE DEI CONTRIBUENTI









































|RECORD DI TIPO "M": Dati anagrafici F24|Col2|Col3|Col4|Col5|Col6|
|---|---|---|---|---|---|
|**CAMPO**<br>|**DESCRIZIONE**<br>|**POSIZIONE **|**CONFIGURAZIONE**<br>|**CONFIGURAZIONE**<br>|**CONTROLLI BLOCCANTI**<br>|
|13<br>|Tipo<br>versante/firmatario<br>|`110`|`1`|NU<br>|Se Flag versante/firmatario è uguale a 1,<br>può assumere uno dei seguenti valori:<br>1 - rappresentante legale o socio<br>amministratore (solo per contribuenti<br>PNF);<br>2 - genitore o tutore (solo per contribuenti<br>PF);<br>3 - curatore fallimentare;<br>7 - erede (solo per contribuenti PF).<br>|
|14<br>|Cognome<br>versante/firmatario<br>|`111`|`24`|AN<br>|<br>Se Flag versante/firmatario è uguale a 1 è<br>obbligatorio<br>|
|15<br>|<br>Nome<br>versante/firmatario<br>|`135`|`20`|AN<br>|<br>Se Flag versante/firmatario è uguale a 1 è<br>obbligatorio<br>|
|16<br>|<br>Sesso<br>versante/firmatario<br>|`155`|`1`|AN<br>|<br>Se Flag versante/firmatario è uguale a 1<br>può assumere i valori 'F' o 'M'<br>|
|17<br>|Data di nascita<br>versante/firmatario<br>|`156`|`8`|NU<br>|Se Flag versante/firmatario è uguale a 1<br>deve essere una data valida, nel formato<br>GGMMAAAA.<br>|
|18<br>|Comune o stato estero<br>di nascita<br>versante/firmatario<br>|`164`|`40`|AN<br>|<br>Se Flag versante/firmatario è uguale a 1 è<br>obbligatorio<br>|
|19<br>|<br>Sigla della provincia di<br>nascita<br>versante/firmatario<br>|`204`|`2`|AN<br>|Se Flag versante/firmatario è uguale a 1<br>deve essere la sigla di una provincia<br>italiana, con estensione alle province<br>soppresse o EE in caso di stato estero<br>|
|20<br>|Comune o Stato<br>Estero di residenza<br>anagrafica del<br>versante/firmatario<br>|`206`|`40`|AN<br>|<br>Se Flag versante/firmatario è uguale a 1 è<br>obbligatorio<br>|
|21<br>|<br>Sigla della provincia di<br>residenza anagrafica<br>del versante/firmatario<br>|`246`|`2`|AN<br>|Se Flag versante/firmatario è uguale a 1<br>deve essere la sigla di una provincia<br>italiana o EE in caso di stato estero<br>|
|22<br>|<br>C.A.P. della residenza<br>anagrafica del<br>versante/firmatario<br>|`248`|`5`|NU<br>|<br>Se Flag versante/firmatario è uguale a 1 è<br>obbligatorio<br>|
|23|<br>Indirizzo, frazione, via<br>e numero civico della<br>residenza anagrafica<br>del versante/firmatario|`253`|`35`|AN|Se Flag versante/firmatario è uguale a 1 è<br>obbligatorio|
|<br>**Residenza anagrafica del contribuente (obbligatoria)**<br> <br> <br> <br>|<br>**Residenza anagrafica del contribuente (obbligatoria)**<br> <br> <br> <br>|<br>**Residenza anagrafica del contribuente (obbligatoria)**<br> <br> <br> <br>|<br>**Residenza anagrafica del contribuente (obbligatoria)**<br> <br> <br> <br>|<br>**Residenza anagrafica del contribuente (obbligatoria)**<br> <br> <br> <br>|<br>**Residenza anagrafica del contribuente (obbligatoria)**<br> <br> <br> <br>|
|24<br>|Comune o Stato<br>Estero di residenza<br>anagrafica o di<br>domicilio fiscale del<br>contribuente<br>|`288`|`40`|AN<br>|Obbligatorio<br>|
|25<br>|<br>Sigla della provincia di<br>residenza anagrafica<br>o di domicilio fiscale<br>del contribuente<br>|`328`|`2`|AN<br>|Deve essere la sigla di una provincia<br>italiana o EE in caso di stato estero<br>|
|26|<br>C.A.P. della residenza<br>anagrafica o del<br>domicilio fiscale del<br>contribuente|`330`|`5`|NU|Obbligatorio|


9


SPECIFICHE TECNICHE PER LA TRASMISSIONE TELEMATICA DEI MODELLI F24 DA
PARTE DEI CONTRIBUENTI
















|RECORD DI TIPO "M": Dati anagrafici F24|Col2|Col3|Col4|Col5|Col6|
|---|---|---|---|---|---|
|**CAMPO**<br>|**DESCRIZIONE**<br>|**POSIZIONE **|**CONFIGURAZIONE**<br>|**CONFIGURAZIONE**<br>|**CONTROLLI BLOCCANTI**<br>|
|27<br>|Indirizzo, frazione, via<br>e numero civico della<br>residenza anagrafica<br>o del domicilio fiscale<br>del contribuente<br>|`335`|`35`|AN<br>|Obbligatorio<br>|
|28<br>|<br>Telefono - Prefisso e<br>numero<br>|`370`|`12`|AN<br>|Facoltativo, se ne consiglia l'indicazione<br>per la ricezione di eventuali comunicazioni<br>urgenti da parte dell'Amministrazione<br>Finanziaria<br>|
|29|Filler|`382`|`56`|AN|<br>Impostare a spazi|
|**Dati anagrafici del contribuente persona fisica**<br> <br> <br> <br>|**Dati anagrafici del contribuente persona fisica**<br> <br> <br> <br>|**Dati anagrafici del contribuente persona fisica**<br> <br> <br> <br>|**Dati anagrafici del contribuente persona fisica**<br> <br> <br> <br>|**Dati anagrafici del contribuente persona fisica**<br> <br> <br> <br>|**Dati anagrafici del contribuente persona fisica**<br> <br> <br> <br>|
|30<br>|Cognome<br>|`438`|`24`|AN<br>|Se contribuente è una persona fisica è<br>obbligatorio<br>|
|31<br>|Nome<br>|`462`|`20`|AN<br>|<br>Se contribuente è una persona fisica è<br>obbligatorio<br>|
|32<br>|Data di nascita<br>|`482`|`8`|NU<br>|<br>Se contribuente è una persona fisica deve<br>essere una data valida, nel formato<br>GGMMAAAA.<br>|
|33<br>|Sesso<br>|`490`|`1`|AN<br>|<br>Se contribuente è una persona fisica può<br>assumere i valori 'F' o 'M'<br>|
|34<br>|Comune o stato estero<br>di nascita<br>|`491`|`25`|AN<br>|Se contribuente è una persona fisica è<br>obbligatorio<br>|
|35|<br>Provincia di nascita|`516`|`2`|AN|<br>Se contribuente è una persona fisica deve<br>essere la sigla di una provincia italiana,<br>con estensione alle province soppresse o<br>EE in caso di stato estero|
|<br>**Dati anagrafici del contribuente persona non fisica**<br> <br> <br> <br>|<br>**Dati anagrafici del contribuente persona non fisica**<br> <br> <br> <br>|<br>**Dati anagrafici del contribuente persona non fisica**<br> <br> <br> <br>|<br>**Dati anagrafici del contribuente persona non fisica**<br> <br> <br> <br>|<br>**Dati anagrafici del contribuente persona non fisica**<br> <br> <br> <br>|<br>**Dati anagrafici del contribuente persona non fisica**<br> <br> <br> <br>|
|36|Denominazione|`518`|`55`|AN|Se contribuente è una persona non fisica<br>è obbligatoria|
|<br>**Identificazione del coobbligato**<br> <br> <br> <br>|<br>**Identificazione del coobbligato**<br> <br> <br> <br>|<br>**Identificazione del coobbligato**<br> <br> <br> <br>|<br>**Identificazione del coobbligato**<br> <br> <br> <br>|<br>**Identificazione del coobbligato**<br> <br> <br> <br>|<br>**Identificazione del coobbligato**<br> <br> <br> <br>|
|37<br>|Codice Identificativo<br>|`573`|`2`|AN<br>|Se il il "Tipo Versante" (campo 13)<br>assume il valore 0 (zero) oppure 1, nei<br>casi previsti può assumere uno dei valori<br>presenti nella tabella dei "Codici<br>Identificativi", ad eccezione dei codici 02,<br>03 e 07 i quali, per compatibilità con le<br>versioni precedenti, continuano ad essere<br>gestiti dal campo 13 (Tipo Versante).<br>|
|38|Codice Fiscale del<br>Coobbligato**|`575`|`16`|AN|<br>Valorizzabile obbligatoriamente ed in<br>formato corretto, solo se indicato un<br>"Codice Identificativo" (campo 37)|
|<br>**Spazio non utilizzato**<br> <br> <br> <br>|<br>**Spazio non utilizzato**<br> <br> <br> <br>|<br>**Spazio non utilizzato**<br> <br> <br> <br>|<br>**Spazio non utilizzato**<br> <br> <br> <br>|<br>**Spazio non utilizzato**<br> <br> <br> <br>|<br>**Spazio non utilizzato**<br> <br> <br> <br>|
|39|Filler|`591`|`1218`|AN|impostare a spazi|
|**Recapito di Posta Elettronica del Versante**<br> <br> <br> <br>|**Recapito di Posta Elettronica del Versante**<br> <br> <br> <br>|**Recapito di Posta Elettronica del Versante**<br> <br> <br> <br>|**Recapito di Posta Elettronica del Versante**<br> <br> <br> <br>|**Recapito di Posta Elettronica del Versante**<br> <br> <br> <br>|**Recapito di Posta Elettronica del Versante**<br> <br> <br> <br>|
|40|Indirizzo di posta<br>elettronica|`1809`|`60`|AN|Facoltativo, se ne consiglia l'indicazione,<br>qualora possibile, per la ricezione di<br>eventuali comunicazioni da parte<br>dell'Amministrazione Finanziaria|
|<br>**Dati di riepilogo della delega**<br> <br> <br> <br>|<br>**Dati di riepilogo della delega**<br> <br> <br> <br>|<br>**Dati di riepilogo della delega**<br> <br> <br> <br>|<br>**Dati di riepilogo della delega**<br> <br> <br> <br>|<br>**Dati di riepilogo della delega**<br> <br> <br> <br>|<br>**Dati di riepilogo della delega**<br> <br> <br> <br>|
|41|Valuta|`1869`|`4`|AN|Vale sempre 'EURO'|



10


SPECIFICHE TECNICHE PER LA TRASMISSIONE TELEMATICA DEI MODELLI F24 DA
PARTE DEI CONTRIBUENTI

|RECORD DI TIPO "M": Dati anagrafici F24|Col2|Col3|Col4|Col5|Col6|
|---|---|---|---|---|---|
|**CAMPO**<br>|**DESCRIZIONE**<br>|**POSIZIONE **|**CONFIGURAZIONE**<br>|**CONFIGURAZIONE**<br>|**CONTROLLI BLOCCANTI**<br>|
|42<br>|Saldo totale a debito<br>|`1873`|`15`|AN<br>|Saldo totale con i separatori di migliaia e<br>due decimali dopo la virgola, congruente<br>con la somma dei campi "Saldo finale<br>modello F24" di tutti i Record V<br>appartenenti al presente pagamento.<br>NB.: In caso di saldo a zero indicare 0,00<br>allineato a sinistra.<br>    Nel caso in cui il valore da indicare<br>superi la lunghezza massima di 15<br>caratteri, potranno essere omessi i<br>separatori di migliaia mantenendo<br>esclusivamente la virgola decimale.<br>|
|43|Data di versamento|`1888`|`10`|AN|<br>Obbligatoria e valida nel formato GG-MM-<br>AAAA|
|<br>**Ultimi tre caratteri di controllo**<br> <br> <br> <br>|<br>**Ultimi tre caratteri di controllo**<br> <br> <br> <br>|<br>**Ultimi tre caratteri di controllo**<br> <br> <br> <br>|<br>**Ultimi tre caratteri di controllo**<br> <br> <br> <br>|<br>**Ultimi tre caratteri di controllo**<br> <br> <br> <br>|<br>**Ultimi tre caratteri di controllo**<br> <br> <br> <br>|
|44<br>|Filler<br>|`1898`|`1`|AN<br>|Vale sempre "A"<br>|
|45|Filler|`1899`|`2`|AN|Impostare i valori esadecimali '0D' e '0A'<br>(caratteri ASCII 'CR' e 'LF').|



11


SPECIFICHE TECNICHE PER LA TRASMISSIONE TELEMATICA DEI MODELLI F24 DA
PARTE DEI CONTRIBUENTI











|RECORD DI TIPO "V": Dati contabili F24 (modello con Sezione ICI) ****|Col2|Col3|Col4|Col5|Col6|
|---|---|---|---|---|---|
|**CAMPO**<br>|**DESCRIZIONE**<br>|**POSIZIONE **|**CONFIGURAZIONE**<br>|**CONFIGURAZIONE**<br>|**CONTROLLI BLOCCANTI**<br>|
|1 <br>|Tipo record<br>|`1 `|`1`|AN<br>|Vale sempre "V"<br>|
|2 <br>|Codice fiscale contribuente**<br>|`2 `|`16`|AN<br>|Obbligatorio, formalmente corretto<br>e congruente con il valore indicato<br>sul record M che lo precede<br>|
|3 <br>|Progressivo modulo<br>|`18`|`8`|NU<br>|<br>Progressivo invio all'interno del<br>flusso, congruente con il valore<br>indicato sul record M che lo<br>precede<br>|
|4 <br>|Spazio a disposizione<br>dell'utente<br>|`26`|`3`|AN<br>|<br> <br>|
|5 <br>|<br>Filler<br>|`29`|`25`|AN<br>|impostare a spazi<br>|
|6 <br>|Spazio a disposizione<br>dell'utente per l'identificazione<br>del modello F24<br>|`54`|`20`|AN<br>|<br>|
|7|<br>Filler|`74`|`16`|AN|impostare a spazi|
|**Identificazione modello**<br> <br> <br> <br>|**Identificazione modello**<br> <br> <br> <br>|**Identificazione modello**<br> <br> <br> <br>|**Identificazione modello**<br> <br> <br> <br>|**Identificazione modello**<br> <br> <br> <br>|**Identificazione modello**<br> <br> <br> <br>|
|8|<br>TIPO MODELLO|<br>`90`|<br>`1`|<br>AN|Vale sempre '3' (modello con<br>sezione ICI)|
|<br>**Sezione Erario**|<br>**Sezione Erario**|<br>**Sezione Erario**|<br>**Sezione Erario**|<br>**Sezione Erario**|<br>**Sezione Erario**|
|**CAMPO**|**DESCRIZIONE**|**POSIZIONE **|**CONFIGURAZIONE**|**CONFIGURAZIONE**|**CONTROLLI BLOCCANTI**|
|**Riga 1**<br> <br> <br> <br>|**Riga 1**<br> <br> <br> <br>|**Riga 1**<br> <br> <br> <br>|**Riga 1**<br> <br> <br> <br>|**Riga 1**<br> <br> <br> <br>|**Riga 1**<br> <br> <br> <br>|
|9 <br>|Codice tributo<br>|`91`|`4`|AN<br>|Vedi tabella Tributi Erariali validi<br>alla data di versamento (CAMPO<br>213)<br>|
|10<br>|Rateazione/Regione/Provinci<br>a <br>|`95`|`4`|AN<br>|<br>Vedi formalismo su tabella tributi;<br>Nel caso sia prevista l'indicazione<br>di un codice regione o di una sigla<br>provincia, occorre impostare nei<br>primi due byte a sinistra 00<br>(zero+zero) e nei restanti due byte<br>a destra il codice previsto, avendo<br>cura di indicare i codici numerici<br>minori di 10 con lo 0 (zero) iniziale<br>(es. 0001=Regione Abruzzo,<br>00RM=Provincia di Roma)<br>|
|11<br>|Anno di Riferimento<br>|`99`|`4`|NU<br>|<br>Se è richiesta indicazione<br>dell'anno il formato è AAAA,<br>altrimenti vale 0000<br>|
|12<br>|Codice ufficio finanziario *<br>|`103`|`3`|AN<br>|<br>Vedi tabella codici degli Uffici<br>Finanziari relativi al tipo ufficio: U,<br>I, V e K. Esso è indicabile su di<br>una sola riga all'interno della<br>sezione erario.<br>|
|13<br>|Codice atto *<br>|`106`|`11`|NU<br>|<br>Se richiesto è obbligatorio e<br>corrisponde all'identificativo<br>dell'atto attribuito dall'ente<br>percettore. Esso è indicabile su di<br>una sola riga all'interno della<br>sezione erario.<br>|
|14|Importo a debito|`117`|`15`|NU|<br>Se ammesso, congruentemente<br>con il formalismo previsto per il<br>tributo indicato, è obbligatorio in<br>alternativa all'importo a credito|


12


SPECIFICHE TECNICHE PER LA TRASMISSIONE TELEMATICA DEI MODELLI F24 DA
PARTE DEI CONTRIBUENTI

|RECORD DI TIPO "V": Dati contabili F24 (modello con Sezione ICI) ****|Col2|Col3|Col4|Col5|Col6|
|---|---|---|---|---|---|
|**CAMPO**<br>|**DESCRIZIONE**<br>|**POSIZIONE **|**CONFIGURAZIONE**<br>|**CONFIGURAZIONE**<br>|**CONTROLLI BLOCCANTI**<br>|
|15|Importo a credito|`132`|`15`|NU|Se ammesso, congruentemente<br>con il formalismo previsto per il<br>tributo indicato, è obbligatorio in<br>alternativa all'importo a debito|
|<br>**Riga 2**<br> <br> <br> <br>|<br>**Riga 2**<br> <br> <br> <br>|<br>**Riga 2**<br> <br> <br> <br>|<br>**Riga 2**<br> <br> <br> <br>|<br>**Riga 2**<br> <br> <br> <br>|<br>**Riga 2**<br> <br> <br> <br>|
|16<br>|Codice tributo<br>|`147`|`4`|AN<br>|Vedi omonimo campo della "Riga<br>1".<br>|
|17<br>|Rateazione/Regione/Provinci<br>a <br>|`151`|`4`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|18<br>|<br>Anno di Riferimento<br>|`155`|`4`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|19<br>|Codice ufficio finanziario *<br>|`159`|`3`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|20<br>|Codice atto *<br>|`162`|`11`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|21<br>|Importo a debito<br>|`173`|`15`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|22|Importo a credito|`188`|`15`|NU|<br>Vedi omonimo campo della "Riga<br>1".|
|<br>**Riga 3**<br> <br> <br> <br>|<br>**Riga 3**<br> <br> <br> <br>|<br>**Riga 3**<br> <br> <br> <br>|<br>**Riga 3**<br> <br> <br> <br>|<br>**Riga 3**<br> <br> <br> <br>|<br>**Riga 3**<br> <br> <br> <br>|
|23<br>|Codice tributo<br>|`203`|`4`|AN<br>|Vedi omonimo campo della "Riga<br>1".<br>|
|24<br>|Rateazione/Regione/Provinci<br>a <br>|`207`|`4`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|25<br>|<br>Anno di Riferimento<br>|`211`|`4`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|26<br>|Codice ufficio finanziario *<br>|`215`|`3`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|27<br>|Codice atto *<br>|`218`|`11`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|28<br>|Importo a debito<br>|`229`|`15`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|29|Importo a credito|`244`|`15`|NU|<br>Vedi omonimo campo della "Riga<br>1".|
|<br>**Riga 4**<br> <br> <br> <br>|<br>**Riga 4**<br> <br> <br> <br>|<br>**Riga 4**<br> <br> <br> <br>|<br>**Riga 4**<br> <br> <br> <br>|<br>**Riga 4**<br> <br> <br> <br>|<br>**Riga 4**<br> <br> <br> <br>|
|30<br>|Codice tributo<br>|`259`|`4`|AN<br>|Vedi omonimo campo della "Riga<br>1".<br>|
|31<br>|Rateazione/Regione/Provinci<br>a <br>|`263`|`4`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|32<br>|<br>Anno di Riferimento<br>|`267`|`4`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|33<br>|Codice ufficio finanziario *<br>|`271`|`3`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|34<br>|Codice atto *<br>|`274`|`11`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|35<br>|Importo a debito<br>|`285`|`15`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|36|Importo a credito|`300`|`15`|NU|<br>Vedi omonimo campo della "Riga<br>1".|
|<br>**Riga 5**<br> <br> <br> <br>|<br>**Riga 5**<br> <br> <br> <br>|<br>**Riga 5**<br> <br> <br> <br>|<br>**Riga 5**<br> <br> <br> <br>|<br>**Riga 5**<br> <br> <br> <br>|<br>**Riga 5**<br> <br> <br> <br>|
|37<br>|Codice tributo<br>|`315`|`4`|AN<br>|Vedi omonimo campo della "Riga<br>1".<br>|
|38<br>|Rateazione/Regione/Provinci<br>a <br>|`319`|`4`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|39|<br>Anno di Riferimento|`323`|`4`|NU|<br>Vedi omonimo campo della "Riga<br>1".|



13


SPECIFICHE TECNICHE PER LA TRASMISSIONE TELEMATICA DEI MODELLI F24 DA
PARTE DEI CONTRIBUENTI

|RECORD DI TIPO "V": Dati contabili F24 (modello con Sezione ICI) ****|Col2|Col3|Col4|Col5|Col6|
|---|---|---|---|---|---|
|**CAMPO**<br>|**DESCRIZIONE**<br>|**POSIZIONE **|**CONFIGURAZIONE**<br>|**CONFIGURAZIONE**<br>|**CONTROLLI BLOCCANTI**<br>|
|40<br>|Codice ufficio finanziario *<br>|`327`|`3`|AN<br>|Vedi omonimo campo della "Riga<br>1".<br>|
|41<br>|Codice atto *<br>|`330`|`11`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|42<br>|Importo a debito<br>|`341`|`15`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|43|Importo a credito|`356`|`15`|NU|<br>Vedi omonimo campo della "Riga<br>1".|
|<br>**Riga 6**<br> <br> <br> <br>|<br>**Riga 6**<br> <br> <br> <br>|<br>**Riga 6**<br> <br> <br> <br>|<br>**Riga 6**<br> <br> <br> <br>|<br>**Riga 6**<br> <br> <br> <br>|<br>**Riga 6**<br> <br> <br> <br>|
|44<br>|Codice tributo<br>|`371`|`4`|AN<br>|Vedi omonimo campo della "Riga<br>1".<br>|
|45<br>|Rateazione/Regione/Provinci<br>a <br>|`375`|`4`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|46<br>|<br>Anno di Riferimento<br>|`379`|`4`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|47<br>|Codice ufficio finanziario *<br>|`383`|`3`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|48<br>|Codice atto *<br>|`386`|`11`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|49<br>|Importo a debito<br>|`397`|`15`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|50|Importo a credito|`412`|`15`|NU|<br>Vedi omonimo campo della "Riga<br>1".|
|<br>**Totali Sezione Erario**<br> <br> <br> <br>|<br>**Totali Sezione Erario**<br> <br> <br> <br>|<br>**Totali Sezione Erario**<br> <br> <br> <br>|<br>**Totali Sezione Erario**<br> <br> <br> <br>|<br>**Totali Sezione Erario**<br> <br> <br> <br>|<br>**Totali Sezione Erario**<br> <br> <br> <br>|
|51<br>|Totale a debito<br>|`427`|`15`|NU<br>|Deve corrispondere alla somma<br>dei campi "Importo a debito" della<br>presente sezione<br>|
|52<br>|Totale a credito<br>|`442`|`15`|NU<br>|<br>Deve corrispondere alla somma<br>dei campi "Importo a credito" della<br>presente sezione<br>|
|53<br>|Segno saldo<br>|`457`|`1`|AN<br>|<br>Può assumere i seguenti valori:<br>" " (spazio) se la sezione non è<br>utilizzata;<br>"N" se il totale credito è superiore<br>al totale debito;<br>"P" se il totale debito è superiore o<br>uguale al totale credito.<br>|
|54|Saldo debito - credito|`458`|`15`|NU|<br>congruente con la differenza, in<br>valore assoluto, del debito meno il<br>credito|
|<br>**Sezione INPS**|<br>**Sezione INPS**|<br>**Sezione INPS**|<br>**Sezione INPS**|<br>**Sezione INPS**|<br>**Sezione INPS**|
|**CAMPO**|**DESCRIZIONE**|<br>**POSIZIONE **|<br> **CONFIGURAZIONE**|<br> **CONFIGURAZIONE**|**CONTROLLI BLOCCANTI**|
|**Riga 1**<br> <br> <br> <br>|**Riga 1**<br> <br> <br> <br>|**Riga 1**<br> <br> <br> <br>|**Riga 1**<br> <br> <br> <br>|**Riga 1**<br> <br> <br> <br>|**Riga 1**<br> <br> <br> <br>|
|55<br>|Codice sede<br>|`473`|`4`|NU<br>|Obbligatorio, deve essere un<br>codice presente sulla tabella SEDI<br>INPS<br>|
|56<br>|Causale contributo<br>|`477`|`4`|AN<br>|<br>Obbligatorio, deve essere un<br>codice presente sulla tabella<br>CAUSALI CONTRIBUTO<br>|
|57|Matricola INPS **|`481`|`17`|AN|<br>Dipendente dal formalismo<br>previsto per la causale indicata,<br>come descritto sul documento<br>"Tabella formati matricole e codici"|



14


SPECIFICHE TECNICHE PER LA TRASMISSIONE TELEMATICA DEI MODELLI F24 DA
PARTE DEI CONTRIBUENTI

|RECORD DI TIPO "V": Dati contabili F24 (modello con Sezione ICI) ****|Col2|Col3|Col4|Col5|Col6|
|---|---|---|---|---|---|
|**CAMPO**<br>|**DESCRIZIONE**<br>|**POSIZIONE **|**CONFIGURAZIONE**<br>|**CONFIGURAZIONE**<br>|**CONTROLLI BLOCCANTI**<br>|
|58<br>|Periodo di riferimento da<br>|`498`|`6`|NU<br>|Congruente con il formalismo<br>previsto per la causale indicata e<br>qualora ammesso dovrà essere<br>indicato nel formato MMAAAA<br>|
|59<br>|Periodo di riferimento a<br>|`504`|`6`|NU<br>|<br>Congruente con il formalismo<br>previsto per la causale indicata e<br>qualora ammesso dovrà essere<br>indicato nel formato MMAAAA<br>|
|60<br>|Importo a debito<br>|`510`|`15`|NU<br>|<br>Se ammesso, congruentemente<br>con il formalismo previsto per il<br>tributo indicato, è obbligatorio in<br>alternativa all'importo a credito<br>|
|61|Importo a credito|`525`|`15`|NU|<br>Se ammesso, congruentemente<br>con il formalismo previsto per il<br>tributo indicato, è obbligatorio in<br>alternativa all'importo a debito|
|<br>**Riga 2**<br> <br> <br> <br>|<br>**Riga 2**<br> <br> <br> <br>|<br>**Riga 2**<br> <br> <br> <br>|<br>**Riga 2**<br> <br> <br> <br>|<br>**Riga 2**<br> <br> <br> <br>|<br>**Riga 2**<br> <br> <br> <br>|
|62<br>|Codice sede<br>|`540`|`4`|NU<br>|Vedi omonimo campo della "Riga<br>1".<br>|
|63<br>|Causale contributo<br>|`544`|`4`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|64<br>|Matricola INPS **<br>|`548`|`17`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|65<br>|Periodo di riferimento da<br>|`565`|`6`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|66<br>|Periodo di riferimento a<br>|`571`|`6`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|67<br>|Importo a debito<br>|`577`|`15`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|68|Importo a credito|`592`|`15`|NU|<br>Vedi omonimo campo della "Riga<br>1".|
|<br>**Riga 3**<br> <br> <br> <br>|<br>**Riga 3**<br> <br> <br> <br>|<br>**Riga 3**<br> <br> <br> <br>|<br>**Riga 3**<br> <br> <br> <br>|<br>**Riga 3**<br> <br> <br> <br>|<br>**Riga 3**<br> <br> <br> <br>|
|69<br>|Codice sede<br>|`607`|`4`|NU<br>|Vedi omonimo campo della "Riga<br>1".<br>|
|70<br>|Causale contributo<br>|`611`|`4`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|71<br>|Matricola INPS **<br>|`615`|`17`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|72<br>|Periodo di riferimento da<br>|`632`|`6`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|73<br>|Periodo di riferimento a<br>|`638`|`6`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|74<br>|Importo a debito<br>|`644`|`15`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|75|Importo a credito|`659`|`15`|NU|<br>Vedi omonimo campo della "Riga<br>1".|
|<br>**Riga 4**<br> <br> <br> <br>|<br>**Riga 4**<br> <br> <br> <br>|<br>**Riga 4**<br> <br> <br> <br>|<br>**Riga 4**<br> <br> <br> <br>|<br>**Riga 4**<br> <br> <br> <br>|<br>**Riga 4**<br> <br> <br> <br>|
|76<br>|Codice sede<br>|`674`|`4`|NU<br>|Vedi omonimo campo della "Riga<br>1".<br>|
|77<br>|Causale contributo<br>|`678`|`4`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|78<br>|Matricola INPS **<br>|`682`|`17`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|79<br>|Periodo di riferimento da<br>|`699`|`6`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|80|Periodo di riferimento a|`705`|`6`|NU|<br>Vedi omonimo campo della "Riga<br>1".|



15


SPECIFICHE TECNICHE PER LA TRASMISSIONE TELEMATICA DEI MODELLI F24 DA
PARTE DEI CONTRIBUENTI

|RECORD DI TIPO "V": Dati contabili F24 (modello con Sezione ICI) ****|Col2|Col3|Col4|Col5|Col6|
|---|---|---|---|---|---|
|**CAMPO**<br>|**DESCRIZIONE**<br>|**POSIZIONE **|**CONFIGURAZIONE**<br>|**CONFIGURAZIONE**<br>|**CONTROLLI BLOCCANTI**<br>|
|81<br>|Importo a debito<br>|`711`|`15`|NU<br>|Vedi omonimo campo della "Riga<br>1".<br>|
|82|Importo a credito|`726`|`15`|NU|<br>Vedi omonimo campo della "Riga<br>1".|
|<br>**Totali Sezione INPS**<br> <br> <br> <br>|<br>**Totali Sezione INPS**<br> <br> <br> <br>|<br>**Totali Sezione INPS**<br> <br> <br> <br>|<br>**Totali Sezione INPS**<br> <br> <br> <br>|<br>**Totali Sezione INPS**<br> <br> <br> <br>|<br>**Totali Sezione INPS**<br> <br> <br> <br>|
|83<br>|Totale a debito<br>|`741`|`15`|NU<br>|Deve corrispondere alla somma<br>dei campi "Importo a debito" della<br>presente sezione<br>|
|84<br>|Totale a credito<br>|`756`|`15`|NU<br>|<br>Deve corrispondere alla somma<br>dei campi "Importo a credito" della<br>presente sezione<br>|
|85<br>|Segno saldo<br>|`771`|`1`|AN<br>|<br>Può assumere i seguenti valori:<br>" " (spazio) se la sezione non è<br>utilizzata;<br>"N" se il totale credito è superiore<br>al totale debito;<br>"P" se il totale debito è superiore o<br>uguale al totale credito.<br>|
|86|Saldo debito - credito|`772`|`15`|NU|<br>congruente con la differenza, in<br>valore assoluto, del debito meno il<br>credito|
|<br>**Sezione Regioni**|<br>**Sezione Regioni**|<br>**Sezione Regioni**|<br>**Sezione Regioni**|<br>**Sezione Regioni**|<br>**Sezione Regioni**|
|**CAMPO**|**DESCRIZIONE**|**POSIZIONE **|**CONFIGURAZIONE**|**CONFIGURAZIONE**|**CONTROLLI BLOCCANTI**|
|**Riga 1**<br> <br> <br> <br>|**Riga 1**<br> <br> <br> <br>|**Riga 1**<br> <br> <br> <br>|**Riga 1**<br> <br> <br> <br>|**Riga 1**<br> <br> <br> <br>|**Riga 1**<br> <br> <br> <br>|
|87<br>|Codice regione<br>|`787`|`2`|NU<br>|Vedi tabella T0 Codici delle<br>Regione e delle Province<br>Autonome<br>|
|88<br>|Codice tributo<br>|`789`|`4`|AN<br>|<br>Vedi tabella Tributi Regionali validi<br>alla data di versamento (CAMPO<br>213)<br>|
|89<br>|Rateazione<br>|`793`|`4`|AN<br>|<br>Nel formato previsto per il tributo<br>indicato<br>|
|90<br>|Anno riferimento<br>|`797`|`4`|NU<br>|<br>Se è richiesta indicazione<br>dell'anno il formato è AAAA,<br>altrimenti vale 0000<br>|
|91<br>|Importo a debito<br>|`801`|`15`|NU<br>|<br>Se ammesso, congruentemente<br>con il formalismo previsto per il<br>tributo indicato, è obbligatorio in<br>alternativa all'importo a credito<br>|
|92|Importo a credito|`816`|`15`|NU|<br>Se ammesso, congruentemente<br>con il formalismo previsto per il<br>tributo indicato, è obbligatorio in<br>alternativa all'importo a debito|
|<br>**Riga 2**<br> <br> <br> <br>|<br>**Riga 2**<br> <br> <br> <br>|<br>**Riga 2**<br> <br> <br> <br>|<br>**Riga 2**<br> <br> <br> <br>|<br>**Riga 2**<br> <br> <br> <br>|<br>**Riga 2**<br> <br> <br> <br>|
|93<br>|Codice regione 2°<br>|`831`|`2`|NU<br>|Vedi omonimo campo della "Riga<br>1".<br>|
|94<br>|Codice tributo<br>|`833`|`4`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|95<br>|Rateazione<br>|`837`|`4`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|96<br>|Anno riferimento<br>|`841`|`4`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|97<br>|Importo a debito<br>|`845`|`15`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|98|Importo a credito|`860`|`15`|NU|<br>Vedi omonimo campo della "Riga<br>1".|



16


SPECIFICHE TECNICHE PER LA TRASMISSIONE TELEMATICA DEI MODELLI F24 DA
PARTE DEI CONTRIBUENTI

|RECORD DI TIPO "V": Dati contabili F24 (modello con Sezione ICI) ****|Col2|Col3|Col4|Col5|Col6|
|---|---|---|---|---|---|
|**CAMPO**|**DESCRIZIONE**|**POSIZIONE **|**CONFIGURAZIONE**|**CONFIGURAZIONE**|**CONTROLLI BLOCCANTI**|
|**Riga 3**<br> <br> <br> <br>|**Riga 3**<br> <br> <br> <br>|**Riga 3**<br> <br> <br> <br>|**Riga 3**<br> <br> <br> <br>|**Riga 3**<br> <br> <br> <br>|**Riga 3**<br> <br> <br> <br>|
|99<br>|Codice regione 3°<br>|`875`|`2`|NU<br>|Vedi omonimo campo della "Riga<br>1".<br>|
|100<br>|Codice tributo<br>|`877`|`4`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|101<br>|Rateazione<br>|`881`|`4`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|102<br>|Anno riferimento<br>|`885`|`4`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|103<br>|Importo a debito<br>|`889`|`15`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|104|Importo a credito|`904`|`15`|NU|<br>Vedi omonimo campo della "Riga<br>1".|
|<br>**Riga 4**<br> <br> <br> <br>|<br>**Riga 4**<br> <br> <br> <br>|<br>**Riga 4**<br> <br> <br> <br>|<br>**Riga 4**<br> <br> <br> <br>|<br>**Riga 4**<br> <br> <br> <br>|<br>**Riga 4**<br> <br> <br> <br>|
|105<br>|Codice regione 4°<br>|`919`|`2`|NU<br>|Vedi omonimo campo della "Riga<br>1".<br>|
|106<br>|Codice tributo<br>|`921`|`4`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|107<br>|Rateazione<br>|`925`|`4`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|108<br>|Anno riferimento<br>|`929`|`4`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|109<br>|Importo a debito<br>|`933`|`15`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|110|Importo a credito|`948`|`15`|NU|<br>Vedi omonimo campo della "Riga<br>1".|
|<br>**Totali Sezione Regioni**<br> <br> <br> <br>|<br>**Totali Sezione Regioni**<br> <br> <br> <br>|<br>**Totali Sezione Regioni**<br> <br> <br> <br>|<br>**Totali Sezione Regioni**<br> <br> <br> <br>|<br>**Totali Sezione Regioni**<br> <br> <br> <br>|<br>**Totali Sezione Regioni**<br> <br> <br> <br>|
|111<br>|Totale a debito<br>|`963`|`15`|NU<br>|Deve corrispondere alla somma<br>dei campi "Importo a debito" della<br>presente sezione<br>|
|112<br>|Totale a credito<br>|`978`|`15`|NU<br>|<br>Deve corrispondere alla somma<br>dei campi "Importo a credito" della<br>presente sezione<br>|
|113<br>|Segno saldo<br>|`993`|`1`|AN<br>|<br>Può assumere i seguenti valori:<br>" " (spazio) se la sezione non è<br>utilizzata;<br>"N" se il totale credito è superiore<br>al totale debito;<br>"P" se il totale debito è superiore o<br>uguale al totale credito.<br>|
|114|Saldo debito - credito|`994`|`15`|NU|<br>congruente con la differenza, in<br>valore assoluto, del debito meno il<br>credito|
|<br>**Sezione ICI ed Altri Tributi Locali**|<br>**Sezione ICI ed Altri Tributi Locali**|<br>**Sezione ICI ed Altri Tributi Locali**|<br>**Sezione ICI ed Altri Tributi Locali**|<br>**Sezione ICI ed Altri Tributi Locali**|<br>**Sezione ICI ed Altri Tributi Locali**|
|**CAMPO**|<br>**DESCRIZIONE**|<br>**POSIZIONE **|<br> **CONFIGURAZIONE**|<br> **CONFIGURAZIONE**|<br>**CONTROLLI BLOCCANTI**|
|**Riga 1**<br> <br> <br> <br>|**Riga 1**<br> <br> <br> <br>|**Riga 1**<br> <br> <br> <br>|**Riga 1**<br> <br> <br> <br>|**Riga 1**<br> <br> <br> <br>|**Riga 1**<br> <br> <br> <br>|
|115<br>|Codice ente/prov/Comune<br>|`1009`|`4`|AN<br>|Vedi tabella Codici Enti Locali,<br>Sigle Provincia o Codici catastali<br>del Comune in relazione al Codice<br>Tributo indicato (CAMPO 122)<br>|
|116<br>|Flag Ravvedimento Operoso<br>|`1013`|`1`|NU<br>|<br>(solo per tributi ICI) vale 1 se SI<br>|
|117<br>|Flag Immobili Variati<br>|`1014`|`1`|NU<br>|(solo per tributi ICI) vale 1 se SI<br>|
|118<br>|Flag Acconto<br>|`1015`|`1`|NU<br>|(solo per tributi ICI) vale 1 se SI<br>|
|119|Flag Saldo|`1016`|`1`|NU|(solo per tributi ICI) vale 1 se SI|



17


SPECIFICHE TECNICHE PER LA TRASMISSIONE TELEMATICA DEI MODELLI F24 DA
PARTE DEI CONTRIBUENTI

|RECORD DI TIPO "V": Dati contabili F24 (modello con Sezione ICI) ****|Col2|Col3|Col4|Col5|Col6|
|---|---|---|---|---|---|
|**CAMPO**<br>|**DESCRIZIONE**<br>|**POSIZIONE **|**CONFIGURAZIONE**<br>|**CONFIGURAZIONE**<br>|**CONTROLLI BLOCCANTI**<br>|
|120<br>|Numero Immobili<br>|`1017`|`3`|NU<br>|(solo per tributi ICI) se richiesto è<br>obbligatorio<br>|
|121<br>|Detrazione abitazione<br>principale ***<br>|`1020`|`15`|NU<br>|<br>Congruente al formalismo previsto<br>per il tributo indicato, se richiesto è<br>obbligatorio. Esso è indicabile su<br>di una sola riga all'interno della<br>sezione Enti Locali.<br>|
|122<br>|Codice tributo<br>|`1035`|`4`|AN<br>|<br>Vedi tabella Tributi per Enti Locali<br>|
|123<br>|Rateazione<br>|`1039`|`4`|AN<br>|Congruente con il formalismo<br>relativo al codice tributo indicato<br>|
|124<br>|Anno riferimento<br>|`1043`|`4`|NU<br>|<br>Se è richiesta indicazione<br>dell'anno il formato è AAAA,<br>altrimenti vale 0000<br>|
|125<br>|Importo a debito<br>|`1047`|`15`|NU<br>|<br>Se ammesso, congruentemente al<br>formalismo previsto per il tributo<br>indicato, è obbligatorio in<br>alternativa all'importo a credito<br>|
|126|Importo a credito|`1062`|`15`|NU|<br>Se ammesso, congruentemente al<br>formalismo previsto per il tributo<br>indicato, è obbligatorio in<br>alternativa all'importo a debito|
|<br>**Riga 2**<br> <br> <br> <br>|<br>**Riga 2**<br> <br> <br> <br>|<br>**Riga 2**<br> <br> <br> <br>|<br>**Riga 2**<br> <br> <br> <br>|<br>**Riga 2**<br> <br> <br> <br>|<br>**Riga 2**<br> <br> <br> <br>|
|127<br>|Codice ente/prov/Comune<br>|`1077`|`4`|AN<br>|Vedi omonimo campo della "Riga<br>1".<br>|
|128<br>|Flag Ravvedimento Operoso<br>|`1081`|`1`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|129<br>|Flag Immobili Variati<br>|`1082`|`1`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|130<br>|Flag Acconto<br>|`1083`|`1`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|131<br>|Flag Saldo<br>|`1084`|`1`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|132<br>|Numero Immobili<br>|`1085`|`3`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|133<br>|Detrazione abitazione<br>principale ***<br>|`1088`|`15`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|134<br>|<br>Codice tributo<br>|`1103`|`4`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|135<br>|Rateazione<br>|`1107`|`4`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|136<br>|Anno riferimento<br>|`1111`|`4`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|137<br>|Importo a debito<br>|`1115`|`15`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|138|Importo a credito|`1130`|`15`|NU|<br>Vedi omonimo campo della "Riga<br>1".|
|<br>**Riga 3**<br> <br> <br> <br>|<br>**Riga 3**<br> <br> <br> <br>|<br>**Riga 3**<br> <br> <br> <br>|<br>**Riga 3**<br> <br> <br> <br>|<br>**Riga 3**<br> <br> <br> <br>|<br>**Riga 3**<br> <br> <br> <br>|
|139<br>|Codice ente/prov/Comune<br>|`1145`|`4`|AN<br>|Vedi omonimo campo della "Riga<br>1".<br>|
|140<br>|Flag Ravvedimento Operoso<br>|`1149`|`1`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|141<br>|Flag Immobili Variati<br>|`1150`|`1`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|142<br>|Flag Acconto<br>|`1151`|`1`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|143|Flag Saldo|`1152`|`1`|NU|<br>Vedi omonimo campo della "Riga<br>1".|



18


SPECIFICHE TECNICHE PER LA TRASMISSIONE TELEMATICA DEI MODELLI F24 DA
PARTE DEI CONTRIBUENTI

|RECORD DI TIPO "V": Dati contabili F24 (modello con Sezione ICI) ****|Col2|Col3|Col4|Col5|Col6|
|---|---|---|---|---|---|
|**CAMPO**<br>|**DESCRIZIONE**<br>|**POSIZIONE **|**CONFIGURAZIONE**<br>|**CONFIGURAZIONE**<br>|**CONTROLLI BLOCCANTI**<br>|
|144<br>|Numero Immobili<br>|`1153`|`3`|NU<br>|Vedi omonimo campo della "Riga<br>1".<br>|
|145<br>|Detrazione abitazione<br>principale ***<br>|`1156`|`15`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|146<br>|<br>Codice tributo<br>|`1171`|`4`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|147<br>|Rateazione<br>|`1175`|`4`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|148<br>|Anno riferimento<br>|`1179`|`4`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|149<br>|Importo a debito<br>|`1183`|`15`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|150|Importo a credito|`1198`|`15`|NU|<br>Vedi omonimo campo della "Riga<br>1".|
|<br>**Riga 4**<br> <br> <br> <br>|<br>**Riga 4**<br> <br> <br> <br>|<br>**Riga 4**<br> <br> <br> <br>|<br>**Riga 4**<br> <br> <br> <br>|<br>**Riga 4**<br> <br> <br> <br>|<br>**Riga 4**<br> <br> <br> <br>|
|151<br>|Codice ente/prov/Comune<br>|`1213`|`4`|AN<br>|Vedi omonimo campo della "Riga<br>1".<br>|
|152<br>|Flag Ravvedimento Operoso<br>|`1217`|`1`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|153<br>|Flag Immobili Variati<br>|`1218`|`1`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|154<br>|Flag Acconto<br>|`1219`|`1`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|155<br>|Flag Saldo<br>|`1220`|`1`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|156<br>|Numero Immobili<br>|`1221`|`3`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|157<br>|Detrazione abitazione<br>principale ***<br>|`1224`|`15`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|158<br>|<br>Codice tributo<br>|`1239`|`4`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|159<br>|Rateazione<br>|`1243`|`4`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|160<br>|Anno riferimento<br>|`1247`|`4`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|161<br>|Importo a debito<br>|`1251`|`15`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|162|Importo a credito|`1266`|`15`|NU|<br>Vedi omonimo campo della "Riga<br>1".|
|<br>**Totali Sezione ICI ed Altri Tributi Locali**<br> <br> <br> <br>|<br>**Totali Sezione ICI ed Altri Tributi Locali**<br> <br> <br> <br>|<br>**Totali Sezione ICI ed Altri Tributi Locali**<br> <br> <br> <br>|<br>**Totali Sezione ICI ed Altri Tributi Locali**<br> <br> <br> <br>|<br>**Totali Sezione ICI ed Altri Tributi Locali**<br> <br> <br> <br>|<br>**Totali Sezione ICI ed Altri Tributi Locali**<br> <br> <br> <br>|
|163<br>|Totale a debito<br>|`1281`|`15`|NU<br>|Deve corrispondere alla somma<br>dei campi "Importo a debito" della<br>presente sezione<br>|
|164<br>|Totale a credito<br>|`1296`|`15`|NU<br>|<br>Deve corrispondere alla somma<br>dei campi "Importo a credito" della<br>presente sezione<br>|
|165<br>|Segno saldo<br>|`1311`|`1`|AN<br>|<br>Può assumere i seguenti valori:<br>" " (spazio) se la sezione non è<br>utilizzata;<br>"N" se il totale credito è superiore<br>al totale debito;<br>"P" se il totale debito è superiore o<br>uguale al totale credito.<br>|
|166|Saldo debito - credito|`1312`|`15`|NU|<br>congruente con la differenza, in<br>valore assoluto, del debito meno il<br>credito|
|<br>**Sezione INAIL**|<br>**Sezione INAIL**|<br>**Sezione INAIL**|<br>**Sezione INAIL**|<br>**Sezione INAIL**|<br>**Sezione INAIL**|



19


SPECIFICHE TECNICHE PER LA TRASMISSIONE TELEMATICA DEI MODELLI F24 DA
PARTE DEI CONTRIBUENTI















|RECORD DI TIPO "V": Dati contabili F24 (modello con Sezione ICI) ****|Col2|Col3|Col4|Col5|Col6|
|---|---|---|---|---|---|
|**CAMPO**|**DESCRIZIONE**|**POSIZIONE **|**CONFIGURAZIONE**|**CONFIGURAZIONE**|**CONTROLLI BLOCCANTI**|
|**CAMPO**|**DESCRIZIONE**|**POSIZIONE **|**CONFIGURAZIONE**|**CONFIGURAZIONE**|**CONTROLLI BLOCCANTI**|
|**Riga 1**<br> <br> <br> <br>|**Riga 1**<br> <br> <br> <br>|**Riga 1**<br> <br> <br> <br>|**Riga 1**<br> <br> <br> <br>|**Riga 1**<br> <br> <br> <br>|**Riga 1**<br> <br> <br> <br>|
|167<br>|Codice sede<br>|`1327`|`5`|NU<br>|Vedi tabella Codici Sede relativi<br>alla Sezione INAIL<br>|
|168<br>|Numero Posizione<br>Assicurativa<br>|`1332`|`8`|NU<br>|<br>Obbligatoria<br>|
|169<br>|<br>Codice controllo P.A.**<br>|`1340`|`2`|NU<br>|Obbligatorio e congruente con il<br>Numero Posizione Assicurativa<br>|
|170<br>|Numero di riferimento<br>|`1342`|`6`|NU<br>|Obbligatorio<br>|
|171<br>|Causale<br>|`1348`|`1`|AN<br>|<br>|
|172<br>|Importo a debito<br>|`1349`|`15`|NU<br>|Obbligatorio in alternativa<br>all'importo a credito<br>|
|173|Importo a credito|`1364`|`15`|NU|<br>Obbligatorio in alternativa<br>all'importo a debito|
|<br>**Riga 2**<br> <br> <br> <br>|<br>**Riga 2**<br> <br> <br> <br>|<br>**Riga 2**<br> <br> <br> <br>|<br>**Riga 2**<br> <br> <br> <br>|<br>**Riga 2**<br> <br> <br> <br>|<br>**Riga 2**<br> <br> <br> <br>|
|174<br>|Codice sede 2°<br>|`1379`|`5`|NU<br>|Vedi omonimo campo della "Riga<br>1".<br>|
|175<br>|Numero Posizione<br>Assicurativa<br>|`1384`|`8`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|176<br>|<br>Codice controllo P.A.**<br>|`1392`|`2`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|177<br>|Numero di riferimento<br>|`1394`|`6`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|178<br>|Causale<br>|`1400`|`1`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|179<br>|Importo a debito<br>|`1401`|`15`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|180|Importo a credito|`1416`|`15`|NU|<br>Vedi omonimo campo della "Riga<br>1".|
|<br>**Riga 3**<br> <br> <br> <br>|<br>**Riga 3**<br> <br> <br> <br>|<br>**Riga 3**<br> <br> <br> <br>|<br>**Riga 3**<br> <br> <br> <br>|<br>**Riga 3**<br> <br> <br> <br>|<br>**Riga 3**<br> <br> <br> <br>|
|181<br>|Codice sede 3°<br>|`1431`|`5`|NU<br>|Vedi omonimo campo della "Riga<br>1".<br>|
|182<br>|Numero Posizione<br>Assicurativa<br>|`1436`|`8`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|183<br>|<br>Codice controllo P.A.**<br>|`1444`|`2`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|184<br>|Numero di riferimento<br>|`1446`|`6`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|185<br>|Causale<br>|`1452`|`1`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|186<br>|Importo a debito<br>|`1453`|`15`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|187|Importo a credito|`1468`|`15`|NU|<br>Vedi omonimo campo della "Riga<br>1".|
|<br>**Totali Sezione INAIL**<br> <br> <br> <br>|<br>**Totali Sezione INAIL**<br> <br> <br> <br>|<br>**Totali Sezione INAIL**<br> <br> <br> <br>|<br>**Totali Sezione INAIL**<br> <br> <br> <br>|<br>**Totali Sezione INAIL**<br> <br> <br> <br>|<br>**Totali Sezione INAIL**<br> <br> <br> <br>|
|188<br>|Totale a debito<br>|`1483`|`15`|NU<br>|Deve corrispondere alla somma<br>dei campi "Importo a debito" della<br>presente sezione<br>|
|189|Totale a credito|`1498`|`15`|NU|<br>Deve corrispondere alla somma<br>dei campi "Importo a credito" della<br>presente sezione|


20


SPECIFICHE TECNICHE PER LA TRASMISSIONE TELEMATICA DEI MODELLI F24 DA
PARTE DEI CONTRIBUENTI

|RECORD DI TIPO "V": Dati contabili F24 (modello con Sezione ICI) ****|Col2|Col3|Col4|Col5|Col6|
|---|---|---|---|---|---|
|**CAMPO**<br>|**DESCRIZIONE**<br>|**POSIZIONE **|**CONFIGURAZIONE**<br>|**CONFIGURAZIONE**<br>|**CONTROLLI BLOCCANTI**<br>|
|190<br>|Segno saldo<br>|`1513`|`1`|AN<br>|Può assumere i seguenti valori:<br>" " (spazio) se la sezione non è<br>utilizzata;<br>"N" se il totale credito è superiore<br>al totale debito;<br>"P" se il totale debito è superiore o<br>uguale al totale credito.<br>|
|191|Saldo debito - credito|`1514`|`15`|NU|<br>congruente con la differenza, in<br>valore assoluto, del debito meno il<br>credito|
|<br>**Sezione Altri Enti previdenziali ed assicurativi**|<br>**Sezione Altri Enti previdenziali ed assicurativi**|<br>**Sezione Altri Enti previdenziali ed assicurativi**|<br>**Sezione Altri Enti previdenziali ed assicurativi**|<br>**Sezione Altri Enti previdenziali ed assicurativi**|<br>**Sezione Altri Enti previdenziali ed assicurativi**|
|**CAMPO**<br>|<br>**DESCRIZIONE**<br>|<br>**POSIZIONE **|<br> **CONFIGURAZIONE**<br>|<br> **CONFIGURAZIONE**<br>|<br>**CONTROLLI BLOCCANTI**<br>|
|192|Codice ente|`1529`|`4`|NU|Vedi tabella "Codici altri Enti<br>Previdenziali ed Assicurativi",<br>pubblicata sul sito internet<br>dell'Agenzia delle Entrate:<br>vale '0001' per ENPALS<br>vale '0002' per INPDAI<br>vale '0003' per INPDAP<br>vale '0004' per Fondi Pensione<br>Trentino Alto Adige|
|<br>**Riga 1**<br> <br> <br> <br>|<br>**Riga 1**<br> <br> <br> <br>|<br>**Riga 1**<br> <br> <br> <br>|<br>**Riga 1**<br> <br> <br> <br>|<br>**Riga 1**<br> <br> <br> <br>|<br>**Riga 1**<br> <br> <br> <br>|
|193<br>|Codice sede<br>|`1533`|`5`|AN<br>|Obbligatorio, tranne che per l'ente<br>0002 (INPDAI). Se richiesto, dovrà<br>assumere un valore presente nella<br>Tabella delle Sedi relativa all'Ente<br>indicato.<br>|
|194<br>|Causale contributo<br>|`1538`|`4`|AN<br>|<br>Obbligatorio, dovrà assumenre<br>uno dei valori previsto nella tabella<br>Causali Contributo relativamente<br>all'Ente indicato<br>|
|195<br>|Codice posizione<br>assicurativa**<br>|`1542`|`9`|NU<br>|<br>Obbligatorio, tranne che per l'ente<br>0003 (INPDAP). Se richiesto deve<br>essere formalmente corretto.<br>|
|196<br>|Periodo di riferimento da<br>|`1551`|`6`|NU<br>|<br>Se richiesto dal formalismo<br>associato alla Causale Contributo<br>utilizzata, deve essere indicato nel<br>formato MMAAAA.<br>|
|197<br>|Periodo di riferimento a<br>|`1557`|`6`|NU<br>|<br>Se richiesto dal formalismo<br>associato alla Causale Contributo<br>utilizzata, deve essere indicato nel<br>formato MMAAAA.<br>|
|198<br>|Importo a debito<br>|`1563`|`15`|NU<br>|<br>Se ammesso, congruentemente al<br>formalismo previsto per la Causale<br>Contributo, è obbligatorio in<br>alternativa all'importo a credito.<br>|
|199|Importo a credito|`1578`|`15`|NU|<br>Se ammesso, congruentemente al<br>formalismo previsto per la Causale<br>Contributo, è obbligatorio in<br>alternativa all'importo a debito.|
|<br>**Riga 2**<br> <br> <br> <br>|<br>**Riga 2**<br> <br> <br> <br>|<br>**Riga 2**<br> <br> <br> <br>|<br>**Riga 2**<br> <br> <br> <br>|<br>**Riga 2**<br> <br> <br> <br>|<br>**Riga 2**<br> <br> <br> <br>|
|200<br>|Codice sede<br>|`1593`|`5`|AN<br>|Vedi omonimo campo della "Riga<br>1".<br>|
|201<br>|Causale contributo<br>|`1598`|`4`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|202|Codice posizione<br>assicurativa**|`1602`|`9`|NU|<br>Vedi omonimo campo della "Riga<br>1".|



21


SPECIFICHE TECNICHE PER LA TRASMISSIONE TELEMATICA DEI MODELLI F24 DA
PARTE DEI CONTRIBUENTI

|RECORD DI TIPO "V": Dati contabili F24 (modello con Sezione ICI) ****|Col2|Col3|Col4|Col5|Col6|
|---|---|---|---|---|---|
|**CAMPO**<br>|**DESCRIZIONE**<br>|**POSIZIONE **|**CONFIGURAZIONE**<br>|**CONFIGURAZIONE**<br>|**CONTROLLI BLOCCANTI**<br>|
|203<br>|Periodo di riferimento da<br>|`1611`|`6`|NU<br>|Vedi omonimo campo della "Riga<br>1".<br>|
|204<br>|Periodo di riferimento a<br>|`1617`|`6`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|205<br>|Importo a debito<br>|`1623`|`15`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|206|Importo a credito|`1638`|`15`|NU|<br>Vedi omonimo campo della "Riga<br>1".|
|<br>**Totali Sezione Altri Enti previdenziali ed assicurativi**<br> <br> <br> <br>|<br>**Totali Sezione Altri Enti previdenziali ed assicurativi**<br> <br> <br> <br>|<br>**Totali Sezione Altri Enti previdenziali ed assicurativi**<br> <br> <br> <br>|<br>**Totali Sezione Altri Enti previdenziali ed assicurativi**<br> <br> <br> <br>|<br>**Totali Sezione Altri Enti previdenziali ed assicurativi**<br> <br> <br> <br>|<br>**Totali Sezione Altri Enti previdenziali ed assicurativi**<br> <br> <br> <br>|
|207<br>|Totale a debito<br>|`1653`|`15`|NU<br>|Deve corrispondere alla somma<br>dei campi "Importo a debito" della<br>presente sezione<br>|
|208<br>|Totale a credito<br>|`1668`|`15`|NU<br>|<br>Deve corrispondere alla somma<br>dei campi "Importo a credito" della<br>presente sezione<br>|
|209<br>|Segno saldo<br>|`1683`|`1`|AN<br>|<br>Può assumere i seguenti valori:<br>" " (spazio) se la sezione non è<br>utilizzata;<br>"N" se il totale credito è superiore<br>al totale debito;<br>"P" se il totale debito è superiore o<br>uguale al totale credito.<br>|
|210|Saldo debito - credito|`1684`|`15`|NU|<br>congruente con la differenza, in<br>valore assoluto, del debito meno il<br>credito|
|<br>**Spazio non utilizzato**<br> <br> <br> <br>|<br>**Spazio non utilizzato**<br> <br> <br> <br>|<br>**Spazio non utilizzato**<br> <br> <br> <br>|<br>**Spazio non utilizzato**<br> <br> <br> <br>|<br>**Spazio non utilizzato**<br> <br> <br> <br>|<br>**Spazio non utilizzato**<br> <br> <br> <br>|
|211|Filler|`1699`|`94`|AN|impostare a spazi|
|** Saldo Finale**<br> <br> <br> <br>|** Saldo Finale**<br> <br> <br> <br>|** Saldo Finale**<br> <br> <br> <br>|** Saldo Finale**<br> <br> <br> <br>|** Saldo Finale**<br> <br> <br> <br>|** Saldo Finale**<br> <br> <br> <br>|
|212|Saldo finale modello F24|`1793`|`15`|NU|sempre MAGGIORE o UGUALE A<br>ZERO, congruente con gli importi<br>sopra indicati|
|<br>**Estremi del versamento**<br> <br> <br> <br>|<br>**Estremi del versamento**<br> <br> <br> <br>|<br>**Estremi del versamento**<br> <br> <br> <br>|<br>**Estremi del versamento**<br> <br> <br> <br>|<br>**Estremi del versamento**<br> <br> <br> <br>|<br>**Estremi del versamento**<br> <br> <br> <br>|
|213|Data di versamento|`1808`|`8`|NU|Obbligatorio nel formato<br>GGMMAAAA e congruente con<br>quanto indicato sul record M|
|<br>**Spazio non utilizzato**<br> <br> <br> <br>|<br>**Spazio non utilizzato**<br> <br> <br> <br>|<br>**Spazio non utilizzato**<br> <br> <br> <br>|<br>**Spazio non utilizzato**<br> <br> <br> <br>|<br>**Spazio non utilizzato**<br> <br> <br> <br>|<br>**Spazio non utilizzato**<br> <br> <br> <br>|
|214|Filler|`1816`|`82`|AN|impostare a spazi|
|**Ultimi tre caratteri di controllo**<br> <br> <br> <br>|**Ultimi tre caratteri di controllo**<br> <br> <br> <br>|**Ultimi tre caratteri di controllo**<br> <br> <br> <br>|**Ultimi tre caratteri di controllo**<br> <br> <br> <br>|**Ultimi tre caratteri di controllo**<br> <br> <br> <br>|**Ultimi tre caratteri di controllo**<br> <br> <br> <br>|
|215<br>|Filler<br>|`1898`|`1`|AN<br>|Vale sempre "A"<br>|
|216|Filler|`1899`|`2`|AN|Impostare i valori esadecimali '0D'<br>e '0A'<br>(caratteri ASCII 'CR' e 'LF').|



22


SPECIFICHE TECNICHE PER LA TRASMISSIONE TELEMATICA DEI MODELLI F24 DA
PARTE DEI CONTRIBUENTI











|RECORD DI TIPO "V": Dati contabili F24 (modello con Sezione ACCISE) ****|Col2|Col3|Col4|Col5|Col6|
|---|---|---|---|---|---|
|**CAMPO**<br>|**DESCRIZIONE**<br>|**POSIZIONE **|**CONFIGURAZIONE**<br>|**CONFIGURAZIONE**<br>|**CONTROLLI BLOCCANTI**<br>|
|1 <br>|Tipo record<br>|`1 `|`1`|AN<br>|Vale sempre "V"<br>|
|2 <br>|Codice fiscale contribuente**<br>|`2 `|`16`|AN<br>|Obbligatorio, formalmente corretto<br>e congruente con il valore indicato<br>sul record M che lo precede<br>|
|3 <br>|Progressivo modulo<br>|`18`|`8`|NU<br>|<br>Progressivo invio all'interno del<br>flusso, congruente con il valore<br>indicato sul record M che lo<br>precede<br>|
|4 <br>|Spazio a disposizione<br>dell'utente<br>|`26`|`3`|AN<br>|<br> <br>|
|5 <br>|<br>Filler<br>|`29`|`25`|AN<br>|impostare a spazi<br>|
|6 <br>|Spazio a disposizione<br>dell'utente per l'identificazione<br>del modello F24<br>|`54`|`20`|AN<br>|<br>|
|7|<br>Filler|`74`|`16`|AN|impostare a spazi|
|**Identificazione modello**<br> <br> <br> <br>|**Identificazione modello**<br> <br> <br> <br>|**Identificazione modello**<br> <br> <br> <br>|**Identificazione modello**<br> <br> <br> <br>|**Identificazione modello**<br> <br> <br> <br>|**Identificazione modello**<br> <br> <br> <br>|
|8|<br>TIPO MODELLO|<br>`90`|<br>`1`|<br>AN|Vale sempre '4' (modello con<br>sezione ACCISE)|
|<br>**Sezione Erario**|<br>**Sezione Erario**|<br>**Sezione Erario**|<br>**Sezione Erario**|<br>**Sezione Erario**|<br>**Sezione Erario**|
|**CAMPO**|**DESCRIZIONE**|**POSIZIONE **|**CONFIGURAZIONE**|**CONFIGURAZIONE**|**CONTROLLI BLOCCANTI**|
|**Riga 1**<br> <br> <br> <br>|**Riga 1**<br> <br> <br> <br>|**Riga 1**<br> <br> <br> <br>|**Riga 1**<br> <br> <br> <br>|**Riga 1**<br> <br> <br> <br>|**Riga 1**<br> <br> <br> <br>|
|9 <br>|Codice tributo<br>|`91`|`4`|AN<br>|Vedi tabella Tributi Erariali validi<br>alla data di versamento (CAMPO<br>213)<br>|
|10<br>|Rateazione/Regione/Provinci<br>a <br>|`95`|`4`|AN<br>|<br>Vedi formalismo su tabella tributi;<br>Nel caso sia prevista l'indicazione<br>di un codice regione o di una sigla<br>provincia, occorre impostare nei<br>primi due byte a sinistra 00<br>(zero+zero) e nei restanti due byte<br>a destra il codice previsto, avendo<br>cura di indicare i codici numerici<br>minori di 10 con lo 0 (zero) iniziale<br>(es. 0001=Regione Abruzzo,<br>00RM=Provincia di Roma)<br>|
|11<br>|Anno di Riferimento<br>|`99`|`4`|NU<br>|<br>Se è richiesta indicazione<br>dell'anno il formato è AAAA,<br>altrimenti vale 0000<br>|
|12<br>|Codice ufficio finanziario *<br>|`103`|`3`|AN<br>|<br>Vedi tabella codici degli Uffici<br>Finanziari relativi al tipo ufficio: U,<br>I, V e K. Esso è indicabile su di<br>una sola riga all'interno della<br>sezione erario.<br>|
|13<br>|Codice atto *<br>|`106`|`11`|NU<br>|<br>Se richiesto è obbligatorio e<br>corrisponde all'identificativo<br>dell'atto attribuito dall'ente<br>percettore. Esso è indicabile su di<br>una sola riga all'interno della<br>sezione erario.<br>|
|14|Importo a debito|`117`|`15`|NU|<br>Se ammesso, congruentemente<br>con il formalismo previsto per il<br>tributo indicato, è obbligatorio in<br>alternativa all'importo a credito|


23


SPECIFICHE TECNICHE PER LA TRASMISSIONE TELEMATICA DEI MODELLI F24 DA
PARTE DEI CONTRIBUENTI

|RECORD DI TIPO "V": Dati contabili F24 (modello con Sezione ACCISE) ****|Col2|Col3|Col4|Col5|Col6|
|---|---|---|---|---|---|
|**CAMPO**<br>|**DESCRIZIONE**<br>|**POSIZIONE **|**CONFIGURAZIONE**<br>|**CONFIGURAZIONE**<br>|**CONTROLLI BLOCCANTI**<br>|
|15|Importo a credito|`132`|`15`|NU|Se ammesso, congruentemente<br>con il formalismo previsto per il<br>tributo indicato, è obbligatorio in<br>alternativa all'importo a debito|
|<br>**Riga 2**<br> <br> <br> <br>|<br>**Riga 2**<br> <br> <br> <br>|<br>**Riga 2**<br> <br> <br> <br>|<br>**Riga 2**<br> <br> <br> <br>|<br>**Riga 2**<br> <br> <br> <br>|<br>**Riga 2**<br> <br> <br> <br>|
|16<br>|Codice tributo<br>|`147`|`4`|AN<br>|Vedi omonimo campo della "Riga<br>1".<br>|
|17<br>|Rateazione/Regione/Provinci<br>a <br>|`151`|`4`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|18<br>|<br>Anno di Riferimento<br>|`155`|`4`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|19<br>|Codice ufficio finanziario *<br>|`159`|`3`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|20<br>|Codice atto *<br>|`162`|`11`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|21<br>|Importo a debito<br>|`173`|`15`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|22|Importo a credito|`188`|`15`|NU|<br>Vedi omonimo campo della "Riga<br>1".|
|<br>**Riga 3**<br> <br> <br> <br>|<br>**Riga 3**<br> <br> <br> <br>|<br>**Riga 3**<br> <br> <br> <br>|<br>**Riga 3**<br> <br> <br> <br>|<br>**Riga 3**<br> <br> <br> <br>|<br>**Riga 3**<br> <br> <br> <br>|
|23<br>|Codice tributo<br>|`203`|`4`|AN<br>|Vedi omonimo campo della "Riga<br>1".<br>|
|24<br>|Rateazione/Regione/Provinci<br>a <br>|`207`|`4`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|25<br>|<br>Anno di Riferimento<br>|`211`|`4`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|26<br>|Codice ufficio finanziario *<br>|`215`|`3`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|27<br>|Codice atto *<br>|`218`|`11`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|28<br>|Importo a debito<br>|`229`|`15`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|29|Importo a credito|`244`|`15`|NU|<br>Vedi omonimo campo della "Riga<br>1".|
|<br>**Riga 4**<br> <br> <br> <br>|<br>**Riga 4**<br> <br> <br> <br>|<br>**Riga 4**<br> <br> <br> <br>|<br>**Riga 4**<br> <br> <br> <br>|<br>**Riga 4**<br> <br> <br> <br>|<br>**Riga 4**<br> <br> <br> <br>|
|30<br>|Codice tributo<br>|`259`|`4`|AN<br>|Vedi omonimo campo della "Riga<br>1".<br>|
|31<br>|Rateazione/Regione/Provinci<br>a <br>|`263`|`4`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|32<br>|<br>Anno di Riferimento<br>|`267`|`4`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|33<br>|Codice ufficio finanziario *<br>|`271`|`3`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|34<br>|Codice atto *<br>|`274`|`11`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|35<br>|Importo a debito<br>|`285`|`15`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|36|Importo a credito|`300`|`15`|NU|<br>Vedi omonimo campo della "Riga<br>1".|
|<br>**Riga 5**<br> <br> <br> <br>|<br>**Riga 5**<br> <br> <br> <br>|<br>**Riga 5**<br> <br> <br> <br>|<br>**Riga 5**<br> <br> <br> <br>|<br>**Riga 5**<br> <br> <br> <br>|<br>**Riga 5**<br> <br> <br> <br>|
|37<br>|Codice tributo<br>|`315`|`4`|AN<br>|Vedi omonimo campo della "Riga<br>1".<br>|
|38<br>|Rateazione/Regione/Provinci<br>a <br>|`319`|`4`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|39|<br>Anno di Riferimento|`323`|`4`|NU|<br>Vedi omonimo campo della "Riga<br>1".|



24


SPECIFICHE TECNICHE PER LA TRASMISSIONE TELEMATICA DEI MODELLI F24 DA
PARTE DEI CONTRIBUENTI

|RECORD DI TIPO "V": Dati contabili F24 (modello con Sezione ACCISE) ****|Col2|Col3|Col4|Col5|Col6|
|---|---|---|---|---|---|
|**CAMPO**<br>|**DESCRIZIONE**<br>|**POSIZIONE **|**CONFIGURAZIONE**<br>|**CONFIGURAZIONE**<br>|**CONTROLLI BLOCCANTI**<br>|
|40<br>|Codice ufficio finanziario *<br>|`327`|`3`|AN<br>|Vedi omonimo campo della "Riga<br>1".<br>|
|41<br>|Codice atto *<br>|`330`|`11`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|42<br>|Importo a debito<br>|`341`|`15`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|43|Importo a credito|`356`|`15`|NU|<br>Vedi omonimo campo della "Riga<br>1".|
|<br>**Riga 6**<br> <br> <br> <br>|<br>**Riga 6**<br> <br> <br> <br>|<br>**Riga 6**<br> <br> <br> <br>|<br>**Riga 6**<br> <br> <br> <br>|<br>**Riga 6**<br> <br> <br> <br>|<br>**Riga 6**<br> <br> <br> <br>|
|44<br>|Codice tributo<br>|`371`|`4`|AN<br>|Vedi omonimo campo della "Riga<br>1".<br>|
|45<br>|Rateazione/Regione/Provinci<br>a <br>|`375`|`4`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|46<br>|<br>Anno di Riferimento<br>|`379`|`4`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|47<br>|Codice ufficio finanziario *<br>|`383`|`3`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|48<br>|Codice atto *<br>|`386`|`11`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|49<br>|Importo a debito<br>|`397`|`15`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|50|Importo a credito|`412`|`15`|NU|<br>Vedi omonimo campo della "Riga<br>1".|
|<br>**Totali Sezione Erario**<br> <br> <br> <br>|<br>**Totali Sezione Erario**<br> <br> <br> <br>|<br>**Totali Sezione Erario**<br> <br> <br> <br>|<br>**Totali Sezione Erario**<br> <br> <br> <br>|<br>**Totali Sezione Erario**<br> <br> <br> <br>|<br>**Totali Sezione Erario**<br> <br> <br> <br>|
|51<br>|Totale a debito<br>|`427`|`15`|NU<br>|Deve corrispondere alla somma<br>dei campi "Importo a debito" della<br>presente sezione<br>|
|52<br>|Totale a credito<br>|`442`|`15`|NU<br>|<br>Deve corrispondere alla somma<br>dei campi "Importo a credito" della<br>presente sezione<br>|
|53<br>|Segno saldo<br>|`457`|`1`|AN<br>|<br>Può assumere i seguenti valori:<br>" " (spazio) se la sezione non è<br>utilizzata;<br>"N" se il totale credito è superiore<br>al totale debito;<br>"P" se il totale debito è superiore o<br>uguale al totale credito.<br>|
|54|Saldo debito - credito|`458`|`15`|NU|<br>congruente con la differenza, in<br>valore assoluto, del debito meno il<br>credito|
|<br>**Sezione INPS**|<br>**Sezione INPS**|<br>**Sezione INPS**|<br>**Sezione INPS**|<br>**Sezione INPS**|<br>**Sezione INPS**|
|**CAMPO**|**DESCRIZIONE**|<br>**POSIZIONE **|<br> **CONFIGURAZIONE**|<br> **CONFIGURAZIONE**|**CONTROLLI BLOCCANTI**|
|**Riga 1**<br> <br> <br> <br>|**Riga 1**<br> <br> <br> <br>|**Riga 1**<br> <br> <br> <br>|**Riga 1**<br> <br> <br> <br>|**Riga 1**<br> <br> <br> <br>|**Riga 1**<br> <br> <br> <br>|
|55<br>|Codice sede<br>|`473`|`4`|NU<br>|Obbligatorio, deve essere un<br>codice presente sulla tabella SEDI<br>INPS<br>|
|56<br>|Causale contributo<br>|`477`|`4`|AN<br>|<br>Obbligatorio, deve essere un<br>codice presente sulla tabella<br>CAUSALI CONTRIBUTO<br>|
|57|Matricola INPS **|`481`|`17`|AN|<br>Dipendente dal formalismo<br>previsto per la causale indicata,<br>come descritto sul documento<br>"Tabella formati matricole e codici"|



25


SPECIFICHE TECNICHE PER LA TRASMISSIONE TELEMATICA DEI MODELLI F24 DA
PARTE DEI CONTRIBUENTI

|RECORD DI TIPO "V": Dati contabili F24 (modello con Sezione ACCISE) ****|Col2|Col3|Col4|Col5|Col6|
|---|---|---|---|---|---|
|**CAMPO**<br>|**DESCRIZIONE**<br>|**POSIZIONE **|**CONFIGURAZIONE**<br>|**CONFIGURAZIONE**<br>|**CONTROLLI BLOCCANTI**<br>|
|58<br>|Periodo di riferimento da<br>|`498`|`6`|NU<br>|Congruente con il formalismo<br>previsto per la causale indicata e<br>qualora ammesso dovrà essere<br>indicato nel formato MMAAAA<br>|
|59<br>|Periodo di riferimento a<br>|`504`|`6`|NU<br>|<br>Congruente con il formalismo<br>previsto per la causale indicata e<br>qualora ammesso dovrà essere<br>indicato nel formato MMAAAA<br>|
|60<br>|Importo a debito<br>|`510`|`15`|NU<br>|<br>Se ammesso, congruentemente<br>con il formalismo previsto per il<br>tributo indicato, è obbligatorio in<br>alternativa all'importo a credito<br>|
|61|Importo a credito|`525`|`15`|NU|<br>Se ammesso, congruentemente<br>con il formalismo previsto per il<br>tributo indicato, è obbligatorio in<br>alternativa all'importo a debito|
|<br>**Riga 2**<br> <br> <br> <br>|<br>**Riga 2**<br> <br> <br> <br>|<br>**Riga 2**<br> <br> <br> <br>|<br>**Riga 2**<br> <br> <br> <br>|<br>**Riga 2**<br> <br> <br> <br>|<br>**Riga 2**<br> <br> <br> <br>|
|62<br>|Codice sede<br>|`540`|`4`|NU<br>|Vedi omonimo campo della "Riga<br>1".<br>|
|63<br>|Causale contributo<br>|`544`|`4`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|64<br>|Matricola INPS **<br>|`548`|`17`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|65<br>|Periodo di riferimento da<br>|`565`|`6`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|66<br>|Periodo di riferimento a<br>|`571`|`6`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|67<br>|Importo a debito<br>|`577`|`15`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|68|Importo a credito|`592`|`15`|NU|<br>Vedi omonimo campo della "Riga<br>1".|
|<br>**Riga 3**<br> <br> <br> <br>|<br>**Riga 3**<br> <br> <br> <br>|<br>**Riga 3**<br> <br> <br> <br>|<br>**Riga 3**<br> <br> <br> <br>|<br>**Riga 3**<br> <br> <br> <br>|<br>**Riga 3**<br> <br> <br> <br>|
|69<br>|Codice sede<br>|`607`|`4`|NU<br>|Vedi omonimo campo della "Riga<br>1".<br>|
|70<br>|Causale contributo<br>|`611`|`4`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|71<br>|Matricola INPS **<br>|`615`|`17`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|72<br>|Periodo di riferimento da<br>|`632`|`6`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|73<br>|Periodo di riferimento a<br>|`638`|`6`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|74<br>|Importo a debito<br>|`644`|`15`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|75|Importo a credito|`659`|`15`|NU|<br>Vedi omonimo campo della "Riga<br>1".|
|<br>**Riga 4**<br> <br> <br> <br>|<br>**Riga 4**<br> <br> <br> <br>|<br>**Riga 4**<br> <br> <br> <br>|<br>**Riga 4**<br> <br> <br> <br>|<br>**Riga 4**<br> <br> <br> <br>|<br>**Riga 4**<br> <br> <br> <br>|
|76<br>|Codice sede<br>|`674`|`4`|NU<br>|Vedi omonimo campo della "Riga<br>1".<br>|
|77<br>|Causale contributo<br>|`678`|`4`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|78<br>|Matricola INPS **<br>|`682`|`17`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|79<br>|Periodo di riferimento da<br>|`699`|`6`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|80|Periodo di riferimento a|`705`|`6`|NU|<br>Vedi omonimo campo della "Riga<br>1".|



26


SPECIFICHE TECNICHE PER LA TRASMISSIONE TELEMATICA DEI MODELLI F24 DA
PARTE DEI CONTRIBUENTI

|RECORD DI TIPO "V": Dati contabili F24 (modello con Sezione ACCISE) ****|Col2|Col3|Col4|Col5|Col6|
|---|---|---|---|---|---|
|**CAMPO**<br>|**DESCRIZIONE**<br>|**POSIZIONE **|**CONFIGURAZIONE**<br>|**CONFIGURAZIONE**<br>|**CONTROLLI BLOCCANTI**<br>|
|81<br>|Importo a debito<br>|`711`|`15`|NU<br>|Vedi omonimo campo della "Riga<br>1".<br>|
|82|Importo a credito|`726`|`15`|NU|<br>Vedi omonimo campo della "Riga<br>1".|
|<br>**Totali Sezione INPS**<br> <br> <br> <br>|<br>**Totali Sezione INPS**<br> <br> <br> <br>|<br>**Totali Sezione INPS**<br> <br> <br> <br>|<br>**Totali Sezione INPS**<br> <br> <br> <br>|<br>**Totali Sezione INPS**<br> <br> <br> <br>|<br>**Totali Sezione INPS**<br> <br> <br> <br>|
|83<br>|Totale a debito<br>|`741`|`15`|NU<br>|Deve corrispondere alla somma<br>dei campi "Importo a debito" della<br>presente sezione<br>|
|84<br>|Totale a credito<br>|`756`|`15`|NU<br>|<br>Deve corrispondere alla somma<br>dei campi "Importo a credito" della<br>presente sezione<br>|
|85<br>|Segno saldo<br>|`771`|`1`|AN<br>|<br>Può assumere i seguenti valori:<br>" " (spazio) se la sezione non è<br>utilizzata;<br>"N" se il totale credito è superiore<br>al totale debito;<br>"P" se il totale debito è superiore o<br>uguale al totale credito.<br>|
|86|Saldo debito - credito|`772`|`15`|NU|<br>congruente con la differenza, in<br>valore assoluto, del debito meno il<br>credito|
|<br>**Sezione Regioni**|<br>**Sezione Regioni**|<br>**Sezione Regioni**|<br>**Sezione Regioni**|<br>**Sezione Regioni**|<br>**Sezione Regioni**|
|**CAMPO**|**DESCRIZIONE**|**POSIZIONE **|**CONFIGURAZIONE**|**CONFIGURAZIONE**|**CONTROLLI BLOCCANTI**|
|**Riga 1**<br> <br> <br> <br>|**Riga 1**<br> <br> <br> <br>|**Riga 1**<br> <br> <br> <br>|**Riga 1**<br> <br> <br> <br>|**Riga 1**<br> <br> <br> <br>|**Riga 1**<br> <br> <br> <br>|
|87<br>|Codice regione<br>|`787`|`2`|NU<br>|Vedi tabella T0 Codici delle<br>Regione e delle Province<br>Autonome<br>|
|88<br>|Codice tributo<br>|`789`|`4`|AN<br>|<br>Vedi tabella Tributi Regionali validi<br>alla data di versamento (CAMPO<br>213)<br>|
|89<br>|Rateazione<br>|`793`|`4`|AN<br>|<br>Nel formato previsto per il tributo<br>indicato<br>|
|90<br>|Anno riferimento<br>|`797`|`4`|NU<br>|<br>Se è richiesta indicazione<br>dell'anno il formato è AAAA,<br>altrimenti vale 0000<br>|
|91<br>|Importo a debito<br>|`801`|`15`|NU<br>|<br>Se ammesso, congruentemente<br>con il formalismo previsto per il<br>tributo indicato, è obbligatorio in<br>alternativa all'importo a credito<br>|
|92|Importo a credito|`816`|`15`|NU|<br>Se ammesso, congruentemente<br>con il formalismo previsto per il<br>tributo indicato, è obbligatorio in<br>alternativa all'importo a debito|
|<br>**Riga 2**<br> <br> <br> <br>|<br>**Riga 2**<br> <br> <br> <br>|<br>**Riga 2**<br> <br> <br> <br>|<br>**Riga 2**<br> <br> <br> <br>|<br>**Riga 2**<br> <br> <br> <br>|<br>**Riga 2**<br> <br> <br> <br>|
|93<br>|Codice regione 2°<br>|`831`|`2`|NU<br>|Vedi omonimo campo della "Riga<br>1".<br>|
|94<br>|Codice tributo<br>|`833`|`4`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|95<br>|Rateazione<br>|`837`|`4`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|96<br>|Anno riferimento<br>|`841`|`4`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|97<br>|Importo a debito<br>|`845`|`15`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|98|Importo a credito|`860`|`15`|NU|<br>Vedi omonimo campo della "Riga<br>1".|



27


SPECIFICHE TECNICHE PER LA TRASMISSIONE TELEMATICA DEI MODELLI F24 DA
PARTE DEI CONTRIBUENTI

|RECORD DI TIPO "V": Dati contabili F24 (modello con Sezione ACCISE) ****|Col2|Col3|Col4|Col5|Col6|
|---|---|---|---|---|---|
|**CAMPO**|**DESCRIZIONE**|**POSIZIONE **|**CONFIGURAZIONE**|**CONFIGURAZIONE**|**CONTROLLI BLOCCANTI**|
|**Riga 3**<br> <br> <br> <br>|**Riga 3**<br> <br> <br> <br>|**Riga 3**<br> <br> <br> <br>|**Riga 3**<br> <br> <br> <br>|**Riga 3**<br> <br> <br> <br>|**Riga 3**<br> <br> <br> <br>|
|99<br>|Codice regione 3°<br>|`875`|`2`|NU<br>|Vedi omonimo campo della "Riga<br>1".<br>|
|100<br>|Codice tributo<br>|`877`|`4`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|101<br>|Rateazione<br>|`881`|`4`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|102<br>|Anno riferimento<br>|`885`|`4`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|103<br>|Importo a debito<br>|`889`|`15`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|104|Importo a credito|`904`|`15`|NU|<br>Vedi omonimo campo della "Riga<br>1".|
|<br>**Riga 4**<br> <br> <br> <br>|<br>**Riga 4**<br> <br> <br> <br>|<br>**Riga 4**<br> <br> <br> <br>|<br>**Riga 4**<br> <br> <br> <br>|<br>**Riga 4**<br> <br> <br> <br>|<br>**Riga 4**<br> <br> <br> <br>|
|105<br>|Codice regione 4°<br>|`919`|`2`|NU<br>|Vedi omonimo campo della "Riga<br>1".<br>|
|106<br>|Codice tributo<br>|`921`|`4`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|107<br>|Rateazione<br>|`925`|`4`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|108<br>|Anno riferimento<br>|`929`|`4`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|109<br>|Importo a debito<br>|`933`|`15`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|110|Importo a credito|`948`|`15`|NU|<br>Vedi omonimo campo della "Riga<br>1".|
|<br>**Totali Sezione Regioni**<br> <br> <br> <br>|<br>**Totali Sezione Regioni**<br> <br> <br> <br>|<br>**Totali Sezione Regioni**<br> <br> <br> <br>|<br>**Totali Sezione Regioni**<br> <br> <br> <br>|<br>**Totali Sezione Regioni**<br> <br> <br> <br>|<br>**Totali Sezione Regioni**<br> <br> <br> <br>|
|111<br>|Totale a debito<br>|`963`|`15`|NU<br>|Deve corrispondere alla somma<br>dei campi "Importo a debito" della<br>presente sezione<br>|
|112<br>|Totale a credito<br>|`978`|`15`|NU<br>|<br>Deve corrispondere alla somma<br>dei campi "Importo a credito" della<br>presente sezione<br>|
|113<br>|Segno saldo<br>|`993`|`1`|AN<br>|<br>Può assumere i seguenti valori:<br>" " (spazio) se la sezione non è<br>utilizzata;<br>"N" se il totale credito è superiore<br>al totale debito;<br>"P" se il totale debito è superiore o<br>uguale al totale credito.<br>|
|114|Saldo debito - credito|`994`|`15`|NU|<br>congruente con la differenza, in<br>valore assoluto, del debito meno il<br>credito|
|<br>**Sezione ICI ed Altri Tributi Locali**|<br>**Sezione ICI ed Altri Tributi Locali**|<br>**Sezione ICI ed Altri Tributi Locali**|<br>**Sezione ICI ed Altri Tributi Locali**|<br>**Sezione ICI ed Altri Tributi Locali**|<br>**Sezione ICI ed Altri Tributi Locali**|
|**CAMPO**|<br>**DESCRIZIONE**|<br>**POSIZIONE **|<br> **CONFIGURAZIONE**|<br> **CONFIGURAZIONE**|<br>**CONTROLLI BLOCCANTI**|
|**Riga 1**<br> <br> <br> <br>|**Riga 1**<br> <br> <br> <br>|**Riga 1**<br> <br> <br> <br>|**Riga 1**<br> <br> <br> <br>|**Riga 1**<br> <br> <br> <br>|**Riga 1**<br> <br> <br> <br>|
|115<br>|Codice ente/prov/Comune<br>|`1009`|`4`|AN<br>|Vedi tabella Codici Enti Locali,<br>Sigle Provincia o Codici catastali<br>del Comune in relazione al Codice<br>Tributo indicato (CAMPO 122)<br>|
|116<br>|Flag Ravvedimento Operoso<br>|`1013`|`1`|NU<br>|<br>(solo per tributi ICI) vale 1 se SI<br>|
|117<br>|Flag Immobili Variati<br>|`1014`|`1`|NU<br>|(solo per tributi ICI) vale 1 se SI<br>|
|118<br>|Flag Acconto<br>|`1015`|`1`|NU<br>|(solo per tributi ICI) vale 1 se SI<br>|
|119|Flag Saldo|`1016`|`1`|NU|(solo per tributi ICI) vale 1 se SI|



28


SPECIFICHE TECNICHE PER LA TRASMISSIONE TELEMATICA DEI MODELLI F24 DA
PARTE DEI CONTRIBUENTI

|RECORD DI TIPO "V": Dati contabili F24 (modello con Sezione ACCISE) ****|Col2|Col3|Col4|Col5|Col6|
|---|---|---|---|---|---|
|**CAMPO**<br>|**DESCRIZIONE**<br>|**POSIZIONE **|**CONFIGURAZIONE**<br>|**CONFIGURAZIONE**<br>|**CONTROLLI BLOCCANTI**<br>|
|120<br>|Numero Immobili<br>|`1017`|`3`|NU<br>|(solo per tributi ICI) se richiesto è<br>obbligatorio<br>|
|121<br>|Detrazione abitazione<br>principale ***<br>|`1020`|`15`|NU<br>|<br>Congruente al formalismo previsto<br>per il tributo indicato, se richiesto è<br>obbligatorio. Esso è indicabile su<br>di una sola riga all'interno della<br>sezione Enti Locali.<br>|
|122<br>|Codice tributo<br>|`1035`|`4`|AN<br>|<br>Vedi tabella Tributi per Enti Locali<br>|
|123<br>|Rateazione<br>|`1039`|`4`|AN<br>|Congruente con il formalismo<br>relativo al codice tributo indicato<br>|
|124<br>|Anno riferimento<br>|`1043`|`4`|NU<br>|<br>Se è richiesta indicazione<br>dell'anno il formato è AAAA,<br>altrimenti vale 0000<br>|
|125<br>|Importo a debito<br>|`1047`|`15`|NU<br>|<br>Se ammesso, congruentemente al<br>formalismo previsto per il tributo<br>indicato, è obbligatorio in<br>alternativa all'importo a credito<br>|
|126|Importo a credito|`1062`|`15`|NU|<br>Se ammesso, congruentemente al<br>formalismo previsto per il tributo<br>indicato, è obbligatorio in<br>alternativa all'importo a debito|
|<br>**Riga 2**<br> <br> <br> <br>|<br>**Riga 2**<br> <br> <br> <br>|<br>**Riga 2**<br> <br> <br> <br>|<br>**Riga 2**<br> <br> <br> <br>|<br>**Riga 2**<br> <br> <br> <br>|<br>**Riga 2**<br> <br> <br> <br>|
|127<br>|Codice ente/prov/Comune<br>|`1077`|`4`|AN<br>|Vedi omonimo campo della "Riga<br>1".<br>|
|128<br>|Flag Ravvedimento Operoso<br>|`1081`|`1`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|129<br>|Flag Immobili Variati<br>|`1082`|`1`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|130<br>|Flag Acconto<br>|`1083`|`1`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|131<br>|Flag Saldo<br>|`1084`|`1`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|132<br>|Numero Immobili<br>|`1085`|`3`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|133<br>|Detrazione abitazione<br>principale ***<br>|`1088`|`15`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|134<br>|<br>Codice tributo<br>|`1103`|`4`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|135<br>|Rateazione<br>|`1107`|`4`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|136<br>|Anno riferimento<br>|`1111`|`4`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|137<br>|Importo a debito<br>|`1115`|`15`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|138|Importo a credito|`1130`|`15`|NU|<br>Vedi omonimo campo della "Riga<br>1".|
|<br>**Riga 3**<br> <br> <br> <br>|<br>**Riga 3**<br> <br> <br> <br>|<br>**Riga 3**<br> <br> <br> <br>|<br>**Riga 3**<br> <br> <br> <br>|<br>**Riga 3**<br> <br> <br> <br>|<br>**Riga 3**<br> <br> <br> <br>|
|139<br>|Codice ente/prov/Comune<br>|`1145`|`4`|AN<br>|Vedi omonimo campo della "Riga<br>1".<br>|
|140<br>|Flag Ravvedimento Operoso<br>|`1149`|`1`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|141<br>|Flag Immobili Variati<br>|`1150`|`1`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|142<br>|Flag Acconto<br>|`1151`|`1`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|143|Flag Saldo|`1152`|`1`|NU|<br>Vedi omonimo campo della "Riga<br>1".|



29


SPECIFICHE TECNICHE PER LA TRASMISSIONE TELEMATICA DEI MODELLI F24 DA
PARTE DEI CONTRIBUENTI

|RECORD DI TIPO "V": Dati contabili F24 (modello con Sezione ACCISE) ****|Col2|Col3|Col4|Col5|Col6|
|---|---|---|---|---|---|
|**CAMPO**<br>|**DESCRIZIONE**<br>|**POSIZIONE **|**CONFIGURAZIONE**<br>|**CONFIGURAZIONE**<br>|**CONTROLLI BLOCCANTI**<br>|
|144<br>|Numero Immobili<br>|`1153`|`3`|NU<br>|Vedi omonimo campo della "Riga<br>1".<br>|
|145<br>|Detrazione abitazione<br>principale ***<br>|`1156`|`15`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|146<br>|<br>Codice tributo<br>|`1171`|`4`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|147<br>|Rateazione<br>|`1175`|`4`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|148<br>|Anno riferimento<br>|`1179`|`4`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|149<br>|Importo a debito<br>|`1183`|`15`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|150|Importo a credito|`1198`|`15`|NU|<br>Vedi omonimo campo della "Riga<br>1".|
|<br>**Riga 4**<br> <br> <br> <br>|<br>**Riga 4**<br> <br> <br> <br>|<br>**Riga 4**<br> <br> <br> <br>|<br>**Riga 4**<br> <br> <br> <br>|<br>**Riga 4**<br> <br> <br> <br>|<br>**Riga 4**<br> <br> <br> <br>|
|151<br>|Codice ente/prov/Comune<br>|`1213`|`4`|AN<br>|Vedi omonimo campo della "Riga<br>1".<br>|
|152<br>|Flag Ravvedimento Operoso<br>|`1217`|`1`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|153<br>|Flag Immobili Variati<br>|`1218`|`1`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|154<br>|Flag Acconto<br>|`1219`|`1`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|155<br>|Flag Saldo<br>|`1220`|`1`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|156<br>|Numero Immobili<br>|`1221`|`3`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|157<br>|Detrazione abitazione<br>principale ***<br>|`1224`|`15`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|158<br>|<br>Codice tributo<br>|`1239`|`4`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|159<br>|Rateazione<br>|`1243`|`4`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|160<br>|Anno riferimento<br>|`1247`|`4`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|161<br>|Importo a debito<br>|`1251`|`15`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|162|Importo a credito|`1266`|`15`|NU|<br>Vedi omonimo campo della "Riga<br>1".|
|<br>**Totali Sezione ICI ed Altri Tributi Locali**<br> <br> <br> <br>|<br>**Totali Sezione ICI ed Altri Tributi Locali**<br> <br> <br> <br>|<br>**Totali Sezione ICI ed Altri Tributi Locali**<br> <br> <br> <br>|<br>**Totali Sezione ICI ed Altri Tributi Locali**<br> <br> <br> <br>|<br>**Totali Sezione ICI ed Altri Tributi Locali**<br> <br> <br> <br>|<br>**Totali Sezione ICI ed Altri Tributi Locali**<br> <br> <br> <br>|
|163<br>|Totale a debito<br>|`1281`|`15`|NU<br>|Deve corrispondere alla somma<br>dei campi "Importo a debito" della<br>presente sezione<br>|
|164<br>|Totale a credito<br>|`1296`|`15`|NU<br>|<br>Deve corrispondere alla somma<br>dei campi "Importo a credito" della<br>presente sezione<br>|
|165<br>|Segno saldo<br>|`1311`|`1`|AN<br>|<br>Può assumere i seguenti valori:<br>" " (spazio) se la sezione non è<br>utilizzata;<br>"N" se il totale credito è superiore<br>al totale debito;<br>"P" se il totale debito è superiore o<br>uguale al totale credito.<br>|
|166<br>|Saldo debito - credito<br>|`1312`<br>|`15`<br>|NU<br>|<br>congruente con la differenza, in<br>valore assoluto, del debito meno il<br>credito<br>|
|<br>Dalla posizione 1327 alla posizione 1792 il tracciato assume una struttura diversa a seconda del tipo|<br>Dalla posizione 1327 alla posizione 1792 il tracciato assume una struttura diversa a seconda del tipo|<br>Dalla posizione 1327 alla posizione 1792 il tracciato assume una struttura diversa a seconda del tipo|<br>Dalla posizione 1327 alla posizione 1792 il tracciato assume una struttura diversa a seconda del tipo|<br>Dalla posizione 1327 alla posizione 1792 il tracciato assume una struttura diversa a seconda del tipo|<br>Dalla posizione 1327 alla posizione 1792 il tracciato assume una struttura diversa a seconda del tipo|



30


SPECIFICHE TECNICHE PER LA TRASMISSIONE TELEMATICA DEI MODELLI F24 DA
PARTE DEI CONTRIBUENTI

|RECORD DI TIPO "V": Dati contabili F24 (modello con Sezione ACCISE) ****|Col2|Col3|Col4|Col5|Col6|
|---|---|---|---|---|---|
|**CAMPO**<br>|**DESCRIZIONE**<br>|**POSIZIONE **|**CONFIGURAZIONE**|**CONFIGURAZIONE**|**CONTROLLI BLOCCANTI**|
|modello:<br>- in caso di modello ICI (Tipo 3), sono presenti le sezioni INAIL ed Altri Enti;<br>- in caso di modello ACCISE (Tipo 4) è presente la sezione ACCISE.|modello:<br>- in caso di modello ICI (Tipo 3), sono presenti le sezioni INAIL ed Altri Enti;<br>- in caso di modello ACCISE (Tipo 4) è presente la sezione ACCISE.|modello:<br>- in caso di modello ICI (Tipo 3), sono presenti le sezioni INAIL ed Altri Enti;<br>- in caso di modello ACCISE (Tipo 4) è presente la sezione ACCISE.|modello:<br>- in caso di modello ICI (Tipo 3), sono presenti le sezioni INAIL ed Altri Enti;<br>- in caso di modello ACCISE (Tipo 4) è presente la sezione ACCISE.|modello:<br>- in caso di modello ICI (Tipo 3), sono presenti le sezioni INAIL ed Altri Enti;<br>- in caso di modello ACCISE (Tipo 4) è presente la sezione ACCISE.|modello:<br>- in caso di modello ICI (Tipo 3), sono presenti le sezioni INAIL ed Altri Enti;<br>- in caso di modello ACCISE (Tipo 4) è presente la sezione ACCISE.|
|<br>**Sezione ACCISE ed altri versamenti non ammessi in compensazione**|<br>**Sezione ACCISE ed altri versamenti non ammessi in compensazione**|<br>**Sezione ACCISE ed altri versamenti non ammessi in compensazione**|<br>**Sezione ACCISE ed altri versamenti non ammessi in compensazione**|<br>**Sezione ACCISE ed altri versamenti non ammessi in compensazione**|<br>**Sezione ACCISE ed altri versamenti non ammessi in compensazione**|
|<br>**Riga 1**<br> <br> <br> <br>|<br>**Riga 1**<br> <br> <br> <br>|<br>**Riga 1**<br> <br> <br> <br>|<br>**Riga 1**<br> <br> <br> <br>|<br>**Riga 1**<br> <br> <br> <br>|<br>**Riga 1**<br> <br> <br> <br>|
|167<br>|Codice Ente<br>|`1327`|`2`|AN<br>|Può assumere uno dei valori<br>previsti per il campo omonimo<br>della "Tabella codici tributo -<br>Accise/Monopoli altri versamenti<br>non ammessi in compensazione",<br>pubblicata sul sito internet<br>dell'Agenzia delle Entrate.<br>|
|168<br>|Sigla Provincia<br>|`1329`|`2`|AN<br>|<br>Se ammessa, congruentemente al<br>formalismo previsto per il Codice<br>Tributo indicato, dovrà<br>corrispondere alla sigla di una<br>provincia valida. (vedi Tabella<br>delle Province Italiane).<br>|
|169<br>|Codice Tributo<br>|`1331`|`4`|AN<br>|<br>Obbligatorio, dovrà corrispondere<br>ad uno dei tributi previsti per il<br>Codice Ente indicato. (vedi tabella<br>Tributi Sezione ACCISE in<br>relazione all'ente indicato).<br>|
|170<br>|Codice Identificativo<br>|`1335`|`14`|AN<br>|<br>Se richiesto dal Codice Tributo<br>indicato, è obbligatorio e deve<br>essere indicato nel formato<br>specifico per il tributo stesso.<br>|
|171<br>|Periodo di Riferimento<br>|`1349`|`6`|NU<br>|<br>Se richiesto dal Codice Tributo<br>indicato, è obbligatorio e deve<br>essere indicato nel formato<br>specifico 00AAAA oppure<br>MMAAAA in funzione del<br>formalismo previsto dal tributo<br>stesso.<br>|
|172|Importo a Debito|`1355`|`15`|NU|<br>Obbligatorio|
|**Riga 2**<br> <br> <br> <br>|**Riga 2**<br> <br> <br> <br>|**Riga 2**<br> <br> <br> <br>|**Riga 2**<br> <br> <br> <br>|**Riga 2**<br> <br> <br> <br>|**Riga 2**<br> <br> <br> <br>|
|173<br>|Codice Ente<br>|`1370`|`2`|AN<br>|Vedi omonimo campo della "Riga<br>1".<br>|
|174<br>|Sigla Provincia<br>|`1372`|`2`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|175<br>|Codice Tributo<br>|`1374`|`4`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|176<br>|Codice Identificativo<br>|`1378`|`14`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|177<br>|Periodo di Riferimento<br>|`1392`|`6`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|178|Importo a Debito|`1398`|`15`|NU|<br>Vedi omonimo campo della "Riga<br>1".|
|<br>**Riga 3**<br> <br> <br> <br>|<br>**Riga 3**<br> <br> <br> <br>|<br>**Riga 3**<br> <br> <br> <br>|<br>**Riga 3**<br> <br> <br> <br>|<br>**Riga 3**<br> <br> <br> <br>|<br>**Riga 3**<br> <br> <br> <br>|
|179<br>|Codice Ente<br>|`1413`|`2`|AN<br>|Vedi omonimo campo della "Riga<br>1".<br>|
|180<br>|Sigla Provincia<br>|`1415`|`2`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|181<br>|Codice Tributo<br>|`1417`|`4`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|182|Codice Identificativo|`1421`|`14`|AN|<br>Vedi omonimo campo della "Riga<br>1".|



31


SPECIFICHE TECNICHE PER LA TRASMISSIONE TELEMATICA DEI MODELLI F24 DA
PARTE DEI CONTRIBUENTI

|RECORD DI TIPO "V": Dati contabili F24 (modello con Sezione ACCISE) ****|Col2|Col3|Col4|Col5|Col6|
|---|---|---|---|---|---|
|**CAMPO**<br>|**DESCRIZIONE**<br>|**POSIZIONE **|**CONFIGURAZIONE**<br>|**CONFIGURAZIONE**<br>|**CONTROLLI BLOCCANTI**<br>|
|183<br>|Periodo di Riferimento<br>|`1435`|`6`|NU<br>|Vedi omonimo campo della "Riga<br>1".<br>|
|184|Importo a Debito|`1441`|`15`|NU|<br>Vedi omonimo campo della "Riga<br>1".|
|<br>**Riga 4**<br> <br> <br> <br>|<br>**Riga 4**<br> <br> <br> <br>|<br>**Riga 4**<br> <br> <br> <br>|<br>**Riga 4**<br> <br> <br> <br>|<br>**Riga 4**<br> <br> <br> <br>|<br>**Riga 4**<br> <br> <br> <br>|
|185<br>|Codice Ente<br>|`1456`|`2`|AN<br>|Vedi omonimo campo della "Riga<br>1".<br>|
|186<br>|Sigla Provincia<br>|`1458`|`2`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|187<br>|Codice Tributo<br>|`1460`|`4`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|188<br>|Codice Identificativo<br>|`1464`|`14`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|189<br>|Periodo di Riferimento<br>|`1478`|`6`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|190|Importo a Debito|`1484`|`15`|NU|<br>Vedi omonimo campo della "Riga<br>1".|
|<br>**Riga 5**<br> <br> <br> <br>|<br>**Riga 5**<br> <br> <br> <br>|<br>**Riga 5**<br> <br> <br> <br>|<br>**Riga 5**<br> <br> <br> <br>|<br>**Riga 5**<br> <br> <br> <br>|<br>**Riga 5**<br> <br> <br> <br>|
|191<br>|Codice Ente<br>|`1499`|`2`|AN<br>|Vedi omonimo campo della "Riga<br>1".<br>|
|192<br>|Sigla Provincia<br>|`1501`|`2`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|193<br>|Codice Tributo<br>|`1503`|`4`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|194<br>|Codice Identificativo<br>|`1507`|`14`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|195<br>|Periodo di Riferimento<br>|`1521`|`6`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|196|Importo a Debito|`1527`|`15`|NU|<br>Vedi omonimo campo della "Riga<br>1".|
|<br>**Riga 6**<br> <br> <br> <br>|<br>**Riga 6**<br> <br> <br> <br>|<br>**Riga 6**<br> <br> <br> <br>|<br>**Riga 6**<br> <br> <br> <br>|<br>**Riga 6**<br> <br> <br> <br>|<br>**Riga 6**<br> <br> <br> <br>|
|197<br>|Codice Ente<br>|`1542`|`2`|AN<br>|Vedi omonimo campo della "Riga<br>1".<br>|
|198<br>|Sigla Provincia<br>|`1544`|`2`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|199<br>|Codice Tributo<br>|`1546`|`4`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|200<br>|Codice Identificativo<br>|`1550`|`14`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|201<br>|Periodo di Riferimento<br>|`1564`|`6`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|202|Importo a Debito|`1570`|`15`|NU|<br>Vedi omonimo campo della "Riga<br>1".|
|<br>**Riga 7**<br> <br> <br> <br>|<br>**Riga 7**<br> <br> <br> <br>|<br>**Riga 7**<br> <br> <br> <br>|<br>**Riga 7**<br> <br> <br> <br>|<br>**Riga 7**<br> <br> <br> <br>|<br>**Riga 7**<br> <br> <br> <br>|
|203<br>|Codice Ente<br>|`1585`|`2`|AN<br>|Vedi omonimo campo della "Riga<br>1".<br>|
|204<br>|Sigla Provincia<br>|`1587`|`2`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|205<br>|Codice Tributo<br>|`1589`|`4`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|206<br>|Codice Identificativo<br>|`1593`|`14`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|207<br>|Periodo di Riferimento<br>|`1607`|`6`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|208|Importo a Debito|`1613`|`15`|NU|<br>Vedi omonimo campo della "Riga<br>1".|



32


SPECIFICHE TECNICHE PER LA TRASMISSIONE TELEMATICA DEI MODELLI F24 DA
PARTE DEI CONTRIBUENTI

|RECORD DI TIPO "V": Dati contabili F24 (modello con Sezione ACCISE) ****|Col2|Col3|Col4|Col5|Col6|
|---|---|---|---|---|---|
|**CAMPO**|**DESCRIZIONE**|**POSIZIONE **|**CONFIGURAZIONE**|**CONFIGURAZIONE**|**CONTROLLI BLOCCANTI**|
|**Totali Sezione ACCISE**<br> <br> <br> <br>|**Totali Sezione ACCISE**<br> <br> <br> <br>|**Totali Sezione ACCISE**<br> <br> <br> <br>|**Totali Sezione ACCISE**<br> <br> <br> <br>|**Totali Sezione ACCISE**<br> <br> <br> <br>|**Totali Sezione ACCISE**<br> <br> <br> <br>|
|209<br>|Totale a debito<br>|`1628`|`15`|NU<br>|deve corrispondere alla domma di<br>campi "Importo a Debito" della<br>presente sezione<br>|
|210<br>|Filler<br>|`1643`|`15`|NU<br>|<br>Vale sempre ZERO<br>|
|211<br>|Segno saldo<br>|`1658`|`1`|AN<br>|Nel caso in cui la sezione non è<br>utilizzata dovrà assumere il valore<br>" " (spazio),<br>altrimenti dovrà assumere il valore<br>"P".<br>|
|212|Saldo debito|`1659`|`15`|NU|<br>Assume sempre il valore indicato<br>nel campo "Totale a Debito"|
|<br>**Spazio non utilizzato**<br> <br> <br> <br>|<br>**Spazio non utilizzato**<br> <br> <br> <br>|<br>**Spazio non utilizzato**<br> <br> <br> <br>|<br>**Spazio non utilizzato**<br> <br> <br> <br>|<br>**Spazio non utilizzato**<br> <br> <br> <br>|<br>**Spazio non utilizzato**<br> <br> <br> <br>|
|213|Filler|<br>`1674`|<br>`119`|<br>AN|Vale sempre SPAZI|
|** Saldo Finale**<br> <br> <br> <br>|** Saldo Finale**<br> <br> <br> <br>|** Saldo Finale**<br> <br> <br> <br>|** Saldo Finale**<br> <br> <br> <br>|** Saldo Finale**<br> <br> <br> <br>|** Saldo Finale**<br> <br> <br> <br>|
|214|Saldo finale modello F24|<br>`1793`|<br>`15`|NU|sempre MAGGIORE o UGUALE A<br>ZERO, congruente con gli importi<br>sopra indicati|
|<br>**Estremi del versamento**<br> <br> <br> <br>|<br>**Estremi del versamento**<br> <br> <br> <br>|<br>**Estremi del versamento**<br> <br> <br> <br>|<br>**Estremi del versamento**<br> <br> <br> <br>|<br>**Estremi del versamento**<br> <br> <br> <br>|<br>**Estremi del versamento**<br> <br> <br> <br>|
|215|<br>Data di versamento|<br>`1808`|<br>`8`|<br>NU|Obbligatorio nel formato<br>GGMMAAAA e congruente con<br>quanto indicato sul record M|
|<br>**Spazio non utilizzato**<br> <br> <br> <br>|<br>**Spazio non utilizzato**<br> <br> <br> <br>|<br>**Spazio non utilizzato**<br> <br> <br> <br>|<br>**Spazio non utilizzato**<br> <br> <br> <br>|<br>**Spazio non utilizzato**<br> <br> <br> <br>|<br>**Spazio non utilizzato**<br> <br> <br> <br>|
|216|Filler|<br>`1816`|<br>`82`|<br>AN|impostare a spazi|
|**Ultimi tre caratteri di controllo**<br> <br> <br> <br>|**Ultimi tre caratteri di controllo**<br> <br> <br> <br>|**Ultimi tre caratteri di controllo**<br> <br> <br> <br>|**Ultimi tre caratteri di controllo**<br> <br> <br> <br>|**Ultimi tre caratteri di controllo**<br> <br> <br> <br>|**Ultimi tre caratteri di controllo**<br> <br> <br> <br>|
|217<br>|<br>Filler<br>|<br>`1898`|<br>`1`|<br>AN<br>|<br>Vale sempre "A"<br>|
|218|Filler|`1899`|`2`|AN|Impostare i valori esadecimali '0D'<br>e '0A'<br>(caratteri ASCII 'CR' e 'LF').|



33


SPECIFICHE TECNICHE PER LA TRASMISSIONE TELEMATICA DEI MODELLI F24 DA
PARTE DEI CONTRIBUENTI















|RECORD DI TIPO "V": Dati contabili F24 (pagamenti con Elementi Identificativi) ****|Col2|Col3|Col4|Col5|Col6|
|---|---|---|---|---|---|
|**CAMPO**<br>|**DESCRIZIONE**<br>|**POSIZIONE **|**CONFIGURAZIONE**<br>|**CONFIGURAZIONE**<br>|**CONTROLLI BLOCCANTI**<br>|
|1 <br>|Tipo record<br>|`1 `|`1`|AN<br>|Vale sempre "V"<br>|
|2 <br>|Codice fiscale<br>contribuente**<br>|`2 `|`16`|AN<br>|Obbligatorio, formalmente corretto e<br>congruente con il valore indicato sul<br>record M che lo precede<br>|
|3 <br>|Progressivo modulo<br>|`18`|`8`|NU<br>|<br>Progressivo invio all'interno del flusso,<br>congruente con il valore indicato sul<br>record M che lo precede<br>|
|4 <br>|Spazio a disposizione<br>dell'utente<br>|`26`|`3`|AN<br>|<br> <br>|
|5 <br>|<br>Filler<br>|`29`|`25`|AN<br>|impostare a spazi<br>|
|6 <br>|Spazio a disposizione<br>dell'utente per<br>l'identificazione del<br>modello F24<br>|`54`|`20`|AN<br>|<br>|
|7|<br>Filler|`74`|`16`|AN|impostare a spazi|
|**Identificazione modello**<br> <br> <br> <br>|**Identificazione modello**<br> <br> <br> <br>|**Identificazione modello**<br> <br> <br> <br>|**Identificazione modello**<br> <br> <br> <br>|**Identificazione modello**<br> <br> <br> <br>|**Identificazione modello**<br> <br> <br> <br>|
|8|TIPO MODELLO|<br>`90`|<br>`1`|<br>AN|<br> Vale sempre '8' (modello con Elementi<br>Identificativi)|
|<br>**Sezione Erario**|<br>**Sezione Erario**|<br>**Sezione Erario**|<br>**Sezione Erario**|<br>**Sezione Erario**|<br>**Sezione Erario**|
|**CAMPO**<br>|**DESCRIZIONE**<br>|**POSIZIONE **|**CONFIGURAZIONE**<br>|**CONFIGURAZIONE**<br>|**CONTROLLI BLOCCANTI**<br>|
|9 <br>|Codice ufficio<br>finanziario<br>|`91`|`3`|AN<br>|Obbligatorio nel caso in cui si utilizzi<br>almeno un tributo che lo richieda, in tal<br>caso verrà utilizzato in modo omogeneo<br>ed esclusivamente per il trattamento di<br>tali tributi. Se presente deve essere un<br>codice Ufficio Valido (vedi tabella Codici<br>degli Uffici Finanziari).<br>|
|10|Codice atto|`94`|`11`|NU|<br>Obbligatorio nel caso in cui si utilizzi<br>almeno un tributo che lo richieda, in tal<br>caso verrà utilizzato in modo omogeneo<br>ed esclusivamente per il trattamento di<br>tali tributi. Se presente deve essere<br>formalmente corretto.|
|<br>**Riga 1**<br> <br> <br> <br>|<br>**Riga 1**<br> <br> <br> <br>|<br>**Riga 1**<br> <br> <br> <br>|<br>**Riga 1**<br> <br> <br> <br>|<br>**Riga 1**<br> <br> <br> <br>|<br>**Riga 1**<br> <br> <br> <br>|
|11<br>|Tipo<br>|`105`|`1`|AN<br>|Se la riga è utilizzata, è obbligatorio e<br>deve assumere uno dei valori presenti<br>all'interno della tabella "Tipi di<br>versamento con Elementi Identificativi"<br>pubblicata sul sito WEB dell'A.E.<br>|
|12<br>|Elementi Identificativi<br>|`106`|`17`|AN<br>|<br>Se la riga è utilizzata, è obbligatorio.<br>|
|13<br>|Codice Tributo<br>|`123`|`4`|AN<br>|Se la riga è utilizzata e obbligatorio e<br>deve assumere uno dei valori indicati<br>nella 'Tabella dei Codici Tributo<br>versamenti con Elementi Identificativi',<br>disponibile sul sito WEB dell'A.E.<br>|
|14<br>|Anno di Riferimento<br>|`127`|`4`|NU<br>|<br>Se la riga è utilizzata, indica l'anno<br>d'imposta al quale si riferisce il<br>versamento<br>|
|15|Importo a debito|`131`|`15`|NU|<br>Se la riga è utilizzata, deve essere<br>maggiore di ZERO.|
|<br>**Riga 2**<br> <br> <br> <br>|<br>**Riga 2**<br> <br> <br> <br>|<br>**Riga 2**<br> <br> <br> <br>|<br>**Riga 2**<br> <br> <br> <br>|<br>**Riga 2**<br> <br> <br> <br>|<br>**Riga 2**<br> <br> <br> <br>|
|16<br>|Tipo<br>|`146`|`1`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|17|Elementi Identificativi|`147`|`17`|AN|Vedi omonimo campo della "Riga 1".|


34


SPECIFICHE TECNICHE PER LA TRASMISSIONE TELEMATICA DEI MODELLI F24 DA
PARTE DEI CONTRIBUENTI

|RECORD DI TIPO "V": Dati contabili F24 (pagamenti con Elementi Identificativi) ****|Col2|Col3|Col4|Col5|Col6|
|---|---|---|---|---|---|
|**CAMPO**<br>|**DESCRIZIONE**<br>|**POSIZIONE **|**CONFIGURAZIONE**<br>|**CONFIGURAZIONE**<br>|**CONTROLLI BLOCCANTI**<br>|
|18<br>|Codice Tributo<br>|`164`|`4`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|19<br>|Anno di Riferimento<br>|`168`|`4`|NU<br>|Vedi omonimo campo della "Riga 1".<br>|
|20|Importo a debito|`172`|`15`|NU|Vedi omonimo campo della "Riga 1".|
|**Riga 3**<br> <br> <br> <br>|**Riga 3**<br> <br> <br> <br>|**Riga 3**<br> <br> <br> <br>|**Riga 3**<br> <br> <br> <br>|**Riga 3**<br> <br> <br> <br>|**Riga 3**<br> <br> <br> <br>|
|21<br>|Tipo<br>|`187`|`1`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|22<br>|Elementi Identificativi<br>|`188`|`17`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|23<br>|Codice Tributo<br>|`205`|`4`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|24<br>|Anno di Riferimento<br>|`209`|`4`|NU<br>|Vedi omonimo campo della "Riga 1".<br>|
|25|Importo a debito|`213`|`15`|NU|Vedi omonimo campo della "Riga 1".|
|**Riga 4**<br> <br> <br> <br>|**Riga 4**<br> <br> <br> <br>|**Riga 4**<br> <br> <br> <br>|**Riga 4**<br> <br> <br> <br>|**Riga 4**<br> <br> <br> <br>|**Riga 4**<br> <br> <br> <br>|
|26<br>|Tipo<br>|`228`|`1`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|27<br>|Elementi Identificativi<br>|`229`|`17`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|28<br>|Codice Tributo<br>|`246`|`4`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|29<br>|Anno di Riferimento<br>|`250`|`4`|NU<br>|Vedi omonimo campo della "Riga 1".<br>|
|30|Importo a debito|`254`|`15`|NU|Vedi omonimo campo della "Riga 1".|
|**Riga 5**<br> <br> <br> <br>|**Riga 5**<br> <br> <br> <br>|**Riga 5**<br> <br> <br> <br>|**Riga 5**<br> <br> <br> <br>|**Riga 5**<br> <br> <br> <br>|**Riga 5**<br> <br> <br> <br>|
|31<br>|Tipo<br>|`269`|`1`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|32<br>|Elementi Identificativi<br>|`270`|`17`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|33<br>|Codice Tributo<br>|`287`|`4`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|34<br>|Anno di Riferimento<br>|`291`|`4`|NU<br>|Vedi omonimo campo della "Riga 1".<br>|
|35|Importo a debito|`295`|`15`|NU|Vedi omonimo campo della "Riga 1".|
|**Riga 6**<br> <br> <br> <br>|**Riga 6**<br> <br> <br> <br>|**Riga 6**<br> <br> <br> <br>|**Riga 6**<br> <br> <br> <br>|**Riga 6**<br> <br> <br> <br>|**Riga 6**<br> <br> <br> <br>|
|36<br>|Tipo<br>|`310`|`1`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|37<br>|Elementi Identificativi<br>|`311`|`17`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|38<br>|Codice Tributo<br>|`328`|`4`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|39<br>|Anno di Riferimento<br>|`332`|`4`|NU<br>|Vedi omonimo campo della "Riga 1".<br>|
|40|Importo a debito|`336`|`15`|NU|Vedi omonimo campo della "Riga 1".|
|**Riga 7**<br> <br> <br> <br>|**Riga 7**<br> <br> <br> <br>|**Riga 7**<br> <br> <br> <br>|**Riga 7**<br> <br> <br> <br>|**Riga 7**<br> <br> <br> <br>|**Riga 7**<br> <br> <br> <br>|
|41<br>|Tipo<br>|`351`|`1`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|42<br>|Elementi Identificativi<br>|`352`|`17`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|43<br>|Codice Tributo<br>|`369`|`4`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|44<br>|Anno di Riferimento<br>|`373`|`4`|NU<br>|Vedi omonimo campo della "Riga 1".<br>|
|45|Importo a debito|`377`|`15`|NU|Vedi omonimo campo della "Riga 1".|
|**Riga 8**<br> <br> <br> <br>|**Riga 8**<br> <br> <br> <br>|**Riga 8**<br> <br> <br> <br>|**Riga 8**<br> <br> <br> <br>|**Riga 8**<br> <br> <br> <br>|**Riga 8**<br> <br> <br> <br>|
|46<br>|Tipo<br>|`392`|`1`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|47<br>|Elementi Identificativi<br>|`393`|`17`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|48<br>|Codice Tributo<br>|`410`|`4`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|49<br>|Anno di Riferimento<br>|`414`|`4`|NU<br>|Vedi omonimo campo della "Riga 1".<br>|
|50|Importo a debito|`418`|`15`|NU|Vedi omonimo campo della "Riga 1".|
|**Riga 9**<br> <br> <br> <br>|**Riga 9**<br> <br> <br> <br>|**Riga 9**<br> <br> <br> <br>|**Riga 9**<br> <br> <br> <br>|**Riga 9**<br> <br> <br> <br>|**Riga 9**<br> <br> <br> <br>|
|51<br>|Tipo<br>|`433`|`1`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|52<br>|Elementi Identificativi<br>|`434`|`17`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|53<br>|Codice Tributo<br>|`451`|`4`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|54<br>|Anno di Riferimento<br>|`455`|`4`|NU<br>|Vedi omonimo campo della "Riga 1".<br>|
|55|Importo a debito|`459`|`15`|NU|Vedi omonimo campo della "Riga 1".|
|**Riga 10**<br> <br> <br> <br>|**Riga 10**<br> <br> <br> <br>|**Riga 10**<br> <br> <br> <br>|**Riga 10**<br> <br> <br> <br>|**Riga 10**<br> <br> <br> <br>|**Riga 10**<br> <br> <br> <br>|
|56<br>|Tipo<br>|`474`|`1`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|57|Elementi Identificativi|`475`|`17`|AN|Vedi omonimo campo della "Riga 1".|



35


SPECIFICHE TECNICHE PER LA TRASMISSIONE TELEMATICA DEI MODELLI F24 DA
PARTE DEI CONTRIBUENTI

|RECORD DI TIPO "V": Dati contabili F24 (pagamenti con Elementi Identificativi) ****|Col2|Col3|Col4|Col5|Col6|
|---|---|---|---|---|---|
|**CAMPO**<br>|**DESCRIZIONE**<br>|**POSIZIONE **|**CONFIGURAZIONE**<br>|**CONFIGURAZIONE**<br>|**CONTROLLI BLOCCANTI**<br>|
|58<br>|Codice Tributo<br>|`492`|`4`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|59<br>|Anno di Riferimento<br>|`496`|`4`|NU<br>|Vedi omonimo campo della "Riga 1".<br>|
|60|Importo a debito|`500`|`15`|NU|Vedi omonimo campo della "Riga 1".|
|**Riga 11**<br> <br> <br> <br>|**Riga 11**<br> <br> <br> <br>|**Riga 11**<br> <br> <br> <br>|**Riga 11**<br> <br> <br> <br>|**Riga 11**<br> <br> <br> <br>|**Riga 11**<br> <br> <br> <br>|
|61<br>|Tipo<br>|`515`|`1`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|62<br>|Elementi Identificativi<br>|`516`|`17`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|63<br>|Codice Tributo<br>|`533`|`4`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|64<br>|Anno di Riferimento<br>|`537`|`4`|NU<br>|Vedi omonimo campo della "Riga 1".<br>|
|65|Importo a debito|`541`|`15`|NU|Vedi omonimo campo della "Riga 1".|
|**Riga 12**<br> <br> <br> <br>|**Riga 12**<br> <br> <br> <br>|**Riga 12**<br> <br> <br> <br>|**Riga 12**<br> <br> <br> <br>|**Riga 12**<br> <br> <br> <br>|**Riga 12**<br> <br> <br> <br>|
|66<br>|Tipo<br>|`556`|`1`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|67<br>|Elementi Identificativi<br>|`557`|`17`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|68<br>|Codice Tributo<br>|`574`|`4`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|69<br>|Anno di Riferimento<br>|`578`|`4`|NU<br>|Vedi omonimo campo della "Riga 1".<br>|
|70|Importo a debito|`582`|`15`|NU|Vedi omonimo campo della "Riga 1".|
|**Riga 13**<br> <br> <br> <br>|**Riga 13**<br> <br> <br> <br>|**Riga 13**<br> <br> <br> <br>|**Riga 13**<br> <br> <br> <br>|**Riga 13**<br> <br> <br> <br>|**Riga 13**<br> <br> <br> <br>|
|71<br>|Tipo<br>|`597`|`1`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|72<br>|Elementi Identificativi<br>|`598`|`17`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|73<br>|Codice Tributo<br>|`615`|`4`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|74<br>|Anno di Riferimento<br>|`619`|`4`|NU<br>|Vedi omonimo campo della "Riga 1".<br>|
|75|Importo a debito|`623`|`15`|NU|Vedi omonimo campo della "Riga 1".|
|**Riga 14**<br> <br> <br> <br>|**Riga 14**<br> <br> <br> <br>|**Riga 14**<br> <br> <br> <br>|**Riga 14**<br> <br> <br> <br>|**Riga 14**<br> <br> <br> <br>|**Riga 14**<br> <br> <br> <br>|
|76<br>|Tipo<br>|`638`|`1`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|77<br>|Elementi Identificativi<br>|`639`|`17`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|78<br>|Codice Tributo<br>|`656`|`4`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|79<br>|Anno di Riferimento<br>|`660`|`4`|NU<br>|Vedi omonimo campo della "Riga 1".<br>|
|80|Importo a debito|`664`|`15`|NU|Vedi omonimo campo della "Riga 1".|
|**Riga 15**<br> <br> <br> <br>|**Riga 15**<br> <br> <br> <br>|**Riga 15**<br> <br> <br> <br>|**Riga 15**<br> <br> <br> <br>|**Riga 15**<br> <br> <br> <br>|**Riga 15**<br> <br> <br> <br>|
|81<br>|Tipo<br>|`679`|`1`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|82<br>|Elementi Identificativi<br>|`680`|`17`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|83<br>|Codice Tributo<br>|`697`|`4`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|84<br>|Anno di Riferimento<br>|`701`|`4`|NU<br>|Vedi omonimo campo della "Riga 1".<br>|
|85|Importo a debito|`705`|`15`|NU|Vedi omonimo campo della "Riga 1".|
|**Riga 16**<br> <br> <br> <br>|**Riga 16**<br> <br> <br> <br>|**Riga 16**<br> <br> <br> <br>|**Riga 16**<br> <br> <br> <br>|**Riga 16**<br> <br> <br> <br>|**Riga 16**<br> <br> <br> <br>|
|86<br>|Tipo<br>|`720`|`1`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|87<br>|Elementi Identificativi<br>|`721`|`17`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|88<br>|Codice Tributo<br>|`738`|`4`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|89<br>|Anno di Riferimento<br>|`742`|`4`|NU<br>|Vedi omonimo campo della "Riga 1".<br>|
|90|Importo a debito|`746`|`15`|NU|Vedi omonimo campo della "Riga 1".|
|**Riga 17**<br> <br> <br> <br>|**Riga 17**<br> <br> <br> <br>|**Riga 17**<br> <br> <br> <br>|**Riga 17**<br> <br> <br> <br>|**Riga 17**<br> <br> <br> <br>|**Riga 17**<br> <br> <br> <br>|
|91<br>|Tipo<br>|`761`|`1`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|92<br>|Elementi Identificativi<br>|`762`|`17`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|93<br>|Codice Tributo<br>|`779`|`4`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|94<br>|Anno di Riferimento<br>|`783`|`4`|NU<br>|Vedi omonimo campo della "Riga 1".<br>|
|95|Importo a debito|`787`|`15`|NU|Vedi omonimo campo della "Riga 1".|
|**Riga 18**<br> <br> <br> <br>|**Riga 18**<br> <br> <br> <br>|**Riga 18**<br> <br> <br> <br>|**Riga 18**<br> <br> <br> <br>|**Riga 18**<br> <br> <br> <br>|**Riga 18**<br> <br> <br> <br>|
|96<br>|Tipo<br>|`802`|`1`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|97|Elementi Identificativi|`803`|`17`|AN|Vedi omonimo campo della "Riga 1".|



36


SPECIFICHE TECNICHE PER LA TRASMISSIONE TELEMATICA DEI MODELLI F24 DA
PARTE DEI CONTRIBUENTI

|RECORD DI TIPO "V": Dati contabili F24 (pagamenti con Elementi Identificativi) ****|Col2|Col3|Col4|Col5|Col6|
|---|---|---|---|---|---|
|**CAMPO**<br>|**DESCRIZIONE**<br>|**POSIZIONE **|**CONFIGURAZIONE**<br>|**CONFIGURAZIONE**<br>|**CONTROLLI BLOCCANTI**<br>|
|98<br>|Codice Tributo<br>|`820`|`4`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|99<br>|Anno di Riferimento<br>|`824`|`4`|NU<br>|Vedi omonimo campo della "Riga 1".<br>|
|100|Importo a debito|`828`|`15`|NU|Vedi omonimo campo della "Riga 1".|
|**Riga 19**<br> <br> <br> <br>|**Riga 19**<br> <br> <br> <br>|**Riga 19**<br> <br> <br> <br>|**Riga 19**<br> <br> <br> <br>|**Riga 19**<br> <br> <br> <br>|**Riga 19**<br> <br> <br> <br>|
|101<br>|Tipo<br>|`843`|`1`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|102<br>|Elementi Identificativi<br>|`844`|`17`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|103<br>|Codice Tributo<br>|`861`|`4`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|104<br>|Anno di Riferimento<br>|`865`|`4`|NU<br>|Vedi omonimo campo della "Riga 1".<br>|
|105|Importo a debito|`869`|`15`|NU|Vedi omonimo campo della "Riga 1".|
|**Riga 20**<br> <br> <br> <br>|**Riga 20**<br> <br> <br> <br>|**Riga 20**<br> <br> <br> <br>|**Riga 20**<br> <br> <br> <br>|**Riga 20**<br> <br> <br> <br>|**Riga 20**<br> <br> <br> <br>|
|106<br>|Tipo<br>|`884`|`1`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|107<br>|Elementi Identificativi<br>|`885`|`17`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|108<br>|Codice Tributo<br>|`902`|`4`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|109<br>|Anno di Riferimento<br>|`906`|`4`|NU<br>|Vedi omonimo campo della "Riga 1".<br>|
|110|Importo a debito|`910`|`15`|NU|Vedi omonimo campo della "Riga 1".|
|**Riga 21**<br> <br> <br> <br>|**Riga 21**<br> <br> <br> <br>|**Riga 21**<br> <br> <br> <br>|**Riga 21**<br> <br> <br> <br>|**Riga 21**<br> <br> <br> <br>|**Riga 21**<br> <br> <br> <br>|
|111<br>|Tipo<br>|`925`|`1`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|112<br>|Elementi Identificativi<br>|`926`|`17`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|113<br>|Codice Tributo<br>|`943`|`4`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|114<br>|Anno di Riferimento<br>|`947`|`4`|NU<br>|Vedi omonimo campo della "Riga 1".<br>|
|115|Importo a debito|`951`|`15`|NU|Vedi omonimo campo della "Riga 1".|
|**Riga 22**<br> <br> <br> <br>|**Riga 22**<br> <br> <br> <br>|**Riga 22**<br> <br> <br> <br>|**Riga 22**<br> <br> <br> <br>|**Riga 22**<br> <br> <br> <br>|**Riga 22**<br> <br> <br> <br>|
|116<br>|Tipo<br>|`966`|`1`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|117<br>|Elementi Identificativi<br>|`967`|`17`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|118<br>|Codice Tributo<br>|`984`|`4`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|119<br>|Anno di Riferimento<br>|`988`|`4`|NU<br>|Vedi omonimo campo della "Riga 1".<br>|
|120|Importo a debito|`992`|`15`|NU|Vedi omonimo campo della "Riga 1".|
|**Riga 23**<br> <br> <br> <br>|**Riga 23**<br> <br> <br> <br>|**Riga 23**<br> <br> <br> <br>|**Riga 23**<br> <br> <br> <br>|**Riga 23**<br> <br> <br> <br>|**Riga 23**<br> <br> <br> <br>|
|121<br>|Tipo<br>|`1007`|`1`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|122<br>|Elementi Identificativi<br>|`1008`|`17`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|123<br>|Codice Tributo<br>|`1025`|`4`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|124<br>|Anno di Riferimento<br>|`1029`|`4`|NU<br>|Vedi omonimo campo della "Riga 1".<br>|
|125|Importo a debito|`1033`|`15`|NU|Vedi omonimo campo della "Riga 1".|
|**Riga 24**<br> <br> <br> <br>|**Riga 24**<br> <br> <br> <br>|**Riga 24**<br> <br> <br> <br>|**Riga 24**<br> <br> <br> <br>|**Riga 24**<br> <br> <br> <br>|**Riga 24**<br> <br> <br> <br>|
|126<br>|Tipo<br>|`1048`|`1`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|127<br>|Elementi Identificativi<br>|`1049`|`17`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|128<br>|Codice Tributo<br>|`1066`|`4`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|129<br>|Anno di Riferimento<br>|`1070`|`4`|NU<br>|Vedi omonimo campo della "Riga 1".<br>|
|130|Importo a debito|`1074`|`15`|NU|Vedi omonimo campo della "Riga 1".|
|**Riga 25**<br> <br> <br> <br>|**Riga 25**<br> <br> <br> <br>|**Riga 25**<br> <br> <br> <br>|**Riga 25**<br> <br> <br> <br>|**Riga 25**<br> <br> <br> <br>|**Riga 25**<br> <br> <br> <br>|
|131<br>|Tipo<br>|`1089`|`1`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|132<br>|Elementi Identificativi<br>|`1090`|`17`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|133<br>|Codice Tributo<br>|`1107`|`4`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|134<br>|Anno di Riferimento<br>|`1111`|`4`|NU<br>|Vedi omonimo campo della "Riga 1".<br>|
|135|Importo a debito|`1115`|`15`|NU|Vedi omonimo campo della "Riga 1".|
|**Riga 26**<br> <br> <br> <br>|**Riga 26**<br> <br> <br> <br>|**Riga 26**<br> <br> <br> <br>|**Riga 26**<br> <br> <br> <br>|**Riga 26**<br> <br> <br> <br>|**Riga 26**<br> <br> <br> <br>|
|136<br>|Tipo<br>|`1130`|`1`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|137|Elementi Identificativi|`1131`|`17`|AN|Vedi omonimo campo della "Riga 1".|



37


SPECIFICHE TECNICHE PER LA TRASMISSIONE TELEMATICA DEI MODELLI F24 DA
PARTE DEI CONTRIBUENTI

|RECORD DI TIPO "V": Dati contabili F24 (pagamenti con Elementi Identificativi) ****|Col2|Col3|Col4|Col5|Col6|
|---|---|---|---|---|---|
|**CAMPO**<br>|**DESCRIZIONE**<br>|**POSIZIONE **|**CONFIGURAZIONE**<br>|**CONFIGURAZIONE**<br>|**CONTROLLI BLOCCANTI**<br>|
|138<br>|Codice Tributo<br>|`1148`|`4`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|139<br>|Anno di Riferimento<br>|`1152`|`4`|NU<br>|Vedi omonimo campo della "Riga 1".<br>|
|140|Importo a debito|`1156`|`15`|NU|Vedi omonimo campo della "Riga 1".|
|**Riga 27**<br> <br> <br> <br>|**Riga 27**<br> <br> <br> <br>|**Riga 27**<br> <br> <br> <br>|**Riga 27**<br> <br> <br> <br>|**Riga 27**<br> <br> <br> <br>|**Riga 27**<br> <br> <br> <br>|
|141<br>|Tipo<br>|`1171`|`1`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|142<br>|Elementi Identificativi<br>|`1172`|`17`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|143<br>|Codice Tributo<br>|`1189`|`4`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|144<br>|Anno di Riferimento<br>|`1193`|`4`|NU<br>|Vedi omonimo campo della "Riga 1".<br>|
|145|Importo a debito|`1197`|`15`|NU|Vedi omonimo campo della "Riga 1".|
|**Riga 28**<br> <br> <br> <br>|**Riga 28**<br> <br> <br> <br>|**Riga 28**<br> <br> <br> <br>|**Riga 28**<br> <br> <br> <br>|**Riga 28**<br> <br> <br> <br>|**Riga 28**<br> <br> <br> <br>|
|146<br>|Tipo<br>|`1212`|`1`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|147<br>|Elementi Identificativi<br>|`1213`|`17`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|148<br>|Codice Tributo<br>|`1230`|`4`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|149<br>|Anno di Riferimento<br>|`1234`|`4`|NU<br>|Vedi omonimo campo della "Riga 1".<br>|
|150|Importo a debito|`1238`|`15`|NU|Vedi omonimo campo della "Riga 1".|
|**Totali di Sezione**<br> <br> <br> <br>|**Totali di Sezione**<br> <br> <br> <br>|**Totali di Sezione**<br> <br> <br> <br>|**Totali di Sezione**<br> <br> <br> <br>|**Totali di Sezione**<br> <br> <br> <br>|**Totali di Sezione**<br> <br> <br> <br>|
|151<br>|Totale a Debito<br>|`1253`|`15`|NU<br>|Obbligatorio e maggiore di ZERO. Dovrà<br>corrispondere alla somma di valori<br>indicati nei campi "Importo a debito"<br>|
|152<br>|Filler<br>|`1268`|`15`|NU<br>|<br>Assume il valore '000000000000000'<br>|
|153<br>|Segno saldo<br>|`1283`|`1`|AN<br>|Assume sempre il valore "P"<br>|
|154|Saldo di Sezione|`1284`|`15`|NU|Assume sempre il valore indicato nel<br>"Totale a Debito"|
|<br>**Spazio non utilizzato**<br> <br> <br> <br>|<br>**Spazio non utilizzato**<br> <br> <br> <br>|<br>**Spazio non utilizzato**<br> <br> <br> <br>|<br>**Spazio non utilizzato**<br> <br> <br> <br>|<br>**Spazio non utilizzato**<br> <br> <br> <br>|<br>**Spazio non utilizzato**<br> <br> <br> <br>|
|155|Filler|`1299`|`494`|AN|Impostare a spazi|
|** Saldo Finale**<br> <br> <br> <br>|** Saldo Finale**<br> <br> <br> <br>|** Saldo Finale**<br> <br> <br> <br>|** Saldo Finale**<br> <br> <br> <br>|** Saldo Finale**<br> <br> <br> <br>|** Saldo Finale**<br> <br> <br> <br>|
|156|Saldo finale modello<br>F24|`1793`|`15`|NU|Assume sempre il valore indicato nel<br>"Totale a Debito"|
|<br> <br>**Estremi del versamento**<br> <br> <br> <br>|<br> <br>**Estremi del versamento**<br> <br> <br> <br>|<br> <br>**Estremi del versamento**<br> <br> <br> <br>|<br> <br>**Estremi del versamento**<br> <br> <br> <br>|<br> <br>**Estremi del versamento**<br> <br> <br> <br>|<br> <br>**Estremi del versamento**<br> <br> <br> <br>|
|157|Data di versamento|`1808`|`8`|NU|Obbligatorio nel formato GGMMAAAA e<br>congruente con quanto indicato sul<br>record M|
|<br>**Spazio non utilizzato**<br> <br> <br> <br>|<br>**Spazio non utilizzato**<br> <br> <br> <br>|<br>**Spazio non utilizzato**<br> <br> <br> <br>|<br>**Spazio non utilizzato**<br> <br> <br> <br>|<br>**Spazio non utilizzato**<br> <br> <br> <br>|<br>**Spazio non utilizzato**<br> <br> <br> <br>|
|158|Filler|`1816`|`82`|AN|impostare a spazi|
|**Ultimi tre caratteri di controllo**<br> <br> <br> <br>|**Ultimi tre caratteri di controllo**<br> <br> <br> <br>|**Ultimi tre caratteri di controllo**<br> <br> <br> <br>|**Ultimi tre caratteri di controllo**<br> <br> <br> <br>|**Ultimi tre caratteri di controllo**<br> <br> <br> <br>|**Ultimi tre caratteri di controllo**<br> <br> <br> <br>|
|159<br>|Filler<br>|`1898`|`1`|AN<br>|Vale sempre "A"<br>|
|160|Filler|`1899`|`2`|AN|Impostare i valori esadecimali '0D' e '0A'<br>(caratteri ASCII 'CR' e 'LF').|



38


SPECIFICHE TECNICHE PER LA TRASMISSIONE TELEMATICA DEI MODELLI F24 DA
PARTE DEI CONTRIBUENTI









|RECORD DI TIPO "Z": Record di coda|Col2|Col3|Col4|Col5|Col6|
|---|---|---|---|---|---|
|**CAMPO**<br>|**DESCRIZIONE**<br>|**POSIZIONE **|**CONFIGURAZIONE**<br>|**CONFIGURAZIONE**<br>|**CONTROLLI BLOCCANTI**<br>|
|1 <br>|Tipo record<br>|`1 `|`1`|AN<br>|Vale sempre "Z".<br>|
|2 <br>|Filler<br>|`2 `|`14`|AN<br>|Impostare a spazi<br>|
|3 <br>|Numero record di tipo<br>'V'<br>|`16`|`9`|NU<br>|Numero dei record di tipo V registrati nel<br>file<br>|
|4|<br>Numero record di tipo<br>'M'|`25`|`9`|NU|<br>Vale sempre 1|
|<br>**Spazio non utilizzato**<br> <br> <br> <br>|<br>**Spazio non utilizzato**<br> <br> <br> <br>|<br>**Spazio non utilizzato**<br> <br> <br> <br>|<br>**Spazio non utilizzato**<br> <br> <br> <br>|<br>**Spazio non utilizzato**<br> <br> <br> <br>|<br>**Spazio non utilizzato**<br> <br> <br> <br>|
|4|Filler|<br>`34`|<br>`1864`|<br>AN|<br>Impostare a spazi|
|**Ultimi tre caratteri di controllo del record**<br> <br> <br> <br>|**Ultimi tre caratteri di controllo del record**<br> <br> <br> <br>|**Ultimi tre caratteri di controllo del record**<br> <br> <br> <br>|**Ultimi tre caratteri di controllo del record**<br> <br> <br> <br>|**Ultimi tre caratteri di controllo del record**<br> <br> <br> <br>|**Ultimi tre caratteri di controllo del record**<br> <br> <br> <br>|
|5 <br>|<br>Filler<br>|<br>`1898`|<br>`1`|<br>AN<br>|<br>Vale sempre "A"<br>|
|6|Filler|`1899`|`2`|AN|Impostare i valori esadecimali '0D' e '0A'<br>(caratteri ASCII 'CR' e 'LF').|


39


SPECIFICHE TECNICHE PER LA TRASMISSIONE TELEMATICA DEI MODELLI F24 DA
PARTE DEI CONTRIBUENTI

|NOTE|Col2|
|---|---|
|`* `|<br> `Nella sezione ERARIO è possibile indicare una sola coppia di Codice`<br>`Ufficio / Codice Atto, pertanto nel caso di tributi con coppie distinte di`<br>`Codice Ufficio / Codice Atto, sarà necessario inviare due record V`<br>`distinti.`|
|`** `|`Relativamente ai formalismi dei seguenti dati:`<br>`  Codice Fiscale,`<br>`  Matricola INPS,`<br>`  Codice di Controllo della Posizione Assicurativa dell'INAIL,`<br>`  Codice Posizione Assicurativa dell'INPDAI;`<br>`occorre far riferimento alle specifiche tecniche rilasciate dalle`<br>`amministrazioni di competenza.`|
|`*** `|`Nella sezione ICI e Altri Tributi Locali la detrazione abitazione`<br>`principale può comparire una sola volta congruentemente al tributo`<br>`indicato.`<br>`Inoltre l'indicazione di un eventuale importo a credito su tributi ICI,`<br>`compatibilmente con il tributo selezionato, prevede la presenza`<br>`obbligatoria di un debito totale sullo stesso comune, di importo uguale o`<br>`superiore al credito indicato.`|
|`**** `|`Tutti i record di tipo "V" posti di seguito al record di tipo "M" dovranno`<br>`essere omogenei per tipologia. Ovvero non potrà essere inoltrato il`<br>`pagamento composto nel seguente modo:`<br>`Record "A" ( Record di Testa );`<br>`Record "M" ( Dati Anagrafici );`<br>`Record "V" ( Tipo ICI );`<br>`Record "V" ( Tipo ACCISE );`<br>`Record "V" ( Tipo Elementi Identificativi);`<br>`..........................`<br>`Record "Z" ( Record di Coda ).`|



40


SPECIFICHE TECNICHE PER LA TRASMISSIONE TELEMATICA DEI MODELLI F24 DA
PARTE DEGLI INTERMEDIARI

# **Specifiche tecniche per la trasmissione telematica dei Modelli** **F24 da parte degli intermediari**


SPECIFICHE TECNICHE PER LA TRASMISSIONE TELEMATICA DEI MODELLI F24 DA
PARTE DEGLI INTERMEDIARI

## **1. AVVERTENZE GENERALI**


Gli intermediari abilitati ai servizi telematici Entratel che compilano il modello F24 tramite il
software predisposto dall’Agenzia delle Entrate ovvero con strumenti informatici diversi, dopo
l’adesione all’apposita convenzione, possono trasmettere i dati dei versamenti ed effettuare il
relativo pagamento all’Agenzia stessa per via telematica.

Il contenuto e le caratteristiche della fornitura dei dati da trasmettere sono riportati nelle specifiche
tecniche di seguito esposte.


Si precisa che la non rispondenza dei dati alle regole descritte nelle specifiche tecniche **non**
**consente l’invio del flusso e non permette l’esecuzione dei versamenti.**


La verifica della correttezza formale dei dati dovrà essere effettuata, prima di procedere alla
trasmissione del file contenente i modelli F24 per i pagamenti, utilizzando l’apposito software
distribuito dall’Agenzia delle Entrate disponibile all’interno dell’applicazione ENTRATEL.

## **2. CONTENUTO DELLA FORNITURA**


**2.1 Generalità**


Ciascuna fornitura dei dati in via telematica si compone di una sequenza di record aventi la
lunghezza fissa di 1.900 caratteri.


Ciascun record presente nella fornitura è contraddistinto da uno specifico “tipo-record” che ne
individua il contenuto e che determina l’ordinamento dei record all’interno della fornitura
stessa.


I record previsti per la fornitura dei versamenti Mod. F24 sono:


      - record di tipo “A”: è il record di testa della fornitura e contiene i dati identificativi
della fornitura e del soggetto responsabile dell’invio telematico;

      - record di tipo “M”: è il record che contiene tutti i dati anagrafici e di residenza del
contribuente presenti sul modello di versamento F24; Nel caso di ‘ **Flusso da**
**Intermediari con addebito sui conti dei rispettivi contribuenti** ’ (Campo Flag
Origine = ‘E’), conterrà anche le informazioni necessarie ad effettuare l’eventuale
addebito sul Conto Corrente. Tale record contiene, inoltre, i dati dell’eventuale
soggetto coobbligato, nonché, qualora diverso dal contribuente, i dati anagrafici e
di residenza del versante;

      - record di tipo “V”: è il record che contiene tutti i dati contabili presenti sul
modello di versamento F24;

      - record di tipo “Z”: è il record di coda della fornitura e contiene alcuni dati
riepilogativi della fornitura stessa.


2


SPECIFICHE TECNICHE PER LA TRASMISSIONE TELEMATICA DEI MODELLI F24 DA
PARTE DEGLI INTERMEDIARI


**2.2** **La sequenza dei record**


La sequenza dei record all’interno della fornitura deve rispettare le seguenti regole:


    - presenza di un solo record di tipo “A”, posizionato come primo record della fornitura;


    - da 1 a 999 sequenze dei due diversi tipi record per ciascun versamento, ogni sequenza
raggruppa informazioni omogenee per tipologia di modello (“Modello F24 – ICI”,
“Modello F24 – ACCISE” o “Modello F24 - Elementi Identificativi”):


       - 1 record di tipo “M” contenente i dati anagrafici e di residenza del contribuente
nonché le informazioni necessarie ad effettuare il relativo addebito sul Conto
Corrente;


       - almeno 1 record di tipo “V” e non più di 999 per ciascun Record M, contenente i dati
contabili presenti sul modello F24; nel caso in cui fosse necessario utilizzare più
modelli, essi dovranno essere della stessa tipologia;


       - presenza di un solo record di tipo “Z”, posizionato come ultimo record della
fornitura.


**2.3** **La struttura dei record**


I record di tipo “A”, “M”, “V” e “Z” contengono unicamente campi posizionali, ovvero
campi la cui posizione all’interno del record è fissa. La posizione, la lunghezza ed il formato
di tali campi sono esposti in dettaglio nelle specifiche di seguito riportate.


In coda ai record di ciascun tipo sono riportati 3 caratteri di controllo, così come descritto in
dettaglio nelle specifiche che seguono.


**2.4** **La struttura dei dati**


I campi dei record di tipo “A”, “M”, “V”, “Z”, possono assumere struttura numerica o
alfanumerica e nelle specifiche che seguono per ciascuno di essi è indicato, rispettivamente,
il simbolo NU o AN.


L’allineamento dei dati è a destra per i campi a struttura numerica (con riempimento a zeri
dei caratteri non significativi) ed a sinistra per quelli a struttura alfanumerica (con
riempimento a spazi dei caratteri non significativi) salvo formalismi specifici appositamente
richiesti.


I campi devono essere inizializzati con impostazione di zeri se a struttura numerica e di
spazi se a struttura alfanumerica.


Gli importi devono essere espressi in centesimo di euro.


3


SPECIFICHE TECNICHE PER LA TRASMISSIONE TELEMATICA DEI MODELLI F24 DA
PARTE DEGLI INTERMEDIARI

**2.5** **Il trattamento del Codice Fiscale**


**I Codici Fiscali di Persone Fisiche o Società riportati nel modello F24 devono essere**
**formalmente corretti e correttamente strutturati** secondo quanto definito negli articoli 7
e 9 del Decreto Ministeriale del 23 Dicembre 1976 (G.U. n. 345 del 29 Dicembre 1976).


**2.6** **Il trattamento della matricola INPS e posizione assicurativa INAIL e INPDAI**


Relativamente ai formalismi delle matricole INPS, delle posizioni assicurative INAIL e
delle posizioni assicurative INPDAI bisogna fare riferimento alle specifiche tecniche
rilasciate dalle amministrazioni di competenza.


**2.7** **Avvertenze particolari**


I versamenti tramite intermediario possono essere trasmessi soltanto attraverso il
collegamento Entratel.


Di regola il versamento è effettuato con addebito sul conto corrente del contribuente e
pertanto il codice fiscale del titolare del conto di addebito deve coincidere con il codice
fiscale del contribuente, tranne che nei casi particolari di seguito descritti.


In alternativa, i versamenti dei contribuenti possono essere addebitati cumulativamente sul
conto corrente dell’intermediario che trasmette i modelli F24.


**Casi particolari** :


   - **Pagamento per conto di un contribuente ‘persona fisica’ eseguito dall’erede, dal**
**genitore/tutore o dal curatore fallimentare**


Il versamento può essere effettuato da un soggetto diverso dal contribuente ‘persona
fisica’, nei casi in cui tale soggetto è ‘genitore/tutore’ (codice ‘02’), ‘erede’ (codice ‘07’)

      - ‘curatore fallimentare’ (codice ‘03’) del contribuente.


In questi casi, devono essere obbligatoriamente impostati tutti i campi della sezione
**“dati di chi effettua il pagamento per altri”,** presenti sul tipo record “M”. Tali
versamenti devono essere addebitati sul conto corrente del soggetto versante
(‘genitore/tutore’, ‘curatore fallimentare’, ‘erede’).


   - **Soggetto che effettua il versamento per conto di ‘persone non fisiche’, in qualità di**
**‘rappresentante legale/socio amministratore’ ovvero di ‘curatore fallimentare’**


Il versamento è sempre effettuato da un soggetto diverso dal contribuente se
quest’ultimo è “persona non fisica”, in qualità di ‘rappresentante legale/socio
amministratore’ oppure ‘curatore fallimentare’ del contribuente medesimo; pertanto,
anche in tali casi devono essere obbligatoriamente impostati tutti i campi presenti nella
sezione **“dati di chi presenta il versamento per altri”,** previsti sul tipo record “M ”.


Nel caso in cui si tratti di versamento eseguito dal ‘rappresentante legale/socio
amministratore’, l’addebito del saldo dovrà avvenire sul conto del contribuente “persona
non fisica”, mentre nell’altro caso avverrà sul conto corrente intestato al ‘curatore


4


SPECIFICHE TECNICHE PER LA TRASMISSIONE TELEMATICA DEI MODELLI F24 DA
PARTE DEGLI INTERMEDIARI

fallimentare’. Di conseguenza, dovrà coerentemente essere compilato il campo n. 41 del
record tipo “M” con il codice fiscale del titolare del conto.


   - **Versamento eseguito da un soggetto in qualità di ‘garante/terzo datore’ del**
**contribuente**


Nei casi previsti dalla normativa di riferimento, i versamenti possono anche essere
eseguiti dal ‘garante/terzo datore’ del contribuente. Se il ‘garante/terzo datore’ è un
soggetto ‘persona non fisica”, la sezione **“dati di chi effettua il pagamento per altri”,**
presente sul tipo record “M”, dovrà essere compilata con i dati relativi al
‘rappresentante legale/socio amministratore’ (codice ‘1’) del ‘garante/terzo datore’; in
caso contrario, la sezione non dovrà essere compilata.


Inoltre, nel record ‘M’ dovranno essere compilati il campo 37 (codice identificativo del
coobbligato) con il valore ‘60’ ed il campo 38 (codice fiscale del coobbligato) con il
codice fiscale del ‘Garante/Terzo datore’.


Il versamento dovrà essere addebitato sul conto corrente del ‘Garante/Terzo datore’ e
pertanto il codice fiscale di quest’ultimo dovrà essere indicato nel campo n. 41 del
record tipo “M” (codice fiscale del titolare del conto).


**Data di esecuzione del versamento**


Il versamento si considera eseguito e l’eventuale addebito del saldo sarà richiesto:


a) alla “data di versamento” indicata nel campo 49 del record ‘M’, per i versamenti

pervenuti entro tale data;


b) alla data di ricezione del flusso, per i versamenti pervenuti successivamente alla

“data di versamento” indicata nel citato campo 49 del record ‘M’.


Si precisa che, in caso di forniture contenenti un record M seguito da più record “V”
attribuiti allo stesso contribuente, la data di versamento indicata deve essere omogenea su
tutti i record “V”.


**2.8** **Tabelle di decodifica**


Per tutte le tabelle referenziate nelle specifiche tecniche di fornitura si rimanda al sito
Internet dell’Agenzia delle Entrate (www.agenziaentrate.gov.it).


Di seguito viene descritto il contenuto informativo dei record inseriti nella fornitura dei dati da
inviare all’Agenzia delle Entrate.


5


SPECIFICHE TECNICHE PER LA TRASMISSIONE TELEMATICA DEI MODELLI F24 DA
PARTE DEGLI INTERMEDIARI






















































|RECORD DI TIPO "A": Record di testa|Col2|Col3|Col4|Col5|Col6|
|---|---|---|---|---|---|
|**CAMPO**<br>|**DESCRIZIONE**<br>|**POSIZIONE **|**CONFIGURAZIONE**<br>|**CONFIGURAZIONE**<br>|**CONTROLLI BLOCCANTI**<br>|
|1 <br>|Tipo record<br>|`1 `|`1`|AN<br>|Vale sempre "A"<br>|
|2 <br>|Filler<br>|`2 `|`14`|AN<br>|Impostare a spazi<br>|
|3 <br>|Codice fornitura<br>|`16`|`5`|AN<br>|Vale "F24A0"<br>|
|4 <br>|Tipo fornitore<br>|`21`|`2`|AN<br>|Può assumere i seguenti valori:<br>04 - Persona fisica<br>14 - Persona non fisica<br>|
|5|Codice fiscale del<br>fornitore**|`23`|`16`|AN|Obbligatorio e formalmente corretto|
|<br>**Dati riservati al fornitore persona fisica**<br>**(da impostare sempre e solo se tipo fornitore = "04")**<br> <br> <br> <br>|<br>**Dati riservati al fornitore persona fisica**<br>**(da impostare sempre e solo se tipo fornitore = "04")**<br> <br> <br> <br>|<br>**Dati riservati al fornitore persona fisica**<br>**(da impostare sempre e solo se tipo fornitore = "04")**<br> <br> <br> <br>|<br>**Dati riservati al fornitore persona fisica**<br>**(da impostare sempre e solo se tipo fornitore = "04")**<br> <br> <br> <br>|<br>**Dati riservati al fornitore persona fisica**<br>**(da impostare sempre e solo se tipo fornitore = "04")**<br> <br> <br> <br>|<br>**Dati riservati al fornitore persona fisica**<br>**(da impostare sempre e solo se tipo fornitore = "04")**<br> <br> <br> <br>|
|6 <br>|Cognome<br>|`39`|`24`|AN<br>|Obbligatorio e congruente con il C.F.<br>|
|7 <br>|Nome<br>|`63`|`20`|AN<br>|Obbligatorio e congruente con il C.F.<br>|
|8 <br>|Sesso<br>|`83`|`1`|AN<br>|Può assumere i valori 'F' o 'M' e<br>congruente con il C.F.<br>|
|9 <br>|Data di nascita<br>|`84`|`8`|NU<br>|<br>Nel formato GGMMAAAA  e congruente<br>con il C.F.<br>|
|10<br>|Comune o stato<br>estero di nascita<br>|`92`|`40`|AN<br>|<br>Obbligatorio<br>|
|11<br>|<br>Sigla della provincia<br>di nascita<br>|`132`|`2`|AN<br>|Deve essere un sigla di provincia italiana,<br>con estensione alle provincie soppresse o<br>EE in caso di stato estero<br>|
|12<br>|Comune del domicilio<br>fiscale<br>|`134`|`40`|AN<br>|<br>Obbligatorio<br>|
|13<br>|<br>Sigla della provincia<br>del domicilio fiscale<br>|`174`|`2`|AN<br>|Deve essere la sigla di una provincia<br>italiana<br>|
|14<br>|Indirizzo (frazione,<br>via e numero civico)<br>del domicilio fiscale<br>|`176`|`35`|AN<br>|Obbligatorio<br>|
|15|<br>C.a.p. della<br>residenza anagrafica<br>o del domicilio fiscale|`211`|`5`|NU|Deve esser maggiore di zero|
|<br>**Dati riservati al fornitore persona non fisica**<br>**(da impostare sempre e solo se tipo fornitore = "14")**<br> <br> <br> <br>|<br>**Dati riservati al fornitore persona non fisica**<br>**(da impostare sempre e solo se tipo fornitore = "14")**<br> <br> <br> <br>|<br>**Dati riservati al fornitore persona non fisica**<br>**(da impostare sempre e solo se tipo fornitore = "14")**<br> <br> <br> <br>|<br>**Dati riservati al fornitore persona non fisica**<br>**(da impostare sempre e solo se tipo fornitore = "14")**<br> <br> <br> <br>|<br>**Dati riservati al fornitore persona non fisica**<br>**(da impostare sempre e solo se tipo fornitore = "14")**<br> <br> <br> <br>|<br>**Dati riservati al fornitore persona non fisica**<br>**(da impostare sempre e solo se tipo fornitore = "14")**<br> <br> <br> <br>|
|16<br>|Denominazione<br>|`216`|`60`|AN<br>|Obbligatoria<br>|
|17<br>|Comune della sede<br>legale<br>|`276`|`40`|AN<br>|Non obbligatorio<br>|
|18<br>|<br>Sigla della provincia<br>della sede legale<br>|`316`|`2`|AN<br>|Non obbligatorio, se indicato deve essere<br>la sigla di una provincia italiana<br>|
|19<br>|Indirizzo (frazione,<br>via e numero civico)<br>della sede legale<br>|`318`|`35`|AN<br>|Non obbligatorio<br>|
|20<br>|<br>C.a.p. della sede<br>legale<br>|`353`|`5`|NU<br>|Non obbligatorio<br>|
|21<br>|<br>Comune del domicilio<br>fiscale<br>|`358`|`40`|AN<br>|Obbligatorio<br>|
|22<br>|<br>Sigla della provincia<br>del domicilio fiscale<br>|`398`|`2`|AN<br>|Deve essere la sigla di una provincia<br>italiana<br>|
|23|Indirizzo (frazione,<br>via e numero civico)<br>del domicilio fiscale|`400`|`35`|AN|Obbligatorio|



6


SPECIFICHE TECNICHE PER LA TRASMISSIONE TELEMATICA DEI MODELLI F24 DA
PARTE DEGLI INTERMEDIARI























|RECORD DI TIPO "A": Record di testa|Col2|Col3|Col4|Col5|Col6|
|---|---|---|---|---|---|
|**CAMPO**<br>|**DESCRIZIONE**<br>|**POSIZIONE **|**CONFIGURAZIONE**<br>|**CONFIGURAZIONE**<br>|**CONTROLLI BLOCCANTI**<br>|
|24|C.a.p. del domicilio<br>fiscale|`435`|`5`|NU|Deve esser maggiore di zero|
|<br>**Altre informazioni modelli F24**<br> <br> <br> <br>|<br>**Altre informazioni modelli F24**<br> <br> <br> <br>|<br>**Altre informazioni modelli F24**<br> <br> <br> <br>|<br>**Altre informazioni modelli F24**<br> <br> <br> <br>|<br>**Altre informazioni modelli F24**<br> <br> <br> <br>|<br>**Altre informazioni modelli F24**<br> <br> <br> <br>|
|25<br>|Flag origine<br>|`440`|`1`|AN<br>|Puo assumere uno dei seguenti valori:<br>'E' - Flusso da Intermediari con addebito<br>sui conti dei rispettivi contribuenti;<br>'Y' - Flusso da intermediari con addebito,<br>cumulativo per data di addebito, sul conto<br>dell'intermediario.<br>|
|26<br>|Spazio riservato al<br>Servizio Telematico<br>|`441`|`14`|AN<br>|<br>Impostare a spazi<br>|
|27<br>|Telefono<br>intermediario<br>|`455`|`12`|AN<br>|Facoltativo, se ne consiglia l'indicazione<br>per la ricezione di eventuali comunicazioni<br>urgenti da parte dell'Amministrazione<br>Finanziaria<br>|
|28|E-mail intermediario|`467`|`55`|AN|<br>Facoltativo, se ne consiglia l'indicazione,<br>qualora possibile, per la ricezione di<br>eventuali comunicazioni da parte<br>dell'Amministrazione Finanziaria|
|<br>**Dati dell'invio modelli F24**<br> <br> <br> <br>|<br>**Dati dell'invio modelli F24**<br> <br> <br> <br>|<br>**Dati dell'invio modelli F24**<br> <br> <br> <br>|<br>**Dati dell'invio modelli F24**<br> <br> <br> <br>|<br>**Dati dell'invio modelli F24**<br> <br> <br> <br>|<br>**Dati dell'invio modelli F24**<br> <br> <br> <br>|
|29<br>|Progressivo dell'invio<br>telematico<br>|`522`|`3`|NU<br>|Vale sempre 1<br>|
|30|<br>Numero totale degli<br>invii telematici|`525`|`3`|NU|Deve essere maggiore di zero e non<br>superiore a 999, congruentemente al<br>numero dei record M presenti nel Flusso|
|**Spazio a disposizione dell'utente**<br> <br> <br> <br>|**Spazio a disposizione dell'utente**<br> <br> <br> <br>|**Spazio a disposizione dell'utente**<br> <br> <br> <br>|**Spazio a disposizione dell'utente**<br> <br> <br> <br>|**Spazio a disposizione dell'utente**<br> <br> <br> <br>|**Spazio a disposizione dell'utente**<br> <br> <br> <br>|
|31<br>|Campo utente<br>|`528`|`100`|AN<br>|Facoltativo, può contenere informazioni<br>registrate dall'utente<br>|
|32|Flag di Accettazione|`628`|`1`|AN|Nel caso in cui il campo 'Flag Origine'<br>(campo 25) assume il valore 'E', impostare<br>a spazio.<br>Nel caso in cui il campo 'Flag Origine'<br>(campo 25) assume il valore 'Y', deve<br>essere impostato al valore '1' per totale<br>accettazione delle disposizioni contenute<br>nel provvedimento di approvazione delle<br>specifiche tecniche.|
|<br>**Spazio non utilizzato**<br> <br> <br> <br>|<br>**Spazio non utilizzato**<br> <br> <br> <br>|<br>**Spazio non utilizzato**<br> <br> <br> <br>|<br>**Spazio non utilizzato**<br> <br> <br> <br>|<br>**Spazio non utilizzato**<br> <br> <br> <br>|<br>**Spazio non utilizzato**<br> <br> <br> <br>|
|33|Spazio riservato al<br>Servizio Telematico|`629`|`1269`|AN|Impostare a spazi|
|**Ultimi tre caratteri di controllo**<br> <br> <br> <br>|**Ultimi tre caratteri di controllo**<br> <br> <br> <br>|**Ultimi tre caratteri di controllo**<br> <br> <br> <br>|**Ultimi tre caratteri di controllo**<br> <br> <br> <br>|**Ultimi tre caratteri di controllo**<br> <br> <br> <br>|**Ultimi tre caratteri di controllo**<br> <br> <br> <br>|
|34<br>|Filler<br>|`1898`|`1`|AN<br>|Vale sempre "A"<br>|
|35|Filler|`1899`|`2`|AN|Impostare i valori esadecimali '0D' e '0A'<br>(caratteri ASCII 'CR' e 'LF').|


7


SPECIFICHE TECNICHE PER LA TRASMISSIONE TELEMATICA DEI MODELLI F24 DA
PARTE DEGLI INTERMEDIARI






















|RECORD DI TIPO "M": Dati anagrafici F24|Col2|Col3|Col4|Col5|Col6|
|---|---|---|---|---|---|
|**CAMPO**<br>|**DESCRIZIONE**<br>|**POSIZIONE **|**CONFIGURAZIONE**<br>|**CONFIGURAZIONE**<br>|**CONTROLLI BLOCCANTI**<br>|
|1 <br>|Tipo record<br>|`1 `|`1`|AN<br>|Vale sempre "M"<br>|
|2 <br>|Codice fiscale<br>contribuente**<br>|`2 `|`16`|AN<br>|Obbligatorio e formalmente corretto<br>|
|3 <br>|<br>Progressivo modulo<br>|`18`|`8`|NU<br>|Progressivo invio all'interno del flusso,<br>non superiore a 999<br>|
|4 <br>|Spazio a disposizione<br>dell'utente<br>|`26`|`3`|AN<br>|<br> <br>|
|5 <br>|<br>Filler<br>|`29`|`25`|AN<br>|impostare a spazi<br>|
|6 <br>|Spazio a disposizione<br>dell'utente per<br>l'identificazione del<br>modello F24<br>|`54`|`20`|AN<br>|<br>|
|7|<br>Filler|`74`|`16`|AN|impostare a spazi|
|**CAMPI POSIZIONALI**(da carattere 90)|**CAMPI POSIZIONALI**(da carattere 90)|**CAMPI POSIZIONALI**(da carattere 90)|**CAMPI POSIZIONALI**(da carattere 90)|**CAMPI POSIZIONALI**(da carattere 90)|**CAMPI POSIZIONALI**(da carattere 90)|
|**Spazio non utilizzato**<br> <br> <br> <br>|**Spazio non utilizzato**<br> <br> <br> <br>|**Spazio non utilizzato**<br> <br> <br> <br>|**Spazio non utilizzato**<br> <br> <br> <br>|**Spazio non utilizzato**<br> <br> <br> <br>|**Spazio non utilizzato**<br> <br> <br> <br>|
|8|Filler|<br>`90`|<br>`1`|<br>AN|<br>impostare a spazi|
|**Altri dati della delega**<br> <br> <br> <br>|**Altri dati della delega**<br> <br> <br> <br>|**Altri dati della delega**<br> <br> <br> <br>|**Altri dati della delega**<br> <br> <br> <br>|**Altri dati della delega**<br> <br> <br> <br>|**Altri dati della delega**<br> <br> <br> <br>|
|9 <br>|Valuta delega<br>|`91`|`1`|AN<br>|Vale sempre 'E' (delega compilata in<br>Euro)<br>|
|10|Esercizio a cavallo|`92`|`1`|NU|<br>Nel caso in cui il contribuente sia un<br>soggetto PNF, sarà valorizzato ad 1 (uno)<br>per indicare l'anno imposta non<br>coincidente con l'anno solare.|
|<br>**Dati di chi effettua il pagamento per altri - versante/firmatario**<br>**(da impostare sempre e solo se Flag versante/firmatario è uguale a 1)**<br> <br> <br> <br>|<br>**Dati di chi effettua il pagamento per altri - versante/firmatario**<br>**(da impostare sempre e solo se Flag versante/firmatario è uguale a 1)**<br> <br> <br> <br>|<br>**Dati di chi effettua il pagamento per altri - versante/firmatario**<br>**(da impostare sempre e solo se Flag versante/firmatario è uguale a 1)**<br> <br> <br> <br>|<br>**Dati di chi effettua il pagamento per altri - versante/firmatario**<br>**(da impostare sempre e solo se Flag versante/firmatario è uguale a 1)**<br> <br> <br> <br>|<br>**Dati di chi effettua il pagamento per altri - versante/firmatario**<br>**(da impostare sempre e solo se Flag versante/firmatario è uguale a 1)**<br> <br> <br> <br>|<br>**Dati di chi effettua il pagamento per altri - versante/firmatario**<br>**(da impostare sempre e solo se Flag versante/firmatario è uguale a 1)**<br> <br> <br> <br>|
|11<br>|Flag<br>versante/firmatario<br>|`93`|`1`|NU<br>|Dovrà essere impostato ad 1, nel caso in<br>cui il soggetto che effettua il versamento<br>sia diverso dal contribuente ovvero nel<br>caso di un contribuente PNF. Se il<br>versamento è eseguito dal 'garante/terzo<br>datore' del contribuente, il campo dovrà<br>essere impostato a '1' solo nel caso in cui<br>il 'garante/terzo datore' sia una 'persona<br>non fisica' e di conseguenza la presente<br>sezione dovrà essere compilata con i dati<br>del 'rappresentante legale/socio<br>amministratore' del 'garante/terzo datore'.<br>Se il 'garante/terzo datore' è una 'persona<br>fisica', il campo deve essere impostato a<br>'0' e la presente sezione non deve essere<br>compilata.<br>|
|12|Codice fiscale<br>versante/firmatario**|`94`|`16`|AN|<br>Se Flag versante/firmatario è uguale a 1 è<br>obbligatorio e deve essere formalmente<br>corretto|



8


SPECIFICHE TECNICHE PER LA TRASMISSIONE TELEMATICA DEI MODELLI F24 DA
PARTE DEGLI INTERMEDIARI









































|RECORD DI TIPO "M": Dati anagrafici F24|Col2|Col3|Col4|Col5|Col6|
|---|---|---|---|---|---|
|**CAMPO**<br>|**DESCRIZIONE**<br>|**POSIZIONE **|**CONFIGURAZIONE**<br>|**CONFIGURAZIONE**<br>|**CONTROLLI BLOCCANTI**<br>|
|13<br>|Tipo<br>versante/firmatario<br>|`110`|`1`|NU<br>|Se Flag versante/firmatario è uguale a 1,<br>può assumere uno dei seguenti valori:<br>1 - rappresentante legale o socio<br>amministratore (solo per contribuenti<br>PNF);<br>2 - genitore o tutore (solo per contribuenti<br>PF);<br>3 - curatore fallimentare;<br>7 - erede (solo per contribuenti PF).<br>|
|14<br>|Cognome<br>versante/firmatario<br>|`111`|`24`|AN<br>|<br>Se Flag versante/firmatario è uguale a 1 è<br>obbligatorio<br>|
|15<br>|<br>Nome<br>versante/firmatario<br>|`135`|`20`|AN<br>|<br>Se Flag versante/firmatario è uguale a 1 è<br>obbligatorio<br>|
|16<br>|<br>Sesso<br>versante/firmatario<br>|`155`|`1`|AN<br>|<br>Se Flag versante/firmatario è uguale a 1<br>può assumere i valori 'F' o 'M'<br>|
|17<br>|Data di nascita<br>versante/firmatario<br>|`156`|`8`|NU<br>|Se Flag versante/firmatario è uguale a 1<br>deve essere una data valida, nel formato<br>GGMMAAAA.<br>|
|18<br>|Comune o stato estero<br>di nascita<br>versante/firmatario<br>|`164`|`40`|AN<br>|<br>Se Flag versante/firmatario è uguale a 1 è<br>obbligatorio<br>|
|19<br>|<br>Sigla della provincia di<br>nascita<br>versante/firmatario<br>|`204`|`2`|AN<br>|Se Flag versante/firmatario è uguale a 1<br>deve essere la sigla di una provincia<br>italiana, con estensione alle provincie<br>soppresse o EE in caso di stato estero<br>|
|20<br>|Comune o stato estero<br>di residenza<br>anagrafica del<br>versante/firmatario<br>|`206`|`40`|AN<br>|<br>Se Flag versante/firmatario è uguale a 1 è<br>obbligatorio<br>|
|21<br>|<br>Sigla della provincia di<br>residenza anagrafica<br>del versante/firmatario<br>|`246`|`2`|AN<br>|Se Flag versante/firmatario è uguale a 1<br>deve essere la sigla di una provincia<br>italiana o EE in caso di stato estero<br>|
|22<br>|<br>C.A.P. della residenza<br>anagrafica del<br>versante/firmatario<br>|`248`|`5`|NU<br>|<br>Se Flag versante/firmatario è uguale a 1 è<br>obbligatorio<br>|
|23|<br>Indirizzo, frazione, via<br>e numero civico della<br>residenza anagrafica<br>del versante/firmatario|`253`|`35`|AN|Se Flag versante/firmatario è uguale a 1 è<br>obbligatorio|
|<br>**Residenza anagrafica del contribuente (obbligatoria)**<br> <br> <br> <br>|<br>**Residenza anagrafica del contribuente (obbligatoria)**<br> <br> <br> <br>|<br>**Residenza anagrafica del contribuente (obbligatoria)**<br> <br> <br> <br>|<br>**Residenza anagrafica del contribuente (obbligatoria)**<br> <br> <br> <br>|<br>**Residenza anagrafica del contribuente (obbligatoria)**<br> <br> <br> <br>|<br>**Residenza anagrafica del contribuente (obbligatoria)**<br> <br> <br> <br>|
|24<br>|Comune o Stato<br>Estero di residenza<br>anagrafica o di<br>domicilio fiscale del<br>contribuente<br>|`288`|`40`|AN<br>|Obbligatorio<br>|
|25<br>|<br>Sigla della provincia di<br>residenza anagrafica o<br>di domicilio fiscale del<br>contribuente<br>|`328`|`2`|AN<br>|Deve essere la sigla di una provincia<br>italiana o EE in caso di stato estero<br>|
|26|<br>C.A.P. della residenza<br>anagrafica o del<br>domicilio fiscale del<br>contribuente|`330`|`5`|NU|Obbligatorio|


9


SPECIFICHE TECNICHE PER LA TRASMISSIONE TELEMATICA DEI MODELLI F24 DA
PARTE DEGLI INTERMEDIARI


















|RECORD DI TIPO "M": Dati anagrafici F24|Col2|Col3|Col4|Col5|Col6|
|---|---|---|---|---|---|
|**CAMPO**<br>|**DESCRIZIONE**<br>|**POSIZIONE **|**CONFIGURAZIONE**<br>|**CONFIGURAZIONE**<br>|**CONTROLLI BLOCCANTI**<br>|
|27<br>|Indirizzo, frazione, via<br>e numero civico della<br>residenza anagrafica o<br>del domicilio fiscale<br>del contribuente<br>|`335`|`35`|AN<br>|Obbligatorio<br>|
|28<br>|<br>Telefono - Prefisso e<br>numero<br>|`370`|`12`|AN<br>|Facoltativo, se ne consiglia l'indicazione<br>per la ricezione di eventuali<br>comunicazioni urgenti da parte<br>dell'Amministrazione Finanziaria<br>|
|29|Filler|`382`|`56`|AN|<br>Impostare a spazi|
|**Dati anagrafici del contribuente persona fisica**<br> <br> <br> <br>|**Dati anagrafici del contribuente persona fisica**<br> <br> <br> <br>|**Dati anagrafici del contribuente persona fisica**<br> <br> <br> <br>|**Dati anagrafici del contribuente persona fisica**<br> <br> <br> <br>|**Dati anagrafici del contribuente persona fisica**<br> <br> <br> <br>|**Dati anagrafici del contribuente persona fisica**<br> <br> <br> <br>|
|30<br>|Cognome<br>|`438`|`24`|AN<br>|Se contribuente è una persona fisica è<br>obbligatorio<br>|
|31<br>|Nome<br>|`462`|`20`|AN<br>|<br>Se contribuente è una persona fisica è<br>obbligatorio<br>|
|32<br>|Data di nascita<br>|`482`|`8`|NU<br>|<br>Se contribuente è una persona fisica deve<br>essere una data valida, nel formato<br>GGMMAAAA.<br>|
|33<br>|Sesso<br>|`490`|`1`|AN<br>|<br>Se contribuente è una persona fisica può<br>assumere i valori 'F' o 'M'<br>|
|34<br>|Comune o stato estero<br>di nascita<br>|`491`|`25`|AN<br>|Se contribuente è una persona fisica è<br>obbligatorio<br>|
|35|<br>Provincia di nascita|`516`|`2`|AN|<br>Se contribuente è una persona fisica deve<br>essere la sigla di una provincia italiana,<br>con estensione alle provincie soppresse o<br>EE in caso di stato estero|
|<br>**Dati anagrafici del contribuente persona non fisica**<br> <br> <br> <br>|<br>**Dati anagrafici del contribuente persona non fisica**<br> <br> <br> <br>|<br>**Dati anagrafici del contribuente persona non fisica**<br> <br> <br> <br>|<br>**Dati anagrafici del contribuente persona non fisica**<br> <br> <br> <br>|<br>**Dati anagrafici del contribuente persona non fisica**<br> <br> <br> <br>|<br>**Dati anagrafici del contribuente persona non fisica**<br> <br> <br> <br>|
|36|Denominazione|`518`|`55`|AN|Se contribuente è una persona non fisica<br>è obbligatoria|
|<br>**Identificazione del coobbligato**<br> <br> <br> <br>|<br>**Identificazione del coobbligato**<br> <br> <br> <br>|<br>**Identificazione del coobbligato**<br> <br> <br> <br>|<br>**Identificazione del coobbligato**<br> <br> <br> <br>|<br>**Identificazione del coobbligato**<br> <br> <br> <br>|<br>**Identificazione del coobbligato**<br> <br> <br> <br>|
|37<br>|Codice Identificativo<br>|`573`|`2`|AN<br>|Se il il "Tipo Versante" (campo 13)<br>assume il valore 0 (zero) oppure 1, nei<br>casi previsti può assumere uno dei valori<br>presenti nella tabella dei "Codici<br>Identificativi", ad eccezione dei codici 02,<br>03 e 07 i quali, per compatibilità con le<br>versioni precedenti, continuano ad essere<br>gestiti dal campo 13 (Tipo Versante).<br>|
|38|Codice Fiscale del<br>Coobbligato**|`575`|`16`|AN|<br>Valorizzabile obbligatoriamente ed in<br>formato corretto, solo se indicato un<br>"Codice Identificativo" (campo 37)|
|<br>**Spazio non utilizzato**<br> <br> <br> <br>|<br>**Spazio non utilizzato**<br> <br> <br> <br>|<br>**Spazio non utilizzato**<br> <br> <br> <br>|<br>**Spazio non utilizzato**<br> <br> <br> <br>|<br>**Spazio non utilizzato**<br> <br> <br> <br>|<br>**Spazio non utilizzato**<br> <br> <br> <br>|
|39|Filler|`591`|`1177`|AN|Impostare a spazi|
|**INFORMAZIONI CONTO DI ADDEBITO**<br>**N.B. Impostare solo se il "Saldo totale a debito" (campo 48) è diverso da 0,00 ed il**<br>**campo 'Flag Origine' del record A (campo 25) assume il valore 'E'.**<br>**Nel caso in cui il 'Flag Origine' assume il valore 'Y', impostare l'intera sezione a**<br>**SPAZI.**<br> <br> <br> <br>|**INFORMAZIONI CONTO DI ADDEBITO**<br>**N.B. Impostare solo se il "Saldo totale a debito" (campo 48) è diverso da 0,00 ed il**<br>**campo 'Flag Origine' del record A (campo 25) assume il valore 'E'.**<br>**Nel caso in cui il 'Flag Origine' assume il valore 'Y', impostare l'intera sezione a**<br>**SPAZI.**<br> <br> <br> <br>|**INFORMAZIONI CONTO DI ADDEBITO**<br>**N.B. Impostare solo se il "Saldo totale a debito" (campo 48) è diverso da 0,00 ed il**<br>**campo 'Flag Origine' del record A (campo 25) assume il valore 'E'.**<br>**Nel caso in cui il 'Flag Origine' assume il valore 'Y', impostare l'intera sezione a**<br>**SPAZI.**<br> <br> <br> <br>|**INFORMAZIONI CONTO DI ADDEBITO**<br>**N.B. Impostare solo se il "Saldo totale a debito" (campo 48) è diverso da 0,00 ed il**<br>**campo 'Flag Origine' del record A (campo 25) assume il valore 'E'.**<br>**Nel caso in cui il 'Flag Origine' assume il valore 'Y', impostare l'intera sezione a**<br>**SPAZI.**<br> <br> <br> <br>|**INFORMAZIONI CONTO DI ADDEBITO**<br>**N.B. Impostare solo se il "Saldo totale a debito" (campo 48) è diverso da 0,00 ed il**<br>**campo 'Flag Origine' del record A (campo 25) assume il valore 'E'.**<br>**Nel caso in cui il 'Flag Origine' assume il valore 'Y', impostare l'intera sezione a**<br>**SPAZI.**<br> <br> <br> <br>|**INFORMAZIONI CONTO DI ADDEBITO**<br>**N.B. Impostare solo se il "Saldo totale a debito" (campo 48) è diverso da 0,00 ed il**<br>**campo 'Flag Origine' del record A (campo 25) assume il valore 'E'.**<br>**Nel caso in cui il 'Flag Origine' assume il valore 'Y', impostare l'intera sezione a**<br>**SPAZI.**<br> <br> <br> <br>|
|40|Tipo titolare del conto|`1768`|<br>`2`|<br>AN|Impostare in modo congruente al C.F. del<br>titolare conto (Campo 41), può assumere i<br>seguenti valori:<br>04 - Persona fisica;<br>14 - Persona non fisica.|



10


SPECIFICHE TECNICHE PER LA TRASMISSIONE TELEMATICA DEI MODELLI F24 DA
PARTE DEGLI INTERMEDIARI

|RECORD DI TIPO "M": Dati anagrafici F24|Col2|Col3|Col4|Col5|Col6|
|---|---|---|---|---|---|
|**CAMPO**<br>|**DESCRIZIONE**<br>|**POSIZIONE **|**CONFIGURAZIONE**<br>|**CONFIGURAZIONE**<br>|**CONTROLLI BLOCCANTI**<br>|
|41<br>|Codice fiscale del<br>titolare del conto<br>|`1770`|`16`|AN<br>|Dovrà coincidere con il C.F. del<br>Contribuente (Campo 2) ad eccezione dei<br>trattamenti particolari ammessi per i<br>versamenti conto terzi evidenziati nella<br>tabella "Codici Identificativi".<br>|
|42<br>|ABI<br>|`1786`|`5`|AN<br>|<br>Obbligatorio.<br>|
|43<br>|CAB<br>|`1791`|`5`|AN<br>|Obbligatorio.<br>|
|44<br>|CONTO<br>|`1796`|`12`|AN<br>|Obbligatorio.<br>|
|45<br>|CIN<br>|`1808`|`1`|AN<br>|Obbligatorio e coerente con le specifiche<br>BBAN.<br>|
|46|Filler|`1809`|`60`|AN|<br>impostare a spazi|
|**Dati di riepilogo della delega**<br> <br> <br> <br>|**Dati di riepilogo della delega**<br> <br> <br> <br>|**Dati di riepilogo della delega**<br> <br> <br> <br>|**Dati di riepilogo della delega**<br> <br> <br> <br>|**Dati di riepilogo della delega**<br> <br> <br> <br>|**Dati di riepilogo della delega**<br> <br> <br> <br>|
|47<br>|Valuta<br>|`1869`|`4`|AN<br>|Vale sempre 'EURO'<br>|
|48<br>|Saldo totale a debito<br>|`1873`|`15`|AN<br>|Saldo totale con i separatori di migliaia e<br>due decimali dopo la virgola, congruente<br>con la somma dei campi "Saldo finale<br>modello F24" di tutti i Record V<br>appartenenti al presente pagamento.<br>NB.: In caso di saldo a zero indicare 0,00<br>allineato a sinistra.<br>    Nel caso in cui il valore da indicare<br>superi la lunghezza massima di 15<br>caratteri, potranno essere omessi i<br>separatori di migliaia mantenendo<br>esclusivamente la virgola decimale.<br>|
|49|Data di versamento|`1888`|`10`|AN|<br>Obbligatoria e valida nel formato GG-MM-<br>AAAA|
|<br>**Ultimi tre caratteri di controllo**<br> <br> <br> <br>|<br>**Ultimi tre caratteri di controllo**<br> <br> <br> <br>|<br>**Ultimi tre caratteri di controllo**<br> <br> <br> <br>|<br>**Ultimi tre caratteri di controllo**<br> <br> <br> <br>|<br>**Ultimi tre caratteri di controllo**<br> <br> <br> <br>|<br>**Ultimi tre caratteri di controllo**<br> <br> <br> <br>|
|50<br>|Filler<br>|`1898`|`1`|AN<br>|Vale sempre "A"<br>|
|51|Filler|`1899`|`2`|AN|Impostare i valori esadecimali '0D' e '0A'<br>(caratteri ASCII 'CR' e 'LF').|



11


SPECIFICHE TECNICHE PER LA TRASMISSIONE TELEMATICA DEI MODELLI F24 DA
PARTE DEGLI INTERMEDIARI











|RECORD DI TIPO "V": Dati contabili F24 (modello con Sezione ICI) ****|Col2|Col3|Col4|Col5|Col6|
|---|---|---|---|---|---|
|**CAMPO**<br>|**DESCRIZIONE**<br>|**POSIZIONE **|**CONFIGURAZIONE**<br>|**CONFIGURAZIONE**<br>|**CONTROLLI BLOCCANTI**<br>|
|1 <br>|Tipo record<br>|`1 `|`1`|AN<br>|Vale sempre "V"<br>|
|2 <br>|Codice fiscale contribuente**<br>|`2 `|`16`|AN<br>|Obbligatorio, formalmente corretto<br>e congruente con il valore indicato<br>sul record M che lo precede<br>|
|3 <br>|Progressivo modulo<br>|`18`|`8`|NU<br>|<br>Progressivo invio all'interno del<br>flusso, congruente con il valore<br>indicato sul record M che lo<br>precede<br>|
|4 <br>|Spazio a disposizione<br>dell'utente<br>|`26`|`3`|AN<br>|<br> <br>|
|5 <br>|<br>Filler<br>|`29`|`25`|AN<br>|impostare a spazi<br>|
|6 <br>|Spazio a disposizione<br>dell'utente per l'identificazione<br>del modello F24<br>|`54`|`20`|AN<br>|<br>|
|7|<br>Filler|`74`|`16`|AN|impostare a spazi|
|**Identificazione modello**<br> <br> <br> <br>|**Identificazione modello**<br> <br> <br> <br>|**Identificazione modello**<br> <br> <br> <br>|**Identificazione modello**<br> <br> <br> <br>|**Identificazione modello**<br> <br> <br> <br>|**Identificazione modello**<br> <br> <br> <br>|
|8|<br>TIPO MODELLO|<br>`90`|<br>`1`|<br>AN|Vale sempre '3' (modello con<br>sezione ICI)|
|<br>**Sezione Erario**|<br>**Sezione Erario**|<br>**Sezione Erario**|<br>**Sezione Erario**|<br>**Sezione Erario**|<br>**Sezione Erario**|
|**CAMPO**|**DESCRIZIONE**|**POSIZIONE **|**CONFIGURAZIONE**|**CONFIGURAZIONE**|**CONTROLLI BLOCCANTI**|
|**Riga 1**<br> <br> <br> <br>|**Riga 1**<br> <br> <br> <br>|**Riga 1**<br> <br> <br> <br>|**Riga 1**<br> <br> <br> <br>|**Riga 1**<br> <br> <br> <br>|**Riga 1**<br> <br> <br> <br>|
|9 <br>|Codice tributo<br>|`91`|`4`|AN<br>|Vedi tabella Tributi Erariali validi<br>alla data di versamento (CAMPO<br>213)<br>|
|10<br>|Rateazione/Regione/Provinci<br>a <br>|`95`|`4`|AN<br>|<br>Vedi formalismo su tabella tributi;<br>Nel caso sia prevista l'indicazione<br>di un codice regione o di una sigla<br>provincia, occorre impostare nei<br>primi due byte a sinistra 00<br>(zero+zero) e nei restanti due byte<br>a destra il codice previsto, avendo<br>cura di indicare i codici numerici<br>minori di 10 con lo 0 (zero) iniziale<br>(es. 0001=Regione Abruzzo,<br>00RM=Provincia di Roma)<br>|
|11<br>|Anno di Riferimento<br>|`99`|`4`|NU<br>|<br>Se è richiesta indicazione<br>dell'anno il formato è AAAA,<br>altrimenti vale 0000<br>|
|12<br>|Codice ufficio finanziario *<br>|`103`|`3`|AN<br>|<br>Vedi tabella codici degli Uffici<br>Finanziari relativi al tipo ufficio: U,<br>I, V e K. Esso è indicabile su di<br>una sola riga all'interno della<br>sezione erario.<br>|
|13<br>|Codice atto *<br>|`106`|`11`|NU<br>|<br>Se richiesto è obbligatorio e<br>corrisponde all'identificativo<br>dell'atto attribuito dall'ente<br>percettore. Esso è indicabile su di<br>una sola riga all'interno della<br>sezione erario.<br>|
|14|Importo a debito|`117`|`15`|NU|<br>Se ammesso, congruentemente<br>con il formalismo previsto per il<br>tributo indicato, è obbligatorio in<br>alternativa all'importo a credito|


12


SPECIFICHE TECNICHE PER LA TRASMISSIONE TELEMATICA DEI MODELLI F24 DA
PARTE DEGLI INTERMEDIARI

|RECORD DI TIPO "V": Dati contabili F24 (modello con Sezione ICI) ****|Col2|Col3|Col4|Col5|Col6|
|---|---|---|---|---|---|
|**CAMPO**<br>|**DESCRIZIONE**<br>|**POSIZIONE **|**CONFIGURAZIONE**<br>|**CONFIGURAZIONE**<br>|**CONTROLLI BLOCCANTI**<br>|
|15|Importo a credito|`132`|`15`|NU|Se ammesso, congruentemente<br>con il formalismo previsto per il<br>tributo indicato, è obbligatorio in<br>alternativa all'importo a debito|
|<br>**Riga 2**<br> <br> <br> <br>|<br>**Riga 2**<br> <br> <br> <br>|<br>**Riga 2**<br> <br> <br> <br>|<br>**Riga 2**<br> <br> <br> <br>|<br>**Riga 2**<br> <br> <br> <br>|<br>**Riga 2**<br> <br> <br> <br>|
|16<br>|Codice tributo<br>|`147`|`4`|AN<br>|Vedi omonimo campo della "Riga<br>1".<br>|
|17<br>|Rateazione/Regione/Provinci<br>a <br>|`151`|`4`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|18<br>|<br>Anno di Riferimento<br>|`155`|`4`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|19<br>|Codice ufficio finanziario *<br>|`159`|`3`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|20<br>|Codice atto *<br>|`162`|`11`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|21<br>|Importo a debito<br>|`173`|`15`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|22|Importo a credito|`188`|`15`|NU|<br>Vedi omonimo campo della "Riga<br>1".|
|<br>**Riga 3**<br> <br> <br> <br>|<br>**Riga 3**<br> <br> <br> <br>|<br>**Riga 3**<br> <br> <br> <br>|<br>**Riga 3**<br> <br> <br> <br>|<br>**Riga 3**<br> <br> <br> <br>|<br>**Riga 3**<br> <br> <br> <br>|
|23<br>|Codice tributo<br>|`203`|`4`|AN<br>|Vedi omonimo campo della "Riga<br>1".<br>|
|24<br>|Rateazione/Regione/Provinci<br>a <br>|`207`|`4`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|25<br>|<br>Anno di Riferimento<br>|`211`|`4`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|26<br>|Codice ufficio finanziario *<br>|`215`|`3`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|27<br>|Codice atto *<br>|`218`|`11`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|28<br>|Importo a debito<br>|`229`|`15`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|29|Importo a credito|`244`|`15`|NU|<br>Vedi omonimo campo della "Riga<br>1".|
|<br>**Riga 4**<br> <br> <br> <br>|<br>**Riga 4**<br> <br> <br> <br>|<br>**Riga 4**<br> <br> <br> <br>|<br>**Riga 4**<br> <br> <br> <br>|<br>**Riga 4**<br> <br> <br> <br>|<br>**Riga 4**<br> <br> <br> <br>|
|30<br>|Codice tributo<br>|`259`|`4`|AN<br>|Vedi omonimo campo della "Riga<br>1".<br>|
|31<br>|Rateazione/Regione/Provinci<br>a <br>|`263`|`4`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|32<br>|<br>Anno di Riferimento<br>|`267`|`4`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|33<br>|Codice ufficio finanziario *<br>|`271`|`3`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|34<br>|Codice atto *<br>|`274`|`11`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|35<br>|Importo a debito<br>|`285`|`15`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|36|Importo a credito|`300`|`15`|NU|<br>Vedi omonimo campo della "Riga<br>1".|
|<br>**Riga 5**<br> <br> <br> <br>|<br>**Riga 5**<br> <br> <br> <br>|<br>**Riga 5**<br> <br> <br> <br>|<br>**Riga 5**<br> <br> <br> <br>|<br>**Riga 5**<br> <br> <br> <br>|<br>**Riga 5**<br> <br> <br> <br>|
|37<br>|Codice tributo<br>|`315`|`4`|AN<br>|Vedi omonimo campo della "Riga<br>1".<br>|
|38<br>|Rateazione/Regione/Provinci<br>a <br>|`319`|`4`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|39|<br>Anno di Riferimento|`323`|`4`|NU|<br>Vedi omonimo campo della "Riga<br>1".|



13


SPECIFICHE TECNICHE PER LA TRASMISSIONE TELEMATICA DEI MODELLI F24 DA
PARTE DEGLI INTERMEDIARI

|RECORD DI TIPO "V": Dati contabili F24 (modello con Sezione ICI) ****|Col2|Col3|Col4|Col5|Col6|
|---|---|---|---|---|---|
|**CAMPO**<br>|**DESCRIZIONE**<br>|**POSIZIONE **|**CONFIGURAZIONE**<br>|**CONFIGURAZIONE**<br>|**CONTROLLI BLOCCANTI**<br>|
|40<br>|Codice ufficio finanziario *<br>|`327`|`3`|AN<br>|Vedi omonimo campo della "Riga<br>1".<br>|
|41<br>|Codice atto *<br>|`330`|`11`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|42<br>|Importo a debito<br>|`341`|`15`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|43|Importo a credito|`356`|`15`|NU|<br>Vedi omonimo campo della "Riga<br>1".|
|<br>**Riga 6**<br> <br> <br> <br>|<br>**Riga 6**<br> <br> <br> <br>|<br>**Riga 6**<br> <br> <br> <br>|<br>**Riga 6**<br> <br> <br> <br>|<br>**Riga 6**<br> <br> <br> <br>|<br>**Riga 6**<br> <br> <br> <br>|
|44<br>|Codice tributo<br>|`371`|`4`|AN<br>|Vedi omonimo campo della "Riga<br>1".<br>|
|45<br>|Rateazione/Regione/Provinci<br>a <br>|`375`|`4`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|46<br>|<br>Anno di Riferimento<br>|`379`|`4`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|47<br>|Codice ufficio finanziario *<br>|`383`|`3`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|48<br>|Codice atto *<br>|`386`|`11`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|49<br>|Importo a debito<br>|`397`|`15`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|50|Importo a credito|`412`|`15`|NU|<br>Vedi omonimo campo della "Riga<br>1".|
|<br>**Totali Sezione Erario**<br> <br> <br> <br>|<br>**Totali Sezione Erario**<br> <br> <br> <br>|<br>**Totali Sezione Erario**<br> <br> <br> <br>|<br>**Totali Sezione Erario**<br> <br> <br> <br>|<br>**Totali Sezione Erario**<br> <br> <br> <br>|<br>**Totali Sezione Erario**<br> <br> <br> <br>|
|51<br>|Totale a debito<br>|`427`|`15`|NU<br>|Deve corrispondere alla somma<br>dei campi "Importo a debito" della<br>presente sezione<br>|
|52<br>|Totale a credito<br>|`442`|`15`|NU<br>|<br>Deve corrispondere alla somma<br>dei campi "Importo a credito" della<br>presente sezione<br>|
|53<br>|Segno saldo<br>|`457`|`1`|AN<br>|<br>Può assumere i seguenti valori:<br>" " (spazio) se la sezione non è<br>utilizzata;<br>"N" se il totale credito è superiore<br>al totale debito;<br>"P" se il totale debito è superiore o<br>uguale al totale credito.<br>|
|54|Saldo debito - credito|`458`|`15`|NU|<br>congruente con la differenza, in<br>valore assoluto, del debito meno il<br>credito|
|<br>**Sezione INPS**|<br>**Sezione INPS**|<br>**Sezione INPS**|<br>**Sezione INPS**|<br>**Sezione INPS**|<br>**Sezione INPS**|
|**CAMPO**|**DESCRIZIONE**|<br>**POSIZIONE **|<br> **CONFIGURAZIONE**|<br> **CONFIGURAZIONE**|**CONTROLLI BLOCCANTI**|
|**Riga 1**<br> <br> <br> <br>|**Riga 1**<br> <br> <br> <br>|**Riga 1**<br> <br> <br> <br>|**Riga 1**<br> <br> <br> <br>|**Riga 1**<br> <br> <br> <br>|**Riga 1**<br> <br> <br> <br>|
|55<br>|Codice sede<br>|`473`|`4`|NU<br>|Obbligatorio, deve essere un<br>codice presente sulla tabella SEDI<br>INPS<br>|
|56<br>|Causale contributo<br>|`477`|`4`|AN<br>|<br>Obbligatorio, deve essere un<br>codice presente sulla tabella<br>CAUSALI CONTRIBUTO<br>|
|57|Matricola INPS **|`481`|`17`|AN|<br>Dipendente dal formalismo<br>previsto per la causale indicata,<br>come descritto sul documento<br>"Tabella formati matricole e codici"|



14


SPECIFICHE TECNICHE PER LA TRASMISSIONE TELEMATICA DEI MODELLI F24 DA
PARTE DEGLI INTERMEDIARI

|RECORD DI TIPO "V": Dati contabili F24 (modello con Sezione ICI) ****|Col2|Col3|Col4|Col5|Col6|
|---|---|---|---|---|---|
|**CAMPO**<br>|**DESCRIZIONE**<br>|**POSIZIONE **|**CONFIGURAZIONE**<br>|**CONFIGURAZIONE**<br>|**CONTROLLI BLOCCANTI**<br>|
|58<br>|Periodo di riferimento da<br>|`498`|`6`|NU<br>|Congruente con il formalismo<br>previsto per la causale indicata e<br>qualora ammesso dovrà essere<br>indicato nel formato MMAAAA<br>|
|59<br>|Periodo di riferimento a<br>|`504`|`6`|NU<br>|<br>Congruente con il formalismo<br>previsto per la causale indicata e<br>qualora ammesso dovrà essere<br>indicato nel formato MMAAAA<br>|
|60<br>|Importo a debito<br>|`510`|`15`|NU<br>|<br>Se ammesso, congruentemente<br>con il formalismo previsto per il<br>tributo indicato, è obbligatorio in<br>alternativa all'importo a credito<br>|
|61|Importo a credito|`525`|`15`|NU|<br>Se ammesso, congruentemente<br>con il formalismo previsto per il<br>tributo indicato, è obbligatorio in<br>alternativa all'importo a debito|
|<br>**Riga 2**<br> <br> <br> <br>|<br>**Riga 2**<br> <br> <br> <br>|<br>**Riga 2**<br> <br> <br> <br>|<br>**Riga 2**<br> <br> <br> <br>|<br>**Riga 2**<br> <br> <br> <br>|<br>**Riga 2**<br> <br> <br> <br>|
|62<br>|Codice sede<br>|`540`|`4`|NU<br>|Vedi omonimo campo della "Riga<br>1".<br>|
|63<br>|Causale contributo<br>|`544`|`4`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|64<br>|Matricola INPS **<br>|`548`|`17`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|65<br>|Periodo di riferimento da<br>|`565`|`6`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|66<br>|Periodo di riferimento a<br>|`571`|`6`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|67<br>|Importo a debito<br>|`577`|`15`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|68|Importo a credito|`592`|`15`|NU|<br>Vedi omonimo campo della "Riga<br>1".|
|<br>**Riga 3**<br> <br> <br> <br>|<br>**Riga 3**<br> <br> <br> <br>|<br>**Riga 3**<br> <br> <br> <br>|<br>**Riga 3**<br> <br> <br> <br>|<br>**Riga 3**<br> <br> <br> <br>|<br>**Riga 3**<br> <br> <br> <br>|
|69<br>|Codice sede<br>|`607`|`4`|NU<br>|Vedi omonimo campo della "Riga<br>1".<br>|
|70<br>|Causale contributo<br>|`611`|`4`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|71<br>|Matricola INPS **<br>|`615`|`17`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|72<br>|Periodo di riferimento da<br>|`632`|`6`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|73<br>|Periodo di riferimento a<br>|`638`|`6`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|74<br>|Importo a debito<br>|`644`|`15`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|75|Importo a credito|`659`|`15`|NU|<br>Vedi omonimo campo della "Riga<br>1".|
|<br>**Riga 4**<br> <br> <br> <br>|<br>**Riga 4**<br> <br> <br> <br>|<br>**Riga 4**<br> <br> <br> <br>|<br>**Riga 4**<br> <br> <br> <br>|<br>**Riga 4**<br> <br> <br> <br>|<br>**Riga 4**<br> <br> <br> <br>|
|76<br>|Codice sede<br>|`674`|`4`|NU<br>|Vedi omonimo campo della "Riga<br>1".<br>|
|77<br>|Causale contributo<br>|`678`|`4`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|78<br>|Matricola INPS **<br>|`682`|`17`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|79<br>|Periodo di riferimento da<br>|`699`|`6`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|80|Periodo di riferimento a|`705`|`6`|NU|<br>Vedi omonimo campo della "Riga<br>1".|



15


SPECIFICHE TECNICHE PER LA TRASMISSIONE TELEMATICA DEI MODELLI F24 DA
PARTE DEGLI INTERMEDIARI

|RECORD DI TIPO "V": Dati contabili F24 (modello con Sezione ICI) ****|Col2|Col3|Col4|Col5|Col6|
|---|---|---|---|---|---|
|**CAMPO**<br>|**DESCRIZIONE**<br>|**POSIZIONE **|**CONFIGURAZIONE**<br>|**CONFIGURAZIONE**<br>|**CONTROLLI BLOCCANTI**<br>|
|81<br>|Importo a debito<br>|`711`|`15`|NU<br>|Vedi omonimo campo della "Riga<br>1".<br>|
|82|Importo a credito|`726`|`15`|NU|<br>Vedi omonimo campo della "Riga<br>1".|
|<br>**Totali Sezione INPS**<br> <br> <br> <br>|<br>**Totali Sezione INPS**<br> <br> <br> <br>|<br>**Totali Sezione INPS**<br> <br> <br> <br>|<br>**Totali Sezione INPS**<br> <br> <br> <br>|<br>**Totali Sezione INPS**<br> <br> <br> <br>|<br>**Totali Sezione INPS**<br> <br> <br> <br>|
|83<br>|Totale a debito<br>|`741`|`15`|NU<br>|Deve corrispondere alla somma<br>dei campi "Importo a debito" della<br>presente sezione<br>|
|84<br>|Totale a credito<br>|`756`|`15`|NU<br>|<br>Deve corrispondere alla somma<br>dei campi "Importo a credito" della<br>presente sezione<br>|
|85<br>|Segno saldo<br>|`771`|`1`|AN<br>|<br>Può assumere i seguenti valori:<br>" " (spazio) se la sezione non è<br>utilizzata;<br>"N" se il totale credito è superiore<br>al totale debito;<br>"P" se il totale debito è superiore o<br>uguale al totale credito.<br>|
|86|Saldo debito - credito|`772`|`15`|NU|<br>congruente con la differenza, in<br>valore assoluto, del debito meno il<br>credito|
|<br>**Sezione Regioni**|<br>**Sezione Regioni**|<br>**Sezione Regioni**|<br>**Sezione Regioni**|<br>**Sezione Regioni**|<br>**Sezione Regioni**|
|**CAMPO**|**DESCRIZIONE**|**POSIZIONE **|**CONFIGURAZIONE**|**CONFIGURAZIONE**|**CONTROLLI BLOCCANTI**|
|**Riga 1**<br> <br> <br> <br>|**Riga 1**<br> <br> <br> <br>|**Riga 1**<br> <br> <br> <br>|**Riga 1**<br> <br> <br> <br>|**Riga 1**<br> <br> <br> <br>|**Riga 1**<br> <br> <br> <br>|
|87<br>|Codice regione<br>|`787`|`2`|NU<br>|Vedi tabella T0 Codici delle<br>Regione e delle Province<br>Autonome<br>|
|88<br>|Codice tributo<br>|`789`|`4`|AN<br>|<br>Vedi tabella Tributi Regionali validi<br>alla data di versamento (CAMPO<br>213)<br>|
|89<br>|Rateazione<br>|`793`|`4`|AN<br>|<br>Nel formato previsto per il tributo<br>indicato<br>|
|90<br>|Anno riferimento<br>|`797`|`4`|NU<br>|<br>Se è richiesta indicazione<br>dell'anno il formato è AAAA,<br>altrimenti vale 0000<br>|
|91<br>|Importo a debito<br>|`801`|`15`|NU<br>|<br>Se ammesso, congruentemente<br>con il formalismo previsto per il<br>tributo indicato, è obbligatorio in<br>alternativa all'importo a credito<br>|
|92|Importo a credito|`816`|`15`|NU|<br>Se ammesso, congruentemente<br>con il formalismo previsto per il<br>tributo indicato, è obbligatorio in<br>alternativa all'importo a debito|
|<br>**Riga 2**<br> <br> <br> <br>|<br>**Riga 2**<br> <br> <br> <br>|<br>**Riga 2**<br> <br> <br> <br>|<br>**Riga 2**<br> <br> <br> <br>|<br>**Riga 2**<br> <br> <br> <br>|<br>**Riga 2**<br> <br> <br> <br>|
|93<br>|Codice regione 2°<br>|`831`|`2`|NU<br>|Vedi omonimo campo della "Riga<br>1".<br>|
|94<br>|Codice tributo<br>|`833`|`4`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|95<br>|Rateazione<br>|`837`|`4`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|96<br>|Anno riferimento<br>|`841`|`4`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|97<br>|Importo a debito<br>|`845`|`15`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|98|Importo a credito|`860`|`15`|NU|<br>Vedi omonimo campo della "Riga<br>1".|



16


SPECIFICHE TECNICHE PER LA TRASMISSIONE TELEMATICA DEI MODELLI F24 DA
PARTE DEGLI INTERMEDIARI

|RECORD DI TIPO "V": Dati contabili F24 (modello con Sezione ICI) ****|Col2|Col3|Col4|Col5|Col6|
|---|---|---|---|---|---|
|**CAMPO**|**DESCRIZIONE**|**POSIZIONE **|**CONFIGURAZIONE**|**CONFIGURAZIONE**|**CONTROLLI BLOCCANTI**|
|**Riga 3**<br> <br> <br> <br>|**Riga 3**<br> <br> <br> <br>|**Riga 3**<br> <br> <br> <br>|**Riga 3**<br> <br> <br> <br>|**Riga 3**<br> <br> <br> <br>|**Riga 3**<br> <br> <br> <br>|
|99<br>|Codice regione 3°<br>|`875`|`2`|NU<br>|Vedi omonimo campo della "Riga<br>1".<br>|
|100<br>|Codice tributo<br>|`877`|`4`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|101<br>|Rateazione<br>|`881`|`4`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|102<br>|Anno riferimento<br>|`885`|`4`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|103<br>|Importo a debito<br>|`889`|`15`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|104|Importo a credito|`904`|`15`|NU|<br>Vedi omonimo campo della "Riga<br>1".|
|<br>**Riga 4**<br> <br> <br> <br>|<br>**Riga 4**<br> <br> <br> <br>|<br>**Riga 4**<br> <br> <br> <br>|<br>**Riga 4**<br> <br> <br> <br>|<br>**Riga 4**<br> <br> <br> <br>|<br>**Riga 4**<br> <br> <br> <br>|
|105<br>|Codice regione 4°<br>|`919`|`2`|NU<br>|Vedi omonimo campo della "Riga<br>1".<br>|
|106<br>|Codice tributo<br>|`921`|`4`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|107<br>|Rateazione<br>|`925`|`4`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|108<br>|Anno riferimento<br>|`929`|`4`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|109<br>|Importo a debito<br>|`933`|`15`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|110|Importo a credito|`948`|`15`|NU|<br>Vedi omonimo campo della "Riga<br>1".|
|<br>**Totali Sezione Regioni**<br> <br> <br> <br>|<br>**Totali Sezione Regioni**<br> <br> <br> <br>|<br>**Totali Sezione Regioni**<br> <br> <br> <br>|<br>**Totali Sezione Regioni**<br> <br> <br> <br>|<br>**Totali Sezione Regioni**<br> <br> <br> <br>|<br>**Totali Sezione Regioni**<br> <br> <br> <br>|
|111<br>|Totale a debito<br>|`963`|`15`|NU<br>|Deve corrispondere alla somma<br>dei campi "Importo a debito" della<br>presente sezione<br>|
|112<br>|Totale a credito<br>|`978`|`15`|NU<br>|<br>Deve corrispondere alla somma<br>dei campi "Importo a credito" della<br>presente sezione<br>|
|113<br>|Segno saldo<br>|`993`|`1`|AN<br>|<br>Può assumere i seguenti valori:<br>" " (spazio) se la sezione non è<br>utilizzata;<br>"N" se il totale credito è superiore<br>al totale debito;<br>"P" se il totale debito è superiore o<br>uguale al totale credito.<br>|
|114|Saldo debito - credito|`994`|`15`|NU|<br>congruente con la differenza, in<br>valore assoluto, del debito meno il<br>credito|
|<br>**Sezione ICI ed Altri Tributi Locali**|<br>**Sezione ICI ed Altri Tributi Locali**|<br>**Sezione ICI ed Altri Tributi Locali**|<br>**Sezione ICI ed Altri Tributi Locali**|<br>**Sezione ICI ed Altri Tributi Locali**|<br>**Sezione ICI ed Altri Tributi Locali**|
|**CAMPO**|<br>**DESCRIZIONE**|<br>**POSIZIONE **|<br> **CONFIGURAZIONE**|<br> **CONFIGURAZIONE**|<br>**CONTROLLI BLOCCANTI**|
|**Riga 1**<br> <br> <br> <br>|**Riga 1**<br> <br> <br> <br>|**Riga 1**<br> <br> <br> <br>|**Riga 1**<br> <br> <br> <br>|**Riga 1**<br> <br> <br> <br>|**Riga 1**<br> <br> <br> <br>|
|115<br>|Codice ente/prov/Comune<br>|`1009`|`4`|AN<br>|Vedi tabella Codici Enti Locali,<br>Sigle Provincia o Codici catastali<br>del Comune in relazione al Codice<br>Tributo indicato (CAMPO 122)<br>|
|116<br>|Flag Ravvedimento Operoso<br>|`1013`|`1`|NU<br>|<br>(solo per tributi ICI) vale 1 se SI<br>|
|117<br>|Flag Immobili Variati<br>|`1014`|`1`|NU<br>|(solo per tributi ICI) vale 1 se SI<br>|
|118<br>|Flag Acconto<br>|`1015`|`1`|NU<br>|(solo per tributi ICI) vale 1 se SI<br>|
|119|Flag Saldo|`1016`|`1`|NU|(solo per tributi ICI) vale 1 se SI|



17


SPECIFICHE TECNICHE PER LA TRASMISSIONE TELEMATICA DEI MODELLI F24 DA
PARTE DEGLI INTERMEDIARI

|RECORD DI TIPO "V": Dati contabili F24 (modello con Sezione ICI) ****|Col2|Col3|Col4|Col5|Col6|
|---|---|---|---|---|---|
|**CAMPO**<br>|**DESCRIZIONE**<br>|**POSIZIONE **|**CONFIGURAZIONE**<br>|**CONFIGURAZIONE**<br>|**CONTROLLI BLOCCANTI**<br>|
|120<br>|Numero Immobili<br>|`1017`|`3`|NU<br>|(solo per tributi ICI) se richiesto è<br>obbligatorio<br>|
|121<br>|Detrazione abitazione<br>principale ***<br>|`1020`|`15`|NU<br>|<br>Congruente al formalismo previsto<br>per il tributo indicato, se richiesto è<br>obbligatorio. Esso è indicabile su<br>di una sola riga all'interno della<br>sezione Enti Locali.<br>|
|122<br>|Codice tributo<br>|`1035`|`4`|AN<br>|<br>Vedi tabella Tributi per Enti Locali<br>|
|123<br>|Rateazione<br>|`1039`|`4`|AN<br>|Congruente con il formalismo<br>relativo al codice tributo indicato<br>|
|124<br>|Anno riferimento<br>|`1043`|`4`|NU<br>|<br>Se è richiesta indicazione<br>dell'anno il formato è AAAA,<br>altrimenti vale 0000<br>|
|125<br>|Importo a debito<br>|`1047`|`15`|NU<br>|<br>Se ammesso, congruentemente al<br>formalismo previsto per il tributo<br>indicato, è obbligatorio in<br>alternativa all'importo a credito<br>|
|126|Importo a credito|`1062`|`15`|NU|<br>Se ammesso, congruentemente al<br>formalismo previsto per il tributo<br>indicato, è obbligatorio in<br>alternativa all'importo a debito|
|<br>**Riga 2**<br> <br> <br> <br>|<br>**Riga 2**<br> <br> <br> <br>|<br>**Riga 2**<br> <br> <br> <br>|<br>**Riga 2**<br> <br> <br> <br>|<br>**Riga 2**<br> <br> <br> <br>|<br>**Riga 2**<br> <br> <br> <br>|
|127<br>|Codice ente/prov/Comune<br>|`1077`|`4`|AN<br>|Vedi omonimo campo della "Riga<br>1".<br>|
|128<br>|Flag Ravvedimento Operoso<br>|`1081`|`1`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|129<br>|Flag Immobili Variati<br>|`1082`|`1`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|130<br>|Flag Acconto<br>|`1083`|`1`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|131<br>|Flag Saldo<br>|`1084`|`1`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|132<br>|Numero Immobili<br>|`1085`|`3`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|133<br>|Detrazione abitazione<br>principale ***<br>|`1088`|`15`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|134<br>|<br>Codice tributo<br>|`1103`|`4`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|135<br>|Rateazione<br>|`1107`|`4`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|136<br>|Anno riferimento<br>|`1111`|`4`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|137<br>|Importo a debito<br>|`1115`|`15`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|138|Importo a credito|`1130`|`15`|NU|<br>Vedi omonimo campo della "Riga<br>1".|
|<br>**Riga 3**<br> <br> <br> <br>|<br>**Riga 3**<br> <br> <br> <br>|<br>**Riga 3**<br> <br> <br> <br>|<br>**Riga 3**<br> <br> <br> <br>|<br>**Riga 3**<br> <br> <br> <br>|<br>**Riga 3**<br> <br> <br> <br>|
|139<br>|Codice ente/prov/Comune<br>|`1145`|`4`|AN<br>|Vedi omonimo campo della "Riga<br>1".<br>|
|140<br>|Flag Ravvedimento Operoso<br>|`1149`|`1`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|141<br>|Flag Immobili Variati<br>|`1150`|`1`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|142<br>|Flag Acconto<br>|`1151`|`1`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|143|Flag Saldo|`1152`|`1`|NU|<br>Vedi omonimo campo della "Riga<br>1".|



18


SPECIFICHE TECNICHE PER LA TRASMISSIONE TELEMATICA DEI MODELLI F24 DA
PARTE DEGLI INTERMEDIARI

|RECORD DI TIPO "V": Dati contabili F24 (modello con Sezione ICI) ****|Col2|Col3|Col4|Col5|Col6|
|---|---|---|---|---|---|
|**CAMPO**<br>|**DESCRIZIONE**<br>|**POSIZIONE **|**CONFIGURAZIONE**<br>|**CONFIGURAZIONE**<br>|**CONTROLLI BLOCCANTI**<br>|
|144<br>|Numero Immobili<br>|`1153`|`3`|NU<br>|Vedi omonimo campo della "Riga<br>1".<br>|
|145<br>|Detrazione abitazione<br>principale ***<br>|`1156`|`15`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|146<br>|<br>Codice tributo<br>|`1171`|`4`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|147<br>|Rateazione<br>|`1175`|`4`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|148<br>|Anno riferimento<br>|`1179`|`4`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|149<br>|Importo a debito<br>|`1183`|`15`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|150|Importo a credito|`1198`|`15`|NU|<br>Vedi omonimo campo della "Riga<br>1".|
|<br>**Riga 4**<br> <br> <br> <br>|<br>**Riga 4**<br> <br> <br> <br>|<br>**Riga 4**<br> <br> <br> <br>|<br>**Riga 4**<br> <br> <br> <br>|<br>**Riga 4**<br> <br> <br> <br>|<br>**Riga 4**<br> <br> <br> <br>|
|151<br>|Codice ente/prov/Comune<br>|`1213`|`4`|AN<br>|Vedi omonimo campo della "Riga<br>1".<br>|
|152<br>|Flag Ravvedimento Operoso<br>|`1217`|`1`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|153<br>|Flag Immobili Variati<br>|`1218`|`1`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|154<br>|Flag Acconto<br>|`1219`|`1`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|155<br>|Flag Saldo<br>|`1220`|`1`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|156<br>|Numero Immobili<br>|`1221`|`3`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|157<br>|Detrazione abitazione<br>principale ***<br>|`1224`|`15`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|158<br>|<br>Codice tributo<br>|`1239`|`4`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|159<br>|Rateazione<br>|`1243`|`4`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|160<br>|Anno riferimento<br>|`1247`|`4`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|161<br>|Importo a debito<br>|`1251`|`15`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|162|Importo a credito|`1266`|`15`|NU|<br>Vedi omonimo campo della "Riga<br>1".|
|<br>**Totali Sezione ICI ed Altri Tributi Locali**<br> <br> <br> <br>|<br>**Totali Sezione ICI ed Altri Tributi Locali**<br> <br> <br> <br>|<br>**Totali Sezione ICI ed Altri Tributi Locali**<br> <br> <br> <br>|<br>**Totali Sezione ICI ed Altri Tributi Locali**<br> <br> <br> <br>|<br>**Totali Sezione ICI ed Altri Tributi Locali**<br> <br> <br> <br>|<br>**Totali Sezione ICI ed Altri Tributi Locali**<br> <br> <br> <br>|
|163<br>|Totale a debito<br>|`1281`|`15`|NU<br>|Deve corrispondere alla somma<br>dei campi "Importo a debito" della<br>presente sezione<br>|
|164<br>|Totale a credito<br>|`1296`|`15`|NU<br>|<br>Deve corrispondere alla somma<br>dei campi "Importo a credito" della<br>presente sezione<br>|
|165<br>|Segno saldo<br>|`1311`|`1`|AN<br>|<br>Può assumere i seguenti valori:<br>" " (spazio) se la sezione non è<br>utilizzata;<br>"N" se il totale credito è superiore<br>al totale debito;<br>"P" se il totale debito è superiore o<br>uguale al totale credito.<br>|
|166|Saldo debito - credito|`1312`|`15`|NU|<br>congruente con la differenza, in<br>valore assoluto, del debito meno il<br>credito|
|<br>**Sezione INAIL**|<br>**Sezione INAIL**|<br>**Sezione INAIL**|<br>**Sezione INAIL**|<br>**Sezione INAIL**|<br>**Sezione INAIL**|



19


SPECIFICHE TECNICHE PER LA TRASMISSIONE TELEMATICA DEI MODELLI F24 DA
PARTE DEGLI INTERMEDIARI















|RECORD DI TIPO "V": Dati contabili F24 (modello con Sezione ICI) ****|Col2|Col3|Col4|Col5|Col6|
|---|---|---|---|---|---|
|**CAMPO**|**DESCRIZIONE**|**POSIZIONE **|**CONFIGURAZIONE**|**CONFIGURAZIONE**|**CONTROLLI BLOCCANTI**|
|**CAMPO**|**DESCRIZIONE**|**POSIZIONE **|**CONFIGURAZIONE**|**CONFIGURAZIONE**|**CONTROLLI BLOCCANTI**|
|**Riga 1**<br> <br> <br> <br>|**Riga 1**<br> <br> <br> <br>|**Riga 1**<br> <br> <br> <br>|**Riga 1**<br> <br> <br> <br>|**Riga 1**<br> <br> <br> <br>|**Riga 1**<br> <br> <br> <br>|
|167<br>|Codice sede<br>|`1327`|`5`|NU<br>|Vedi tabella Codici Sede relativi<br>alla Sezione INAIL<br>|
|168<br>|Numero Posizione<br>Assicurativa<br>|`1332`|`8`|NU<br>|<br>Obbligatoria<br>|
|169<br>|<br>Codice controllo P.A.**<br>|`1340`|`2`|NU<br>|Obbligatorio e congruente con il<br>Numero Posizione Assicurativa<br>|
|170<br>|Numero di riferimento<br>|`1342`|`6`|NU<br>|Obbligatorio<br>|
|171<br>|Causale<br>|`1348`|`1`|AN<br>|<br>|
|172<br>|Importo a debito<br>|`1349`|`15`|NU<br>|Obbligatorio in alternativa<br>all'importo a credito<br>|
|173|Importo a credito|`1364`|`15`|NU|<br>Obbligatorio in alternativa<br>all'importo a debito|
|<br>**Riga 2**<br> <br> <br> <br>|<br>**Riga 2**<br> <br> <br> <br>|<br>**Riga 2**<br> <br> <br> <br>|<br>**Riga 2**<br> <br> <br> <br>|<br>**Riga 2**<br> <br> <br> <br>|<br>**Riga 2**<br> <br> <br> <br>|
|174<br>|Codice sede 2°<br>|`1379`|`5`|NU<br>|Vedi omonimo campo della "Riga<br>1".<br>|
|175<br>|Numero Posizione<br>Assicurativa<br>|`1384`|`8`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|176<br>|<br>Codice controllo P.A.**<br>|`1392`|`2`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|177<br>|Numero di riferimento<br>|`1394`|`6`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|178<br>|Causale<br>|`1400`|`1`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|179<br>|Importo a debito<br>|`1401`|`15`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|180|Importo a credito|`1416`|`15`|NU|<br>Vedi omonimo campo della "Riga<br>1".|
|<br>**Riga 3**<br> <br> <br> <br>|<br>**Riga 3**<br> <br> <br> <br>|<br>**Riga 3**<br> <br> <br> <br>|<br>**Riga 3**<br> <br> <br> <br>|<br>**Riga 3**<br> <br> <br> <br>|<br>**Riga 3**<br> <br> <br> <br>|
|181<br>|Codice sede 3°<br>|`1431`|`5`|NU<br>|Vedi omonimo campo della "Riga<br>1".<br>|
|182<br>|Numero Posizione<br>Assicurativa<br>|`1436`|`8`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|183<br>|<br>Codice controllo P.A.**<br>|`1444`|`2`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|184<br>|Numero di riferimento<br>|`1446`|`6`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|185<br>|Causale<br>|`1452`|`1`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|186<br>|Importo a debito<br>|`1453`|`15`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|187|Importo a credito|`1468`|`15`|NU|<br>Vedi omonimo campo della "Riga<br>1".|
|<br>**Totali Sezione INAIL**<br> <br> <br> <br>|<br>**Totali Sezione INAIL**<br> <br> <br> <br>|<br>**Totali Sezione INAIL**<br> <br> <br> <br>|<br>**Totali Sezione INAIL**<br> <br> <br> <br>|<br>**Totali Sezione INAIL**<br> <br> <br> <br>|<br>**Totali Sezione INAIL**<br> <br> <br> <br>|
|188<br>|Totale a debito<br>|`1483`|`15`|NU<br>|Deve corrispondere alla somma<br>dei campi "Importo a debito" della<br>presente sezione<br>|
|189|Totale a credito|`1498`|`15`|NU|<br>Deve corrispondere alla somma<br>dei campi "Importo a credito" della<br>presente sezione|


20


SPECIFICHE TECNICHE PER LA TRASMISSIONE TELEMATICA DEI MODELLI F24 DA
PARTE DEGLI INTERMEDIARI

|RECORD DI TIPO "V": Dati contabili F24 (modello con Sezione ICI) ****|Col2|Col3|Col4|Col5|Col6|
|---|---|---|---|---|---|
|**CAMPO**<br>|**DESCRIZIONE**<br>|**POSIZIONE **|**CONFIGURAZIONE**<br>|**CONFIGURAZIONE**<br>|**CONTROLLI BLOCCANTI**<br>|
|190<br>|Segno saldo<br>|`1513`|`1`|AN<br>|Può assumere i seguenti valori:<br>" " (spazio) se la sezione non è<br>utilizzata;<br>"N" se il totale credito è superiore<br>al totale debito;<br>"P" se il totale debito è superiore o<br>uguale al totale credito.<br>|
|191|Saldo debito - credito|`1514`|`15`|NU|<br>congruente con la differenza, in<br>valore assoluto, del debito meno il<br>credito|
|<br>**Sezione Altri Enti previdenziali ed assicurativi**|<br>**Sezione Altri Enti previdenziali ed assicurativi**|<br>**Sezione Altri Enti previdenziali ed assicurativi**|<br>**Sezione Altri Enti previdenziali ed assicurativi**|<br>**Sezione Altri Enti previdenziali ed assicurativi**|<br>**Sezione Altri Enti previdenziali ed assicurativi**|
|**CAMPO**<br>|<br>**DESCRIZIONE**<br>|<br>**POSIZIONE **|<br> **CONFIGURAZIONE**<br>|<br> **CONFIGURAZIONE**<br>|<br>**CONTROLLI BLOCCANTI**<br>|
|192|Codice ente|`1529`|`4`|NU|Vedi tabella Codici altri Enti :<br>vale '0001' per ENPALS<br>vale '0002' per INPDAI<br>vale '0003' per INPDAP<br>vale '0004' per Fondi Pensione<br>Trentino Alto Adige|
|<br>**Riga 1**<br> <br> <br> <br>|<br>**Riga 1**<br> <br> <br> <br>|<br>**Riga 1**<br> <br> <br> <br>|<br>**Riga 1**<br> <br> <br> <br>|<br>**Riga 1**<br> <br> <br> <br>|<br>**Riga 1**<br> <br> <br> <br>|
|193<br>|Codice sede<br>|`1533`|`5`|AN<br>|Obbligatorio, tranne che per l'ente<br>0002 (INPDAI). Se richiesto, dovrà<br>assumere un valore presente nella<br>Tabella delle Sedi relativa all'Ente<br>indicato.<br>|
|194<br>|Causale contributo<br>|`1538`|`4`|AN<br>|<br>Obbligatorio, dovrà assumere uno<br>dei valori previsto nella tabella<br>Causali Contributo relativamente<br>all'Ente indicato<br>|
|195<br>|Codice posizione<br>assicurativa**<br>|`1542`|`9`|NU<br>|<br>Obbligatorio, tranne che per l'ente<br>0003 (INPDAP). Se richiesto deve<br>essere formalmente corretto.<br>|
|196<br>|Periodo di riferimento da<br>|`1551`|`6`|NU<br>|<br>Se richiesto dal formalismo<br>associato alla Causale Contributo<br>utilizzata, deve essere indicato nel<br>formato MMAAAA.<br>|
|197<br>|Periodo di riferimento a<br>|`1557`|`6`|NU<br>|<br>Se richiesto dal formalismo<br>associato alla Causale Contributo<br>utilizzata, deve essere indicato nel<br>formato MMAAAA.<br>|
|198<br>|Importo a debito<br>|`1563`|`15`|NU<br>|<br>Se ammesso, congruentemente al<br>formalismo previsto per la Causale<br>Contributo, è obbligatorio in<br>alternativa all'importo a credito.<br>|
|199|Importo a credito|`1578`|`15`|NU|<br>Se ammesso, congruentemente al<br>formalismo previsto per la Causale<br>Contributo, è obbligatorio in<br>alternativa all'importo a debito.|
|<br>**Riga 2**<br> <br> <br> <br>|<br>**Riga 2**<br> <br> <br> <br>|<br>**Riga 2**<br> <br> <br> <br>|<br>**Riga 2**<br> <br> <br> <br>|<br>**Riga 2**<br> <br> <br> <br>|<br>**Riga 2**<br> <br> <br> <br>|
|200<br>|Codice sede<br>|`1593`|`5`|AN<br>|Vedi omonimo campo della "Riga<br>1".<br>|
|201<br>|Causale contributo<br>|`1598`|`4`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|202<br>|Codice posizione<br>assicurativa**<br>|`1602`|`9`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|203|<br>Periodo di riferimento da|`1611`|`6`|NU|<br>Vedi omonimo campo della "Riga<br>1".|



21


SPECIFICHE TECNICHE PER LA TRASMISSIONE TELEMATICA DEI MODELLI F24 DA
PARTE DEGLI INTERMEDIARI

|RECORD DI TIPO "V": Dati contabili F24 (modello con Sezione ICI) ****|Col2|Col3|Col4|Col5|Col6|
|---|---|---|---|---|---|
|**CAMPO**<br>|**DESCRIZIONE**<br>|**POSIZIONE **|**CONFIGURAZIONE**<br>|**CONFIGURAZIONE**<br>|**CONTROLLI BLOCCANTI**<br>|
|204<br>|Periodo di riferimento a<br>|`1617`|`6`|NU<br>|Vedi omonimo campo della "Riga<br>1".<br>|
|205<br>|Importo a debito<br>|`1623`|`15`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|206|Importo a credito|`1638`|`15`|NU|<br>Vedi omonimo campo della "Riga<br>1".|
|<br>**Totali Sezione Altri Enti previdenziali ed assicurativi**<br> <br> <br> <br>|<br>**Totali Sezione Altri Enti previdenziali ed assicurativi**<br> <br> <br> <br>|<br>**Totali Sezione Altri Enti previdenziali ed assicurativi**<br> <br> <br> <br>|<br>**Totali Sezione Altri Enti previdenziali ed assicurativi**<br> <br> <br> <br>|<br>**Totali Sezione Altri Enti previdenziali ed assicurativi**<br> <br> <br> <br>|<br>**Totali Sezione Altri Enti previdenziali ed assicurativi**<br> <br> <br> <br>|
|207<br>|Totale a debito<br>|`1653`|`15`|NU<br>|Deve corrispondere alla somma<br>dei campi "Importo a debito" della<br>presente sezione<br>|
|208<br>|Totale a credito<br>|`1668`|`15`|NU<br>|<br>Deve corrispondere alla somma<br>dei campi "Importo a credito" della<br>presente sezione<br>|
|209<br>|Segno saldo<br>|`1683`|`1`|AN<br>|<br>Può assumere i seguenti valori:<br>" " (spazio) se la sezione non è<br>utilizzata;<br>"N" se il totale credito è superiore<br>al totale debito;<br>"P" se il totale debito è superiore o<br>uguale al totale credito.<br>|
|210|Saldo debito - credito|`1684`|`15`|NU|<br>congruente con la differenza, in<br>valore assoluto, del debito meno il<br>credito|
|<br>**Spazio non utilizzato**<br> <br> <br> <br>|<br>**Spazio non utilizzato**<br> <br> <br> <br>|<br>**Spazio non utilizzato**<br> <br> <br> <br>|<br>**Spazio non utilizzato**<br> <br> <br> <br>|<br>**Spazio non utilizzato**<br> <br> <br> <br>|<br>**Spazio non utilizzato**<br> <br> <br> <br>|
|211|Filler|`1699`|`94`|AN|impostare a spazi|
|** Saldo Finale**<br> <br> <br> <br>|** Saldo Finale**<br> <br> <br> <br>|** Saldo Finale**<br> <br> <br> <br>|** Saldo Finale**<br> <br> <br> <br>|** Saldo Finale**<br> <br> <br> <br>|** Saldo Finale**<br> <br> <br> <br>|
|212|Saldo finale modello F24|`1793`|`15`|NU|sempre MAGGIORE o UGUALE A<br>ZERO, congruente con gli importi<br>sopra indicati|
|<br>**Estremi del versamento**<br> <br> <br> <br>|<br>**Estremi del versamento**<br> <br> <br> <br>|<br>**Estremi del versamento**<br> <br> <br> <br>|<br>**Estremi del versamento**<br> <br> <br> <br>|<br>**Estremi del versamento**<br> <br> <br> <br>|<br>**Estremi del versamento**<br> <br> <br> <br>|
|213|Data di versamento|`1808`|`8`|NU|Obbligatorio nel formato<br>GGMMAAAA e congruente con<br>quanto indicato sul record M|
|<br>**Spazio non utilizzato**<br> <br> <br> <br>|<br>**Spazio non utilizzato**<br> <br> <br> <br>|<br>**Spazio non utilizzato**<br> <br> <br> <br>|<br>**Spazio non utilizzato**<br> <br> <br> <br>|<br>**Spazio non utilizzato**<br> <br> <br> <br>|<br>**Spazio non utilizzato**<br> <br> <br> <br>|
|214|Filler|`1816`|`82`|AN|impostare a spazi|
|**Ultimi tre caratteri di controllo**<br> <br> <br> <br>|**Ultimi tre caratteri di controllo**<br> <br> <br> <br>|**Ultimi tre caratteri di controllo**<br> <br> <br> <br>|**Ultimi tre caratteri di controllo**<br> <br> <br> <br>|**Ultimi tre caratteri di controllo**<br> <br> <br> <br>|**Ultimi tre caratteri di controllo**<br> <br> <br> <br>|
|215<br>|Filler<br>|`1898`|`1`|AN<br>|Vale sempre "A"<br>|
|216|Filler|`1899`|`2`|AN|Impostare i valori esadecimali '0D'<br>e '0A'<br>(caratteri ASCII 'CR' e 'LF').|



22


SPECIFICHE TECNICHE PER LA TRASMISSIONE TELEMATICA DEI MODELLI F24 DA
PARTE DEGLI INTERMEDIARI











|RECORD DI TIPO "V": Dati contabili F24 (modello con Sezione ACCISE) ****|Col2|Col3|Col4|Col5|Col6|
|---|---|---|---|---|---|
|**CAMPO**<br>|**DESCRIZIONE**<br>|**POSIZIONE **|**CONFIGURAZIONE**<br>|**CONFIGURAZIONE**<br>|**CONTROLLI BLOCCANTI**<br>|
|1 <br>|Tipo record<br>|`1 `|`1`|AN<br>|Vale sempre "V"<br>|
|2 <br>|Codice fiscale contribuente**<br>|`2 `|`16`|AN<br>|Obbligatorio, formalmente corretto<br>e congruente con il valore indicato<br>sul record M che lo precede<br>|
|3 <br>|Progressivo modulo<br>|`18`|`8`|NU<br>|<br>Progressivo invio all'interno del<br>flusso, congruente con il valore<br>indicato sul record M che lo<br>precede<br>|
|4 <br>|Spazio a disposizione<br>dell'utente<br>|`26`|`3`|AN<br>|<br> <br>|
|5 <br>|<br>Filler<br>|`29`|`25`|AN<br>|impostare a spazi<br>|
|6 <br>|Spazio a disposizione<br>dell'utente per l'identificazione<br>del modello F24<br>|`54`|`20`|AN<br>|<br>|
|7|<br>Filler|`74`|`16`|AN|impostare a spazi|
|**Identificazione modello**<br> <br> <br> <br>|**Identificazione modello**<br> <br> <br> <br>|**Identificazione modello**<br> <br> <br> <br>|**Identificazione modello**<br> <br> <br> <br>|**Identificazione modello**<br> <br> <br> <br>|**Identificazione modello**<br> <br> <br> <br>|
|8|<br>TIPO MODELLO|<br>`90`|<br>`1`|<br>AN|Vale sempre '4' (modello con<br>sezione ACCISE)|
|<br>**Sezione Erario**|<br>**Sezione Erario**|<br>**Sezione Erario**|<br>**Sezione Erario**|<br>**Sezione Erario**|<br>**Sezione Erario**|
|**CAMPO**|**DESCRIZIONE**|**POSIZIONE **|**CONFIGURAZIONE**|**CONFIGURAZIONE**|**CONTROLLI BLOCCANTI**|
|**Riga 1**<br> <br> <br> <br>|**Riga 1**<br> <br> <br> <br>|**Riga 1**<br> <br> <br> <br>|**Riga 1**<br> <br> <br> <br>|**Riga 1**<br> <br> <br> <br>|**Riga 1**<br> <br> <br> <br>|
|9 <br>|Codice tributo<br>|`91`|`4`|AN<br>|Vedi tabella Tributi Erariali validi<br>alla data di versamento (CAMPO<br>213)<br>|
|10<br>|Rateazione/Regione/Provinci<br>a <br>|`95`|`4`|AN<br>|<br>Vedi formalismo su tabella tributi;<br>Nel caso sia prevista l'indicazione<br>di un codice regione o di una sigla<br>provincia, occorre impostare nei<br>primi due byte a sinistra 00<br>(zero+zero) e nei restanti due byte<br>a destra il codice previsto, avendo<br>cura di indicare i codici numerici<br>minori di 10 con lo 0 (zero) iniziale<br>(es. 0001=Regione Abruzzo,<br>00RM=Provincia di Roma)<br>|
|11<br>|Anno di Riferimento<br>|`99`|`4`|NU<br>|<br>Se è richiesta indicazione<br>dell'anno il formato è AAAA,<br>altrimenti vale 0000<br>|
|12<br>|Codice ufficio finanziario *<br>|`103`|`3`|AN<br>|<br>Vedi tabella codici degli Uffici<br>Finanziari relativi al tipo ufficio: U,<br>I, V e K. Esso è indicabile su di<br>una sola riga all'interno della<br>sezione erario.<br>|
|13<br>|Codice atto *<br>|`106`|`11`|NU<br>|<br>Se richiesto è obbligatorio e<br>corrisponde all'identificativo<br>dell'atto attribuito dall'ente<br>percettore. Esso è indicabile su di<br>una sola riga all'interno della<br>sezione erario.<br>|
|14|Importo a debito|`117`|`15`|NU|<br>Se ammesso, congruentemente<br>con il formalismo previsto per il<br>tributo indicato, è obbligatorio in<br>alternativa all'importo a credito|


23


SPECIFICHE TECNICHE PER LA TRASMISSIONE TELEMATICA DEI MODELLI F24 DA
PARTE DEGLI INTERMEDIARI

|RECORD DI TIPO "V": Dati contabili F24 (modello con Sezione ACCISE) ****|Col2|Col3|Col4|Col5|Col6|
|---|---|---|---|---|---|
|**CAMPO**<br>|**DESCRIZIONE**<br>|**POSIZIONE **|**CONFIGURAZIONE**<br>|**CONFIGURAZIONE**<br>|**CONTROLLI BLOCCANTI**<br>|
|15|Importo a credito|`132`|`15`|NU|Se ammesso, congruentemente<br>con il formalismo previsto per il<br>tributo indicato, è obbligatorio in<br>alternativa all'importo a debito|
|<br>**Riga 2**<br> <br> <br> <br>|<br>**Riga 2**<br> <br> <br> <br>|<br>**Riga 2**<br> <br> <br> <br>|<br>**Riga 2**<br> <br> <br> <br>|<br>**Riga 2**<br> <br> <br> <br>|<br>**Riga 2**<br> <br> <br> <br>|
|16<br>|Codice tributo<br>|`147`|`4`|AN<br>|Vedi omonimo campo della "Riga<br>1".<br>|
|17<br>|Rateazione/Regione/Provinci<br>a <br>|`151`|`4`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|18<br>|<br>Anno di Riferimento<br>|`155`|`4`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|19<br>|Codice ufficio finanziario *<br>|`159`|`3`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|20<br>|Codice atto *<br>|`162`|`11`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|21<br>|Importo a debito<br>|`173`|`15`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|22|Importo a credito|`188`|`15`|NU|<br>Vedi omonimo campo della "Riga<br>1".|
|<br>**Riga 3**<br> <br> <br> <br>|<br>**Riga 3**<br> <br> <br> <br>|<br>**Riga 3**<br> <br> <br> <br>|<br>**Riga 3**<br> <br> <br> <br>|<br>**Riga 3**<br> <br> <br> <br>|<br>**Riga 3**<br> <br> <br> <br>|
|23<br>|Codice tributo<br>|`203`|`4`|AN<br>|Vedi omonimo campo della "Riga<br>1".<br>|
|24<br>|Rateazione/Regione/Provinci<br>a <br>|`207`|`4`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|25<br>|<br>Anno di Riferimento<br>|`211`|`4`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|26<br>|Codice ufficio finanziario *<br>|`215`|`3`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|27<br>|Codice atto *<br>|`218`|`11`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|28<br>|Importo a debito<br>|`229`|`15`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|29|Importo a credito|`244`|`15`|NU|<br>Vedi omonimo campo della "Riga<br>1".|
|<br>**Riga 4**<br> <br> <br> <br>|<br>**Riga 4**<br> <br> <br> <br>|<br>**Riga 4**<br> <br> <br> <br>|<br>**Riga 4**<br> <br> <br> <br>|<br>**Riga 4**<br> <br> <br> <br>|<br>**Riga 4**<br> <br> <br> <br>|
|30<br>|Codice tributo<br>|`259`|`4`|AN<br>|Vedi omonimo campo della "Riga<br>1".<br>|
|31<br>|Rateazione/Regione/Provinci<br>a <br>|`263`|`4`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|32<br>|<br>Anno di Riferimento<br>|`267`|`4`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|33<br>|Codice ufficio finanziario *<br>|`271`|`3`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|34<br>|Codice atto *<br>|`274`|`11`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|35<br>|Importo a debito<br>|`285`|`15`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|36|Importo a credito|`300`|`15`|NU|<br>Vedi omonimo campo della "Riga<br>1".|
|<br>**Riga 5**<br> <br> <br> <br>|<br>**Riga 5**<br> <br> <br> <br>|<br>**Riga 5**<br> <br> <br> <br>|<br>**Riga 5**<br> <br> <br> <br>|<br>**Riga 5**<br> <br> <br> <br>|<br>**Riga 5**<br> <br> <br> <br>|
|37<br>|Codice tributo<br>|`315`|`4`|AN<br>|Vedi omonimo campo della "Riga<br>1".<br>|
|38<br>|Rateazione/Regione/Provinci<br>a <br>|`319`|`4`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|39|<br>Anno di Riferimento|`323`|`4`|NU|<br>Vedi omonimo campo della "Riga<br>1".|



24


SPECIFICHE TECNICHE PER LA TRASMISSIONE TELEMATICA DEI MODELLI F24 DA
PARTE DEGLI INTERMEDIARI

|RECORD DI TIPO "V": Dati contabili F24 (modello con Sezione ACCISE) ****|Col2|Col3|Col4|Col5|Col6|
|---|---|---|---|---|---|
|**CAMPO**<br>|**DESCRIZIONE**<br>|**POSIZIONE **|**CONFIGURAZIONE**<br>|**CONFIGURAZIONE**<br>|**CONTROLLI BLOCCANTI**<br>|
|40<br>|Codice ufficio finanziario *<br>|`327`|`3`|AN<br>|Vedi omonimo campo della "Riga<br>1".<br>|
|41<br>|Codice atto *<br>|`330`|`11`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|42<br>|Importo a debito<br>|`341`|`15`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|43|Importo a credito|`356`|`15`|NU|<br>Vedi omonimo campo della "Riga<br>1".|
|<br>**Riga 6**<br> <br> <br> <br>|<br>**Riga 6**<br> <br> <br> <br>|<br>**Riga 6**<br> <br> <br> <br>|<br>**Riga 6**<br> <br> <br> <br>|<br>**Riga 6**<br> <br> <br> <br>|<br>**Riga 6**<br> <br> <br> <br>|
|44<br>|Codice tributo<br>|`371`|`4`|AN<br>|Vedi omonimo campo della "Riga<br>1".<br>|
|45<br>|Rateazione/Regione/Provinci<br>a <br>|`375`|`4`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|46<br>|<br>Anno di Riferimento<br>|`379`|`4`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|47<br>|Codice ufficio finanziario *<br>|`383`|`3`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|48<br>|Codice atto *<br>|`386`|`11`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|49<br>|Importo a debito<br>|`397`|`15`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|50|Importo a credito|`412`|`15`|NU|<br>Vedi omonimo campo della "Riga<br>1".|
|<br>**Totali Sezione Erario**<br> <br> <br> <br>|<br>**Totali Sezione Erario**<br> <br> <br> <br>|<br>**Totali Sezione Erario**<br> <br> <br> <br>|<br>**Totali Sezione Erario**<br> <br> <br> <br>|<br>**Totali Sezione Erario**<br> <br> <br> <br>|<br>**Totali Sezione Erario**<br> <br> <br> <br>|
|51<br>|Totale a debito<br>|`427`|`15`|NU<br>|Deve corrispondere alla somma<br>dei campi "Importo a debito" della<br>presente sezione<br>|
|52<br>|Totale a credito<br>|`442`|`15`|NU<br>|<br>Deve corrispondere alla somma<br>dei campi "Importo a credito" della<br>presente sezione<br>|
|53<br>|Segno saldo<br>|`457`|`1`|AN<br>|<br>Può assumere i seguenti valori:<br>" " (spazio) se la sezione non è<br>utilizzata;<br>"N" se il totale credito è superiore<br>al totale debito;<br>"P" se il totale debito è superiore o<br>uguale al totale credito.<br>|
|54|Saldo debito - credito|`458`|`15`|NU|<br>congruente con la differenza, in<br>valore assoluto, del debito meno il<br>credito|
|<br>**Sezione INPS**|<br>**Sezione INPS**|<br>**Sezione INPS**|<br>**Sezione INPS**|<br>**Sezione INPS**|<br>**Sezione INPS**|
|**CAMPO**|**DESCRIZIONE**|<br>**POSIZIONE **|<br> **CONFIGURAZIONE**|<br> **CONFIGURAZIONE**|**CONTROLLI BLOCCANTI**|
|**Riga 1**<br> <br> <br> <br>|**Riga 1**<br> <br> <br> <br>|**Riga 1**<br> <br> <br> <br>|**Riga 1**<br> <br> <br> <br>|**Riga 1**<br> <br> <br> <br>|**Riga 1**<br> <br> <br> <br>|
|55<br>|Codice sede<br>|`473`|`4`|NU<br>|Obbligatorio, deve essere un<br>codice presente sulla tabella SEDI<br>INPS<br>|
|56<br>|Causale contributo<br>|`477`|`4`|AN<br>|<br>Obbligatorio, deve essere un<br>codice presente sulla tabella<br>CAUSALI CONTRIBUTO<br>|
|57|Matricola INPS **|`481`|`17`|AN|<br>Dipendente dal formalismo<br>previsto per la causale indicata,<br>come descritto sul documento<br>"Tabella formati matricole e codici"|



25


SPECIFICHE TECNICHE PER LA TRASMISSIONE TELEMATICA DEI MODELLI F24 DA
PARTE DEGLI INTERMEDIARI

|RECORD DI TIPO "V": Dati contabili F24 (modello con Sezione ACCISE) ****|Col2|Col3|Col4|Col5|Col6|
|---|---|---|---|---|---|
|**CAMPO**<br>|**DESCRIZIONE**<br>|**POSIZIONE **|**CONFIGURAZIONE**<br>|**CONFIGURAZIONE**<br>|**CONTROLLI BLOCCANTI**<br>|
|58<br>|Periodo di riferimento da<br>|`498`|`6`|NU<br>|Congruente con il formalismo<br>previsto per la causale indicata e<br>qualora ammesso dovrà essere<br>indicato nel formato MMAAAA<br>|
|59<br>|Periodo di riferimento a<br>|`504`|`6`|NU<br>|<br>Congruente con il formalismo<br>previsto per la causale indicata e<br>qualora ammesso dovrà essere<br>indicato nel formato MMAAAA<br>|
|60<br>|Importo a debito<br>|`510`|`15`|NU<br>|<br>Se ammesso, congruentemente<br>con il formalismo previsto per il<br>tributo indicato, è obbligatorio in<br>alternativa all'importo a credito<br>|
|61|Importo a credito|`525`|`15`|NU|<br>Se ammesso, congruentemente<br>con il formalismo previsto per il<br>tributo indicato, è obbligatorio in<br>alternativa all'importo a debito|
|<br>**Riga 2**<br> <br> <br> <br>|<br>**Riga 2**<br> <br> <br> <br>|<br>**Riga 2**<br> <br> <br> <br>|<br>**Riga 2**<br> <br> <br> <br>|<br>**Riga 2**<br> <br> <br> <br>|<br>**Riga 2**<br> <br> <br> <br>|
|62<br>|Codice sede<br>|`540`|`4`|NU<br>|Vedi omonimo campo della "Riga<br>1".<br>|
|63<br>|Causale contributo<br>|`544`|`4`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|64<br>|Matricola INPS **<br>|`548`|`17`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|65<br>|Periodo di riferimento da<br>|`565`|`6`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|66<br>|Periodo di riferimento a<br>|`571`|`6`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|67<br>|Importo a debito<br>|`577`|`15`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|68|Importo a credito|`592`|`15`|NU|<br>Vedi omonimo campo della "Riga<br>1".|
|<br>**Riga 3**<br> <br> <br> <br>|<br>**Riga 3**<br> <br> <br> <br>|<br>**Riga 3**<br> <br> <br> <br>|<br>**Riga 3**<br> <br> <br> <br>|<br>**Riga 3**<br> <br> <br> <br>|<br>**Riga 3**<br> <br> <br> <br>|
|69<br>|Codice sede<br>|`607`|`4`|NU<br>|Vedi omonimo campo della "Riga<br>1".<br>|
|70<br>|Causale contributo<br>|`611`|`4`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|71<br>|Matricola INPS **<br>|`615`|`17`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|72<br>|Periodo di riferimento da<br>|`632`|`6`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|73<br>|Periodo di riferimento a<br>|`638`|`6`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|74<br>|Importo a debito<br>|`644`|`15`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|75|Importo a credito|`659`|`15`|NU|<br>Vedi omonimo campo della "Riga<br>1".|
|<br>**Riga 4**<br> <br> <br> <br>|<br>**Riga 4**<br> <br> <br> <br>|<br>**Riga 4**<br> <br> <br> <br>|<br>**Riga 4**<br> <br> <br> <br>|<br>**Riga 4**<br> <br> <br> <br>|<br>**Riga 4**<br> <br> <br> <br>|
|76<br>|Codice sede<br>|`674`|`4`|NU<br>|Vedi omonimo campo della "Riga<br>1".<br>|
|77<br>|Causale contributo<br>|`678`|`4`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|78<br>|Matricola INPS **<br>|`682`|`17`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|79<br>|Periodo di riferimento da<br>|`699`|`6`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|80|Periodo di riferimento a|`705`|`6`|NU|<br>Vedi omonimo campo della "Riga<br>1".|



26


SPECIFICHE TECNICHE PER LA TRASMISSIONE TELEMATICA DEI MODELLI F24 DA
PARTE DEGLI INTERMEDIARI

|RECORD DI TIPO "V": Dati contabili F24 (modello con Sezione ACCISE) ****|Col2|Col3|Col4|Col5|Col6|
|---|---|---|---|---|---|
|**CAMPO**<br>|**DESCRIZIONE**<br>|**POSIZIONE **|**CONFIGURAZIONE**<br>|**CONFIGURAZIONE**<br>|**CONTROLLI BLOCCANTI**<br>|
|81<br>|Importo a debito<br>|`711`|`15`|NU<br>|Vedi omonimo campo della "Riga<br>1".<br>|
|82|Importo a credito|`726`|`15`|NU|<br>Vedi omonimo campo della "Riga<br>1".|
|<br>**Totali Sezione INPS**<br> <br> <br> <br>|<br>**Totali Sezione INPS**<br> <br> <br> <br>|<br>**Totali Sezione INPS**<br> <br> <br> <br>|<br>**Totali Sezione INPS**<br> <br> <br> <br>|<br>**Totali Sezione INPS**<br> <br> <br> <br>|<br>**Totali Sezione INPS**<br> <br> <br> <br>|
|83<br>|Totale a debito<br>|`741`|`15`|NU<br>|Deve corrispondere alla somma<br>dei campi "Importo a debito" della<br>presente sezione<br>|
|84<br>|Totale a credito<br>|`756`|`15`|NU<br>|<br>Deve corrispondere alla somma<br>dei campi "Importo a credito" della<br>presente sezione<br>|
|85<br>|Segno saldo<br>|`771`|`1`|AN<br>|<br>Può assumere i seguenti valori:<br>" " (spazio) se la sezione non è<br>utilizzata;<br>"N" se il totale credito è superiore<br>al totale debito;<br>"P" se il totale debito è superiore o<br>uguale al totale credito.<br>|
|86|Saldo debito - credito|`772`|`15`|NU|<br>congruente con la differenza, in<br>valore assoluto, del debito meno il<br>credito|
|<br>**Sezione Regioni**|<br>**Sezione Regioni**|<br>**Sezione Regioni**|<br>**Sezione Regioni**|<br>**Sezione Regioni**|<br>**Sezione Regioni**|
|**CAMPO**|**DESCRIZIONE**|**POSIZIONE **|**CONFIGURAZIONE**|**CONFIGURAZIONE**|**CONTROLLI BLOCCANTI**|
|**Riga 1**<br> <br> <br> <br>|**Riga 1**<br> <br> <br> <br>|**Riga 1**<br> <br> <br> <br>|**Riga 1**<br> <br> <br> <br>|**Riga 1**<br> <br> <br> <br>|**Riga 1**<br> <br> <br> <br>|
|87<br>|Codice regione<br>|`787`|`2`|NU<br>|Vedi tabella T0 Codici delle<br>Regione e delle Province<br>Autonome<br>|
|88<br>|Codice tributo<br>|`789`|`4`|AN<br>|<br>Vedi tabella Tributi Regionali validi<br>alla data di versamento (CAMPO<br>213)<br>|
|89<br>|Rateazione<br>|`793`|`4`|AN<br>|<br>Nel formato previsto per il tributo<br>indicato<br>|
|90<br>|Anno riferimento<br>|`797`|`4`|NU<br>|<br>Se è richiesta indicazione<br>dell'anno il formato è AAAA,<br>altrimenti vale 0000<br>|
|91<br>|Importo a debito<br>|`801`|`15`|NU<br>|<br>Se ammesso, congruentemente<br>con il formalismo previsto per il<br>tributo indicato, è obbligatorio in<br>alternativa all'importo a credito<br>|
|92|Importo a credito|`816`|`15`|NU|<br>Se ammesso, congruentemente<br>con il formalismo previsto per il<br>tributo indicato, è obbligatorio in<br>alternativa all'importo a debito|
|<br>**Riga 2**<br> <br> <br> <br>|<br>**Riga 2**<br> <br> <br> <br>|<br>**Riga 2**<br> <br> <br> <br>|<br>**Riga 2**<br> <br> <br> <br>|<br>**Riga 2**<br> <br> <br> <br>|<br>**Riga 2**<br> <br> <br> <br>|
|93<br>|Codice regione 2°<br>|`831`|`2`|NU<br>|Vedi omonimo campo della "Riga<br>1".<br>|
|94<br>|Codice tributo<br>|`833`|`4`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|95<br>|Rateazione<br>|`837`|`4`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|96<br>|Anno riferimento<br>|`841`|`4`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|97<br>|Importo a debito<br>|`845`|`15`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|98|Importo a credito|`860`|`15`|NU|<br>Vedi omonimo campo della "Riga<br>1".|



27


SPECIFICHE TECNICHE PER LA TRASMISSIONE TELEMATICA DEI MODELLI F24 DA
PARTE DEGLI INTERMEDIARI

|RECORD DI TIPO "V": Dati contabili F24 (modello con Sezione ACCISE) ****|Col2|Col3|Col4|Col5|Col6|
|---|---|---|---|---|---|
|**CAMPO**|**DESCRIZIONE**|**POSIZIONE **|**CONFIGURAZIONE**|**CONFIGURAZIONE**|**CONTROLLI BLOCCANTI**|
|**Riga 3**<br> <br> <br> <br>|**Riga 3**<br> <br> <br> <br>|**Riga 3**<br> <br> <br> <br>|**Riga 3**<br> <br> <br> <br>|**Riga 3**<br> <br> <br> <br>|**Riga 3**<br> <br> <br> <br>|
|99<br>|Codice regione 3°<br>|`875`|`2`|NU<br>|Vedi omonimo campo della "Riga<br>1".<br>|
|100<br>|Codice tributo<br>|`877`|`4`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|101<br>|Rateazione<br>|`881`|`4`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|102<br>|Anno riferimento<br>|`885`|`4`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|103<br>|Importo a debito<br>|`889`|`15`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|104|Importo a credito|`904`|`15`|NU|<br>Vedi omonimo campo della "Riga<br>1".|
|<br>**Riga 4**<br> <br> <br> <br>|<br>**Riga 4**<br> <br> <br> <br>|<br>**Riga 4**<br> <br> <br> <br>|<br>**Riga 4**<br> <br> <br> <br>|<br>**Riga 4**<br> <br> <br> <br>|<br>**Riga 4**<br> <br> <br> <br>|
|105<br>|Codice regione 4°<br>|`919`|`2`|NU<br>|Vedi omonimo campo della "Riga<br>1".<br>|
|106<br>|Codice tributo<br>|`921`|`4`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|107<br>|Rateazione<br>|`925`|`4`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|108<br>|Anno riferimento<br>|`929`|`4`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|109<br>|Importo a debito<br>|`933`|`15`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|110|Importo a credito|`948`|`15`|NU|<br>Vedi omonimo campo della "Riga<br>1".|
|<br>**Totali Sezione Regioni**<br> <br> <br> <br>|<br>**Totali Sezione Regioni**<br> <br> <br> <br>|<br>**Totali Sezione Regioni**<br> <br> <br> <br>|<br>**Totali Sezione Regioni**<br> <br> <br> <br>|<br>**Totali Sezione Regioni**<br> <br> <br> <br>|<br>**Totali Sezione Regioni**<br> <br> <br> <br>|
|111<br>|Totale a debito<br>|`963`|`15`|NU<br>|Deve corrispondere alla somma<br>dei campi "Importo a debito" della<br>presente sezione<br>|
|112<br>|Totale a credito<br>|`978`|`15`|NU<br>|<br>Deve corrispondere alla somma<br>dei campi "Importo a credito" della<br>presente sezione<br>|
|113<br>|Segno saldo<br>|`993`|`1`|AN<br>|<br>Può assumere i seguenti valori:<br>" " (spazio) se la sezione non è<br>utilizzata;<br>"N" se il totale credito è superiore<br>al totale debito;<br>"P" se il totale debito è superiore o<br>uguale al totale credito.<br>|
|114|Saldo debito - credito|`994`|`15`|NU|<br>congruente con la differenza, in<br>valore assoluto, del debito meno il<br>credito|
|<br>**Sezione ICI ed Altri Tributi Locali**|<br>**Sezione ICI ed Altri Tributi Locali**|<br>**Sezione ICI ed Altri Tributi Locali**|<br>**Sezione ICI ed Altri Tributi Locali**|<br>**Sezione ICI ed Altri Tributi Locali**|<br>**Sezione ICI ed Altri Tributi Locali**|
|**CAMPO**|<br>**DESCRIZIONE**|<br>**POSIZIONE **|<br> **CONFIGURAZIONE**|<br> **CONFIGURAZIONE**|<br>**CONTROLLI BLOCCANTI**|
|**Riga 1**<br> <br> <br> <br>|**Riga 1**<br> <br> <br> <br>|**Riga 1**<br> <br> <br> <br>|**Riga 1**<br> <br> <br> <br>|**Riga 1**<br> <br> <br> <br>|**Riga 1**<br> <br> <br> <br>|
|115<br>|Codice ente/prov/Comune<br>|`1009`|`4`|AN<br>|Vedi tabella Codici Enti Locali,<br>Sigle Provincia o Codici catastali<br>del Comune in relazione al Codice<br>Tributo indicato (CAMPO 122)<br>|
|116<br>|Flag Ravvedimento Operoso<br>|`1013`|`1`|NU<br>|<br>(solo per tributi ICI) vale 1 se SI<br>|
|117<br>|Flag Immobili Variati<br>|`1014`|`1`|NU<br>|(solo per tributi ICI) vale 1 se SI<br>|
|118<br>|Flag Acconto<br>|`1015`|`1`|NU<br>|(solo per tributi ICI) vale 1 se SI<br>|
|119|Flag Saldo|`1016`|`1`|NU|(solo per tributi ICI) vale 1 se SI|



28


SPECIFICHE TECNICHE PER LA TRASMISSIONE TELEMATICA DEI MODELLI F24 DA
PARTE DEGLI INTERMEDIARI

|RECORD DI TIPO "V": Dati contabili F24 (modello con Sezione ACCISE) ****|Col2|Col3|Col4|Col5|Col6|
|---|---|---|---|---|---|
|**CAMPO**<br>|**DESCRIZIONE**<br>|**POSIZIONE **|**CONFIGURAZIONE**<br>|**CONFIGURAZIONE**<br>|**CONTROLLI BLOCCANTI**<br>|
|120<br>|Numero Immobili<br>|`1017`|`3`|NU<br>|(solo per tributi ICI) se richiesto è<br>obbligatorio<br>|
|121<br>|Detrazione abitazione<br>principale ***<br>|`1020`|`15`|NU<br>|<br>Congruente al formalismo previsto<br>per il tributo indicato, se richiesto è<br>obbligatorio. Esso è indicabile su<br>di una sola riga all'interno della<br>sezione Enti Locali.<br>|
|122<br>|Codice tributo<br>|`1035`|`4`|AN<br>|<br>Vedi tabella Tributi per Enti Locali<br>|
|123<br>|Rateazione<br>|`1039`|`4`|AN<br>|Congruente con il formalismo<br>relativo al codice tributo indicato<br>|
|124<br>|Anno riferimento<br>|`1043`|`4`|NU<br>|<br>Se è richiesta indicazione<br>dell'anno il formato è AAAA,<br>altrimenti vale 0000<br>|
|125<br>|Importo a debito<br>|`1047`|`15`|NU<br>|<br>Se ammesso, congruentemente al<br>formalismo previsto per il tributo<br>indicato, è obbligatorio in<br>alternativa all'importo a credito<br>|
|126|Importo a credito|`1062`|`15`|NU|<br>Se ammesso, congruentemente al<br>formalismo previsto per il tributo<br>indicato, è obbligatorio in<br>alternativa all'importo a debito|
|<br>**Riga 2**<br> <br> <br> <br>|<br>**Riga 2**<br> <br> <br> <br>|<br>**Riga 2**<br> <br> <br> <br>|<br>**Riga 2**<br> <br> <br> <br>|<br>**Riga 2**<br> <br> <br> <br>|<br>**Riga 2**<br> <br> <br> <br>|
|127<br>|Codice ente/prov/Comune<br>|`1077`|`4`|AN<br>|Vedi omonimo campo della "Riga<br>1".<br>|
|128<br>|Flag Ravvedimento Operoso<br>|`1081`|`1`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|129<br>|Flag Immobili Variati<br>|`1082`|`1`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|130<br>|Flag Acconto<br>|`1083`|`1`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|131<br>|Flag Saldo<br>|`1084`|`1`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|132<br>|Numero Immobili<br>|`1085`|`3`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|133<br>|Detrazione abitazione<br>principale ***<br>|`1088`|`15`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|134<br>|<br>Codice tributo<br>|`1103`|`4`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|135<br>|Rateazione<br>|`1107`|`4`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|136<br>|Anno riferimento<br>|`1111`|`4`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|137<br>|Importo a debito<br>|`1115`|`15`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|138|Importo a credito|`1130`|`15`|NU|<br>Vedi omonimo campo della "Riga<br>1".|
|<br>**Riga 3**<br> <br> <br> <br>|<br>**Riga 3**<br> <br> <br> <br>|<br>**Riga 3**<br> <br> <br> <br>|<br>**Riga 3**<br> <br> <br> <br>|<br>**Riga 3**<br> <br> <br> <br>|<br>**Riga 3**<br> <br> <br> <br>|
|139<br>|Codice ente/prov/Comune<br>|`1145`|`4`|AN<br>|Vedi omonimo campo della "Riga<br>1".<br>|
|140<br>|Flag Ravvedimento Operoso<br>|`1149`|`1`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|141<br>|Flag Immobili Variati<br>|`1150`|`1`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|142<br>|Flag Acconto<br>|`1151`|`1`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|143|Flag Saldo|`1152`|`1`|NU|<br>Vedi omonimo campo della "Riga<br>1".|



29


SPECIFICHE TECNICHE PER LA TRASMISSIONE TELEMATICA DEI MODELLI F24 DA
PARTE DEGLI INTERMEDIARI

|RECORD DI TIPO "V": Dati contabili F24 (modello con Sezione ACCISE) ****|Col2|Col3|Col4|Col5|Col6|
|---|---|---|---|---|---|
|**CAMPO**<br>|**DESCRIZIONE**<br>|**POSIZIONE **|**CONFIGURAZIONE**<br>|**CONFIGURAZIONE**<br>|**CONTROLLI BLOCCANTI**<br>|
|144<br>|Numero Immobili<br>|`1153`|`3`|NU<br>|Vedi omonimo campo della "Riga<br>1".<br>|
|145<br>|Detrazione abitazione<br>principale ***<br>|`1156`|`15`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|146<br>|<br>Codice tributo<br>|`1171`|`4`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|147<br>|Rateazione<br>|`1175`|`4`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|148<br>|Anno riferimento<br>|`1179`|`4`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|149<br>|Importo a debito<br>|`1183`|`15`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|150|Importo a credito|`1198`|`15`|NU|<br>Vedi omonimo campo della "Riga<br>1".|
|<br>**Riga 4**<br> <br> <br> <br>|<br>**Riga 4**<br> <br> <br> <br>|<br>**Riga 4**<br> <br> <br> <br>|<br>**Riga 4**<br> <br> <br> <br>|<br>**Riga 4**<br> <br> <br> <br>|<br>**Riga 4**<br> <br> <br> <br>|
|151<br>|Codice ente/prov/Comune<br>|`1213`|`4`|AN<br>|Vedi omonimo campo della "Riga<br>1".<br>|
|152<br>|Flag Ravvedimento Operoso<br>|`1217`|`1`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|153<br>|Flag Immobili Variati<br>|`1218`|`1`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|154<br>|Flag Acconto<br>|`1219`|`1`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|155<br>|Flag Saldo<br>|`1220`|`1`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|156<br>|Numero Immobili<br>|`1221`|`3`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|157<br>|Detrazione abitazione<br>principale ***<br>|`1224`|`15`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|158<br>|<br>Codice tributo<br>|`1239`|`4`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|159<br>|Rateazione<br>|`1243`|`4`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|160<br>|Anno riferimento<br>|`1247`|`4`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|161<br>|Importo a debito<br>|`1251`|`15`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|162|Importo a credito|`1266`|`15`|NU|<br>Vedi omonimo campo della "Riga<br>1".|
|<br>**Totali Sezione ICI ed Altri Tributi Locali**<br> <br> <br> <br>|<br>**Totali Sezione ICI ed Altri Tributi Locali**<br> <br> <br> <br>|<br>**Totali Sezione ICI ed Altri Tributi Locali**<br> <br> <br> <br>|<br>**Totali Sezione ICI ed Altri Tributi Locali**<br> <br> <br> <br>|<br>**Totali Sezione ICI ed Altri Tributi Locali**<br> <br> <br> <br>|<br>**Totali Sezione ICI ed Altri Tributi Locali**<br> <br> <br> <br>|
|163<br>|Totale a debito<br>|`1281`|`15`|NU<br>|Deve corrispondere alla somma<br>dei campi "Importo a debito" della<br>presente sezione<br>|
|164<br>|Totale a credito<br>|`1296`|`15`|NU<br>|<br>Deve corrispondere alla somma<br>dei campi "Importo a credito" della<br>presente sezione<br>|
|165<br>|Segno saldo<br>|`1311`|`1`|AN<br>|<br>Può assumere i seguenti valori:<br>" " (spazio) se la sezione non è<br>utilizzata;<br>"N" se il totale credito è superiore<br>al totale debito;<br>"P" se il totale debito è superiore o<br>uguale al totale credito.<br>|
|166<br>|Saldo debito - credito<br>|`1312`<br>|`15`<br>|NU<br>|<br>congruente con la differenza, in<br>valore assoluto, del debito meno il<br>credito<br>|
|<br>Dalla posizione 1327 alla posizione 1792 il tracciato assume una struttura diversa a seconda del tipo|<br>Dalla posizione 1327 alla posizione 1792 il tracciato assume una struttura diversa a seconda del tipo|<br>Dalla posizione 1327 alla posizione 1792 il tracciato assume una struttura diversa a seconda del tipo|<br>Dalla posizione 1327 alla posizione 1792 il tracciato assume una struttura diversa a seconda del tipo|<br>Dalla posizione 1327 alla posizione 1792 il tracciato assume una struttura diversa a seconda del tipo|<br>Dalla posizione 1327 alla posizione 1792 il tracciato assume una struttura diversa a seconda del tipo|



30


SPECIFICHE TECNICHE PER LA TRASMISSIONE TELEMATICA DEI MODELLI F24 DA
PARTE DEGLI INTERMEDIARI

|RECORD DI TIPO "V": Dati contabili F24 (modello con Sezione ACCISE) ****|Col2|Col3|Col4|Col5|Col6|
|---|---|---|---|---|---|
|**CAMPO**<br>|**DESCRIZIONE**<br>|**POSIZIONE **|**CONFIGURAZIONE**|**CONFIGURAZIONE**|**CONTROLLI BLOCCANTI**|
|modello:<br>- in caso di modello ICI (Tipo 3), sono presenti le sezioni INAIL ed Altri Enti;<br>- in caso di modello ACCISE (Tipo 4) è presente la sezione ACCISE.|modello:<br>- in caso di modello ICI (Tipo 3), sono presenti le sezioni INAIL ed Altri Enti;<br>- in caso di modello ACCISE (Tipo 4) è presente la sezione ACCISE.|modello:<br>- in caso di modello ICI (Tipo 3), sono presenti le sezioni INAIL ed Altri Enti;<br>- in caso di modello ACCISE (Tipo 4) è presente la sezione ACCISE.|modello:<br>- in caso di modello ICI (Tipo 3), sono presenti le sezioni INAIL ed Altri Enti;<br>- in caso di modello ACCISE (Tipo 4) è presente la sezione ACCISE.|modello:<br>- in caso di modello ICI (Tipo 3), sono presenti le sezioni INAIL ed Altri Enti;<br>- in caso di modello ACCISE (Tipo 4) è presente la sezione ACCISE.|modello:<br>- in caso di modello ICI (Tipo 3), sono presenti le sezioni INAIL ed Altri Enti;<br>- in caso di modello ACCISE (Tipo 4) è presente la sezione ACCISE.|
|<br>**Sezione ACCISE ed altri versamenti non ammessi in compensazione**|<br>**Sezione ACCISE ed altri versamenti non ammessi in compensazione**|<br>**Sezione ACCISE ed altri versamenti non ammessi in compensazione**|<br>**Sezione ACCISE ed altri versamenti non ammessi in compensazione**|<br>**Sezione ACCISE ed altri versamenti non ammessi in compensazione**|<br>**Sezione ACCISE ed altri versamenti non ammessi in compensazione**|
|<br>**Riga 1**<br> <br> <br> <br>|<br>**Riga 1**<br> <br> <br> <br>|<br>**Riga 1**<br> <br> <br> <br>|<br>**Riga 1**<br> <br> <br> <br>|<br>**Riga 1**<br> <br> <br> <br>|<br>**Riga 1**<br> <br> <br> <br>|
|167<br>|Codice Ente<br>|`1327`|`2`|AN<br>|Può assumere uno dei valori<br>previsti per il campo omonimo<br>della "Tabella codici tributo -<br>Accise/Monopoli altri versamenti<br>non ammessi in compensazione",<br>pubblicata sul sito internet<br>dell'Agenzia delle Entrate.<br>|
|168<br>|Sigla Provincia<br>|`1329`|`2`|AN<br>|<br>Se ammessa, congruentemente al<br>formalismo previsto per il Codice<br>Tributo indicato, dovrà<br>corrispondere alla sigla di una<br>provincia valida. (vedi Tabella<br>delle Province Italiane).<br>|
|169<br>|Codice Tributo<br>|`1331`|`4`|AN<br>|<br>Obbligatorio, dovrà corrispondere<br>ad uno dei tributi previsti per il<br>Codice Ente indicato. (vedi tabella<br>Tributi Sezione ACCISE in<br>relazione all'ente indicato).<br>|
|170<br>|Codice Identificativo<br>|`1335`|`14`|AN<br>|<br>Se richiesto dal Codice Tributo<br>indicato, è obbligatorio e deve<br>essere indicato nel formato<br>specifico per il tributo stesso.<br>|
|171<br>|Periodo di Riferimento<br>|`1349`|`6`|NU<br>|<br>Se richiesto dal Codice Tributo<br>indicato, è obbligatorio e deve<br>essere indicato nel formato<br>specifico 00AAAA oppure<br>MMAAAA in funzione del<br>formalismo previsto dal tributo<br>stesso.<br>|
|172|Importo a Debito|`1355`|`15`|NU|<br>Obbligatorio|
|**Riga 2**<br> <br> <br> <br>|**Riga 2**<br> <br> <br> <br>|**Riga 2**<br> <br> <br> <br>|**Riga 2**<br> <br> <br> <br>|**Riga 2**<br> <br> <br> <br>|**Riga 2**<br> <br> <br> <br>|
|173<br>|Codice Ente<br>|`1370`|`2`|AN<br>|Vedi omonimo campo della "Riga<br>1".<br>|
|174<br>|Sigla Provincia<br>|`1372`|`2`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|175<br>|Codice Tributo<br>|`1374`|`4`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|176<br>|Codice Identificativo<br>|`1378`|`14`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|177<br>|Periodo di Riferimento<br>|`1392`|`6`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|178|Importo a Debito|`1398`|`15`|NU|<br>Vedi omonimo campo della "Riga<br>1".|
|<br>**Riga 3**<br> <br> <br> <br>|<br>**Riga 3**<br> <br> <br> <br>|<br>**Riga 3**<br> <br> <br> <br>|<br>**Riga 3**<br> <br> <br> <br>|<br>**Riga 3**<br> <br> <br> <br>|<br>**Riga 3**<br> <br> <br> <br>|
|179<br>|Codice Ente<br>|`1413`|`2`|AN<br>|Vedi omonimo campo della "Riga<br>1".<br>|
|180<br>|Sigla Provincia<br>|`1415`|`2`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|181<br>|Codice Tributo<br>|`1417`|`4`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|182|Codice Identificativo|`1421`|`14`|AN|<br>Vedi omonimo campo della "Riga<br>1".|



31


SPECIFICHE TECNICHE PER LA TRASMISSIONE TELEMATICA DEI MODELLI F24 DA
PARTE DEGLI INTERMEDIARI

|RECORD DI TIPO "V": Dati contabili F24 (modello con Sezione ACCISE) ****|Col2|Col3|Col4|Col5|Col6|
|---|---|---|---|---|---|
|**CAMPO**<br>|**DESCRIZIONE**<br>|**POSIZIONE **|**CONFIGURAZIONE**<br>|**CONFIGURAZIONE**<br>|**CONTROLLI BLOCCANTI**<br>|
|183<br>|Periodo di Riferimento<br>|`1435`|`6`|NU<br>|Vedi omonimo campo della "Riga<br>1".<br>|
|184|Importo a Debito|`1441`|`15`|NU|<br>Vedi omonimo campo della "Riga<br>1".|
|<br>**Riga 4**<br> <br> <br> <br>|<br>**Riga 4**<br> <br> <br> <br>|<br>**Riga 4**<br> <br> <br> <br>|<br>**Riga 4**<br> <br> <br> <br>|<br>**Riga 4**<br> <br> <br> <br>|<br>**Riga 4**<br> <br> <br> <br>|
|185<br>|Codice Ente<br>|`1456`|`2`|AN<br>|Vedi omonimo campo della "Riga<br>1".<br>|
|186<br>|Sigla Provincia<br>|`1458`|`2`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|187<br>|Codice Tributo<br>|`1460`|`4`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|188<br>|Codice Identificativo<br>|`1464`|`14`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|189<br>|Periodo di Riferimento<br>|`1478`|`6`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|190|Importo a Debito|`1484`|`15`|NU|<br>Vedi omonimo campo della "Riga<br>1".|
|<br>**Riga 5**<br> <br> <br> <br>|<br>**Riga 5**<br> <br> <br> <br>|<br>**Riga 5**<br> <br> <br> <br>|<br>**Riga 5**<br> <br> <br> <br>|<br>**Riga 5**<br> <br> <br> <br>|<br>**Riga 5**<br> <br> <br> <br>|
|191<br>|Codice Ente<br>|`1499`|`2`|AN<br>|Vedi omonimo campo della "Riga<br>1".<br>|
|192<br>|Sigla Provincia<br>|`1501`|`2`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|193<br>|Codice Tributo<br>|`1503`|`4`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|194<br>|Codice Identificativo<br>|`1507`|`14`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|195<br>|Periodo di Riferimento<br>|`1521`|`6`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|196|Importo a Debito|`1527`|`15`|NU|<br>Vedi omonimo campo della "Riga<br>1".|
|<br>**Riga 6**<br> <br> <br> <br>|<br>**Riga 6**<br> <br> <br> <br>|<br>**Riga 6**<br> <br> <br> <br>|<br>**Riga 6**<br> <br> <br> <br>|<br>**Riga 6**<br> <br> <br> <br>|<br>**Riga 6**<br> <br> <br> <br>|
|197<br>|Codice Ente<br>|`1542`|`2`|AN<br>|Vedi omonimo campo della "Riga<br>1".<br>|
|198<br>|Sigla Provincia<br>|`1544`|`2`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|199<br>|Codice Tributo<br>|`1546`|`4`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|200<br>|Codice Identificativo<br>|`1550`|`14`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|201<br>|Periodo di Riferimento<br>|`1564`|`6`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|202|Importo a Debito|`1570`|`15`|NU|<br>Vedi omonimo campo della "Riga<br>1".|
|<br>**Riga 7**<br> <br> <br> <br>|<br>**Riga 7**<br> <br> <br> <br>|<br>**Riga 7**<br> <br> <br> <br>|<br>**Riga 7**<br> <br> <br> <br>|<br>**Riga 7**<br> <br> <br> <br>|<br>**Riga 7**<br> <br> <br> <br>|
|203<br>|Codice Ente<br>|`1585`|`2`|AN<br>|Vedi omonimo campo della "Riga<br>1".<br>|
|204<br>|Sigla Provincia<br>|`1587`|`2`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|205<br>|Codice Tributo<br>|`1589`|`4`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|206<br>|Codice Identificativo<br>|`1593`|`14`|AN<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|207<br>|Periodo di Riferimento<br>|`1607`|`6`|NU<br>|<br>Vedi omonimo campo della "Riga<br>1".<br>|
|208|Importo a Debito|`1613`|`15`|NU|<br>Vedi omonimo campo della "Riga<br>1".|



32


SPECIFICHE TECNICHE PER LA TRASMISSIONE TELEMATICA DEI MODELLI F24 DA
PARTE DEGLI INTERMEDIARI

|RECORD DI TIPO "V": Dati contabili F24 (modello con Sezione ACCISE) ****|Col2|Col3|Col4|Col5|Col6|
|---|---|---|---|---|---|
|**CAMPO**|**DESCRIZIONE**|**POSIZIONE **|**CONFIGURAZIONE**|**CONFIGURAZIONE**|**CONTROLLI BLOCCANTI**|
|**Totali Sezione ACCISE**<br> <br> <br> <br>|**Totali Sezione ACCISE**<br> <br> <br> <br>|**Totali Sezione ACCISE**<br> <br> <br> <br>|**Totali Sezione ACCISE**<br> <br> <br> <br>|**Totali Sezione ACCISE**<br> <br> <br> <br>|**Totali Sezione ACCISE**<br> <br> <br> <br>|
|209<br>|Totale a debito<br>|`1628`|`15`|NU<br>|deve corrispondere alla domma di<br>campi "Importo a Debito" della<br>presente sezione<br>|
|210<br>|Filler<br>|`1643`|`15`|NU<br>|<br>Vale sempre ZERO<br>|
|211<br>|Segno saldo<br>|`1658`|`1`|AN<br>|Nel caso in cui la sezione non è<br>utilizzata dovrà assumere il valore<br>" " (spazio),<br>altrimenti dovrà assumere il valore<br>"P".<br>|
|212|Saldo debito|`1659`|`15`|NU|<br>Assume sempre il valore indicato<br>nel campo "Totale a Debito"|
|<br>**Spazio non utilizzato**<br> <br> <br> <br>|<br>**Spazio non utilizzato**<br> <br> <br> <br>|<br>**Spazio non utilizzato**<br> <br> <br> <br>|<br>**Spazio non utilizzato**<br> <br> <br> <br>|<br>**Spazio non utilizzato**<br> <br> <br> <br>|<br>**Spazio non utilizzato**<br> <br> <br> <br>|
|213|Filler|<br>`1674`|<br>`119`|<br>AN|Vale sempre SPAZI|
|** Saldo Finale**<br> <br> <br> <br>|** Saldo Finale**<br> <br> <br> <br>|** Saldo Finale**<br> <br> <br> <br>|** Saldo Finale**<br> <br> <br> <br>|** Saldo Finale**<br> <br> <br> <br>|** Saldo Finale**<br> <br> <br> <br>|
|214|Saldo finale modello F24|<br>`1793`|<br>`15`|NU|sempre MAGGIORE o UGUALE A<br>ZERO, congruente con gli importi<br>sopra indicati|
|<br>**Estremi del versamento**<br> <br> <br> <br>|<br>**Estremi del versamento**<br> <br> <br> <br>|<br>**Estremi del versamento**<br> <br> <br> <br>|<br>**Estremi del versamento**<br> <br> <br> <br>|<br>**Estremi del versamento**<br> <br> <br> <br>|<br>**Estremi del versamento**<br> <br> <br> <br>|
|215|<br>Data di versamento|<br>`1808`|<br>`8`|<br>NU|Obbligatorio nel formato<br>GGMMAAAA e congruente con<br>quanto indicato sul record M|
|<br>**Spazio non utilizzato**<br> <br> <br> <br>|<br>**Spazio non utilizzato**<br> <br> <br> <br>|<br>**Spazio non utilizzato**<br> <br> <br> <br>|<br>**Spazio non utilizzato**<br> <br> <br> <br>|<br>**Spazio non utilizzato**<br> <br> <br> <br>|<br>**Spazio non utilizzato**<br> <br> <br> <br>|
|216|Filler|<br>`1816`|<br>`82`|<br>AN|impostare a spazi|
|**Ultimi tre caratteri di controllo**<br> <br> <br> <br>|**Ultimi tre caratteri di controllo**<br> <br> <br> <br>|**Ultimi tre caratteri di controllo**<br> <br> <br> <br>|**Ultimi tre caratteri di controllo**<br> <br> <br> <br>|**Ultimi tre caratteri di controllo**<br> <br> <br> <br>|**Ultimi tre caratteri di controllo**<br> <br> <br> <br>|
|217<br>|<br>Filler<br>|<br>`1898`|<br>`1`|<br>AN<br>|<br>Vale sempre "A"<br>|
|218|Filler|`1899`|`2`|AN|Impostare i valori esadecimali '0D'<br>e '0A'<br>(caratteri ASCII 'CR' e 'LF').|



33


SPECIFICHE TECNICHE PER LA TRASMISSIONE TELEMATICA DEI MODELLI F24 DA
PARTE DEGLI INTERMEDIARI















|RECORD DI TIPO "V": Dati contabili F24 (pagamenti con Elementi Identificativi) ****|Col2|Col3|Col4|Col5|Col6|
|---|---|---|---|---|---|
|**CAMPO**<br>|**DESCRIZIONE**<br>|**POSIZIONE **|**CONFIGURAZIONE**<br>|**CONFIGURAZIONE**<br>|**CONTROLLI BLOCCANTI**<br>|
|1 <br>|Tipo record<br>|`1 `|`1`|AN<br>|Vale sempre "V"<br>|
|2 <br>|Codice fiscale<br>contribuente**<br>|`2 `|`16`|AN<br>|Obbligatorio, formalmente corretto e<br>congruente con il valore indicato sul<br>record M che lo precede<br>|
|3 <br>|Progressivo modulo<br>|`18`|`8`|NU<br>|<br>Progressivo invio all'interno del flusso,<br>congruente con il valore indicato sul<br>record M che lo precede<br>|
|4 <br>|Spazio a disposizione<br>dell'utente<br>|`26`|`3`|AN<br>|<br> <br>|
|5 <br>|<br>Filler<br>|`29`|`25`|AN<br>|impostare a spazi<br>|
|6 <br>|Spazio a disposizione<br>dell'utente per<br>l'identificazione del<br>modello F24<br>|`54`|`20`|AN<br>|<br>|
|7|<br>Filler|`74`|`16`|AN|impostare a spazi|
|**Identificazione modello**<br> <br> <br> <br>|**Identificazione modello**<br> <br> <br> <br>|**Identificazione modello**<br> <br> <br> <br>|**Identificazione modello**<br> <br> <br> <br>|**Identificazione modello**<br> <br> <br> <br>|**Identificazione modello**<br> <br> <br> <br>|
|8|TIPO MODELLO|<br>`90`|<br>`1`|<br>AN|<br> Vale sempre '8' (modello con Elementi<br>Identificativi)|
|<br>**Sezione Erario**|<br>**Sezione Erario**|<br>**Sezione Erario**|<br>**Sezione Erario**|<br>**Sezione Erario**|<br>**Sezione Erario**|
|**CAMPO**<br>|**DESCRIZIONE**<br>|**POSIZIONE **|**CONFIGURAZIONE**<br>|**CONFIGURAZIONE**<br>|**CONTROLLI BLOCCANTI**<br>|
|9 <br>|Codice ufficio<br>finanziario<br>|`91`|`3`|AN<br>|Obbligatorio nel caso in cui si utilizzi<br>almeno un tributo che lo richieda, in tal<br>caso verrà utilizzato in modo omogeneo<br>ed esclusivamente per il trattamento di<br>tali tributi. Se presente deve essere un<br>codice Ufficio Valido (vedi tabella Codici<br>degli Uffici Finanziari).<br>|
|10|Codice atto|`94`|`11`|NU|<br>Obbligatorio nel caso in cui si utilizzi<br>almeno un tributo che lo richieda, in tal<br>caso verrà utilizzato in modo omogeneo<br>ed esclusivamente per il trattamento di<br>tali tributi. Se presente deve essere<br>formalmente corretto.|
|<br>**Riga 1**<br> <br> <br> <br>|<br>**Riga 1**<br> <br> <br> <br>|<br>**Riga 1**<br> <br> <br> <br>|<br>**Riga 1**<br> <br> <br> <br>|<br>**Riga 1**<br> <br> <br> <br>|<br>**Riga 1**<br> <br> <br> <br>|
|11<br>|Tipo<br>|`105`|`1`|AN<br>|Se la riga è utilizzata, è obbligatorio e<br>deve assumere uno dei valori presenti<br>all'interno della tabella "Tipi di<br>versamento con Elementi Identificativi"<br>pubblicata sul sito WEB dell'A.E.<br>|
|12<br>|Elementi Identificativi<br>|`106`|`17`|AN<br>|<br>Se la riga è utilizzata, è obbligatorio.<br>|
|13<br>|Codice Tributo<br>|`123`|`4`|AN<br>|Se la riga è utilizzata e obbligatorio e<br>deve assumere uno dei valori indicati<br>nella 'Tabella dei Codici Tributo<br>versamenti con Elementi Identificativi',<br>disponibile sul sito WEB dell'A.E.<br>|
|14<br>|Anno di Riferimento<br>|`127`|`4`|NU<br>|<br>Se la riga è utilizzata, indica l'anno<br>d'imposta al quale si riferisce il<br>versamento<br>|
|15|Importo a debito|`131`|`15`|NU|<br>Se la riga è utilizzata, deve essere<br>maggiore di ZERO.|
|<br>**Riga 2**<br> <br> <br> <br>|<br>**Riga 2**<br> <br> <br> <br>|<br>**Riga 2**<br> <br> <br> <br>|<br>**Riga 2**<br> <br> <br> <br>|<br>**Riga 2**<br> <br> <br> <br>|<br>**Riga 2**<br> <br> <br> <br>|
|16<br>|Tipo<br>|`146`|`1`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|17|Elementi Identificativi|`147`|`17`|AN|Vedi omonimo campo della "Riga 1".|


34


SPECIFICHE TECNICHE PER LA TRASMISSIONE TELEMATICA DEI MODELLI F24 DA
PARTE DEGLI INTERMEDIARI

|RECORD DI TIPO "V": Dati contabili F24 (pagamenti con Elementi Identificativi) ****|Col2|Col3|Col4|Col5|Col6|
|---|---|---|---|---|---|
|**CAMPO**<br>|**DESCRIZIONE**<br>|**POSIZIONE **|**CONFIGURAZIONE**<br>|**CONFIGURAZIONE**<br>|**CONTROLLI BLOCCANTI**<br>|
|18<br>|Codice Tributo<br>|`164`|`4`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|19<br>|Anno di Riferimento<br>|`168`|`4`|NU<br>|Vedi omonimo campo della "Riga 1".<br>|
|20|Importo a debito|`172`|`15`|NU|Vedi omonimo campo della "Riga 1".|
|**Riga 3**<br> <br> <br> <br>|**Riga 3**<br> <br> <br> <br>|**Riga 3**<br> <br> <br> <br>|**Riga 3**<br> <br> <br> <br>|**Riga 3**<br> <br> <br> <br>|**Riga 3**<br> <br> <br> <br>|
|21<br>|Tipo<br>|`187`|`1`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|22<br>|Elementi Identificativi<br>|`188`|`17`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|23<br>|Codice Tributo<br>|`205`|`4`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|24<br>|Anno di Riferimento<br>|`209`|`4`|NU<br>|Vedi omonimo campo della "Riga 1".<br>|
|25|Importo a debito|`213`|`15`|NU|Vedi omonimo campo della "Riga 1".|
|**Riga 4**<br> <br> <br> <br>|**Riga 4**<br> <br> <br> <br>|**Riga 4**<br> <br> <br> <br>|**Riga 4**<br> <br> <br> <br>|**Riga 4**<br> <br> <br> <br>|**Riga 4**<br> <br> <br> <br>|
|26<br>|Tipo<br>|`228`|`1`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|27<br>|Elementi Identificativi<br>|`229`|`17`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|28<br>|Codice Tributo<br>|`246`|`4`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|29<br>|Anno di Riferimento<br>|`250`|`4`|NU<br>|Vedi omonimo campo della "Riga 1".<br>|
|30|Importo a debito|`254`|`15`|NU|Vedi omonimo campo della "Riga 1".|
|**Riga 5**<br> <br> <br> <br>|**Riga 5**<br> <br> <br> <br>|**Riga 5**<br> <br> <br> <br>|**Riga 5**<br> <br> <br> <br>|**Riga 5**<br> <br> <br> <br>|**Riga 5**<br> <br> <br> <br>|
|31<br>|Tipo<br>|`269`|`1`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|32<br>|Elementi Identificativi<br>|`270`|`17`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|33<br>|Codice Tributo<br>|`287`|`4`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|34<br>|Anno di Riferimento<br>|`291`|`4`|NU<br>|Vedi omonimo campo della "Riga 1".<br>|
|35|Importo a debito|`295`|`15`|NU|Vedi omonimo campo della "Riga 1".|
|**Riga 6**<br> <br> <br> <br>|**Riga 6**<br> <br> <br> <br>|**Riga 6**<br> <br> <br> <br>|**Riga 6**<br> <br> <br> <br>|**Riga 6**<br> <br> <br> <br>|**Riga 6**<br> <br> <br> <br>|
|36<br>|Tipo<br>|`310`|`1`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|37<br>|Elementi Identificativi<br>|`311`|`17`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|38<br>|Codice Tributo<br>|`328`|`4`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|39<br>|Anno di Riferimento<br>|`332`|`4`|NU<br>|Vedi omonimo campo della "Riga 1".<br>|
|40|Importo a debito|`336`|`15`|NU|Vedi omonimo campo della "Riga 1".|
|**Riga 7**<br> <br> <br> <br>|**Riga 7**<br> <br> <br> <br>|**Riga 7**<br> <br> <br> <br>|**Riga 7**<br> <br> <br> <br>|**Riga 7**<br> <br> <br> <br>|**Riga 7**<br> <br> <br> <br>|
|41<br>|Tipo<br>|`351`|`1`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|42<br>|Elementi Identificativi<br>|`352`|`17`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|43<br>|Codice Tributo<br>|`369`|`4`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|44<br>|Anno di Riferimento<br>|`373`|`4`|NU<br>|Vedi omonimo campo della "Riga 1".<br>|
|45|Importo a debito|`377`|`15`|NU|Vedi omonimo campo della "Riga 1".|
|**Riga 8**<br> <br> <br> <br>|**Riga 8**<br> <br> <br> <br>|**Riga 8**<br> <br> <br> <br>|**Riga 8**<br> <br> <br> <br>|**Riga 8**<br> <br> <br> <br>|**Riga 8**<br> <br> <br> <br>|
|46<br>|Tipo<br>|`392`|`1`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|47<br>|Elementi Identificativi<br>|`393`|`17`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|48<br>|Codice Tributo<br>|`410`|`4`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|49<br>|Anno di Riferimento<br>|`414`|`4`|NU<br>|Vedi omonimo campo della "Riga 1".<br>|
|50|Importo a debito|`418`|`15`|NU|Vedi omonimo campo della "Riga 1".|
|**Riga 9**<br> <br> <br> <br>|**Riga 9**<br> <br> <br> <br>|**Riga 9**<br> <br> <br> <br>|**Riga 9**<br> <br> <br> <br>|**Riga 9**<br> <br> <br> <br>|**Riga 9**<br> <br> <br> <br>|
|51<br>|Tipo<br>|`433`|`1`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|52<br>|Elementi Identificativi<br>|`434`|`17`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|53<br>|Codice Tributo<br>|`451`|`4`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|54<br>|Anno di Riferimento<br>|`455`|`4`|NU<br>|Vedi omonimo campo della "Riga 1".<br>|
|55|Importo a debito|`459`|`15`|NU|Vedi omonimo campo della "Riga 1".|
|**Riga 10**<br> <br> <br> <br>|**Riga 10**<br> <br> <br> <br>|**Riga 10**<br> <br> <br> <br>|**Riga 10**<br> <br> <br> <br>|**Riga 10**<br> <br> <br> <br>|**Riga 10**<br> <br> <br> <br>|
|56<br>|Tipo<br>|`474`|`1`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|57|Elementi Identificativi|`475`|`17`|AN|Vedi omonimo campo della "Riga 1".|



35


SPECIFICHE TECNICHE PER LA TRASMISSIONE TELEMATICA DEI MODELLI F24 DA
PARTE DEGLI INTERMEDIARI

|RECORD DI TIPO "V": Dati contabili F24 (pagamenti con Elementi Identificativi) ****|Col2|Col3|Col4|Col5|Col6|
|---|---|---|---|---|---|
|**CAMPO**<br>|**DESCRIZIONE**<br>|**POSIZIONE **|**CONFIGURAZIONE**<br>|**CONFIGURAZIONE**<br>|**CONTROLLI BLOCCANTI**<br>|
|58<br>|Codice Tributo<br>|`492`|`4`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|59<br>|Anno di Riferimento<br>|`496`|`4`|NU<br>|Vedi omonimo campo della "Riga 1".<br>|
|60|Importo a debito|`500`|`15`|NU|Vedi omonimo campo della "Riga 1".|
|**Riga 11**<br> <br> <br> <br>|**Riga 11**<br> <br> <br> <br>|**Riga 11**<br> <br> <br> <br>|**Riga 11**<br> <br> <br> <br>|**Riga 11**<br> <br> <br> <br>|**Riga 11**<br> <br> <br> <br>|
|61<br>|Tipo<br>|`515`|`1`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|62<br>|Elementi Identificativi<br>|`516`|`17`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|63<br>|Codice Tributo<br>|`533`|`4`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|64<br>|Anno di Riferimento<br>|`537`|`4`|NU<br>|Vedi omonimo campo della "Riga 1".<br>|
|65|Importo a debito|`541`|`15`|NU|Vedi omonimo campo della "Riga 1".|
|**Riga 12**<br> <br> <br> <br>|**Riga 12**<br> <br> <br> <br>|**Riga 12**<br> <br> <br> <br>|**Riga 12**<br> <br> <br> <br>|**Riga 12**<br> <br> <br> <br>|**Riga 12**<br> <br> <br> <br>|
|66<br>|Tipo<br>|`556`|`1`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|67<br>|Elementi Identificativi<br>|`557`|`17`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|68<br>|Codice Tributo<br>|`574`|`4`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|69<br>|Anno di Riferimento<br>|`578`|`4`|NU<br>|Vedi omonimo campo della "Riga 1".<br>|
|70|Importo a debito|`582`|`15`|NU|Vedi omonimo campo della "Riga 1".|
|**Riga 13**<br> <br> <br> <br>|**Riga 13**<br> <br> <br> <br>|**Riga 13**<br> <br> <br> <br>|**Riga 13**<br> <br> <br> <br>|**Riga 13**<br> <br> <br> <br>|**Riga 13**<br> <br> <br> <br>|
|71<br>|Tipo<br>|`597`|`1`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|72<br>|Elementi Identificativi<br>|`598`|`17`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|73<br>|Codice Tributo<br>|`615`|`4`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|74<br>|Anno di Riferimento<br>|`619`|`4`|NU<br>|Vedi omonimo campo della "Riga 1".<br>|
|75|Importo a debito|`623`|`15`|NU|Vedi omonimo campo della "Riga 1".|
|**Riga 14**<br> <br> <br> <br>|**Riga 14**<br> <br> <br> <br>|**Riga 14**<br> <br> <br> <br>|**Riga 14**<br> <br> <br> <br>|**Riga 14**<br> <br> <br> <br>|**Riga 14**<br> <br> <br> <br>|
|76<br>|Tipo<br>|`638`|`1`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|77<br>|Elementi Identificativi<br>|`639`|`17`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|78<br>|Codice Tributo<br>|`656`|`4`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|79<br>|Anno di Riferimento<br>|`660`|`4`|NU<br>|Vedi omonimo campo della "Riga 1".<br>|
|80|Importo a debito|`664`|`15`|NU|Vedi omonimo campo della "Riga 1".|
|**Riga 15**<br> <br> <br> <br>|**Riga 15**<br> <br> <br> <br>|**Riga 15**<br> <br> <br> <br>|**Riga 15**<br> <br> <br> <br>|**Riga 15**<br> <br> <br> <br>|**Riga 15**<br> <br> <br> <br>|
|81<br>|Tipo<br>|`679`|`1`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|82<br>|Elementi Identificativi<br>|`680`|`17`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|83<br>|Codice Tributo<br>|`697`|`4`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|84<br>|Anno di Riferimento<br>|`701`|`4`|NU<br>|Vedi omonimo campo della "Riga 1".<br>|
|85|Importo a debito|`705`|`15`|NU|Vedi omonimo campo della "Riga 1".|
|**Riga 16**<br> <br> <br> <br>|**Riga 16**<br> <br> <br> <br>|**Riga 16**<br> <br> <br> <br>|**Riga 16**<br> <br> <br> <br>|**Riga 16**<br> <br> <br> <br>|**Riga 16**<br> <br> <br> <br>|
|86<br>|Tipo<br>|`720`|`1`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|87<br>|Elementi Identificativi<br>|`721`|`17`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|88<br>|Codice Tributo<br>|`738`|`4`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|89<br>|Anno di Riferimento<br>|`742`|`4`|NU<br>|Vedi omonimo campo della "Riga 1".<br>|
|90|Importo a debito|`746`|`15`|NU|Vedi omonimo campo della "Riga 1".|
|**Riga 17**<br> <br> <br> <br>|**Riga 17**<br> <br> <br> <br>|**Riga 17**<br> <br> <br> <br>|**Riga 17**<br> <br> <br> <br>|**Riga 17**<br> <br> <br> <br>|**Riga 17**<br> <br> <br> <br>|
|91<br>|Tipo<br>|`761`|`1`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|92<br>|Elementi Identificativi<br>|`762`|`17`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|93<br>|Codice Tributo<br>|`779`|`4`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|94<br>|Anno di Riferimento<br>|`783`|`4`|NU<br>|Vedi omonimo campo della "Riga 1".<br>|
|95|Importo a debito|`787`|`15`|NU|Vedi omonimo campo della "Riga 1".|
|**Riga 18**<br> <br> <br> <br>|**Riga 18**<br> <br> <br> <br>|**Riga 18**<br> <br> <br> <br>|**Riga 18**<br> <br> <br> <br>|**Riga 18**<br> <br> <br> <br>|**Riga 18**<br> <br> <br> <br>|
|96<br>|Tipo<br>|`802`|`1`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|97|Elementi Identificativi|`803`|`17`|AN|Vedi omonimo campo della "Riga 1".|



36


SPECIFICHE TECNICHE PER LA TRASMISSIONE TELEMATICA DEI MODELLI F24 DA
PARTE DEGLI INTERMEDIARI

|RECORD DI TIPO "V": Dati contabili F24 (pagamenti con Elementi Identificativi) ****|Col2|Col3|Col4|Col5|Col6|
|---|---|---|---|---|---|
|**CAMPO**<br>|**DESCRIZIONE**<br>|**POSIZIONE **|**CONFIGURAZIONE**<br>|**CONFIGURAZIONE**<br>|**CONTROLLI BLOCCANTI**<br>|
|98<br>|Codice Tributo<br>|`820`|`4`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|99<br>|Anno di Riferimento<br>|`824`|`4`|NU<br>|Vedi omonimo campo della "Riga 1".<br>|
|100|Importo a debito|`828`|`15`|NU|Vedi omonimo campo della "Riga 1".|
|**Riga 19**<br> <br> <br> <br>|**Riga 19**<br> <br> <br> <br>|**Riga 19**<br> <br> <br> <br>|**Riga 19**<br> <br> <br> <br>|**Riga 19**<br> <br> <br> <br>|**Riga 19**<br> <br> <br> <br>|
|101<br>|Tipo<br>|`843`|`1`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|102<br>|Elementi Identificativi<br>|`844`|`17`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|103<br>|Codice Tributo<br>|`861`|`4`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|104<br>|Anno di Riferimento<br>|`865`|`4`|NU<br>|Vedi omonimo campo della "Riga 1".<br>|
|105|Importo a debito|`869`|`15`|NU|Vedi omonimo campo della "Riga 1".|
|**Riga 20**<br> <br> <br> <br>|**Riga 20**<br> <br> <br> <br>|**Riga 20**<br> <br> <br> <br>|**Riga 20**<br> <br> <br> <br>|**Riga 20**<br> <br> <br> <br>|**Riga 20**<br> <br> <br> <br>|
|106<br>|Tipo<br>|`884`|`1`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|107<br>|Elementi Identificativi<br>|`885`|`17`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|108<br>|Codice Tributo<br>|`902`|`4`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|109<br>|Anno di Riferimento<br>|`906`|`4`|NU<br>|Vedi omonimo campo della "Riga 1".<br>|
|110|Importo a debito|`910`|`15`|NU|Vedi omonimo campo della "Riga 1".|
|**Riga 21**<br> <br> <br> <br>|**Riga 21**<br> <br> <br> <br>|**Riga 21**<br> <br> <br> <br>|**Riga 21**<br> <br> <br> <br>|**Riga 21**<br> <br> <br> <br>|**Riga 21**<br> <br> <br> <br>|
|111<br>|Tipo<br>|`925`|`1`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|112<br>|Elementi Identificativi<br>|`926`|`17`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|113<br>|Codice Tributo<br>|`943`|`4`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|114<br>|Anno di Riferimento<br>|`947`|`4`|NU<br>|Vedi omonimo campo della "Riga 1".<br>|
|115|Importo a debito|`951`|`15`|NU|Vedi omonimo campo della "Riga 1".|
|**Riga 22**<br> <br> <br> <br>|**Riga 22**<br> <br> <br> <br>|**Riga 22**<br> <br> <br> <br>|**Riga 22**<br> <br> <br> <br>|**Riga 22**<br> <br> <br> <br>|**Riga 22**<br> <br> <br> <br>|
|116<br>|Tipo<br>|`966`|`1`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|117<br>|Elementi Identificativi<br>|`967`|`17`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|118<br>|Codice Tributo<br>|`984`|`4`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|119<br>|Anno di Riferimento<br>|`988`|`4`|NU<br>|Vedi omonimo campo della "Riga 1".<br>|
|120|Importo a debito|`992`|`15`|NU|Vedi omonimo campo della "Riga 1".|
|**Riga 23**<br> <br> <br> <br>|**Riga 23**<br> <br> <br> <br>|**Riga 23**<br> <br> <br> <br>|**Riga 23**<br> <br> <br> <br>|**Riga 23**<br> <br> <br> <br>|**Riga 23**<br> <br> <br> <br>|
|121<br>|Tipo<br>|`1007`|`1`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|122<br>|Elementi Identificativi<br>|`1008`|`17`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|123<br>|Codice Tributo<br>|`1025`|`4`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|124<br>|Anno di Riferimento<br>|`1029`|`4`|NU<br>|Vedi omonimo campo della "Riga 1".<br>|
|125|Importo a debito|`1033`|`15`|NU|Vedi omonimo campo della "Riga 1".|
|**Riga 24**<br> <br> <br> <br>|**Riga 24**<br> <br> <br> <br>|**Riga 24**<br> <br> <br> <br>|**Riga 24**<br> <br> <br> <br>|**Riga 24**<br> <br> <br> <br>|**Riga 24**<br> <br> <br> <br>|
|126<br>|Tipo<br>|`1048`|`1`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|127<br>|Elementi Identificativi<br>|`1049`|`17`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|128<br>|Codice Tributo<br>|`1066`|`4`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|129<br>|Anno di Riferimento<br>|`1070`|`4`|NU<br>|Vedi omonimo campo della "Riga 1".<br>|
|130|Importo a debito|`1074`|`15`|NU|Vedi omonimo campo della "Riga 1".|
|**Riga 25**<br> <br> <br> <br>|**Riga 25**<br> <br> <br> <br>|**Riga 25**<br> <br> <br> <br>|**Riga 25**<br> <br> <br> <br>|**Riga 25**<br> <br> <br> <br>|**Riga 25**<br> <br> <br> <br>|
|131<br>|Tipo<br>|`1089`|`1`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|132<br>|Elementi Identificativi<br>|`1090`|`17`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|133<br>|Codice Tributo<br>|`1107`|`4`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|134<br>|Anno di Riferimento<br>|`1111`|`4`|NU<br>|Vedi omonimo campo della "Riga 1".<br>|
|135|Importo a debito|`1115`|`15`|NU|Vedi omonimo campo della "Riga 1".|
|**Riga 26**<br> <br> <br> <br>|**Riga 26**<br> <br> <br> <br>|**Riga 26**<br> <br> <br> <br>|**Riga 26**<br> <br> <br> <br>|**Riga 26**<br> <br> <br> <br>|**Riga 26**<br> <br> <br> <br>|
|136<br>|Tipo<br>|`1130`|`1`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|137|Elementi Identificativi|`1131`|`17`|AN|Vedi omonimo campo della "Riga 1".|



37


SPECIFICHE TECNICHE PER LA TRASMISSIONE TELEMATICA DEI MODELLI F24 DA
PARTE DEGLI INTERMEDIARI

|RECORD DI TIPO "V": Dati contabili F24 (pagamenti con Elementi Identificativi) ****|Col2|Col3|Col4|Col5|Col6|
|---|---|---|---|---|---|
|**CAMPO**<br>|**DESCRIZIONE**<br>|**POSIZIONE **|**CONFIGURAZIONE**<br>|**CONFIGURAZIONE**<br>|**CONTROLLI BLOCCANTI**<br>|
|138<br>|Codice Tributo<br>|`1148`|`4`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|139<br>|Anno di Riferimento<br>|`1152`|`4`|NU<br>|Vedi omonimo campo della "Riga 1".<br>|
|140|Importo a debito|`1156`|`15`|NU|Vedi omonimo campo della "Riga 1".|
|**Riga 27**<br> <br> <br> <br>|**Riga 27**<br> <br> <br> <br>|**Riga 27**<br> <br> <br> <br>|**Riga 27**<br> <br> <br> <br>|**Riga 27**<br> <br> <br> <br>|**Riga 27**<br> <br> <br> <br>|
|141<br>|Tipo<br>|`1171`|`1`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|142<br>|Elementi Identificativi<br>|`1172`|`17`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|143<br>|Codice Tributo<br>|`1189`|`4`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|144<br>|Anno di Riferimento<br>|`1193`|`4`|NU<br>|Vedi omonimo campo della "Riga 1".<br>|
|145|Importo a debito|`1197`|`15`|NU|Vedi omonimo campo della "Riga 1".|
|**Riga 28**<br> <br> <br> <br>|**Riga 28**<br> <br> <br> <br>|**Riga 28**<br> <br> <br> <br>|**Riga 28**<br> <br> <br> <br>|**Riga 28**<br> <br> <br> <br>|**Riga 28**<br> <br> <br> <br>|
|146<br>|Tipo<br>|`1212`|`1`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|147<br>|Elementi Identificativi<br>|`1213`|`17`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|148<br>|Codice Tributo<br>|`1230`|`4`|AN<br>|Vedi omonimo campo della "Riga 1".<br>|
|149<br>|Anno di Riferimento<br>|`1234`|`4`|NU<br>|Vedi omonimo campo della "Riga 1".<br>|
|150|Importo a debito|`1238`|`15`|NU|Vedi omonimo campo della "Riga 1".|
|**Totali di Sezione**<br> <br> <br> <br>|**Totali di Sezione**<br> <br> <br> <br>|**Totali di Sezione**<br> <br> <br> <br>|**Totali di Sezione**<br> <br> <br> <br>|**Totali di Sezione**<br> <br> <br> <br>|**Totali di Sezione**<br> <br> <br> <br>|
|151<br>|Totale a Debito<br>|`1253`|`15`|NU<br>|Obbligatorio e maggiore di ZERO. Dovrà<br>corrispondere alla somma di valori<br>indicati nei campi "Importo a debito"<br>|
|152<br>|Filler<br>|`1268`|`15`|NU<br>|<br>Assume il valore '000000000000000'<br>|
|153<br>|Segno saldo<br>|`1283`|`1`|AN<br>|Assume sempre il valore "P"<br>|
|154|Saldo di Sezione|`1284`|`15`|NU|Assume sempre il valore indicato nel<br>"Totale a Debito"|
|<br>**Spazio non utilizzato**<br> <br> <br> <br>|<br>**Spazio non utilizzato**<br> <br> <br> <br>|<br>**Spazio non utilizzato**<br> <br> <br> <br>|<br>**Spazio non utilizzato**<br> <br> <br> <br>|<br>**Spazio non utilizzato**<br> <br> <br> <br>|<br>**Spazio non utilizzato**<br> <br> <br> <br>|
|155|Filler|`1299`|`494`|AN|Impostare a spazi|
|** Saldo Finale**<br> <br> <br> <br>|** Saldo Finale**<br> <br> <br> <br>|** Saldo Finale**<br> <br> <br> <br>|** Saldo Finale**<br> <br> <br> <br>|** Saldo Finale**<br> <br> <br> <br>|** Saldo Finale**<br> <br> <br> <br>|
|156|Saldo finale modello<br>F24|`1793`|`15`|NU|Assume sempre il valore indicato nel<br>"Totale a Debito"|
|<br> <br>**Estremi del versamento**<br> <br> <br> <br>|<br> <br>**Estremi del versamento**<br> <br> <br> <br>|<br> <br>**Estremi del versamento**<br> <br> <br> <br>|<br> <br>**Estremi del versamento**<br> <br> <br> <br>|<br> <br>**Estremi del versamento**<br> <br> <br> <br>|<br> <br>**Estremi del versamento**<br> <br> <br> <br>|
|157|Data di versamento|`1808`|`8`|NU|Obbligatorio nel formato GGMMAAAA e<br>congruente con quanto indicato sul<br>record M|
|<br>**Spazio non utilizzato**<br> <br> <br> <br>|<br>**Spazio non utilizzato**<br> <br> <br> <br>|<br>**Spazio non utilizzato**<br> <br> <br> <br>|<br>**Spazio non utilizzato**<br> <br> <br> <br>|<br>**Spazio non utilizzato**<br> <br> <br> <br>|<br>**Spazio non utilizzato**<br> <br> <br> <br>|
|158|Filler|`1816`|`82`|AN|impostare a spazi|
|**Ultimi tre caratteri di controllo**<br> <br> <br> <br>|**Ultimi tre caratteri di controllo**<br> <br> <br> <br>|**Ultimi tre caratteri di controllo**<br> <br> <br> <br>|**Ultimi tre caratteri di controllo**<br> <br> <br> <br>|**Ultimi tre caratteri di controllo**<br> <br> <br> <br>|**Ultimi tre caratteri di controllo**<br> <br> <br> <br>|
|159<br>|Filler<br>|`1898`|`1`|AN<br>|Vale sempre "A"<br>|
|160|Filler|`1899`|`2`|AN|Impostare i valori esadecimali '0D' e '0A'<br>(caratteri ASCII 'CR' e 'LF').|



38


SPECIFICHE TECNICHE PER LA TRASMISSIONE TELEMATICA DEI MODELLI F24 DA
PARTE DEGLI INTERMEDIARI









|RECORD DI TIPO "Z": Record di coda|Col2|Col3|Col4|Col5|Col6|
|---|---|---|---|---|---|
|**CAMPO**<br>|**DESCRIZIONE**<br>|**POSIZIONE **|**CONFIGURAZIONE**<br>|**CONFIGURAZIONE**<br>|**CONTROLLI BLOCCANTI**<br>|
|1 <br>|Tipo record<br>|`1 `|`1`|AN<br>|Vale sempre "Z".<br>|
|2 <br>|Filler<br>|`2 `|`14`|AN<br>|Impostare a spazi<br>|
|3 <br>|Numero record di tipo<br>'V'<br>|`16`|`9`|NU<br>|Numero dei record di tipo V registrati nel<br>file<br>|
|4|<br>Numero record di tipo<br>'M'|`25`|`9`|NU|<br>Numero dei record di tipo M registrati nel<br>file, non superiore a 999|
|**Spazio non utilizzato**<br> <br> <br> <br>|**Spazio non utilizzato**<br> <br> <br> <br>|**Spazio non utilizzato**<br> <br> <br> <br>|**Spazio non utilizzato**<br> <br> <br> <br>|**Spazio non utilizzato**<br> <br> <br> <br>|**Spazio non utilizzato**<br> <br> <br> <br>|
|4|Filler|<br>`34`|<br>`1864`|<br>AN|<br>Impostare a spazi|
|**Ultimi tre caratteri di controllo del record**<br> <br> <br> <br>|**Ultimi tre caratteri di controllo del record**<br> <br> <br> <br>|**Ultimi tre caratteri di controllo del record**<br> <br> <br> <br>|**Ultimi tre caratteri di controllo del record**<br> <br> <br> <br>|**Ultimi tre caratteri di controllo del record**<br> <br> <br> <br>|**Ultimi tre caratteri di controllo del record**<br> <br> <br> <br>|
|5 <br>|<br>Filler<br>|<br>`1898`|<br>`1`|<br>AN<br>|<br>Vale sempre "A"<br>|
|6|Filler|`1899`|`2`|AN|Impostare i valori esadecimali '0D' e '0A'<br>(caratteri ASCII 'CR' e 'LF').|


39


SPECIFICHE TECNICHE PER LA TRASMISSIONE TELEMATICA DEI MODELLI F24 DA
PARTE DEGLI INTERMEDIARI

|NOTE|Col2|
|---|---|
|`* `|<br> `Nella sezione ERARIO è possibile indicare una sola coppia di Codice`<br>`Ufficio / Codice Atto, pertanto nel caso di tributi con coppie distinte di`<br>`Codice Ufficio / Codice Atto, sarà necessario inviare due record V`<br>`distinti.`|
|`** `|`Relativamente ai formalismi dei seguenti dati:`<br>`  Codice Fiscale,`<br>`  Matricola INPS,`<br>`  Codice di Controllo della Posizione Assicurativa dell'INAIL,`<br>`  Codice Posizione Assicurativa dell'INPDAI;`<br>`occorre far riferimento alle specifiche tecniche rilasciate dalle`<br>`amministrazioni di competenza.`|
|`*** `|`Nella sezione ICI e Altri Tributi Locali la detrazione abitazione`<br>`principale può comparire una sola volta congruentemente al tributo`<br>`indicato.`<br>`Inoltre l'indicazione di un eventuale importo a credito su tributi ICI,`<br>`compatibilmente con il tributo selezionato, prevede la presenza`<br>`obbligatoria di un debito totale sullo stesso comune, di importo uguale o`<br>`superiore al credito indicato.`|
|`**** `|`Tutti i record di tipo "V" posti di seguito al record di tipo "M" dovranno`<br>`essere omogenei per tipologia ed in numero`**`NON SUPERIORE A 999 per ciascun`**<br>**`Record M`**`. Ovvero`**`NON POTRA'`**` essere inoltrato il pagamento composto nel`<br>`seguente modo:`<br>`Record "A" ( Record di Testa );`<br>`Record "M" ( Dati Anagrafici );`<br>`Record "V" ( Tipo ICI );`<br>`Record "V" ( Tipo ACCISE );`<br>`Record "V" ( Tipo Elementi Identificativi );`<br>`..........................`<br>`Record "Z" ( Record di Coda ).`|



40
