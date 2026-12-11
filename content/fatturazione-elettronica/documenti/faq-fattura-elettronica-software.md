---
id: faq-fattura-elettronica-software
sezione: fatturazione-elettronica
tipo: faq
titolo: Software
fonte_url: https://www.agenziaentrate.gov.it/portale/schede/comunicazioni/fatture-e-corrispettivi/faq-fe/risposte-alle-domande-piu-frequenti-categoria/software
fonte_hash: sha256:558bae02c5be1c509710c9fa0bd34b2c4283864ea5dc07e845f46e8bcd8a2c56
scaricato_il: '2026-12-03'
stato: sconosciuto
generato: true
---

# Software

### All’avvio del “Software di compilazione stand-alone Fattura elettronica” ricevo il messaggio “Impossibile avviare l’applicazione”. Cosa debbo fare?

La situazione è determinata da un errato funzionamento della Java Virtual Machine (JVM) che si manifesta al verificarsi di due condizioni:

- È stata installata una JVM con una versione tra la 1.8.172 e la 1.8.191
- Non si è connessi ad Internet

Per rimuovere l’inconveniente, è necessario:

- connettersi ad Internet
- procedere alla disinstallazione della JVM installata
- raggiungere il seguente link[https://www.oracle.com/technetwork/java/javase/downloads/jre8-downloads-2133155.html](https://www.oracle.com/technetwork/java/javase/downloads/jre8-downloads-2133155.html)del sito ufficiale della Oracle
- scaricare la JVM versione 1.8.192 (o successive), specifica per l’ambiente sul quale deve essere installato
- installare la JVM scaricata
- collegarsi alla pagina del sito dell’Agenzia delle Entrate in cui è pubblicato il software di compilazione che si intende utilizzare off-line ed eseguirlo, selezionando l’apposito link
- a questo punto è ripristinato il corretto funzionamento, anche in modalità off-line
