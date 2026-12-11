"""Lettura di ``content/_fonti.yml`` (allowlist + hub)."""

from __future__ import annotations

import re
from pathlib import Path
from typing import Literal
from urllib.parse import urlsplit

from pydantic import BaseModel, ConfigDict, Field, ValidationError, field_validator
from yaml import YAMLError, safe_load

from ade_mcp.core.models import TipoDocumento
from ade_mcp.crawler.errori import ErroreCrawl

_ID_SLUG = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")


class FonteUrl(BaseModel):
    model_config = ConfigDict(extra="ignore")

    url: str
    tipo_default: TipoDocumento
    link_esterni: Literal["riferimento"] | None = None
    # id esplicito: serve quando l'ultimo segmento dell'URL si ripete tra sezioni
    # (es. ``che-cos-cittadini``) o quando il nome del PDF non dice nulla.
    id: str | None = None
    # Titolo esplicito: prevale su quello letto dal documento (i titoli dei PDF
    # ricavati dal testo o dal nome del file sono spesso poco leggibili).
    titolo: str | None = None

    @field_validator("url")
    @classmethod
    def url_http(cls, value: str) -> str:
        parti = urlsplit(value)
        if parti.scheme not in {"http", "https"} or not parti.netloc:
            raise ValueError("deve essere un URL http o https")
        return value

    @field_validator("id")
    @classmethod
    def id_slug(cls, value: str | None) -> str | None:
        if value is not None and not _ID_SLUG.fullmatch(value):
            raise ValueError("id: solo minuscole, cifre e trattini (es. istruzioni-730-2026)")
        return value


class Hub(BaseModel):
    """Pagina letta solo per segnalare link fuori allowlist."""

    model_config = ConfigDict(extra="ignore")

    url: str
    pattern: str = Field(min_length=1)

    @field_validator("url")
    @classmethod
    def url_http(cls, value: str) -> str:
        parti = urlsplit(value)
        if parti.scheme not in {"http", "https"} or not parti.netloc:
            raise ValueError("deve essere un URL http o https")
        return value

    @field_validator("pattern")
    @classmethod
    def pattern_valido(cls, value: str) -> str:
        try:
            re.compile(value)
        except re.error as exc:
            raise ValueError(f"espressione regolare non valida: {exc}") from exc
        return value

    def corrisponde(self, url: str) -> bool:
        return re.search(self.pattern, url) is not None


class SezioneFonti(BaseModel):
    """Blocco di una sezione. I campi non usati dal crawler (per esempio ``dati``) si ignorano."""

    model_config = ConfigDict(extra="ignore")

    titolo: str = Field(min_length=1)
    pagina_sezione: str
    selettore_contenuto: str = Field(min_length=1)
    selettore_titolo: str = Field(min_length=1)
    fonti: list[FonteUrl] = Field(min_length=1)
    hub: list[Hub] = Field(default_factory=list)
    escludi: list[str] = Field(default_factory=list)

    @field_validator("escludi")
    @classmethod
    def escludi_validi(cls, value: list[str]) -> list[str]:
        for pattern in value:
            try:
                re.compile(pattern)
            except re.error as exc:
                raise ValueError(f"espressione regolare non valida ({pattern}): {exc}") from exc
        return value

    def escluso(self, url: str) -> bool:
        return any(re.search(pattern, url) is not None for pattern in self.escludi)

    def allowlist(self) -> set[str]:
        from ade_mcp.crawler.meta import chiave_url

        return {chiave_url(fonte.url) for fonte in self.fonti}


class CatalogoFonti(BaseModel):
    model_config = ConfigDict(extra="ignore")

    sezioni: dict[str, SezioneFonti] = Field(min_length=1)


def carica_fonti(path: Path) -> CatalogoFonti:
    if not path.is_file():
        raise ErroreCrawl(f"fonti non trovate: {path}")
    try:
        testo = path.read_text(encoding="utf-8")
    except OSError as exc:
        dettagli = exc.strerror or "errore di lettura"
        raise ErroreCrawl(f"impossibile leggere {path.name}: {dettagli}") from exc
    try:
        dati = safe_load(testo)
    except YAMLError as exc:
        prima = str(exc).splitlines()[0] if str(exc) else "errore di sintassi"
        raise ErroreCrawl(f"{path.name}: YAML non valido: {prima}") from exc
    if not isinstance(dati, dict):
        raise ErroreCrawl(f"{path.name}: il file non è un dizionario")
    try:
        return CatalogoFonti.model_validate(dati)
    except ValidationError as exc:
        raise ErroreCrawl(f"{path.name}: {_prima_validazione(exc)}") from exc


def _prima_validazione(exc: ValidationError) -> str:
    errori = exc.errors()
    if not errori:
        return "fonti non valide"
    primo = errori[0]
    loc = ".".join(str(pezzo) for pezzo in primo["loc"]) or "fonti"
    messaggio = primo["msg"]
    prefisso = "Value error, "
    if messaggio.startswith(prefisso):
        messaggio = messaggio.removeprefix(prefisso)
    return f"{loc}: {messaggio}"
