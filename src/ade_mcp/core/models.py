"""Modelli pydantic di sezione e documento.

I nomi dei campi coincidono con il frontmatter descritto in
``docs/formato-contenuti.md``.
"""

from __future__ import annotations

import re
from datetime import date
from enum import StrEnum
from pathlib import Path
from typing import Annotated
from urllib.parse import urlsplit

from pydantic import BaseModel, ConfigDict, Field, field_validator, model_validator

SLUG_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
_HASH_RE = re.compile(r"sha256:[0-9a-f]{64}")

Slug = Annotated[str, Field(pattern=SLUG_RE.pattern, min_length=1)]


class TipoDocumento(StrEnum):
    GUIDA = "guida"
    FAQ = "faq"
    ISTRUZIONI = "istruzioni"
    MODELLO = "modello"
    CIRCOLARE = "circolare"
    RISOLUZIONE = "risoluzione"
    INTERPELLO = "interpello"
    PROVVEDIMENTO = "provvedimento"
    SCHEDA = "scheda"


class StatoDocumento(StrEnum):
    IN_VIGORE = "in_vigore"
    SUPERATO = "superato"
    ABROGATO = "abrogato"
    SCONOSCIUTO = "sconosciuto"


class TipoNodo(StrEnum):
    SEZIONE = "sezione"
    CALCOLO = "calcolo"


class StatoCalcolo(StrEnum):
    OK = "ok"
    DA_RIVEDERE = "da_rivedere"


def _url_http(value: str) -> str:
    parti = urlsplit(value)
    if parti.scheme not in {"http", "https"} or not parti.netloc:
        raise ValueError("deve essere un URL http o https")
    return value


def _hash_sha256(value: str) -> str:
    if _HASH_RE.fullmatch(value) is None:
        raise ValueError("deve essere 'sha256:' seguito da 64 cifre esadecimali minuscole")
    return value


class PinDocumentoFonte(BaseModel):
    """Documento di ``documentazione`` a cui è allineato un calcolo."""

    model_config = ConfigDict(extra="forbid", frozen=True, str_strip_whitespace=True)

    id: Slug
    hash_sync: str

    @field_validator("hash_sync")
    @classmethod
    def hash_sync_sha256(cls, value: str) -> str:
        return _hash_sha256(value)


class Sezione(BaseModel):
    """Scheda ``index.md`` di una sezione."""

    model_config = ConfigDict(extra="forbid", frozen=True, str_strip_whitespace=True)

    slug: Slug
    titolo: str = Field(min_length=1)
    descrizione: str = Field(min_length=1)
    fonte_url: str
    aggiornato_al: date
    ordine: int
    generato: bool
    revisione: date
    corpo: str
    percorso: Path
    padre: Slug | None = None
    tipo_nodo: TipoNodo = TipoNodo.SEZIONE
    documentazione_collegata: Slug | None = None
    documenti_fonte: list[PinDocumentoFonte] = Field(default_factory=list)
    stato_calcolo: StatoCalcolo | None = None

    @field_validator("fonte_url")
    @classmethod
    def fonte_url_http(cls, value: str) -> str:
        return _url_http(value)

    @model_validator(mode="after")
    def calcolo_coerente(self) -> Sezione:
        if self.tipo_nodo is TipoNodo.CALCOLO:
            if self.documentazione_collegata is None:
                raise ValueError("un nodo calcolo richiede documentazione_collegata")
            if not self.documenti_fonte:
                raise ValueError("un nodo calcolo richiede documenti_fonte")
            if self.stato_calcolo is None:
                raise ValueError("un nodo calcolo richiede stato_calcolo")
        elif (
            self.documentazione_collegata is not None
            or self.documenti_fonte
            or (self.stato_calcolo is not None)
        ):
            raise ValueError(
                "documentazione_collegata, documenti_fonte e stato_calcolo "
                "sono ammessi solo con tipo_nodo: calcolo"
            )
        if self.padre == self.slug:
            raise ValueError("padre non può coincidere con lo slug")
        return self


class Documento(BaseModel):
    """Documento in ``documenti/<id>.md``."""

    model_config = ConfigDict(extra="forbid", frozen=True, str_strip_whitespace=True)

    id: Slug
    sezione: Slug
    tipo: TipoDocumento
    titolo: str = Field(min_length=1)
    numero: str | None = None
    anno: int | None = None
    data_pubblicazione: date | None = None
    fonte_url: str
    fonte_hash: str | None = None
    scaricato_il: date | None = None
    stato: StatoDocumento
    sostituito_da: Slug | None = None
    argomenti: list[Slug] = Field(default_factory=list)
    sezioni_collegate: list[Slug] = Field(default_factory=list)
    generato: bool
    corpo: str
    percorso: Path

    @field_validator("fonte_url")
    @classmethod
    def fonte_url_http(cls, value: str) -> str:
        return _url_http(value)

    @field_validator("fonte_hash")
    @classmethod
    def fonte_hash_sha256(cls, value: str | None) -> str | None:
        if value is None:
            return None
        return _hash_sha256(value)

    @field_validator("numero")
    @classmethod
    def numero_non_vuoto(cls, value: str | None) -> str | None:
        if value is None:
            return None
        if not value:
            raise ValueError("non può essere vuoto")
        return value
