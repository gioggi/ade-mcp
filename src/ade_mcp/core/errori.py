"""Errori di validazione dei contenuti, con messaggi in italiano."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from pydantic import ValidationError
from pydantic_core import ErrorDetails


@dataclass(frozen=True)
class ErroreValidazione:
    messaggio: str
    percorso: Path | None = None

    def testo(self, root: Path | None = None) -> str:
        if self.percorso is None:
            return self.messaggio
        percorso = self.percorso
        if root is not None:
            try:
                percorso = percorso.resolve().relative_to(root.resolve())
            except ValueError:
                percorso = percorso.resolve()
        return f"{percorso.as_posix()}: {self.messaggio}"


class ContenutoNonValido(Exception):
    """``content/`` non supera la validazione."""

    def __init__(self, errori: tuple[ErroreValidazione, ...]) -> None:
        self.errori = errori
        super().__init__("\n".join(errore.messaggio for errore in errori))


def da_pydantic(exc: ValidationError, percorso: Path) -> list[ErroreValidazione]:
    return [ErroreValidazione(_messaggio(err), percorso) for err in exc.errors()]


def _messaggio(err: ErrorDetails) -> str:
    campo = _campo(err["loc"])
    tipo = err["type"]
    if tipo == "extra_forbidden":
        return f"campo sconosciuto '{campo}'"
    if tipo == "missing" or err.get("input") is None:
        return f"frontmatter incompleto: manca il campo '{campo}'"
    if tipo in {"string_too_short", "too_short"}:
        return f"campo '{campo}' non valido: non può essere vuoto"
    if tipo in {"string_pattern_mismatch", "string_pattern"}:
        return f"campo '{campo}' non valido: formato non ammesso"
    if tipo in {"enum", "literal_error"}:
        attesi = _attesi(err)
        if attesi:
            return f"campo '{campo}' non valido: valori ammessi: {attesi}"
        return f"campo '{campo}' non valido"
    if tipo in {
        "date_from_datetime_parsing",
        "date_parsing",
        "date_type",
        "date_from_datetime_inexact",
    }:
        return f"campo '{campo}' non valido: data attesa nel formato AAAA-MM-GG"
    if tipo in {"int_parsing", "int_type", "int_from_float"}:
        return f"campo '{campo}' non valido: numero intero atteso"
    if tipo in {"bool_parsing", "bool_type"}:
        return f"campo '{campo}' non valido: true o false"
    if tipo in {"list_type", "set_type"}:
        return f"campo '{campo}' non valido: elenco atteso"
    if tipo in {"string_type", "string_unicode"}:
        return f"campo '{campo}' non valido: testo atteso"
    testo = err["msg"]
    prefisso = "Value error, "
    if testo.startswith(prefisso):
        testo = testo.removeprefix(prefisso)
    return f"campo '{campo}' non valido: {testo}"


def _campo(loc: tuple[int | str, ...]) -> str:
    parti: list[str] = []
    for pezzo in loc:
        if isinstance(pezzo, int):
            if not parti:
                parti.append(f"[{pezzo}]")
            else:
                parti[-1] = f"{parti[-1]}[{pezzo}]"
        else:
            parti.append(str(pezzo))
    return ".".join(parti) if parti else "frontmatter"


def _attesi(err: ErrorDetails) -> str:
    ctx = err.get("ctx")
    if not isinstance(ctx, dict):
        return ""
    expected = ctx.get("expected")
    if isinstance(expected, str):
        return expected
    return ""
