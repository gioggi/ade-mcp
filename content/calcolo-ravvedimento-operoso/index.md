---
slug: calcolo-ravvedimento-operoso
titolo: Calcolo ravvedimento
descrizione: >-
  Calcola sanzione ridotta e interessi legali per omesso o tardivo versamento
  di un'imposta, secondo le tabelle ufficiali del ravvedimento.
fonte_url: https://www.agenziaentrate.gov.it/portale/schede/accertamenti/ravvedimento-operoso/come-regolarizzare-versimpo
aggiornato_al: 2026-12-03
ordine: 10
generato: false
revisione: 2026-12-03
padre: calcoli
tipo_nodo: calcolo
documentazione_collegata: ravvedimento-operoso
documenti_fonte:
  - id: scheda-come-regolarizzare-versimpo
    hash_sync: sha256:8575ea861b61dbf92f936e99fbfa8b84f364cbb89e92f3edeb48103093781f86
stato_calcolo: ok
---

Usa il tool MCP `calcola_ravvedimento` con imposta, data di scadenza e data di versamento.

Documentazione collegata: [Ravvedimento](agenzia://ravvedimento-operoso),
in particolare [Come regolarizzare](agenzia://ravvedimento-operoso/documenti/scheda-come-regolarizzare-versimpo).

Ambito: solo omesso/tardivo versamento (tabelle ufficiali). Fuori ambito: cumulo giuridico,
violazioni dichiarative, calcolo F24 generico.

Se `stato_calcolo` è `da_rivedere` (documentazione aggiornata dal crawler), il tool rifiuta
finché i parametri in `dati/` e `hash_sync` non sono riallineati.
