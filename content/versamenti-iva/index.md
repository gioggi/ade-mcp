---
slug: versamenti-iva
titolo: "Versamenti IVA (periodici, acconto, annuale)"
descrizione: >-
  Come e quando si versa l'IVA: liquidazioni mensili o trimestrali, acconto di dicembre e saldo annuale.
fonte_url: https://www.agenziaentrate.gov.it/portale/schede/pagamenti/f24ivap10
aggiornato_al: 2026-12-03
ordine: 10
generato: false
revisione: 2026-12-03
padre: iva
---

Scheda di navigazione sui versamenti IVA, ricavata dalle pagine ufficiali in `documenti/`.
Fonti: [F24 IVA periodica](https://www.agenziaentrate.gov.it/portale/schede/pagamenti/f24ivap10),
[F24 acconto IVA](https://www.agenziaentrate.gov.it/portale/schede/pagamenti/f24-acconto-iva-f24ivaacc),
[IVA versamento annuale](https://www.agenziaentrate.gov.it/portale/schede/pagamenti/f24-iva-annuale).

## Liquidazione periodica

IVA esigibile del periodo (fatture emesse e corrispettivi) **meno** IVA detraibile sugli acquisti
del periodo; si sottrae l'eventuale credito del periodo precedente. Un debito sotto i 100 euro si
riporta al periodo successivo (in ogni caso va versato entro il 16 novembre, e quello di dicembre
entro il 16 gennaio). Fonte: [Che cos'è](documenti/scheda-iva-periodica-che-cos-e.md).

## Mensili e trimestrali: scadenze

- **Mensili**: entro il 16 del mese successivo.
- **Trimestrali**: entro il **16 maggio, 20 agosto e 16 novembre** per i primi tre trimestri, con
  maggiorazione dell'**1%** a titolo di interessi; il quarto trimestre si versa con il conguaglio
  annuale entro il 16 marzo dell'anno successivo.
- La liquidazione trimestrale si può scegliere se il volume d'affari dell'anno precedente non
  supera 500.000 euro (lavoratori autonomi e imprese di servizi) o 800.000 euro (altre imprese);
  l'opzione si comunica nella dichiarazione IVA annuale.
- Versamento con F24, **solo in via telematica**.

Fonte: [Come e quando si versa](documenti/scheda-iva-periodica-come-e-quando-si-versa.md).
Codici tributo: 6031, 6032 e 6033 per i primi tre trimestri, 6001-6012 per i mesi
([tabella codici tributo erariali](agenzia://codici-tributo/documenti/scheda-tabella-codici-tributo-erariali-regionali)).

## Acconto IVA (27 dicembre)

- Termine: **27 dicembre**, con F24 telematico; codice tributo **6013** (mensili) o **6035**
  (trimestrali). Non si applica la maggiorazione dell'1%.
- Non è dovuto se l'importo non supera 103,29 euro, e in altri casi di esonero (per esempio
  inizio attività o credito nel periodo precedente).
- Tre metodi a scelta: **storico** (88% del versamento dell'ultimo periodo dell'anno precedente),
  **previsionale** (88% del dovuto stimato), **analitico** (100% della liquidazione al 20 dicembre).

Fonti: [Che cos'è](documenti/scheda-acconto-iva-che-cos-e.md),
[Chi deve versare](documenti/scheda-acconto-iva-chi-deve-versare.md),
[Come si calcola](documenti/scheda-acconto-iva-come-si-calcola.md),
[Come si versa](documenti/scheda-acconto-iva-come-si-versa.md),
[Casi particolari](documenti/scheda-acconto-iva-casi-particolari.md).

## Saldo annuale (16 marzo)

- L'IVA dovuta in base alla dichiarazione annuale si versa entro il **16 marzo**, se supera
  10,33 euro; codice tributo **6099**.
- Si può rateizzare (interesse dello 0,33% mensile sulle rate successive alla prima, ultima rata
  entro il 16 dicembre) oppure differire alla scadenza delle imposte sui redditi con lo 0,40% per
  ogni mese o frazione dopo il 16 marzo.

Fonti: [Che cos'è](documenti/scheda-iva-annuale-che-cos-e.md),
[Come e quando si versa](documenti/scheda-iva-annuale-come-e-quando-si-versa.md).

Per i versamenti tardivi vedi [Ravvedimento](agenzia://ravvedimento-operoso) e il calcolo
`calcola_ravvedimento`.
