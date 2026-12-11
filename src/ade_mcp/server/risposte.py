"""Buste delle risposte MCP: payload del tool più ``avvertenza``.

I campi a ``None`` non compaiono nel JSON. Un errore non porta i campi del
contenuto, e una risposta riuscita non porta ``errore``.
"""

from __future__ import annotations

from typing import Any, Literal

from pydantic import (
    BaseModel,
    ConfigDict,
    SerializationInfo,
    SerializerFunctionWrapHandler,
    model_serializer,
)

from ade_mcp.core.models import TipoDocumento
from ade_mcp.core.query import (
    Fonte,
    NodoAlbero,
    RigaDocumento,
    RisultatoRicerca,
    VoceDocumento,
    VoceFiglio,
    VoceSezione,
)

AVVERTENZA = (
    "Fonte: Agenzia delle Entrate. Informazione non ufficiale e non vincolante; "
    "verificare sul sito ufficiale."
)

ErroreSezione = Literal["sezione_non_trovata", "parametro_non_valido"]
ErroreDocumento = Literal["documento_non_trovato", "parte_non_valida"]
ErroreCalcolo = Literal["calcolo_da_rivedere", "parametro_non_valido"]


class _Busta(BaseModel):
    model_config = ConfigDict(extra="forbid")

    avvertenza: str = AVVERTENZA

    @model_serializer(mode="wrap")
    def _senza_null(self, handler: SerializerFunctionWrapHandler, _info: SerializationInfo) -> Any:
        dati = handler(self)
        if isinstance(dati, dict):
            return {chiave: valore for chiave, valore in dati.items() if valore is not None}
        return dati


class RispostaSezioni(_Busta):
    sezioni: list[VoceSezione] | None = None
    albero: list[NodoAlbero] | None = None
    errore: ErroreSezione | None = None
    suggerimenti: list[str] | None = None
    messaggio: str | None = None


class RispostaRicerca(_Busta):
    risultati: list[RisultatoRicerca] | None = None
    errore: ErroreSezione | None = None
    suggerimenti: list[str] | None = None
    messaggio: str | None = None


class RispostaAggiornamenti(_Busta):
    documenti: list[RigaDocumento] | None = None
    errore: ErroreSezione | None = None
    suggerimenti: list[str] | None = None
    messaggio: str | None = None


class RispostaScheda(_Busta):
    slug: str | None = None
    titolo: str | None = None
    scheda_markdown: str | None = None
    figli: list[VoceFiglio] | None = None
    documenti: list[VoceDocumento] | None = None
    fonte: Fonte | None = None
    errore: Literal["sezione_non_trovata"] | None = None
    suggerimenti: list[str] | None = None


class RispostaCalcoloRavvedimento(_Busta):
    imposta: str | None = None
    data_scadenza: str | None = None
    data_versamento: str | None = None
    giorni_ritardo: int | None = None
    regime: str | None = None
    percentuale_sanzione: str | None = None
    sanzione: str | None = None
    interessi: str | None = None
    totale: str | None = None
    passi: list[str] | None = None
    documentazione_collegata: str | None = None
    fonte: Fonte | None = None
    errore: ErroreCalcolo | None = None
    documenti_fonte: list[str] | None = None
    messaggio: str | None = None


class RispostaDocumenti(_Busta):
    documenti: list[RigaDocumento] | None = None
    errore: ErroreSezione | None = None
    suggerimenti: list[str] | None = None
    messaggio: str | None = None


class RispostaPagina(_Busta):
    id: str | None = None
    titolo: str | None = None
    tipo: TipoDocumento | None = None
    testo_markdown: str | None = None
    parte: int | None = None
    parti_totali: int | None = None
    sostituito_da: str | None = None
    fonte: Fonte | None = None
    errore: ErroreDocumento | None = None
    suggerimenti: list[str] | None = None
    messaggio: str | None = None
